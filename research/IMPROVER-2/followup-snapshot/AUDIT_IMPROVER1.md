# IMPROVER-1 Audit (preserved baseline for IMPROVER-2)

Source: `/root/cain-work/improver1-source` (git `e3a298f`, origin cain42-improver-1-self-improvement-test)
Frozen/locked: `FROZEN.sha256` verified OK; `results/LOCKED.sha256` hash matches LOCK.md (`01c1ee03...`).
Independent rescore locked at commit `be53bed` (per LOCK.md).

## Preserved artifacts
- Baseline improver: `I0()` in `meta.h` (4-instruction hill climber: BEST,TWEAK1,EVAL,REPLACE; cap 2, caution 0).
- Hand-written stronger improver: `HAND()` in `meta.h` (10-instruction policy; used as C1 sensitivity check only).
- Frozen code: `core.h domains.h sealed.h meta.h lineage.cpp score.cpp tests.py check.py verify.sh tamper_test.sh`.
- Original thresholds/plan: `PLAN.md` (frozen 2026-12-17T01:52:09Z). Primary P1/P2; secondary S1-S6; gate C1.
- All 24 lineages (seeds 5001-5024): `results/raw/*.txt`, `results/scores/*.score`, `results/independent/*.score`.
- Both scoring programs/outputs: local `results/TESTS.txt` + independent `results/TESTS_INDEPENDENT.txt` (and reviews/rescore in genesis-omega repo per README).
- Failure recorded: `dev/d2_NOTE.txt` (stuck start-score bug), ADDENDUM correction (check cost not counted in A8-vs-LONG comparison).

## Verified outcomes (both scorings required)
- Supported: C1 (+1.89/+2.13) gate passes; S1 (+4.36/+5.13) evolved better at improving solvers; S2 (+4.15/+4.07) transfers to sealed kinds.
- NOT supported (causal/second-order gap): P1 (+1.00/+1.31) misses joint criterion (our scoring below 1.0 mark); P2 (-0.69/-0.51) self-improvement not the cause; S4 (-0.15/+0.36) self-improvement not better than original doing same edits; S6 (-0.18/+0.24) no beat over original given all compute; S3/S5 borderline/disagree.
- Interpretation (preserved): second-order gain exists; recursive self-improvement NOT shown as cause; original+same compute/edits matched or beat on improver-making (P2/S6).

## Gaps IMPROVER-2 must close
1. Causal attribution: isolate self-directed improvement from ordinary/automated optimization under matched compute/intervention/data/eval.
2. Short-round hypothesis: test 1 long run vs K short independently-checked rounds (and short rounds with feedback) at matched total trials; control the "lucky start-score" confound noted in d2/ADDENDUM.
3. Second-order target: select/evaluate for "makes better improvers" (P1 target), not only solver gain.
4. Successor: IMPROVER-2 must produce IMPROVER-3 and beat IMPROVER-2 on improver-making under matched budget on fresh seeds.
5. Independence: separate scorer/program/seed commitment before score reveal; no threshold changes post-hoc.
