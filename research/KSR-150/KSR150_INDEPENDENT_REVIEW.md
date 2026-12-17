# KSR-150 — independent review package

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This document is written so a statistician outside FIRME AI can challenge the work. It states the
assumptions, the unresolved objections, and what evidence would be required to approve an estimator.

## What to reproduce

```bash
python3 -I ksr150_benchmark.py     # -> ksr150_results.json
python3 -I ksr150_escalation.py    # -> ksr150_escalation.json
```

Both are stdlib + numpy + scipy only, seed 20261217, and are bit-reproducible.

## Key claims to check

1. No candidate estimator has both coverage ≥ 0.95 (MC lower bound ≥ 0.92) and power ≥ 0.10 at C=100.
2. The floor-0.5 bound is valid (coverage ≥ 0.95) but zero-power at C=100.
3. Power of the valid bound reaches ≥ 0.8 only at C ≈ 1000–2000.

## Assumptions (stated for challenge)

- The DGP is a Beta-binomial mixture; real clustered binary data may differ (the four adversarial DGPs
  stress this and the floor remains valid on all of them).
- Cluster sizes are independent of cluster rates.
- The estimand is the weighted population rate; an unweighted/cluster-median estimand would change the
  answer.

## Unresolved objections (honest)

1. **The "+0.2 margin" was never a principled quantity** — it is a calibration artifact. This package
   does not rehabilitate it; it is retired as a failed baseline.
2. **The floor 0.5 is arbitrary** — it is valid only because 0.5 exceeds the tested ρ; a principled
   alternative is a *conservative upper confidence bound* on ρ (candidate A), which failed at rare
   failures, or a shrinkage ICC estimator (not yet implemented here).
3. **Bayesian matching prior** for the overdispersed binomial is an open problem; the simple Beta priors
   tested do not match. A full reference-prior derivation is left as future work.
4. **Profile-LR inversion** is non-monotone; a correct implementation would need a boundary-aware
   profile or a signed root LR, which is future work.

## What would approve an estimator (preregistration-ready)

1. A method whose MC lower bound on coverage is ≥ 0.92 across the *validation + adversarial* grid.
2. A documented power curve (not a single point) over C, so the design can pick C to meet a power target.
3. Two independent implementations agreeing on every reported number.
4. Independent statistical review of the estimator and of the chosen C.
5. A preregistered acceptance rule (this document's Criteria 1–4) fixed before the confirmatory run.

## Status

**No estimator is approved.** The reliability gate remains without a validated, powered estimator at the
intended cluster count. Independent review is REQUIRED and PENDING.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
