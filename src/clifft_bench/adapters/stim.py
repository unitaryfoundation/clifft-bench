"""Stim's compiled circuit detector sampler, returning native packed records."""

from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any

from clifft_bench.adapters.base import Adapter, PreparedAdapter, Sample


class _PreparedStim(PreparedAdapter):
    def __init__(self, circuit: Any, *, seed: int):
        import stim

        started = time.perf_counter()
        self._sampler = circuit.compile_detector_sampler(seed=seed)
        compile_seconds = time.perf_counter() - started
        self.runtime_metadata = {
            "name": "stim",
            "version": stim.__version__,
            "threads": 1,
            "precision": "binary-stabilizer",
            "reference_convention": "reference-relative",
            "batch_enabled": None,
            "effective_batch_size": None,
            "batch_parameter": "native-detector-sampler",
            "seed_policy": "continuous-stream-seeded-at-prepare",
            "initial_seed": seed,
            "compile_seconds": compile_seconds,
            "record_materialization": "bit-packed-detectors-and-observables",
            "sampling_backend": "compiled-circuit-detector-sampler",
            "native_extensions": sorted(m for m in sys.modules if m.startswith("stim._stim_")),
            "num_qubits": circuit.num_qubits,
            "num_measurements": circuit.num_measurements,
            "num_detectors": circuit.num_detectors,
            "num_observables": circuit.num_observables,
        }

    def sample(self, shots: int, seed: int) -> Sample:
        del seed  # The persistent sampler owns the RNG stream.
        return self._sampler.sample(shots, separate_observables=True, bit_packed=True)


class StimAdapter(Adapter):
    name = "stim"
    supported_jobs = ("records",)

    def validate_execution(self, execution: dict[str, Any], workload: dict[str, Any]) -> int:
        threads = super().validate_execution(execution, workload)
        if execution["batch_size"] != "auto":
            raise ValueError('Stim requires batch_size="auto"; '
                             'its sampler has no batch-size control')
        return threads

    def prepare(
        self, *, artifact_path: Path, workload: dict[str, Any], execution: dict[str, Any],
        seed: int = 0,
    ) -> PreparedAdapter:
        self.validate_execution(execution, workload)
        import stim

        text = artifact_path.read_text()
        started = time.perf_counter()
        circuit = stim.Circuit(text)
        parse_seconds = time.perf_counter() - started
        observable = int(workload["semantics"]["observable_index"])
        if not 0 <= observable < circuit.num_observables:
            raise ValueError("observable index is outside the circuit")
        prepared = _PreparedStim(circuit, seed=seed)
        prepared.runtime_metadata["compile_seconds"] += parse_seconds
        return prepared
