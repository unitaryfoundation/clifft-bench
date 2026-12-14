"""CPU Tsim active-statevector sampling with a continuous seeded stream."""

from __future__ import annotations

import os
import time
from importlib.metadata import version
from pathlib import Path

from clifft_bench.adapters.base import JOBS, Adapter, Counts, PreparedAdapter, Sample
from clifft_bench.selection import detector_mask

MAX_BATCH_SIZE = 65536


class _PreparedTsim(PreparedAdapter):
    def __init__(self, sampler, *, batch, postselect, observable, metadata, selection=None):
        import numpy as np

        self._sampler = sampler
        self._batch = batch
        self._observable = observable
        self._mask = np.ones(sampler.circuit.num_detectors, dtype=bool) if postselect else None
        if postselect and selection is not None:
            self._mask = np.asarray(selection, dtype=bool)
        self.runtime_metadata = metadata

    def sample(self, shots: int, seed: int) -> Sample:
        # Tsim exposes a seed at compilation, not per call. Never replay or
        # recompile the sampler inside a repetition; the call seed is an audit ID.
        del seed
        import numpy as np

        if shots < 1:
            raise ValueError("Tsim shots per call must be positive")
        detectors, observables = self._sampler.sample(
            shots=shots,
            batch_size=min(self._batch, shots) if self._batch is not None else None,
            separate_observables=True,
            bit_packed=True,
            use_detector_reference_sample=False,
            use_observable_reference_sample=False,
            postselection_mask=self._mask,
        )
        if self._mask is None or self._observable is None:
            return detectors, observables
        accepted = len(observables)
        if (
            detectors.shape != (accepted, (self.runtime_metadata["num_detectors"] + 7) // 8)
            or observables.shape != (accepted, (self.runtime_metadata["num_observables"] + 7) // 8)
            or detectors.dtype != np.uint8 or observables.dtype != np.uint8
            or not 0 <= accepted <= shots
        ):
            raise RuntimeError("Tsim returned inconsistent detector/observable rows")
        # Native postselection returns survivors only, including an empty array
        # when every attempted shot is rejected. The denominator remains shots.
        errors = int(np.count_nonzero(
            observables[:, self._observable // 8] & (1 << (self._observable % 8))
        ))
        return Counts(shots, accepted, shots - accepted, errors)


class TsimAdapter(Adapter):
    name = "tsim"
    supported_threads = (1, 8)
    supported_jobs = JOBS

    def prepare(
        self, *, artifact_path: Path, workload: dict, execution: dict, seed: int = 0
    ) -> PreparedAdapter:
        requested_threads = self.validate_execution(execution, workload)
        # NUMBA_NUM_THREADS must be set before import: limiting BLAS/OpenMP
        # alone does not constrain Numba's independent thread pool.
        if os.environ.get("NUMBA_NUM_THREADS") != str(requested_threads):
            raise ValueError(
                f"Tsim requires NUMBA_NUM_THREADS={requested_threads} before importing numba"
            )
        import numba
        import tsim

        threads = numba.get_num_threads()
        if threads != requested_threads:
            raise RuntimeError(
                f"Tsim requires {requested_threads} effective Numba threads, got {threads}"
            )
        semantics = workload["semantics"]
        batch = None if execution["batch_size"] == "auto" else int(execution["batch_size"])
        if batch is not None and batch > MAX_BATCH_SIZE:
            raise ValueError("Tsim requires batch_size in [1, 65536]")
        text = artifact_path.read_text()
        started = time.perf_counter()
        circuit = tsim.Circuit(text)
        selection = detector_mask(semantics, circuit.num_detectors)
        observable = int(semantics["observable_index"])
        if not 0 <= observable < circuit.num_observables:
            raise ValueError("observable index is outside the circuit")
        parse_seconds = time.perf_counter() - started
        started = time.perf_counter()
        sampler = circuit.compile_detector_sampler(
            strategy="active_statevector", device="cpu", seed=seed
        )
        compile_seconds = time.perf_counter() - started
        stats = sampler.stats
        metadata = {
            "name": "tsim", "version": version("bloqade-tsim"), "threads": threads,
            "precision": "complex-fp64", "reference_convention": "raw-record-parity",
            "sampling_backend": "active_statevector", "trajectory_sharing": True,
            "batch_enabled": None if batch is None else batch > 1, "effective_batch_size": batch,
            "batch_parameter": "statevector-batch-shots",
            "batch_size_applicable": bool(stats.component_widths),
            "seed_policy": "continuous-stream-seeded-at-prepare",
            "initial_seed": seed,
            "record_materialization": "bit-packed-detectors-and-observables",
            "parse_seconds": parse_seconds, "compile_seconds": parse_seconds + compile_seconds,
            "peak_active_width": stats.active_width,
            "statevector_component_widths": stats.component_widths,
            "device": stats.device,
            "jit_cache_policy": "upstream-numba-disk-cache; no-harness-cache-clearing",
            **{key: getattr(circuit, key) for key in (
                "num_qubits", "num_measurements", "num_detectors", "num_observables"
            )},
        }
        return _PreparedTsim(
            sampler, batch=batch, postselect=execution["job"] != "records",
            selection=selection if "postselection_detector_indices" in semantics else None,
            observable=observable if execution["job"] == "survivor-counts" else None,
            metadata=metadata,
        )
