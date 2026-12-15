# Benchmark contract

This contract governs the recurring CPU campaigns under
`campaigns/`. One-off studies under `experiments/` define their own contracts.

## Question and logical work

For the same versioned circuit and output contract, how many independent
attempted shots per second can a simulator execute within its declared physical-core budget?
Report throughput after the first full sampling call, without assuming caches
have fully settled.

One attempted shot is one complete circuit execution. Throughput always uses
attempted shots as the numerator. Each canonical workload declares
`jobs`. Each case chooses one `execution.job`.

- `records` returns all packed detector and observable rows, ignoring the mask.
- `survivor-records` returns only the packed rows that passed the mask.
- `survivor-counts` returns attempts, accepts, discards and selected observable
  ones among survivors. Clifft and SymFT provide native counts. Tsim and xtim
  derive them from survivor rows inside the sampling timer.

Survivors have zero raw parity on every selected detector. Select all with
`postselect_all_detectors=true` or a sorted, unique, nonempty subset with
`postselection_detector_indices`. Packed outputs are little-endian `uint8`
arrays with `ceil(num_columns / 8)` bytes per row. Check dtypes, widths and
row counts after each call outside the timer. Compare only like jobs.

Clifft, Tsim and xtim support all three jobs and detector subsets. SymFT
supports counts with all detectors selected. Stim provides single-core records
for Clifford inputs. The manifest defines eligibility. Reject invalid job and
core combinations when loading it. Runtime refusals, timeouts and resource
failures count as failed measurements.

## Pair checks

Compare each peer to current Clifft and current to previous Clifft separately.
For records, unpack the first full call outside the timer and count ones in every
detector and observable. For survivor records also compare acceptance. For
counts, pool the existing timed attempts, accepts and selected observable ones
and compare acceptance and the observable rate conditional on acceptance.
A zero denominator leaves that rate untested. Retain counts to show how much
evidence rare events have.

For each rate, condition on the pooled number of ones. Under the equal-rate
hypothesis with independent shots, the smaller sample is a draw without
replacement. For its size n, observed rate q and pooled rate p, use the
two-sided bound `2 exp(-n KL(q || p))` with binary relative entropy.
Apply Bonferroni at 1% over the channels of that pair. This conservative
screen checks for gross mismatches on records-only circuits, especially QV
q20 with 32 shots. Core budgets share a seed and can repeat the same evidence.
Marginals cannot establish joint laws or detect duplicated random streams.

A flagged pair is `disagrees`. Withhold its comparison and peer marker.
Disagreement details list the baseline first and the candidate second.
Investigate with a fresh seed and a larger call before publication. A flag
does not identify which implementation is responsible. Keep both raw runs.
Recheck reused peers against the new Clifft samples within the same release.

## Release workload selection

The report follows the resolved campaign's workload selections and comparison
groups. Match circuit bytes, selection semantics, public call sizes, measurement
settings, and resource limits within each comparison. A new workload without a
supported previous-release baseline is current coverage, with no release ratio.
The representative suite may change between campaigns. The release profiles share
one public call size per circuit across simulators, endpoints and core budgets.
Fast circuits use a common 262,144-shot bulk call. Wide or expensive circuits use
16,384 shots, with 32 shots for QV q20.

The [corpus notes](../workloads/README.md) own circuit provenance and validation;
[coverage notes](../workloads/coverage.md) describe repeated QV sampling,
packed sampling and full d5 detector subsets, and identify the separate unverified d7 proxy.
Neither cultivation stress input estimates decoded logical error or fidelity.
Repeated QV sampling measures a different question from the optional
[setup-plus-one-shot QV study](../experiments/qv/README.md).

Reports distinguish recorded failures, unsupported adapter pairings, and
unmeasured combinations. Failed cases have no plotted throughput.

The static throughput figures split by job, laying out 1-core and 8-core
budgets side by side with shared circuit labels and
thematic bands for magic-state preparation; surface-code memory and coherent noise;
arithmetic and code switching; and Quantum Volume. Each thematic band has an
independent logarithmic axis with its own throughput ticks, while the x-axis caption
appears once per column at the bottom. Horizontal positions are comparable within a
band; absolute labels remain comparable across bands. Within each theme, circuits
follow a stable family and size order, independent of measured speed. Each rate is
directly labeled; short circuit names and consistent simulator colors and shapes aid
comparison. When peer comparisons are present, circuits with no peer measurements
are omitted from the static peer-comparison PNGs while
remaining in `raw.json`, `cases.csv`, `review.md`, and `simulator-throughput.json`.
The unverified cultivation proxy and bulk-call variants stay in the detailed tables
rather than the main figures. Unsupported pairings have no marker; failed and
unmeasured cases are labeled. Every selected case and declared comparison remains in
the review tables. Call sizes and jobs are in `cases.csv`; exact
masks remain in `raw.json`.

