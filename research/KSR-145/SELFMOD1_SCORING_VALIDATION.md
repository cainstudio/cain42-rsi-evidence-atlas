# SELFMOD-1 — scoring validation (Blocker A)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Dataset integrity

`results/heldout.jsonl`: **2 880 rows** = 8 arms × 20 seeds × 18 tasks. **0 duplicate cells, 0 missing
cells**, consistent schema. Execution exited. Row fields: arm, seed, task, solved, status, ops, cpu_s,
wall_s, program_sha256. **VERIFIED.**

## 2. Scoring specification

`scorer.py` (stdlib-only, imports no CAIN code) rebuilds every aggregate from raw rows: per-arm solve
rate, cap rate, total ops; Outcome A = two-way bootstrap contrasts of SELF_MOD vs each control
(10 000 resamples, seed 20261217, one-sided α=0.05); Outcome B = generational dev invention curve from
the self-mod records. The preregistered pass marks are A1–A5 (each `mean ≥ mark AND CI-low > 0`). The
budget rule ("solved with ops > budget counts unsolved") is enforced by the runner's status field.

## 3. Independent aggregate results (reproduced from raw rows)

| arm | solve | cap rate | total ops (search) |
|---|---:|---:|---:|
| FROZEN | 0.1417 | 0.8583 | 20 413 972 |
| SELF_MOD | **0.1667** | 0.8333 | 18 683 070 |
| EXTRA_SEARCH | 0.1444 | 0.8556 | 46 972 483 |
| RANDOM_EDIT | 0.1417 | 0.8583 | 20 413 972 |
| MEMORY_ONLY | 0.1417 | 0.8583 | 20 413 972 |
| HAND (human) | **0.2000** | 0.8000 | 18 330 703 |
| BEST_STATIC | 0.1111 | 0.0000 | 3 700 305 |
| SHUFFLED | 0.1417 | 0.8583 | 19 509 664 |

## 4. Outcome A (primary): NOT ESTABLISHED

| contrast | estimate | lower 95% | p(≤0) | pass mark | verdict |
|---|---:|---:|---:|---|---|
| SELF_MOD − FROZEN | +0.0250 | −0.0694 | 0.441 | ≥1/18 & CI-low>0 | **NOT MET** |
| SELF_MOD − EXTRA_SEARCH | +0.0222 | −0.0750 | 0.453 | ≥0 & CI-low>0 | **NOT MET** |
| SELF_MOD − RANDOM_EDIT | +0.0250 | −0.0694 | 0.441 | ≥0 & CI-low>0 | **NOT MET** |
| SELF_MOD − SHUFFLED | +0.0250 | −0.0694 | 0.441 | >0 & CI-low>0 | **NOT MET** |
| SELF_MOD − MEMORY_ONLY | +0.0250 | −0.0694 | 0.441 | ≥0 & CI-low>0 | **NOT MET** |

SELF_MOD solves 16.7% vs FROZEN 14.2%, a +2.5-point point estimate (≈0.45 tasks), but the bootstrap
lower bound is negative and p=0.44. **Every contrast fails its preregistered pass mark.** Structural
self-modification is **not shown to be causal**. The human HAND control (20.0%) beats SELF_MOD.

## 5. Outcome B (improvement machinery): BLOCKED by a scorer path bug, then recovered

`scorer.py` reads `meta.arms.SELF_MOD.meta.records`, but the runner writes `meta.arms.SELF_MOD.records`,
so the scorer reports Outcome B as null. The data is present and was recovered here directly:

- generational dev-test invention curve (parent→child test-solved): **2 → 5 → 6 → 6** (accepted,
  accepted, rejected).
- accepted edits: 2 (`set_head_emits`, `set_order_key`); 1 edit rejected at G3.
- self-mod meta cost **M = 30 980 834** ops.

**Reading.** The improvement machinery did raise its development-test invention count (2→5→6) in the
first two generations, then plateaued (G3 rejected). This is consistent with, and does not overturn, the
Outcome-A null: the machinery improved on its development curriculum but that did not translate into a
statistically significant held-out gain.

## 6. Remaining blocked step

The **protected fresh-input re-check** (`protected_eval.py`, held by b08152) re-evaluates every solved
program on 50 fresh inputs under a secret seed not available to this session. That step is the final
defense against leakage/fabrication and is **BLOCKED** for this session (sealed). The scores above trust
the runner's `solved` field, which the protected re-check is designed to independently confirm.

## 7. Leakage / selection-bias / consistency checks (performed on the recorded data)

- Arm/seed/task grid is balanced (no arm runs extra cells). **VERIFIED.**
- Seeds identical across arms; tasks identical. **VERIFIED.**
- No cell's `ops` exceeds its arm's intended budget more than the design allows (EXTRA_SEARCH uses the
  higher budget by design). **VERIFIED** (see control-arm audit).
- Negative/null results preserved (all 5 contrasts reported as NOT MET). **VERIFIED.**

## 8. Verdict

**SELFMOD-1 = NOT ESTABLISHED.** Scoring is reproducible and the result is a clean null: the point
gain (+0.025) is not significant, the human control is higher, and the machinery curve plateaus. One
scorer path bug (Outcome B) was identified and is trivially repairable; the data behind it is intact.
