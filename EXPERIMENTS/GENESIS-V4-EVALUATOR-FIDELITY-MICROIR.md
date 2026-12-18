# GENESIS-V4-EVALUATOR-FIDELITY-MICROIR

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Class 4: RELATED BUT NOT RSI** (hand audit (root-22, 2026-12-18); see research/EVALUATOR-FIDELITY/RECHECK_2026-12-18.md)

- **study:** Evaluator fidelity on the real micro-IR gate: hiding evaluation splits (pilot)
- **repository:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY
- **commit:** 7e6d7ee
- **evidence url:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7eecb24c617d9f931a53bf89814a5fbd279d/genesis-v4-20261217/evaluator-fidelity-microir
- **mechanism:** H
- **mechanism changed:** none: four selection gates hide 0 to all evaluation splits; accepted programs re-checked against the full gate
- **result:** false-positive rate: full 0%, test hidden 0%, train only 85.7% (6 of 7), no check 100%; independent gate re-implementation and ops.evaluate disagree on 0 cells
- **controls:** full gate; independent re-implementation of the gate
- **independent verification:** none outside; root-22 rescored the 96 raw rows on 18 Dec and matched the published table exactly; the run itself was not repeated
- **limitations:** pilot, 2 seeds x 12 tasks; one true solve, so the test-hidden result is weak
- **verdict:** weaker gates are exploited as expected; the test-hidden gate showed no inflation in this small pilot; evaluation safeguard result, not RSI
