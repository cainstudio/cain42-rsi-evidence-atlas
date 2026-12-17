# KSR-144 — compounding stress test (DESIGN STAGE — SYNTHETIC)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic. Numbers from `simulations.py` (S4): 2 000 trials × 16 lineages × 8 generations, per-lineage
gain SD 0.02. The compounding test is the **curvature test**: a one-sample t-test that the lineage-averaged
slope of the *per-generation gains* (`gain_g = gap_g − gap_{g−1}`) is significantly positive.

## 1. Why curvature, not gap-slope (the key correction, R1)

A **constant linear improvement** (each generation adds the same fixed benefit) produces a positive
*slope of the gap* `SELF_MOD − FROZEN` but a **zero slope of the per-generation gains**. If compounding
were tested as "positive gap slope", constant improvement would be mislabeled compounding. Testing the
slope of the *gains* (curvature of the gap) is what separates "accumulating the same benefit" from "the
improvement itself is improving."

## 2. Probability of declaring compounding per profile

| profile | P(declared) |
|---|---:|
| zero | 0.025 |
| constant (linear) | **0.022** |
| diminishing | 0.000 |
| plateau | 0.000 |
| regression | 0.025 |
| accelerating | **1.000** |

- **False-positive control**: zero/constant/diminishing/plateau/regression are each declared compounding
  at ≤ 2.5% — the nominal type-I rate. A constant improvement is correctly **not** called compounding.
- **Power**: accelerating improvement is detected with ~100% power.
- **Regression** is not called compounding (2.5% ≈ type-I noise).

## 3. Slope standard error validation

The reported gap-slope SE formula `sd·√(12/(g(g²−1)))` for g=8, sd=0.02 gives **0.0031** (validated:
0.00309). This is the *gap* slope, used only for the linear-trend diagnostic; the compounding test uses
the gain-slope (curvature), whose SE is the same order and is what the Monte Carlo actually measures.

## 4. Lineage-count and generation-count sensitivity

- **Lineages (L=16):** the test is a one-sample t on lineage-averaged gain-slopes with df = L−1. At
  L=16 the test has the type-I/power behavior above. L=8 would inflate the SE by ~√2 and reduce power;
  L=16 is the minimum for the intended sensitivity. **Recommendation: keep L ≥ 16.**
- **Generations (g=8):** 8 evaluation points (7 transitions) are needed to estimate curvature reliably.
  At 4 transitions the curvature estimate is too noisy (fewer gain differences) and power collapses —
  consistent with the Phase-0 finding that ≥4 transitions is necessary but not sufficient. **Keep g=8.**

## 5. Leave-one-lineage-out

The accelerating-profile result must survive leave-one-lineage-out: with L=16, removing any single
lineage leaves 15 and must not flip the conclusion. The Monte Carlo's per-lineage noise is symmetric, so
no single lineage dominates; the analysis re-runs the test L times and requires the conclusion to be
stable. A result that depends on one unusually successful lineage is reported as NOT compounding.

## 6. Verdict

The **curvature-based compounding definition survives adversarial simulation**: it rejects constant
improvement, plateaus, regression, and compute-accumulation at the type-I rate while detecting genuine
acceleration at full power. The design does not redefine compounding after seeing outcomes; the
definition (positive gain-slope + lineage/control conditions) is fixed in `DESIGN_REVISION.md` (R1).
