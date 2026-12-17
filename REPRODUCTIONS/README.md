# Reproductions run for this atlas (internal)

These are re-runs by the same team: **internal reproductions, not independent replications.**

| File | What was run | Outcome |
|---|---|---|
| `IMPROVER-1_verify_rerun_5001.txt` | Fresh clone of `cain42-improver-1-self-improvement-test` @ `e3a298f`, `./verify.sh rerun 5001`: file hashes, record structure, the planned tests recomputed from the scores, lineage 5001 rescored, and lineage 5001 repeated from nothing | **PASS**: hashes match, planned tests reproduced exactly, lineage 5001 rescored and repeated exactly from nothing (17:23-17:41 UTC, 17 Dec) |
| `GENESIS-INF-1_third_path_inf1_verify.*` | `verifier/inf1_verify.py` on the raw INF-1 results (third scoring path, written without reading either scorer's code), re-run on the published commit c347053 | CHECKS PASS; every gate NOT MET; agrees with scorers A and B |
| `RSI-SO-2_standalone_verifier.txt` | `genesis_verify.py` on the public SO-2 package @ `0c8f275` | INTEGRITY PASS; SCIENCE FAIL on the 3 contaminated tasks |
| `RSI-SO-2_verifier_tamper_tests.txt` | 21 tampering cases on a copy of the package | 21 of 21 caught |

The IMPROVER-1 run's console was closed by a memory guard while it ran, but the job itself kept running and wrote its log; two duplicate attempts queued meanwhile were cancelled before they started.

Additional untouched seeds for IMPROVER-1 have **not** been run yet (each lineage takes about 10 minutes of one CPU; the server is shared with running experiments). This is listed as open work.
