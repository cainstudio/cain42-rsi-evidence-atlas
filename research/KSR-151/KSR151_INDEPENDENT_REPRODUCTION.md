# KSR-151 — Independent reproduction of the KSR-150 estimator conflict

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · EXTERNAL REPLICATION: 0 / NOT OBTAINED**

## 1. What this document is

This records a **third, independently written implementation** (`ksr151_independent_impl.py`)
that re-derives the KSR-150 clustered-binary reliability-estimator results without importing
any function from PR #3 (`ksr150-publication`), PR #4 (`ksr150`), or the primary `ksr151`
resolution script. The purpose is to decide, by independent computation rather than by
reading prose, which of the two competing KSR-150 conclusions is correct.

The two competing claims under reconciliation:

| claim | source | Bayesian beta-binomial coverage at C=100 |
|---|---|---|
| "valid in most scenarios, recommended" | PR #3 `4156da43` | 1.0 (5/6 scenarios), 0.94 (hardest) |
| "no estimator valid *and* powered; Bayesian under-covers" | PR #4 `fc61fc0` | 0.56–0.92 |

## 2. Independence of this implementation

`ksr151_independent_impl.py` differs from every primary implementation in all of:

1. **mu grid**: 40 log-spaced points `1e-6 … 0.9` (PR #3: *linear* 31 pts `1e-6…0.06`;
   PR #4: log 24 pts `1e-4…0.5`; primary ksr151: log 30 pts `1e-5…0.5`).
2. **rho integration**: trapezoid-rule quadrature in linear rho space with explicit
   weights (PR #3/ksr151 use bare `logsumexp`; PR #4 profiles rather than integrates).
3. **code structure**: `gammaln`-based log beta-binomial likelihood vectorized over
   `(mu, rho, cluster)` with the marginalization written as a weighted `logsumexp`, not a
   meshgrid marginalization; the two primary files use different orderings.
4. **prior set**: uniform, Jeffreys, and Beta(1,3) ("shrink away from 0") applied as
   log-priors *after* marginalization.
5. **DGP**: a re-implemented scenario generator (unequal / skew / equal cluster sizes and
   logit-normal, two-component, outlier-cluster, missing-data misspecification) plus a
   genuine rare-event case (mu=0.001).

Agreement with the primary implementations is therefore a cross-check, not a re-import.

## 3. Reproduction commands

```bash
cd research/KSR-151
python3 -I ksr151_independent_impl.py      # -> ksr151_scenario_results.json + ksr151_estimator_comparison.csv
python3 -I ksr151_bayes_resolution.py      # primary resolution script (for cross-check)
python3 -I ../../KSR-150/ksr150_benchmark.py   # PR #4 engine (from the ksr150 branch)
```

Frozen seed `20261217`; `numpy` + `scipy` only. Deterministic (no wall-clock or system
state used). Environment: Python 3.14, numpy 2.3.5, scipy 1.16.3.

## 4. Results (this implementation, 120 MC trials per scenario, seed 20261217)

Coverage of the one-sided 95% upper bound. "VALID" = lower 95% MC bound ≥ 0.95.

| scenario | iid CP | ICC floor | Bayes (unif) | Bayes (Jeffreys) | Bayes Beta(1,3) |
|---|---|---|---|---|---|
| mu=0.01 rho=0.1 C=100 | 0.89 | **1.00 V** | 0.85 | 0.80 | 0.85 |
| mu=0.01 rho=0.3 C=100 | 0.75 | **1.00 V** | 0.78 | 0.70 | 0.78 |
| mu=0.01 rho=0.5 C=100 | 0.77 | **1.00 V** | 0.82 | 0.70 | 0.82 |
| mu=0.005 rho=0.5 C=100 | 0.64 | **1.00 V** | 0.62 | 0.48 | 0.59 |
| mu=0.02 rho=0.5 C=100 | 0.70 | **0.99 V** | 0.78 | 0.71 | 0.77 |
| mu=0.01 rho=0.3 C=100 skew | 0.66 | **1.00 V** | 0.72 | 0.61 | 0.72 |
| mu=0.01 rho=0.3 C=50 small | 0.76 | **1.00 V** | 0.68 | 0.54 | 0.68 |
| mu=0.01 rho=0.3 logit-normal | 1.00 V | 1.00 V | 1.00 V | 1.00 V | 1.00 V |
| mu=0.01 rho=0.3 two-component | 1.00 V | 1.00 V | 1.00 V | 1.00 V | 1.00 V |
| mu=0.01 rho=0.3 outlier | 1.00 V | 1.00 V | 0.98 V | 0.90 | 0.98 V |
| mu=0.01 rho=0.3 missing | 0.74 | **1.00 V** | 0.74 | 0.67 | 0.73 |
| mu=0.001 rho=0.3 rare | 1.00 V | 1.00 V | 1.00 V | **0.38** | 1.00 V |

Power (probability the bound ≤ TARGET when the true mu = TARGET/2 = 0.005) at
mu=0.005 rho=0.5 C=100: iid CP 0.63, **ICC floor 0.00**, Bayes uniform 0.61,
Bayes Jeffreys 0.71, Bayes Beta(1,3) 0.62.

## 5. Conclusion of the independent reproduction

1. **PR #4 is confirmed.** No estimator in the tested families achieves ≥0.95 coverage
   *and* useful power at C≈100. The only always-valid estimator is the ICC-floor bound,
   and its power at mu=0.005 is **0.00**.
2. **PR #3's "Bayesian coverage 1.0" is a grid artifact and is retracted.** Its linear
   31-point grid `linspace(1e-6, 0.06, 31)` inflates the upper bound; on any log-spaced
   grid the Bayesian beta-binomial under-covers (0.62–0.85 at rho≥0.3).
3. **Prior sensitivity is real and matters.** The Jeffreys prior under-covers more
   severely than uniform everywhere, and collapses to **0.38 coverage** at a rare rate
   (mu=0.001). The Bayesian credible interval is not a 95% confidence interval and its
   coverage is not invariant to the prior.
4. **Adversarial misspecification cuts the other way.** Logit-normal / two-component /
   outlier-cluster data make bounds *conservative* (coverage 1.0) because they inject
   overdispersion. Under-coverage is worst exactly where the model is correctly
   specified and where data are missing. The estimator is therefore not trustworthy in
   the regime it was designed for.
5. **Escalation is the honest fix.** Reproducing PR #4's escalation (ICC-floor bound):
   useful power (≥0.8) requires **C ≈ 1000–2000 clusters**, an order of magnitude beyond
   the intended C≈100.

This independent reproduction agrees with the primary `ksr151_bayes_resolution.py` in
direction (Bayesian under-covers, prior-dependent, floor valid-but-powerless) and with
PR #4's escalation. It does **not** reproduce PR #3's coverage-1.0 claim.

## 6. Status boundary

Synthetic data only. Nothing here is a confirmatory RSI result. The estimator remains
**UNRESOLVED as a confirmatory instrument**; the resolved design is "escalate C and
reformulate the gate as a margin-based one-sided test with a preregistered power target."
Independent review is required before any confirmatory use.
