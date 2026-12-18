# KSR-151 — Open questions and unresolved methodological issues

**Status: non-confirmatory. These are blockers on any claim that the measurement
foundation is settled. None may be silently closed.**

## OQ-1. Why does the Bayesian beta-binomial under-cover, exactly?

The empirical result (coverage 0.62–0.85, prior-dependent, worst at high ICC and rare
rates) is robust across three implementations, but the *analytic* explanation is not yet
derived. Candidates to be checked formally:

- Finite-C bias of the marginal posterior from the beta-binomial likelihood (the
  likelihood is only weakly informative about mu at small C / high ICC).
- The credible-interval-as-confidence-interval mismatch: 95% posterior coverage is not
  95% frequentist coverage without Bernstein-von Mises conditions, which fail at C≈100.
- Grid/quadrature error in the rho marginalization near rho→0 (the likelihood is
  singular as rho→0 for constant p).

This is open because a defensible *fix* (rather than an ad hoc adjustment) requires the
mechanism, not just the simulation.

## OQ-2. Is a valid *and* powered estimator possible at C≈100 at all?

PR #4's escalation suggests C≈1000–2000 is required. But this only covers the
ICC-floor family. Open: is there a fundamentally different estimator (e.g. a
variance-stabilizing transform, a hybrid empirical-Bayes with a data-adaptive rho prior,
or a permutation test) that is valid and powered at C≈100? Not established either way.

## OQ-3. The rare-event regime is unsolved.

At mu=0.001 the Jeffreys prior collapses to 0.38 coverage while the uniform prior is
valid. This is a prior-sensitivity cliff, not a smooth degradation. The reliability
measurement foundation does not yet specify which prior is *justified* (rather than
merely *valid in simulation*) for rare failure events. No principled prior-selection
criterion is frozen.

## OQ-4. Adversarial misspecification is asymmetric.

Overdispersed misspecifications (logit-normal, two-component, outlier) make bounds
conservative, hiding under-coverage; missing data and correctly-specified beta-binomial
data expose it. A robustness guarantee stated only over *adversarial* scenarios could
therefore pass while the estimator fails on its own model. The scenario battery used to
certify an estimator must be balanced across both directions, and this balance is not
yet formalized.

## OQ-5. Cluster-count vs. stratification trade-off.

The escalation fix (C≈1000–2000) assumes clusters are exchangeable. If a cheaper
stratification can lower the effective ICC (e.g. block by task family), the required C
may drop substantially. This is a design question, not yet investigated.

## OQ-6. Monte Carlo uncertainty of the *certification itself*.

Coverage is estimated by Monte Carlo; the acceptance test "lower MC bound ≥ 0.95" has
its own uncertainty (a 120-trial MC has ±0.04). A single-pass certification at the
boundary is not a reliable gate. A pre-registered sequential/group-sequential MC rule is
needed but not yet specified.

## OQ-7. What is the target parameter, precisely?

"Reliability rate mu" is under-specified: is it the marginal rate E[p_i], the
cluster-weighted rate, or the rate of a *new* cluster drawn from the same population?
These differ under unequal cluster sizes, and the estimators target them inconsistently.
The measurement foundation must pin down the estimand before any estimator can be
declared valid.

## OQ-8. Discrepancy between the primary resolution doc and its script.

The primary `KSR151_KSR150_FORENSIC_RECONCILIATION.md` §3 quotes Bayesian uniform
coverage 0.717 / 0.717 / 0.800 for (0.01,0.3), (0.01,0.5), (0.02,0.5). Running the
accompanying `ksr151_bayes_resolution.py` yields 0.87 / 0.78 / 0.805. Direction agrees
(all under-cover) but the numeric provenance of the doc's table is not traced. This must
be reconciled (regenerate the table from the script, or record the exact script/seed that
produced the doc's numbers) before the doc is treated as authoritative.

## OQ-9. Generalization beyond synthetic beta-binomial data.

All conclusions are synthetic. No real clustered-reliability dataset has been used. The
extent to which synthetic coverage transfers to real clustering (where the ICC is
unknown, possibly non-stationary, and clusters are heterogeneous) is unknown and must be
flagged as an unvalidated assumption in any downstream claim.

## OQ-10. Who decides the prior, and when?

Prior choice is a modeling decision with material consequences for coverage. Under the
governance principle (AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES), prior selection
must be a *preregistered* decision, not a free parameter tuned post hoc. No such
preregistration exists yet.

## Disposition

None of these questions is cosmetic. Until OQ-7 (estimand) and OQ-6 (MC gate) are
resolved, no estimator can be certified for confirmatory use. The correct public state of
the measurement foundation is:

**STATISTICAL MEASUREMENT FOUNDATION: IN PROGRESS — ESTIMATOR UNRESOLVED FOR
CONFIRMATORY USE; DESIGN RESOLVED (escalate C, margin-based gate).**
