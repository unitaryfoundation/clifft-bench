"""Line-oriented worker used to isolate simulator Python environments."""

from __future__ import annotations

import json
import os
import resource
import signal
import sys
import time
import traceback
from collections import defaultdict
from contextlib import contextmanager, redirect_stdout
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any, Iterator, TextIO

from clifft_bench.adapters import load_adapter
from clifft_bench.adapters.base import Sample, sample_evidence
from clifft_bench.system import (
    apply_address_space_limit,
    apply_affinity,
    thread_environment,
    utc_now,
)


class WorkerTimeout(TimeoutError):
    pass


_PROTOCOL_STREAM: TextIO | None = None


@contextmanager
def deadline(seconds: float) -> Iterator[None]:
    if not hasattr(signal, "SIGALRM") or seconds <= 0:
        yield
        return

    def expired(_signum: int, _frame: Any) -> None:
        raise WorkerTimeout(f"preparation exceeded {seconds:g} seconds")

    previous = signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def emit(message: dict[str, Any]) -> None:
    stream = _PROTOCOL_STREAM or sys.stdout
    stream.write(json.dumps(message, separators=(",", ":")) + "\n")
    stream.flush()


def isolate_protocol_stream() -> None:
    """Keep JSON on a private fd and send all Python/native stdout to stderr."""
    global _PROTOCOL_STREAM
    protocol_fd = os.dup(sys.stdout.fileno())
    _PROTOCOL_STREAM = os.fdopen(
        protocol_fd,
        "w",
        buffering=1,
        encoding=sys.stdout.encoding or "utf-8",
        closefd=True,
    )
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())


def timed_sample(prepared: Any, shots: int, seed: int) -> tuple[Sample, float]:
    started = time.perf_counter()
    with redirect_stdout(sys.stderr):
        counts = prepared.sample(shots, seed)
    return counts, time.perf_counter() - started


def channel_ones(sample, metadata: dict) -> dict[str, list[int]]:
    """Sum each packed bit once outside timing, bounding the unpacked workspace."""
    import numpy as np

    counts = {}
    for name, rows in zip(("detectors", "observables"), sample, strict=True):
        width = metadata[f"num_{name}"]
        total = np.zeros(width, dtype=np.uint64)
        for start in range(0, len(rows), 1024):
            bits = np.unpackbits(rows[start:start + 1024], axis=1, count=width, bitorder="little")
            total += bits.sum(axis=0)
        counts[name] = total.tolist()
    return counts


def aggregate_sample(
    prepared: Any,
    *,
    shots_per_call: int,
    min_seconds: float,
    seed: int,
    job: str,
    max_api_calls: int,
) -> dict[str, Any]:
    total = {"attempted_shots": 0}
    if job == "survivor-counts":
        total.update(accepted_shots=0, discarded_shots=0, logical_errors=0)
    packed_output = None
    calls = 0
    elapsed = 0.0
    adapter_timing_totals: dict[str, float] = defaultdict(float)
    started_at = utc_now()
    while calls == 0 or elapsed < min_seconds:
        if calls >= max_api_calls:
            raise RuntimeError(
                f"sample exceeded its non-overlapping seed range of {max_api_calls} calls"
            )
        sample, duration = timed_sample(prepared, shots_per_call, seed + calls)
        evidence = sample_evidence(sample, shots=shots_per_call, job=job,
                                   metadata=prepared.runtime_metadata)
        del sample  # Release output outside the next timed native call.
        for key in total:
            total[key] += evidence[key]
        if "packed_output" in evidence:
            if packed_output is None:
                packed_output = evidence["packed_output"]
            else:
                for key, shape in packed_output.items():
                    shape[0] += evidence["packed_output"][key][0]
        for key, value in evidence.get("adapter_timing", {}).items():
            adapter_timing_totals[key] += float(value)
        elapsed += duration
        calls += 1
    return {
        "started_at": started_at,
        "duration_seconds": elapsed,
        "api_calls": calls,
        **total,
        **({"packed_output": packed_output} if packed_output is not None else {}),
        "throughput_attempted_shots_per_second": total["attempted_shots"] / elapsed,
        "seed_first": seed,
        "seed_last": seed + calls - 1,
        "adapter_timing_totals": dict(sorted(adapter_timing_totals.items())),
        "peak_rss_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        * (1 if sys.platform == "darwin" else 1024),
    }


