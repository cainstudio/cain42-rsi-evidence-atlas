# KSR-144 — Preregistration

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This is a draft for human review. It is not frozen, not timestamped, not published, and no experiment
has been launched. The eight decisions D1–D8 appear as *proposed* values pending individual sign-off
(see the Decision Register). No success claim of any kind is made by this document.

---

## 1. Study identity and version history

- **Identifier:** `KSR-144`.
- **Title:** Reliable structural identification, cross-domain transfer, and second-order/compounding
  improvement of the discovery procedure.
- **Family:** KSR line (follows KSR-92; does not reuse KSR-90/91/92).
- **Version history:**
  - v0.1 — initial design (nine design deliverables + power analysis).
  - v0.2 — synthetic validation; corrections R1–R5 (`DESIGN_REVISION.md`).
  - v0.3 — this preregistration draft; consistency review; correction R6.

## 2. Research motivation and KSR-92 reconciliation

KSR-92 established, preregistered and reproduced (offline verifier 15/15): **no shared operator** (identity
at/below chance under four symmetry groups); **class reuse** (held-out cost 0.153 vs 1.0 memorisation);
invariance causal. It left four gaps: **reliability** (false-identification 1.43% vs 1% gate),
**cross-domain transfer underpowered**, **no second-order gain**, **no compounding**. KSR-144 targets
exactly these four, without re-running KSR-92. KSR-92's frozen results are preserved unchanged.

## 3. Exact scientific questions (the four claims — reported independently)

- **A — Reliable structural identification.** Can CAIN distinguish exact operator identity from
  structural class membership while meeting the false-identification and recall requirements?
- **B — Cross-domain transfer.** Can previously discovered structures reduce observation/compute cost on
  genuinely independent domains without unacceptable accuracy loss?
- **C — Second-order improvement.** Can CAIN autonomously improve the *procedure* that discovers useful
  structures, outperforming frozen, random, shuffled, compute-matched, and memory-only controls?
- **D — Compounding improvement.** Can successive generations show statistically supported *acceleration*
  in the gains of the discovery procedure, rather than merely accumulating solutions/memory/compute?

A positive result in one category does not substitute for a failure in another.

## 4. Primary and secondary hypotheses

Primary (fixed before execution; the primary contrast may not be changed after observing results):

- **H1 (A):** for each of the two identification targets, the false-identification rate has a one-sided
  95% confidence upper bound ≤ 1% on the preregistered negative population, AND recall has point estimate
  ≥ 90% with a one-sided 95% lower bound ≥ 80% on ≥200 planted positives.
- **H2 (B):** the inherited structural class reduces held-out normalized cost by ≥ 10% vs the no-transfer
  baseline, at accuracy within the non-inferiority margin, over all off-diagonal positive-target transfer
  directions, and beats the random and shuffled transfer controls.
- **H3 (C):** SELF_MOD reduces held-out normalized cost vs FROZEN by ≥ 0.02 (SESOI) at equal compute,
  surviving RANDOM_EDIT, SHUFFLED_EDIT, COMPUTE_MATCHED, and MEMORY_ONLY.
- **H4 (D):** the lineage-averaged slope of the per-generation *gains* (SELF_MOD − FROZEN) is
  significantly positive (curvature/acceleration) at ≥ 0.01/generation over ≥4 transitions, surviving
  leave-one-lineage-out and the compute-matched control.

Secondary: per-domain transfer effects; accuracy non-inferiority; calibration curves; per-generation
gains; plateau and regression classification; negative-transfer rates; false-negative rates.

## 5. Operational definitions

- **Task:** a function `f: F_p^K → F_p`, identified by querying points (1 query = 1 observation); a
  declaration is checked against the full truth; a wrong declaration is a false identification.
- **Normalized cost:** observations used / table size (`p^K`).
- **Operator identity (target A):** same orbit under the explicitly permitted group G (input
  {scale_a, shift_a, scale_b, shift_b, swap}, output {scale, shift}); G3 = G2 + shear is a permissiveness
  diagnostic. Evidence only relative to the chance orbit-collision rate of independent draws.
- **Class membership (target B):** representability in the same declared monomial/degree class; labeled
  "class", never "identity".
