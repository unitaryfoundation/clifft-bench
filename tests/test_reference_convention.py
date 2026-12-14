from __future__ import annotations

from pathlib import Path

import pytest

from clifft_bench.adapters import load_adapter
from clifft_bench.config import read_toml


def _prepare(
    adapter_name: str,
    tmp_path: Path,
    *,
    circuit: str,
):
    pytest.importorskip(adapter_name)
    artifact_path = tmp_path / f"{adapter_name}.stim"
    artifact_path.write_text(circuit)
    if adapter_name == "clifft":
        execution = {
            "job": "survivor-counts", "batch_size": 1,
            "options": {},
        }
    else:
        execution = {
            "job": "survivor-counts", "batch_size": 32,
            "options": {"sample_chunk_shots": 32} if adapter_name == "symft" else {},
        }
    prepared = load_adapter(adapter_name).prepare(
        artifact_path=artifact_path,
        workload={
            "expected_metadata": {"num_detectors": circuit.count("DETECTOR")},
            "semantics": {
                "observable_index": 0,
                "postselect_all_detectors": True,
            }
        },
        execution=execution,
    )
    return prepared


@pytest.mark.parametrize("adapter_name", ["clifft", "symft"])
def test_detector_postselection_uses_raw_record_parity(
    adapter_name: str, tmp_path: Path
) -> None:
    prepared = _prepare(
        adapter_name,
        tmp_path,
        circuit="X 0\nM 0\nDETECTOR rec[-1]\nOBSERVABLE_INCLUDE(0) rec[-1]\n",
    )

    counts = prepared.sample(shots=32, seed=7)

    assert prepared.runtime_metadata["reference_convention"] == "raw-record-parity"
    assert counts.attempted_shots == 32
    assert counts.accepted_shots == 0
    assert counts.discarded_shots == 32
    assert counts.logical_errors == 0


@pytest.mark.parametrize("adapter_name", ["clifft", "symft"])
def test_logical_errors_use_raw_record_parity(
    adapter_name: str, tmp_path: Path
) -> None:
    prepared = _prepare(
        adapter_name,
        tmp_path,
        circuit="X 0\nM 0\nOBSERVABLE_INCLUDE(0) rec[-1]\n",
    )

    counts = prepared.sample(shots=32, seed=7)

    assert prepared.runtime_metadata["reference_convention"] == "raw-record-parity"
    assert counts.attempted_shots == 32
    assert counts.accepted_shots == 32
    assert counts.discarded_shots == 0
    assert counts.logical_errors == 32


@pytest.mark.parametrize("batch_size", [1, 32])
def test_clifft_counts_match_exact_noisy_branch_probabilities(
    tmp_path, batch_size,
):
    clifft = pytest.importorskip("clifft")
    source = (
        "R_PAULI(0.3) X0*X1\nZ_ERROR(0.3) 0\n"
        "R_PAULI(0.3) Z0*Y1\nMPP Y0*Y1\nMPP Y0\n"
    )
    expected = sum(
        weight * clifft.record_probabilities(
            clifft.compile(source.replace("Z_ERROR(0.3) 0", replacement)),
            ["00", "01", "10", "11"],
        )
        for weight, replacement in [(0.7, ""), (0.3, "Z 0")]
    )
    artifact = tmp_path / "noisy.stim"
    artifact.write_text(source + "DETECTOR rec[-2]\nOBSERVABLE_INCLUDE(0) rec[-1]\n")
    prepared = load_adapter("clifft").prepare(
        artifact_path=artifact,
        workload={"expected_metadata": {"num_detectors": 1}, "semantics": {
            "observable_index": 0, "postselect_all_detectors": True,
        }},
        execution={
            "job": "survivor-counts", "batch_size": batch_size,
        },
    )
    counts = prepared.sample(32768, 27)
    assert counts.attempted_shots == counts.accepted_shots + counts.discarded_shots
    assert counts.accepted_shots / counts.attempted_shots == pytest.approx(
        expected[0] + expected[1], abs=0.015
    )
    assert counts.logical_errors / counts.attempted_shots == pytest.approx(expected[1], abs=0.015)


@pytest.mark.parametrize("batch_size", [1, 32])
def test_clifft_default_pipeline_reduces_prepared_adder(batch_size):
    pytest.importorskip("clifft")
    root = Path(__file__).resolve().parents[1]
    manifest = read_toml(root / "workloads.toml")
    workload = next(
        item for item in manifest["workloads"]
        if item["id"] == "draper-adder-m16-basis-all-observables"
    )
    execution = {"job": "records", "batch_size": batch_size}
    prepared = load_adapter("clifft").prepare(
        artifact_path=root / workload["artifact"]["path"],
        workload=workload,
        execution=execution,
    )
    assert prepared.runtime_metadata["peak_active_width"] == 0
    _, obs = prepared.sample(shots=32, seed=7)
    assert not (obs[:, 0] & 1).any()


