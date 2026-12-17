# KSR-144 — design revision record (17 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. Dated record of corrections made during the Phase-1 forensic audit and Phases 2–5
simulations. Original design documents are preserved unchanged; this file records the deltas.

## R1 — Compounding definition was ambiguous (CORRECTED)

`KSR144_COMPOUNDING_DEFINITION.md` condition 5 read "the slope of the per-generation gain
(SELF_MOD − FROZEN) ... is positive". That phrasing conflates two distinct quantities:

- (a) the slope of the **gap** `SELF_MOD_g − FROZEN_g` across generations — a **constant linear
  improvement** (each generation adds the same fixed benefit) also produces a positive gap-slope;
- (b) the slope of the **per-generation gains** `gain_g = gap_g − gap_{g−1}` — positive only when the
  improvement itself accelerates.

Simulation S4 shows the design must use (b): under (b), "constant" improvement is declared compounding
only ~2.2% of the time (correctly rejected), while "accelerating" is declared 100% of the time. Under
(a) a constant improvement would be misclassified as compounding.

**Correction:** compounding requires a statistically significant **positive slope of the per-generation
gains** (curvature in the gap), implemented as a t-test on the lineage-averaged gain-slope (see
`KSR144_COMPOUNDING_STRESS_TEST.md`). A plateau/constant/diminishing profile is explicitly NOT
compounding.

## R2 — Sensitivity sample size was insufficient (CORRECTED)

`KSR144_RELIABILITY_PROTOCOL.md` and `POWER_ANALYSIS.md` proposed "recall ≥ 90% on ≥34 planted
positives". Simulation S1 shows 34 positives cannot certify that floor: even a perfect 34/34 has a
one-sided 95% lower confidence bound of **0.897** (< 0.90). To certify recall with any confidence the
positive sample must be far larger.

**Correction:** sensitivity gate = recall **point estimate ≥ 90% AND one-sided 95% lower bound ≥ 80%**,
evaluated on **≥ 200 planted positives per target** (≥ 400 total). At 200 positives, an observed 180/200
(90%) yields a lower bound ≈ 0.85, comfortably ≥ 0.80, while reject-everything (0%) is rejected.

## R3 — Dependence inflates false-acceptance (quantified, design effect confirmed)

Simulation S1 (dependence) shows the i.i.d. Clopper–Pearson bound is anti-conservative under clustered
errors: a detector with true FP rate exactly 1% passes the gate 2.4% of the time when i.i.d. but **17.6%**
when errors are clustered (intra-class correlation 0.3). The reliability sample size therefore cannot be
the i.i.d. value.

**Correction:** the gate uses a **lineage-clustered** bound (beta-binomial / cluster bootstrap), and the
negative population is sized with a design effect ≥ 1.5 (→ ≈ 1 000 stratified negatives), not the i.i.d.
299.

## R4 — Power calculations were conservative (no under-powering found)

Re-verification (S5) of `power_analysis.py` against exact noncentral-t sample sizes shows the original
normal approximation *over-estimates* n (e.g. second-order 21 vs exact 12; transfer 11 vs 8 at
sd=0.08). The chosen sample sizes (20 seeds transfer, 30 seeds second-order) are therefore **over-**
rather than under-provisioned. No upward revision is required.

## R5 — Non-inferiority margin power (validated)

The 2-point accuracy non-inferiority margin has power ≈ 1.0 at 20 seeds for accuracy SD up to 0.03.
Validated; no change.

## R6 — Cluster-robust reliability estimator needs calibration (NEW, preregistration-draft phase)

The consistency review (17 Dec) verified the exact reliability method under clustering. The i.i.d.
Clopper–Pearson bound is anti-conservative under clustered errors (coverage 0.81 at true FP 1%, ICC 0.3).
The percentile cluster bootstrap is near-calibrated but slightly anti-conservative at low rates (coverage
0.92 at true FP 0.5%, ICC 0.2). Neither is sufficient as the sole gate.

**Correction:** the gate uses a **design-effect-adjusted Clopper–Pearson bound** (estimate the design
effect from the clustered negatives, use `n_eff = n / deff`, then the exact binomial bound), and the
exact estimator is **finalized by a methods-validation simulation** (calibrating coverage ≥ 0.95) that is
itself recorded before freeze. The i.i.d. bound is retained only as a reference lower limit, never as the
gate. (See `KSR144_PREREGISTRATION_AUDIT.md` §2.)

