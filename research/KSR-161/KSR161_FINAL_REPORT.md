# CAIN-42 — RSI evidence expansion: final report (KSR-151..155)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

Date: 2026-12-18. Repository: `cainstudio/cain42-rsi-evidence-atlas` (`main`,
commits `f6dae48`, `1e8ae97`). All results synthetic, seeded `20261217`, deterministic.

## 1. What genuinely new RSI evidence did CAIN-42 produce?

Five executable experiments, each with controls and a clean-room verifier where noted:

- **KSR-151** — resolved the KSR-150 estimator conflict by independent computation:
  PR #3's "Bayesian valid" is **retracted**; no estimator is valid *and* powered at
  C≈100 (escalation to C≈1000–2000 required).
- **KSR-152** — first-order self-improvement benchmark: adaptive change beats baseline
  (+0.054, z≈1.9) but is smaller than a 2× search budget.
- **KSR-153** — invention engine: rediscovers a composite primitive, held-out solve
  0.625→1.000 at ~11× less compute than brute force (human-placed composite).
- **KSR-154** — second-order experiment (7 arms): self-modified improver **==**
  original-with-equivalent-edits **==** best-static (0.4083); shuffled exceeds them.
- **KSR-155** — multi-generation G0–G4: recursive improver improves its solver
  (+0.0709) but **== one-shot** at equal total data.

## 2. Did the improver itself become measurably better?

**No.** In KSR-154 the self-modified improver produced the *same* solver as the original
improver handed the same config (0.4083 vs 0.4083). In KSR-155 the recursive improver's
gain was fully explained by accumulated data (G4 == one-shot). No improver-level metric
improved.

## 3. Was the improvement caused by self-modification?

**No.** KSR-154's mandatory control — the original improver with equivalent edits — matched
the self-modified improver exactly. The self-modification *process* contributed nothing.

## 4. Did second-order improvement occur?

**No.** Consistent across KSR-154 (NOT SUPPORTED), KSR-143R (+0.0433 below the 0.05 bar),
and KSR-155 (inheritance == one-shot). SECOND-ORDER RSI remains NOT ESTABLISHED.

## 5. Did multi-generation compounding occur?

**No.** KSR-155: recursive G4 == one-shot (+0.0000) at equal total compute, with a
non-monotonic trajectory (0.43 → 0.47 → 0.51 → 0.49 → 0.50). Inheritance sums data; it does
not compound.

## 6. Did the gains transfer to new task families?

**Not tested.** KSR-156 remains design-stage. This is the largest open experimental gap.

## 7. Did the results survive independent verification?

**Internally reproduced, not externally.** `ksr155_cleanroom_verify.py` is a separately
written implementation (different code path) that reproduces the KSR-155 numbers exactly.
This is *internal* independent-implementation verification. **Independent scientific
replication by an outside researcher remains 0** and is not claimed.

## 8. What remains scientifically unproven?

- Second-order RSI (improver improves improvers) — not supported by any run.
- Multi-generation compounding — not supported.
- Cross-family transfer — untested.
- Improver-level efficiency — untested.
- Any result outside narrow synthetic task families.

## 9. What is the next highest-value experiment?

**KSR-156 cross-family transfer** — test whether the KSR-153/152 improvements survive
genuinely new task families (not new seeds of the same family). This is the only estimand
that has never been tested and that could rescue a bounded positive claim. Second priority:
an improver-level efficiency metric (improvements per unit compute), which none of
KSR-152..155 currently measures.

## Status

The evidence supports **bounded first-order improvement** (solvers improve) and does **not**
support improver improvement, self-caused improvement, second-order RSI, or compounding.
The honest status labels are unchanged. The value of this batch is that the second-order
and compounding hypotheses now have *falsifying experiments*, not just absent experiments.