- **Discovery procedure genome:** nine modifiable components (hypothesis generation; structural
  representation; candidate ranking/search order; search/transformation operators; experiment selection;
  observation allocation; discovery prioritization; internal stopping; internal proposal/evaluation).

## 6. Primary and secondary endpoints

- **A:** false-identification rate (targets A/B separately), recall, precision, calibration.
- **B:** held-out normalized cost; accuracy non-inferiority; per-direction effects.
- **C:** held-out normalized cost of SELF_MOD vs FROZEN at equal compute.
- **D:** slope of per-generation gains (curvature), with CI.

## 7. Minimum practically meaningful effects (SESOI)

A: FP ≤ 1% (gate) / recall ≥ 90% point + ≥ 80% lower bound. B: 10% cost reduction; non-inferiority margin
2pp accuracy (D1). C: 0.02 normalized-cost units. D: 0.01/generation slope.

## 8. Reliability protocol

Two independent detectors (identity, class), each with positive/negative/ambiguous/adversarial
populations and randomized/shuffled/degenerate/structurally-similar null controls. Metrics: FP rate
(primary gate), recall, precision, calibration, cluster-robust CIs. See `KSR144_RELIABILITY_PROTOCOL.md`
and `KSR144_RELIABILITY_STRESS_TEST.md`.

## 9. Cross-domain transfer protocol

Four independent domains (Z5Q train; B2, LAT, MAT held-out/cross-domain), all-direction matrix, permitted
transferred knowledge = carrier/arity-invariant procedure parts only, negative-transfer tests. See
`KSR144_TRANSFER_PROTOCOL.md`.

## 10. Second-order improvement protocol

Self-modification of the nine-component genome via a bounded edit grammar; immutable external gates;
controls FROZEN/RANDOM_EDIT/SHUFFLED_EDIT/COMPUTE_MATCHED/BEST_STATIC/HUMAN_DESIGNED/MEMORY_ONLY. See
`KSR144_SECOND_ORDER_PROTOCOL.md`.

## 11. Generational compounding protocol

Curvature test (positive slope of per-generation gains) over 8 generations × ≥16 lineages; constant,
diminishing, plateau, and regression profiles are NOT compounding. See
`KSR144_COMPOUNDING_DEFINITION.md` and `KSR144_COMPOUNDING_STRESS_TEST.md`.

## 12. Arms and controls

NO_TRANSFER, FROZEN, FRESH, COMPUTE_MATCHED, RANDOM_EDIT, SHUFFLED_EDIT, BEST_STATIC, HUMAN_DESIGNED,
MEMORY_ONLY, SELF_MOD. Matrix in `KSR144_CONTROL_MATRIX.md`.

## 13. Dataset provenance and independence requirements

The four domain generators share no hidden implementation (different carriers 5/2/3, arities 3/7/3/4,
algebraic objects polynomial/Boolean/lattice/matrix-semigroup). Any material shared dependency demotes
the domain to diagnostic. CUB5 retained as a degree-confusion adversarial family.

## 14. Seed allocation and randomization

Seeds fixed and committed before the procedure freezes; whole lineages are the analysis unit; arm labels
blinded to the scorer where feasible; held-out generation outside the discovery system.

## 15. Sample-size and power calculations

- **A:** negatives ≈ 1 000/target (cluster-robust, design effect ≥ 1.5); positives ≥ 200/target.
- **B:** 20 seeds/arm (escalate to 40 if pilot SD > 0.08); power ≥ 99.99% at SESOI 0.10.
- **C:** 30 seeds/arm (power 99.9% at SESOI 0.02; 98% post-Holm).
- **D:** 8 generations, ≥ 16 lineages (the 30 seeds serve as lineages).

Full derivations and simulation outputs: `KSR144_POWER_ANALYSIS.md`, `simulations.py`.

## 16. Statistical tests and confidence intervals

Paired t-tests with cluster-robust SEs (B, C); exact binomial for the FP gate (A) via a
design-effect-adjusted bound (R6); one-sample t on lineage-averaged gain-slopes (D). CIs throughout;
coverage verified by methods simulation.

## 17. Multiple-comparison correction

