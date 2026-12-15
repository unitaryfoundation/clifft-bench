import copy
import json
import statistics

import pytest

from clifft_bench.cli import main
from clifft_bench.config import read_toml, repository_root
from clifft_bench.report import (
    _workload_label,
    build_report,
    report_execution,
    review_summary,
    throughput_data,
)
from clifft_bench.results import validate_result, write_json


def test_every_registered_workload_has_a_report_label():
    workloads = read_toml(repository_root() / "workloads.toml")["workloads"]
    for workload in workloads:
        assert _workload_label({"workload": workload}).strip(), workload["id"]


def test_release_reporting_needs_only_one_execution(raw_result, tmp_path, monkeypatch):
    from clifft_bench import config

    def no_checkout(*args, **kwargs):
        raise AssertionError("report must not read current configuration")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, "load_suite", no_checkout)
    monkeypatch.setattr(config, "repository_root", no_checkout)
    write_json(tmp_path / "raw.json", raw_result)
    before = set(tmp_path.iterdir())
    summary = report_execution(tmp_path, check=True)
    assert "1.25×" in summary and "1.1.0rc1" in summary
    assert set(tmp_path.iterdir()) == before
    assert main(["report", str(tmp_path), "--check"]) == 0


@pytest.mark.parametrize("epoch,classification,calibrated", [
    ("aws-m7a-xlarge-ubuntu2404-v1", "official", True),
    ("aws-m7a-4xlarge-ubuntu2404-v1", "official", False),
    ("aws-m7a-xlarge-ubuntu2404-v1", "smoke", False),
])
def test_release_plot_uses_only_its_host_calibration(raw_result, epoch, classification, calibrated):
    plt = pytest.importorskip("matplotlib.pyplot")
    from clifft_bench.report import THEMES, _render_release

    raw_result["campaign"]["hardware_epoch"] = epoch
    raw_result["run"]["classification"] = classification
    report = build_report(raw_result)
    report["release"][0]["ratio"] = 1.005
    _, foreground, grid, colors = THEMES["light"]
    figure = _render_release(report, colors, foreground, grid)
    try:
        axis = figure.axes[0]
        # The band is a vertical span across the full height of the percentage axis.
        bands = [patch for patch in axis.patches if patch.get_height() == 1]
        assert [(p.get_x(), p.get_width()) for p in bands] == ([(-1.1, 2.2)] if calibrated else [])
        marker, = (line for line in axis.lines if line.get_marker() == "o")
        assert marker.get_color() not in colors
    finally:
        plt.close(figure)


@pytest.mark.parametrize("ratios,labels,scale", [
    ((0.981, 1.019), (None, None), "linear"),
    ((0.98, 1.02), ("−2%", "+2%"), "linear"),
    ((0.814, 1.999), ("−19%", "+100%"), "log"),
    ((0.995, 2.0), (None, "2.0×"), "log"),
    ((1.015, 31.32), (None, "31.3×"), "log"),
])
def test_release_labels_preserve_measured_positions(raw_result, ratios, labels, scale):
    plt = pytest.importorskip("matplotlib.pyplot")
    from matplotlib.text import Annotation

    from clifft_bench.report import THEMES, _render_release

    _add_eight_core_cases(raw_result)
    report = build_report(raw_result)
    for pair in report["release"]:
        threads = pair["candidate"]["execution"]["threads_requested"]
        pair["ratio"] = ratios[0 if threads == 1 else 1]
    _, foreground, grid, colors = THEMES["light"]
    figure = _render_release(report, colors, foreground, grid)
    try:
        for axis, ratio, label in zip(figure.axes, ratios, labels, strict=True):
            assert axis.get_xscale() == scale
            marker, = (line for line in axis.lines if line.get_marker() == "o")
            value = ratio if scale == "log" else (ratio - 1) * 100
            assert marker.get_xdata()[0] == pytest.approx(value)
            annotations = [t.get_text() for t in axis.texts if isinstance(t, Annotation)]
            assert annotations == ([] if label is None else [label])
            if label is None:
                assert marker.get_color() not in colors
            else:
                assert marker.get_color() == (colors[0] if ratio > 1 else colors[-1])
    finally:
        plt.close(figure)


def test_current_coverage_without_previous_baseline_has_no_release_ratio(raw_result):
    case = copy.deepcopy(raw_result["cases"][1])
    expected = copy.deepcopy(raw_result["campaign"]["cases"][1])
    case.update(case_id="new-current")
    case["workload"]["id"] = "new-workload"
    expected.update(id="new-current", workload_id="new-workload")
    raw_result["cases"].append(case)
    raw_result["campaign"]["cases"].append(expected)
    validate_result(raw_result)
    report = build_report(raw_result)
    assert len(report["current"]) == 2
    assert report["release"][-1]["ratio"] is None
    assert "baseline: not measured" in review_summary(report)


def test_tool_failures_and_incompatible_absences_remain_visible(raw_result):
    case = copy.deepcopy(raw_result["cases"][1])
    expected = copy.deepcopy(raw_result["campaign"]["cases"][1])
    case.update(
        case_id="peer",
        variant_id="peer",
        status="error",
        error={"phase": "sampling", "type": "WorkerTimeout", "message": "timed out"},
    )
    case["simulator"].update(implementation_id="peer", adapter="symft", name="SymFT")
    expected.update(id="peer", variant_id="peer", implementation_id="peer")
    raw_result["cases"].append(case)
    raw_result["campaign"]["cases"].append(expected)
    raw_result["campaign"]["comparisons"].append(
        {"id": "peers", "baseline_variant": "current", "candidate_variants": ["peer"]}
    )
    extra = copy.deepcopy(raw_result["cases"][1])
    extra.update(case_id="clifft-only")
    extra["workload"].update(id="clifft-only", compatible_adapters=["clifft"])
    definition = copy.deepcopy(raw_result["campaign"]["cases"][1])
    definition.update(id="clifft-only", workload_id="clifft-only")
    raw_result["cases"].append(extra)
    raw_result["campaign"]["cases"].append(definition)
    validate_result(raw_result)
    report = build_report(raw_result)
    summary = review_summary(report)
    assert "candidate: failed" in summary and "candidate: out of scope" in summary
    assert all(p["ratio"] is None for p in report["pairs"] if p["comparison_id"] == "peers")
    assert report["rows"]["peer"]["median_attempted_shots_per_second"] == ""


def test_bulk_and_short_calls_are_separate_report_groups(raw_result):
    for index in range(2):
        case = copy.deepcopy(raw_result["cases"][index])
        expected = copy.deepcopy(raw_result["campaign"]["cases"][index])
        variant = case["variant_id"] + "-bulk"
        case.update(case_id=variant, variant_id=variant)
        expected.update(id=variant, variant_id=variant, shots_per_call=16)
        case["execution"]["shots_per_call"] = 16
        for sample in [case["first_call_warmup"], *case["samples"]]:
            for key in ("attempted_shots", "accepted_shots", "discarded_shots", "logical_errors"):
                sample[key] *= 2
            sample["duration_seconds"] *= 2
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(expected)
    raw_result["campaign"]["comparisons"].append(
        {"id": "bulk", "baseline_variant": "previous-bulk", "candidate_variants": ["current-bulk"]}
    )
    validate_result(raw_result)
    report = build_report(raw_result)
    assert not report["tools"]
    assert {p["candidate"]["execution"]["shots_per_call"] for p in report["release"]} == {8, 16}
    assert {c["variant_id"] for c in report["current"]} == {"current", "current-bulk"}


