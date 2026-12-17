# Generalization and transfer

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

| Claim | Transfer tested | Held-out checked by function/behaviour? | Result |
|---|---|---|---|
| IMPROVER-1 S2 | sealed task kinds | sealed by the plan | +4.15, holds |
| SEQREC-1 H8 | a field never practised (same OEIS sequence world) | different sequences | x1.61, holds (near transfer) |
| CIE-1 T4 | unseen domain (grids) | constructed | +14.8, holds; T11 −2.9 where tasks share nothing |
| GENESIS-INF-1 | 11 unseen functions, near and far | yes (catalog twin removed) | near: G1 0.567 v G0 0.333 (equal to shuffled); far: no change |
| RSI-SO-2 (12 Dec) | "held-out" tasks | **no**: 3 are twins of development tasks | not established |
| V8 EXTERNAL-8 | tasks written outside the project (OEIS, Hacker's Delight) | yes | −0.008 / +0.016, not reliable |
| V11 | 217 outside tasks | yes | 195 v 188, not supported |

**Summary:** near transfer within a constructed world is shown; transfer to task families written outside the project is not.

**Method.** Unseen means checked by normalised code and by behaviour on random inputs against every development task (`VERIFIERS/genesis_verify.py`, contamination check). Task IDs alone are not accepted.
