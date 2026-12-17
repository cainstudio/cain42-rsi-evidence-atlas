# KSR-146 — causal ablation results

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Status: NO EXECUTED ABLATIONS EXIST

KSR-146 is a design-and-infrastructure mandate; it does **not** authorize running the new mechanisms.
This document therefore records what *will* be ablated and how, and the one ablation-relevant result
already available from SELFMOD-1.

## The only ablation-relevant data available now (SELFMOD-1, already run)

SELFMOD-1's arm set *is* a causal ablation of its single improver:
- SELF_MOD vs RANDOM_EDIT: isolated whether self-chosen edits matter → **no** (both 0.1417/0.1667, null).
- SELF_MOD vs SHUFFLED: isolated whether edit *content* matters → **no** (null).
- SELF_MOD vs EXTRA_SEARCH: isolated whether compute explains the gain → **no** (null, but compute equal).
- SELF_MOD vs MEMORY_ONLY: isolated whether memory explains it → **no** (null).
- Result: **no ablation effect was causal** — consistent with the NOT ESTABLISHED verdict.

## Planned ablation matrix (Phase 4, not executed)

Each new mechanism (A–J) has a control and an "off" ablation (e.g. ABL_NO_HISTORY, ABL_K1 in ITI-1's
style). Results will be recorded here only after an authorized run, with: effect, CI, equal-compute
confirmation, and negative-result preservation. Until then every cell is NOT TESTED.

## Why this file exists with no results

To make explicit that KSR-146 does not fabricate causal evidence. A result here means a controlled run
happened; its absence means none did.
