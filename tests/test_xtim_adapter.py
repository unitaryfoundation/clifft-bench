from __future__ import annotations

import math
from pathlib import Path
from types import SimpleNamespace

import pytest

from clifft_bench.adapters import xtim as adapter
from clifft_bench.adapters.base import Counts
from clifft_bench.adapters.clifft import ClifftAdapter
from clifft_bench.config import load_suite

ROOT = Path(__file__).resolve().parents[1]
EXECUTION = {"job": "survivor-counts", "batch_size": "auto", "options": {}}
SEMANTICS = {
    "observable_index": 0,
    "postselect_all_detectors": True,
}


def prepare(tmp_path, text, *, observable=0):
    pytest.importorskip("xtim")
    artifact = tmp_path / "circuit.stim"
    artifact.write_text(text)
    prepared = adapter.XtimAdapter().prepare(
        artifact_path=artifact,
        workload={
            "semantics": {
                **SEMANTICS,
                "observable_index": observable,
            }
        },
        execution=EXECUTION,
    )

    return prepared


@pytest.mark.parametrize("threads", [1, 8])
def test_subset_counts_and_unselected_packed_reference(tmp_path, threads):
    pytest.importorskip("xtim")
    np = pytest.importorskip("numpy")
    artifact = tmp_path / "subset.stim"
    artifact.write_text("M !0\nX_ERROR(1) 1\nM 1\nDETECTOR rec[-1] rec[-1]\n"
                        "DETECTOR rec[-2]\nOBSERVABLE_INCLUDE(9) rec[-1]\n")
    workload = {"semantics": {"postselect_all_detectors": False,
                              "postselection_detector_indices": [0], "observable_index": 9}}
    options = {"threads": threads, "batch_size": "auto", "job": "survivor-counts"}
    def prepared():
        return adapter.XtimAdapter().prepare(
            artifact_path=artifact, workload=workload, execution=options,
        )

    p = prepared()
    assert p.sample(257, 42) == Counts(257, 257, 0, 257)
    assert p.first_call_metadata() == {}
    options["job"] = "records"
    p = prepared()
    dets, obs = p.sample(257, 42)
    assert dets.shape == (257, 1) and dets.dtype == np.uint8 and not np.any(dets)
    assert obs.shape == (257, 2) and obs.dtype == np.uint8
    assert np.all(obs[:, 0] == 0) and np.all(obs[:, 1] == 2)
    assert p.first_call_metadata() == {}


@pytest.mark.parametrize("probability", [0, 0.25, 1])
def test_postselection_preserves_extreme_rates_and_packed_observable(tmp_path, probability):
    text = (
        f"X_ERROR({probability}) 0\nM 0\n"
        + "DETECTOR rec[-1]\n" * 9
        + "X_ERROR(1) 1\nM 1\nOBSERVABLE_INCLUDE(9) rec[-1]\n"
    )
    p = prepare(tmp_path, text, observable=9)
    counts = p.sample(4096, 74)
    assert counts == p.sample(4096, 74)
    assert counts.logical_errors == counts.accepted_shots
    assert counts.discarded_shots / 4096 == pytest.approx(probability, abs=0.03)


@pytest.mark.parametrize("counter", ["attempts", "passed", "discarded", "early"])
def test_native_postselection_rejects_inconsistent_counters(tmp_path, counter):
    p = prepare(tmp_path, "M 0\nDETECTOR rec[-1]\nOBSERVABLE_INCLUDE(0) rec[-1]\n")
    native_sample = p._sampler.sample

    def sample(*args, **kwargs):
        dets, obs, counts = native_sample(*args, **kwargs)
        counts[counter] += 1
        return dets, obs, counts

    p._sampler = SimpleNamespace(sample=sample)
    with pytest.raises(RuntimeError, match="inconsistent postselection counts"):
        p.sample(19, 42)


def test_noise_counts_and_fresh_per_call_streams(tmp_path):
    p = prepare(
        tmp_path,
        "X_ERROR(0.2) 0\nM 0\nDETECTOR rec[-1]\n"
        "X_ERROR(0.3) 1\nM 1\nOBSERVABLE_INCLUDE(0) rec[-1]\n",
    )
    a = p.sample(100000, 42)
    assert abs(a.discarded_shots / 100000 - 0.2) < 0.01
    assert abs(a.logical_errors / a.accepted_shots - 0.3) < 0.01
    assert p.sample(100000, 42) == a
    assert p.sample(100000, 43) != a


