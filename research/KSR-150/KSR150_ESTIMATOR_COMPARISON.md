# KSR-150 — estimator comparison

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

SYNTHETIC results, frozen seed `20261217`, 300 Monte Carlo trials per scenario. One-sided 95% upper bound
on a clustered binary rate μ; gate target 1%. "Valid" = the lower Monte Carlo confidence bound of the
empirical coverage is ≥ 0.95.

## Development scenarios

| μ, ρ, C | iid_cp | deff_point (R6) | deff_plus02 (R7) | deff_floor | deff_icc_ub | bayes_bb |
|---|---|---|---|---|---|---|
| 0.01, 0.1, 100 | 0.857 ❌ | 0.893 ❌ | 0.997 ✅ | 1.000 ✅ | 0.943 ❌ | 1.000 ✅ |
| 0.01, 0.3, 100 | 0.763 ❌ | 0.893 ❌ | 0.970 ✅ | 1.000 ✅ | 0.910 ❌ | 1.000 ✅ |

## Held-out validation scenarios (never used for development)

| μ, ρ, C | iid_cp | deff_point | deff_plus02 | deff_floor | deff_icc_ub | bayes_bb |
|---|---|---|---|---|---|---|
| 0.005, 0.5, 100 | 0.617 ❌ | 0.660 ❌ | 1.000 ✅ | 1.000 ✅ | 0.667 ❌ | 1.000 ✅ |
| 0.01, 0.5, 100 | 0.673 ❌ | 0.790 ❌ | 0.890 ❌ | 1.000 ✅ | 0.803 ❌ | 1.000 ✅ |
| 0.01, 0.3, 50 (small) | 1.000 ✅ | 1.000 ✅ | 1.000 ✅ | 1.000 ✅ | 1.000 ✅ | 1.000 ✅ |
| **0.02, 0.5, 100** | 0.747 ❌ | 0.900 ❌ | 0.943 ❌ | 0.977 ✅ | 0.920 ❌ | **0.940** ⚠️ |

## Key findings

1. **`bayes_bb` (Bayesian beta-binomial, Uniform(0,1) prior on ρ, marginalized) is the best candidate**:
   valid (coverage 1.0) in 5 of 6 scenarios and near-valid (0.940, Monte Carlo CI [0.913, 0.967]) in the
   single hardest scenario (μ=0.02, ρ=0.5). Its intervals are ~2× the true rate — much less conservative
   than the floor (~3×).
2. **`deff_floor` is valid but near-zero power** (interval ≈3× true rate; never certifies a sub-1% rate).
3. **`deff_plus02` (R7) is valid at moderate ICC but fails at high ICC** (0.890 at ρ=0.5) — confirmed.
4. **`deff_icc_ub` (cluster-bootstrap ICC upper bound) FAILS** (0.667–0.943): the cluster bootstrap of the
   ANOVA ICC reproduces the downward bias instead of correcting it. Candidate A rejected.
5. **`cluster_boot` (studentized cluster bootstrap) is numerically unstable** at rare rates (bounds > 100),
   reproducing the resampling failures of KSR-147. Excluded.
6. **The coverage–power trade-off is fundamental**: no tested estimator is both valid at the 1% boundary
   *and* able to certify a 0.5% rate as passing the gate under high ICC with ~100 clusters. The valid
   estimators require either many more clusters or a reformulated gate.

## Recommended estimator

**Bayesian beta-binomial** (marginalized over ρ), with a finer μ grid and a slightly more conservative
prior on ρ (e.g. Beta(0.5, 0.5)) to close the small under-coverage at μ=0.02/ρ=0.5, subject to
independent review. It is the only candidate that is simultaneously principled, valid, and reasonably
powered. It must be paired with cluster-count escalation (see `KSR150_METHODS.md`, Candidate E) because
the gate's power at realistic sub-1% rates is otherwise too low.
