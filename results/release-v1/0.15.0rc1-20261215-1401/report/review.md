# release-v1 — a60b3f90-415b-4115-a08d-c3914fcee07f

Classification: **official**. Collected 2026-12-15T18:56:52.247966Z.
Source: `b3b293659967bf3784b005da6c3ed8f25ee2acdf`; dirty: False.
Host: AMD EPYC 9R14 (Linux, x86_64).

## Measured implementations

| Implementation | Exact version | Commit | CPU baseline or backend |
| --- | --- | --- | --- |
| clifft-0.14.0 | 0.14.0 | `4d72003d6351cbf4f5ce3562b62ad82a3496592b` | x86-64-v2 |
| clifft-0.15.0rc1 | 0.15.0rc1 | `13d0c24bd47895fc6e397f051d7f1c05b34170b2` | x86-64-v2 |
| tsim-1.1.0 | 1.1.0 | `0366e40e1d5ad6801e4bc193c50cf2185a765dc5` | Numba JIT |
| xtim-4.4.0 | 4.4.0 | `112136dcacde6f0d49e66dfce5e0a5c27a25f0f0` | unspecified |
| symft-2026.10.8 | 2026.10.8 | `81d28499b6da8c0b84b7567482c4692f509bd416` | avx512 |
| stim-1.16.0 | 1.16.0 | `e2fc1eca7fd21684d433aa5f10f4504ea4860d07` | stim._stim_sse2 |

## Peer coverage

Each row counts pairs. Either simulator can cause a failure.
Derived counts include reducing the peer’s survivor records inside the timer.
Wins count higher Clifft medians among measured pairs in the same execution.
They do not establish statistical significance. Reused peers have no win count.

| Job | Cores | Peer | Wins | Measured | Out of scope | Failed | Disagrees | Absent |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| survivor-counts | 1 | Tsim (derived) | 10 | 10 | 0 | 0 | 0 | 0 |
| survivor-counts | 1 | xtim (derived) | 2 | 6 | 4 | 0 | 0 | 0 |
| survivor-counts | 1 | SymFT | 7 | 7 | 3 | 0 | 0 | 0 |
| survivor-counts | 1 | Stim | 0 | 0 | 10 | 0 | 0 | 0 |
| survivor-records | 1 | Tsim | 9 | 10 | 0 | 0 | 0 | 0 |
| survivor-records | 1 | xtim | 0 | 6 | 4 | 0 | 0 | 0 |
| survivor-records | 1 | SymFT | 0 | 0 | 10 | 0 | 0 | 0 |
| survivor-records | 1 | Stim | 0 | 0 | 10 | 0 | 0 | 0 |
| records | 1 | Tsim | 13 | 16 | 1 | 1 | 0 | 0 |
| records | 1 | xtim | 2 | 10 | 7 | 1 | 0 | 0 |
| records | 1 | SymFT | 0 | 0 | 18 | 0 | 0 | 0 |
| records | 1 | Stim | 1 | 1 | 17 | 0 | 0 | 0 |
| survivor-counts | 8 | Tsim (derived) | 10 | 10 | 0 | 0 | 0 | 0 |
| survivor-counts | 8 | xtim (derived) | 2 | 6 | 4 | 0 | 0 | 0 |
| survivor-counts | 8 | SymFT | 7 | 7 | 3 | 0 | 0 | 0 |
| survivor-counts | 8 | Stim | 0 | 0 | 10 | 0 | 0 | 0 |
| survivor-records | 8 | Tsim | 9 | 10 | 0 | 0 | 0 | 0 |
| survivor-records | 8 | xtim | 1 | 6 | 4 | 0 | 0 | 0 |
| survivor-records | 8 | SymFT | 0 | 0 | 10 | 0 | 0 | 0 |
| survivor-records | 8 | Stim | 0 | 0 | 10 | 0 | 0 | 0 |
| records | 8 | Tsim | 16 | 16 | 1 | 1 | 0 | 0 |
| records | 8 | xtim | 4 | 10 | 7 | 1 | 0 | 0 |
| records | 8 | SymFT | 0 | 0 | 18 | 0 | 0 | 0 |
| records | 8 | Stim | 0 | 0 | 18 | 0 | 0 | 0 |

## Outcomes