Holm over the primary family (≈ 10 comparisons), family-wise α = 0.05. Exact per-test α ≈ 0.005.

## 18. Exclusion and missing-data rules

None by default: every lineage, arm, seed, generation analyzed. Crashed run re-run with same seed; no
seed dropped/replaced without disclosure; a non-completing seed reported as a missing cell
(missing-at-random assumed, disclosed).

## 19. Stopping and escalation rules

Staged (reliability → transfer → second-order/compounding). Escalation (D7): transfer 20→40 iff pilot SD
> 0.08; second-order →60 iff pilot SD > 0.022; reliability negatives scaled by fitted ICC (cap 3.0).
Decided mechanically before the confirmatory run.

## 20. Compute and resource limits

See `KSR144_RESOURCE_BUDGET.md`. Zero model calls / $0 API. Heavy stage ≈ 0.9× KSR-92 lineage-gens
inflated ×1–10 by the meta-loop proposal budget (must be fixed in the preregistration).

## 21. Immutable external evaluation gates

Evaluation code, held-out access, seed assignment, preregistered analysis, independent scoring,
cryptographic evidence verification, security/authorization boundaries, and final acceptance gates are
outside the discovery system and unmodifiable by any permitted edit path. A documented proof of
non-reachability is required before freeze.

## 22. Security and evidence-integrity requirements

SHA-256 manifest over source, seeds, raw logs, the D8 archive marker, and the preregistration hash bound;
Merkle root; crash evidence preserved; post-freeze changes disclosed with a one-line diff and a
zero-rows-produced attestation where applicable.

## 23. Failure classifications

FAIL (FP gate missed / no transfer at margin / no second-order / no curvature); INCONCLUSIVE
(underpowered, or edit grammar inexpressive); PLATEAU / REGRESSION (reported, not compounding); NEGATIVE
TRANSFER (reported per direction).

## 24. Reproducibility and independent validation

Fixed seeds; `simulations.py` reproduces every synthetic number; an independent scorer recomputes metrics
from raw held-out logs with separate code. A passing integrity check is never presented as scientific
validity.

## 25. Publication and disclosure requirements

Every arm, negative, and failure published. Synthetic results labeled SYNTHETIC. No post-hoc threshold
changes, no selective reporting, no seed replacement without disclosure.

## 26. PASS / PARTIAL / FAIL / INCONCLUSIVE conditions

- **A — PASS:** FP upper bound ≤ 1% AND recall ≥ 90% point + ≥ 80% lower bound AND FP ≤ matched-null rate,
  for both targets. PARTIAL if one target passes. FAIL otherwise.
- **B — PASS:** ≥ 10% cost reduction at non-inferior accuracy in all off-diagonal positive-target
  directions, beating random/shuffled controls. PARTIAL if pooled passes but a positive-target domain
  fails. FAIL otherwise.
- **C — PASS:** SELF_MOD beats FROZEN by ≥ 0.02 at equal compute and survives all four controls. PARTIAL
  if it beats FROZEN but not all controls. FAIL otherwise.
- **D — PASS:** positive gain-slope (curvature) ≥ 0.01/gen, Holm-corrected, surviving leave-one-lineage-out
  and compute-matched controls. PARTIAL if positive but not beyond compute-matched. FAIL/INCONCLUSIVE
  otherwise (PLATEAU/REGRESSION reported as such).

## 27. Four claims are not interchangeable

A positive A does not imply B, C, or D; a positive B is not second-order (C); a positive C is not
compounding (D). The final report states each of A/B/C/D separately.

## 28. Unresolved dependencies (must resolve before freeze)

1. SELFMOD-1 scoring (data complete at 2 880 rows, structurally validated; scoring pending).
2. ITI-1 completion (pilot partial; sealed held-out preserved and unaccessed).
3. Human sign-off of D1–D8.
4. Finalization and methods-calibration of the cluster-robust reliability estimator (R6).
5. Human review of this draft.

## 29. Non-inflation and status

No claim of demonstrated RSI, second-order RSI, or compounding RSI is made. The purpose is to make it
possible for the experiment to prove the hypothesis wrong. Status maintained until each gate is met.
