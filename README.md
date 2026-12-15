# clifft-bench

Reproducible performance benchmarks for
[Clifft](https://github.com/unitaryfoundation/clifft) and comparable
near-Clifford circuit simulators.

This repository tracks Clifft's performance across releases and compares it
with other simulators on the same workloads. It contains the benchmarks,
reviewed results, and scripts that generate the figures below.

The workloads include a Draper adder generated with
[MQT Bench](https://github.com/munich-quantum-toolkit/bench).

Looking to use Clifft? Start with the
[Clifft documentation](https://unitaryfoundation.github.io/clifft/stable/).

## Clifft 0.15.0 benchmarks

We measured **Clifft 0.15.0rc1**, **0.14.0** and four peer simulators in
[one campaign](https://github.com/unitaryfoundation/clifft-bench/tree/6b491942bedf3e0ca9e507a09ed982bc48f396e7/results/release-v1/0.15.0rc1-20261215-1401)
on an AWS `m7a.4xlarge` with one or eight pinned physical cores.
The figures label RC1 as 0.15.0. Rates are median attempted shots per second
across three timed repetitions after compilation and one full warm-up call.

[Campaign report](results/release-v1/0.15.0rc1-20261215-1401/report/review.md) ·
[Case table](results/release-v1/0.15.0rc1-20261215-1401/cases.csv) ·
[Raw measurements](results/release-v1/0.15.0rc1-20261215-1401/raw.json) ·
[Benchmark contract](docs/benchmark-contract.md)

### Did Clifft get faster in the latest release?

The largest gains came on **BT27**. Packed sample throughput reached **31.3×**
the 0.14.0 rate on one core and **19.5×** on eight. On **BT81**, throughput
reached **3.1×** and **2.6×**, respectively. The Draper adder saw the
[largest slowdown](https://github.com/unitaryfoundation/clifft/issues/850) in this run.

Across 76 comparisons, 41 changed by less than 2% in either direction.
The figure shows these as gray dots. Of the remaining comparisons, 30 were
faster and five were slower.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="reporting/figures/web/release-change-dark.png">
  <img src="reporting/figures/web/release-change-light.png" alt="Clifft 0.15.0 versus 0.14.0 throughput changes for packed samples, survivor records and survivor counts on one and eight cores. BT27 shows the largest gains.">
</picture>

### How does Clifft compare with other simulators?

On eight cores, Clifft delivered higher packed sample throughput than Tsim
on all 16 circuits both completed. Against xtim, Clifft led on four of ten.
Each fraction shows how often Clifft had higher median throughput among
circuits both tools measured. A dash means there was no paired measurement.

| Peer | Cores | Packed samples | Survivor records | Survivor counts |
| --- | ---: | ---: | ---: | ---: |
| Tsim 1.1.0 | 1 | 13/16 | 9/10 | 10/10 |
| Tsim 1.1.0 | 8 | 16/16 | 9/10 | 10/10 |
| xtim 4.4.0 | 1 | 2/10 | 0/6 | 2/6 |
| xtim 4.4.0 | 8 | 4/10 | 1/6 | 2/6 |
| SymFT 2026.10.8 | 1 | — | — | 7/7 |
| SymFT 2026.10.8 | 8 | — | — | 7/7 |
| Stim 1.16.0 | 1 | 1/1 | — | — |

**Packed samples** include detector and observable records for every shot.
**Survivor records** include only shots that pass postselection.
**Survivor counts** summarize attempts, accepted shots, discards and logical
errors. Tsim and xtim derive counts from survivor records within the timed call.

Tsim timed out on BT27 and xtim timed out on Cain d9 at both core counts.
These four cases appear as failures in the figures and are excluded from the
fractions above. A **†** marks a rate where the fastest repetition exceeded
the slowest by more than 5%. The report withholds the eight-core speedup
when either rate is marked.

Download the [throughput data for this campaign](results/release-v1/0.15.0rc1-20261215-1401/report/simulator-throughput.json)
or explore the [interactive chart for the latest stable release](https://unitaryfoundation.github.io/clifft/stable/guide/performance/#cpu-simulator-throughput).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="reporting/figures/web/simulator-throughput-packed-dark.png">
  <img src="reporting/figures/web/simulator-throughput-packed-light.png" alt="Packed samples in attempted shots per second on one and eight cores for Clifft, xtim, Stim and Tsim. The dagger marks both xtim Cain d5 rates and its eight-core end-to-end cultivation d5 rate.">
</picture>

<details>
<summary>Survivor records — 1 core and 8 cores</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="reporting/figures/web/simulator-throughput-survivor-records-dark.png">
  <img src="reporting/figures/web/simulator-throughput-survivor-records-light.png" alt="Survivor record throughput in attempted shots per second on one and eight cores for Clifft, xtim and Tsim.">
</picture>

</details>

<details>
<summary>Survivor counts — 1 core and 8 cores</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="reporting/figures/web/simulator-throughput-survivors-dark.png">
  <img src="reporting/figures/web/simulator-throughput-survivors-light.png" alt="Survivor count throughput in attempted shots per second on one and eight cores for Clifft, SymFT, xtim and Tsim.">
</picture>

</details>

## Reproduce or contribute

- [Generate release reports](CONTRIBUTING.md#release-reporting) from a full campaign or a Clifft refresh with its peer results.
  Archived 0.12 and earlier results use the [archived tools](CONTRIBUTING.md#historical-evidence).
- [Collect release benchmarks](CONTRIBUTING.md#reference-host-collection) on the reference EC2 host.
- [Contribute](CONTRIBUTING.md): local development, release setup, and new workloads.
- [Explore other experiments](experiments/README.md), including
  [Quantum Volume comparisons](experiments/qv/README.md) and the
  [Tsim GPU study](experiments/tsim-gpu/README.md), with results pushed back from the GPU host.
