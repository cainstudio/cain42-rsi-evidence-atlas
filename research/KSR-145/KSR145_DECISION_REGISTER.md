# KSR-145 — decision register (D1–D8, finalized packages)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Status per decision: **HUMAN APPROVAL REQUIRED**. No approval is invented; silence is not consent.

Legend: **DoF** = researcher degrees of freedom introduced; **ISR** = requires independent statistical
review.

| # | Decision | Proposed default | DoF? | ISR? |
|---|---|---|---|---|
| D1 | accuracy non-inferiority margin | 2pp absolute | low (fixed threshold) | no |
| D2 | sensitivity / recall threshold | ≥90% point + ≥80% one-sided 95% lower bound, ≥200 positives | low | no |
| D3 | nine-component edit-grammar + immutable boundaries | adopt + non-reachability proof | **medium** (grammar breadth is a choice) | yes |
| D4 | compounding slope/curvature | gain-slope ≥0.01/gen, g=8, L≥16 | low | yes |
| D5 | design effect / dependence | ≥1.5, ICC-scaled (cap 3.0), **R7 two-part gate** | **medium** (estimator choice) | yes |
| D6 | resource budget | staged; heavy stage separate authorization | low | no |
| D7 | escalation rules | SD-based (0.08 / 0.022 / ICC) | low | no |
| D8 | KSR-90 scaffold archive | pointer-only, untouched, hash recorded | none | no |

## D1 — accuracy non-inferiority margin
- **Default:** 2pp. **Rationale:** transfer's purpose is cheaper, not less, solving; 2pp >> KSR-92
  between-seed noise. **Alternatives:** 1pp (more seeds), 3pp (weakens claim). **Consequence of change:**
  tighter→under-power; looser→admits accuracy-bought efficiency. **Affects:** statistical validity,
  resource. **DoF:** low.

## D2 — sensitivity threshold
- **Default:** recall ≥90% point + ≥80% lower bound, ≥200 positives/target. **Rationale:** 34 positives
  cannot certify a 90% floor (34/34 lower bound 0.897). **Alternatives:** bare point estimate (rejected);
  ≥85% lower bound (more positives). **Consequence:** weaker floor admits a low-recall detector; stricter
  needs more positives. **Affects:** statistical validity. **DoF:** low.

## D3 — edit-grammar expressiveness + immutable boundaries
- **Default:** nine components, finite rule library, bounded mutations, non-reachability proof.
  **Rationale:** auditable self-modification; meaningful RANDOM/SHUFFLED controls. **Alternatives:** larger
  genome (reach-around risk); smaller (null becomes INCONCLUSIVE). **Consequence:** too small → the
  second-order question isn't actually tested; too large → security/authorization risk. **Affects:**
  validity, security, reproducibility. **DoF:** medium. **ISR:** yes.

## D4 — compounding slope/curvature
- **Default:** positive slope of per-generation *gains* ≥0.01/gen, g=8, L≥16. **Rationale:** gap-slope
  confuses constant improvement with compounding (R1). **Alternatives:** gap-slope (rejected). **Consequence:**
  re-admits constant improvement as compounding. **Affects:** statistical validity (claim D). **DoF:** low.
  **ISR:** yes.

## D5 — design effect / dependence
- **Default:** cluster-robust gate; design effect ≥1.5; **R7 two-part calibrated bound** (deff-CP + a
  conservative permutation-inverted safeguard; gate passes only if both ≤1%; methods-calibrated before
  scoring; escalate if coverage <0.95). **Rationale:** deff-CP alone fails to reach 0.95 coverage under
  high ICC (see R6 calibration). **Alternatives:** i.i.d. (rejected); fixed deff 2–3 (still not guaranteed).
  **Consequence:** i.i.d. inflates false-acceptance ~8×; over-covering costs power (accepted). **Affects:**
  statistical validity, resource. **DoF:** medium. **ISR:** yes.

## D6 — resource budget
- **Default:** staged execution; heavy stage under its own authorization; meta-loop budget fixed in
  preregistration. **Rationale:** heavy stage ≈ 0.9× KSR-92 ×(1+meta budget). **Alternatives:** all-at-once
  (overrun risk). **Consequence:** un-staged overrun forces prohibited seed/threshold changes. **Affects:**
  resource, reproducibility. **DoF:** low.

## D7 — escalation rules
- **Default:** transfer 20→40 iff pilot SD>0.08; second-order →60 iff SD>0.022; reliability negatives
  scaled by fitted ICC (cap 3.0). **Rationale:** pre-specified, mechanical. **Consequence:** post-hoc
  escalation is a disclosed deviation. **Affects:** validity, resource. **DoF:** low.

## D8 — KSR-90 scaffold archive
- **Default:** preserve untouched; add a marker; record hash in the KSR-144/145 manifest; never edit
  historical KSR-90/91/92 content. **Rationale:** provenance without confusion. **Consequence:** deletion
  loses provenance; relabeling is a provenance violation. **Affects:** evidence integrity. **DoF:** none.

## Bottom line

D1–D8 remain **HUMAN APPROVAL REQUIRED**. D3 and D5 (with the R7 gate redesign) are the two that require
**independent statistical review** before freezing. No decision is adopted here.
