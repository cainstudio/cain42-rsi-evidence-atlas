# GENESIS-V3-EVALUATOR-FIDELITY

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Class 4: RELATED BUT NOT RSI** (hand audit (root-22, 2026-12-18); see research/EVALUATOR-FIDELITY/RECHECK_2026-12-18.md)

- **study:** Evaluator fidelity under optimization: a visible scorer with a gaming knob (synthetic toy)
- **repository:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY
- **commit:** 7e6d7ee
- **evidence url:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7eecb24c617d9f931a53bf89814a5fbd279d/project-genesis-v3-2026-12-17/exp3-evaluator-fidelity
- **mechanism:** H
- **mechanism changed:** none: the scorer an optimiser selects on is varied (protected, visible with shortcut 0.25, frozen independent, vulnerable with shortcut 1.5)
- **result:** visible arms inflate the apparent score by the shortcut strength (+0.256, +1.49) with every run inflated by more than 0.05; protected and frozen arms +0.008; real gain the same in every arm (+0.12)
- **controls:** protected-scorer arm; frozen independent scorer; 200 runs x 200 steps per arm
- **independent verification:** none outside; root-22 re-ran it on 18 Dec: headline reproduced, raw rows not byte-identical because seeds use Python's per-process string hash
- **limitations:** synthetic 8-dimension toy; plan written in the code, not published first; footer of its results file carries a bare zero counter
- **verdict:** an optimiser exploits a visible scorer; evaluation safeguard result, not RSI