def test_comparing_two_variants_of_one_build_is_not_a_release_change(raw_result):
    a, b = raw_result["cases"]
    b["simulator"] = a["simulator"].copy()
    b["setup"]["runtime_metadata"]["version"] = a["simulator"]["version"]
    raw_result["campaign"]["cases"][1]["implementation_id"] = b["simulator"]["implementation_id"]
    validate_result(raw_result)
    report = build_report(raw_result)
    assert report["release"] == []
    assert report["tools"][0]["cases"] == {"previous": a, "current": b}


@pytest.mark.parametrize("all_failed", [False, True])
def test_render_all_themes_and_regenerate_stale_csv(raw_result, tmp_path, all_failed):
    pytest.importorskip("matplotlib")
    if all_failed:
        for case in raw_result["cases"]:
            case.update(status="error", error={"phase": "sampling", "type": "WorkerTimeout",
                                              "message": "timed out"})
    write_json(tmp_path / "raw.json", raw_result)
    (tmp_path / "cases.csv").write_text("stale table")
    (tmp_path / "report").mkdir()
    (tmp_path / "report/simulator-throughput.json").write_text("stale widget data")
    report_execution(tmp_path)
    assert ("125.0" in (tmp_path / "cases.csv").read_text()) is not all_failed
    for stem in ("simulator-throughput-survivors", "release-change"):
        for theme in ("light", "dark"):
            path = tmp_path / "report" / f"{stem}-{theme}.png"
            assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    summary = (tmp_path / "report/review.md").read_text()
    assert ("1.25×" in summary) is not all_failed
    if all_failed:
        assert "candidate: failed" in summary
    data = json.loads((tmp_path / "report/simulator-throughput.json").read_text())
    value = data["panels"][0]["rows"][0]["values"][0]
    assert (value["median_attempted_shots_per_second"] is None) is all_failed
    assert value["outcome"] == ("failed" if all_failed else "measured")


@pytest.mark.parametrize("workloads", [1, 12])
def test_figures_cover_every_measurement_and_separate_release_scales(
    raw_result, tmp_path, monkeypatch, workloads,
):
    pytest.importorskip("matplotlib")
    from matplotlib.figure import Figure

    previous, current = raw_result["cases"]
    peer = copy.deepcopy(current)
    peer.update(case_id="peer", variant_id="peer")
    peer["simulator"].update(implementation_id="peer", adapter="symft", name="SymFT")
    peer_contract = copy.deepcopy(raw_result["campaign"]["cases"][1])
    peer_contract.update(id="peer", variant_id="peer", implementation_id="peer")
    originals = [previous, current, peer]
    contracts = [*raw_result["campaign"]["cases"], peer_contract]
    raw_result["cases"], raw_result["campaign"]["cases"] = [], []
    current_rates = []
    for index in range(workloads):
        for original, contract in zip(originals, contracts, strict=True):
            case, declared = copy.deepcopy(original), copy.deepcopy(contract)
            case["case_id"] += f"-{index}"
            case["workload"]["id"] = f"representative-workload-{index}"
            declared.update(id=case["case_id"], workload_id=case["workload"]["id"])
            if case["variant_id"] == "current":
                rate = 22400 if index == 11 else (98 if index % 2 == 0 else 102)
                current_rates.append(rate)
                for sample in case["samples"]:
                    sample["throughput_attempted_shots_per_second"] = rate
                    sample["duration_seconds"] = sample["attempted_shots"] / rate
            raw_result["cases"].append(case)
            raw_result["campaign"]["cases"].append(declared)
    raw_result["campaign"]["comparisons"].append(
        {"id": "peers", "baseline_variant": "current", "candidate_variants": ["peer"]}
    )
    savefig = Figure.savefig
    plotted = []
    inspected = []

    def check_layout(figure, path, **kwargs):
        figure.canvas.draw()
        renderer = figure.canvas.get_renderer()
        if path.name.startswith("release-change"):
            assert len(figure.axes) == 1
            axis = figure.axes[0]
            low, high = axis.get_xlim()
            if workloads <= 11:
                assert axis.get_xscale() == "linear"
                assert -5 < low < -2 < 0 < 2 < high < 5
                assert all(abs(float(line.get_xdata()[0])) <= 50
                           for line in axis.lines if line.get_marker() == "o")
            else:
                assert axis.get_xscale() == "log"
                assert low < 1 < 224 < high
                marks = [float(line.get_xdata()[0]) for line in axis.lines
                         if line.get_marker() == "o"]
                assert len(marks) == workloads
                assert min(marks) < 1 < max(marks)
        else:
            axis = figure.axes[0]
            legend = figure.legends[0]
            assert legend.get_window_extent(renderer).y0 > axis.bbox.y1
            assert legend.get_window_extent(renderer).y1 < (
                figure._suptitle.get_window_extent(renderer).y0
            )
            marks = [line for ax in figure.axes for line in ax.lines
                     if line.get_marker() in ("o", "s")]
            # Every successful value is directly annotated at the plotted position.
            annotated = [text.xy[0] for ax in figure.axes for text in ax.texts
                         if hasattr(text, "xy")]
            assert sorted(annotated) == sorted(float(line.get_xdata()[0]) for line in marks)
            if path.name.endswith("-light.png"):
                plotted.extend(float(line.get_xdata()[0]) for line in marks)
        annotations = [text for axis in figure.axes for text in axis.texts if hasattr(text, "xy")]
        for index, left in enumerate(annotations):
            for right in annotations[index + 1:]:
                assert not left.get_window_extent(renderer).overlaps(
                    right.get_window_extent(renderer)
                )
        inspected.append(path)
        savefig(figure, path, **kwargs)

    monkeypatch.setattr(Figure, "savefig", check_layout)
    write_json(tmp_path / "raw.json", raw_result)
    report_execution(tmp_path)
    assert sorted(plotted) == sorted(current_rates + [125] * workloads)
    summary = (tmp_path / "report/review.md").read_text()
    assert all(path.name in summary for path in inspected)


def test_main_figures_share_selection_without_dropping_detailed_outcomes(raw_result):
    from clifft_bench.report import _release_pairs, _throughput_entries

    report = build_report(raw_result)
    original = report["current"][0]
    for variant, shots, family, parameters in (
        ("clifft-bulk", 256, "coherent-noise-surface-code", {"distance": 5, "rounds": 5}),
        ("clifft-coverage", 8, "msc-performance-proxy", {"distance": 7}),
    ):
        case = copy.deepcopy(original)
        case.update(case_id=variant + family, variant_id=variant)
        case["workload"].update(family=family, parameters=parameters)
        case["execution"]["shots_per_call"] = shots
        report["rows"][case["case_id"]] = report["rows"][original["case_id"]]
        report["current"].append(case)
        report["document"]["cases"].append(case)
        pair = {**report["release"][0], "candidate": case, "candidate_variant": variant}
        report["release"].append(pair)
        report["pairs"].append(pair)
    assert [e["cases"][e["variant"]] for e in _throughput_entries(report)] == [original]
    assert [p["candidate"] for p in _release_pairs(report)] == [original]
    values = [value for panel in throughput_data(report)["panels"]
              for row in panel["rows"] for value in row["values"]]
    assert [value["case_id"] for value in values] == [original["case_id"]]
    summary = review_summary(report)
    assert all(case["case_id"] in summary for case in report["current"])


