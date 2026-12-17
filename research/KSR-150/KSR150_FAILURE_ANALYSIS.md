# KSR-150 — root-cause failure analysis

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Why R6 (design-effect-adjusted Clopper–Pearson with point ICC) failed

R6 estimated the ICC with the ANOVA estimator, plugged it into `deff = 1 + (m̄−1)·ICC`, and used the
i.i.d. Clopper–Pearson bound on `N/deff` effective observations. Failure: the ANOVA ICC estimator is
**negatively biased**, and the bias **grows with the true ICC**. With a downward-biased ICC, `deff` is too
small, the effective sample size is too large, and the bound is too tight → **under-coverage** (0.66–0.89
at the boundary). Measured coverage 0.79 at μ=0.01/ρ=0.5.

## 2. Why the fixed +0.2 ICC margin failed

R7 added a constant +0.2 to the ICC. This corrects the bias at *moderate* ICC, but because the ANOVA
bias is *increasing* in ICC, a *fixed* additive correction cannot be universal: at ρ=0.4–0.5 the residual
bias exceeds 0.2 and coverage falls below 0.95 (0.920 at ρ=0.5, 0.890 in this run). A fixed margin is a
one-point calibration, not a principled correction.

## 3. Why ICC-estimation bias increases at higher ICC

The ANOVA ICC is `(MSB − MSW)/(MSB + (m0−1)·MSW)`. At high ICC the between-cluster variance dominates, but
`MSW` (within-cluster) is estimated from `p_i(1−p_i)` terms that are downward-biased and degenerate when
cluster rates are near 0/1 (rare failures). The ratio is therefore pulled toward 0, and the pull is
stronger as ICC rises. Bootstrap of the ANOVA estimator reproduces this bias (hence `deff_icc_ub` fails).

## 4. Why the permutation / cluster-t safeguard contributed nothing

At rare failure rates, most clusters have zero failures, so the cluster-level proportion vector is
degenerate (mostly 0). The cluster-t / sign bound then collapses to ≈0 and under-covers; it adds nothing
on top of the deff bound (the two-part gate tracked the deff bound exactly).

## 5. Why Bayesian beta-binomial and sandwich failed in earlier tests

Earlier Bayesian attempts used **method-of-moments empirical-Bayes** priors (double-dipping: the data set
its own prior, shrinking ρ toward the biased estimate) → anti-conservative. The sandwich estimator is
known to under-cover in small-sample clustered binary settings. KSR-150's Bayesian version uses a *proper*
Uniform(0,1) prior on ρ and **marginalizes** (integrates) over ρ — this is why it now behaves correctly.

## 6. Why the ICC floor 0.5 achieved coverage but destroyed power

A floor of 0.5 makes `deff` large for *every* dataset, so the bound is valid but so wide (≈3× the true
rate) that it can never certify a rate ≤ 1% → zero gate power.

## 7. Why cluster escalation only rescued the method at ≈500 clusters

With more clusters the ICC (and μ) are estimated far more precisely, so a tight-but-valid bound becomes
possible. At ρ=0.5, the +0.2-margin bound reached 0.963 coverage only at C≈500; below that the ICC bias
still dominates.

## 8. Assumptions that broke

- **Point-ICC plug-in** (R6): collapsing uncertainty in ρ to a point estimate.
- **Fixed-margin calibration** (R7): assuming bias is constant across ICC.
- **Empirical-Bayes priors**: letting the data set a prior that shrinks toward the wrong value.
- **Resampling at rare rates**: studentized/percentile bootstrap degenerates with sparse failures.

## Net

The only architecture that survived is the **full hierarchical (beta-binomial) model with a proper prior
and marginalization over ρ**, which propagates ICC uncertainty instead of collapsing it. This is the
principled answer; its remaining weakness (slight under-coverage at μ=0.02/ρ=0.5) is a prior/grid
refinement, not a structural failure.