def test_refuses_expectation_payload(tmp_path):
    with pytest.raises(ValueError, match="PAULI_EXPECTATION"):
        prepare(tmp_path, "M 0\nOBSERVABLE_INCLUDE(0) rec[-1]\nPAULI_EXPECTATION(0) Z0\n")


def test_twirl_fallback_uses_thread_budget_and_reuses_sampler():
    pytest.importorskip("xtim")
    suite = load_suite(ROOT / "campaigns/release-v1.toml")
    case = next(c for c in suite.cases if c.workload.id == "bt27-direct-x")
    prepared = adapter.XtimAdapter().prepare(
        artifact_path=case.workload.artifact_path, workload=case.workload.definition,
        execution={"threads": 8, "job": "records", "batch_size": "auto"},
    )
    assert prepared.runtime_metadata["sampling_backend"] == "twirl"
    first = prepared.sample(16, 42)
    assert 1 <= prepared.first_call_metadata()["threads"] <= 8
    for a, b in zip(first, prepared.sample(16, 42), strict=True):
        assert (a == b).all()


QUALIFIED_WORKLOADS = [
    "msc-d3-inject-cultivate-p1e-3", "msc-d5-inject-cultivate-p1e-3",
    "distillation-15to1-rm15-p1e-3", "surface-code-d7-r7-p1e-3",
]


def test_surface_packed_distribution_and_thread_reproducibility():
    pytest.importorskip("xtim")
    np = pytest.importorskip("numpy")
    stim = pytest.importorskip("stim")
    suite = load_suite(ROOT / "campaigns/release-v1.toml")
    workload = next(c.workload.definition for c in suite.cases
                    if c.workload.id == "surface-code-d7-r7-p1e-3")
    path = ROOT / workload["artifact"]["path"]
    circuit = stim.Circuit(path.read_text())
    shots = 65536
    def sample(threads):
        p = adapter.XtimAdapter().prepare(
            artifact_path=path, workload=workload,
            execution={"threads": threads, "batch_size": "auto", "job": "records"},
        )
        return p.sample(shots, seed=101)
    single, multi = sample(1), sample(8)
    reference = circuit.compile_detector_sampler(seed=202).sample(
        shots, separate_observables=True, bit_packed=True,
    )
    for one, eight, oracle, cols in zip(single, multi, reference,
                                        (circuit.num_detectors, circuit.num_observables),
                                        strict=True):
        np.testing.assert_array_equal(one, eight)
        rates = [np.unpackbits(x, axis=1, bitorder="little", count=cols).mean(axis=0)
                 for x in (one, oracle)]
        pooled = (rates[0] + rates[1]) / 2
        tolerance = 6 * np.sqrt(2 * pooled * (1 - pooled) / shots) + 2 / shots
        assert np.all(np.abs(rates[0] - rates[1]) <= tolerance)


@pytest.mark.parametrize("workload_id", QUALIFIED_WORKLOADS)
def test_release_workload_metadata_and_acceptance_agree_with_clifft(workload_id):
    pytest.importorskip("xtim")
    pytest.importorskip("clifft")
    suite = load_suite(ROOT / "campaigns/release-v1.toml")
    case = next(c for c in suite.cases if c.workload.id == workload_id)
    args = {
        "artifact_path": case.workload.artifact_path,
        "workload": case.workload.definition,
        "execution": EXECUTION,
    }
    p = adapter.XtimAdapter().prepare(**args)
    assert p.runtime_metadata["sampling_backend"] == "xdem"
    for key, value in case.workload.definition["expected_metadata"].items():
        assert p.runtime_metadata[key] == value
    a = p.sample(20000, 103)
    b = ClifftAdapter().prepare(**args).sample(20000, 104)
    for left, right in [(a.accepted_shots, b.accepted_shots), (a.logical_errors, b.logical_errors)]:
        pooled = (left + right) / (2 * a.attempted_shots)
        assert abs(left - right) <= 6 * math.sqrt(2 * a.attempted_shots * pooled * (1 - pooled)) + 2


def test_broken_xdem_sampler_does_not_switch_to_twirl(tmp_path, monkeypatch):
    xtim = pytest.importorskip("xtim")

    def broken_sampler(model):
        raise RuntimeError("XDEM compilation failed")

    monkeypatch.setattr(xtim, "XdemSampler", broken_sampler)
    with pytest.raises(RuntimeError, match="XDEM compilation failed"):
        prepare(tmp_path, "M 0\nDETECTOR rec[-1]\nOBSERVABLE_INCLUDE(0) rec[-1]\n")
