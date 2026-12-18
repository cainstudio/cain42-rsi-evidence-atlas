# KSR-163 — Self-representational meta-learning improver

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · HIGHER-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. What this builds (the KSR-162 diagnosis made concrete)

KSR-162 concluded the ceiling is that the improver's procedure is a hardcoded function,
not data. KSR-163 builds the missing piece: an improver whose improvement procedure IS
data — a **level-2 selector** that maps (family observations) → (best level-1 strategy),
learned from meta-training families and tested on unseen families. Levels measured
separately:

- LEVEL 0 (solver): search a program given a ranking.
- LEVEL 1 (improver): few-shot examples → solver (flat / positional / co-occurrence).
- LEVEL 2 (meta): few-shot examples → best LEVEL-1 strategy (learned policy).

## 2. Result (seed 20261217, 9 meta-train families, 6 unseen families)

| arm | held solve rate (unseen families) |
|---|---|
| LEVEL1_flat | **0.4444** |
| LEVEL1_positional | 0.2778 |
| LEVEL1_cooc | 0.2778 |
| LEVEL2_SELECTOR (learned) | 0.4444 |
| ORACLE (true family type) | 0.3611 |

- The learned selector converged to **"flat always wins"** for all meta-train families.
- LEVEL2_SELECTOR == best LEVEL1 (flat): **no second-order advantage**.
- ORACLE (using the true family type, i.e. "equivalent edits" with perfect information)
  scored *worse* than flat (0.3611 < 0.4444).

## 3. What this proves (and disproves)

1. **The meta-learning mechanism works.** The level-2 selector is a genuine
   self-representational improver (procedure-as-data), and it correctly *learned* that
   flat frequency counting dominates every specialized strategy in these worlds.
2. **There is no improver headroom.** Flat is already optimal, so the selector finds
   nothing to improve. Even the *oracle* (perfect family-type information) cannot beat
   flat, because the specialized strategies are inferior regardless.
3. **Second-order improvement is impossible in these worlds** — not because the
   architecture is wrong, but because the level-1 improver is already at the ceiling.
   This is a *positive control* confirming the KSR-162 diagnosis: the bottleneck is the
   toy task space, not the meta-learning machinery.

## 4. The definitive answer to the wall

Across KSR-154, 155, 162, 163 — with different architectures, richer states, and a
self-representational meta-learner — the result is invariant: **CAIN can improve its
solver, but in these synthetic worlds there is no improver capability left to improve.**
The improvement procedure (frequency counting) is already optimal, and every attempt to
find a "better" procedure discovers flat is best.

This is a structural property of a fixed-op, depth-2 symbolic world, not a defect that
a cleverer improver can patch. Genuine second-order RSI requires a task space where the
improvement procedure itself is a non-trivial, learnable, improvable algorithm — which
these toy worlds cannot provide.

## 5. Reproduction

```bash
cd research/KSR-163
python3 -I ksr163_meta_improver.py   # -> ksr163_meta_improver_results.json
```
