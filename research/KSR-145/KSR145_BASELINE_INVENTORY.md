# KSR-145 — baseline inventory

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Status tags used throughout KSR-145: VERIFIED / REPRODUCED / PARTIAL / FAILED / BLOCKED /
HUMAN APPROVAL REQUIRED / NOT TESTED.

## 1. Scope of the KSR-144 package inspected

The KSR-144 package (`cain-work/ksr144-20261217/`) contains 22 markdown documents, 2 Python scripts,
and 1 JSON summary (SHA-256 in `ksr144_baseline.sha256`). The relevant documents include
`DESIGN_REVISION.md` (R1–R6), the preregistration draft, the decision register, the audit, and the
protocol/validation documents. All were read.

## 2. Independent reproduction of the audit's numerical claims

| claim in `KSR144_PREREGISTRATION_AUDIT.md` | result | status |
|---|---|---|
| i.i.d. Clopper–Pearson coverage ~0.81 under clustering (ICC 0.3) | reproduced: **0.75** (mu=0.01, rho=0.3, C=100) | REPRODUCED (audit said 0.81 at a slightly different point) |
| percentile cluster bootstrap coverage ~0.92 at low rates | reproduced: 0.83–0.92 depending on point | REPRODUCED |
| recall floor achievable at 200 positives (180/200 → lower bound 0.858) | reproduced exactly | VERIFIED |
| compounding: constant 2.2%, accelerating 100% | reproduced: 2.2% / 100% | VERIFIED |
| transfer 20 seeds ≥99% power at SESOI 0.10; second-order 30 seeds ≥99% | reproduced (noncentral t) | VERIFIED |
| normal-approx over-estimates n (conservative) | reproduced (exact 12 vs normal 21) | VERIFIED |

The audit's core numbers survive independent re-computation. Two numbers were refined (the i.i.d.
coverage is 0.75, not 0.81, at the exact design point used in KSR-145), which does not change any
conclusion (both are far below 0.95).

## 3. Discrepancies between documented claims and executable implementation

| # | discrepancy | severity |
|---|---|---|
| 1 | `scorer.py` (SELFMOD-1 independent scorer) reads `arms.SELF_MOD.meta.records`, but the runner writes `arms.SELF_MOD.records` — Outcome B is reported null despite the data being present. | **BLOCKED Outcome B** (repairable) |
| 2 | `power_analysis.py` used the normal approximation; exact noncentral-t n is smaller. Conservative, so no validity issue, but the "21" figure should be read as an upper bound. | minor |
| 3 | The dependence simulation's rho=0 branch was initially parameterized wrong (fixed and re-run; v0.2 documents cite the corrected numbers). | fixed, disclosed |

## 4. Baseline artifact hashes

SHA-256 of every KSR-144 artifact is recorded in `ksr144_baseline.sha256`. Key entries (truncated):
`DESIGN_REVISION.md d0cb5c3a…`, `KSR144_PREREGISTRATION_DRAFT.md 5356fb25…`,
`KSR144_PREREGISTRATION_AUDIT.md 9db7482d…`, `simulations.py 015590a5…`.

## 5. What this baseline establishes

KSR-144's statistical design and synthetic validation are internally consistent and reproducible. The
five blocking dependencies (SELFMOD-1 scoring, ITI-1, D1–D8, R6 estimator, draft review) are real and
are addressed individually below; none was silently assumed resolved.
