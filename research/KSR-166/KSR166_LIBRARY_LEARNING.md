# KSR-166 — CAIN-43 library-learning loop

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Question

Can the synthesis engine (CAIN-43) **learn reusable sub-programs** from solved tasks and
reuse them to solve NEW tasks with smaller programs? This is "learn reusable
abstractions" — the next capability up the RSI ladder from solver improvement.

## 2. Mechanism (synthesize → cache → reuse)

1. Synthesize solutions for four training tasks (`sum_all`, `is_sorted`, `second_max`,
   `fib_list`) with base primitives.
2. Extract every proper sub-expression of composite type (size ≥ 2) from those solutions
   as a reusable abstraction (a zero-argument primitive over the bound input `x`).
   → 7 abstractions learned.
3. For each held-out task, synthesize twice — base-only and base+library — and record the
   minimum program size at which a solution is found.

## 3. Result (seed 20261217)

| held-out task | base min size | library min size | outcome |
|---|---|---|---|
| `third_max` | 6 | **3** | HELPED (reused `rev(sorted(x))` abstraction) |
| `is_descending` | 3 | 3 | no help (already size 3 from base prims) |
| `second_smallest` | 4 | **3** | HELPED (reused `sorted(x)` abstraction) |

The library reduced the synthesis size for 2 of 3 held-out tasks. This is a real, if
bounded, demonstration of learning reusable abstractions that transfer to new tasks.

## 4. Honest boundaries

- The abstractions are **structurally extracted** (sub-tree caching) from solved programs,
  not invented. This is library learning / program reuse, not primitive invention.
- It is a **solver-level** capability (Level 0), not improver improvement, second-order
  RSI, or compounding. No status changes.
- The 1 no-help case (`is_descending`) shows the effect is limited to tasks that genuinely
  share sub-structure with the training solutions.

## 5. Reproduction

```bash
cd research/KSR-166
python3 -I ksr166_library_learning.py   # -> ksr166_library_learning_results.json
```