def test_release_jobs_follow_output_order_within_each_workload(raw_result):
    from clifft_bench.report import _release_pairs

    expected = ("records", "survivor-records", "survivor-counts")
    report = build_report(raw_result)
    pair, = report["release"]
    report["release"] = []
    for i, job in enumerate(reversed(expected)):
        variant = copy.deepcopy(pair)
        variant["candidate"]["variant_id"] = f"variant-{i}"
        variant["candidate"]["execution"]["job"] = job
        report["release"].append(variant)
    assert tuple(p["candidate"]["execution"]["job"] for p in _release_pairs(report)) == expected


def test_future_release_pairs_join_the_shared_thematic_order(raw_result):
    from clifft_bench.report import _release_pairs, _representative, _throughput_entries

    # This is a synthetic campaign: its ordering and rates deliberately disagree
    # with the desired figure order. No list of currently measured pairs is used.
    workloads = [
        ("cult-d3", "magic-state-cultivation", {"distance": 3}, 25),
        ("cult-d5", "magic-state-cultivation", {"distance": 5}, 61),
        ("end-to-end", "magic-state-cultivation-full", {"distance": 5}, 463),
        ("distill-small", "magic-state-distillation", {"code": "[[15,1,3]]"}, 15),
        ("distill-large", "magic-state-distillation", {"code": "large"}, 85),
        ("rm", "reed-muller", {}, 49),
        ("surface", "surface-code-memory", {"distance": 7, "rounds": 7}, 97),
        ("coherent-d3", "coherent-noise-surface-code", {"distance": 3, "rounds": 3}, 17),
        ("coherent-d5", "coherent-noise-surface-code", {"distance": 5, "rounds": 5}, 49),
        ("adder", "prepared-basis-arithmetic", {"bits_per_operand": 16}, 33),
        ("bt27", "code-switching", {}, 27),
        ("bt81", "code-switching", {}, 81),
        ("qv10", "quantum-volume", {"num_qubits": 10}, 10),
        ("qv20", "quantum-volume", {"num_qubits": 20}, 20),
    ]
    missing = {"end-to-end", "bt27", "bt81", "qv10", "qv20"}
    originals = list(zip(raw_result["cases"], raw_result["campaign"]["cases"], strict=True))
    raw_result["cases"], raw_result["campaign"]["cases"] = [], []
    future = []
    for identifier, family, parameters, qubits in reversed(workloads):
        for original, contract in originals:
            case, declared = copy.deepcopy(original), copy.deepcopy(contract)
            case["case_id"] += "-" + identifier
            case["workload"].update(id=identifier, family=family, parameters=parameters)
            case["workload"]["expected_metadata"]["num_qubits"] = qubits
            declared.update(id=case["case_id"], workload_id=identifier)
            if identifier in missing and case["variant_id"] == "previous":
                future.append((case, declared))
                continue
            raw_result["cases"].append(case)
            raw_result["campaign"]["cases"].append(declared)

    def figure_ids():
        report = build_report(raw_result)
        return (
            [_representative(e)["workload"]["id"] for e in _throughput_entries(report)],
            [p["workload_id"] for p in _release_pairs(report)],
        )

    expected = [identifier for identifier, *_ in workloads]
    throughput, release = figure_ids()
    assert throughput == expected
    assert release == [identifier for identifier in throughput if identifier not in missing]
    for case, declared in future:
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(declared)
        missing.remove(case["workload"]["id"])
        throughput, release = figure_ids()
        assert throughput == expected
        assert release == [identifier for identifier in throughput if identifier not in missing]
    # Collection order and measured speed cannot rearrange either figure.
    raw_result["cases"].reverse()
    for index, case in enumerate(raw_result["cases"]):
        for sample in case["samples"]:
            rate = 10 ** (index % 4)
            sample["throughput_attempted_shots_per_second"] = rate
            sample["duration_seconds"] = sample["attempted_shots"] / rate
    assert figure_ids() == (expected, expected)


def test_regeneration_removes_obsolete_pages_but_keeps_unrelated_images(raw_result, tmp_path):
    pytest.importorskip("matplotlib")
    write_json(tmp_path / "raw.json", raw_result)
    destination = tmp_path / "report"
    destination.mkdir()
    stale = destination / "clifft-throughput-2-light.png"
    old_gallery = destination / "clifft-throughput-light.png"
    old_combined = destination / "simulator-throughput-light.png"
    old_inactive_mode = destination / "simulator-throughput-packed-light.png"
    unrelated = destination / "clifft-throughput-notes-light.png"
    stale.write_bytes(b"stale")
    old_gallery.write_bytes(b"stale")
    old_combined.write_bytes(b"stale")
    old_inactive_mode.write_bytes(b"stale")
    unrelated.write_bytes(b"keep")
    report_execution(tmp_path)
    assert not stale.exists()
    assert not old_gallery.exists()
    assert not old_combined.exists()
    assert not old_inactive_mode.exists()
    assert unrelated.read_bytes() == b"keep"


@pytest.fixture
def peer_result(raw_result):
    source = copy.deepcopy(raw_result)
    source["run"].update(id="earlier-peer-run", started_at="2026-01-01T00:00:00+00:00",
                         finished_at="2026-01-01T01:00:00+00:00")
    peer = copy.deepcopy(source["cases"][1])
    peer.update(case_id="peer", variant_id="peer")
    peer["simulator"].update(implementation_id="peer", adapter="symft", name="SymFT")
    expected = copy.deepcopy(source["campaign"]["cases"][1])
    expected.update(id="peer", variant_id="peer", implementation_id="peer")
    source["cases"].append(peer)
    source["campaign"]["cases"].append(expected)
    source["campaign"]["comparisons"].append(
        {"id": "peers", "baseline_variant": "current", "candidate_variants": ["peer"]}
    )
    for case, rate in ((source["cases"][1], 50), (peer, 250)):
        for sample in case["samples"]:
            sample["throughput_attempted_shots_per_second"] = rate
            sample["duration_seconds"] = sample["attempted_shots"] / rate
    validate_result(source)
    return source


def test_peer_reuse_keeps_current_rates_release_pairs_and_sources(raw_result, peer_result):
    before = copy.deepcopy((raw_result, peer_result))
    original = build_report(raw_result)
    report = build_report(raw_result, peer_document=peer_result)
    assert report["pairs"] == original["pairs"]
    assert report["release"] == original["release"]
    assert report["tools"][0]["cases"]["current"] is raw_result["cases"][1]
    assert report["rows"]["current"]["median_attempted_shots_per_second"] == 125
    assert report["rows"]["peer"]["median_attempted_shots_per_second"] == 250
    assert (raw_result, peer_result) == before
    summary = review_summary(report)
    assert peer_result["run"]["id"] in summary
    assert peer_result["run"]["finished_at"] in summary
    identity = peer_result["cases"][-1]["simulator"]
    assert f"| {identity['implementation_id']} | {identity['version']} |" in summary


def test_review_measurements_preserve_zero_missing_and_failed_values(raw_result, peer_result):
    previous, current = raw_result["cases"]
    peer = peer_result["cases"][-1]
    for case, width, compile_s, first_s in (
        (previous, 0, 0, 0.5), (current, None, 1.25, 2.5), (peer, 7, 3.25, 4.5),
    ):
        case["setup"]["runtime_metadata"].update(
            peak_active_width=width, compile_seconds=compile_s,
        )
        case["first_call_warmup"]["duration_seconds"] = first_s
    # Retained samples from a failed case must not become a published rate.
    peer.update(status="error", error={"phase": "sampling", "type": "WorkerTimeout",
                                      "message": "timed out"})
    validate_result(raw_result)
    validate_result(peer_result)
    summary = review_summary(build_report(raw_result, peer_document=peer_result))
    rows = {}
    for line in summary.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 9:
                rows[cells[0]] = cells[1:]
    for case, expected in (
        (previous, ["0", "0.5", "0", "100"]),
        (current, ["1.25", "2.5", "—", "125"]),
        (peer, ["3.25", "4.5", "7", "—"]),
    ):
        assert rows[case["case_id"]] == [case["execution"]["job"],
                                           str(case["execution"]["shots_per_call"]), *expected,
                                           str(case["execution"]["threads_requested"]), "—"]


