# KSR-150 — independent review package

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## What an independent reviewer must confirm before the estimator is adopted

1. **The Bayesian beta-binomial implementation is correct** and its marginalization over ρ is proper
   (not a profile/max, not an empirical-Bayes prior).
2. **The μ=0.02/ρ=0.5 under-coverage is closed** by a finer μ grid and/or a slightly more conservative
   prior on ρ, and the fix does not reintroduce the power collapse.
3. **The grid is fine enough near μ=0** that coverage and power are not grid artifacts.
4. **Cluster-count escalation**: the minimum C for a pre-specified power floor is computed correctly.
5. **The Monte Carlo acceptance criterion** (lower bound of the coverage CI ≥ 0.95) is applied, not the
   point estimate.

## Unresolved objections

- **Prior sensitivity**: how does the bound change under Beta(0.5,0.5) vs Uniform on ρ? Not yet swept.
- **Boundary behavior**: profile/Bayesian bounds at μ→0 can be optimistic; needs an explicit check.
- **Misspecification**: the beta-binomial is exact for the simulated DGP but the real failure process may
  be non-beta (e.g. a few high-rate clusters). Needs a misspecification scenario.

## Evidence required to approve

- A frozen, independently-implemented reproduction of `estimator_comparison.json`.
- A prior-sensitivity sweep (Uniform, Beta(0.5,0.5), and a bounded-ICC prior).
- A misspecification scenario (two-component mixture of cluster rates).
- A documented minimum-C table for the chosen power floor.

## Status

**PENDING INDEPENDENT REVIEW.** The estimator is a strong candidate, not yet an approved confirmatory
instrument.
