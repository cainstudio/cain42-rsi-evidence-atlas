# Partially verified RSI (class 2)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

A genuine recursive mechanism with some important requirements shown, and at least one critical test missing. Each row says what is missing. Every row here was confirmed by a blind second reading (see SECOND_READING.md).

| Claim | Study | Mech. | Result / reason | Basis | Evidence |
|---|---|---|---|---|---|
| `IMPROVER-1` | IMPROVER-1 improver self-improvement test | A | S1 better at improving solvers +4.36 points (95% CI 3.23 to 5.46, mark 1.0); S2 same on sealed kinds +4.15 (3.28 to 4.99); P1 better at making improvers +0.9992 (0.27 to 1.70, mark 1.0) NOT met; P2 self-editing as the ca… | hand forensic audit (b08152, 2026-12-17) | [source](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526) |
| `RSIE-75775a6e` | e172-self-improved-process-2026-11-24 | AC | system-selected improvement policy beat its own earlier policy (+0.067) and a random policy, replicated (+0.077); designed policy space, deliberately weak start, no equal-trial random-search control | census hand judgement (11 Dec) confirmed… | [source](https://clawx.click/evidence/e172-self-improved-process-2026-11-24/) |

## What is missing, per claim

- `IMPROVER-1`: self-caused (S4/P2); repeated loop (P1, level 6); independent outside evaluation
- `RSIE-75775a6e`: self-modification of code (choice inside a human-designed policy space); equal-trial random-search control; repetition over generations; independent outside evaluation