@pytest.mark.parametrize("section,key,value", [
    ("campaign", "classification", "official"),
    ("campaign", "hardware_epoch", "other-hardware"),
    ("campaign", "reference_host", {"instance_type": "other"}),
    ("campaign", "measurement", {}),
    ("campaign", "resources", {"logical_cpu": 99}),
    ("campaign", "seed", -1),
    ("runner", "cpu_model", "other-CPU"),
    ("runner", "python", "different-Python"),
])
def test_peer_reuse_rejects_incompatible_collection(raw_result, peer_result, section, key, value):
    peer_result[section][key] = value
    with pytest.raises(ValueError, match="incompatible peer"):
        build_report(raw_result, peer_document=peer_result)


@pytest.mark.parametrize("field", ["digest", "selection", "shots_per_call", "job"])
def test_peer_reuse_checks_cross_collection_workload_contract(raw_result, peer_result, field):
    # Change every source case consistently so its internal pairs still agree.
    for case in peer_result["cases"]:
        if field == "digest":
            case["workload"]["artifact"]["sha256"] = "f" * 64
        elif field == "selection":
            case["workload"]["semantics"]["postselect_all_detectors"] = (
                not case["workload"]["semantics"]["postselect_all_detectors"]
            )
        elif field == "job":
            case["execution"][field] = "records"
            case["first_call_warmup"].update(
                packed_output={"observables": [8, 1], "detectors": [8, 0]},
                channel_ones={"observables": [0], "detectors": []},
            )
        else:
            case["execution"][field] *= 2
    with pytest.raises(ValueError, match="incompatible comparison"):
        build_report(raw_result, peer_document=peer_result)


def test_peer_reuse_retains_failures_and_new_workload_absences(raw_result, peer_result):
    peer_result["cases"][-1].update(
        status="error", error={"phase": "sampling", "type": "WorkerTimeout", "message": "timeout"},
    )
    for identifier, adapters in (("new-shared", ["clifft", "symft"]),
                                 ("new-clifft-only", ["clifft"])):
        case = copy.deepcopy(raw_result["cases"][1])
        case.update(case_id=identifier)
        case["workload"].update(id=identifier, compatible_adapters=adapters)
        expected = copy.deepcopy(raw_result["campaign"]["cases"][1])
        expected.update(id=identifier, workload_id=identifier)
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(expected)
    report = build_report(raw_result, peer_document=peer_result)
    from clifft_bench.report import _outcome

    assert report["rows"]["peer"]["median_attempted_shots_per_second"] == ""
    entries = {e["workload_id"]: e for e in report["tools"]}
    for workload, state in (("new-shared", "not measured"), ("new-clifft-only", "out of scope")):
        entry = entries[workload]
        assert _outcome(entry["cases"]["peer"], entry["cases"]["current"],
                        report["variants"]["peer"]) == state


@pytest.mark.parametrize("problem", [
    "collision", "identity-collision", "missing-current", "mixed-primary", "selection", "epoch",
])
def test_peer_reuse_rejects_ambiguous_inputs(raw_result, peer_result, problem):
    if problem == "collision":
        peer_result["cases"][-1]["case_id"] = "current"
    elif problem == "identity-collision":
        peer_result["cases"][-1]["simulator"]["implementation_id"] = "current"
    elif problem == "epoch":
        for source in (raw_result, peer_result):
            source["run"]["classification"] = source["campaign"]["classification"] = "official"
            source["campaign"].pop("hardware_epoch", None)
    elif problem == "missing-current":
        raw_result["cases"][1]["workload"]["id"] = "different-workload"
    elif problem == "mixed-primary":
        raw_result["cases"][1]["simulator"]["adapter"] = "symft"
    else:
        peer_result["run"]["selection"] = "partial"
    with pytest.raises(ValueError):
        build_report(raw_result, peer_document=peer_result)


def test_peer_report_cli_validates_both_sources_without_writing(raw_result, peer_result, tmp_path):
    primary, peers = tmp_path / "primary", tmp_path / "peers"
    primary.mkdir()
    peers.mkdir()
    write_json(primary / "raw.json", raw_result)
    write_json(peers / "raw.json", peer_result)
    assert main(["report", str(primary), "--peer-results", str(peers), "--check"]) == 0
    assert sorted(p.name for p in primary.iterdir()) == ["raw.json"]
    assert sorted(p.name for p in peers.iterdir()) == ["raw.json"]
    peer_result["cases"][-1]["samples"][0]["attempted_shots"] += 1
    write_json(peers / "raw.json", peer_result)
    assert main(["report", str(primary), "--peer-results", str(peers), "--check"]) == 2


def test_peer_render_preserves_release_figures_and_source_files(
    raw_result, peer_result, tmp_path, monkeypatch,
):
    pytest.importorskip("matplotlib")
    from matplotlib.figure import Figure

    primary, peers = tmp_path / "primary", tmp_path / "peers"
    primary.mkdir()
    peers.mkdir()
    write_json(primary / "raw.json", raw_result)
    write_json(peers / "raw.json", peer_result)
    report_execution(primary)
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    savefig = Figure.savefig
    plotted = []

    def inspect(figure, path, **kwargs):
        if path.name.startswith("simulator-throughput"):
            plotted.append(sorted(float(line.get_xdata()[0]) for ax in figure.axes
                                  for line in ax.lines if line.get_marker() in ("o", "s")))
        savefig(figure, path, **kwargs)

    monkeypatch.setattr(Figure, "savefig", inspect)
    report_execution(primary, peer_results=peers)
    assert plotted == [[125, 250], [125, 250]]
    for path, content in before.items():
        if (path.suffix != ".png" and path.name not in ("review.md", "simulator-throughput.json")
                or path.name.startswith("release-change")):
            assert path.read_bytes() == content
    assert not (peers / "cases.csv").exists()


