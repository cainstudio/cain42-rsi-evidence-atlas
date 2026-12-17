# KSR-146 — R7 independent review package

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## What a reviewer needs to reproduce R7

1. **Code**: `KSR146_R7_SIMULATION_ENGINE/r7_engine.py` (stdlib + numpy + scipy only).
2. **Run**: `python3 -I r7_engine.py` → writes `r7_results.json` and prints the comparison table.
3. **Seed**: 20261217 (frozen). Re-running yields identical numbers.
4. **Claim to check**: the deff-CP with point ICC under-covers (<0.95) at ρ≥0.3; the deff-CP with
   conservative ICC (+0.2 margin) reaches ≥0.95 coverage at all tested points.

## Questions for the independent reviewer (open)

1. Is the `+0.2 ICC margin, capped 0.9` an acceptable calibration, or an ad-hoc tuning that will fail on
   a different DGP? (It should be re-calibrated on the realized DGP.)
2. Is the ANOVA ICC estimator's downward bias the correct diagnosis of R6's failure?
3. Should the gate use a fully Bayesian beta-binomial with a weakly-informative prior instead of a
   point-deff bound?
4. Does the over-coverage (2–3× width) make the gate too weak to serve its purpose?
5. Is the "coverage at μ=0.01" criterion the right one, or should the requirement be restated as a
   hypothesis test (H0: rate ≥1%) with controlled type-I error?

## Status

The method is **empirically calibrated and reproduced internally**; it has **not** been independently
reviewed. Independent review of D5/R7 remains **PENDING** and is required before the preregistration can
be frozen.