def test_clifft_early_selection_preserves_noisy_control_law(tmp_path):
    import math

    prepared = _prepare(
        "clifft", tmp_path,
        circuit=("H 0\nDEPOLARIZE1(0.05) 0 1\nT 0\nCX 1 0\nT_DAG 0\n"
                 "CX 1 0\nM 1\nDETECTOR rec[-1]\nH 0\nM 0\n"
                 "OBSERVABLE_INCLUDE(0) rec[-1]\n"),
    )
    assert prepared._batch_size == 1
    shots = 16384
    counts = prepared.sample(shots, 901)
    # With detector 0, the two independent depolarizing faults give joint
    # (d,o) probabilities 841/900, 29/900, 1/60, 1/60 in lexicographic order.
    acceptance = 29/30
    observable_ones = 29/900
    for actual, probability in ((counts.accepted_shots, acceptance),
                                (counts.logical_errors, observable_ones)):
        assert abs(actual - shots*probability) < (
            6 * math.sqrt(shots * probability * (1-probability)) + 1
        )


@pytest.mark.parametrize("adapter_name", ["clifft", "symft", "xtim", "tsim"])
def test_native_auto_preserves_noisy_counts_across_reused_calls(adapter_name, tmp_path):
    pytest.importorskip(adapter_name)
    path = tmp_path / "native-auto.stim"
    path.write_text(
        "R 0 1\nX_ERROR(0.25) 0\nCX 0 1\nM 0 1\n"
        "DETECTOR rec[-1] rec[-2]\nOBSERVABLE_INCLUDE(0) rec[-2]\n"
    )
    prepared = load_adapter(adapter_name).prepare(
        artifact_path=path,
        workload={"expected_metadata": {"num_detectors": 1},
                  "semantics": {"observable_index": 0, "postselect_all_detectors": True}},
        execution={"job": "survivor-counts", "batch_size": "auto", "options": {}}, seed=7,
    )
    assert prepared.runtime_metadata["compile_seconds"] >= 0
    for seed in (7, 8):
        counts = prepared.sample(16384, seed)
        assert counts.attempted_shots == counts.accepted_shots == 16384
        assert counts.logical_errors / 16384 == pytest.approx(0.25, abs=0.025)


@pytest.mark.parametrize("mode", ["survivor-counts", "records"])
def test_clifft_sampling_plan_preserves_raw_packed_parity_and_subset(tmp_path, mode):
    pytest.importorskip("clifft")
    from clifft_bench.adapters.base import Counts

    path = tmp_path / "subset.stim"
    path.write_text("M 0\nM !1\nDETECTOR rec[-2]\nDETECTOR rec[-1]\n"
                    "OBSERVABLE_INCLUDE(9) rec[-1]\n")
    workload = {
        "semantics": {"observable_index": 9, "postselect_all_detectors": False,
                      "postselection_detector_indices": [0]},
        "expected_metadata": {"num_detectors": 2},
    }
    prepared = load_adapter("clifft").prepare(
        artifact_path=path, workload=workload,
        execution={"job": mode, "batch_size": "auto", "threads": 1},
    )
    result = prepared.sample(37, 102)
    if mode == "survivor-counts":
        assert result == Counts(37, 37, 0, 37)
    else:
        detectors, observables = result
        assert detectors.shape == (37, 1) and (detectors == 2).all()
        assert observables.shape == (37, 2)
        assert (observables[:, 0] == 0).all() and (observables[:, 1] == 2).all()
    execution = prepared.first_call_metadata()
    assert execution["threads"] == execution["shot_workers"] * execution["intra_shot_workers"] == 1
    assert execution["effective_batch_size"] >= 1
    assert prepared.runtime_metadata["peak_active_width"] == 0
    assert isinstance(prepared.runtime_metadata["reconstruction_selected"], bool)


@pytest.mark.parametrize("name", ["clifft", "tsim", "xtim"])
def test_survivor_records_and_counts_use_the_same_mask(tmp_path, name):
    pytest.importorskip(name)
    from clifft_bench.adapters import load_adapter

    path = tmp_path / "reject.stim"
    path.write_text("X_ERROR(0.5) 0 1\nM 0 1\nDETECTOR rec[-2]\nOBSERVABLE_INCLUDE(0) rec[-1]\n")
    workload = {
        "expected_metadata": {"num_detectors": 1},
        "semantics": {"postselect_all_detectors": True, "observable_index": 0},
    }

    def sample(job):
        return load_adapter(name).prepare(
            artifact_path=path, workload=workload,
            execution={"job": job, "batch_size": "auto"}, seed=42,
        ).sample(1024, 43)

    dets, obs = sample("survivor-records")
    counts = sample("survivor-counts")
    assert counts.attempted_shots == 1024
    assert 0 < counts.accepted_shots < 1024
    assert dets.shape == obs.shape == (counts.accepted_shots, 1)
    assert not dets.any()
    assert (obs[:, 0] & 1).sum() == counts.logical_errors
