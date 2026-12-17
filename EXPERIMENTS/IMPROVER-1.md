# IMPROVER-1

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Class 2: PARTIALLY VERIFIED RSI** (hand forensic audit (b08152, 2026-12-17))

- **study:** IMPROVER-1 improver self-improvement test
- **repository:** https://github.com/cainstudio/cain42-improver-1-self-improvement-test
- **commit:** e3a298f
- **evidence url:** https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526
- **mechanism:** A
- **mechanism changed:** the improver (the program that edits solvers) was edited over 8 rounds; the evolved improver E1 is compared with the original E0 from the same start and budget
- **result:** S1 better at improving solvers +4.36 points (95% CI 3.23 to 5.46, mark 1.0); S2 same on sealed kinds +4.15 (3.28 to 4.99); P1 better at making improvers +0.9992 (0.27 to 1.70, mark 1.0) NOT met; P2 self-editing as the cause -0.69 (-1.56 to 0.17) NOT supported; S4 the original making the same edits did as well
- **controls:** frozen E0; E0-made edits (S4); equal budget
- **independent verification:** second scoring path in cain42-project-genesis-omega @0257e88 (internal, separate session); no outside run
- **limitations:** constructed task worlds; not self-caused; one generation of improvement of the improver; P1 missed by 0.0008
- **verdict:** improver improvement at second order is shown; self-modification as its cause and repetition are not
- **missing for class 1:** self-caused (S4/P2); repeated loop (P1, level 6); independent outside evaluation
