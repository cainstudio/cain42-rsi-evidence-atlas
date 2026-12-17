# KSR-146 — external replication V2

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Protocol for a researcher with no CAIN access

1. Obtain the KSR-144/145/146 artifacts and `KSR146_SHA256SUMS.txt` / `KSR145_SHA256SUMS.txt`.
2. Verify every hash before trusting content.
3. Reconstruct the environment: Python 3.11+, `numpy`, `scipy` (versions in the evidence manifest).
4. Run the zero-CAIN-import verifiers (below) in a clean directory.
5. Compare re-derived numbers to the documents; any mismatch is a red flag.
6. Produce an independent report.

## 2. Zero-CAIN-import verification procedures

| procedure | command | expected |
|---|---|---|
| KSR-92 | `python3 -I verify_ksr92_offline.py <bundle>` | 15/15 checks passed |
| SELFMOD-1 | `python3 -I scorer.py heldout.jsonl arms_meta.json seeds.txt 60000` | per-arm table + Outcome A |
| R7 calibration | `python3 -I KSR146_R7_SIMULATION_ENGINE/r7_engine.py` | coverage table |
| KSR-144 synth | `python3 -I simulations.py` | simulations_summary.json |

## 3. Detecting altered/fabricated results

- Recompute hashes; re-run verifiers from raw artifacts; confirm the SELFMOD-1 protected re-check
  (b08152) passed independently. A document whose numbers cannot be re-derived from the raw artifacts is
  not trusted.

## 4. What is NOT external replication

Re-running CAIN code with CAIN modules; internal re-runs; the KSR-81R Darla Brown reproduction (covers a
different engine). External replication of KSR-144/145/146 is **0 / NOT_OBTAINED** and remains a
prerequisite for any RSI claim.

## 5. Clean-room verifier

`KSR146_CLEAN_ROOM_VERIFIER/verify.py` reproduces the SELFMOD-1 aggregates + Outcome-B correction and the
R7 coverage conclusion from raw artifacts only (stdlib+numpy+scipy). It is the primary reproducibility
entry point for this package.
