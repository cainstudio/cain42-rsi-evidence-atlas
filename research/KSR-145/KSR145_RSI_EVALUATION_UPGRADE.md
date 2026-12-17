# KSR-145 — RSI evaluation upgrade

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Strengthens the compounding / second-order evaluation so it distinguishes first-order optimization from
improvement of the improvement mechanism.

## 1. Eight improvement types the evaluation must separate

| type | signature | test |
|---|---|---|
| constant improvement | gap grows linearly, gains flat | gain-slope ≈ 0 (R1) |
| accelerating improvement | gains increasing | positive gain-slope (compounding) |
| repeated rediscovery | same structure found each gen, no new mechanism | MEMORY_ONLY reproduces gain |
| temporary optimization | dev gain disappears on held-out | held-out gain ≈ 0 |
| compute-driven | gain scales with ops | COMPUTE_MATCHED / EXTRA_SEARCH reproduces gain |
| memory-driven | library size explains gain | MEMORY_ONLY reproduces gain |
| search-budget-driven | more search ops per task explain gain | EXTRA_SEARCH reproduces gain |
| genuine mechanism improvement | gain persists, transfers, survives removal of assistance | SELF_MOD beats all controls, transfers, causally attributed |

## 2. Required evidence for second-order (C), beyond a benchmark score

- **Persistence:** the gain is present in *every* generation after it first appears, not a one-off.
- **Held-out transfer:** the improved procedure, not just its outputs, improves discovery on unseen tasks.
- **Equal compute:** SELF_MOD vs FROZEN at matched total ops (search + meta), and vs COMPUTE_MATCHED.
- **Causal attribution:** RANDOM_EDIT and SHUFFLED_EDIT do **not** reproduce the gain (the specific,
  self-chosen edits matter).
- **Survives removal of assistance:** the gain persists when any temporary assistance (extra dev budget,
  hand-supplied priors) is removed.
- **Reproducible generational gain:** the gain is not a single-lineage artifact (leave-one-lineage-out).
- **Improves the discovery/evaluate/retain loop:** the accepted edit changes *how* the procedure
  discovers/evaluates/retains — not just what it memorizes.

## 3. Tests that distinguish first-order from second-order

1. **Curvature test** (D): positive slope of per-generation gains, not of the gap (R1).
2. **Compute-equivalence test** (C): SELF_MOD − COMPUTE_MATCHED and SELF_MOD − EXTRA_SEARCH must be
   positive with CI-low > 0.
3. **Memory-equivalence test** (C): SELF_MOD − MEMORY_ONLY must be positive (procedure change, not
   library accumulation).
4. **Random/shuffle causality** (C): SELF_MOD − RANDOM_EDIT and SELF_MOD − SHUFFLED must be positive.
5. **Persistence test:** re-score every adopted procedure on a fresh held-out block each generation;
   count generations where the gain holds.
6. **Assistance-removal test:** strip the dev-extra budget/priors and re-measure; a gain that vanishes
   is not a mechanism improvement.

## 4. Status of the existing synthetic validation vs this upgrade

The existing S4 simulation validated **constant vs accelerating** (2.2% vs 100%) — necessary but not
sufficient. It did **not** simulate repeated-rediscovery, temporary-optimization, or search-budget
confounds as distinct mechanisms. KSR-145 therefore adds those as **explicit pre-specified contrasts**
(tests 1–6), each with its own arm/ablation. A favorable benchmark score alone remains insufficient;
second-order RSI stays unestablished until tests 1–6 are satisfied.

## 5. Direct empirical check available now (SELFMOD-1)

SELFMOD-1 is a concrete instance of this framework: its SELF_MOD gained +0.025 over FROZEN but failed
every causality contrast (CI-low ≤ 0) and the machinery curve plateaued (2→5→6→6). It is a textbook
**first-order/dev-only gain that did not meet second-order criteria** — exactly what tests 1–6 are
designed to catch. This is reported as NOT ESTABLISHED, not as a near miss.
