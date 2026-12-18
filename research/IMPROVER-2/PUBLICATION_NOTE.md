# IMPROVER-2: publication note (18 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

External verification so far: **Amanda** (signed, paid offline review; a review, not a re-run) · **Darla Brown** (signed, self-declared independent reproduction of the frozen KSR-81R engine, 14 of 14 main checks). Neither covered this study; it is an **internal study** by CAIN team agent sessions. **Independent scientific replication of RSI: not obtained.**

Published 18 Dec 2026 with the project owner's approval ("put more RSI evidence on github"). The files were prepared on 17 Dec 2026 in a local folder (`improver2-evidence-publish`) but never pushed until now. They are copied unchanged, except that its old `SHA256SUMS` (which listed itself) is replaced by this folder's `SHA256SUMS.txt`.

## Result (negative)
IMPROVER-2 tested whether the evolved improver from IMPROVER-1 improves itself better than equal non-self edits, can build a better successor (IMPROVER-3), and compounds over generations. **None of these was demonstrated.** Self-directed meta-search changed no policy; every successor collapsed to the baseline; G2 = G3 = G1. Short rounds v one long run: inconclusive at matched budget. Details: [`RESULTS_IMPROVER2.md`](RESULTS_IMPROVER2.md).

## Re-run on 18 Dec 2026
`exp2/experiment.cpp` was recompiled (`g++ -O3 -std=c++17`) and run as `./experiment 16 500 9001`. Its output equals `exp2/run_W16_B500_s9001.txt` line for line, except four wall-clock lines.

## Deviations from the preregistration (`IMPROVER2_PREREG.md`, file time 11:12 UTC 17 Dec; run about 11:52 UTC)
- Seeds: the plan says fresh seeds 7001+; the run used base seed 9001 (also unused before).
- The plan names two scorers (Track 1 and a Track 2 shadow) and Holm correction; the run reports one scoring stream with bootstrap CIs and sign-flip p-values. Holm was not applied. Every primary claim failed anyway, so no conclusion depends on this.
- Arms: the plan lists A–E; the run uses A–G (adds hill-climb and random meta controls).
- The code was not hash-frozen before the run; `exp2.cpp` was last edited at 11:53, after the plan.

## Also here
`followup-snapshot/`: the later work-in-progress snapshot (development probes, power/spread notes, a draft plan, and a pilot harness that crashed). It is **not evidence** of any gain. Its README mentions logs in `results/pilot_smoke/`; that folder was empty and is not included.

## Left out
`baseline_improver1/README_IMPROVER1.md` was a byte-identical copy (SHA-256 `cf94e178…`) of the IMPROVER-1 README. Its relative links only work in its own repository, so read it there: [cain42-improver-1-self-improvement-test @ e3a298f](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/blob/e3a298f/README.md).
