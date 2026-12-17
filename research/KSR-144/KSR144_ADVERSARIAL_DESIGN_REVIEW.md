# KSR-144 — adversarial design review (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

An attempt to break the design before it is allowed to run. Each failure mode is mapped to the design
control that must reject it, and where feasible a synthetic counterexample was exercised in
`simulations.py`.

## 1. False discoveries caused by mathematical equivalence

An overly permissive symmetry group makes independent draws coincide, manufacturing "shared operators"
(KSR-92's own finding under G3). **Control:** identity is reported *relative to the chance orbit-collision
rate of independent draws under the same group, not absolutely.* A group so large that chance ≈ 1 is
declared non-evidencing. (Exercised in KSR-92; retained verbatim in KSR-144.)

## 2. Accidental task leakage / shared hidden implementations

Development and held-out domains sharing a generator make "transfer" a leak, not generalization.
**Control:** the four domain generators are independent (different carrier/arity/algebraic object); any
material shared dependency demotes the domain to diagnostic. Held-out generation and access live outside
the discovery system; hashes are committed before the procedure freezes.

## 3. Post-hoc selection of successful domains

Picking the domain that transferred after seeing results. **Control:** transfer is tested in *all
directions* (4×4 matrix); the primary is the mean over all off-diagonal positive-target directions; no
direction may be promoted post hoc. A pooled success that hides a domain failure is downgraded to PARTIAL.

## 4. Unbalanced compute

A "gain" that is really more compute. **Control:** every arm runs at equal total compute; the
COMPUTE_MATCHED arm applies the same budget non-recursively; a SELF_MOD gain that equals a
compute-matched gain is not second-order (S3 shows the contrast is null at type-I rate).

## 5. Seed dependence / one lucky lineage

**Control:** ≥16 lineages; leave-one-lineage-out for the compounding claim; no seed dropped/replaced
without disclosure; whole lineages are the analysis unit.

## 6. Inadequate negative controls

**Control:** randomized, cell-shuffled, degenerate (constant/linear), and structurally-similar-but-wrong
negatives, plus a matched null for the detectors; the FP gate is compared against the null controls'
rate, not just a fixed 1%.

## 7. Overfitting to the discovery benchmark

**Control:** held-out families are never trained on; the internal-adoption step uses development data only
and the external gate uses held-out data only; a gain that disappears on held-out is a development
overfit and is reported as such.

## 8. Human intervention disguised as autonomous discovery

**Control:** the discovery mechanism is a deterministic program with no injected candidate identity; any
rule encoding a human-authored winning procedure is quarantined as HUMAN_DESIGNED and never scored as
autonomous; all Claude-authored design work is disclosed as such.

## 9. Memory accumulation disguised as second-order improvement

**Control:** MEMORY_ONLY inherits discovered structures but not the procedure; a SELF_MOD gain reproduced
by MEMORY_ONLY is not second-order (S3).

## 10. Generational inheritance disguised as compounding

**Control:** compounding requires *curvature* (increasing per-generation gains), not a linear accumulation
of inherited solutions. S4 shows a constant linear improvement is declared compounding only 2.2% of the
time.

## 11. Manipulation of acceptance criteria

**Control:** thresholds (1% FP, 90%/80% recall, SESOI 0.10/0.02, 0.01/gen, non-inferiority margin,
escalation rules) are preregistered; post-hoc threshold changes are prohibited and would void the
corresponding verdict.

## 12. Evaluator contamination / selective publication

**Control:** the external evaluator, held-out generator, and final gates are outside the discovery system;
the independent scorer recomputes metrics from raw logs with separate code; every arm, negative, and
failure is published. A passing integrity check is never presented as scientific validity.

## 13. What the review could NOT break, and what remains open

The statistical design survived the synthetic stress tests (S1–S5). What simulation *cannot* rule out is
(a) a real, unknown shared implementation between domains that is not visible in the code, and (b) an
edit-grammar too inexpressive for genuine second-order improvement. Both are flagged as
review/feasibility items, not as defects the design hides: (a) is handled by the independence audit +
demotion rule; (b) is reported as INCONCLUSIVE rather than FAIL if it occurs.