| Case | Outcome | Detail |
| --- | --- | --- |
| msc-d3-inject-cultivate-p1e-3--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 957609029/1394343936 accepted, 870 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 79130449/549715968 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-previous | measured | 3 samples; batch 2048; 1 physical cores, 36007085/409731072 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 50337451/631242752 accepted, 21234194 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 334105844/895221760 accepted, 4 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous | measured | 3 samples; batch 341; 1 physical cores, 244541/31588352 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-previous | measured | 3 samples; batch 2048; 1 physical cores, 32571973123/33064484864 accepted, 1178 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 6421729/54902784 accepted, 3218447 observable ones |
| fold-transversal-d3-p1e-3--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 782898959/1044381696 accepted, 77 observable ones |
| fold-transversal-d5-p1e-3--clifft-previous | measured | 3 samples; batch 8192; 1 physical cores, 57122446/357040128 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 1177967841/1715208192 accepted, 1043 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 81848825/568590336 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-current | measured | 3 samples; batch 2048; 1 physical cores, 35937703/408944640 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 50672328/635437056 accepted, 21375333 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 334594752/896532480 accepted, 4 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current | measured | 3 samples; batch 341; 1 physical cores, 243239/31424512 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-current | measured | 3 samples; batch 2048; 1 physical cores, 32700833131/33195294720 accepted, 1182 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 6427500/54951936 accepted, 3221183 observable ones |
| fold-transversal-d3-p1e-3--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 1116168229/1488977920 accepted, 110 observable ones |
| fold-transversal-d5-p1e-3--clifft-current | measured | 3 samples; batch 8192; 1 physical cores, 73734605/460849152 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 497990600/725090304 accepted, 429 observable ones |
| msc-d5-inject-cultivate-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 60456995/419954688 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 33170980/377487360 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 30354663/380633088 accepted, 12798088 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 200176328/536346624 accepted, 1 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 5239/671744 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 675555759/685768704 accepted, 32 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 2981889/25509888 accepted, 1494884 observable ones |
| fold-transversal-d3-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 469277494/625999872 accepted, 55 observable ones |
| fold-transversal-d5-p1e-3--tsim-current | measured | 3 samples; batch unknown; 1 physical cores, 17618563/110100480 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, xdem, 1734152526/2524971008 accepted, 1516 observable ones |
| msc-d5-inject-cultivate-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, xdem, 109597251/761266176 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, xdem, 80315010/913833984 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, xdem, 7524324804/7638089728 accepted, 247 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, twirl, 4138851/35389440 accepted, 2074794 observable ones |
| fold-transversal-d5-p1e-3--xtim-current | measured | 3 samples; batch unknown; 1 physical cores, xdem, 125960882/787218432 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--symft-current | measured | 3 samples; batch 2048; 1 physical cores, 48603635/70778880 accepted, 39 observable ones |
| msc-d5-inject-cultivate-p1e-3--symft-current | measured | 3 samples; batch 32; 1 physical cores, 339642/2359296 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--symft-current | measured | 3 samples; batch 2048; 1 physical cores, 14033253/159645696 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--symft-current | measured | 3 samples; batch 1024; 1 physical cores, 5584045/69992448 accepted, 2356363 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--symft-current | measured | 3 samples; batch 256; 1 physical cores, 4108634/11010048 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--symft-current | measured | 3 samples; batch 1; 1 physical cores, 376/49152 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--symft-current | measured | 3 samples; batch 1024; 1 physical cores, 42611018/43253760 accepted, 1 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 179652/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 37787/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 2048; 1 physical cores, 22809/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 20831/262144 accepted, 8859 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 97457/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-survivor-records | measured | 3 samples; batch 341; 1 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 2048; 1 physical cores, 258277/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 1944/16384 accepted, 961 observable ones |
| fold-transversal-d3-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 196419/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--clifft-previous-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 42154/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 179652/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 37787/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 2048; 1 physical cores, 22809/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 20831/262144 accepted, 8859 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 97457/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-survivor-records | measured | 3 samples; batch 341; 1 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 2048; 1 physical cores, 258277/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 1944/16384 accepted, 962 observable ones |
| fold-transversal-d3-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 196408/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--clifft-current-survivor-records | measured | 3 samples; batch 8192; 1 physical cores, 42154/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 180103/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 37878/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 23166/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 21018/262144 accepted, 8915 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 97829/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 258262/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 1998/16384 accepted, 984 observable ones |
| fold-transversal-d3-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 196753/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--tsim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, 41935/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, xdem, 179953/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, xdem, 37865/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, xdem, 22999/262144 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, xdem, 258137/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, twirl, 1869/16384 accepted, 956 observable ones |
| fold-transversal-d5-p1e-3--xtim-current-survivor-records | measured | 3 samples; batch unknown; 1 physical cores, xdem, 41741/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-records | measured | 3 samples; batch 8192; 1 physical cores |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-records | measured | 3 samples; batch 512; 1 physical cores |
| surface-code-d7-r7-p1e-3--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| distillation-color-code-85q-p5e-2--clifft-previous-records | measured | 3 samples; batch 8192; 1 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-records | measured | 3 samples; batch 8192; 1 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-records | measured | 3 samples; batch 1; 1 physical cores |
| quantum-volume-q10-seed42-all-observables--clifft-previous-records | measured | 3 samples; batch 2730; 1 physical cores |
| quantum-volume-q20-seed42-all-observables--clifft-previous-records | measured | 3 samples; batch 2; 1 physical cores |
| draper-adder-m16-basis-all-observables--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| distillation-15to1-rm15-p1e-3--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| bt27-direct-x--clifft-previous-records | measured | 3 samples; batch 1; 1 physical cores |
| bt81-direct-x--clifft-previous-records | measured | 3 samples; batch 512; 1 physical cores |
| reed-muller-measured--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-records | measured | 3 samples; batch 512; 1 physical cores |
| fold-transversal-d3-p1e-3--clifft-previous-records | measured | 3 samples; batch 8192; 1 physical cores |
| fold-transversal-d5-p1e-3--clifft-previous-records | measured | 3 samples; batch 128; 1 physical cores |
| cain-15to1-d5-p1e-3--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| cain-15to1-d9-p1e-3--clifft-previous-records | measured | 3 samples; batch 2048; 1 physical cores |
| msc-d3-inject-cultivate-p1e-3--clifft-current-records | measured | 3 samples; batch 8192; 1 physical cores |
| msc-d5-inject-cultivate-p1e-3--clifft-current-records | measured | 3 samples; batch 512; 1 physical cores |
| surface-code-d7-r7-p1e-3--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| distillation-color-code-85q-p5e-2--clifft-current-records | measured | 3 samples; batch 8192; 1 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-records | measured | 3 samples; batch 8192; 1 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-records | measured | 3 samples; batch 1; 1 physical cores |
| quantum-volume-q10-seed42-all-observables--clifft-current-records | measured | 3 samples; batch 2730; 1 physical cores |
| quantum-volume-q20-seed42-all-observables--clifft-current-records | measured | 3 samples; batch 2; 1 physical cores |
| draper-adder-m16-basis-all-observables--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| distillation-15to1-rm15-p1e-3--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| bt27-direct-x--clifft-current-records | measured | 3 samples; batch 5461; 1 physical cores |
| bt81-direct-x--clifft-current-records | measured | 3 samples; batch 8192; 1 physical cores |
| reed-muller-measured--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-records | measured | 3 samples; batch 512; 1 physical cores |
| fold-transversal-d3-p1e-3--clifft-current-records | measured | 3 samples; batch 8192; 1 physical cores |
| fold-transversal-d5-p1e-3--clifft-current-records | measured | 3 samples; batch 128; 1 physical cores |
| cain-15to1-d5-p1e-3--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| cain-15to1-d9-p1e-3--clifft-current-records | measured | 3 samples; batch 2048; 1 physical cores |
| msc-d3-inject-cultivate-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| msc-d5-inject-cultivate-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| surface-code-d7-r7-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| distillation-color-code-85q-p5e-2--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| quantum-volume-q10-seed42-all-observables--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| quantum-volume-q20-seed42-all-observables--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| draper-adder-m16-basis-all-observables--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| distillation-15to1-rm15-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| bt27-direct-x--tsim-current-records | failed | error during first_call_warmup: WorkerTimeout: worker first_call_warmup exceeded 600 seconds |
| reed-muller-measured--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| fold-transversal-d3-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| fold-transversal-d5-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| cain-15to1-d5-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| cain-15to1-d9-p1e-3--tsim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| msc-d3-inject-cultivate-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, xdem |
| msc-d5-inject-cultivate-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, xdem |
| surface-code-d7-r7-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, xdem |
| distillation-15to1-rm15-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, xdem |
| bt27-direct-x--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, twirl |
| bt81-direct-x--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, twirl |
| reed-muller-measured--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, twirl |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, twirl |
| fold-transversal-d5-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, xdem |
| cain-15to1-d5-p1e-3--xtim-current-records | measured | 3 samples; batch unknown; 1 physical cores, twirl |
| cain-15to1-d9-p1e-3--xtim-current-records | failed | error during setup: WorkerTimeout: worker prepare exceeded 305 seconds |
| surface-code-d7-r7-p1e-3--stim-current-records | measured | 3 samples; batch unknown; 1 physical cores |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 6571894341/9569042432 accepted, 6019 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 587640003/4082106368 accepted, 2 observable ones |
| surface-code-d7-r7-p1e-3--clifft-previous-8c | measured | 3 samples; batch 2048; 8 physical cores, 268992705/3060793344 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 367676537/4609802240 accepted, 155085788 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 2364642214/6335758336 accepted, 42 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-8c | measured | 3 samples; batch 341; 8 physical cores, 1732119/223690752 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-previous-8c | measured | 3 samples; batch 2048; 8 physical cores, 53453946774/54262235136 accepted, 1914 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-8c | measured | 3 samples; batch 2048; 8 physical cores, 35602563/304332800 accepted, 17841152 observable ones |
| fold-transversal-d3-p1e-3--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 5455667588/7277903872 accepted, 556 observable ones |
| fold-transversal-d5-p1e-3--clifft-previous-8c | measured | 3 samples; batch 8192; 8 physical cores, 431477544/2696675328 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 7804634466/11363942400 accepted, 7106 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 613895236/4264558592 accepted, 4 observable ones |
| surface-code-d7-r7-p1e-3--clifft-current-8c | measured | 3 samples; batch 2048; 8 physical cores, 266389135/3031171072 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 369493418/4632608768 accepted, 155851640 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 2387539099/6397100032 accepted, 44 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-8c | measured | 3 samples; batch 341; 8 physical cores, 1731095/223559680 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-current-8c | measured | 3 samples; batch 2048; 8 physical cores, 53448007614/54256205824 accepted, 1914 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-8c | measured | 3 samples; batch 2048; 8 physical cores, 35388097/302497792 accepted, 17733870 observable ones |
| fold-transversal-d3-p1e-3--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 7503100056/10009182208 accepted, 720 observable ones |
| fold-transversal-d5-p1e-3--clifft-current-8c | measured | 3 samples; batch 8192; 8 physical cores, 552105153/3450601472 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 705054148/1026555904 accepted, 618 observable ones |
| msc-d5-inject-cultivate-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 180168841/1251475456 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 239846834/2729181184 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 144215225/1808269312 accepted, 60819713 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 326489070/874774528 accepted, 2 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 25791/3342336 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 951614208/966000640 accepted, 40 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 9554994/81707008 accepted, 4788111 observable ones |
| fold-transversal-d3-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 704131603/939261952 accepted, 74 observable ones |
| fold-transversal-d5-p1e-3--tsim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, 74377203/464781312 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 10220819036/14882177024 accepted, 9237 observable ones |
| msc-d5-inject-cultivate-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 749747983/5208014848 accepted, 1 observable ones |
| surface-code-d7-r7-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 424637499/4832100352 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 23693214653/24051449856 accepted, 860 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl, 13817804/118112256 accepted, 6924286 observable ones |
| fold-transversal-d5-p1e-3--xtim-current-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 969873189/6061555712 accepted, 1 observable ones |
| msc-d3-inject-cultivate-p1e-3--symft-current-8c | measured | 3 samples; batch 2048; 8 physical cores, 378616992/551288832 accepted, 327 observable ones |
| msc-d5-inject-cultivate-p1e-3--symft-current-8c | measured | 3 samples; batch 32; 8 physical cores, 2264925/15728640 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--symft-current-8c | measured | 3 samples; batch 2048; 8 physical cores, 106729964/1214513152 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--symft-current-8c | measured | 3 samples; batch 1024; 8 physical cores, 43306409/542900224 accepted, 18263269 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--symft-current-8c | measured | 3 samples; batch 256; 8 physical cores, 31412141/84148224 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--symft-current-8c | measured | 3 samples; batch 1; 8 physical cores, 376/49152 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--symft-current-8c | measured | 3 samples; batch 1024; 8 physical cores, 340100908/345243648 accepted, 9 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 179652/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 37787/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 22809/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 20831/262144 accepted, 8859 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 97457/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-survivor-records-8c | measured | 3 samples; batch 341; 8 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 258277/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 1964/16384 accepted, 961 observable ones |
| fold-transversal-d3-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 196419/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--clifft-previous-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 42154/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 179652/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 37787/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 22809/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 20831/262144 accepted, 8859 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 97457/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-survivor-records-8c | measured | 3 samples; batch 341; 8 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 258277/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 2048; 8 physical cores, 1964/16384 accepted, 959 observable ones |
| fold-transversal-d3-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 196408/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--clifft-current-survivor-records-8c | measured | 3 samples; batch 8192; 8 physical cores, 42154/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 180103/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 37878/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 23166/262144 accepted, 0 observable ones |
| distillation-color-code-85q-p5e-2--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 21018/262144 accepted, 8915 observable ones |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 97829/262144 accepted, 0 observable ones |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 127/16384 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 258262/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 1998/16384 accepted, 984 observable ones |
| fold-transversal-d3-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 196753/262144 accepted, 0 observable ones |
| fold-transversal-d5-p1e-3--tsim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, 41935/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 179953/262144 accepted, 0 observable ones |
| msc-d5-inject-cultivate-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 37865/262144 accepted, 0 observable ones |
| surface-code-d7-r7-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 22999/262144 accepted, 0 observable ones |
| distillation-15to1-rm15-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 258137/262144 accepted, 0 observable ones |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl, 1869/16384 accepted, 956 observable ones |
| fold-transversal-d5-p1e-3--xtim-current-survivor-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem, 41741/262144 accepted, 0 observable ones |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 512; 8 physical cores |
| surface-code-d7-r7-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| distillation-color-code-85q-p5e-2--clifft-previous-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-records-8c | measured | 3 samples; batch 1; 8 physical cores |
| quantum-volume-q10-seed42-all-observables--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| quantum-volume-q20-seed42-all-observables--clifft-previous-records-8c | measured | 3 samples; batch 2; 8 physical cores |
| draper-adder-m16-basis-all-observables--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| distillation-15to1-rm15-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| bt27-direct-x--clifft-previous-records-8c | measured | 3 samples; batch 1; 8 physical cores |
| bt81-direct-x--clifft-previous-records-8c | measured | 3 samples; batch 512; 8 physical cores |
| reed-muller-measured--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 512; 8 physical cores |
| fold-transversal-d3-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| fold-transversal-d5-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 128; 8 physical cores |
| cain-15to1-d5-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| cain-15to1-d9-p1e-3--clifft-previous-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| msc-d3-inject-cultivate-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| msc-d5-inject-cultivate-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 512; 8 physical cores |
| surface-code-d7-r7-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| distillation-color-code-85q-p5e-2--clifft-current-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-records-8c | measured | 3 samples; batch 1; 8 physical cores |
| quantum-volume-q10-seed42-all-observables--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| quantum-volume-q20-seed42-all-observables--clifft-current-records-8c | measured | 3 samples; batch 2; 8 physical cores |
| draper-adder-m16-basis-all-observables--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| distillation-15to1-rm15-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| bt27-direct-x--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| bt81-direct-x--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| reed-muller-measured--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 512; 8 physical cores |
| fold-transversal-d3-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 8192; 8 physical cores |
| fold-transversal-d5-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 128; 8 physical cores |
| cain-15to1-d5-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| cain-15to1-d9-p1e-3--clifft-current-records-8c | measured | 3 samples; batch 2048; 8 physical cores |
| msc-d3-inject-cultivate-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| msc-d5-inject-cultivate-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| surface-code-d7-r7-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| distillation-color-code-85q-p5e-2--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| quantum-volume-q10-seed42-all-observables--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| quantum-volume-q20-seed42-all-observables--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| draper-adder-m16-basis-all-observables--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| distillation-15to1-rm15-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| bt27-direct-x--tsim-current-records-8c | failed | error during first_call_warmup: WorkerTimeout: worker first_call_warmup exceeded 600 seconds |
| reed-muller-measured--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| fold-transversal-d3-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| fold-transversal-d5-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| cain-15to1-d5-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| cain-15to1-d9-p1e-3--tsim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores |
| msc-d3-inject-cultivate-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem |
| msc-d5-inject-cultivate-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem |
| surface-code-d7-r7-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem |
| distillation-15to1-rm15-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem |
| bt27-direct-x--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl |
| bt81-direct-x--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl |
| reed-muller-measured--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl |
| fold-transversal-d5-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, xdem |
| cain-15to1-d5-p1e-3--xtim-current-records-8c | measured | 3 samples; batch unknown; 8 physical cores, twirl |
| cain-15to1-d9-p1e-3--xtim-current-records-8c | failed | error during setup: WorkerTimeout: worker prepare exceeded 305 seconds |

## Measurements

