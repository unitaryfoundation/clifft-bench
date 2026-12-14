"""Clifft CPU sampling with the compiler and endpoints of each measured release."""

from __future__ import annotations

import json
import time
from importlib.metadata import distribution
from pathlib import Path
from typing import Any

from clifft_bench.adapters._shared import verify_source_installation
from clifft_bench.adapters.base import JOBS, Adapter, Counts, PreparedAdapter, Sample
from clifft_bench.selection import detector_mask


class _PreparedClifft(PreparedAdapter):
    def __init__(
        self,
        clifft: Any,
        program: Any,
        observable_index: int | None,
        runtime_metadata: dict[str, Any],
        batch_size: int | str,
        threads: int = 1,
        *, survivor_records: bool = False,
    ) -> None:
        self._clifft = clifft
        self._program = program
        self._observable_index = observable_index
        self._batch_size = batch_size
        self._threads = threads
        self._survivor_records = survivor_records
        self.runtime_metadata = runtime_metadata

    def _counts(self, result) -> Counts:
        return Counts(
            attempted_shots=int(result.total_shots),
            accepted_shots=int(result.passed_shots),
            discarded_shots=int(result.discards),
            logical_errors=int(result.observable_ones[self._observable_index]),
        )

    def sample(self, shots: int, seed: int) -> Sample:
        if self._observable_index is not None:
            result = self._clifft.sample_survivors(
                self._program, shots, seed=seed, threads=self._threads,
                keep_records=False, batch_size=self._batch_size,
            )
            self._execution = result.execution
            return self._counts(result)
        sample = self._clifft.sample_survivors if self._survivor_records else self._clifft.sample
        result = sample(
            self._program, shots, seed=seed, threads=self._threads, batch_size=self._batch_size,
            keep_records="syndromes", bit_packed=True,
        )
        self._execution = result.execution
        return result.detectors, result.observables

    def first_call_metadata(self) -> dict:
        execution = self._execution
        threads = execution.shot_workers * execution.intra_shot_workers
        if not 1 <= threads <= self._threads:
            raise ValueError("Clifft execution exceeded its thread budget or reported no workers")
        return {
            "threads": threads,
            "shot_workers": execution.shot_workers,
            "intra_shot_workers": execution.intra_shot_workers,
            "sampling_backend": execution.executor,
            "trajectory_sharing": execution.sharing,
            "effective_batch_size": execution.batch_size,
            "batch_enabled": execution.batch_size > 1,
        }


class ClifftAdapter(Adapter):
    name = "clifft"
    supported_threads = (1, 8)
    supported_jobs = JOBS

    def verify_installation(self, *, expected_commit: str, source_url: str) -> dict[str, Any]:
        installed = distribution("clifft")
        direct_url = json.loads(installed.read_text("direct_url.json") or "{}")
        # Release wheels retain their existing version check. Development builds
        # and VCS installs must prove the full source identity, not just a short hash.
        if ".dev" in installed.version or "vcs_info" in direct_url:
            return verify_source_installation(
                "clifft", expected_commit=expected_commit, source_url=source_url
            )
        return {}

    def prepare(
        self, *, artifact_path: Path, workload: dict, execution: dict, seed: int = 0
    ) -> PreparedAdapter:
        threads = self.validate_execution(execution, workload)
        import clifft

        postselect = execution["job"] != "records"
        mask = []
        if postselect:
            mask = detector_mask(
                workload["semantics"], workload["expected_metadata"]["num_detectors"]
            )
        text = artifact_path.read_text()
        started = time.perf_counter()
        program = clifft.compile(text, postselection_mask=mask)
        compile_seconds = time.perf_counter() - started
        counts = execution["job"] == "survivor-counts"
        plan = program.sampling_plan(keep_records=False if counts else "syndromes")
        metadata = {
            "name": self.name,
            "version": clifft.version(),
            "precision": "complex-fp64",
            "reference_convention": "raw-record-parity",
            "threads": None,
            "batch_enabled": None,
            "effective_batch_size": None,
            "peak_active_width": plan.peak_active_width,
            "reconstruction_selected": plan.reconstruction_selected,
            "compile_seconds": compile_seconds,
            "cpu_baseline": clifft.CPU_BASELINE,
            **{key: getattr(program, key) for key in (
                "num_qubits", "num_measurements", "num_detectors", "num_observables"
            )},
        }
        return _PreparedClifft(
            clifft, program, workload["semantics"]["observable_index"] if counts else None,
            metadata, execution["batch_size"], threads,
            survivor_records=execution["job"] == "survivor-records",
        )
