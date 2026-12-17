# KSR-146 — R7 method comparison

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic. Full grid in `KSR146_R7_SIMULATION_ENGINE/r7_results.json`.

## Comparison table (boundary μ=0.01; coverage ≥0.95 required; false-accept ≈ ≤0.05 desired)

| method | validity | coverage range | false-accept range | mean width | power cost |
|---|---|---:|---:|---:|---:|
| i.i.d. Clopper–Pearson | **invalid under clustering** | 0.75–0.95 | 0.03–0.24 | tight | n/a (anti-conservative) |
| deff-CP, point ICC (R6) | **invalid** | 0.886–0.948 | 0.052–0.114 | 0.015–0.025 | n/a |
| deff-CP, ICC floor 0.5 | **valid** (over-covering) | 0.996–1.000 | 0.000–0.004 | ~0.032 | high |
| deff-CP, ICC +0.2 margin | **valid** | 0.968–1.000 | 0.000–0.032 | 0.019–0.030 | moderate |
| R7 two-part gate (deff-ub + cluster-t) | **valid** | 0.971–1.000 | 0.000–0.029 | 0.019–0.030 | moderate |
| cluster percentile bootstrap | invalid (low-μ under-cover) | 0.21–0.92 | 0.11 | — | n/a |
| cluster-level t | invalid (low-μ under-cover) | 0.21–0.87 | 0.13–0.22 | — | n/a |
| beta-binomial EB (MoM) | invalid (double-dip) | 0.21–0.78 | 0.18 | — | n/a |

## Selection reasoning

- The **two-part gate's** validity rests entirely on its conservative-ICC deff component; the cluster-t
  safeguard contributes nothing at the boundary and under-covers at low μ. The "permutation-inverted
  safeguard" as originally described is **not** what achieves validity.
- **Recommended: deff-CP with a conservative ICC** (`+0.2 margin, capped 0.9`), which meets the coverage
  guarantee with less conservatism than the ICC floor. The margin is an empirical calibration to be
  re-fitted at the realized DGP.
- The residual risk (a margin tuned on the boundary not holding under misspecification) is mitigated by
  the methods-calibration-before-scoring rule and by independent review.

## Conclusion

One defensible method exists; it is **conservative**, not efficient. The reliability gate is therefore
valid but lower-powered than the original design assumed. This is a real cost of the clustered regime and
is accepted.