def _package_version(distribution: str) -> str:
    try:
        return version(distribution)
    except PackageNotFoundError:
        return "not-installed"


def main() -> int:
    isolate_protocol_stream()
    prepared = None
    workload: dict[str, Any] | None = None
    try:
        for line in sys.stdin:
            request = json.loads(line)
            command = request["command"]
            if command == "prepare":
                workload = request["workload"]
                execution = request["execution"]
                environment = {key: os.environ.get(key)
                               for key in thread_environment(execution["threads"])}
                if environment != thread_environment(execution["threads"]):
                    raise ValueError("worker thread caps must be set before simulator imports")
                adapter = load_adapter(request["adapter"])
                adapter.validate_execution(execution, workload)
                affinity = apply_affinity(request.get("logical_cpu"), execution["threads"])
                if execution["threads"] > 1 and not affinity["applied"]:
                    raise ValueError("multiple threads require applied physical-core affinity")
                address_space_limit = apply_address_space_limit(
                    request.get("memory_limit_gib")
                )
                if request["adapter"] == "xtim" and address_space_limit:
                    os.environ["XTIM_MAX_STATE_BYTES"] = str(address_space_limit)
                started = time.perf_counter()
                with deadline(float(request["timeout_seconds"])):
                    with redirect_stdout(sys.stderr):
                        installation = adapter.verify_installation(
                            expected_commit=request["expected_commit"],
                            source_url=request["source_url"],
                        )
                        artifact_path = Path(request["artifact_path"])
                        prepared = adapter.prepare(
                            artifact_path=artifact_path,
                            workload=workload,
                            execution=execution,
                            seed=int(request["seed"]),
                        )
                duration = time.perf_counter() - started
                expected_version = str(request["expected_version"])
                runtime_version = str(prepared.runtime_metadata["version"])
                if expected_version != runtime_version:
                    raise RuntimeError(
                        f"runtime version {runtime_version!r} does not match manifest "
                        f"version {expected_version!r}"
                    )
                runtime_metadata = {
                    **prepared.runtime_metadata,
                    **installation,
                    "address_space_limit_bytes": address_space_limit,
                    "thread_environment": environment,
                }
                emit(
                    {
                        "ok": True,
                        "duration_seconds": duration,
                        "affinity": affinity,
                        "adapter_version": adapter.adapter_version,
                        "runtime_metadata": runtime_metadata,
                        "dependencies": {
                            name: _package_version(name)
                            for name in request["dependency_distributions"]
                        },
                    }
                )
            elif command in {"first_call_warmup", "correctness"}:
                if prepared is None or workload is None:
                    raise RuntimeError("worker has not been prepared")
                sample, duration = timed_sample(
                    prepared, int(request["shots"]), int(request["seed"])
                )
                evidence = sample_evidence(
                    sample, shots=int(request["shots"]),
                    job=execution["job"],
                    metadata=prepared.runtime_metadata,
                )
                if command == "first_call_warmup" and "packed_output" in evidence:
                    evidence["channel_ones"] = channel_ones(sample, prepared.runtime_metadata)
                del sample
                errors = []
                if command == "correctness":
                    expected = workload["expected_metadata"]
                    for key, value in expected.items():
                        actual = prepared.runtime_metadata.get(key)
                        if actual != value:
                            errors.append(f"{key}: expected {value!r}, got {actual!r}")
                emit(
                    {
                        "ok": True,
                        "duration_seconds": duration,
                        **evidence,
                        **({"runtime_metadata": prepared.first_call_metadata()}
                           if command == "first_call_warmup" else {}),
                        **({"contract_errors": errors} if command == "correctness" else {}),
                    }
                )
            elif command == "sample":
                if prepared is None:
                    raise RuntimeError("worker has not been prepared")
                emit(
                    {
                        "ok": True,
                        **aggregate_sample(
                            prepared,
                            shots_per_call=int(request["shots_per_call"]),
                            min_seconds=float(request["min_seconds"]),
                            seed=int(request["seed"]),
                            job=execution["job"],
                            max_api_calls=int(request["max_api_calls"]),
                        ),
                    }
                )
            elif command == "close":
                emit({"ok": True})
                return 0
            else:
                raise ValueError(f"unknown worker command {command!r}")
    except Exception as error:  # noqa: BLE001
        emit(
            {
                "ok": False,
                "error": {
                    "type": type(error).__name__,
                    "message": str(error),
                    "traceback": traceback.format_exc(),
                },
            }
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