def test_throughput_panel_ranges_are_independent(raw_result):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import _render_throughput

    original = raw_result["cases"][1]
    contract = raw_result["campaign"]["cases"][1]
    raw_result["cases"], raw_result["campaign"]["cases"] = [], []
    raw_result["campaign"]["comparisons"] = []
    settings = [
        ("magic-small", "magic-state-cultivation", {"distance": 3}, 1e6),
        ("magic-large", "magic-state-cultivation", {"distance": 5}, 1e7),
        ("memory", "surface-code-memory", {"distance": 7, "rounds": 7}, 1e4),
        ("arithmetic", "prepared-basis-arithmetic", {"bits_per_operand": 16}, 1e7),
        ("qv", "quantum-volume", {"num_qubits": 20}, 0.1),
    ]
    for identifier, family, parameters, rate in settings:
        case, expected = copy.deepcopy(original), copy.deepcopy(contract)
        case["case_id"] = identifier
        case["workload"].update(id=identifier, family=family, parameters=parameters)
        expected.update(id=identifier, workload_id=identifier)
        for sample in case["samples"]:
            sample["throughput_attempted_shots_per_second"] = rate
            sample["duration_seconds"] = sample["attempted_shots"] / rate
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(expected)

    def inspect():
        report = build_report(raw_result)
        data = throughput_data(report)
        figure = _render_throughput(report, "light")
        try:
            limits, plotted = [], []
            for index, (axis, panel) in enumerate(zip(figure.axes, data["panels"], strict=True)):
                assert axis.get_xscale() == "log"
                assert bool(axis.get_xlabel()) == (index == len(figure.axes) - 1)
                rates = [float(line.get_xdata()[0]) for line in axis.lines
                         if line.get_marker() == "o"]
                low, high = axis.get_xlim()
                assert (low, high) == panel["x_limits"]
                assert rates == [value["median_attempted_shots_per_second"]
                                 for row in panel["rows"] for value in row["values"]
                                 if value["outcome"] == "measured"]
                assert rates and all(low < rate < high for rate in rates)
                plotted.append(rates)
                limits.append((low, high))
            return limits, plotted
        finally:
            plt.close(figure)

    before, plotted = inspect()
    assert plotted == [[1e6, 1e7], [1e4], [1e7], [0.1]]
    for sample in raw_result["cases"][-1]["samples"]:
        sample["throughput_attempted_shots_per_second"] = 1e-8
        sample["duration_seconds"] = sample["attempted_shots"] / 1e-8
    after, changed = inspect()
    assert before[:-1] == after[:-1]
    assert before[-1] != after[-1]
    assert plotted[:-1] == changed[:-1]


def test_throughput_data_preserves_statistics_identities_and_sources(raw_result, peer_result):
    for index, sample in enumerate(peer_result["cases"][-1]["samples"]):
        rate = 100 + index * 10
        sample.update(throughput_attempted_shots_per_second=rate,
                      duration_seconds=sample["attempted_shots"] / rate)
    validate_result(peer_result)
    before = copy.deepcopy((raw_result, peer_result))
    report = build_report(raw_result, peer_document=peer_result)
    data = throughput_data(report)
    assert json.dumps(data, allow_nan=False, sort_keys=True) == json.dumps(
        throughput_data(report), allow_nan=False, sort_keys=True,
    )
    assert (raw_result, peer_result) == before
    row = data["panels"][0]["rows"][0]
    current, peer = row["values"]
    assert current["median_attempted_shots_per_second"] == 125
    assert current["compile_seconds"] == report["rows"]["current"]["compile_seconds"]
    assert current["first_call_warmup_seconds"] == (
        report["rows"]["current"]["first_call_warmup_seconds"]
    )
    assert current["source"] == "primary" and peer["source"] == "peers"
    assert current["case_id"] == raw_result["cases"][1]["case_id"]
    rates = [s["throughput_attempted_shots_per_second"]
             for s in peer_result["cases"][-1]["samples"]]
    assert peer["median_attempted_shots_per_second"] == statistics.median(rates)
    assert peer["mad_attempted_shots_per_second"] == statistics.median(
        abs(rate - statistics.median(rates)) for rate in rates
    )
    assert peer["sample_count"] == len(rates)
    assert peer["high_variability"] and peer["sample_rates"] == rates
    assert not current["high_variability"] and "sample_rates" not in current
    assert peer["shots_per_call"] == peer_result["cases"][-1]["execution"]["shots_per_call"]
    for role, source in (("primary", raw_result), ("peers", peer_result)):
        assert data["sources"][role]["run"]["id"] == source["run"]["id"]
        assert data["sources"][role]["run"]["finished_at"] == source["run"]["finished_at"]
        assert data["sources"][role]["suite_source"] == source["runner"]["suite_source"]
    for series in data["series"]:
        original = report["variants"][series["variant_id"]]
        assert all(original[key] == value for key, value in series["simulator"].items())
    assert row["semantics"] == raw_result["cases"][1]["workload"]["semantics"]
    assert row["artifact_sha256"] == raw_result["cases"][1]["workload"]["artifact"]["sha256"]


def test_throughput_data_preserves_absence_failure_and_partial_run(raw_result, peer_result):
    peer_result["cases"][-1].update(
        status="error", error={"phase": "setup", "type": "WorkerTimeout", "message": "timeout"},
        samples=[], setup=None,
    )
    peer_result["cases"][-1]["execution"].pop("batch_size_effective", None)
    for identifier, adapters in (("unmeasured", ["clifft", "symft"]),
                                 ("unsupported", ["clifft"])):
        case = copy.deepcopy(raw_result["cases"][1])
        case.update(case_id=identifier)
        case["workload"].update(id=identifier, compatible_adapters=adapters)
        expected = copy.deepcopy(raw_result["campaign"]["cases"][1])
        expected.update(id=identifier, workload_id=identifier)
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(expected)
    validate_result(raw_result)
    validate_result(peer_result)
    data = throughput_data(build_report(raw_result, peer_document=peer_result))
    rows = {row["workload_id"]: row for panel in data["panels"] for row in panel["rows"]}
    for identifier, outcome in (("unmeasured", "not measured"), ("unsupported", "out of scope")):
        value = rows[identifier]["values"][-1]
        assert value["outcome"] == outcome
        assert value["source"] is value["case_id"] is None
        assert value["median_attempted_shots_per_second"] is None
        assert value["mad_attempted_shots_per_second"] is None
    failed = rows[peer_result["cases"][-1]["workload"]["id"]]["values"][-1]
    assert failed["outcome"] == "failed" and failed["source"] == "peers"
    assert failed["error"]["phase"] == "setup"
    assert failed["median_attempted_shots_per_second"] is None
    assert failed["mad_attempted_shots_per_second"] is None
    assert failed["batch_size_effective"] is failed["peak_active_width"] is None
    raw_result["run"]["selection"] = "current"
    raw_result["runner"].pop("os_release", None)
    raw_result["runner"].pop("python", None)
    validate_result(raw_result)
    partial = throughput_data(build_report(raw_result))
    assert partial["sources"]["primary"]["host"]["os_release"] is None
    assert partial["sources"]["primary"]["run"]["selection"] == "current"
    assert partial["sources"]["primary"]["run"]["classification"] == (
        raw_result["run"]["classification"]
    )


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_throughput_export_matches_plot_labels_order_and_styles(raw_result, peer_result, theme):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import _render_throughput

    report = build_report(raw_result, peer_document=peer_result)
    data = throughput_data(report)
    figure = _render_throughput(report, theme)
    try:
        markers = {"circle": "o", "square": "s", "diamond": "D", "triangle": "^", "plus": "P"}
        styles = {series["variant_id"]: series for series in data["series"]}
        for panel, axis in zip(data["panels"], figure.axes, strict=True):
            marks = [line for line in axis.lines if line.get_marker() in markers.values()]
            values = [value for row in panel["rows"] for value in row["values"]
                      if value["outcome"] == "measured"]
            assert len(marks) == len(values)
            for mark, value in zip(marks, values, strict=True):
                style = styles[value["variant_id"]]
                assert mark.get_xdata()[0] == value["median_attempted_shots_per_second"]
                assert mark.get_color() == style["colors"][theme]
                assert mark.get_marker() == markers[style["marker"]]
            labels = [text.get_text().replace("\n", " ") for text in axis.texts]
            assert panel["title"].rsplit(" · ", 1)[-1] in labels
            assert all(row["label"] in labels for row in panel["rows"])
    finally:
        plt.close(figure)