## R7 — deff-CP estimator disproven; two-part calibrated gate (NEW, KSR-145 phase)

KSR-145's methods calibration (`r6_methods.py`) disproved the R6 proposal: the design-effect-adjusted
Clopper–Pearson does **not** reach 0.95 coverage under high ICC (best 0.919 at 500 clusters; boundary
false-acceptance 0.124 at ρ=0.3; i.i.d. coverage 0.75). No simple closed-form estimator achieves nominal
coverage in the rare-failure + high-ICC regime.

**Revision:** the reliability gate becomes a **two-part calibrated gate** — (1) deff-CP (reported) AND
(2) a conservative cluster-permutation-inverted safeguard; the gate passes only if both ≤ 1%; the exact
estimator is finalized by a methods-calibration run at the *realized* DGP before scoring, with an
escalation (more clusters / stratification) if coverage < 0.95. This accepts lower gate power in exchange
for validity.

## R8 — SELFMOD-1 scored: NOT ESTABLISHED (KSR-145 phase)

Independent re-scoring (`scorer.py`, stdlib) reproduces SELFMOD-1: SELF_MOD 0.1667 vs FROZEN 0.1417
(+0.025, lower 95% −0.069, p=0.44); all five causality contrasts fail; HAND 0.2 beats SELF_MOD; the
machinery curve plateaus (2→5→6→6). Structural self-modification is not shown causal. A scorer path bug
(Outcome B reads the wrong meta key) was identified and the data recovered. This negative/null result is
preserved.

## R9 — ITI-1 blocked; control-arm fixes (KSR-145 phase)

ITI-1 is confirmed incomplete and blocked (sealed held-out, future drand seeds, unfrozen plan). Control-arm
audit found two parity gaps for KSR-144: RANDOM_EDIT/SHUFFLED meta cost must be folded into a single
reported total, and BEST_STATIC must be budget-matched or relabeled a non-compute-equivalent diagnostic.

## R10 — R7 estimator resolution (KSR-146 phase)

KSR-146's R7 engine (`KSR146_R7_SIMULATION_ENGINE/r7_engine.py`) determined that the R7 two-part gate is
valid **only** with a conservative ICC: the point-ICC deff-CP under-covers (0.886–0.948 at the boundary),
but deff-CP with ICC +0.2 margin (capped 0.9) reaches coverage ≥0.968 at every tested point. The cluster
permutation/t safeguard alone under-covers and contributes nothing. Cost: over-coverage (mean upper bound
2–3× the true rate) and lower gate power, accepted. The +0.2 margin is an empirical calibration to be
re-fitted at the realized DGP; pending independent review.

## R11 — SELFMOD-1 scorer correction (KSR-146 phase)

The independent scorer's Outcome-B path bug (`meta.arms.SELF_MOD.meta.records` vs the runner's
`arms.SELF_MOD.records`) was corrected. Corrected Outcome B = 2→5→6→6 (rise, rise, plateau; PARTIAL).
Outcome A and the NOT ESTABLISHED verdict are unchanged. The correction is a transparent history, not a
reinterpretation.

## R12 — R7 +0.2 ICC margin does not generalize (KSR-147 phase)

KSR-147's generalization test (`r7_generalization.py`, held-out grid incl. ρ=0.5 and Beta-mixture
misspecification) shows the +0.2 ICC margin **overfits its calibration grid** (coverage falls to 0.921 at
ρ=0.5; min over grid 0.921). Only the **ICC floor 0.5** is robustly valid (min coverage 0.961). The
+0.2 margin is therefore **rejected**; the reliability gate must use the conservative ICC floor (or an
equivalently conservative estimator), accepting over-coverage/lower power, pending independent review.

## Net effect on the design

Sample sizes are retained (20 transfer, 30 second-order, 8 generations × 16 lineages compounding).
Substantive changes required before preregistration: (R1) compounding = curvature; (R2) sensitivity gate
≥200 positives with a lower-bound clause; (R6→R7→R10→R12) reliability gate uses a **conservative ICC
floor** (point ICC and the +0.2 margin both disproven), pending independent review; (R8) SELFMOD-1
dependency resolved as NOT ESTABLISHED; (R9) control-arm parity fixes; (R11) scorer Outcome-B correction.
R3/R4/R5 are confirmatory.
