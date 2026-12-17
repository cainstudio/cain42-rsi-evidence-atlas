# KSR-144 — control matrix (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. One matrix mapping every arm to the question it serves, the metric it is scored on, and the
confound it rules out. All arms run on the same held-out task draws at equal total compute unless marked
otherwise.

## 1. Arm definitions

| Arm | Procedure | Inherits | Self-modifies |
|---|---|---|---|
| NO_TRANSFER | per-task from scratch | nothing | no |
| FROZEN | KSR-92 procedure learned once at G0, never changed | G0 library | no |
| FRESH | rediscover per generation, no inheritance | nothing | no |
| COMPUTE_MATCHED | non-recursive, pooled train, same budget | pooled only | no |
| RANDOM_EDIT | self-mod loop, uniform-random mutations | yes | yes (random) |
| SHUFFLED_EDIT | self-mod loop, accepted edits applied to wrong component | yes | yes (shuffled) |
| BEST_STATIC | strongest fixed procedure from development | yes | no |
| HUMAN_DESIGNED | human-specified procedure (disclosed, never "autonomous") | yes | no |
| MEMORY_ONLY | inherits discovered structures, not the procedure | library only | no |
| SELF_MOD | full recursive self-modification | yes | yes |

## 2. Question × arm coverage

| Question | Primary contrast | Supporting controls | Metric |
|---|---|---|---|
| Q1 Reliability | target A/B detectors vs matched nulls | randomized/shuffled/degenerate/structurally-similar negatives | FP rate (≤1% 95% UB), recall (≥90%), precision, calibration |
| Q2 Transfer | CLASS_TRANSFER (=SELF_MOD w/ inherited class) vs NO_TRANSFER | FROZEN, FRESH, COMPUTE_MATCHED, RANDOM_EDIT, SHUFFLED_EDIT, STRONG_CONVENTIONAL | norm cost ≥10%↓, accuracy within 2pp margin |
| Q3a Second-order | SELF_MOD vs FROZEN | RANDOM_EDIT, SHUFFLED_EDIT, COMPUTE_MATCHED, BEST_STATIC, HUMAN_DESIGNED, MEMORY_ONLY | norm cost, SESOI 0.02, equal compute |
| Q3b Compounding | slope(SELF_MOD − FROZEN) over ≥4 transitions | COMPUTE_MATCHED, MEMORY_ONLY | slope ≥ 0.01/gen, Holm α, leave-one-lineage-out |

## 3. Confound → control mapping

| Confound | Ruled out by |
|---|---|
| Any edit helps (not self-chosen edits) | RANDOM_EDIT |
| Edit *content* matters (vs just applying edits) | SHUFFLED_EDIT |
| More compute suffices | COMPUTE_MATCHED |
| A good static procedure suffices | BEST_STATIC |
| Human design suffices | HUMAN_DESIGNED |
| Memory accumulation, not procedure change | MEMORY_ONLY |
| In-family overfitting of the transfer prior | held-out domains with independent generators |
| Detector passes by rejecting everything | recall ≥ 90% gate |
| Detector passes by accepting everything | FP ≤ 1% gate |
| Single lucky lineage | ≥16 lineages, leave-one-lineage-out |

## 4. Blinding and scoring

The external evaluator, held-out generator, and final acceptance gate are held outside the discovery
system. Arm labels are blinded to the scorer where feasible; the independent scorer recomputes every
metric from raw held-out logs using separate code. A passing integrity check is never presented as
scientific validity.
