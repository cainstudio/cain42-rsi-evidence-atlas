# KSR-150 — simulation protocol

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Data-generating process

C clusters; cluster size `m_i` drawn from a frozen distribution (unequal 2–20, or small 1–5); cluster rate
`p_i ~ Beta(μ(1−ρ)/ρ, (1−μ)(1−ρ)/ρ)`; failures `k_i ~ Binomial(m_i, p_i)`. All draws seeded
(`np.random.default_rng(20261217)`, `random_state=` passed to every scipy draw).

## Scenario grid

Development: (μ, ρ, C) ∈ {(0.01,0.1,100), (0.01,0.3,100)}. Held-out validation: {(0.005,0.5,100),
(0.01,0.5,100), (0.01,0.3,50,small), (0.02,0.5,100)}. The held-out set includes the hardest
high-ICC/high-μ cases that the earlier R6/R7 calibration did not cover.

## Monte Carlo protocol

- N = 300 trials per scenario (Monte Carlo SE ≈ 0.008 at coverage 0.95; reported CIs account for this).
- Every estimator evaluated on identical data draws.
- Lower-tail coverage, false-acceptance (P(bound ≤ 1%)), and mean interval width all recorded.

## Reproducibility

`estimator_comparison.py` (stdlib + numpy + scipy), frozen seed, zero CAIN imports. Re-running reproduces
`estimator_comparison.json` byte-for-byte. Development and held-out scenarios are hard-coded and never
re-ordered based on results.

## What is out of scope

Confirmatory experiments, sealed held-out data, and any claim that a synthetic coverage result is a
real-world guarantee.
