# RSI mechanism taxonomy

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Each claim carries one or more mechanism letters (`mechanism` field). For rule-mapped rows they are assigned by keywords; for hand-audited rows, by hand. The letters are **never** summed into one score.

| Letter | Mechanism | Counts as recursive only if… | Typical trap |
|---|---|---|---|
| A | Improver self-improvement | the modified improver beats its frozen self **and** an improver the frozen one edited, at equal compute | a better solver mistaken for a better improver |
| B | Inventor self-improvement | the changed inventor finds more new, useful parts on unseen tasks than the frozen inventor and random modification | more proposals without more verified inventions |
| C | Search improvement | the search **procedure** changes and beats extra compute | reordering a fixed space (INF-1) |
| D | Experiment-design improvement | better experiments lead to better later improvements | a fixed active-learning rule |
| E | Learning/training improvement | the training **procedure** improves, not only the data | more self-made data |
| F | Architecture/algorithm improvement | the change improves later improvement, not only today's score | a better static architecture |
| G | Memory and inheritance | the inheritor improves **faster**, not only starts higher | inherited answers |
| H | Evaluation/verification improvement | the trusted outside anchor stays independent of the optimiser | the optimiser grading itself |
| I | Generational improvement | each successor is a better improver than its parent, repeatedly | N generations run ≠ N generations improved |
| J | Cross-domain improvement | the gain holds in task families never used in development, checked by function and behaviour | different task IDs, same functions |

## Classes

1 verified bounded RSI · 2 partially verified RSI · 3 supporting mechanism · 4 related, not RSI · 5 inconclusive · 6 failed or contradicted · 7 untested or blocked. Class definitions are given at the top of each class page (for example [VERIFIED_RSI_RESULTS.md](VERIFIED_RSI_RESULTS.md)). Rule-mapped rows are never placed above class 3.

## Ladders

The public 8-level ladder (`cain42-project-genesis-omega` @ `51f21fa`) and the RSI proof mission's levels 0–5 (`cain42-recursive-self-improvement-proof` @ `73aeb88`, fixed before any IMPROVER-2/SELFMOD-1 result) both apply. Mapping of the later requests:

| Request's level | Means | Maps to | Standing 17 Dec |
|---|---|---|---|
| L0 / A | reproducible capability improvement | proof L0 | met in constructed worlds |
| B | learning from experience | proof L0 | met (SEQREC-1, CIE-1) |
| L1 / C | the improver improves itself | proof L1 | **not met** (IMPROVER-1 not self-caused) |
| L2 / D–E | a better improver makes a better successor improver | proof L1–L3 | not met |
| L3 / F | repeated over generations | proof L3 | not met |
| L4 | transfer to unseen families | proof L4 | not met |
| L5 / G | independent researchers reproduce | proof L5 | not met for any RSI result |
| L6 | broader generality | 8-level ladder 8 | not met |