def test_both_endpoints_render_separate_panels_from_one_canonical_workload(tmp_path):
    import sys

    pytest.importorskip("matplotlib")

    from test_runner import _write_fixture_suite
    from toml_helpers import write_toml

    from clifft_bench.config import load_suite
    from clifft_bench.runner import run_suite

    path, run, _ = _write_fixture_suite(tmp_path)
    originals = copy.deepcopy(run["cases"])
    for case in originals:
        case["id"] += "-off"
        case["variant_id"] += "-off"
        case["execution"]["job"] = "records"
        run["cases"].append(case)
    run["comparisons"] = [
        {"id": f"tools{suffix}", "baseline_variant": f"fixture-a{suffix}",
         "candidate_variants": [f"fixture-b{suffix}"]} for suffix in ("", "-off")
    ]
    write_toml(path, run)
    output = tmp_path / "result"
    run_suite(load_suite(path), python_executable=sys.executable, output_dir=output)
    report_execution(output)
    for stem in ("simulator-throughput-packed", "simulator-throughput-survivors", "release-change"):
        for theme in ("light", "dark"):
            assert (output / "report" / f"{stem}-{theme}.png").read_bytes().startswith(
                b"\x89PNG\r\n\x1a\n"
            )
    assert not (output / "report/simulator-throughput-light.png").exists()
    data = json.loads((output / "report/simulator-throughput.json").read_text())
    assert len(data["panels"]) == 2
    assert {row["workload_id"] for panel in data["panels"] for row in panel["rows"]} == {
        "tiny-fixture"
    }
    for panel in data["panels"]:
        modes = {row["job"] for row in panel["rows"]}
        assert len(modes) == 1
        assert next(iter(modes)).replace("-", " ").capitalize() in panel["title"]
        assert all(v["outcome"] == "measured" for row in panel["rows"] for v in row["values"])


@pytest.mark.parametrize("mismatch", [None, "shots_per_call", "batch_size", "status", "ambiguous"])
def test_scaling_requires_matched_successful_calls(raw_result, mismatch):
    _add_eight_core_cases(raw_result)
    for multi in raw_result["cases"]:
        if multi["execution"]["threads_requested"] != 8:
            continue
        if mismatch == "status":
            multi.update(status="error", error={"phase": "sampling", "type": "Timeout",
                                               "message": "timeout"})
        elif mismatch in {"shots_per_call", "batch_size"}:
            multi["execution"][mismatch] = 1024
    if mismatch == "ambiguous":
        duplicate = copy.deepcopy(raw_result["cases"][1])
        contract = copy.deepcopy(raw_result["campaign"]["cases"][1])
        duplicate.update(case_id="also-current", variant_id="also-current")
        contract.update(id="also-current", variant_id="also-current")
        raw_result["cases"].append(duplicate)
        raw_result["campaign"]["cases"].append(contract)
    report = build_report(raw_result)
    assert len(report["release"]) == 2
    panels = throughput_data(report)["panels"]
    assert len(panels) == 2
    assert len({row["label"] for panel in panels for row in panel["rows"]}) == 1
    values = {v["threads_requested"]: v for panel in panels for row in panel["rows"]
              for v in row["values"]}
    assert values[1]["eight_core_speedup"] is None
    assert values[8]["eight_core_speedup"] == (None if mismatch else 10)


def _add_eight_core_cases(*sources):
    for source in sources:
        originals = list(zip(source["cases"], source["campaign"]["cases"], strict=True))
        for case, contract in originals:
            multi, definition = copy.deepcopy(case), copy.deepcopy(contract)
            multi.update(case_id=case["case_id"] + "-8c", variant_id=case["variant_id"] + "-8c")
            definition.update(id=multi["case_id"], variant_id=multi["variant_id"])
            multi["execution"].update(threads=8, threads_requested=8)
            definition["execution"]["threads"] = 8
            for sample in multi["samples"]:
                scale = 10 if case["variant_id"] == "current" else 2
                sample["throughput_attempted_shots_per_second"] *= scale
                sample["duration_seconds"] /= scale
            source["cases"].append(multi)
            source["campaign"]["cases"].append(definition)
        source["campaign"]["comparisons"].extend(
            {
                "id": comp["id"] + "-8c",
                "baseline_variant": comp["baseline_variant"] + "-8c",
                "candidate_variants": [v + "-8c" for v in comp["candidate_variants"]],
            }
            for comp in list(source["campaign"]["comparisons"])
        )


@pytest.mark.parametrize("cores", [1, 8])
@pytest.mark.parametrize("fastest, flagged", [(105, False), (105.001, True)])
def test_variability_preserves_measurements_and_gates_scaling(peer_result, cores, fastest, flagged):
    _add_eight_core_cases(peer_result)
    case = next(c for c in peer_result["cases"] if c["case_id"].startswith("peer")
                and c["execution"]["threads_requested"] == cores)
    rates = [100] * len(case["samples"])
    rates[0 if cores == 8 else -1] = fastest
    for sample, rate in zip(case["samples"], rates, strict=True):
        sample.update(throughput_attempted_shots_per_second=rate,
                      duration_seconds=sample["attempted_shots"] / rate)
    report = build_report(peer_result)
    points = {v["threads_requested"]: v for panel in throughput_data(report)["panels"]
              for row in panel["rows"] for v in row["values"] if v["case_id"].startswith("peer")}
    assert points[cores]["outcome"] == "measured"
    assert points[cores]["high_variability"] is flagged
    assert points[cores].get("sample_rates") == (rates if flagged else None)
    assert points[cores]["median_attempted_shots_per_second"] == statistics.median(rates)
    assert (points[8]["eight_core_speedup"] is None) is flagged
    assert report["rows"]["current-8c"]["eight_core_speedup"] == 10
    assert ("†" in review_summary(report)) is flagged


@pytest.mark.parametrize("variable", [False, True])
def test_throughput_marks_only_variable_rates_and_explains_visible_marks(peer_result, variable):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import _render_throughput

    peer = peer_result["cases"][-1]
    if variable:
        sample = peer["samples"][0]
        sample["throughput_attempted_shots_per_second"] *= 2
        sample["duration_seconds"] /= 2
    report = build_report(peer_result)
    figure = _render_throughput(report, "light")
    try:
        marked = [t for axis in figure.axes for t in axis.texts if "†" in t.get_text()]
        notes = [t for t in figure.texts if "†" in t.get_text()]
        assert len(marked) == len(notes) == int(variable)
        if variable:
            assert marked[0].xy[0] == report["rows"]["peer"]["median_attempted_shots_per_second"]
    finally:
        plt.close(figure)


@pytest.mark.parametrize("cores,other", [(1, 8), (8, 1)])
@pytest.mark.parametrize("changed", ["current", "peer"])
def test_peer_speedup_requires_both_budgets_to_pass(raw_result, peer_result, cores, other, changed):
    _add_eight_core_cases(raw_result, peer_result)
    assert build_report(peer_result)["rows"]["peer-8c"]["eight_core_speedup"] == 2
    variant = changed if cores == 1 else changed + "-8c"
    case = next(c for c in peer_result["cases"] if c["variant_id"] == variant)
    for sample in case["samples"]:
        sample["logical_errors"] = sample["accepted_shots"]
    fresh = build_report(peer_result)
    assert fresh["rows"]["peer-8c"]["eight_core_speedup"] is None
    points = {v["threads_requested"]: v for panel in throughput_data(fresh)["panels"]
              for row in panel["rows"] for v in row["values"] if v["case_id"].startswith("peer")}
    assert points[cores]["outcome"] == "disagrees"
    assert points[other]["outcome"] == "measured"
    assert points[8]["eight_core_speedup"] is None
    # Reuse replaces the old Clifft samples, keeping the peer samples.
    reused = build_report(raw_result, peer_document=peer_result)
    assert reused["rows"]["peer-8c"]["eight_core_speedup"] == (2 if changed == "current" else None)


