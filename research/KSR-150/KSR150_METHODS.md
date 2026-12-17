# KSR-150 — methods (five estimator architectures)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Estimand: μ = mean cluster-level false-identification rate (the superpopulation mean of `p_i`), the
parameter the 1% reliability gate constrains. Data: C clusters, sizes `m_i`, failures `k_i`.

## Candidate A — Conservative ICC upper-confidence-bound deff-CP (REJECTED)

- Formulation: `deff = 1 + (m̄−1)·ρ̂_up`, `ρ̂_up` = 95th percentile of a cluster bootstrap of the ANOVA ICC.
- Assumptions: ANOVA ICC is a consistent estimator (false — it is biased); bootstrap transfers the bias.
- Failure: coverage 0.667–0.943. The bootstrap reproduces, not repairs, the downward bias.
- Refusal condition: refuse if the bootstrap ICC distribution has zero variance.

## Candidate B — Small-sample cluster-robust / wild bootstrap (FAILED here)

- Formulation: studentized cluster bootstrap; `μ̂ ± q_{0.05}·se` with cluster-robust se.
- Failure: numerically unstable at rare rates (bounds > 100); the studentization degenerates when `se≈0`.
- Verdict: documented, rejected for this estimand.

## Candidate C — Hierarchical (beta-binomial) Bayesian — RECOMMENDED

- Model: `k_i ~ Binomial(m_i, p_i)`, `p_i ~ Beta(a,b)`, `a = μ(1−ρ)/ρ`, `b = (1−μ)(1−ρ)/ρ`.
- Priors: `μ ~ Uniform(0,1)`, `ρ ~ Uniform(0,1)` (proper; does not shrink ρ toward 0).
- Estimator: posterior 95th percentile of μ after **marginalizing** (integrating) over ρ.
- Coverage: 1.0 in 5/6 scenarios, 0.94 in the hardest; intervals ≈2× true rate (best power of the valid set).
- Refusal condition: refuse a confirmatory result if the posterior over μ has >X% mass at μ=0 (no signal).

## Candidate D — Profile likelihood (documented, not benchmarked)

- Formulation: profile the beta-binomial log-likelihood over ρ; one-sided Wilks-type bound on μ.
- Expected: similar to Candidate C but possibly anti-conservative at the μ→0 boundary (known Wilks
  failure at boundaries). Deferred for cost; flagged for independent review.

## Candidate E — Adaptive cluster-count escalation (design, not a point estimator)

- Design: given a target rate μ_t and a power floor, pre-compute the minimum C needed so that the
  chosen estimator's 95% bound is ≤ 1% with the required probability. Escalate C (or stratify sampling)
  until the power floor is met. From KSR-147: the +0.2-margin method needed C≈500 at ρ=0.5; the Bayesian
  estimator needs fewer. This is the *complement* to Candidate C, not a rival.

## Cross-cutting rule

No method may produce a confirmatory result unless (a) its coverage is validated on held-out scenarios
(with Monte Carlo lower bound ≥0.95), and (b) the scenario has enough clusters to meet the pre-specified
power floor. Both conditions must hold.
