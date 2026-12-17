# KSR-144 — decision register

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Every decision below is a **proposal**. Approval is not assumed; silence is not consent. Each carries the
status **HUMAN APPROVAL REQUIRED** until an explicit approval is recorded. Changing a decision after
final results voids the corresponding verdict.

---

## D1 — Accuracy non-inferiority margin

- **Proposed default:** 2 percentage points (absolute) solve accuracy, transfer vs no-transfer baseline.
- **Rationale:** the point of transfer is cheaper solving, not less solving; 2pp is several times the
  between-seed accuracy noise seen in KSR-92, so it does not admit "efficiency bought with accuracy".
- **Alternatives:** 1pp (strict, needs more seeds), 3pp (lenient, weakens the claim).
- **Consequences of choosing differently:** 1pp raises the sample size / risk of rejecting genuine
  transfer; 3pp risks a transfer verdict that partly reflects an accuracy sacrifice.
- **Affects:** statistical validity, resource (via seeds).
- **Status:** HUMAN APPROVAL REQUIRED.

## D2 — Sensitivity / recall threshold

- **Proposed default:** recall point estimate ≥ 90% AND one-sided 95% lower bound ≥ 80%, on ≥ 200 planted
  positives per target (rejects a reject-everything detector; 34 positives is insufficient — see audit).
- **Rationale:** prevents the reliability gate from being met by a detector that never claims structure;
  80% lower bound means "95% confident of recovering ≥ 4 in 5 genuine structures".
- **Alternatives:** bare 90% point estimate on 34 (rejected — cannot certify the floor); lower bound ≥ 85%
  (stricter, needs more positives).
- **Consequences of choosing differently:** a weaker floor lets a low-recall detector through; a stricter
  floor raises the positive sample requirement.
- **Affects:** statistical validity.
- **Status:** HUMAN APPROVAL REQUIRED.

## D3 — Nine-component edit-grammar expressiveness and immutable boundaries

- **Proposed default:** the nine modifiable components with a finite declared rule library and bounded
  mutation operators (replace/compose/delete/reorder); immutable external gates as enumerated; a
  documented proof that no edit path reaches an immutable gate.
- **Rationale:** a well-defined genome makes "self-modification" auditable and makes RANDOM/SHUFFLED
  controls meaningful.
- **Alternatives:** larger genome (risk of reaching around gates; harder to audit); smaller genome (a
  second-order null becomes INCONCLUSIVE, not FAIL).
- **Consequences of choosing differently:** too small → the second-order question is not actually tested;
  too large → security/authorization risk and an uninterpretable null.
- **Affects:** statistical validity, security, reproducibility.
- **Status:** HUMAN APPROVAL REQUIRED.

## D4 — Compounding slope / curvature acceptance criteria

- **Proposed default:** compounding = significant positive slope of per-generation **gains** (curvature)
  ≥ 0.01/generation, 8 generations, ≥ 16 lineages, plus control/lineage conditions.
- **Rationale:** a positive gap-slope would confuse constant linear improvement with compounding (R1);
  the curvature test rejects constant improvement at ~2.2% and detects acceleration at ~100% power (S4).
- **Alternatives:** positive gap-slope (rejected); higher/lower minimum slope.
- **Consequences of choosing differently:** gap-slope re-admits constant improvement as "compounding";
  a smaller slope target is underpowered at 8 generations.
- **Affects:** statistical validity (the central D claim).
- **Status:** HUMAN APPROVAL REQUIRED.

## D5 — Design effect / dependence assumptions

- **Proposed default:** lineage-clustered negatives, design effect ≥ 1.5 (escalate by fitted ICC, capped
  3.0); negative population ≈ 1 000 per target.
- **Rationale:** i.i.d. Clopper–Pearson is anti-conservative under clustering (coverage 0.81 at ICC 0.3);
  the bound must be design-effect-adjusted and methods-calibrated (R6).
- **Alternatives:** i.i.d. (rejected); fixed design effect 2–3; beta-binomial fit from pilot.
- **Consequences of choosing differently:** i.i.d. inflates false-acceptance ~7×; a larger design effect
  costs more negatives.
- **Affects:** statistical validity, resource.
- **Status:** HUMAN APPROVAL REQUIRED.

## D6 — Compute / runtime / storage / resource budget

- **Proposed default:** staged execution (reliability → transfer → second-order/compounding); heavy stage
  under its own compute authorization; meta-loop proposal budget fixed in the preregistration.
- **Rationale:** the heavy stage is ≈ 0.9× KSR-92 lineage-gens ×(1 + meta-loop budget); feasibility on the
  current host depends on a modest meta-loop budget.
- **Alternatives:** run all at once (overrun risk); reduced compounding grid.
- **Consequences of choosing differently:** an un-staged overrun forces seed-dropping or threshold
  changes — both prohibited.
- **Affects:** resource, reproducibility.
- **Status:** HUMAN APPROVAL REQUIRED.

## D7 — Escalation rules / sample-size adjustments

- **Proposed default:** transfer 20→40 seeds iff pilot SD > 0.08; second-order →60 iff pilot SD > 0.022;
  reliability negatives scaled by fitted ICC (cap 3.0). Mechanical, preregistered.
- **Rationale:** pre-specifies exactly when to enlarge, avoiding post-hoc sample-size changes.
- **Alternatives:** fixed 40/60 everywhere (simpler, costlier); no escalation (under-power risk).
- **Consequences of choosing differently:** escalation decided after seeing the pilot is a post-hoc change
  and must be disclosed as a deviation.
- **Affects:** statistical validity, resource.
- **Status:** HUMAN APPROVAL REQUIRED.

## D8 — KSR-90 scaffold archival

- **Proposed default:** preserve the superseded `ksr90-f05e44-20261217` scaffold untouched; add a
  marker file pointing to it as "superseded, not part of KSR-144"; never edit historical KSR-90/91/92
  content; record the marker's SHA-256 in the KSR-144 manifest.
- **Rationale:** preserves provenance while preventing confusion with KSR-144.
- **Alternatives:** delete (loses provenance); leave unlabeled (confusion risk).
- **Consequences of choosing differently:** deletion destroys provenance; relabeling as KSR-144 is a
  provenance violation.
- **Affects:** reproducibility, evidence integrity.
- **Status:** HUMAN APPROVAL REQUIRED.

---

**Summary:** D1–D8 remain open. The preregistration cannot be frozen until each is explicitly approved
and the approved values are copied verbatim into the frozen text.