| Case | Job | Shots per call | Compile (s) | First call (s) | Peak active width | Attempted shots/s (median) | Cores | 8-core / 1-core |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| msc-d3-inject-cultivate-p1e-3--clifft-previous | survivor-counts | 262144 | 0.00571105 | 0.010168 | 4 | 3.09734e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-previous | survivor-counts | 262144 | 0.0490166 | 0.0298569 | 6 | 1.22058e+07 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-previous | survivor-counts | 262144 | 0.0127061 | 0.0347398 | 0 | 9.10029e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-previous | survivor-counts | 262144 | 0.00636006 | 0.020254 | 3 | 1.40171e+07 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous | survivor-counts | 262144 | 0.00307078 | 0.0144234 | 4 | 1.98859e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous | survivor-counts | 16384 | 0.0377137 | 0.0237726 | 13 | 701221 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-previous | survivor-counts | 262144 | 0.000254112 | 0.0012203 | 0 | 7.34795e+08 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous | survivor-counts | 16384 | 1.47339 | 0.0379033 | 6 | 1.21942e+06 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-previous | survivor-counts | 262144 | 0.0136954 | 0.0140946 | 8 | 2.3194e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-previous | survivor-counts | 262144 | 0.103635 | 0.043578 | 8 | 7.93047e+06 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-current | survivor-counts | 262144 | 0.00603566 | 0.00866953 | 4 | 3.81091e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-current | survivor-counts | 262144 | 0.0522563 | 0.0300583 | 6 | 1.2619e+07 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-current | survivor-counts | 262144 | 0.0127857 | 0.0348103 | 0 | 9.07071e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-current | survivor-counts | 262144 | 0.00642154 | 0.0201338 | 3 | 1.41126e+07 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current | survivor-counts | 262144 | 0.00311709 | 0.0142484 | 4 | 1.99114e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current | survivor-counts | 16384 | 0.0385643 | 0.0238372 | 13 | 697690 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-current | survivor-counts | 262144 | 0.000667854 | 0.00125159 | 0 | 7.37645e+08 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current | survivor-counts | 16384 | 1.4737 | 0.0379925 | 6 | 1.22061e+06 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-current | survivor-counts | 262144 | 0.0140011 | 0.0103936 | 8 | 3.30798e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-current | survivor-counts | 262144 | 0.100537 | 0.035367 | 8 | 1.02391e+07 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--tsim-current | survivor-counts | 262144 | 0.0409143 | 13.4742 | 4 | 1.60965e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--tsim-current | survivor-counts | 262144 | 0.242362 | 0.239487 | 6 | 9.33051e+06 | 1 | — |
| surface-code-d7-r7-p1e-3--tsim-current | survivor-counts | 262144 | 0.188984 | 0.869289 | 0 | 8.38807e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--tsim-current | survivor-counts | 262144 | 0.0416192 | 0.252535 | 3 | 8.45455e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current | survivor-counts | 262144 | 0.0292241 | 0.250056 | 4 | 1.19026e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current | survivor-counts | 16384 | 0.522564 | 1.37315 | 11 | 14245 | 1 | — |
| distillation-15to1-rm15-p1e-3--tsim-current | survivor-counts | 262144 | 0.0150902 | 0.241869 | 4 | 1.52387e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current | survivor-counts | 16384 | 4.86625 | 0.197 | 6 | 566291 | 1 | — |
| fold-transversal-d3-p1e-3--tsim-current | survivor-counts | 262144 | 0.0830939 | 0.243728 | 6 | 1.39016e+07 | 1 | — |
| fold-transversal-d5-p1e-3--tsim-current | survivor-counts | 262144 | 0.659566 | 0.277237 | 8 | 2.44516e+06 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--xtim-current | survivor-counts | 262144 | 0.00335369 | 0.00499089 | — | 5.60992e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--xtim-current | survivor-counts | 262144 | 0.0139586 | 0.0156913 | — | 1.69046e+07 | 1 | — |
| surface-code-d7-r7-p1e-3--xtim-current | survivor-counts | 262144 | 0.0100055 | 0.013172 | — | 2.02989e+07 | 1 | — |
| distillation-15to1-rm15-p1e-3--xtim-current | survivor-counts | 262144 | 0.00214665 | 0.00185312 | — | 1.69731e+08 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current | survivor-counts | 16384 | 1.71771 | 0.0237114 | — | 785714 | 1 | — |
| fold-transversal-d5-p1e-3--xtim-current | survivor-counts | 262144 | 0.296042 | 0.0153093 | — | 1.74819e+07 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--symft-current | survivor-counts | 262144 | 0.0040747 | 0.168051 | 4 | 1.56055e+06 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--symft-current | survivor-counts | 262144 | 0.0411489 | 5.88413 | 10 | 44804.7 | 1 | — |
| surface-code-d7-r7-p1e-3--symft-current | survivor-counts | 262144 | 0.0219044 | 0.0750898 | 0 | 3.53489e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--symft-current | survivor-counts | 262144 | 0.00347116 | 0.169577 | 5 | 1.54806e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--symft-current | survivor-counts | 262144 | 0.00219387 | 1.11979 | 7 | 234209 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--symft-current | survivor-counts | 16384 | 0.0309616 | 259.656 | 22 | 63.0472 | 1 | — |
| distillation-15to1-rm15-p1e-3--symft-current | survivor-counts | 262144 | 0.000979575 | 0.274421 | 5 | 955450 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.00591773 | 0.0158619 | 4 | 1.96487e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.0491637 | 0.0372004 | 6 | 9.92681e+06 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.0127212 | 0.0462479 | 0 | 6.83771e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-previous-survivor-records | survivor-records | 262144 | 0.00633319 | 0.0220489 | 3 | 1.29821e+07 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-survivor-records | survivor-records | 262144 | 0.00306424 | 0.0181978 | 4 | 1.55707e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-survivor-records | survivor-records | 16384 | 0.0377968 | 0.0237071 | 13 | 701088 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.000239731 | 0.00449203 | 0 | 8.80777e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-survivor-records | survivor-records | 16384 | 1.48546 | 0.0798612 | 6 | 756119 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.0136571 | 0.0220113 | 8 | 1.49134e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-previous-survivor-records | survivor-records | 262144 | 0.103719 | 0.0552954 | 8 | 6.73904e+06 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.00610007 | 0.0142616 | 4 | 2.2359e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.052058 | 0.0375324 | 6 | 1.02595e+07 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.0127871 | 0.0463471 | 0 | 6.82419e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-current-survivor-records | survivor-records | 262144 | 0.00640665 | 0.0220451 | 3 | 1.29796e+07 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-survivor-records | survivor-records | 262144 | 0.0031312 | 0.0180631 | 4 | 1.5763e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-survivor-records | survivor-records | 16384 | 0.0384111 | 0.0240378 | 13 | 692184 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.000664854 | 0.00426789 | 0 | 9.49383e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-survivor-records | survivor-records | 16384 | 1.49112 | 0.079033 | 6 | 752481 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.0140602 | 0.0179374 | 8 | 1.86846e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-current-survivor-records | survivor-records | 262144 | 0.100623 | 0.0458251 | 8 | 8.35066e+06 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.0403885 | 0.255705 | 4 | 1.61539e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.244157 | 0.241112 | 6 | 9.3236e+06 | 1 | — |
| surface-code-d7-r7-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.188659 | 0.218843 | 0 | 8.38668e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--tsim-current-survivor-records | survivor-records | 262144 | 0.041053 | 0.255211 | 3 | 8.45662e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-survivor-records | survivor-records | 262144 | 0.0293275 | 0.252474 | 4 | 1.19801e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-survivor-records | survivor-records | 16384 | 0.519562 | 1.40051 | 11 | 14131.4 | 1 | — |
| distillation-15to1-rm15-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.0150785 | 0.241822 | 4 | 1.45805e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-survivor-records | survivor-records | 16384 | 4.87928 | 0.196864 | 6 | 565655 | 1 | — |
| fold-transversal-d3-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.0839391 | 0.245676 | 6 | 1.3908e+07 | 1 | — |
| fold-transversal-d5-p1e-3--tsim-current-survivor-records | survivor-records | 262144 | 0.656185 | 0.277012 | 8 | 2.43632e+06 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--xtim-current-survivor-records | survivor-records | 262144 | 0.00335448 | 0.00489298 | — | 5.67729e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--xtim-current-survivor-records | survivor-records | 262144 | 0.0139063 | 0.014685 | — | 1.80598e+07 | 1 | — |
| surface-code-d7-r7-p1e-3--xtim-current-survivor-records | survivor-records | 262144 | 0.00985239 | 0.0132065 | — | 2.01425e+07 | 1 | — |
| distillation-15to1-rm15-p1e-3--xtim-current-survivor-records | survivor-records | 262144 | 0.00214415 | 0.00162754 | — | 1.80801e+08 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-survivor-records | survivor-records | 16384 | 1.76231 | 0.0242214 | — | 791906 | 1 | — |
| fold-transversal-d5-p1e-3--xtim-current-survivor-records | survivor-records | 262144 | 0.299008 | 0.0150854 | — | 1.76635e+07 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-records | records | 262144 | 0.00575838 | 0.017896 | 4 | 1.67969e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-records | records | 262144 | 0.0487854 | 0.271659 | 6 | 989630 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-previous-records | records | 262144 | 0.0126208 | 0.0475038 | 0 | 7.69175e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-previous-records | records | 262144 | 0.00612019 | 0.037256 | 3 | 7.46371e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-records | records | 262144 | 0.00334071 | 0.0280881 | 4 | 1.01737e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-records | records | 16384 | 0.0436495 | 0.968331 | 11 | 16955.4 | 1 | — |
| quantum-volume-q10-seed42-all-observables--clifft-previous-records | records | 16384 | 0.0313321 | 0.0129688 | 10 | 2.66954e+06 | 1 | — |
| quantum-volume-q20-seed42-all-observables--clifft-previous-records | records | 32 | 0.500791 | 2.70786 | 20 | 11.7198 | 1 | — |
| draper-adder-m16-basis-all-observables--clifft-previous-records | records | 262144 | 0.00264116 | 0.0025049 | 0 | 2.34701e+08 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-previous-records | records | 262144 | 0.000250002 | 0.00261319 | 0 | 1.79127e+08 | 1 | — |
| bt27-direct-x--clifft-previous-records | records | 16384 | 0.0151475 | 0.0725698 | 9 | 228750 | 1 | — |
| bt81-direct-x--clifft-previous-records | records | 16384 | 0.111397 | 0.00891582 | 6 | 2.11515e+06 | 1 | — |
| reed-muller-measured--clifft-previous-records | records | 262144 | 0.000493862 | 0.00395212 | 1 | 9.0047e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-records | records | 16384 | 1.4372 | 0.0858571 | 6 | 318985 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-previous-records | records | 262144 | 0.0131289 | 0.0250023 | 6 | 1.22092e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-previous-records | records | 262144 | 0.101869 | 2.41799 | 8 | 111591 | 1 | — |
| cain-15to1-d5-p1e-3--clifft-previous-records | records | 16384 | 0.21169 | 0.0718049 | 4 | 940219 | 1 | — |
| cain-15to1-d9-p1e-3--clifft-previous-records | records | 16384 | 1.00926 | 0.2621 | 4 | 270564 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-current-records | records | 262144 | 0.00599741 | 0.0151481 | 4 | 2.03004e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--clifft-current-records | records | 262144 | 0.0514247 | 0.29292 | 6 | 920700 | 1 | — |
| surface-code-d7-r7-p1e-3--clifft-current-records | records | 262144 | 0.0126327 | 0.0474549 | 0 | 7.66931e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--clifft-current-records | records | 262144 | 0.00620116 | 0.0399211 | 3 | 6.95599e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-records | records | 262144 | 0.0033544 | 0.0284358 | 4 | 1.00675e+07 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-records | records | 16384 | 0.0441693 | 0.963905 | 11 | 17037.3 | 1 | — |
| quantum-volume-q10-seed42-all-observables--clifft-current-records | records | 16384 | 0.0314574 | 0.013042 | 10 | 2.63123e+06 | 1 | — |
| quantum-volume-q20-seed42-all-observables--clifft-current-records | records | 32 | 0.502589 | 2.71887 | 20 | 11.6684 | 1 | — |
| draper-adder-m16-basis-all-observables--clifft-current-records | records | 262144 | 0.00267646 | 0.0028108 | 0 | 1.91015e+08 | 1 | — |
| distillation-15to1-rm15-p1e-3--clifft-current-records | records | 262144 | 0.000658463 | 0.00256311 | 0 | 1.80223e+08 | 1 | — |
| bt27-direct-x--clifft-current-records | records | 16384 | 0.0156532 | 0.00639606 | 9 | 7.165e+06 | 1 | — |
| bt81-direct-x--clifft-current-records | records | 16384 | 0.112907 | 0.00366424 | 6 | 6.46641e+06 | 1 | — |
| reed-muller-measured--clifft-current-records | records | 262144 | 0.000891725 | 0.00385504 | 1 | 9.21149e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-records | records | 16384 | 1.44755 | 0.083218 | 6 | 342182 | 1 | — |
| fold-transversal-d3-p1e-3--clifft-current-records | records | 262144 | 0.0133732 | 0.0212255 | 6 | 1.466e+07 | 1 | — |
| fold-transversal-d5-p1e-3--clifft-current-records | records | 262144 | 0.0987236 | 2.32573 | 8 | 113138 | 1 | — |
| cain-15to1-d5-p1e-3--clifft-current-records | records | 16384 | 0.213623 | 0.0723823 | 4 | 932244 | 1 | — |
| cain-15to1-d9-p1e-3--clifft-current-records | records | 16384 | 1.00861 | 0.265982 | 4 | 270199 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--tsim-current-records | records | 262144 | 0.0398035 | 0.244514 | 4 | 1.27728e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--tsim-current-records | records | 262144 | 0.243844 | 0.682038 | 6 | 603009 | 1 | — |
| surface-code-d7-r7-p1e-3--tsim-current-records | records | 262144 | 0.18785 | 0.219887 | 0 | 8.08798e+06 | 1 | — |
| distillation-color-code-85q-p5e-2--tsim-current-records | records | 262144 | 0.0413495 | 0.269994 | 3 | 5.86929e+06 | 1 | — |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-records | records | 262144 | 0.0289532 | 0.254081 | 4 | 9.3756e+06 | 1 | — |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-records | records | 16384 | 0.518276 | 16.8889 | 11 | 983.918 | 1 | — |
| quantum-volume-q10-seed42-all-observables--tsim-current-records | records | 16384 | 0.30427 | 0.236514 | 10 | 2.21815e+06 | 1 | — |
| quantum-volume-q20-seed42-all-observables--tsim-current-records | records | 32 | 4.10725 | 7.2712 | 20 | 4.63468 | 1 | — |
| draper-adder-m16-basis-all-observables--tsim-current-records | records | 262144 | 0.0350831 | 0.193985 | 0 | 4.04113e+08 | 1 | — |
| distillation-15to1-rm15-p1e-3--tsim-current-records | records | 262144 | 0.0150711 | 0.236795 | 4 | 1.88952e+07 | 1 | — |
| bt27-direct-x--tsim-current-records | records | 16384 | 0.254793 | — | 26 | — | 1 | — |
| reed-muller-measured--tsim-current-records | records | 262144 | 0.007624 | 0.231824 | 1 | 2.28753e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-records | records | 16384 | 4.85392 | 0.225702 | 6 | 273242 | 1 | — |
| fold-transversal-d3-p1e-3--tsim-current-records | records | 262144 | 0.0835297 | 0.257736 | 6 | 7.49043e+06 | 1 | — |
| fold-transversal-d5-p1e-3--tsim-current-records | records | 262144 | 0.654568 | 6.03586 | 8 | 44877.3 | 1 | — |
| cain-15to1-d5-p1e-3--tsim-current-records | records | 16384 | 1.99201 | 0.229565 | 4 | 921382 | 1 | — |
| cain-15to1-d9-p1e-3--tsim-current-records | records | 16384 | 11.6468 | 0.215814 | 4 | 343942 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--xtim-current-records | records | 262144 | 0.00335156 | 0.00778882 | — | 3.73477e+07 | 1 | — |
| msc-d5-inject-cultivate-p1e-3--xtim-current-records | records | 262144 | 0.0139595 | 0.0477078 | — | 5.7773e+06 | 1 | — |
| surface-code-d7-r7-p1e-3--xtim-current-records | records | 262144 | 0.010052 | 0.0131242 | — | 2.12335e+07 | 1 | — |
| distillation-15to1-rm15-p1e-3--xtim-current-records | records | 262144 | 0.00214558 | 0.00136886 | — | 2.27212e+08 | 1 | — |
| bt27-direct-x--xtim-current-records | records | 16384 | 0.0597621 | 0.00982262 | — | 8.11881e+06 | 1 | — |
| bt81-direct-x--xtim-current-records | records | 16384 | 0.530167 | 0.0101785 | — | 8.01105e+06 | 1 | — |
| reed-muller-measured--xtim-current-records | records | 262144 | 0.00345454 | 0.00976708 | — | 2.75946e+07 | 1 | — |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-records | records | 16384 | 1.74074 | 0.0386967 | — | 617367 | 1 | — |
| fold-transversal-d5-p1e-3--xtim-current-records | records | 262144 | 0.29797 | 0.0514432 | — | 5.17691e+06 | 1 | — |
| cain-15to1-d5-p1e-3--xtim-current-records | records | 16384 | 269.677 | 26.8435 | — | 61814.8† | 1 | — |
| cain-15to1-d9-p1e-3--xtim-current-records | records | 16384 | — | — | — | — | 1 | — |
| surface-code-d7-r7-p1e-3--stim-current-records | records | 262144 | 0.000130271 | 0.387217 | — | 859075 | 1 | — |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.00573349 | 0.00336761 | 4 | 2.12648e+08 | 8 | 6.866× |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.0492966 | 0.0118795 | 6 | 9.0738e+07 | 8 | 7.434× |
| surface-code-d7-r7-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.0128222 | 0.00979325 | 0 | 6.8014e+07 | 8 | 7.474× |
| distillation-color-code-85q-p5e-2--clifft-previous-8c | survivor-counts | 262144 | 0.00638419 | 0.00461521 | 3 | 1.02434e+08 | 8 | 7.308× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-8c | survivor-counts | 262144 | 0.00307559 | 0.00340305 | 4 | 1.40798e+08 | 8 | 7.08× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-8c | survivor-counts | 16384 | 0.0372261 | 0.00538062 | 13 | 4.9687e+06 | 8 | 7.086× |
| distillation-15to1-rm15-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.000240601 | 0.00194098 | 0 | 1.2053e+09 | 8 | 1.64× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-8c | survivor-counts | 16384 | 1.49313 | 0.0272976 | 6 | 6.75996e+06 | 8 | 5.544× |
| fold-transversal-d3-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.0137094 | 0.00491133 | 8 | 1.61728e+08 | 8 | 6.973× |
| fold-transversal-d5-p1e-3--clifft-previous-8c | survivor-counts | 262144 | 0.102914 | 0.0157204 | 8 | 5.99384e+07 | 8 | 7.558× |
| msc-d3-inject-cultivate-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.00594657 | 0.00329547 | 4 | 2.5253e+08 | 8 | 6.626× |
| msc-d5-inject-cultivate-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.0517204 | 0.012541 | 6 | 9.47582e+07 | 8 | 7.509× |
| surface-code-d7-r7-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.0126025 | 0.00978513 | 0 | 6.73639e+07 | 8 | 7.427× |
| distillation-color-code-85q-p5e-2--clifft-current-8c | survivor-counts | 262144 | 0.00642237 | 0.00464059 | 3 | 1.02942e+08 | 8 | 7.294× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-8c | survivor-counts | 262144 | 0.00311853 | 0.00331861 | 4 | 1.42169e+08 | 8 | 7.14× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-8c | survivor-counts | 16384 | 0.038302 | 0.00520138 | 13 | 4.96758e+06 | 8 | 7.12× |
| distillation-15to1-rm15-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.000658033 | 0.00184039 | 0 | 1.20545e+09 | 8 | 1.634× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-8c | survivor-counts | 16384 | 1.49853 | 0.0269085 | 6 | 6.71982e+06 | 8 | 5.505× |
| fold-transversal-d3-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.0139682 | 0.00425547 | 8 | 2.22448e+08 | 8 | 6.725× |
| fold-transversal-d5-p1e-3--clifft-current-8c | survivor-counts | 262144 | 0.100315 | 0.0138068 | 8 | 7.67153e+07 | 8 | 7.492× |
| msc-d3-inject-cultivate-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.0400393 | 1.35538 | 4 | 2.28831e+07 | 8 | 1.422× |
| msc-d5-inject-cultivate-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.243786 | 0.225708 | 6 | 2.78844e+07 | 8 | 2.989× |
| surface-code-d7-r7-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.189258 | 1.74409 | 0 | 6.06385e+07 | 8 | 7.229× |
| distillation-color-code-85q-p5e-2--tsim-current-8c | survivor-counts | 262144 | 0.0416644 | 0.235501 | 3 | 4.01669e+07 | 8 | 4.751× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-8c | survivor-counts | 262144 | 0.0289929 | 0.248847 | 4 | 1.93944e+07 | 8 | 1.629× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-8c | survivor-counts | 16384 | 0.515237 | 0.48082 | 11 | 74210.9 | 8 | 5.21× |
| distillation-15to1-rm15-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.014945 | 0.237029 | 4 | 2.15899e+07 | 8 | 1.417× |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-8c | survivor-counts | 16384 | 4.8656 | 0.193223 | 6 | 1.81654e+06 | 8 | 3.208× |
| fold-transversal-d3-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.0835221 | 0.245468 | 6 | 2.08711e+07 | 8 | 1.501× |
| fold-transversal-d5-p1e-3--tsim-current-8c | survivor-counts | 262144 | 0.659048 | 0.19847 | 8 | 1.03442e+07 | 8 | 4.23× |
| msc-d3-inject-cultivate-p1e-3--xtim-current-8c | survivor-counts | 262144 | 0.00336522 | 0.00145503 | — | 3.30695e+08 | 8 | 5.895× |
| msc-d5-inject-cultivate-p1e-3--xtim-current-8c | survivor-counts | 262144 | 0.0141239 | 0.00300019 | — | 1.15714e+08 | 8 | 6.845× |
| surface-code-d7-r7-p1e-3--xtim-current-8c | survivor-counts | 262144 | 0.00995978 | 0.00383402 | — | 1.07385e+08 | 8 | 5.29× |
| distillation-15to1-rm15-p1e-3--xtim-current-8c | survivor-counts | 262144 | 0.00212563 | 0.00108721 | — | 5.35009e+08 | 8 | 3.152× |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-8c | survivor-counts | 16384 | 1.74355 | 0.0217952 | — | 2.62493e+06 | 8 | 3.341× |
| fold-transversal-d5-p1e-3--xtim-current-8c | survivor-counts | 262144 | 0.303091 | 0.00320564 | — | 1.34692e+08 | 8 | 7.705× |
| msc-d3-inject-cultivate-p1e-3--symft-current-8c | survivor-counts | 262144 | 0.00887035 | 0.0223994 | 4 | 1.22455e+07 | 8 | 7.847× |
| msc-d5-inject-cultivate-p1e-3--symft-current-8c | survivor-counts | 262144 | 0.0453983 | 0.772741 | 10 | 343575 | 8 | 7.668× |
| surface-code-d7-r7-p1e-3--symft-current-8c | survivor-counts | 262144 | 0.0292499 | 0.0117901 | 0 | 2.69795e+07 | 8 | 7.632× |
| distillation-color-code-85q-p5e-2--symft-current-8c | survivor-counts | 262144 | 0.00776403 | 0.0223137 | 5 | 1.20513e+07 | 8 | 7.785× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--symft-current-8c | survivor-counts | 262144 | 0.00584443 | 0.141116 | 7 | 1.86219e+06 | 8 | 7.951× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--symft-current-8c | survivor-counts | 16384 | 0.133691 | 237.657 | 22 | 68.7519 | 8 | 1.09× |
| distillation-15to1-rm15-p1e-3--symft-current-8c | survivor-counts | 262144 | 0.00480407 | 0.0344391 | 5 | 7.66365e+06 | 8 | 8.021× |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.00587371 | 0.00471206 | 4 | 1.38881e+08 | 8 | 7.068× |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.0488752 | 0.0150116 | 6 | 7.41358e+07 | 8 | 7.468× |
| surface-code-d7-r7-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.0125295 | 0.0133091 | 0 | 5.11166e+07 | 8 | 7.476× |
| distillation-color-code-85q-p5e-2--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.00619377 | 0.00513395 | 3 | 9.48075e+07 | 8 | 7.303× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.00306066 | 0.00416841 | 4 | 1.12096e+08 | 8 | 7.199× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-survivor-records-8c | survivor-records | 16384 | 0.0374065 | 0.00524694 | 13 | 4.91733e+06 | 8 | 7.014× |
| distillation-15to1-rm15-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.000233092 | 0.00241659 | 0 | 4.48381e+08 | 8 | 5.091× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 16384 | 1.48563 | 0.0660723 | 6 | 4.62443e+06 | 8 | 6.116× |
| fold-transversal-d3-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.0136763 | 0.00745135 | 8 | 1.07453e+08 | 8 | 7.205× |
| fold-transversal-d5-p1e-3--clifft-previous-survivor-records-8c | survivor-records | 262144 | 0.102891 | 0.0224229 | 8 | 5.09752e+07 | 8 | 7.564× |
| msc-d3-inject-cultivate-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.00608239 | 0.00461977 | 4 | 1.55582e+08 | 8 | 6.958× |
| msc-d5-inject-cultivate-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.0517271 | 0.0160256 | 6 | 7.6763e+07 | 8 | 7.482× |
| surface-code-d7-r7-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.0124057 | 0.0133667 | 0 | 5.09401e+07 | 8 | 7.465× |
| distillation-color-code-85q-p5e-2--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.00643593 | 0.00516799 | 3 | 9.48731e+07 | 8 | 7.309× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.00311242 | 0.00413878 | 4 | 1.14392e+08 | 8 | 7.257× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-survivor-records-8c | survivor-records | 16384 | 0.0382403 | 0.00524648 | 13 | 4.92919e+06 | 8 | 7.121× |
| distillation-15to1-rm15-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.000645553 | 0.00245651 | 0 | 4.7405e+08 | 8 | 4.993× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-survivor-records-8c | survivor-records | 16384 | 1.49436 | 0.0637936 | 6 | 4.60086e+06 | 8 | 6.114× |
| fold-transversal-d3-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.0139755 | 0.0072953 | 8 | 1.3191e+08 | 8 | 7.06× |
| fold-transversal-d5-p1e-3--clifft-current-survivor-records-8c | survivor-records | 262144 | 0.101216 | 0.0194946 | 8 | 6.31513e+07 | 8 | 7.562× |
| msc-d3-inject-cultivate-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.039917 | 0.237569 | 4 | 2.26948e+07 | 8 | 1.405× |
| msc-d5-inject-cultivate-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.244109 | 0.222712 | 6 | 2.77171e+07 | 8 | 2.973× |
| surface-code-d7-r7-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.188828 | 0.195323 | 0 | 6.05498e+07 | 8 | 7.22× |
| distillation-color-code-85q-p5e-2--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.041632 | 0.238959 | 3 | 4.02059e+07 | 8 | 4.754× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.0294587 | 0.2341 | 4 | 1.93412e+07 | 8 | 1.614× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-survivor-records-8c | survivor-records | 16384 | 0.519303 | 0.487091 | 11 | 75107.2 | 8 | 5.315× |
| distillation-15to1-rm15-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.0150266 | 0.245063 | 4 | 2.10879e+07 | 8 | 1.446× |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-survivor-records-8c | survivor-records | 16384 | 4.89348 | 0.185465 | 6 | 1.82248e+06 | 8 | 3.222× |
| fold-transversal-d3-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.0830124 | 0.236962 | 6 | 2.03805e+07 | 8 | 1.465× |
| fold-transversal-d5-p1e-3--tsim-current-survivor-records-8c | survivor-records | 262144 | 0.656002 | 0.196129 | 8 | 1.02733e+07 | 8 | 4.217× |
| msc-d3-inject-cultivate-p1e-3--xtim-current-survivor-records-8c | survivor-records | 262144 | 0.00336248 | 0.00129485 | — | 3.57144e+08 | 8 | 6.291× |
| msc-d5-inject-cultivate-p1e-3--xtim-current-survivor-records-8c | survivor-records | 262144 | 0.0138376 | 0.00278879 | — | 1.19652e+08 | 8 | 6.625× |
| surface-code-d7-r7-p1e-3--xtim-current-survivor-records-8c | survivor-records | 262144 | 0.0101393 | 0.00378315 | — | 1.17271e+08 | 8 | 5.822× |
| distillation-15to1-rm15-p1e-3--xtim-current-survivor-records-8c | survivor-records | 262144 | 0.00214517 | 0.000873304 | — | 7.05852e+08 | 8 | 3.904× |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-survivor-records-8c | survivor-records | 16384 | 1.78618 | 0.020576 | — | 2.63162e+06 | 8 | 3.323× |
| fold-transversal-d5-p1e-3--xtim-current-survivor-records-8c | survivor-records | 262144 | 0.298808 | 0.00272462 | — | 1.3505e+08 | 8 | 7.646× |
| msc-d3-inject-cultivate-p1e-3--clifft-previous-records-8c | records | 262144 | 0.00577015 | 0.00497807 | 4 | 1.21376e+08 | 8 | 7.226× |
| msc-d5-inject-cultivate-p1e-3--clifft-previous-records-8c | records | 262144 | 0.0483864 | 0.0454324 | 6 | 6.69076e+06 | 8 | 6.761× |
| surface-code-d7-r7-p1e-3--clifft-previous-records-8c | records | 262144 | 0.0127188 | 0.0181648 | 0 | 5.59676e+07 | 8 | 7.276× |
| distillation-color-code-85q-p5e-2--clifft-previous-records-8c | records | 262144 | 0.00608011 | 0.00712964 | 3 | 5.67318e+07 | 8 | 7.601× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-previous-records-8c | records | 262144 | 0.00331746 | 0.00658198 | 4 | 7.5793e+07 | 8 | 7.45× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-previous-records-8c | records | 16384 | 0.0431269 | 0.126398 | 11 | 130767 | 8 | 7.712× |
| quantum-volume-q10-seed42-all-observables--clifft-previous-records-8c | records | 16384 | 0.0313207 | 0.00752472 | 10 | 1.60024e+07 | 8 | 5.994× |
| quantum-volume-q20-seed42-all-observables--clifft-previous-records-8c | records | 32 | 0.500195 | 1.29213 | 20 | 24.5515 | 8 | 2.095× |
| draper-adder-m16-basis-all-observables--clifft-previous-records-8c | records | 262144 | 0.00261465 | 0.00254463 | 0 | 7.84032e+08 | 8 | 3.341× |
| distillation-15to1-rm15-p1e-3--clifft-previous-records-8c | records | 262144 | 0.000253421 | 0.00226817 | 0 | 6.82643e+08 | 8 | 3.811× |
| bt27-direct-x--clifft-previous-records-8c | records | 16384 | 0.014959 | 0.0103071 | 9 | 1.6872e+06 | 8 | 7.376× |
| bt81-direct-x--clifft-previous-records-8c | records | 16384 | 0.110841 | 0.00280458 | 6 | 1.22643e+07 | 8 | 5.798× |
| reed-muller-measured--clifft-previous-records-8c | records | 262144 | 0.000474403 | 0.00234084 | 1 | 4.68334e+08 | 8 | 5.201× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-previous-records-8c | records | 16384 | 1.45654 | 0.0423577 | 6 | 2.4626e+06 | 8 | 7.72× |
| fold-transversal-d3-p1e-3--clifft-previous-records-8c | records | 262144 | 0.0131966 | 0.00732689 | 6 | 8.97445e+07 | 8 | 7.351× |
| fold-transversal-d5-p1e-3--clifft-previous-records-8c | records | 262144 | 0.101579 | 0.327828 | 8 | 794252 | 8 | 7.118× |
| cain-15to1-d5-p1e-3--clifft-previous-records-8c | records | 16384 | 0.211534 | 0.0579482 | 4 | 4.73338e+06 | 8 | 5.034× |
| cain-15to1-d9-p1e-3--clifft-previous-records-8c | records | 16384 | 0.986966 | 0.219838 | 4 | 1.27884e+06 | 8 | 4.727× |
| msc-d3-inject-cultivate-p1e-3--clifft-current-records-8c | records | 262144 | 0.00583006 | 0.00451311 | 4 | 1.42592e+08 | 8 | 7.024× |
| msc-d5-inject-cultivate-p1e-3--clifft-current-records-8c | records | 262144 | 0.0510056 | 0.0460044 | 6 | 6.71827e+06 | 8 | 7.297× |
| surface-code-d7-r7-p1e-3--clifft-current-records-8c | records | 262144 | 0.012663 | 0.017979 | 0 | 5.60559e+07 | 8 | 7.309× |
| distillation-color-code-85q-p5e-2--clifft-current-records-8c | records | 262144 | 0.00611999 | 0.00725905 | 3 | 5.65789e+07 | 8 | 8.134× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--clifft-current-records-8c | records | 262144 | 0.00337234 | 0.00652275 | 4 | 7.4964e+07 | 8 | 7.446× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--clifft-current-records-8c | records | 16384 | 0.0440198 | 0.126382 | 11 | 131151 | 8 | 7.698× |
| quantum-volume-q10-seed42-all-observables--clifft-current-records-8c | records | 16384 | 0.0313457 | 0.00774832 | 10 | 1.56638e+07 | 8 | 5.953× |
| quantum-volume-q20-seed42-all-observables--clifft-current-records-8c | records | 32 | 0.503222 | 1.28269 | 20 | 24.5105 | 8 | 2.101× |
| draper-adder-m16-basis-all-observables--clifft-current-records-8c | records | 262144 | 0.00261784 | 0.00258303 | 0 | 7.1792e+08 | 8 | 3.758× |
| distillation-15to1-rm15-p1e-3--clifft-current-records-8c | records | 262144 | 0.000658203 | 0.00228614 | 0 | 6.72129e+08 | 8 | 3.729× |
| bt27-direct-x--clifft-current-records-8c | records | 16384 | 0.0153416 | 0.00606343 | 9 | 3.28172e+07 | 8 | 4.58× |
| bt81-direct-x--clifft-current-records-8c | records | 16384 | 0.111981 | 0.00259802 | 6 | 3.15663e+07 | 8 | 4.882× |
| reed-muller-measured--clifft-current-records-8c | records | 262144 | 0.000895434 | 0.00230275 | 1 | 4.78536e+08 | 8 | 5.195× |
| msc-full-d5-cultivation-selected-p1e-3--clifft-current-records-8c | records | 16384 | 1.454 | 0.0430677 | 6 | 2.48638e+06 | 8 | 7.266× |
| fold-transversal-d3-p1e-3--clifft-current-records-8c | records | 262144 | 0.013225 | 0.006691 | 6 | 1.05686e+08 | 8 | 7.209× |
| fold-transversal-d5-p1e-3--clifft-current-records-8c | records | 262144 | 0.0982154 | 0.339798 | 8 | 795299 | 8 | 7.029× |
| cain-15to1-d5-p1e-3--clifft-current-records-8c | records | 16384 | 0.214058 | 0.0579768 | 4 | 4.6951e+06 | 8 | 5.036× |
| cain-15to1-d9-p1e-3--clifft-current-records-8c | records | 16384 | 1.0234 | 0.219289 | 4 | 1.26538e+06 | 8 | 4.683× |
| msc-d3-inject-cultivate-p1e-3--tsim-current-records-8c | records | 262144 | 0.0396706 | 0.234221 | 4 | 1.95202e+07 | 8 | 1.528× |
| msc-d5-inject-cultivate-p1e-3--tsim-current-records-8c | records | 262144 | 0.244622 | 0.387095 | 6 | 1.6739e+06 | 8 | 2.776× |
| surface-code-d7-r7-p1e-3--tsim-current-records-8c | records | 262144 | 0.188415 | 0.194943 | 0 | 4.23035e+07 | 8 | 5.23× |
| distillation-color-code-85q-p5e-2--tsim-current-records-8c | records | 262144 | 0.0414935 | 0.238303 | 3 | 1.55795e+07 | 8 | 2.654× |
| coherent-surface-d3-r3-p1e-3-rz2e-2--tsim-current-records-8c | records | 262144 | 0.0290621 | 0.236293 | 4 | 1.67781e+07 | 8 | 1.79× |
| coherent-surface-d5-r5-p1e-3-rz2e-2--tsim-current-records-8c | records | 16384 | 0.517507 | 5.01564 | 11 | 3421.36 | 8 | 3.477× |
| quantum-volume-q10-seed42-all-observables--tsim-current-records-8c | records | 16384 | 0.307469 | 0.260969 | 10 | 831948 | 8 | 0.3751× |
| quantum-volume-q20-seed42-all-observables--tsim-current-records-8c | records | 32 | 4.14 | 20.5664 | 20 | 1.49463 | 8 | 0.3225× |
| draper-adder-m16-basis-all-observables--tsim-current-records-8c | records | 262144 | 0.034945 | 0.19656 | 0 | 5.94975e+08 | 8 | 1.472× |
| distillation-15to1-rm15-p1e-3--tsim-current-records-8c | records | 262144 | 0.0148804 | 0.239525 | 4 | 2.63766e+07 | 8 | 1.396× |
| bt27-direct-x--tsim-current-records-8c | records | 16384 | 0.251117 | — | 26 | — | 8 | — |
| reed-muller-measured--tsim-current-records-8c | records | 262144 | 0.00758091 | 0.229031 | 1 | 1.50355e+08 | 8 | 6.573× |
| msc-full-d5-cultivation-selected-p1e-3--tsim-current-records-8c | records | 16384 | 4.89718 | 0.190142 | 6 | 749777 | 8 | 2.744× |
| fold-transversal-d3-p1e-3--tsim-current-records-8c | records | 262144 | 0.0835111 | 0.248149 | 6 | 1.54551e+07 | 8 | 2.063× |
| fold-transversal-d5-p1e-3--tsim-current-records-8c | records | 262144 | 0.6556 | 2.12127 | 8 | 135259 | 8 | 3.014× |
| cain-15to1-d5-p1e-3--tsim-current-records-8c | records | 16384 | 1.98976 | 0.228467 | 4 | 1.48737e+06 | 8 | 1.614× |
| cain-15to1-d9-p1e-3--tsim-current-records-8c | records | 16384 | 11.5752 | 0.194265 | 4 | 760260 | 8 | 2.21× |
| msc-d3-inject-cultivate-p1e-3--xtim-current-records-8c | records | 262144 | 0.00348395 | 0.0015564 | — | 2.84867e+08 | 8 | 7.627× |
| msc-d5-inject-cultivate-p1e-3--xtim-current-records-8c | records | 262144 | 0.0138681 | 0.00672628 | — | 4.53329e+07 | 8 | 7.847× |
| surface-code-d7-r7-p1e-3--xtim-current-records-8c | records | 262144 | 0.00992969 | 0.00318502 | — | 1.63319e+08 | 8 | 7.692× |
| distillation-15to1-rm15-p1e-3--xtim-current-records-8c | records | 262144 | 0.00216229 | 0.000754704 | — | 1.01998e+09 | 8 | 4.489× |
| bt27-direct-x--xtim-current-records-8c | records | 16384 | 0.0594164 | 0.00826108 | — | 3.38012e+07 | 8 | 4.163× |
| bt81-direct-x--xtim-current-records-8c | records | 16384 | 0.531749 | 0.00715966 | — | 2.86394e+07 | 8 | 3.575× |
| reed-muller-measured--xtim-current-records-8c | records | 262144 | 0.00345607 | 0.00993871 | — | 5.37409e+07 | 8 | 1.948× |
| msc-full-d5-cultivation-selected-p1e-3--xtim-current-records-8c | records | 16384 | 1.76603 | 0.0223702 | — | 1.86786e+06† | 8 | — |
| fold-transversal-d5-p1e-3--xtim-current-records-8c | records | 262144 | 0.29913 | 0.00722129 | — | 4.12171e+07 | 8 | 7.962× |
| cain-15to1-d5-p1e-3--xtim-current-records-8c | records | 16384 | 269.84 | 3.9519 | — | 1.75012e+06† | 8 | — |
| cain-15to1-d9-p1e-3--xtim-current-records-8c | records | 16384 | — | — | — | — | 8 | — |

