# KSR-145 — external replication package

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Purpose: let a party that has never seen CAIN's internals reproduce every number without trusting CAIN's
claims. Internal verification is **not** external replication.

## 1. What an external party can reproduce, with what

| artifact | how to reproduce | imports CAIN? |
|---|---|---|
| KSR-92 findings | `verify_ksr92_offline.py` (published bundle) | **no** (stdlib) |
| SELFMOD-1 aggregates | `scorer.py` on `heldout.jsonl` + `arms_meta.json` | **no** (stdlib) |
| KSR-144 synthetic validation | `simulations.py` (seed 20261217) | **no** (numpy+scipy) |
| KSR-145 R6 methods calibration | `r6_methods.py` (seed 20261217) | **no** (numpy+scipy) |
| KSR-145 power numbers | `power_analysis.py` | **no** (numpy+scipy) |

## 2. Clean-room reproduction guide

1. **Environment:** Python 3.14 (or 3.11+), numpy + scipy. `pip freeze` equivalent: `numpy`, `scipy`
   (versions in `KSR145_EVIDENCE_MANIFEST.json`). No CAIN package required.
2. **Artifacts + hashes:** fetch the KSR-144/145 directories; verify `KSR145_SHA256SUMS.txt` before
   trusting anything.
3. **Run the verifiers in a clean directory** (no `cain` on `sys.path`):
   - `python3 -I verify_ksr92_offline.py <bundle>` → expect `15/15 checks passed`.
   - `python3 -I scorer.py heldout.jsonl arms_meta.json seeds.txt 60000` → expect the per-arm table and
     Outcome-A contrasts in `SELFMOD1_SCORING_VALIDATION.md`.
   - `python3 -I simulations.py` → expect `simulations_summary.json` to match the hashed copy.
   - `python3 -I r6_methods.py` → expect the coverage/false-acceptance table in
     `KSR145_R6_METHODS_CALIBRATION.md`.
4. **Expected output schemas** are the JSON keys shown in each script's docstring and the hashed
   `simulations_summary.json` / `r6_results.json`.

## 3. Detecting fabricated or altered results

- Recompute every SHA-256 and compare to `KSR145_SHA256SUMS.txt` / `KSR145_EVIDENCE_MANIFEST.json`.
- Re-run each verifier from raw artifacts; any mismatch between the re-derived number and a document is a
  red flag.
- For SELFMOD-1, the **protected fresh-input re-check** (b08152 secret) is the definitive anti-fabrication
  step and is *not* available to an internal session — a result is only fully trustworthy once that step
  passes independently.

## 4. What is explicitly NOT external replication

- Re-running the CAIN engine with CAIN code is internal reproduction, not replication.
- The Darla Brown reproduction covers the KSR-81R engine only, not KSR-144/145.
- No external party has reproduced any KSR-144/145 number yet; external replication is **NOT_OBTAINED**
  and remains a prerequisite for any RSI claim.

## 5. Failure-reproduction instructions

- `r6_methods.py` reproduces the *failure* of the design-effect-adjusted CP (coverage < 0.95) — run it to
  confirm the R6 finding.
- SELFMOD-1's Outcome-B scorer path bug is reproduced by running `scorer.py` and observing
  `outcome_B_machinery: null` while `arms.SELF_MOD.records` is non-empty.
