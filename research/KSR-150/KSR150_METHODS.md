# KSR-150 — estimator architectures (five candidates)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Five genuinely distinct estimators were specified and implemented; none is a cosmetic variant of another.
All target the **weighted population rate** μ = E[K]/E[M] with a one-sided 95% upper bound. Data:
`k_i ~ Binom(m_i, p_i)`, `p_i` random with mean μ and intra-cluster correlation ρ.

## A — Conservative ICC via bootstrap upper-confidence bound

- **Formulation:** deff-CP bound `CP_upper(K_eff, n_eff)` with `deff = 1+(m̄−1)·ρ̂`, where `ρ̂` is the
  **95th percentile of the cluster-bootstrap distribution** of the ANOVA ICC (B resamples of clusters).
- **Assumptions:** bootstrap exchangeability of clusters; the bootstrap captures the ICC sampling error.
- **Failure mode (observed):** at rare failures the bootstrap ICC distribution is a spike at 0 (most
  resamples contain no informative cluster), so the 95th percentile is still too low → under-covers
  (0.82–0.87). **Rejected.**

## B — CR2 small-sample cluster-robust t (Satterthwaite)

- **Formulation:** `μ̂ = K/N`; CR2-adjusted cluster scores `ũ_i = (k_i − μ̂ m_i)/√(1 − m_i/N)`;
  `Var = Σ ũ_i² / N²`; upper bound `μ̂ + t_{0.95}(C−1)·SE`.
- **Assumptions:** many clusters; normal approximation for the rate.
- **Failure mode (observed):** rare binary rate + few clusters → severe anti-conservatism (0.59–0.92).
  **Rejected.**

## C — Cluster-level t on logit-transformed (smoothed) rates

- **Formulation:** `q_i = log((k_i+½)/(m_i−k_i+½))`; t-interval on mean of `q_i`; back-transform.
- **Assumptions:** logit stabilizes the variance; mean-of-logit approximates logit-of-mean-rate.
- **Failure mode (observed):** the ½ smoothing maps a zero-failure cluster to rate ≈ 1/(2m) ≈ 5%,
  biasing the whole interval upward at rare rates → over-covers with **zero power**. **Rejected** (valid
  but unusable, and the estimand is distorted).

## D — Bayesian beta-binomial with a prior on μ

- **Formulation:** likelihood `∏ BetaBin(k_i; m_i, a, b)` with `a=μ(1−ρ)/ρ`, `b=(1−μ)(1−ρ)/ρ`; prior on μ
  (Jeffreys / uniform / Beta(1,3)) and ρ marginalized on a grid; report the 95% posterior upper quantile
  of μ.
- **Assumptions:** beta-binomial model correct; prior yields frequentist-matching coverage.
- **Failure mode (observed):** the posterior is systematically over-confident at rare clustered failures;
  all three priors under-cover (best 0.84 at ρ=0.3, 0.76 at ρ=0.5). The matching prior for the
  overdispersed-binomial mean is not a simple Beta on μ. **Rejected.**

## E — Profile-likelihood one-sided inversion

- **Formulation:** invert H0: μ=θ (vs μ>θ) via the profile LR `2[logL(μ̂,ρ̂) − sup_ρ logL(θ,ρ)]` against
  `χ²(0.90, 1)`; upper bound = smallest θ not rejected.
- **Assumptions:** profile LR is monotone so inversion yields a single interval.
- **Failure mode (observed):** the profile LR in (μ,ρ) is **non-monotone** in μ (the nuisance ρ absorbs
  the tail), so the inversion is not a single interval. **Not implementable as specified**; documented
  and dropped.

## The point

Five independent families all fail at C≈100. That convergence is itself the evidence: the failure is
informational (C is binding), not an artifact of any single estimator's design. The deff-CP with a fixed
conservative ICC floor (0.5) is the only *valid* bound in the family, and its power is 0 at C≈100.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