† The fastest timed repetition exceeded the slowest by more than 5%.
Scaling is withheld if either core budget is marked.

## Paired comparisons

Ratios are candidate / baseline sample medians. Failed cases have no rate or ratio.
Bulk and short calls remain separate. Missing baselines are not regressions.

| Comparison | Workload | Candidate | Candidate / baseline | Outcome |
| --- | --- | --- | ---: | --- |
| current-vs-previous | msc-d3-inject-cultivate-p1e-3 | clifft-current | 1.23038× | baseline: measured; candidate: measured |
| current-vs-previous | msc-d5-inject-cultivate-p1e-3 | clifft-current | 1.03384× | baseline: measured; candidate: measured |
| current-vs-previous | surface-code-d7-r7-p1e-3 | clifft-current | 0.99675× | baseline: measured; candidate: measured |
| current-vs-previous | distillation-color-code-85q-p5e-2 | clifft-current | 1.00681× | baseline: measured; candidate: measured |
| current-vs-previous | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current | 1.00128× | baseline: measured; candidate: measured |
| current-vs-previous | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current | 0.994963× | baseline: measured; candidate: measured |
| current-vs-previous | distillation-15to1-rm15-p1e-3 | clifft-current | 1.00388× | baseline: measured; candidate: measured |
| current-vs-previous | msc-full-d5-cultivation-selected-p1e-3 | clifft-current | 1.00098× | baseline: measured; candidate: measured |
| current-vs-previous | fold-transversal-d3-p1e-3 | clifft-current | 1.42623× | baseline: measured; candidate: measured |
| current-vs-previous | fold-transversal-d5-p1e-3 | clifft-current | 1.29111× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d3-inject-cultivate-p1e-3 | tsim-current | 0.42238× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d5-inject-cultivate-p1e-3 | tsim-current | 0.739404× | baseline: measured; candidate: measured |
| peers-vs-current | surface-code-d7-r7-p1e-3 | tsim-current | 0.924742× | baseline: measured; candidate: measured |
| peers-vs-current | distillation-color-code-85q-p5e-2 | tsim-current | 0.599077× | baseline: measured; candidate: measured |
| peers-vs-current | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current | 0.59778× | baseline: measured; candidate: measured |
| peers-vs-current | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current | 0.0204174× | baseline: measured; candidate: measured |
| peers-vs-current | distillation-15to1-rm15-p1e-3 | tsim-current | 0.0206585× | baseline: measured; candidate: measured |
| peers-vs-current | msc-full-d5-cultivation-selected-p1e-3 | tsim-current | 0.463942× | baseline: measured; candidate: measured |
| peers-vs-current | fold-transversal-d3-p1e-3 | tsim-current | 0.420243× | baseline: measured; candidate: measured |
| peers-vs-current | fold-transversal-d5-p1e-3 | tsim-current | 0.238806× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d3-inject-cultivate-p1e-3 | xtim-current | 1.47207× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d5-inject-cultivate-p1e-3 | xtim-current | 1.33962× | baseline: measured; candidate: measured |
| peers-vs-current | surface-code-d7-r7-p1e-3 | xtim-current | 2.23786× | baseline: measured; candidate: measured |
| peers-vs-current | distillation-color-code-85q-p5e-2 | xtim-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | distillation-15to1-rm15-p1e-3 | xtim-current | 0.230098× | baseline: measured; candidate: measured |
| peers-vs-current | msc-full-d5-cultivation-selected-p1e-3 | xtim-current | 0.643708× | baseline: measured; candidate: measured |
| peers-vs-current | fold-transversal-d3-p1e-3 | xtim-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | fold-transversal-d5-p1e-3 | xtim-current | 1.70737× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d3-inject-cultivate-p1e-3 | symft-current | 0.0409495× | baseline: measured; candidate: measured |
| peers-vs-current | msc-d5-inject-cultivate-p1e-3 | symft-current | 0.00355058× | baseline: measured; candidate: measured |
| peers-vs-current | surface-code-d7-r7-p1e-3 | symft-current | 0.389704× | baseline: measured; candidate: measured |
| peers-vs-current | distillation-color-code-85q-p5e-2 | symft-current | 0.109693× | baseline: measured; candidate: measured |
| peers-vs-current | coherent-surface-d3-r3-p1e-3-rz2e-2 | symft-current | 0.0117626× | baseline: measured; candidate: measured |
| peers-vs-current | coherent-surface-d5-r5-p1e-3-rz2e-2 | symft-current | 9.03657e-05× | baseline: measured; candidate: measured |
| peers-vs-current | distillation-15to1-rm15-p1e-3 | symft-current | 0.00129527× | baseline: measured; candidate: measured |
| peers-vs-current | msc-full-d5-cultivation-selected-p1e-3 | symft-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | fold-transversal-d3-p1e-3 | symft-current | — | baseline: measured; candidate: out of scope |
| peers-vs-current | fold-transversal-d5-p1e-3 | symft-current | — | baseline: measured; candidate: out of scope |
| current-vs-previous-survivor-records | msc-d3-inject-cultivate-p1e-3 | clifft-current-survivor-records | 1.13794× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | msc-d5-inject-cultivate-p1e-3 | clifft-current-survivor-records | 1.03351× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | surface-code-d7-r7-p1e-3 | clifft-current-survivor-records | 0.998023× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | distillation-color-code-85q-p5e-2 | clifft-current-survivor-records | 0.999804× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current-survivor-records | 1.01235× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current-survivor-records | 0.987299× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | distillation-15to1-rm15-p1e-3 | clifft-current-survivor-records | 1.07789× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | msc-full-d5-cultivation-selected-p1e-3 | clifft-current-survivor-records | 0.995188× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | fold-transversal-d3-p1e-3 | clifft-current-survivor-records | 1.25287× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records | fold-transversal-d5-p1e-3 | clifft-current-survivor-records | 1.23915× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-d3-inject-cultivate-p1e-3 | tsim-current-survivor-records | 0.722476× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-d5-inject-cultivate-p1e-3 | tsim-current-survivor-records | 0.90878× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | surface-code-d7-r7-p1e-3 | tsim-current-survivor-records | 1.22896× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | distillation-color-code-85q-p5e-2 | tsim-current-survivor-records | 0.651533× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current-survivor-records | 0.760015× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current-survivor-records | 0.0204157× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | distillation-15to1-rm15-p1e-3 | tsim-current-survivor-records | 0.153579× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-full-d5-cultivation-selected-p1e-3 | tsim-current-survivor-records | 0.75172× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | fold-transversal-d3-p1e-3 | tsim-current-survivor-records | 0.744356× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | fold-transversal-d5-p1e-3 | tsim-current-survivor-records | 0.291752× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-d3-inject-cultivate-p1e-3 | xtim-current-survivor-records | 2.53915× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-d5-inject-cultivate-p1e-3 | xtim-current-survivor-records | 1.7603× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | surface-code-d7-r7-p1e-3 | xtim-current-survivor-records | 2.95164× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | distillation-color-code-85q-p5e-2 | xtim-current-survivor-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current-survivor-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current-survivor-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records | distillation-15to1-rm15-p1e-3 | xtim-current-survivor-records | 1.90441× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | msc-full-d5-cultivation-selected-p1e-3 | xtim-current-survivor-records | 1.05239× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records | fold-transversal-d3-p1e-3 | xtim-current-survivor-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records | fold-transversal-d5-p1e-3 | xtim-current-survivor-records | 2.11523× | baseline: measured; candidate: measured |
| current-vs-previous-records | msc-d3-inject-cultivate-p1e-3 | clifft-current-records | 1.20858× | baseline: measured; candidate: measured |
| current-vs-previous-records | msc-d5-inject-cultivate-p1e-3 | clifft-current-records | 0.930348× | baseline: measured; candidate: measured |
| current-vs-previous-records | surface-code-d7-r7-p1e-3 | clifft-current-records | 0.997082× | baseline: measured; candidate: measured |
| current-vs-previous-records | distillation-color-code-85q-p5e-2 | clifft-current-records | 0.931975× | baseline: measured; candidate: measured |
| current-vs-previous-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current-records | 0.989558× | baseline: measured; candidate: measured |
| current-vs-previous-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current-records | 1.00483× | baseline: measured; candidate: measured |
| current-vs-previous-records | quantum-volume-q10-seed42-all-observables | clifft-current-records | 0.985646× | baseline: measured; candidate: measured |
| current-vs-previous-records | quantum-volume-q20-seed42-all-observables | clifft-current-records | 0.995615× | baseline: measured; candidate: measured |
| current-vs-previous-records | draper-adder-m16-basis-all-observables | clifft-current-records | 0.813866× | baseline: measured; candidate: measured |
| current-vs-previous-records | distillation-15to1-rm15-p1e-3 | clifft-current-records | 1.00612× | baseline: measured; candidate: measured |
| current-vs-previous-records | bt27-direct-x | clifft-current-records | 31.3224× | baseline: measured; candidate: measured |
| current-vs-previous-records | bt81-direct-x | clifft-current-records | 3.05719× | baseline: measured; candidate: measured |
| current-vs-previous-records | reed-muller-measured | clifft-current-records | 1.02296× | baseline: measured; candidate: measured |
| current-vs-previous-records | msc-full-d5-cultivation-selected-p1e-3 | clifft-current-records | 1.07272× | baseline: measured; candidate: measured |
| current-vs-previous-records | fold-transversal-d3-p1e-3 | clifft-current-records | 1.20074× | baseline: measured; candidate: measured |
| current-vs-previous-records | fold-transversal-d5-p1e-3 | clifft-current-records | 1.01387× | baseline: measured; candidate: measured |
| current-vs-previous-records | cain-15to1-d5-p1e-3 | clifft-current-records | 0.991518× | baseline: measured; candidate: measured |
| current-vs-previous-records | cain-15to1-d9-p1e-3 | clifft-current-records | 0.998654× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-d3-inject-cultivate-p1e-3 | tsim-current-records | 0.629188× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-d5-inject-cultivate-p1e-3 | tsim-current-records | 0.654946× | baseline: measured; candidate: measured |
| peers-vs-current-records | surface-code-d7-r7-p1e-3 | tsim-current-records | 1.05459× | baseline: measured; candidate: measured |
| peers-vs-current-records | distillation-color-code-85q-p5e-2 | tsim-current-records | 0.843776× | baseline: measured; candidate: measured |
| peers-vs-current-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current-records | 0.931278× | baseline: measured; candidate: measured |
| peers-vs-current-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current-records | 0.0577509× | baseline: measured; candidate: measured |
| peers-vs-current-records | quantum-volume-q10-seed42-all-observables | tsim-current-records | 0.843009× | baseline: measured; candidate: measured |
| peers-vs-current-records | quantum-volume-q20-seed42-all-observables | tsim-current-records | 0.397199× | baseline: measured; candidate: measured |
| peers-vs-current-records | draper-adder-m16-basis-all-observables | tsim-current-records | 2.11561× | baseline: measured; candidate: measured |
| peers-vs-current-records | distillation-15to1-rm15-p1e-3 | tsim-current-records | 0.104843× | baseline: measured; candidate: measured |
| peers-vs-current-records | bt27-direct-x | tsim-current-records | — | baseline: measured; candidate: failed |
| peers-vs-current-records | bt81-direct-x | tsim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | reed-muller-measured | tsim-current-records | 0.248334× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-full-d5-cultivation-selected-p1e-3 | tsim-current-records | 0.798528× | baseline: measured; candidate: measured |
| peers-vs-current-records | fold-transversal-d3-p1e-3 | tsim-current-records | 0.510943× | baseline: measured; candidate: measured |
| peers-vs-current-records | fold-transversal-d5-p1e-3 | tsim-current-records | 0.396659× | baseline: measured; candidate: measured |
| peers-vs-current-records | cain-15to1-d5-p1e-3 | tsim-current-records | 0.988348× | baseline: measured; candidate: measured |
| peers-vs-current-records | cain-15to1-d9-p1e-3 | tsim-current-records | 1.27292× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-d3-inject-cultivate-p1e-3 | xtim-current-records | 1.83975× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-d5-inject-cultivate-p1e-3 | xtim-current-records | 6.2749× | baseline: measured; candidate: measured |
| peers-vs-current-records | surface-code-d7-r7-p1e-3 | xtim-current-records | 2.76863× | baseline: measured; candidate: measured |
| peers-vs-current-records | distillation-color-code-85q-p5e-2 | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | quantum-volume-q10-seed42-all-observables | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | quantum-volume-q20-seed42-all-observables | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | draper-adder-m16-basis-all-observables | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | distillation-15to1-rm15-p1e-3 | xtim-current-records | 1.26072× | baseline: measured; candidate: measured |
| peers-vs-current-records | bt27-direct-x | xtim-current-records | 1.13312× | baseline: measured; candidate: measured |
| peers-vs-current-records | bt81-direct-x | xtim-current-records | 1.23887× | baseline: measured; candidate: measured |
| peers-vs-current-records | reed-muller-measured | xtim-current-records | 0.299567× | baseline: measured; candidate: measured |
| peers-vs-current-records | msc-full-d5-cultivation-selected-p1e-3 | xtim-current-records | 1.80421× | baseline: measured; candidate: measured |
| peers-vs-current-records | fold-transversal-d3-p1e-3 | xtim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | fold-transversal-d5-p1e-3 | xtim-current-records | 45.7573× | baseline: measured; candidate: measured |
| peers-vs-current-records | cain-15to1-d5-p1e-3 | xtim-current-records | 0.0663075× | baseline: measured; candidate: measured |
| peers-vs-current-records | cain-15to1-d9-p1e-3 | xtim-current-records | — | baseline: measured; candidate: failed |
| peers-vs-current-records | msc-d3-inject-cultivate-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | msc-d5-inject-cultivate-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | surface-code-d7-r7-p1e-3 | stim-current-records | 0.112015× | baseline: measured; candidate: measured |
| peers-vs-current-records | distillation-color-code-85q-p5e-2 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | coherent-surface-d3-r3-p1e-3-rz2e-2 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | coherent-surface-d5-r5-p1e-3-rz2e-2 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | quantum-volume-q10-seed42-all-observables | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | quantum-volume-q20-seed42-all-observables | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | draper-adder-m16-basis-all-observables | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | distillation-15to1-rm15-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | bt27-direct-x | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | bt81-direct-x | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | reed-muller-measured | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | msc-full-d5-cultivation-selected-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | fold-transversal-d3-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | fold-transversal-d5-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | cain-15to1-d5-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records | cain-15to1-d9-p1e-3 | stim-current-records | — | baseline: measured; candidate: out of scope |
| current-vs-previous-8c | msc-d3-inject-cultivate-p1e-3 | clifft-current-8c | 1.18755× | baseline: measured; candidate: measured |
| current-vs-previous-8c | msc-d5-inject-cultivate-p1e-3 | clifft-current-8c | 1.0443× | baseline: measured; candidate: measured |
| current-vs-previous-8c | surface-code-d7-r7-p1e-3 | clifft-current-8c | 0.990442× | baseline: measured; candidate: measured |
| current-vs-previous-8c | distillation-color-code-85q-p5e-2 | clifft-current-8c | 1.00496× | baseline: measured; candidate: measured |
| current-vs-previous-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current-8c | 1.00973× | baseline: measured; candidate: measured |
| current-vs-previous-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current-8c | 0.999776× | baseline: measured; candidate: measured |
| current-vs-previous-8c | distillation-15to1-rm15-p1e-3 | clifft-current-8c | 1.00013× | baseline: measured; candidate: measured |
| current-vs-previous-8c | msc-full-d5-cultivation-selected-p1e-3 | clifft-current-8c | 0.994061× | baseline: measured; candidate: measured |
| current-vs-previous-8c | fold-transversal-d3-p1e-3 | clifft-current-8c | 1.37544× | baseline: measured; candidate: measured |
| current-vs-previous-8c | fold-transversal-d5-p1e-3 | clifft-current-8c | 1.2799× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d3-inject-cultivate-p1e-3 | tsim-current-8c | 0.0906154× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d5-inject-cultivate-p1e-3 | tsim-current-8c | 0.294269× | baseline: measured; candidate: measured |
| peers-vs-current-8c | surface-code-d7-r7-p1e-3 | tsim-current-8c | 0.900163× | baseline: measured; candidate: measured |
| peers-vs-current-8c | distillation-color-code-85q-p5e-2 | tsim-current-8c | 0.390191× | baseline: measured; candidate: measured |
| peers-vs-current-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current-8c | 0.136418× | baseline: measured; candidate: measured |
| peers-vs-current-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current-8c | 0.014939× | baseline: measured; candidate: measured |
| peers-vs-current-8c | distillation-15to1-rm15-p1e-3 | tsim-current-8c | 0.0179103× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-full-d5-cultivation-selected-p1e-3 | tsim-current-8c | 0.270326× | baseline: measured; candidate: measured |
| peers-vs-current-8c | fold-transversal-d3-p1e-3 | tsim-current-8c | 0.0938245× | baseline: measured; candidate: measured |
| peers-vs-current-8c | fold-transversal-d5-p1e-3 | tsim-current-8c | 0.134839× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d3-inject-cultivate-p1e-3 | xtim-current-8c | 1.30953× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d5-inject-cultivate-p1e-3 | xtim-current-8c | 1.22115× | baseline: measured; candidate: measured |
| peers-vs-current-8c | surface-code-d7-r7-p1e-3 | xtim-current-8c | 1.59409× | baseline: measured; candidate: measured |
| peers-vs-current-8c | distillation-color-code-85q-p5e-2 | xtim-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | distillation-15to1-rm15-p1e-3 | xtim-current-8c | 0.443826× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-full-d5-cultivation-selected-p1e-3 | xtim-current-8c | 0.390625× | baseline: measured; candidate: measured |
| peers-vs-current-8c | fold-transversal-d3-p1e-3 | xtim-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | fold-transversal-d5-p1e-3 | xtim-current-8c | 1.75574× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d3-inject-cultivate-p1e-3 | symft-current-8c | 0.0484915× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-d5-inject-cultivate-p1e-3 | symft-current-8c | 0.00362581× | baseline: measured; candidate: measured |
| peers-vs-current-8c | surface-code-d7-r7-p1e-3 | symft-current-8c | 0.400504× | baseline: measured; candidate: measured |
| peers-vs-current-8c | distillation-color-code-85q-p5e-2 | symft-current-8c | 0.117069× | baseline: measured; candidate: measured |
| peers-vs-current-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | symft-current-8c | 0.0130984× | baseline: measured; candidate: measured |
| peers-vs-current-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | symft-current-8c | 1.38401e-05× | baseline: measured; candidate: measured |
| peers-vs-current-8c | distillation-15to1-rm15-p1e-3 | symft-current-8c | 0.00635751× | baseline: measured; candidate: measured |
| peers-vs-current-8c | msc-full-d5-cultivation-selected-p1e-3 | symft-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | fold-transversal-d3-p1e-3 | symft-current-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-8c | fold-transversal-d5-p1e-3 | symft-current-8c | — | baseline: measured; candidate: out of scope |
| current-vs-previous-survivor-records-8c | msc-d3-inject-cultivate-p1e-3 | clifft-current-survivor-records-8c | 1.12025× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | msc-d5-inject-cultivate-p1e-3 | clifft-current-survivor-records-8c | 1.03544× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | surface-code-d7-r7-p1e-3 | clifft-current-survivor-records-8c | 0.996546× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | distillation-color-code-85q-p5e-2 | clifft-current-survivor-records-8c | 1.00069× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current-survivor-records-8c | 1.02048× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current-survivor-records-8c | 1.00241× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | distillation-15to1-rm15-p1e-3 | clifft-current-survivor-records-8c | 1.05725× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | msc-full-d5-cultivation-selected-p1e-3 | clifft-current-survivor-records-8c | 0.994903× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | fold-transversal-d3-p1e-3 | clifft-current-survivor-records-8c | 1.2276× | baseline: measured; candidate: measured |
| current-vs-previous-survivor-records-8c | fold-transversal-d5-p1e-3 | clifft-current-survivor-records-8c | 1.23886× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-d3-inject-cultivate-p1e-3 | tsim-current-survivor-records-8c | 0.14587× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-d5-inject-cultivate-p1e-3 | tsim-current-survivor-records-8c | 0.361074× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | surface-code-d7-r7-p1e-3 | tsim-current-survivor-records-8c | 1.18865× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | distillation-color-code-85q-p5e-2 | tsim-current-survivor-records-8c | 0.423786× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current-survivor-records-8c | 0.169078× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current-survivor-records-8c | 0.0152372× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | distillation-15to1-rm15-p1e-3 | tsim-current-survivor-records-8c | 0.0444844× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-full-d5-cultivation-selected-p1e-3 | tsim-current-survivor-records-8c | 0.396117× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | fold-transversal-d3-p1e-3 | tsim-current-survivor-records-8c | 0.154503× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | fold-transversal-d5-p1e-3 | tsim-current-survivor-records-8c | 0.162678× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-d3-inject-cultivate-p1e-3 | xtim-current-survivor-records-8c | 2.29554× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-d5-inject-cultivate-p1e-3 | xtim-current-survivor-records-8c | 1.55872× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | surface-code-d7-r7-p1e-3 | xtim-current-survivor-records-8c | 2.30214× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | distillation-color-code-85q-p5e-2 | xtim-current-survivor-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current-survivor-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current-survivor-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records-8c | distillation-15to1-rm15-p1e-3 | xtim-current-survivor-records-8c | 1.48898× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | msc-full-d5-cultivation-selected-p1e-3 | xtim-current-survivor-records-8c | 0.571984× | baseline: measured; candidate: measured |
| peers-vs-current-survivor-records-8c | fold-transversal-d3-p1e-3 | xtim-current-survivor-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-survivor-records-8c | fold-transversal-d5-p1e-3 | xtim-current-survivor-records-8c | 2.13851× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | msc-d3-inject-cultivate-p1e-3 | clifft-current-records-8c | 1.1748× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | msc-d5-inject-cultivate-p1e-3 | clifft-current-records-8c | 1.00411× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | surface-code-d7-r7-p1e-3 | clifft-current-records-8c | 1.00158× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | distillation-color-code-85q-p5e-2 | clifft-current-records-8c | 0.997305× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | clifft-current-records-8c | 0.989062× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | clifft-current-records-8c | 1.00293× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | quantum-volume-q10-seed42-all-observables | clifft-current-records-8c | 0.978841× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | quantum-volume-q20-seed42-all-observables | clifft-current-records-8c | 0.99833× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | draper-adder-m16-basis-all-observables | clifft-current-records-8c | 0.915677× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | distillation-15to1-rm15-p1e-3 | clifft-current-records-8c | 0.984598× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | bt27-direct-x | clifft-current-records-8c | 19.4507× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | bt81-direct-x | clifft-current-records-8c | 2.57383× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | reed-muller-measured | clifft-current-records-8c | 1.02178× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | msc-full-d5-cultivation-selected-p1e-3 | clifft-current-records-8c | 1.00966× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | fold-transversal-d3-p1e-3 | clifft-current-records-8c | 1.17763× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | fold-transversal-d5-p1e-3 | clifft-current-records-8c | 1.00132× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | cain-15to1-d5-p1e-3 | clifft-current-records-8c | 0.991914× | baseline: measured; candidate: measured |
| current-vs-previous-records-8c | cain-15to1-d9-p1e-3 | clifft-current-records-8c | 0.98948× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-d3-inject-cultivate-p1e-3 | tsim-current-records-8c | 0.136895× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-d5-inject-cultivate-p1e-3 | tsim-current-records-8c | 0.249156× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | surface-code-d7-r7-p1e-3 | tsim-current-records-8c | 0.754667× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | distillation-color-code-85q-p5e-2 | tsim-current-records-8c | 0.275358× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | tsim-current-records-8c | 0.223816× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | tsim-current-records-8c | 0.0260873× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | quantum-volume-q10-seed42-all-observables | tsim-current-records-8c | 0.0531128× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | quantum-volume-q20-seed42-all-observables | tsim-current-records-8c | 0.0609791× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | draper-adder-m16-basis-all-observables | tsim-current-records-8c | 0.828749× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | distillation-15to1-rm15-p1e-3 | tsim-current-records-8c | 0.0392434× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | bt27-direct-x | tsim-current-records-8c | — | baseline: measured; candidate: failed |
| peers-vs-current-records-8c | bt81-direct-x | tsim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | reed-muller-measured | tsim-current-records-8c | 0.314198× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-full-d5-cultivation-selected-p1e-3 | tsim-current-records-8c | 0.301554× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | fold-transversal-d3-p1e-3 | tsim-current-records-8c | 0.146236× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | fold-transversal-d5-p1e-3 | tsim-current-records-8c | 0.170074× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | cain-15to1-d5-p1e-3 | tsim-current-records-8c | 0.316792× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | cain-15to1-d9-p1e-3 | tsim-current-records-8c | 0.600814× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-d3-inject-cultivate-p1e-3 | xtim-current-records-8c | 1.99777× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-d5-inject-cultivate-p1e-3 | xtim-current-records-8c | 6.7477× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | surface-code-d7-r7-p1e-3 | xtim-current-records-8c | 2.91351× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | distillation-color-code-85q-p5e-2 | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | coherent-surface-d3-r3-p1e-3-rz2e-2 | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | coherent-surface-d5-r5-p1e-3-rz2e-2 | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | quantum-volume-q10-seed42-all-observables | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | quantum-volume-q20-seed42-all-observables | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | draper-adder-m16-basis-all-observables | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | distillation-15to1-rm15-p1e-3 | xtim-current-records-8c | 1.51753× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | bt27-direct-x | xtim-current-records-8c | 1.02998× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | bt81-direct-x | xtim-current-records-8c | 0.907277× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | reed-muller-measured | xtim-current-records-8c | 0.112303× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | msc-full-d5-cultivation-selected-p1e-3 | xtim-current-records-8c | 0.751236× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | fold-transversal-d3-p1e-3 | xtim-current-records-8c | — | baseline: measured; candidate: out of scope |
| peers-vs-current-records-8c | fold-transversal-d5-p1e-3 | xtim-current-records-8c | 51.8259× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | cain-15to1-d5-p1e-3 | xtim-current-records-8c | 0.372754× | baseline: measured; candidate: measured |
| peers-vs-current-records-8c | cain-15to1-d9-p1e-3 | xtim-current-records-8c | — | baseline: measured; candidate: failed |

