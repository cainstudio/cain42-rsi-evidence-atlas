# KSR-150 — root-cause failure analysis (R6 → R7)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

The reliability gate asks for a one-sided 95% upper bound on a clustered binary false-identification
rate (target 1%) with empirical coverage ≥ 0.95. Every prior method failed. This documents exactly why,
and establishes that the failure is **informational, not merely methodological**.

## 1. Why R6 (deff-CP, ANOVA point ICC) failed

The ANOVA ICC is a method-of-moments ratio of between-cluster to total variance. At μ = 1% most clusters
have **zero failures**, so the within-cluster variance (MSW) is estimated almost entirely from
zero-failure clusters, and the between-cluster variance (MSB) is estimated from a handful of informative
clusters. The result is a **systematic downward bias** in the ICC estimate. Feeding the under-estimated
ICC into `deff = 1 + (m̄−1)·ICC` gives `n_eff` too large, so the Clopper–Pearson bound is too tight →
under-coverage (0.83 at ρ=0.3; 0.80 at ρ=0.5; as low as 0.70 over the held-out grid).

## 2. Why the fixed +0.2 ICC margin (KSR-146 "R7") failed

The +0.2 margin is an **additive** correction to an estimate whose bias is **not constant**. The ICC
bias grows with the true ρ (see §3), so a fixed +0.2 is adequate where the bias is small (ρ ≤ 0.3) but
inadequate where it is large (ρ = 0.5–0.6). It also **over-corrects** where the estimator is noisy (few
clusters), giving coverage 1.0 at C=75. It is erratic, not calibrated: coverage 0.913 at ρ=0.5, C=100,
and 0.876 at ρ=0.6. **Confirmed in KSR-150: 0.913 at ρ=0.5.**

## 3. Why ICC estimation bias increases with true ICC

The ANOVA ICC is a ratio estimator whose variance grows with ρ, and it is truncated at 0. At high true ρ
the between-cluster component is large but is estimated from few informative clusters, so the estimator
is both high-variance and downward-biased. Empirically the bias exceeds 0.2 once ρ ≳ 0.4, which is why
no fixed additive margin works. (This is a known property of moment ICC estimators, not a bug.)

## 4. Why the permutation/cluster-t safeguard added nothing

The safeguard is a t-interval on the **unweighted** mean of cluster rates, but the estimand is the
**weighted** (population) rate μ = E[k]/E[m]. Under heterogeneous cluster sizes the two differ, and under
rare failures the cluster-rate distribution is a spike at 0 with a few outliers, so the normal/t
approximation fails. It under-covers its own target, so taking `max(deff-CP, cluster-t)` simply returns
the deff-CP bound — the safeguard never binds. It is a second wrong bound, not a safeguard.

## 5. Why Bayesian beta-binomial failed (KSR-147 and KSR-150)

KSR-150 tested three priors on μ (Jeffreys Beta(1/2,1/2), uniform, and a "shrink-away" Beta(1,3)) with ρ
marginalized on a grid. **All under-cover** at the boundary (best: uniform, 0.842 at ρ=0.3, 0.756 at
ρ=0.5). The posterior credible interval is systematically too narrow because ρ is only weakly identified
at rare failures, and marginalizing over it does not propagate enough uncertainty. The "matching prior"
for the overdispersed binomial mean is **not** a simple Beta on μ; it must account for the dispersion
parameter and the cluster design. (Profile-likelihood inversion has the same disease — the profile LR in
(μ, ρ) is **non-monotonic** in μ, so it cannot be inverted into a single interval; documented, not used.)

## 6. Why the ICC floor 0.5 achieved coverage but destroyed power

The floor `ρ̂ = max(ρ̂_ANOVA, 0.5)` is a **guaranteed-conservative** choice for ρ ≤ 0.5: it forces
`deff` high enough to cover the true ρ. But it forces the *same* wide bound even when the true ρ is small
(ρ=0.05), and the resulting bound is ≈0.03–0.035 (≈3× the point estimate). At the 1% target this bound can
never be ≤ 0.01, so the gate **rejects every detector** (power 0.000 at true rates 0.1%–0.5%). It is
valid but unusable. (It also under-covers at ρ > 0.5, since a floor of 0.5 is below the true ρ=0.6.)

## 7. Why cluster escalation rescues at ≈500 clusters

The binding constraint is the **number of informative clusters**, not the total N. More clusters shrink
the ICC estimator's variance and bias, so a fixed margin/floor becomes adequate. KSR-147 found the +0.2
margin needs C ≥ 500; KSR-150's escalation shows the **valid** floor method needs **C ≈ 1000–2000** to
reach power ≥ 0.8 while keeping coverage ≥ 0.95 (C=100: power 0.0; C=500: 0.45; C=1000: 0.78; C=2000:
0.98 at ρ=0.3).

## 8. Which assumptions broke

1. **"N, not C, determines precision"** — false under clustering; C is binding.
2. **"A point ICC estimate is adequate"** — false; it is biased and high-variance at rare failures.
3. **"A fixed conservative correction is universal"** — false; the required correction grows with ρ.
4. **"Normal/t approximations hold"** — false at rare binary outcomes.
5. **"A Beta prior on μ gives matching intervals"** — false for the overdispersed binomial.

## 9. The central finding

At C ≈ 100 with μ = 1% and high ICC, the **correct** (valid) interval is ≈3× the point estimate. This is
an information limit, not an estimator defect: with ≈10–15 expected failures concentrated in a few
clusters, a 0.5% rate and a 1% rate are **not statistically distinguishable**. No estimator can be both
valid and powered there. The fix is **more clusters (C ≳ 1000–2000)** or a reformulated requirement —
not a cleverer formula.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED.**
