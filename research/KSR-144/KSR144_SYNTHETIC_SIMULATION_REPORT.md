# KSR-144 — synthetic simulation report (DESIGN STAGE — SYNTHETIC DATA ONLY)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

> Every number here is **SYNTHETIC** — produced by `simulations.py` on simulated data with a fixed seed
> (`20261217`). None is a CAIN experimental finding. Reproduction: `python3 -I simulations.py`
> (stdlib + numpy + scipy); the raw summary is written to `simulations_summary.json`.

## Purpose

Determine whether the KSR-144 design can distinguish genuine reliability / transfer / second-order /
compounding from chance, noise, compute advantages, and artifacts. This is the "can the design falsify
itself" check that must precede any preregistration.

## Method summary

- **S1 (reliability):** exact binomial gate. For each true FP rate and sample size, the gate is "the
  one-sided 95% Clopper–Pearson upper bound on the observed FP rate is ≤ 1%". The pass probability is
  `P(Binom(n, tfp) ≤ k_max(n))` exactly; dependence is a beta-binomial with cluster ICC ρ. Recall
  floors are evaluated via Clopper–Pearson CIs.
- **S2 (transfer):** noncentral-t power of a one-sided paired test at SESOI 0.10, across SDs and n, with
  Holm (α/10) and an accuracy non-inferiority margin of 2pp.
- **S3 (second-order):** noncentral-t power at SESOI 0.02, n=30, plus a compute-only confound contrast.
- **S4 (compounding):** Monte Carlo (2 000 trials × 16 lineages × 8 generations) of the curvature test
  (t-test on the lineage-averaged slope of per-generation gains) across six improvement profiles.
- **S5 (re-verify):** the original `power_analysis.py` sample sizes recomputed with exact noncentral t.

## Headline results

1. **Reliability gate is statistically defensible** (type-I correct): a detector whose true rate is
   exactly 1% passes ~5% of the time (the nominal α); at 1.5% the pass rate falls to ~1% (n=299) and
   ~0.1% at n≥628; at 2% it is ~0. The gate is **not** defensible under the i.i.d. assumption once
   errors are clustered — see the stress test (R3).
2. **34 positives cannot certify the 90% recall floor** (34/34 → lower 95% bound 0.897). See R2.
3. **Transfer: 20 seeds is adequate** for the 10% SESOI (power ≥ 0.999 at SD 0.08, ≥ 0.99 after Holm).
4. **Second-order: 30 seeds is adequate** (power 0.999 at SESOI 0.02; 0.98 after Holm).
5. **Compounding (curvature) test correctly rejects constant improvement** (2.2% false-declaration) and
   detects accelerating improvement at 100% power.
6. **Original power numbers were conservative** (normal approx over-estimates n vs exact noncentral t).

Detailed numbers, assumptions, and confidence statements are in the four stress-test documents. The
design revisions triggered by these simulations are in `DESIGN_REVISION.md`.

## What the simulations do NOT establish

They validate the *statistical design*, not the science. They say nothing about whether CAIN actually
can transfer structure or improve its own discovery procedure — that is the experiment's job. No
simulation result is a claim about CAIN's behavior.
