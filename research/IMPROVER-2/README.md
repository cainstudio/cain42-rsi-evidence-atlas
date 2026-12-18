# CAIN-42 — IMPROVER-2 / Successor Experiment (Recursive Improver Evolution)

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED  
**Date:** 2026-12-17

This repository publishes the **actual, reproducible evidence** for the IMPROVER-2 attempt to (1) causally test self-directed improvement, (2) build a successor improver, and (3) test generational compounding — built on the frozen IMPROVER-1 baseline.

## Honest outcome (no promotion)
- **IMPROVER-1 preserved (verified):** solver gains real (S1/S2 supported, both scorings); causal self-improvement / better-successor-improver / compounding **NOT supported** (P1 borderline/disagree; P2/S4/S6 negative). See `AUDIT_IMPROVER1.md` and `baseline_improver1/`.
- **IMPROVER-2 run (this repo, fresh seeds, preregistered):** short-vs-long inconclusive under matched budget; self-directed meta produced **no policy change** and **no gain** over matched non-self controls; all successor products collapsed to baseline I0; generations G2/G3 identical to G1 (no compounding). See `RESULTS_IMPROVER2.md` and raw `exp2/run_W16_B500_s9001.txt`.
- **Qualification:** Level 5/6/7/8 **NOT ESTABLISHED**. No causal RSI advantage. No IMPROVER-3. No generational compounding.

## What is here
- `RESULTS_IMPROVER2.md` — full results, causal deltas, economics, caveats, next decisive experiments.
- `IMPROVER2_PREREG.md` — preregistration (hypotheses/arms/rules) written before interpretation.
- `AUDIT_IMPROVER1.md` — IMPROVER-1 baseline audit (hashes verified).
- `exp2/experiment.cpp` + `exp2/*.h` — exact harness/engine; `exp2/run_W16_B500_s9001.txt` — raw run.
- `v2/` — engine source used (core/domains/sealed/meta).
- `baseline_improver1/` — frozen IMPROVER-1 verdicts/tests/locks (self-contained reference).

## Reproduce
```bash
cd exp2
g++ -O3 -std=c++17 -Wall -o experiment experiment.cpp
./experiment 16 500 9001 | tee run_repro.txt
```
(Deterministic given same compiler/libc; small numeric-policy toy domain. Single-machine, same-session authorship — **not** independent external replication.)

## Blocker disclosed
The requested RSI-SO-2 / `cain-42-meta-evolution-2026-12-12` baseline was **not present** on the execution machine and could not be fetched (no web tool in-session), so RSI-SO-2 reproduction / GENESIS_BASELINE_001 was **not** executed here. This is reported, not faked.

## Caveats / non-claims
Toy numeric-policy domain; small N; noisy meta-signal; no external replication; no neural/LLM agent. No AGI claim. No RSI compounding claim. Negative/null results preserved.