def test_release_and_peer_figures_use_side_by_side_cores_and_omit_peerless_rows(
    raw_result, peer_result,
):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import THEMES, _render_release, _render_throughput

    _add_eight_core_cases(raw_result, peer_result)
    for suffix in ("", "-8c"):
        base_case = next(c for c in raw_result["cases"] if c["variant_id"] == "current" + suffix)
        base_def = next(
            d for d in raw_result["campaign"]["cases"] if d["variant_id"] == "current" + suffix
        )
        peerless = copy.deepcopy(base_case)
        peerless_def = copy.deepcopy(base_def)
        peerless.update(case_id="bt27" + suffix)
        peerless["workload"].update(
            id="bt27-direct", family="code-switching", parameters={},
            compatible_adapters=["clifft"],
        )
        peerless_def.update(id=peerless["case_id"], workload_id="bt27-direct")
        raw_result["cases"].append(peerless)
        raw_result["campaign"]["cases"].append(peerless_def)

    report = build_report(raw_result, peer_document=peer_result)

    # Peerless circuit stays in JSON and review, but is omitted from the peer PNG.
    data = throughput_data(report)
    json_workloads = {row["workload_id"] for panel in data["panels"] for row in panel["rows"]}
    assert "bt27-direct" in json_workloads
    assert "bt27-direct" in review_summary(report)

    _, foreground, grid, colors = THEMES["light"]
    release_fig = _render_release(report, colors, foreground, grid)
    throughput_fig = _render_throughput(report, "light")
    try:
        assert len(release_fig.axes) == 2
        assert [ax.get_title() for ax in release_fig.axes] == ["1 core", "8 cores"]
        assert release_fig.axes[0].get_ylim() == release_fig.axes[1].get_ylim()
        assert release_fig.axes[0].get_xlim() == release_fig.axes[1].get_xlim()
        assert all(ax.get_xscale() == "log" for ax in release_fig.axes)
        # Single row shared across 1 core and 8 cores (not repeated per core count).
        row_labels = [t.get_text() for t in release_fig.axes[0].texts if t.get_ha() == "right"]
        assert row_labels == ["tiny-fixture"]

        assert len(throughput_fig.axes) == 2
        assert [ax.get_title() for ax in throughput_fig.axes] == ["1 core", "8 cores"]
        assert all(ax.get_xlabel() for ax in throughput_fig.axes)
        rendered_texts = [t.get_text() for ax in throughput_fig.axes for t in ax.texts]
        assert "BT27" not in rendered_texts
        assert "tiny-fixture" in rendered_texts
    finally:
        plt.close(release_fig)
        plt.close(throughput_fig)


def test_multiple_configurations_per_workload_render_without_overwriting(raw_result):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import THEMES, _render_release, _render_throughput

    for index in range(2):
        case = copy.deepcopy(raw_result["cases"][index])
        expected = copy.deepcopy(raw_result["campaign"]["cases"][index])
        variant = case["variant_id"] + "-alt"
        case.update(case_id=variant, variant_id=variant)
        expected.update(id=variant, variant_id=variant, shots_per_call=16)
        case["execution"]["shots_per_call"] = 16
        for sample in [case["first_call_warmup"], *case["samples"]]:
            for key in ("attempted_shots", "accepted_shots", "discarded_shots", "logical_errors"):
                sample[key] *= 2
            sample["duration_seconds"] *= 2
        if case["variant_id"] == "current-alt":
            for sample in case["samples"]:
                sample["throughput_attempted_shots_per_second"] = 250.0
                sample["duration_seconds"] = sample["attempted_shots"] / 250.0
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(expected)
    raw_result["campaign"]["comparisons"].append(
        {"id": "alt", "baseline_variant": "previous-alt", "candidate_variants": ["current-alt"]}
    )
    validate_result(raw_result)
    report = build_report(raw_result)

    _, foreground, grid, colors = THEMES["light"]
    release_fig = _render_release(report, colors, foreground, grid)
    throughput_fig = _render_throughput(report, "light")
    try:
        release_marks = [
            float(line.get_xdata()[0]) for line in release_fig.axes[0].lines
            if line.get_marker() == "o"
        ]
        assert sorted(release_marks) == [1.25, 2.5]
        release_labels = [t.get_text() for t in release_fig.axes[0].texts if t.get_ha() == "right"]
        assert release_labels == ["tiny-fixture · 8 shots", "tiny-fixture · 16 shots"]

        throughput_marks = [
            float(line.get_xdata()[0]) for line in throughput_fig.axes[0].lines
            if line.get_marker() == "o"
        ]
        assert sorted(throughput_marks) == [125.0, 250.0]
        throughput_labels = [
            t.get_text() for t in throughput_fig.axes[0].texts if t.get_ha() == "right"
        ]
        assert throughput_labels == ["tiny-fixture · 8 shots", "tiny-fixture · 16 shots"]
    finally:
        plt.close(release_fig)
        plt.close(throughput_fig)


def test_peer_figure_omits_rows_with_only_unmeasured_peers(raw_result, peer_result):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import _render_throughput

    new_case = copy.deepcopy(raw_result["cases"][1])
    new_case.update(case_id="new-shared")
    new_case["workload"].update(id="new-shared", compatible_adapters=["clifft", "symft"])
    new_contract = copy.deepcopy(raw_result["campaign"]["cases"][1])
    new_contract.update(id="new-shared", workload_id="new-shared")
    raw_result["cases"].append(new_case)
    raw_result["campaign"]["cases"].append(new_contract)

    report = build_report(raw_result, peer_document=peer_result)
    data = throughput_data(report)
    json_workloads = {row["workload_id"] for panel in data["panels"] for row in panel["rows"]}
    assert "new-shared" in json_workloads
    assert "new-shared" in review_summary(report)

    figure = _render_throughput(report, "light")
    try:
        rendered = [t.get_text() for ax in figure.axes for t in ax.texts]
        assert "new-shared" not in rendered
        assert not any("not measured" in text for text in rendered)
        assert "tiny-fixture" in rendered
    finally:
        plt.close(figure)


def test_single_column_figures_display_core_budget(raw_result):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import THEMES, _render_release, _render_throughput

    for case, contract in zip(raw_result["cases"], raw_result["campaign"]["cases"], strict=True):
        case["execution"].update(threads=8, threads_requested=8)
        contract["execution"]["threads"] = 8

    report = build_report(raw_result)
    _, foreground, grid, colors = THEMES["light"]
    release_fig = _render_release(report, colors, foreground, grid)
    throughput_fig = _render_throughput(report, "light")
    try:
        for fig in (release_fig, throughput_fig):
            assert [ax.get_title() for ax in fig.axes] == ["8 cores"]
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            title_box = fig.axes[0].title.get_window_extent(renderer)
            assert not title_box.overlaps(fig._suptitle.get_window_extent(renderer))
            if fig.legends:
                assert not title_box.overlaps(fig.legends[0].get_window_extent(renderer))
    finally:
        plt.close(release_fig)
        plt.close(throughput_fig)


