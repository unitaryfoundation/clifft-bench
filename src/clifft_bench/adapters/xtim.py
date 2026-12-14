"""Exact xtim detector sampling with a worker-local plan cache."""

from __future__ import annotations

import os
import re
import time
from pathlib import Path

from clifft_bench.adapters.base import (
    JOBS,
    Adapter,
    Counts,
    PreparedAdapter,
    Sample,
)
from clifft_bench.selection import detector_mask


class _PreparedXtim(PreparedAdapter):
    def __init__(self, sampler, observable, mask, threads, metadata):
        self._sampler = sampler
        self._observable = observable
        self._mask = mask
        self._threads = threads
        self.runtime_metadata = metadata
        self._options = (
            {"status": False, "compute_cspace": False}
            if metadata["sampling_backend"] == "xdem" else {}
        )

    def first_call_metadata(self) -> dict:
        if self.runtime_metadata["sampling_backend"] == "xdem":
            return {}  # XDEM does not expose an effective thread count.
        plan = self._sampler.record_report()["threads"]
        if plan["requested"] != self._threads or not 1 <= plan["effective"] <= self._threads:
            raise ValueError(f"xtim returned an invalid thread plan: {plan}")
        return {"threads": plan["effective"]}

    def sample(self, shots: int, seed: int) -> Sample:
        import numpy as np

        if shots < 1:
            raise ValueError("xtim shots per call must be positive")
        result = self._sampler.sample(
            shots, seed=seed, threads=self._threads, postselect=self._mask, **self._options
        )
        if self._mask is None:
            return result
        dets, obs, counts = result
        kept = counts["passed"]
        if (counts["attempts"] != shots or kept != len(dets) or kept != len(obs)
                or kept + counts["discarded"] != shots
                or not 0 <= counts["early"] <= counts["discarded"]):
            raise RuntimeError(f"xtim returned inconsistent postselection counts: {counts}")
        if self._observable is None:
            return dets, obs
        errors = np.count_nonzero(obs[:, self._observable // 8] & (1 << (self._observable % 8)))
        return Counts(shots, kept, shots - kept, int(errors))


class XtimAdapter(Adapter):
    name = "xtim"
    supported_jobs = JOBS
    supported_threads = (1, 8)

    def validate_execution(self, execution, workload):
        threads = super().validate_execution(execution, workload)
        if execution["batch_size"] != "auto":
            raise ValueError('xtim requires batch_size="auto"')
        return threads

    def prepare(
        self, *, artifact_path: Path, workload: dict, execution: dict, seed: int = 0
    ) -> PreparedAdapter:
        threads = self.validate_execution(execution, workload)
        import numpy as np
        import stim
        import xtim

        semantics = workload["semantics"]
        postselect = execution["job"] != "records"
        text = artifact_path.read_text()
        started = time.perf_counter()
        circuit = xtim.Circuit(text)
        parse_seconds = time.perf_counter() - started
        if circuit.num_expectations:
            raise ValueError("PAULI_EXPECTATION is outside the detector/observable contract")
        observable = int(semantics["observable_index"])
        if not 0 <= observable < circuit.num_observables:
            raise ValueError("observable index is outside the circuit")
        mask = None
        if postselect:
            selected = detector_mask(semantics, circuit.num_detectors)
            mask = np.zeros(circuit.num_detectors, dtype=bool)
            if selected:
                mask[:] = selected
        # xtim inserts ancillas for MPP. Count input qubits on the layout only.
        layout = stim.Circuit(re.sub(r"(?m)^(T_DAG|T|CCZ)\b", "I", text))
        started = time.perf_counter()
        try:
            model = circuit.detector_error_model_text(format="xdem")
        except xtim.XtimDemError:
            backend = "twirl"
            sampler = xtim.compile_twirl_sampler(text, p_factor=1.0, selfcheck=0)
        else:
            backend = "xdem"
            sampler = xtim.XdemSampler(model)
        compile_seconds = parse_seconds + time.perf_counter() - started
        metadata = {
            "name": "xtim",
            "version": xtim.__version__,
            "threads": None,
            "precision": "complex-fp64",
            "reference_convention": "reference-relative",
            "batch_enabled": None,
            "effective_batch_size": None,
            "seed_policy": "per-call",
            "sampling_backend": backend,
            "max_state_bytes": int(os.environ.get("XTIM_MAX_STATE_BYTES", 0)) or None,
            "compile_seconds": compile_seconds,
            "num_qubits": layout.num_qubits,
            "native_num_qubits": circuit.num_qubits,
            "num_detectors": circuit.num_detectors,
            "num_observables": circuit.num_observables,
            "num_measurements": circuit.num_measurements,
        }
        return _PreparedXtim(
            sampler,
            observable if execution["job"] == "survivor-counts" else None,
            mask,
            threads,
            metadata,
        )
