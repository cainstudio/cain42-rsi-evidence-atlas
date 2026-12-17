# Partially verified RSI (class 2)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

A genuine recursive mechanism with some important requirements shown, and at least one critical test missing. Each row says what is missing. The four census rows were judged by hand on 11 December by the census and have not been re-audited for this atlas; a blind second reading by another session is pending.

| Claim | Study | Mech. | Result / reason | Basis | Evidence |
|---|---|---|---|---|---|
| `IMPROVER-1` | IMPROVER-1 improver self-improvement test | A | S1 better at improving solvers +4.36 points (95% CI 3.23 to 5.46, mark 1.0); S2 same on sealed kinds +4.15 (3.28 to 4.99); P1 better at making improvers +0.9992 (0.27 to 1.70, mark 1.0) NOT met; P2 self-editing as the ca… | hand forensic audit (b08152, 2026-12-17) | [source](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526) |
| `RSIE-5623e754` | sop3-drift-evidence-memory-2026-12-09 | DG | all 11 hypotheses on both salts incl. vs 4x compute; the update rule is human-designed and shared structure is built in | rule-mapped from census classification (… | [source](https://clawx.click/evidence/sop3-drift-evidence-memory-2026-12-09/) |
| `RSIE-5a295b1a` | sop6-safe-self-notes-2026-12-09 | G | real model (claude-haiku-5-5); safe note policy is human-designed | rule-mapped from census classification (… | [source](https://clawx.click/evidence/sop6-safe-self-notes-2026-12-09/) |
| `RSIE-75775a6e` | e172-self-improved-process-2026-11-24 | AC | system-selected improvement policy beat its own earlier policy (+0.067) and a random policy, replicated (+0.077); designed policy space, deliberately weak start, no equal-trial random-search control | rule-mapped from census classification (… | [source](https://clawx.click/evidence/e172-self-improved-process-2026-11-24/) |
| `RSIE-9593053b` | Third-order meta-research, competing lineages, and collective routing | ACI | two meta steps from an operator-declared ladder, both salts; third order plateaus | rule-mapped from census classification (… | [source](https://clawx.click/evidence/iop2-meta-research-2026-11-29/) |

## What is missing, per claim

- `IMPROVER-1`: self-caused (S4/P2); repeated loop (P1, level 6); independent outside evaluation
- `RSIE-5623e754`: all 11 hypotheses on both salts incl. vs 4x compute; the update rule is human-designed and shared structure is built in
- `RSIE-5a295b1a`: real model (claude-haiku-5-5); safe note policy is human-designed
- `RSIE-75775a6e`: system-selected improvement policy beat its own earlier policy (+0.067) and a random policy, replicated (+0.077); designed policy space, deliberately weak start, no equal-trial random-search control
- `RSIE-9593053b`: two meta steps from an operator-declared ladder, both salts; third order plateaus
