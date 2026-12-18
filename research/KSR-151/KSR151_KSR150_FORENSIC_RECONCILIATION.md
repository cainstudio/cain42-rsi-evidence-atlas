# KSR-151 — Phase 0: KSR-150 forensic reconciliation (definitive)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · EXTERNAL REPLICATION: 0 / NOT OBTAINED**

## 1. The two competing evidence packages

| | PR #3 | PR #4 |
|---|---|---|
| branch | `ksr150-publication` | `ksr150` |
| head SHA | `4156da43c7a7df918b1f19c1a777e3af48a4bc1f` | `fc61fc0d18b47b64dd3c389f5c549c985c580900` |
| commit date | 2026-12-17 22:47:18Z | 2026-12-17 22:50:15Z |
| benchmark | `estimator_comparison.py` → `estimator_comparison.json` | `ksr150_benchmark.py` → `ksr150_results.json` |
| Bayesian mu prior | Uniform(0,1) | Jeffreys |
| Bayesian rho treatment | marginalize (logsumexp) | profile (max) |
| mu grid | **linear** 31 pts 1e-6→0.06 | **log-spaced** 24 pts 1e-4→0.5 |
| Bayesian coverage @ rho=0.5 | **1.0** (reported) | **0.756** |
| conclusion | "Bayesian recommended (valid 5/6)" | "no estimator both valid and powered" |

Both PRs remain open and unmerged. Neither is closed, edited, or rewritten here; this
document is an additive, cross-checked correction.

## 2. The genuine conflict and its root cause

The two Bayesian numbers (1.0 vs 0.756) are a **genuine conflict**, not a framing
difference. The root cause is a **grid-resolution defect in PR #3**, not a real
difference in the underlying estimator.

PR #3 used a *linear* mu grid (`linspace(1e-6, 0.06, 31)`). This grid is too coarse near
mu=0 (spacing ≈ 0.002) and is hard-capped at 0.06. It inflates the upper bound: PR #3's
zero-failure bound was **0.012**, whereas a log-spaced grid (as in PR #4 and the
`ksr151` resolution) gives **≈0.00185**. The coarse grid produces **spurious
over-coverage (1.0)**. PR #4's log grid is the numerically correct construction, and its
Bayesian coverage (0.756 @ rho=0.5) is the accurate number.

## 3. Re-run of the well-specified Bayesian (marginalize over rho, log-spaced mu grid)

`ksr151_bayes_resolution.py` (frozen seed `20261217`), marginalizing over rho with a
Uniform(0,1) rho prior. Two mu priors:

| scenario | Uniform mu prior | Jeffreys mu prior |
|---|---|---|
| mu=0.01, rho=0.1, C=100 | 0.925 | 0.905 |
| mu=0.01, rho=0.3, C=100 | 0.870 | 0.765 |
| mu=0.01, rho=0.5, C=100 | 0.780 | 0.680 |
| mu=0.02, rho=0.5, C=100 | 0.805 | 0.725 |
| mu=0.005, rho=0.5, C=100 | 0.720 | 0.570 |

> **Provenance note (OQ-8).** A prior revision of this document quoted uniform-prior
> coverage 0.717 / 0.717 / 0.800 for the rho=0.3, rho=0.5, mu=0.02 rows; that table did
> not match the committed script's output (0.870 / 0.780 / 0.805). The table above is
> regenerated directly from `ksr151_bayes_resolution.py` at `986fc4c`. The direction is
> identical in both (all under-cover); only the specific numbers were stale. This
> discrepancy is recorded as an open provenance question, not silently rewritten.

The Bayesian beta-binomial **under-covers** (0.57–0.93). It does **not** meet the ≥0.95
coverage criterion. PR #4's conclusion is correct; PR #3's "Bayesian recommended" is a
grid artifact and is **retracted**.

## 4. Independent adversarial-battery verification (third implementation)

`ksr151_independent_impl.py` is a separately written engine (different grid, different
rho quadrature, different code structure; see `KSR151_INDEPENDENT_REPRODUCTION.md`).
120 MC trials, seed `20261217`. Coverage of the one-sided 95% upper bound:

