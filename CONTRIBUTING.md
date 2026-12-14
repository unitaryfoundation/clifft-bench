# Contributing to clifft-bench

The maintained workflow compares current Clifft with the previous release and
with other simulators in a fresh paired campaign. Representative workloads may
evolve; comparisons within a campaign use matching circuit and output semantics,
public call sizes, and resource limits. Long-term trends and one-off studies
are optional analyses, not prerequisites for maintaining the release benchmarks.

## Local development

Python 3.12 or newer and [uv](https://docs.astral.sh/uv/) are required:

```bash
uv run --extra test clifft-bench validate
uv run --extra test --extra report pytest
uv run --extra test ruff check .
```

List smoke cases without importing a simulator:

```bash
uv run clifft-bench list
```

CI tests the harness, reporting, and adapter contracts. Optional studies have
[separate checks](.github/workflows/experiments.yml) triggered by changes to their
code or inputs, or by manual dispatch. Before changing measurements or results,
read the [benchmark contract](docs/benchmark-contract.md).

Keep mainline additions focused on maintained benchmarks, their correctness
checks, and input provenance. Temporary probes, local debugging output, and
discussion of deferred work belong in PRs or issues. Keep reproducible input
generators and official raw results with the benchmarking code they support.

## Preparing a release campaign

[`campaigns/release-v1.toml`](campaigns/release-v1.toml) is the
recurring campaign definition. It selects previous/current Clifft and compatible
peer tools for each circuit, output mode, and physical-core budget. The expanded
case listing and [`software.toml`](software.toml) identify the active versions
and source pins; the [contract](docs/benchmark-contract.md) defines measurement
semantics.

Campaigns use [native automatic sizing](docs/benchmark-contract.md#batching).
Review first-call costs, throughput, failures, and memory during collection.

For a new Clifft release:

1. Add its identity and install environment to
   [`software.toml`](software.toml).
2. Add its direct requirement and resolved lock under [`environments/`](environments/).
   Update the previous-release and candidate installs in
   [CI](.github/workflows/ci.yml) to exercise both maintained implementations.
   Remove superseded software entries and environments after updating consumers.
3. Point the current Clifft variants and their smoke cases at the candidate.
   Pin the previous Clifft variants to the last release.
   Use each version's public compiler defaults. Both release profiles must
   resolve the same Clifft cases.
4. Keep each workload's `shots_per_call` aligned across every variant and
   release within each comparison. Record which sizes were measured directly and
   which implement a shared bulk-call policy. For newly enlarged calls without
   reference-host timings, check full-call completion and correctness at both
   core budgets under the release memory limit before collecting the matrix.
5. Validate locally, then follow the [EC2 collection procedure](#reference-host-collection).

Choose and record the previous/current configurations for the new campaign.
Keep shared measurement inputs matched within each comparison; new workloads
without a supported previous-release baseline belong in current coverage.
Changing the representative suite does not require extending the historical
series or rerunning old releases.

For a release candidate, keep its exact prerelease value in `version` and its
environment lock, record the immutable `source_tag` and commit, and set
`display_version` to the intended final release label. Runtime checks and raw
evidence retain the exact candidate identity; derived tables expose the display
version for plots, summaries, and release docs. Collect the full peer matrix on
RC1. If the measured simulator code, native build and build settings ship
unchanged, publish the RC1 execution for the final release with its original
identity. If they change, refresh Clifft. Repeat a small speedup or regression
before citing it in release notes. Use the Clifft-only profile for that repeat
and retain compatible peers as described under [release reporting](#release-reporting).

One collection produces a raw result containing every selected variant, including
structured case failures. Persisted-input validation checks coverage and measurement
evidence, then writes the derived `cases.csv` beside `raw.json`.

After reviewing results, follow [release reporting](#release-reporting) to
publish the recurring figures. Archived figures use the pinned
legacy tools described under [historical evidence](#historical-evidence).

## Configuration and environments

`workloads.toml` owns circuit identities, provenance, expected metadata,
selection/output semantics, default `shots_per_call`, and ordered workload groups.
`software.toml` owns exact implementation identities and build settings.
`campaigns/*.toml` select cases, resource limits,
measurements, and explicit comparison groups.

A variant's `workloads` is either a group name or a list of workload selections.
Selections and explicit cases inherit the workload's default call size unless
they set `shots_per_call`. A named group expands in order to circuits that
list both the requested adapter and the requested mode. Explicit selections
must satisfy those same eligibility checks. The release group uses one call
size per circuit across all variants. The owning adapter validates inline
`execution.options` without importing the simulator. Unknown keys, invalid values,
and references are rejected before workers start.

`bootstrap`, `list`, and `run` default to `smoke`. Select the release campaign
explicitly:

```bash
uv run clifft-bench list release-v1 --json
uv run clifft-bench bootstrap release-v1
```

Bootstrap uses `environments/<implementation-id>.txt` and installs each selected
implementation once under `.campaign-envs/<implementation-id>/bin/python`, with
hash verification for peer wheels. It checks dependencies, imports, exact versions,
and source identity where required by the adapter. Official setup requires a
clean committed checkout.

To refresh a peer lock on Linux x86-64 with Python 3.12, edit its `.in` and run
the following from the repository root with the corresponding filename.

```bash
input=environments/xtim-4.3.0.in
python3.12 -m pip install --dry-run --ignore-installed --only-binary=:all: \
  --report - --quiet -r "$input" | jq -r '.install[] |
  "\(.metadata.name | ascii_downcase | gsub("_"; "-"))==\(.metadata.version) --hash=sha256:\(.download_info.archive_info.hashes.sha256)"' |
  sort > "${input%.in}.txt"
```

For local smoke work, an explicitly selected interpreter can replace the isolated
environments. For example, the test extra contains Stim:

```bash
uv run --extra test clifft-bench run smoke --python .venv/bin/python \
  --case stim --min-sample-seconds 0.01 --repetitions 1 --output-dir /tmp/stim-smoke
```

Use a fresh output path: collection refuses to overwrite existing evidence.
Official collection requires isolated, verified implementation environments.

## Reference-host collection

Launch the host declared by the release campaign: Canonical Ubuntu Server 24.04
LTS, x86-64 `m7a.4xlarge`, shared tenancy, On-Demand, with IMDSv2 enabled. Use a
32 GiB `gp3` root volume, restrict SSH access, and set instance-initiated shutdown behavior to
**Stop**. No AWS credentials or IAM role are needed by the collector.

Clone the repository, select a clean data branch, and run inside `tmux` if the
connection may close:

```bash
git switch -c data/release-benchmark
./scripts/ec2-run.sh release-v1 "$HOME/clifft-bench-ec2-results/release-benchmark"
```

For a Clifft-only release refresh, use `release-clifft` in the same command:

```bash
./scripts/ec2-run.sh release-clifft "$HOME/clifft-bench-ec2-results/clifft-release"
```

This campaign repeats the full run's Clifft cases at both core budgets,
including all three jobs on both releases. It retains the original measurement settings.
It installs only the two Clifft environments and produces a fresh paired release
comparison. Keep existing peer measurements tied to their original execution;
the new execution contains no peer comparison data. Use a new output directory
for each RC or repeat, and stop the instance after retrieving its results.

The wrapper arms an eight-hour shutdown guard, installs host prerequisites,
bootstraps selected environments, and collects `raw.json` outside the checkout.
Python checks the source, OS, architecture, instance type, On-Demand lifecycle,
available CPU, and memory configuration. Bounded IMDSv2 requests record instance,
AMI, region, availability zone, and boot identity. Every worker receives the
campaign's memory ceiling; worker deadlines and the overall campaign deadline
preserve completed evidence when a case fails or times out. The wrapper also
has an eight-hour outer deadline with a 30-second forced-kill fallback.

The execution directory must be new, including after an incomplete attempt.
Inspect `raw.json` and its failures before reporting:

```bash
uv run clifft-bench validate "$HOME/clifft-bench-ec2-results/release-benchmark/raw.json"
mkdir -p results/release-v1
cp -R "$HOME/clifft-bench-ec2-results/release-benchmark" results/release-v1/
uv run clifft-bench report results/release-v1/release-benchmark --check
uv run --extra report clifft-bench report results/release-v1/release-benchmark
```

Review preparation times, correctness, memory evidence, and the
report summary before committing results or publishing figures. Stop the
instance promptly after retrieving the evidence.

## Release reporting

Each execution directory contains authoritative `raw.json` and derived `cases.csv`.
The raw file records the selected cases, resolved campaign and comparisons, exact
software and workload identities, host metadata, and sample/failure evidence.
Single-execution reporting requires that directory alone, without today's
configuration. To regenerate just the table:

```bash
uv run clifft-bench csv /path/to/execution/raw.json
```

`clifft-bench report EXECUTION_DIR --check` validates the evidence and prints a
review summary without writing files or importing plotting dependencies. Without
`--check`, install the `report` extra; the command regenerates `cases.csv` and
writes `report/review.md`, `report/simulator-throughput.json`, and these light/dark
PNG pairs:

- `simulator-throughput-packed-{light,dark}.png`,
  `simulator-throughput-survivor-records-{light,dark}.png` and
  `simulator-throughput-survivors-{light,dark}.png`: Clifft and peer throughput
  split by output mode, with 1-core and 8-core budgets side by side across
  independent log-scale thematic bands (omitting peerless rows when peer
  comparisons are present).
- `release-change-{light,dark}.png`: measured current/previous pairs side by side
  by core budget in the same thematic order, using a single log-ratio axis when
  any change exceeds ±50% and a linear percentage axis otherwise.

The generated review embeds these figures and links their dark counterparts.
It also links the throughput JSON for the Clifft docs widget. The JSON
contains all main throughput rows (including peerless circuits), values, styles,
and source identities; its [field semantics](docs/benchmark-contract.md#throughput-widget-data)
belong to the benchmark contract. Regenerate it with the same explicit peer
input as the figures; the primary `cases.csv` alone does not contain retained peers.
Regenerating removes superseded Clifft-only, combined, inactive-mode, and numbered
figure files.

For retired formats or adapter options, validate executions with their recorded
`runner.suite_source.commit`; regenerate reports with the renderer revision
documented alongside the results.

Before publishing, invite peer authors to review the adapters, resolve flagged
comparisons, and review wins alongside coverage by job and core budget.
When a new RC reruns only Clifft, reuse unchanged peers from the same release
with this command.

```bash
uv run --extra report clifft-bench report /path/to/clifft-rc-execution \
  --peer-results /path/to/prior-full-execution
```

Pin both source directories to reviewed raw evidence and record their immutable
links in the results README. This command uses the primary run for Clifft and
release changes, and the named peer run only for non-Clifft throughput. It
validates both inputs and their compatibility, identifies the collections in
the companion review, and leaves the peer input untouched. `--check` validates the same selection
without writing. See the [comparison contract](docs/benchmark-contract.md#result-evidence-and-comparisons)
for reuse requirements. Peer versions or protocols that have changed need new
measurements.

Use `--output-dir DIR` to choose the report destination. Review failure labels,
missing baselines, exact versions, and both themes. Smoke figures are validation
artifacts and must not replace published performance evidence. Existing published
figures remain frozen until reviewed reference-host results replace them.

For publication, copy the reviewed figure pairs to `reporting/figures/web/` and
the companion Clifft checkout's `docs/assets/performance/`. Copy
`simulator-throughput.json` alongside the docs figures and
link each exported source run to its reviewed evidence at an immutable commit.
Do not hand-edit the JSON or let the website select a live latest execution. In the same
publication PR, update README and performance-guide image links, measured
version labels, execution links, and claims. Use the stable `release-change`
filenames for the paired release plot; retire replaced release-specific assets
once their links have moved. Keep existing images until reviewed measurements
are ready. Follow the companion [release instructions](https://github.com/unitaryfoundation/clifft/blob/main/docs/development/releasing.md)
when publishing its documentation.
Historical, QV, GPU, and adder-specific figures are separately maintained; they
are not required inputs or outputs of a release report.

## Historical evidence

The [legacy code, environments, and results at `da88d59`](https://github.com/unitaryfoundation/clifft-bench/tree/da88d59f7976f5d3c2c071190b80d539eacb5fca)
provide a fixed reference for reproducing or investigating earlier measurements.
Use that revision's [reporting instructions](https://github.com/unitaryfoundation/clifft-bench/blob/da88d59f7976f5d3c2c071190b80d539eacb5fca/reporting/README.md)
with its evidence. Active code need not retain compatibility with those formats
or old simulator APIs, and archived results need not be migrated.
See the archived [scalar/auto-packing caveat](https://github.com/unitaryfoundation/clifft-bench/blob/da88d59f7976f5d3c2c071190b80d539eacb5fca/docs/benchmark-contract.md#compatibility-with-newer-clifft-apis)
when interpreting older QV and adder results.

Historical plots may describe performance on an evolving representative suite.
Label workload, hardware, and methodology changes rather than imply a precise
same-task speedup across them. Historical refreshes are separate from the
recurring release workflow. To regenerate the chained six-workload QEC
`performance-over-time-{light,dark}.png` figures from committed results, run:

```bash
uv run --extra report python scripts/render_history.py
```

## Adding a workload

Declare the supported `jobs` on the canonical workload and select `execution.job`
on each variant or case. Reuse the circuit across jobs.

1. Add the immutable circuit under [`workloads/circuits/`](workloads/circuits/)
   with its license.
2. Record its digest, provenance, expected metadata, compatible adapters,
   default call size, and semantic contract in [`workloads.toml`](workloads.toml).
3. Add it to the applicable workload groups or variant selections.
4. Run validation and adapter correctness tests.

Changing a circuit creates a new workload identity so checked-in results never
silently change meaning.

For self-contained studies outside the recurring release campaign, see the
[experiment guidelines](experiments/README.md).
The [Tsim GPU study](experiments/tsim-gpu/README.md) has its own locked
environment, bounded preparation, and finalize/commit/push workflow for results.


## Tsim CPU adapter checks

Bootstrap the smoke environments and run only the Tsim CPU cases.

```bash
uv run clifft-bench bootstrap smoke
uv run clifft-bench run smoke --case tsim --min-sample-seconds 0.01 --repetitions 1 \
  --output-dir /tmp/tsim-smoke
uv run clifft-bench validate /tmp/tsim-smoke/raw.json
```

Workers apply thread restrictions before simulator imports. Linux CI also
runs smoke cases under a 12 GiB address-space ceiling. Local timings are
installation/correctness diagnostics, not official performance results.
The optional [Tsim GPU study](experiments/tsim-gpu/README.md) remains independently pinned.

## Bounded three-tool CPU pilot

`campaigns/tsim-pilot.toml` exercises coherent d5/r5 and the adder with the
release endpoints and bounded call sizes. Run on Linux to enforce the memory ceiling:

```bash
uv run clifft-bench bootstrap tsim-pilot
uv run clifft-bench run tsim-pilot --memory-limit-gib 12 --output-dir /tmp/tsim-pilot
uv run clifft-bench validate /tmp/tsim-pilot/raw.json
```

The pilot records diagnostics under the same automatic sizing as the
release campaign. Review reference-host evidence before making performance claims.