def test_release_figure_pairs_baseline_configs_across_cores_regardless_of_order(raw_result):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import THEMES, _render_release

    # Compare the same current candidate against two previous baseline configurations
    # (scheduled and default) at 1 and 8 cores, reversing declaration order at 8 cores.
    prev_base, cur_base = copy.deepcopy(raw_result["cases"])
    prev_def, cur_def = copy.deepcopy(raw_result["campaign"]["cases"])
    raw_result["cases"], raw_result["campaign"]["cases"] = [], []
    raw_result["campaign"]["comparisons"] = []

    def add_case(template, contract, variant_id, threads, rate, options):
        case, definition = copy.deepcopy(template), copy.deepcopy(contract)
        case.update(case_id=variant_id, variant_id=variant_id)
        definition.update(id=variant_id, variant_id=variant_id)
        case["execution"].update(threads=threads, threads_requested=threads, options=options)
        definition["execution"].update(threads=threads, options=options)
        for sample in case["samples"]:
            sample["throughput_attempted_shots_per_second"] = rate
            sample["duration_seconds"] = sample["attempted_shots"] / rate
        raw_result["cases"].append(case)
        raw_result["campaign"]["cases"].append(definition)

    sched_opt = {"scheduler": {"enabled": True}}
    default_opt = {}
    # 1 core: scheduled ratio = 200/100 = 2.0, default ratio = 200/50 = 4.0
    add_case(prev_base, prev_def, "prev-scheduled", 1, 100.0, sched_opt)
    add_case(prev_base, prev_def, "prev-default", 1, 50.0, default_opt)
    add_case(cur_base, cur_def, "clifft-current", 1, 200.0, default_opt)
    # 8 cores: scheduled ratio = 1200/400 = 3.0, default ratio = 1200/200 = 6.0
    add_case(prev_base, prev_def, "prev-default-8c", 8, 200.0, default_opt)
    add_case(prev_base, prev_def, "prev-scheduled-8c", 8, 400.0, sched_opt)
    add_case(cur_base, cur_def, "clifft-current-8c", 8, 1200.0, default_opt)

    raw_result["campaign"]["comparisons"] = [
        {"id": "vs-sched-1c", "baseline_variant": "prev-scheduled",
         "candidate_variants": ["clifft-current"]},
        {"id": "vs-default-1c", "baseline_variant": "prev-default",
         "candidate_variants": ["clifft-current"]},
        # Reversed order at 8 cores: default first, scheduled second.
        {"id": "vs-default-8c", "baseline_variant": "prev-default-8c",
         "candidate_variants": ["clifft-current-8c"]},
        {"id": "vs-sched-8c", "baseline_variant": "prev-scheduled-8c",
         "candidate_variants": ["clifft-current-8c"]},
    ]

    report = build_report(raw_result)
    _, foreground, grid, colors = THEMES["light"]
    figure = _render_release(report, colors, foreground, grid)
    try:
        ax_1c, ax_8c = figure.axes
        row_labels = [
            " ".join(t.get_text().split()) for t in ax_1c.texts if t.get_ha() == "right"
        ]
        assert row_labels == [
            "tiny-fixture · vs prev-scheduled",
            "tiny-fixture · vs prev-default",
        ]
        by_y_1c = {
            float(line.get_ydata()[0]): float(line.get_xdata()[0])
            for line in ax_1c.lines if line.get_marker() == "o"
        }
        by_y_8c = {
            float(line.get_ydata()[0]): float(line.get_xdata()[0])
            for line in ax_8c.lines if line.get_marker() == "o"
        }
        ys = sorted(by_y_1c)
        assert sorted(by_y_8c) == ys
        # Row 0 (vs prev-scheduled): 1c=2.0x paired with 8c=3.0x
        # Row 1 (vs prev-default):   1c=4.0x paired with 8c=6.0x
        assert (by_y_1c[ys[0]], by_y_8c[ys[0]]) == (2.0, 3.0)
        assert (by_y_1c[ys[1]], by_y_8c[ys[1]]) == (4.0, 6.0)
    finally:
        plt.close(figure)


def test_reused_peer_is_checked_against_new_clifft(raw_result, peer_result):
    for case in raw_result["cases"]:
        for sample in case["samples"]:
            sample.update(attempted_shots=10000, accepted_shots=10000,
                          discarded_shots=0, logical_errors=10000)
    report = build_report(raw_result, peer_document=peer_result)
    data = throughput_data(report)
    value = next(v for p in data["panels"] for r in p["rows"] for v in r["values"]
                 if v["source"] == "peers")
    assert value["outcome"] == "disagrees"
    assert value["median_attempted_shots_per_second"] is None
    assert "observable" in value["disagreement"]
    assert report["release"][0]["ratio"] is not None


def test_reuse_excludes_previous_release(raw_result, peer_result):
    peer_result["cases"][1]["simulator"]["version"] = "0.9.0rc1"
    with pytest.raises(ValueError, match="same Clifft release"):
        build_report(raw_result, peer_document=peer_result)


def test_coverage_counts_only_fresh_eligible_pairs(raw_result, peer_result):
    fresh, = throughput_data(build_report(peer_result))["coverage"]
    assert fresh["measured"] == 1 and fresh["wins"] == 0
    for sample in peer_result["cases"][-1]["samples"]:
        sample["throughput_attempted_shots_per_second"] = 1
    faster, = throughput_data(build_report(peer_result))["coverage"]
    assert faster["wins"] == faster["measured"] == 1
    reused, = throughput_data(build_report(raw_result, peer_document=peer_result))["coverage"]
    assert reused["wins"] is None and reused["measured"] == 1
    for sample in peer_result["cases"][-1]["samples"]:
        sample["logical_errors"] = sample["accepted_shots"]
    flagged, = throughput_data(build_report(peer_result))["coverage"]
    assert flagged["disagrees"] == 1 and flagged["measured"] == flagged["wins"] == 0


@pytest.mark.parametrize("adapter", ["tsim", "xtim"])
def test_coverage_identifies_derived_counts(peer_result, adapter):
    peer_result["cases"][-1]["simulator"].update(adapter=adapter, name=adapter)
    data = throughput_data(build_report(peer_result))
    row, = data["coverage"]
    point = next(v for panel in data["panels"] for r in panel["rows"]
                 for v in r["values"] if v["case_id"] == "peer")
    assert point["count_method"] == "derived"
    assert point["count_method"] in row["peer"]


@pytest.mark.parametrize("adapter", ["tsim", "xtim", "symft"])
def test_counts_legend_matches_coverage(peer_result, adapter):
    pytest.importorskip("matplotlib")
    import matplotlib.pyplot as plt

    from clifft_bench.report import _render_throughput

    peer_result["cases"][-1]["simulator"].update(adapter=adapter, name=adapter)
    report = build_report(peer_result)
    row, = throughput_data(report)["coverage"]
    figure = _render_throughput(report, "light", job="survivor-counts")
    try:
        assert row["peer"] in [t.get_text() for t in figure.legends[0].get_texts()]
    finally:
        plt.close(figure)


@pytest.mark.parametrize("variant", ["current", "peer"])
def test_coverage_counts_failure_on_either_side_of_pair(peer_result, variant):
    case = next(c for c in peer_result["cases"] if c["variant_id"] == variant)
    case.update(status="error", error={"phase": "sampling", "type": "Timeout", "message": "slow"})
    row, = throughput_data(build_report(peer_result))["coverage"]
    assert row["failed"] == 1
    assert row["wins"] == row["measured"] == 0
