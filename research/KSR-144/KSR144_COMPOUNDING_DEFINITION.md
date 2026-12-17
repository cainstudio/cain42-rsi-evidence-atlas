# KSR-144 — compounding definition (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. Compounding is *defined before it is tested* and is not equated with "several generations
that have different scores" or "more generations."

## 1. Preregistered definition

**Compounding RSI is present if and only if ALL of the following hold:**

1. **Multiple independent lineages**: ≥ 16 independently initialized lineages, each with its own sealed
   seed, evaluated identically.
2. **≥ 4 generational transitions**: the discovery procedure is handed down and further modified across
   ≥ 4 transitions (G0 → G4, i.e. 5 evaluated generations; KSR-144 uses 8 generations, G0–G7, for power).
3. **Immutable lineage records**: parent and child source hashes, exact edits, discovery provenance,
   training/eval boundaries, compute and observation costs, accept/reject decisions, and held-out
   results are preserved for every transition. A broken chain voids that lineage.
4. **Fresh held-out evaluation at every transition**: each generation is scored on held-out tasks it has
   never seen, by the external evaluator.
5. **A statistically supported positive improvement trend**: the slope of the per-generation gain
   (SELF_MOD − FROZEN, the frozen KSR-92 procedure re-scored at every generation) over the transitions
   is positive with a Holm-corrected test at family-wise α = 0.05, and its lower 95% confidence bound
   exceeds the preregistered minimum meaningful slope (**0.01 per generation**).
6. **Beyond compute-matched non-recursive controls**: the trend must exceed the COMPUTE_MATCHED control
   (same total budget applied non-recursively), not merely the frozen baseline.
7. **The procedure improves, not just the library**: the mechanism by which later generations gain must
   be a change to the *discovery procedure*, demonstrated via the MEMORY_ONLY control (inheriting
   discovered structures alone must not reproduce the trend).
8. **No single-lineage dependence**: the positive trend survives leave-one-lineage-out; a result that
   depends on one unusually successful lineage is not compounding.

## 2. Outcome classification (mutually exhaustive, all reported)

- **SUSTAINED IMPROVEMENT**: gains across transitions, but the *procedure* does not measurably improve
  (fails condition 7) — this is memory/cumulative-resource accumulation, not compounding.
- **PLATEAU**: gains exist then flatten (trend not significant or slope CI includes 0 after early gains).
- **REGRESSION**: later generations are worse than earlier ones.
- **GENUINE COMPOUNDING**: all conditions 1–8 hold.

A plateau is **not** compounding. More generations are **not** proof of RSI. A failed generation or a
regression must remain visible in the lineage record and the report.

## 3. Tested quantities

- **Per-generation gain**: SELF_MOD − FROZEN at each generation.
- **Overall trajectory**: the linear slope over transitions (primary), plus a monotonicity diagnostic
  (is the cumulative gain non-decreasing within a confidence band?).

## 4. Statistical note

At gain SD 0.02, 8 generations yield slope SE ≈ 0.0031 and ≈ 90% power to detect the minimum slope of
0.01/gen at α = 0.05 (see `KSR144_POWER_ANALYSIS.md`). 4 transitions alone would be underpowered, so the
8-generation choice is a scientific requirement, not a preference.
