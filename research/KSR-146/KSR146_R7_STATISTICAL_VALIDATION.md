# KSR-146 — R7 statistical validation (Phase 2, highest-priority)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic only. Engine: `KSR146_R7_SIMULATION_ENGINE/r7_engine.py` (seed 20261217). Reproducible —
all stochastic draws are seeded (`random_state=rng`); re-running yields a hash-stable `r7_results.json`.
(An earlier draft drew from the unseeded global RNG; that defect is fixed and documented in
`KSR146_BASELINE_RECONSTRUCTION.md` §6. The conclusion below is robust to the fix.)

## 1. The question

Does any clustered-binary one-sided 95% upper bound reach ≥0.95 empirical coverage at the reliability
gate boundary (true FP rate = 1%) under realistic clustering? R6's point-ICC deff-CP was disproven
(coverage 0.886 at high ICC).

## 2. Methods compared

| id | method |
|---|---|
| A_deff_est | design-effect-adjusted CP, ANOVA **point** ICC (R6 proposal) |
| B_deff_floor | deff-CP with ICC **floored at 0.5** |
| C_deff_ub | deff-CP with ICC **+0.2 upper margin** (capped 0.9) |
| D_r7_gate | the R7 two-part gate: max(C_deff_ub, cluster-level t upper bound) |

## 3. Results at the boundary (μ = 0.01, coverage ≥0.95 required)

| ρ | C | A coverage / false-accept | C coverage / false-accept | D coverage / false-accept |
|---:|---:|---|---|---|
| 0.05 | 100 | 0.946 / 0.054 | 1.000 / 0.000 | 0.999 / 0.001 |
| 0.10 | 100 | 0.935 / 0.065 | 0.997 / 0.003 | 0.994 / 0.006 |
| 0.10 | 200 | 0.930 / 0.070 | 0.997 / 0.003 | 0.996 / 0.004 |
| 0.30 | 100 | **0.886** / 0.114 | 0.970 / 0.030 | 0.971 / 0.029 |
| 0.30 | 200 | 0.897 / 0.103 | 0.968 / 0.032 | 0.975 / 0.025 |

(B_deff_floor achieves 0.996–1.000 coverage everywhere, at the cost of mean upper bound ≈0.032.)

## 4. Findings

1. **R6 is disproven** — confirmed: the point-ICC deff-CP under-covers (0.886–0.948) and over-accepts
   (false-acceptance up to 0.114) at high ICC.
2. **R7 is valid only with a conservative ICC.** The point-ICC component is the cause of the failure; the
   ANOVA ICC estimator under-estimates ρ. Replacing the point ICC with a conservative ICC (+0.2 margin,
   capped 0.9) yields coverage ≥0.968 at every tested point — the advertised guarantee is met.
3. **The permutation/cluster-t safeguard alone under-covers** (0.78–0.87) and adds little; the validity
   comes from the conservative-ICC deff component, not the safeguard.
4. **Cost of validity:** over-coverage. Mean upper bound ≈0.023–0.030 (2–3× the true 1%), so the gate
   loses power (a detector at 0.5% may fail the gate). This is accepted and disclosed.

## 5. Required outcome

**A method meeting the prespecified requirements exists**: deff-CP with a conservative ICC
(`C_deff_ub`), validated across the grid. The exact margin must be re-calibrated at the *realized* DGP
before scoring (per the design's methods-calibration clause) — the +0.2 margin is an empirical calibration,
not a universal constant, and this limitation is flagged for independent review.

## 6. Status

**R6 → FAILED. R7 → VALID with a conservative ICC (PARTIAL, requires independent statistical review).**
