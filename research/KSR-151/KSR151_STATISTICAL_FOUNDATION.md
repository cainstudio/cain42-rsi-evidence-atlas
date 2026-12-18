# KSR-151 — statistical foundation (reliability estimator resolution)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

Continuation of KSR-150. All numbers synthetic (seed `20261217`); nothing here is a confirmatory result.

## 1. Reconciliation outcome (Phase 0)

The KSR-150 Bayesian conflict is resolved (see `KSR151_KSR150_FORENSIC_RECONCILIATION.md`): the
well-specified Bayesian (marginalize over ρ, log-spaced μ grid) **under-covers** (0.65–0.80), so **no
estimator in the tested families is simultaneously valid and powered at C≈100**. This session's earlier
"Bayesian coverage 1.0" was a linear-grid artifact and is retracted.

## 2. Principled cluster-count escalation (the real fix)

The binding constraint is the number of informative clusters. Reproduced escalation (ICC-floor bound, from
PR #4's `ksr150_escalation.py` / `ksr150_escalation.json`):

| clusters C | power @ ρ=0.3 | power @ ρ=0.5 | coverage |
|---|---:|---:|---:|
| 100 | 0.000 | 0.000 | 1.00 |
| 200 | 0.084 | 0.122 | 1.00 |
| 500 | 0.448 | 0.436 | 0.99 |
| 1000 | 0.780 | 0.724 | 0.99 |
| 2000 | 0.980 | 0.936 | 0.99 |

Useful power (≥0.8) requires **C ≈ 1000–2000** for a 1% rare clustered rate — an order of magnitude beyond
the current design. Escalation rule (preregistered): run the ICC-floor bound; if the pre-specified power
target is not met, escalate C by a fixed factor (×2) and re-run, until the target or a hard cap (C=2000) is
reached; report the achieved C, power, and coverage at every step.

## 3. Minimum sample requirements

- To certify a false-identification rate ≤1% with 95% confidence under clustering at ρ≥0.3, C≈1000–2000
  clusters (or equivalent stratification that lowers the effective ICC).
- The i.i.d. floor of 299 negatives is irrelevant under clustering; the clustered requirement dominates.

## 4. Reformulated margin-based gate (recommended)

Replace the "one-sided 95% upper bound ≤ 1%" with an explicit one-sided test:
`H0: μ ≥ μ0 (e.g. 1.5%)` vs `H1: μ < μ0`, inverted from the ICC-floor bound, with a pre-specified power
target at μ=0.5% and an escalation rule. This makes the coverage-vs-power trade-off explicit and gives a
preregistered, satisfiable criterion instead of a bound that is either invalid or powerless.

## 5. Refusal conditions (mandatory)

The system must refuse to declare a confirmatory reliability result when: (a) the effective cluster count
is below the preregistered minimum for the target power; (b) no failures were observed (no signal to bound);
(c) the ICC estimate is degenerate or the bound is non-invertible; (d) the preregistered escalation cap is
reached without meeting the power target. Refusal is reported, never converted into a pass.

## 6. Cost of the designs

- C=1000–2000 negatives is ~10–20× the originally planned sample; on the current single host this is a
  data-generation cost, not a compute bottleneck (each negative is a cheap synthetic cluster). The real
  cost is engineering the escalation harness and the independent review.

## 7. Status

Statistical foundation established: the estimator is **unresolved as a point estimator but resolved as a
design** — escalate C and reformulate the gate as a margin-based test with a preregistered power target.
This is non-confirmatory; independent review is required before any confirmatory use.
