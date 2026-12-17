# KSR-146 — ITI-1 readiness (dependency map)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Outstanding prerequisites (dependency map)

| # | prerequisite | status | blocks |
|---|---|---|---|
| 1 | freeze the DRAFT plan | BLOCKED (needs owner + review) | everything |
| 2 | name drand round for lineage + eval seeds | BLOCKED (future randomness; must not be simulated) | held-out seeding |
| 3 | sealed held-out set access | BLOCKED (procedural seal; unaccessed) | evaluation |
| 4 | b08152 protected re-check secret | held by b08152 | post-hoc validity |
| 5 | equivalence re-check (52/52 dev cells) | NOT TESTED (should be re-run at freeze) | G0 validity |
| 6 | 5-lineage run | BLOCKED | results |

## 2. Reproducibility checklist (to complete before freeze)

- [ ] freeze PLAN.md + code hashes
- [ ] re-run `equivalence.py` and record 52/52 (or the true count)
- [ ] commit seed derivation from a named drand round
- [ ] dual-scorer hash-lock protocol in place
- [ ] `python3 -B` + `PYTHONDONTWRITEBYTECODE=1` import hygiene verified
- [ ] sealed module path kept out of git

## 3. Frozen execution plan (template, not run)

G0 = (S0, M0); per lineage, 4 transitions: `S_g = improve(S_{g-1}, M_{g-1})`, `M_g = improve_meta(...)`;
every proposal logged (parent hash, edits, predicted/measured gain, ops, accept). Held-out eval: 25 tasks,
30 000 ops/cell, 4 eval seeds/lineage. G_EXTRA_SEARCH gets E's meta ops spread over cells.

## 4. Sealed-data access protocol

No session reads the sealed module or generates replacement seeds. Access requires explicit human
authorization naming the exact artifact and purpose. The protected re-check is run by b08152 only.

## 5. Human authorization checklist

1. Freeze the plan. 2. Name the drand round. 3. Authorize sealed-module access for the run only.
4. Authorize the 5-lineage execution. 5. b08152 releases the re-check. Each is a separate decision.

## 6. Status

**BLOCKED.** ITI-1 is genuinely incomplete; no completion is manufactured and no sealed evidence is
touched. It remains an open dependency for any KSR-144/145/146 freeze.
