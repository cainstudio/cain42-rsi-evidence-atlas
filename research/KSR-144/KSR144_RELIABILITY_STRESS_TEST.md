# KSR-144 — reliability stress test (DESIGN STAGE — SYNTHETIC)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic. Numbers from `simulations.py` (S1), seed `20261217`.

## 1. The gate under stress

Gate: one-sided 95% Clopper–Pearson upper bound on the observed false-identification rate ≤ 1%.
`k_max(n)` = largest observed false-positive count that still passes: {299: 0, 628: 2, 1000: 4,
1441: 8, 2000: 12}.

**Pass probability at each true FP rate (columns = sample size n):**

| true FP | 299 | 628 | 1000 | 1441 | 2000 |
|---:|---:|---:|---:|---:|---:|
| 0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.1% | 0.741 | 0.974 | 0.996 | 1.000 | 1.000 |
| 0.2% | 0.550 | 0.867 | 0.948 | 0.997 | 1.000 |
| 0.5% | 0.223 | 0.392 | 0.440 | 0.702 | 0.792 |
| 0.75% | 0.105 | 0.150 | 0.131 | 0.249 | 0.267 |
| 1.0% | 0.050 | 0.050 | 0.029 | 0.050 | 0.038 |
| 1.5% | 0.011 | 0.004 | 0.001 | 0.001 | ~0 |
| 2.0% | 0.002 | ~0 | ~0 | ~0 | ~0 |

**Reading.** At a *perfect* detector (0%), the gate always passes. At a detector whose true rate is
exactly 1%, it passes at the nominal α ≈ 5%. At 1.5% true rate it passes ~1% (n=299) and ~0.1% (n=628).
So the gate controls the false-acceptance of a >1% detector correctly. **n=299 is the bare minimum;
n=628 materially reduces the risk of wrongly passing a 1.5% detector, and is the recommended floor for
the i.i.d. case.**

## 2. Dependence (clustered errors) — the gate is not i.i.d.-safe

Beta-binomial with cluster ICC ρ (100 clusters of 10), n=1000, `k_max=4`:

| true FP | ρ=0 (iid) | ρ=0.02 | ρ=0.1 | ρ=0.3 |
|---:|---:|---:|---:|---:|
| 0.2% | 0.951 | 0.933 | 0.895 | 0.853 |
| 0.5% | 0.434 | 0.452 | 0.484 | 0.547 |
| 1.0% | 0.024 | 0.036 | 0.090 | 0.176 |

A detector with true FP 1% but *correlated* errors (ρ=0.3) passes the gate **17.6%** of the time instead
of 2.4% — a ~7× inflation of false-acceptance. **Consequence:** the reliability gate must use a
lineage-clustered bound, not i.i.d. Clopper–Pearson, and the negative population must be sized with a
design effect. This is the strongest finding of the reliability simulation and is binding (R3).

## 3. Recall / sensitivity

- **34 positives is insufficient.** Observed recall CI: 31/34 → [0.76, 0.98]; 34/34 → [0.897, 1.0];
  95/100 → [0.887, 0.984]; 180/200 → [0.850, 0.938]. Even a perfect 34/34 cannot place the lower bound
  at 0.90.
- **Recommended gate (R2):** recall point estimate ≥ 90% AND one-sided 95% lower bound ≥ 80%, on
  **≥ 200 planted positives per target**. At 180/200 (90%) the lower bound is ≈ 0.85 ≥ 0.80, while a
  reject-everything detector (0%) is decisively rejected.

## 4. Recommended sample sizes (both targets, i.i.d. floor → clustered design)

| Target | Negative population | Positive population |
|---|---|---|
| A — operator identity | ≥ 628 i.i.d. → **≈ 1 000** clustered | ≥ 200 planted-orbit positives |
| B — structural class | ≥ 628 i.i.d. → **≈ 1 000** clustered | ≥ 200 planted in-class positives |

Assumptions and confidence levels: one-sided 95% bound, ≤1% FP gate, recall floor 90% point / 80%
lower bound, lineage-clustered negative errors with ICC up to 0.3, design effect ≥ 1.5. These are
**recommendations for human approval**, not yet adopted.
