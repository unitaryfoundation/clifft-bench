# Peer timeouts for #138

Both smoke runs used the parent commit, the release call size of 16,384 shots
and one timed repetition. Setup had a 300 s limit plus a 5 s response allowance.
Subsequent requests each had 600 s.

The EC2 run took 40 min 24 s on the reference m7a.4xlarge with the 32 GiB
worker limit. The same outcomes occurred at one and eight cores.

| Peer | Circuit | Outcome |
| --- | --- | --- |
| Tsim 1.1.0 | BT27 | First full call timed out after 600 s |
| xtim 4.3.0 | Cain d5 and d9 | Setup timed out after 305 s |

Both Tsim setups completed in about 1.35 s. None of the six cases produced
a throughput sample. All six count as failures in coverage.

The separate local VM run checked the SymFT wheel on coherent d5 with one
core and a 12 GiB limit. The first call took 540 s and the sample took 560 s.
Use these runs only to evaluate the time limits.

The shared copies omit hostnames, runner names and instance and boot IDs.
Validate them with the parent revision's CLI.

```sh
uv run clifft-bench validate evidence/138-ec2-pilot/{ec2,local-symft}/raw.json
```
