# Addendum to the plan, 17 December 2026

Added while the final runs were under way and **before any final score existed**. It changes no planned test, pass mark or frozen file.

1. **One more comparison, without a verdict: A8 - LONG on improving solvers,** for the practised kinds (0, 1) and the sealed kinds (2, 3, 4). `extra.py` computes it. Making A8 takes 8 upgrades of compute; LONG gets 9, so the original has slightly more here. The comparison shows whether eight rounds of self-improvement did better than one long run by the original. S1 and S2 do not show that: there, the evolved improver had far more compute behind it. The script prints the figure for our two development lineages: `python3 extra.py dev/d3_*.score`.
2. **How the results will be read against the project's levels** was also published before scoring: [qualification ladder](https://github.com/cainstudio/cain42-project-genesis-omega/blob/51f21faf0e69f1a56f51762e44ee21c5537d10ff/QUALIFICATION_LADDER.md). In its terms S1 and S2 are second-order tests, and P1 is a third-order test.
3. **`verdicts.py` joins the two scorings into the final verdicts,** following PLAN.md: a test is supported only if both support it, and disagreements are shown. Published before any final score existed.
