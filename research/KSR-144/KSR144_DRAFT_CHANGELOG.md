# KSR-144 — draft changelog

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 2026-12-17

- **v0.1** — Initial design deliverables written: `KSR144_DESIGN.md`, `KSR144_POWER_ANALYSIS.md`,
  `KSR144_RELIABILITY_PROTOCOL.md`, `KSR144_TRANSFER_PROTOCOL.md`,
  `KSR144_SECOND_ORDER_PROTOCOL.md`, `KSR144_COMPOUNDING_DEFINITION.md`, `KSR144_CONTROL_MATRIX.md`,
  `KSR144_RISK_AND_FAILURE_ANALYSIS.md`, `KSR144_EXECUTION_READINESS.md`, `power_analysis.py`.
  Identifier KSR-144 verified unused; authorization recorded as design-only.

- **v0.2** — Synthetic validation: `simulations.py` + `simulations_summary.json`; the nine stress-test
  deliverables. Forced corrections recorded in `DESIGN_REVISION.md`:
  - **R1** — compounding definition corrected from "positive gap-slope" to "positive per-generation
    gain-slope (curvature)".
  - **R2** — reliability sensitivity sample raised from 34 to ≥ 200 positives; gate = 90% point + 80%
    lower bound.
  - **R3** — reliability gate moved to a cluster-robust bound (i.i.d. Clopper–Pearson shown
    anti-conservative under clustering).
  - **R4** — power calculations confirmed conservative (normal approx over-estimates n).
  - **R5** — non-inferiority margin power confirmed.
  - `KSR144_EIGHT_DECISIONS.md` written (D1–D8 as recommendations).

- **v0.3 (this draft)** — Preregistration draft phase:
  - `KSR144_PREREGISTRATION_DRAFT.md` written (29 sections covering all required elements).
  - `KSR144_DECISION_REGISTER.md` written (D1–D8, HUMAN APPROVAL REQUIRED).
  - `KSR144_PREREGISTRATION_AUDIT.md` written (consistency review; added R6).
  - **R6** — cluster-robust reliability estimator specified as design-effect-adjusted Clopper–Pearson,
    to be methods-calibrated before freeze (percentile cluster bootstrap found slightly anti-conservative
    at low rates).
  - `KSR144_EXECUTION_READINESS.md` updated.

## Open items carried forward

- D1–D8 await explicit human approval.
- SELFMOD-1 scoring (separate pending gate).
- ITI-1 completion (pilot partial; sealed held-out unaccessed).
- R6 methods-calibration of the reliability estimator.
- Human review of this draft.
