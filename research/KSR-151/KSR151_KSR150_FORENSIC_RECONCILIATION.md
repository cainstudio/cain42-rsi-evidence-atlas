# KSR-151 — Phase 0: KSR-150 evidence reconciliation (definitive)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

## 1. The two competing evidence packages

| | PR #3 (this session) | PR #4 (concurrent session) |
|---|---|---|
| branch | `ksr150-publication` | `ksr150` |
| head SHA | `4156da43c7a7df918b1f19c1a777e3af48a4bc1f` | `fc61fc0d18b47b64dd3c389f5c549c985c580900` |
| benchmark | `estimator_comparison.py` → `estimator_comparison.json` | `ksr150_benchmark.py` → `ksr150_results.json` |
| Bayesian prior | Uniform(0,1) μ, Uniform(0,1) ρ | Jeffreys μ, (no explicit ρ prior, profile) |
| μ grid | **linear** 31 pts 1e-6→0.06 | **log-spaced** 24 pts 1e-4→0.5 |
| ρ treatment | marginalize (logsumexp) | **profile (max)** |
| Bayesian coverage @ ρ=0.5 | **1.0** (reported) | **0.756** |
| conclusion | "Bayesian recommended (valid 5/6)" | "no estimator both valid and powered" |

## 2. The genuine conflict, and its root cause

The two Bayesian numbers (1.0 vs 0.756) are a **genuine conflict**, not a framing difference. The root
cause is a **grid-resolution bug in PR #3**, not a real difference in the estimator.

PR #3 used a *linear* μ grid (`linspace(1e-6, 0.06, 31)`), which is too coarse near μ=0. Its zero-failure
bound was **0.012**; a *log-spaced* grid (as in PR #4 and in this session's `independent_impl.py`) gives
**0.00185**. The coarse grid inflates the upper bound, producing **spurious over-coverage** (1.0). PR #4's
log grid is correct, and its Bayesian coverage (0.756 @ ρ=0.5) is the accurate number.

## 3. Re-run of the well-specified Bayesian (marginalize over ρ, log-spaced μ grid)

`ksr151_bayes_resolution.py` (frozen seed `20261217`), marginalizing over ρ with a Uniform(0,1) ρ prior:

| scenario | Uniform μ prior coverage | Jeffreys μ prior coverage |
|---|---|---|
| μ=0.01, ρ=0.3, C=100 | **0.717** | 0.650 |
| μ=0.01, ρ=0.5, C=100 | **0.717** | 0.667 |
| μ=0.02, ρ=0.5, C=100 | **0.800** | 0.750 |

The Bayesian beta-binomial **under-covers** (0.65–0.80) — it does **not** meet the ≥0.95 coverage
criterion. PR #4's conclusion is correct; PR #3's "Bayesian recommended" was a grid artifact.

## 4. Definitive reconciliation

1. **R6 (point ICC) and R7 (+0.2 margin) fail** — **agreed by both packages** (coverage <0.95 at high ICC).
2. **ICC floor 0.5 is valid but zero power** — **agreed by both** (interval ≈3× true rate).
3. **Bayesian beta-binomial**: PR #3's "coverage 1.0" is **retracted** (grid artifact); PR #4's "under-covers
   0.756" is **confirmed** (0.65–0.80 with the correct grid). The hierarchical model is the most
   principled but does **not** achieve valid coverage at C=100 either.
4. **Therefore**: no estimator in the tested families is simultaneously valid (≥0.95 coverage) and powered
   at C≈100. The binding constraint is the **number of informative clusters**. PR #4's escalation analysis
   shows useful power requires **C ≈ 1000–2000**.
5. **The three "conflicting" reports are now reconciled**: "no estimator valid+powered" (correct), "Bayesian
   valid 5/6" (grid artifact, retracted), "hierarchical is the only surviving architecture" (true in the
   sense of being most principled, false in the sense of achieving valid coverage at C=100).

## 5. Status of the estimator

**UNRESOLVED as a confirmatory instrument.** No valid-and-powered estimator exists at C=100. The honest
resolution is (a) escalate to C≥1000, or (b) reformulate the gate as an explicit one-sided test with a
pre-specified power target and margin. Neither is adopted; both require independent review. PR #3's
Bayesian claim is formally corrected here and superseded.

## 6. Preserved artifacts

All historical findings, both PRs, and both benchmark engines are preserved unchanged. This document is
an additive correction, not a rewrite.
