# KSR-150 — estimator benchmark (comparison)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

All numbers synthetic (Monte-Carlo), seed 20261217, reproducible via `ksr150_benchmark.py` (full JSON in
`ksr150_results.json`). Trials = 300 (benchmark) / 500 (escalation). Coverage is the fraction of runs
where the one-sided 95% upper bound is ≥ the true rate; power is the fraction where the bound ≤ 1% when
the true rate is 0.5%. MC standard error ≈ 0.011–0.014 at p≈0.95 (n=300–500).

## 1. Head-to-head at the gate boundary (μ=0.01, C=100)

| method | cov ρ=0 | cov ρ=0.3 | cov ρ=0.5 | power @ μ=0.5% | verdict |
|---|---:|---:|---:|---:|---|
| M0 i.i.d. Clopper–Pearson | 0.967 | ~0.76 | ~0.69 | high (anti-cons.) | **DISPROVEN** |
| M1 deff-CP point ICC (R6) | 0.967 | 0.833 | 0.800 | 0.38 | **DISPROVEN** |
| M2 deff-CP +0.2 margin (KSR-146 "R7") | 1.000 | 0.973 | **0.913** | 0.16 | **FAILED (ρ=0.5)** |
| M3 deff-CP ICC floor 0.5 | 1.000 | 1.000 | 1.000 | **0.00** | VALID, **zero power** |
| A deff-CP bootstrap-ICC UCB | 0.977 | 0.873 | 0.820 | 0.34 | FAILED (under-covers) |
| B CR2 cluster-robust t | 0.920 | 0.723 | 0.683 | 0.54 | FAILED (anti-cons.) |
| C cluster-t on logit rates | 1.000 | 1.000 | 1.000 | **0.00** | VALID, **zero power** (smoothing bias) |
| D Bayesian beta-binomial (best prior) | 0.940 | 0.842 | 0.756 | 0.50 | FAILED (under-covers) |
| E profile-LR inversion | — | — | — | — | **not invertible** (non-monotone profile) |

## 2. Why no candidate passes Criteria 1–4 at C=100

The only *valid* methods (M3 floor, C logit-t) have power 0.00. Every method with meaningful power
(B, D) under-covers. The valid bound is ≈3× the point estimate, so it can never distinguish 0.5% from 1%
at C=100. **This is an information limit, confirmed across five distinct estimator families.**

## 3. Escalation: the valid method's power vs. cluster count (floor 0.5)

| C | power @ ρ=0.3 | power @ ρ=0.5 | coverage |
|---:|---:|---:|---:|
| 100 | 0.000 | 0.000 | 1.00 |
| 200 | 0.084 | 0.122 | 1.00 |
| 500 | 0.448 | 0.436 | 0.99 |
| 1000 | 0.780 | 0.724 | 0.99 |
| 2000 | 0.980 | 0.936 | 0.99 |

Coverage stays ≥ 0.95 at every C; power becomes useful (≥ 0.8) only at **C ≈ 1000–2000**.

## 4. Adversarial scenarios (μ=0.01, ρ=0.3, C=100)

| scenario | M2 margin | M3 floor | D Bayesian |
|---|---:|---:|---:|
| logit-normal rates | 1.000 | 1.000 | 1.000 |
| two-component mixture | 1.000 | 1.000 | 1.000 |
| outlier cluster | 1.000 | 1.000 | 0.930 |
| 20% missing data | 0.987 | 1.000 | 0.717 |

Misspecification that inflates between-cluster variance (logit-normal, two-component) makes the
conservative methods *over*-cover; missing data degrades the Bayesian (0.717) and margin (0.987) more
than the floor. The floor is the most robust, consistent with it being the most conservative.

## 5. Conclusion

**No estimator is simultaneously valid and powered at C ≈ 100 for a 1% rare clustered rate.** The R6/R7
family fails for a reason that is now quantified: the binding constraint is the number of informative
clusters, and the required cluster count is **≈1000–2000** — an order of magnitude beyond the current
design. Recommended next step (non-confirmatory): either (a) escalate the reliability negative-sample to
C ≥ 1000 and re-validate, or (b) reformulate the gate as an explicit one-sided test with a pre-specified
power target and an escalation rule, using the floor-0.5 bound as the interim conservative choice. Neither
is adopted here; both require independent review.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED.**
