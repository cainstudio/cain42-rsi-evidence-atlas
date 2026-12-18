# IMPROVER-2

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Class 6: FAILED OR CONTRADICTED** (hand audit (b1993f, 2026-12-18) of the run files published in research/IMPROVER-2; re-run output identical)

- **study:** IMPROVER-2 self v non-self edits
- **repository:** https://github.com/cainstudio/cain42-rsi-evidence-atlas
- **commit:** 03e0cd7
- **evidence url:** https://github.com/cainstudio/cain42-rsi-evidence-atlas/tree/03e0cd7/research/IMPROVER-2
- **mechanism:** A
- **result:** self-directed meta-search changed no policy: E_SELF-D_HAND 0.00, E_SELF-F_HILL +1.47 (95% CI -1.80 to +4.44, p 0.40); every successor product identical to I0 (deltas 0.00); G1-G0 -0.61 (p 0.82), G2-G1 0, G3-G2 0; short v long rounds inconclusive at matched budget
- **controls:** I0, HAND, hill-climb and random meta arms; matched meta budget M=40; W=16 worlds, B=500, base seed 9001
- **independent verification:** none; same session wrote, ran and scored it. Re-run 18 Dec 2026 (b1993f): output identical apart from four wall-clock lines
- **limitations:** bounded numeric-policy toy domain; deviations from the plan: seeds 9001 not 7001+, one scorer not two, no Holm correction, arms A-G not A-E, code edited after the plan and not hash-frozen
- **verdict:** failed: no causal self-improvement, no better successor, no compounding
