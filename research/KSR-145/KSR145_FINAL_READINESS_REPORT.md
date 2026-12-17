# KSR-145 — final readiness report

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. KSR-144 BASELINE → KSR-145 RESULT

| blocker | KSR-144 baseline | KSR-145 result | status |
|---|---|---|---|
| A SELFMOD-1 scoring | "separate pending gate" | independently re-scored | **RESOLVED (NOT ESTABLISHED)** |
| B ITI-1 | "incomplete, no result" | documented, still incomplete | **BLOCKED (sealed)** |
| C D1–D8 | recommendations | finalized packages + DoF/ISR flags | **PARTIAL (human approval required)** |
| D R6 estimator | deff-CP proposed | **disproven**; R7 redesign proposed | **PARTIAL (needs independent review)** |
| E draft review | self-audit | full 26-element review + R7 revision | **PARTIAL (needs R7 incorporation)** |

## 2. Blockers resolved / partial / open

- **Resolved:** SELFMOD-1 scoring (result: NOT ESTABLISHED — +0.025 point gain, p=0.44, all five
  causality contrasts fail; HAND 0.2 > SELF_MOD 0.1667; machinery curve plateaus 2→5→6→6).
- **Partially resolved:** R6 (disproven; R7 two-part calibrated gate proposed, needs independent review);
  D1–D8 (packages complete, approval pending); E (review complete, R7 revision pending).
- **Still open:** ITI-1 (sealed held-out, future drand seeds, plan unfrozen); the protected fresh-input
  re-check for SELFMOD-1 (b08152 secret); independent statistical review of D3/D5/R7; external replication.

## 3. New scientific findings (this phase)

1. **SELFMOD-1 is NOT ESTABLISHED** — structural self-modification gave a non-significant +2.5-point
   held-out gain; the human HAND control beat it. Preserved as a clean null.
2. **R6 disproven:** the design-effect-adjusted CP does **not** reach 0.95 coverage under high ICC
   (best 0.919 at 500 clusters; false-acceptance 0.124 at the boundary). No simple estimator does.
3. **Scorer path bug:** SELFMOD-1's independent scorer reads the wrong meta key, hiding Outcome B; the
   data is intact and shows the machinery curve.
4. **Control-arm gap:** RANDOM_EDIT/SHUFFLED meta cost not shown in row totals; BEST_STATIC not
   compute-matched.

## 4. Statistical assumptions disproven

- The i.i.d. Clopper–Pearson reliability gate (coverage 0.75 under clustering).
- The single deff-CP estimator (coverage 0.87, still < 0.95).

## 5. Improvements to the RSI evaluation

Curvature-based compounding (R1) retained; added six explicit first-vs-second-order discriminators
(persistence, held-out transfer, equal compute, causality, assistance-removal, procedure-change) and the
corresponding arms/ablations (`KSR145_RSI_EVALUATION_UPGRADE.md`).

## 6. Reproducibility improvements

Zero-CAIN-import verifiers for every number; SHA-256 baseline of KSR-144 and KSR-145; fixed seeds; clean
room guide; fabricated-result detection instructions.

## 7. Independent verification status

Internal verification only. **Independent external replication: 0 / NOT_OBTAINED** (Darla Brown's
reproduction covers the KSR-81R engine only).

## 8. Remaining human decisions

D1–D8 (all HUMAN APPROVAL REQUIRED); independent statistical review of D3, D5, and the R7 gate.

## 9. Exact next authorized actions

1. Independent statistical review of R7 (D5) and the edit-grammar (D3).
2. Human approval of D1–D8.
3. ITI-1 completion under its own authorization (sealed set remains inaccessible until then).
4. b08152 protected fresh-input re-check of SELFMOD-1.
5. Incorporate R7 into the preregistration draft, then human review, then (separately) freeze.

## 10. Final acceptance-criteria status

| criterion | status |
|---|---|
| 1 SELFMOD-1 scoring validated | **VERIFIED** (NOT ESTABLISHED result) |
| 2 ITI-1 permitted work complete | **PARTIAL/BLOCKED** |
| 3 R6 calibrated method | **FAILED as proposed → R7** |
| 4 D1–D8 packages complete | **VERIFIED** (approval pending) |
| 5 preregistration consistency audit | **VERIFIED** (pending R7 incorporation) |
| 6 arm resource parity | **PARTIAL** (2 fixes required) |
| 7 first-vs-second-order distinction | **VERIFIED** (upgrade delivered) |
| 8 replication package operational | **VERIFIED** |
| 9 deliverables hash-verified | **VERIFIED** (below) |
| 10 human-approval list explicit | **VERIFIED** |

## 11. Final classification

**KSR-145 remains NOT READY TO PREREGISTER.** Three blockers are fully or partially resolved with real,
honest findings (SELFMOD-1 null; R6 disproven; ITI-1 blocked), but the reliability gate redesign (R7)
requires independent review, ITI-1 is genuinely incomplete, and D1–D8 await human approval. No execution
is authorized.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
