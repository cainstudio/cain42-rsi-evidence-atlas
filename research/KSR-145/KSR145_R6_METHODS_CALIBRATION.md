# KSR-145 — R6 clustered-binary reliability methods calibration (Blocker D)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

All numbers are SYNTHETIC (simulation), reproducible via `r6_methods.py` (seed 20261217).

## 1. Question

Find a one-sided 95% upper bound on a clustered binary false-identification rate whose empirical
coverage is ≥ 0.95 across realistic data-generating processes, without being trivially wide.

## 2. Methods evaluated

M0 i.i.d. Clopper–Pearson · M1 design-effect-adjusted CP (`n_eff = N/(1+(m̄−1)·ICC)`, ANOVA ICC) ·
M2 cluster percentile bootstrap · M3 cluster-level t-interval on mean of cluster rates ·
M4 beta-binomial empirical-Bayes (MoM hyperparameters → beta posterior quantile).

## 3. Data-generating processes

C clusters of unequal size (2–20), cluster probability `p_i ~ Beta` with mean μ and ICC ρ, failures
`k_i ~ Binom(m_i, p_i)`. Grid: μ ∈ {0.001, 0.005, 0.01, 0.02}, ρ ∈ {0.01, 0.1, 0.3}, C ∈ {50, 100, 200}.

## 4. Results at the boundary the gate actually controls (μ = 0.01)

**False-acceptance** `P(gate passes | true rate = 1%)` (nominal ≈ 0.05):

| method | ρ=0 | ρ=0.05 | ρ=0.1 | ρ=0.3 |
|---|---:|---:|---:|---:|
| M0 iid CP | 0.029 | 0.071 | 0.113 | **0.238** |
| M1 deff CP | 0.030 | 0.060 | 0.071 | **0.124** |

**Coverage** at μ=0.01, ρ=0.3 (nominal ≥ 0.95):

| method | C=50 | C=100 | C=200 | C=500 |
|---|---:|---:|---:|---:|
| M0 iid CP | — | 0.751 | — | — |
| M1 deff CP | 0.805 | 0.875 | 0.896 | **0.919** |

## 5. Findings (honest)

1. **The design-effect-adjusted CP is NOT correct as proposed.** It improves on i.i.d. CP (coverage
   0.75 → 0.87 at the boundary; false-acceptance 0.238 → 0.124), but it still fails to reach the
   advertised ≥ 0.95 coverage, even at 500 clusters (0.919), because the ANOVA ICC estimator
   under-estimates ρ and the deff correction is insufficient.
2. **No simple method reaches nominal coverage.** M2/M3/M4 under-cover at low rates (min coverage 0.21
   at μ=0.001) and are anti-conservative at the boundary (false-acceptance 0.11–0.18 at μ=0.01).
3. **Root cause:** at rare failures + high ICC, the between-cluster variance dominates and no closed-form
   bound carries the full uncertainty. This is a known hard regime, not a bug in the simulation.

## 6. Recommendation (revised design, not a better point estimator)

The reliability gate cannot be validated with a single closed-form estimator. KSR-145 therefore
recommends **R7**: a **two-part gate with a calibrated, over-covering bound**, finalized by a
methods-calibration run at the *realized* DGP:

1. **Primary bound** = design-effect-adjusted CP (reported).
2. **Safeguard bound** = the max of the deff-CP bound and a **cluster-level permutation-test-inverted
   bound** (exact/valid under exchangeable clusters), which is conservative by construction.
3. The gate passes only if **both** bounds ≤ 1%; otherwise it is reported as "coverage not certified".
4. The methods-calibration simulation is run at the estimated (ICC, C, sizes) **before** scoring, and if
   coverage < 0.95 there, the design **escalates** (more clusters / stratified sampling) or **accepts
   over-coverage** and documents the resulting power loss.

Consequence: the reliability gate becomes more conservative (lower power) than originally intended, but
valid. This is the price of the high-ICC regime and must be accepted explicitly.

## 7. Status

**FAILED as proposed; PARTIAL resolution via R7.** The estimator originally proposed in KSR-144 (R6) is
disproven; a redesigned, conservative, methods-calibrated gate is proposed and must be independently
reviewed before freeze. Reproduction: `python3 -I r6_methods.py` → `r6_results.json`.