The throughput figures and review measurements mark a median with † when the
fastest timed repetition exceeds 1.05 times the slowest, using unrounded
attempted shots/s. This flags variation in either direction, regardless of
cause. All repetitions count toward the median and MAD. The flag leaves
paired comparisons and wins unchanged. The report withholds the 8-core / 1-core
speedup if either rate is marked.

Release figures lay out 1-core and 8-core budgets side by side sharing one y-axis of
circuit names. Within each circuit, list all-shot records, survivor records and
survivor counts in that order. Use a single logarithmic ratio axis (`Current / previous`) when
any measured change exceeds ±50%, and a linear percentage axis (`0% = unchanged`)
when all measured changes stay within ±50%. On either scale, markers use the
unrounded measurements. Changes under 2% in either direction appear as unlabeled
gray dots to reduce clutter. This display threshold has no statistical meaning.
Other labels show signed whole percentages, except that speedups of 2× or more
use multiples rounded to one decimal place.

Both figures use the same circuit selection and ordering. The release figure
includes only measured pairs. New pairs automatically appear in their circuit's
thematic position when the recorded campaign includes compatible measurements.
Exact identities and unpaired outcomes remain in the review tables and `cases.csv`.

### Throughput widget data

`report/simulator-throughput.json` is a derived presentation of the same validated
throughput view as the PNGs, including explicitly selected retained peers. Its
`format` is `clifft-bench/throughput/v3`. It is regenerated from raw evidence;
consumers must not treat it as a second authoritative result or join campaigns
themselves. This is the data interface for the
[Clifft docs widget](https://github.com/unitaryfoundation/clifft/issues/659).

- `panels` and their `rows` preserve the figure's selection and order. Each panel
  has its own logarithmic `x_limits`. Rows identify the workload and baseline
  variant, display label (including multi-core budgets), circuit digest, and
  selection `semantics` and explicit `job` endpoint.
- Each row's `values` follows the simulator order in `series`. Values include
  the attempted-shot rate median and median absolute deviation (both in shots/s),
  sample count, shots per call, effective batch size, `threads_requested`,
  `threads_effective`, `compile_seconds`, `first_call_warmup_seconds`, and peak
  active width where recorded. For each measured eight-core point,
  `eight_core_speedup` divides its median attempted shots/s by the matching
  one-core median in the same source execution. Both cases must succeed and
  uniquely match in implementation, circuit, output, call size, batching,
  simulator options, memory limit, and measurement settings. The field is
  `null` for one-core points, when these conditions fail, or when a peer
  disagrees with the current Clifft run at either core budget. The variability
  rule above also sets this field to `null` when either rate is marked.
  MAD describes sample dispersion. It does not estimate a confidence interval.
- Each measured value includes a Boolean `high_variability` for the † marker.
  Only marked values include `sample_rates`, the unrounded attempted shots/s
  in repetition order, for display in the widget.
- `outcome` is `measured`, `out of scope`, `failed`, `disagrees`, or
  `not measured` for an absent measurement. Only measured points show rates.
  Errors and disagreements have details. Each point includes event totals
  for the check and the count method where applicable.
- `coverage` counts pair outcomes for each peer, job and core budget. A win
  means a higher Clifft median on an eligible pair in the same execution.
  Label derived counts on the peer. Failure on either side fails the pair.
  Ties do not count as wins. A reused peer has no win count.
- `series` supplies variant and exact simulator identities, semantic marker
  names (`circle`, `square`, `diamond`, `triangle`, filled `plus`), and light/dark
  colors. `themes` supplies the matching background, foreground, and grid colors.
- Every recorded value references `sources.primary` or `sources.peers`. Each
  source retains its run identity, collection times, classification, selection,
  overrides, harness revision, host, hardware epoch, measurement settings, and
  resource limits. A smoke or partial source remains validation evidence.
  Separate collections are not represented as a fresh paired run.

The timing boundaries below also apply to this export. Publication supplies
immutable evidence links for each source run; the export does not guess evidence URLs.

## Timed boundaries

Each case uses one fresh worker and one measurement sampler:

1. `compile_seconds`: parse in-memory circuit text and compile the sampler.
   Imports, file reads, installation checks, and reference-parity validation are
   excluded; `setup_seconds` retains the full preparation duration.
2. `first_call_warmup_seconds`: time the first full `shots_per_call` call,
   including lazy planning, JIT/cache loading, and sampling. No earlier sampling
   call uses the measurement sampler. Retain this result separately from throughput.
3. Check correctness, then measure repeated calls using the same sampler.
   Each release case uses three repetitions, each accumulating full calls for at
   least 15 seconds. The last call can overrun the interval. Retain all three
   rates and report their median and median absolute deviation (MAD). With three
   samples, MAD is the smaller distance from the median to either extreme.
   The raw samples show the full range.

Compilation, first-call time, call size, and subsequent throughput are reported
separately; do not extrapolate finite-shot turnaround. Native output allocation
and derived count reduction remain inside sampling timers. Correctness checks are untimed for
throughput. Deadlines apply to every phase; failures retain their phase and
completed evidence without a throughput value.

The worker keeps in-memory caches across calls. xtim's plan cache is in memory.
Tsim retains its upstream Numba disk cache. These are process-fresh measurements,
not guaranteed cold-disk builds or fully converged steady state.

## Resources and ordering

The reference host is an On-Demand AWS `m7a.4xlarge` with shared tenancy,
Ubuntu 24.04 on x86-64, and 16 physical cores. A single placement supplies all
fresh release and peer measurements. The worker uses one or eight physical cores.
The remaining cores provide headroom for collection and the operating system.
The ±1.1% inconclusive band applies only to paired release measurements from the
commissioned single-core `m7a.xlarge` epoch. Release figures on the
`m7a.4xlarge` show measured changes without a calibrated band.
[Host commissioning study](https://github.com/unitaryfoundation/clifft-bench/pull/19)

Do not combine absolute rates from different hardware epochs without labeling
the boundary or measuring a bridge. Shared CI hosts provide correctness and
exploratory evidence, not the official throughput series. Host setup and
collection commands belong in the [maintainer workflow](../CONTRIBUTING.md#reference-host-collection).

Cases execute serially in manifest order. Every case gets a fresh worker
process using the Python environment recorded for its implementation.
Release campaigns allow five minutes for setup and ten minutes for each
subsequent worker request, including each timed repetition.
`execution.threads` is 1 (default) or 8. Before imports, workers set
`OMP_NUM_THREADS` and `NUMBA_NUM_THREADS` to that budget; BLAS, NumExpr,
Accelerate, and XLA remain serial. Clifft, Tsim, xtim and SymFT's legacy counts backend
support both budgets. Stim supports one core.

Before imports, Linux workers pin one logical CPU per distinct `(socket, core)`
within the allowed mask, starting at `--cpu`. Setup fails if topology is missing
or too few cores are available. Eight-core runs require applied affinity;
single-core smoke runs may record unavailable affinity.

Thread settings are recorded per worker: environment, CPU mask, physical-core
identities, and requested/effective counts. Effective counts describe the native
pool or plan, or are null when unreported.
Release/peer ratios require equal core budgets.

Official workers receive a 32 GiB address-space ceiling on the 64 GiB reference host. The requested ceiling is embedded in the
raw result, the applied `RLIMIT_AS` is recorded after setup, and input validation
rejects a mismatch.

The manifest seed must be at least 1. Warmup uses `seed - 1`, correctness uses
`seed`, and execution repetition `r` begins at
`seed + 10_000 + r * 100_000_000`; repeated public calls increment that value
by one. The worker enforces the 100-million-call stride before a stream
identifier can overlap the following repetition, and the harness rejects
repetition counts whose reserved ranges exceed the unsigned 32-bit seed space.
These non-overlapping ranges keep every phase deterministic for adapters that
expose per-call streams.

Stim and Tsim are seeded at compilation with `seed - 1` and advance one native
stream through the first call, correctness, and repetitions. Their per-call seed
fields are audit identifiers. Other adapters retain their public per-call reseeding.

These fixed streams exist only to make performance runs replayable and
auditable. They are not a seeding recommendation for scientific simulation or
statistical inference, where independent seeds should be drawn from operating-
system entropy backed by hardware entropy when available.

## Batching

Maintained campaigns set `batch_size="auto"`; there is no harness search.
Adapters request Clifft's `"auto"`, Tsim's `None`, and SymFT's `batch=True`,
`batch_size=0`, `sample_chunk_shots=0`. Stim and xtim receive each full public call
without harness chunking. Focused checks can set positive integer capacities
for Clifft, SymFT and Tsim. SymFT uses `cpu_backend="legacy"` for both budgets.

`batch_size_effective` records a reported native capacity, capped at the public
call size, or null if unavailable. Automatic capacity is not inferred from the
request. The campaign uses one `shots_per_call` per circuit across jobs,
physical-core budgets and compared implementations.

## Compiler configuration

Each Clifft version uses its public default compiler, including automatic scheduling and
reconstruction. The runtime frame remains opt-in and is disabled. Both survivor
jobs compile with the mask and call `sample_survivors`. Counts use
`keep_records=False`. All-shot records use `sample` without a mask. Both
record jobs request `keep_records="syndromes", bit_packed=True`. The adapter records peak width and reconstruction from
the sampling plan for the requested outputs. The first full call supplies the
native executor, sharing decision, batch capacity, and shot and intra-shot
worker counts. Their product is the effective thread count for that call.
The smaller correctness call can select a different configuration.

## Stim compatibility and fast configuration

Only `surface-code-d7-r7-p1e-3` is Stim-compatible in this QEC corpus. All other
circuits contain non-Clifford instructions. The adapter passes the immutable
file directly to `stim.Circuit`: no twirling, gate removal, detector error model
conversion, or replacement circuit. Unsupported pairings are rejected by the
workload manifest before collection.

The compiled sampler returns reference-relative flips. Return them unchanged
and compare the packed channels with Clifft. Use one persistent sampler and
one full call with `batch_size="auto"`.

Use the official pinned Stim 1.16.0 wheel and record the loaded `stim._stim_*`
native extension. Its x86 Python dispatch selects SSE2, even on AVX2-capable
hosts: upstream's [Python build](https://github.com/quantumlib/Stim/blob/v1.16.0/setup.py)
disables AVX2 pending [Stim issue #432](https://github.com/quantumlib/Stim/issues/432).
Retain upstream's build configuration. These measurements describe the official
release wheel; the recorded extension identifies the SIMD implementation used.

## xtim comparison

Attempt `Circuit.detector_error_model_text(format="xdem")` and compile an
`XdemSampler`. Only an export refusal (`XtimDemError`) selects
`compile_twirl_sampler(text, p_factor=1.0, selfcheck=0)`. Include parsing, the
export attempt and compilation of the selected sampler in `compile_seconds`.
Both routes receive the full public call with a fresh seed and the requested
thread budget. XDEM uses `status=False, compute_cspace=False` to skip unused
status calculations. Only twirl reports the effective worker count. Set
`XTIM_MAX_STATE_BYTES` to the worker address-space limit before import.

xtim returns reference-relative channels. Use the same comparison as for
Stim. Only for counting original input qubits, map T, T_DAG and CCZ to
identities in a separate Stim layout because xtim inserts ancillas for MPP.
The sampler always sees the original bytes. Fold d3 is out of scope because
the pinned tool rejects its noncommuting magic operations.

Counts use xtim's native Boolean selection mask. Validate attempts, passes,
discards and early rejections and count the selected observable over survivors.
Packed sampling returns the native little-endian detector and observable arrays.

## Correctness and identity

The worker checks circuit metadata and validates each returned result outside
the sampling timer. Counts require attempted = accepted + discarded and logical
errors between zero and accepted. Packed output requires the declared byte
widths and uint8 dtype. Raw shapes sum the returned rows over the calls
in each timed sample.

For peers, pip verifies the hashes of the published Linux x86-64 CPython 3.12
wheels and dependencies. Record the loaded Stim extension, SymFT SIMD backend
and Clifft CPU baseline. Tsim uses Numba JIT. Treat the xtim wheel's CPU
target as unspecified. SymFT uses its
legacy CPU counts executor with native automatic sizing. Its opt-in compiled CPU
executor changes the effective batch capacity and is outside this configuration.

Each implementation records its exact package version, source commit, optional
release tag, build settings, actual worker interpreter, and dependency versions.
An optional `display_version` provides the intended public release label for plots and
prose. It has no role in installation or runtime validation: a `0.10.0rc1`
candidate built from `v0.10.0rc1` can display as `0.10.0`, while the raw result
continues to identify and verify the RC version, tag, and commit. When omitted,
the exact version is also the display version. Each workload records an
immutable artifact digest, semantic contract, and source provenance. An
incompatible adapter/workload pairing is rejected before execution.

## Placements and official evidence

The release campaign emits one raw result containing all variants from one
reference-host collection. Persisted official evidence requires complete case
coverage, one clean source commit, the reference instance type, applied CPU
affinity, and the declared memory ceiling.

`campaigns/smoke.toml` is only a short developer correctness check. A
release execution becomes official evidence after validation and review of
its results change.


## Tsim active-statevector CPU comparison

Use the PyPI wheel and dependencies locked in
[`environments/tsim-1.1.0.txt`](../environments/tsim-1.1.0.txt).
Request `strategy="active_statevector"` and `device="cpu"`, read the sampler's
public `stats` and verify that Numba's pool matches the case's
thread budget. Resource limits and preparation/request deadlines also apply.
There is no fallback to a different Tsim strategy when preparation or sampling fails.

Tsim requests little-endian packed output with both reference-sample flags false.
Both survivor jobs use the native detector mask. Only counts reduce the selected
observable bit. All-shot records pass no mask.

Tsim's automatic batch capacity limits attempted shots per thread; rejection and
sharing can reduce statevector work. `batch_size_applicable` records whether the
compiled program has statevector components. Raw metadata also records component
widths, strategy, precision, seed policy, and threads. No preparation sample is
performed; first-use kernel compilation/cache loading belongs to the first call.

## Result evidence and comparisons

A new execution contains `raw.json` in format `clifft-bench/raw/v3` and one derived
`cases.csv`. Raw evidence records the resolved selected campaign and comparison
definitions, effective measurement/resource settings, collection time and source,
exact software identities, workload digests and semantics, setup/compilation,
first-call/correctness outcomes, individual samples, and structured
failures. Local selection and overrides are recorded. Results do not depend on
current configuration files for interpretation. Interrupted or failed workers
retain completed samples and diagnostics; incomplete nonterminal evidence cannot
be reported as a completed execution.

CSV regeneration validates raw evidence and computes each successful case's
sample median and median absolute deviation. Failed rows retain sample counts and
error/setup/memory diagnostics while throughput summaries stay blank. Detailed
adapter options stay in raw JSON. The report regenerates
this table from raw evidence, so a stale CSV cannot change a performance claim.
There is no separately stored comparison table, execution index, or release chain.

A Clifft-only refresh may explicitly reuse unchanged peers from one prior
execution for the throughput figure. Both raw files remain separate and
self-contained; no synthetic combined execution or pooled samples are written.
The primary execution supplies every Clifft value and all paired release ratios.
The peer source supplies only non-Clifft values from its declared Clifft
comparisons. Missing, unsupported, and failed peer outcomes remain distinct.
Reuse requires matching classification, hardware epoch/reference host, host CPU,
OS/Python/thread settings, measurement protocol, seeds, and resource limits.
Compared workloads must also pass the digest, selection, and call-size checks
below. Incompatible or ambiguous sources are rejected. Reports identify the peer
run, collection time, source revision, and exact software versions in the
companion review. These cross-collection absolute rates retain their original collection identity.

Paired ratios use candidate median divided by baseline median. Pairing requires
matching workload digest and selection semantics, call size, measurement settings,
and resource limits. The endpoint (`job`) must also match, including for
explicit peer reuse. The raw format fixes raw-record parity and attempted-shot
throughput for every case. Internal batches may differ. Declared
comparison groups pair measurements within each output mode and core budget.
Only successful compatible pairs receive ratios. Missing expected case records
are errors; recorded failures, unsupported adapters, and intentionally unmeasured
combinations remain distinct. A new current workload without a previous baseline
can appear in throughput plots without a release-change value.

Archived files retain their original formats and use the
[pinned legacy tools](../CONTRIBUTING.md#historical-evidence). They are not migrated
or required by the recurring report. Hardware or workload changes must be labeled
in any optional long-term analysis.
