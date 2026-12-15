# Draper m16 packed output investigation

The [reference campaign](https://github.com/unitaryfoundation/clifft-bench/tree/c5f7d1cba6fb6f389a0dc4df207aa3b411aa741e/results/release-v1/0.15.0rc1-20261215-1401) measured 234.70 → 191.02 Mshots/s on one core and 784.03 → 717.92 on eight. Both builds used 262,144 shots per call, 2,048 lanes, peak active width zero, no trajectory sharing or reconstruction, and packed syndromes. The output has no detector columns and 33 observable columns, or five bytes per shot.

The local results below identify a **sensitivity to the placement of the packed row store loop**. They leave open how much of the EC2 gap it explains. All directories here contain smoke evidence from a shared EPYC 9554P VM. Eight-core results on that host varied substantially. The raw files retain the release version of the underlying package. Use the directory, interpreter override and [native extension hashes](extension-hashes.txt) to distinguish altered copies. The local hostname is redacted.

## Published wheels

[Forward](forward/raw.json) and [reverse](reverse/raw.json) runs reproduced the slowdown in both orders. Each used three 2 s samples per case.

The [row writer](https://github.com/unitaryfoundation/clifft/blob/13d0c24bd47895fc6e397f051d7f1c05b34170b2/src/clifft/sampling/batch/bits.cc#L208-L222) is unchanged between the tags. The 22-byte inner loop for short packed rows is byte-identical. It starts 16 bytes into a 64-byte line on 0.14.0 and 48 bytes into a line on RC1, so only RC1 crosses that boundary.

Single-core Linux perf profiles used `perf record -e cpu-clock:u -F 3000` around the CLI with one 3 s sample. Each core-samples.txt contains counts and native extension file offsets from perf report. The row loop, including address calculation and stores, accounted for [4,224 of 9,089 samples](sample-previous/core-samples.txt) on 0.14.0 and [4,757 of 8,942](sample-current/core-samples.txt) on RC1. Count offsets from 144 bytes before the inner loop through 26 bytes after its start. These are sampled locations across the process tree, with possible instruction skid.

[alignment.py](alignment.py) moves the existing eight-byte NOP from just before to just after the byte loop in separate local copies. The same instructions execute and the inner loop moves eight bytes earlier. In RC1 this brings the loop within one line. Each trial below uses three 1.5 s repetitions in a fresh worker. The second round reverses the order.

| Single-core median Mshots/s | Round 1 | Round 2 | Round 3 |
| --- | ---: | ---: | ---: |
| 0.14.0, original → shifted | 194.4 → 192.4 | 189.3 → 188.9 | 165.7 → 164.5 |
| RC1, original → shifted | 137.4 → 167.6 | 143.6 → 172.6 | 136.3 → 147.1 |

RC1 gained 22.0%, 20.2% and 7.9%. The same perturbation on 0.14.0 changed throughput by at most 1.1%. This isolates a code layout effect locally. It leaves a residual difference and does not establish a particular CPU mechanism or a specific upstream commit.

## Source experiment

[width.patch](width.patch) chooses the packed byte width once per 64-row tile. Each specialized loop writes a constant number of little-endian bytes. Both source builds used the RC1 tag, Clang 18, CMake Release, x86-64-v2, OpenMP and interprocedural optimization. The official Linux wheels use Clang 22. Compare these builds only with each other.

| Run order | Control, 1 core | Width specialization, 1 core | Control, 8 cores | Width specialization, 8 cores |
| --- | ---: | ---: | ---: | ---: |
| [Control](source-1-control/raw.json) then [width](source-1-width/raw.json) | 165.7 | 239.7 | 109.5 | 114.0 |
| [Width](source-2-width/raw.json) then [control](source-2-control/raw.json) | 162.1 | 229.9 | 61.4 | 85.6 |

Rates are median Mshots/s from three 1.5 s repetitions. Single-core gains were 44.7% and 41.8%. Verify the idea with the wheel toolchain on the reference host across packed workloads before adopting it.

All six binaries produced the same 262,144 × 5 observable bytes (SHA-256 `a9382fa9bd12954987077b211739191ac3a7076874242c3a4e1819136037d29f`). [verify.py](verify.py) also compares packed output with NumPy packing at 25 widths across full and partial batches. The modified build passed all 195 tests in Clifft's `tests/python/test_sampling_outputs.py`.

## Reproduction

Use the benchmark checkout at the parent commit with Python 3.12 on Linux x86-64. Bootstrap release-clifft, then copy the three scripts and extension-hashes.txt to a fresh temporary directory named by D. From the repository root run the following.

```bash
python3.12 "$D/prepare.py"
python3.12 "$D/alignment.py"
uv run clifft-bench run "$D/forward.toml" --case '^draper-' --min-sample-seconds 2 \
  --repetitions 3 --memory-limit-gib 32 --output-dir "$D/forward"
```

Repeat with reverse.toml and a fresh output directory. For the alignment trials select `draper-.*current-records$` or `draper-.*previous-records$` with `--python` pointing at each original or shifted interpreter and a 1.5 s minimum. For the source trials build the extension with and without the patch and put each in a separate copy of the RC1 environment. Use the same CLI with `--case 'draper-.*current-records'` for both budgets. Run verify.py with each interpreter and OMP_NUM_THREADS and OPENBLAS_NUM_THREADS set to one. All timings use the existing benchmark harness.