| scenario | iid CP | ICC floor | Bayes unif | Bayes Jeffreys | Bayes Beta(1,3) |
|---|---|---|---|---|---|
| mu=0.01 rho=0.1 C=100 | 0.89 | **1.00** | 0.85 | 0.80 | 0.85 |
| mu=0.01 rho=0.3 C=100 | 0.75 | **1.00** | 0.78 | 0.70 | 0.78 |
| mu=0.01 rho=0.5 C=100 | 0.77 | **1.00** | 0.82 | 0.70 | 0.82 |
| mu=0.005 rho=0.5 C=100 | 0.64 | **1.00** | 0.62 | 0.48 | 0.59 |
| mu=0.02 rho=0.5 C=100 | 0.70 | **0.99** | 0.78 | 0.71 | 0.77 |
| mu=0.01 rho=0.3 skew | 0.66 | **1.00** | 0.72 | 0.61 | 0.72 |
| mu=0.01 rho=0.3 C=50 small | 0.76 | **1.00** | 0.68 | 0.54 | 0.68 |
| mu=0.01 rho=0.3 logit-normal | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mu=0.01 rho=0.3 two-component | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mu=0.01 rho=0.3 outlier | 1.00 | 1.00 | 0.98 | 0.90 | 0.98 |
| mu=0.01 rho=0.3 missing | 0.74 | **1.00** | 0.74 | 0.67 | 0.73 |
| mu=0.001 rho=0.3 rare | 1.00 | 1.00 | 1.00 | **0.38** | 1.00 |

Three additional findings beyond the primary resolution:

1. **Prior sensitivity is material.** The Jeffreys prior under-covers more than uniform
   everywhere and collapses to **0.38** at a rare rate (mu=0.001). The credible interval
   is not a confidence interval; coverage is prior-dependent.
2. **Misspecification is asymmetric.** Overdispersed DGPs (logit-normal, two-component,
   outlier) inflate every bound to coverage 1.0; missing data and correctly-specified
   beta-binomial data expose the under-coverage. A robustness test that only probes
   overdispersed scenarios can certify an estimator that fails on its own model.
3. **Power of the only valid bound is zero.** ICC floor power at mu=0.005 is 0.00.

## 5. Definitive reconciliation

1. **R6 (point ICC) and R7 (+0.2 margin) fail** — agreed by both packages (coverage
   <0.95 at high ICC).
2. **ICC floor 0.5 is valid but zero power** — agreed by both (interval ≈ 3× true rate).
3. **Bayesian beta-binomial**: PR #3's "coverage 1.0" is **retracted** (linear-grid
   artifact); PR #4's "under-covers 0.756" is **confirmed** and sharpened to 0.57–0.85
   across priors and scenarios. The hierarchical model is the most principled but does
   **not** achieve valid coverage at C=100.
4. **Therefore**: no estimator in the tested families is simultaneously valid (≥0.95
   coverage) and powered at C≈100. The binding constraint is the number of informative
   clusters. Useful power requires **C ≈ 1000–2000**.
5. The three "conflicting" reports are reconciled: "no estimator valid+powered"
   (correct); "Bayesian valid 5/6" (grid artifact, retracted); "hierarchical is the only
   surviving architecture" (true as *most principled*, false as *valid at C=100*).

## 6. Status of the estimator

**UNRESOLVED as a confirmatory instrument.** No valid-and-powered estimator exists at
C=100. The honest resolution is (a) escalate to C≥1000, or (b) reformulate the gate as an
explicit one-sided margin-based test with a pre-specified power target and an escalation
rule. Neither is adopted; both require independent review. PR #3's Bayesian claim is
formally corrected here and superseded.

## 7. Preserved artifacts

All historical findings, both PRs, both benchmark engines, and the primary resolution
script are preserved unchanged. This document and `KSR151_INDEPENDENT_REPRODUCTION.md`
are additive corrections and independent confirmations, not rewrites.

## 8. Deliverable cross-reference

- `KSR151_KSR150_FORENSIC_RECONCILIATION.md` — this file.
- `KSR151_ESTIMATOR_COMPARISON.csv` — machine-readable coverage/power table.
- `KSR151_SCENARIO_RESULTS.json` — raw MC results (independent engine).
- `KSR151_INDEPENDENT_REPRODUCTION.md` — third-implementation verification.
- `KSR151_OPEN_QUESTIONS.md` — unresolved methodological blockers.
- `ksr151_independent_impl.py` — independent verification engine.
- `ksr151_bayes_resolution.py` — primary resolution engine.
- `SHA256SUMS.txt` — manifest of all artifacts.
