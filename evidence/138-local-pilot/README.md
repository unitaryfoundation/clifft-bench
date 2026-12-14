# Local sampling checks for clifft-bench #138

Use these runs to check coverage, returned rows and failure handling. They
cannot support throughput claims. This VM differs from the reference host.
The local smoke profile inherited the release call sizes, seed and affinity
policy. It used a 12 GiB worker limit, one repetition, a 40 ms minimum
sample and 90 s setup and request deadlines. The parent allows 5 s for
the worker to respond.

| Run | Scope | Successful cases | Setup timeouts | Pairs screened |
| --- | --- | ---: | ---: | ---: |
| pilot1 | All 18 circuits on development Clifft plus selected 1- and 8-core pairs | 100 | 0 | 53 |
| pilot2 | Remaining non-Cain xtim inputs paired with Clifft on one core | 24 | 0 | 12 |
| cain-pilot | xtim on both Cain distances on one core | 0 | 2 | 0 |
| pilot3 | Remaining xtim inputs on eight cores, including Cain | 24 | 2 | 12 |

The runs repeat some Clifft cases. No pair triggered the screen. Both Cain
distances timed out during xtim setup at both budgets. Check these separately
on the reference host before scheduling the full matrix.

The first three runs used in-progress checkouts. Their raw files retain the
dirty flags. The final run used the clean coverage branch. Each file records
case selection, versions and measurements. Use the parent revision of this
evidence branch to validate them with `clifft-bench validate PATH/raw.json`.