## Figures

[Throughput data for the docs widget](simulator-throughput.json)

Rates count attempted shots after the first full call; compilation and that call
are reported separately. Later lazy planning remains timed. The main figures
share circuit selection and thematic ordering.
Survivor counts are native for Clifft and SymFT. For xtim and Tsim the
timer includes deriving counts from packed survivor rows.
Each case uses a fresh worker. Tsim retains its upstream Numba disk cache.
Peer-comparison throughput figures are split by output mode with 1-core and
8-core budgets side by side; each thematic band has its own logarithmic scale.
When peer comparisons are present, peerless circuits are omitted from the
static peer-comparison PNGs while remaining in the tables above, `cases.csv`,
`raw.json`, and `simulator-throughput.json`.
The unverified cultivation proxy and bulk-call variants
remain in the detailed results above. Colors and marker shapes identify simulators.
Unsupported pairings have
no marker; unmeasured and failed cases are labeled. Exact identities and outcomes
are recorded above. Each source cases.csv/raw.json retains call sizes and jobs.

Release changes use a single logarithmic ratio axis when any change exceeds ±50%,
and a linear percentage axis when all changes remain within ±50%, with core
budgets side by side. Unpaired workloads have no ratio.

### CPU simulator throughput — packed samples

[Dark version](simulator-throughput-packed-dark.png)

![CPU simulator throughput — packed samples](simulator-throughput-packed-light.png)

### CPU simulator throughput — survivor records

[Dark version](simulator-throughput-survivor-records-dark.png)

![CPU simulator throughput — survivor records](simulator-throughput-survivor-records-light.png)

### CPU simulator throughput — survivor counts

[Dark version](simulator-throughput-survivors-dark.png)

![CPU simulator throughput — survivor counts](simulator-throughput-survivors-light.png)

### Clifft release changes

[Dark version](release-change-dark.png)

![Clifft release changes](release-change-light.png)
