# IMPROVER-2 causal / generational follow-up (evidence snapshot)

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED  
**Date:** 2026-12-17 (UTC)  
**Scope:** bounded numeric-policy improver domain inherited from IMPROVER-1 (not neural/LLM agents).

This repository publishes the **honest work-in-progress evidence** for the requested IMPROVER-2 → IMPROVER-3 causal/generational campaign. It does **not** claim Level 5–8, causal RSI, or generational compounding.

## 1) Preserved IMPROVER-1 baseline (verified, not rewritten)

- Baseline source (frozen): https://github.com/cainstudio/cain42-improver-1-self-improvement-test (git `e3a298f`).
- Local audit: [`AUDIT_IMPROVER1.md`](AUDIT_IMPROVER1.md).
- Frozen code copied verbatim for reference: `src/core.h domains.h sealed.h meta.h` (matches IMPROVER-1 frozen files).
- IMPROVER-1 locked evidence copies: `evidence/IMPROVER1_{LOCK,PLAN,ADDENDUM,TESTS,TESTS_INDEPENDENT,COST,FROZEN.sha256}.md/txt`.

**IMPORVER-1 verified reading (both scorings):** C1/S1/S2 supported; **P2/S4/S6 NOT supported** (self-improvement not the cause; original+equivalent edits/compute matched or beat on improver-making); P1/S3/S5 disagree across scorings. Therefore causal self-improvement and generational compounding were **not established** by IMPROVER-1.

## 2) What this snapshot adds

- `src/nested.cpp`, `src/noise.cpp` + outputs (`notes/nested.txt`, `notes/noise.txt`): dev probes showing level-2 (improver-making) measurement is noisy/weak and practice-episode noise is large (motivation for a stronger causal design).
- `notes/spread_power.txt` (`src/spread.py`): power/spread analysis — IMPROVER-1 design had limited power; luck-of-upgrade dominates CAP variance.
- `src/improver2_dev_probe.cpp`: earlier dev harness (confounded; **not** causal evidence).
- `src/exp2_pilot_harness.cpp`: attempted prereg-style causal harness (arms/short-vs-long/capability). **Pilot failed (segfault/assert out-of-bounds)**; logs in `results/pilot_smoke/`. No results from it are used as evidence.
- `PREREG_DRAFT.md`: preregistered decision rules / causal design required before any qualifying run.

## 3) What is NOT established (explicit)

- No causal RSI advantage demonstrated (P2-equivalent causal test not passed).
- No IMPROVER-3 successor-improver advantage demonstrated.
- No generational compounding (G0→G1→G2→...) demonstrated.
- No independent external replication. No AGI claim. No Level 5–8 qualification.

## 4) Decisive next experiment (pre-registered before runs)

To cross the boundary the next run must satisfy (see `PREREG_DRAFT.md`):
1. **Arms (matched budget incl. gate/check cost):** A I0 baseline, B I0+ordinary/manual-equivalent edits, C automated/random-search control, D self-directed (improver improves own policy), E equivalent non-self-directed edits.
2. **Short-vs-long (H1):** 1 long run vs K short independently-gated rounds vs K restarts/no-gate controls at matched total trials; report gate cost (controls d2/ADDENDUM lucky-start confound).
3. **Causal claim:** only if D>E and D>B/C on pre-registered threshold, both independent scorers (separately committed seed/code) agree, Holm-corrected, with ablation. Primary target = improver-making (level-2), transfer on sealed d2-d4.
4. **Successor (Level 6 test):** freeze G1 (IMPROVER-2) before eval; require G2 (IMPROVER-3) to beat G1 on improver-making under matched budget on fresh seeds; then G2->G3.
5. **Compounding (Level 7):** repeated generations with positive marginal gains on fresh protected tasks, compute/cost accounting, regressions reported.

## 5) Reproduction / integrity

- IMPROVER-1 frozen hashes: `evidence/IMPROVER1_FROZEN.sha256` (verified in source repo via `sha256sum -c`).
- Pilot failure logs preserved verbatim in `results/pilot_smoke/`.
- No thresholds altered post-hoc; no successful qualifying run exists in this snapshot.

## Files
- `AUDIT_IMPROVER1.md` — baseline audit
- `PREREG_DRAFT.md` — causal/generational preregistration draft
- `src/` — frozen baseline headers + dev/pilot harnesses
- `notes/` — probe outputs / power analysis
- `results/pilot_smoke/` — failed pilot logs (honest negative)
- `evidence/` — copied IMPROVER-1 locked records
