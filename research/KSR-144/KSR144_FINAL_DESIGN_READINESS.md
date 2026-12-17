# KSR-144 — final design readiness (DESIGN STAGE — stop at the authorization boundary)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Final report of the synthetic-validation phase. Nothing has been preregistered, launched, or published.
No sealed data has been accessed. All simulated results are labeled SYNTHETIC.

## 1. Did the original power calculations survive validation?

Yes, as *conservative*. The normal-approximation sample sizes over-estimate the exact noncentral-t
requirements (e.g. second-order 21 vs exact 12; transfer 11 vs 8 at SD 0.08). The chosen 20/30 seeds are
therefore over-, not under-provisioned. No upward revision required (R4).

## 2. Must any sample sizes change?

- **Reliability negatives:** the i.i.d. 299 is insufficient once errors are clustered (7× false-acceptance
  inflation at ICC 0.3). Negative population → ≈ 1 000 with a cluster-robust bound and design effect ≥ 1.5
  (R3).
- **Reliability positives:** 34 → **≥ 200** per target (R2). 34 cannot certify the 90% recall floor.
- **Transfer / second-order / compounding:** unchanged (20 / 30 / 8 gens × ≥16 lineages).

## 3. Are the reliability gates statistically defensible?

Yes, after the two revisions. The FP gate is type-I correct and, with the cluster-robust bound, controls
false-acceptance under dependence. The sensitivity gate now uses a lower-bound clause that a
reject-everything detector cannot satisfy.

## 4. Does the transfer design have adequate power?

Yes. 20 seeds gives ≥ 99.99% power at the 10% SESOI across assumed SDs and ≥ 99% after Holm; the 2pp
non-inferiority margin is ~100% powered.

## 5. Can second-order be distinguished from compute-only improvement?

Yes. The compute-only contrast (SELF_MOD − COMPUTE_MATCHED) is null at the type-I rate when the gain is
pure compute, and the memory-only / random-edit / shuffled-edit controls separate procedure change from
memory accumulation and spurious edits.

## 6. Does the compounding definition survive adversarial simulation?

Yes. The curvature-based definition rejects constant improvement, plateaus, regression, and
compute-accumulation at ≤ 2.5% false-declaration and detects accelerating improvement at ~100% power
(S4). The definition was corrected (R1) to test the slope of per-generation *gains*, not the gap.

## 7. Eight human-approval recommendations

See `KSR144_EIGHT_DECISIONS.md`. In one line: adopt D1 (2pp margin), D2 (90%/80% recall, ≥200 positives),
D3 (nine-component genome + immutable-gate proof), D4 (curvature slope 0.01/gen, g=8, L≥16), D5 (design
effect ≥1.5 with pilot escalation), D6 (staged plan), D7 (SD-based 20→40 escalation), D8 (pointer-only
KSR-90 archive). **D2 and D4 incorporate the substantive simulation-forced corrections.**

## 8. Updated resource requirements

The heavy stage is comparable to KSR-92 (≈ 0.9× lineage-gens), inflated ×1–10 by the self-modification
meta-loop budget, which must be fixed in the preregistration. Feasible on the current host only with a
modest meta-loop budget. Full detail: `KSR144_RESOURCE_BUDGET.md`.

## 9. Remaining scientific and engineering risks

- **Edit-grammar expressiveness** (D3): if too restrictive, a second-order null is INCONCLUSIVE, not FAIL.
- **Hidden cross-domain dependencies** invisible in code (handled by independence audit + domain demotion).
- **Meta-loop compute** (the dominant cost lever, unresolved until the budget is fixed).
- **Unknown shared-host contention** with other CAIN work (SELFMOD-1/ITI-1 and any concurrent runs).

## 10. Blocking gates (unchanged)

SELFMOD-1 scoring is a separate pending gate; ITI-1 is incomplete. Both must resolve and their results be
incorporated before the KSR-144 preregistration is finalized. No experiment launches before a further,
explicit authorization.

## 11. Final recommendation

**DESIGN READY FOR HUMAN REVIEW.**

The statistical design has been stress-tested against chance, noise, compute advantages, and artifacts,
and — after two forced corrections (recall sample size; compounding definition) and two confirmatory
findings (conservative power; dependence inflation) — it is capable of producing results that could
genuinely falsify the RSI hypothesis. It is **not** yet ready to preregister: the eight decisions require
human approval, SELFMOD-1 and ITI-1 must resolve, and the design must be reviewed by a human before the
preregistration is frozen.
