# ROUNDS-1 (development run): publication note (18 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

External verification so far: **Amanda** (signed, paid offline review; a review, not a re-run) · **Darla Brown** (signed, self-declared independent reproduction of the frozen KSR-81R engine, 14 of 14 main checks). Neither covered this study; it is an **internal study** by CAIN team agent sessions. **Independent scientific replication of RSI: not obtained.**

Published 18 Dec 2026 with the project owner's approval. **Development only: nothing was frozen, 8 seeds (7301–7308).** Files are copied unchanged from the 17 Dec work folder; the compiled binary is left out.

## Question
Do many short checked rounds beat one long run by the same original improver at equal total episodes (15,200), or do they only repair the original's habit of measuring its start once on 8 episodes?

## Result (from `ANALYSIS_OUTPUT.txt`, regenerated 18 Dec with `python3 -I analyse.py dev_73*.txt`)
| Arm | Practised kinds, diff v long [95% bootstrap] | Held-out kinds, diff v long |
|---|---|---|
| rounds8 | +2.70 [+0.98, +4.50] | +1.89 [+0.66, +3.02] |
| long.recheck (one long run that rechecks its start) | +3.65 [+1.30, +5.38] | +2.00 [−0.14, +3.79] |
| long.start200 | −1.16 [−4.39, +1.89] | −0.83 [−3.24, +1.27] |

By the study's own rule ("if rounds8 beats long but not long.recheck: a repair, not a method"), the rounds gain is **a repair of the start-measurement habit, not a new method**. The full-scale test in IMPROVER-2 ([`../IMPROVER-2/`](../IMPROVER-2/)) also found short rounds inconclusive at matched budget.

## Limits
- 8 development seeds, no preregistration, no second scorer.
- The "sealed" kinds (`sealed.h`) were scored in this development run, so they are no longer untouched for later studies. The same `sealed.h` (SHA-256 `899028b4…`) is already public in `CAIN-42-PROJECT-GENESIS-INFINITY`.
- Rebuild: `g++ -O3 -std=c++17 -o rounds rounds.cpp`; command-line arguments are read in `main()` of `rounds.cpp`.
