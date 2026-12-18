# LSD-ENGINE — Large-Scale Discovery & Recursive-Improvement Engine (development)

**Classification: DEVELOPMENT RESULT. Not a confirmatory RSI claim.**

> **Snapshot note (added 18 Dec 2026):** this page describes LSD-ENGINE at commit `e34b591`. Later development results (L2 and L3 **PARTIAL**, B5 PARTIAL, B6 PASS on B5's bottlenecks, B7 NULL) are recorded in [R-15 of the evidence register](../RSI_EVIDENCE_REGISTER.md). Where the two differ, R-15 is the current entry.

Source: [`cainstudio/cain42-lsd-large-scale-discovery`](https://github.com/cainstudio/cain42-lsd-large-scale-discovery) (commit `e34b591`, 18 Dec 2026).

## What it is

A new sibling engine to the frozen KSR-81R confirmatory engine. It targets the
*specific* limitation the mandate calls out: KSR-81R searches a small, flat
micro-IR space (4 skeletons, ≤2-stage composition, a 7-lever meta-improver).
LSD-ENGINE replaces that with:

- a typed functional LIR with named functions, a call graph, and arbitrary-depth
  composition;
- a **measured** complexity ladder (L1→L4 by required composition depth), with
  solvability *and* separation verified exhaustively up to depth 2;
- a structured, versioned discovery memory (library + mechanism credit) that
  actively steers and composes into future candidates;
- a three-level improver (solver strategy → improver → meta-improver) with an
  inheritance ledger and exact eval-ops accounting.

The base vocabulary (~70 list/integer operators) is **human-designed and
disclosed**. The engine claims as *discovery* only (a) novel multi-stage
compositions, (b) reusable library functions, and (c) procedure changes. No
human primitive is presented as autonomous invention.

## Results (18 Dec 2026, 6 arms × 3 generations × 3 seeds)

Held-out solve rate (capability), mean over seeds, budget 3000 eval-ops/task:

| arm | gen1 | gen2 | gen3 |
|---|---|---|---|
| FULL_RECURSIVE (library + improver + meta + inherit) | 0.571 | 0.524 | 0.524 |
| NO_IMPROVER (library, frozen strategy) | 0.571 | 0.571 | 0.571 |
| NO_INHERITANCE (library, reset each gen) | 0.429 | 0.286 | 0.286 |
| RANDOM_MODIFICATION (unvalidated mutations) | 0.381 | 0.381 | 0.333 |
| FROZEN_BASELINE (no library, no improver) | 0.143 | 0.143 | 0.143 |
| NO_LIBRARY (no library, improver) | 0.048 | 0.000 | 0.000 |

Full generation-by-generation rows, exact compute, and the naive-improver study
are in the repo's `evidence/` and `results/` directories.

## What it shows, honestly

1. **Learning causes a real, causal improvement (first-order, L1).** At equal
   compute, library-enabled arms solve ~0.52–0.57 of held-out tasks vs
   ~0.00–0.14 without the library. The held-out L4 tasks
   (`count_above_mean`, `max_dev_from_mean`, `count_distinct_above_mean`) are
   *unsolvable* without reusing discovered `mean`/`distinct`. This is a ~4×
   effect against no-learning controls, on tasks never used for improvement.
2. **The recursive improver does not improve capability.** FULL_RECURSIVE
   achieves the same held-out rate as NO_IMPROVER while spending ~5× more
   compute on improver/meta probe evaluations. The improver's adopted changes
   alter efficiency, not solve rate.
3. **The improver is unreliable at finding the one improvement that matters.**
   From a naive default (`use_library=False`), the improver discovered
   `use_library=True` in only 1–2 of 6 seeds; it frequently commits to weaker
   levers first. Diagnosis: its probe set (L3 tasks) does not exercise the L4
   capability that library reuse unlocks, so it cannot see the value of the
   high-value lever.
4. **Inheritance matters** (reset-each-gen is worse than accumulate), and
   **random modification is worse than a frozen strategy**.
5. **No compounding.** Held-out rate is flat across generations; the
   meta-improver never adopted a change.

## Six-level ladder mapping

| L1 solver improvement | **DEMONSTRATED** (learning, ~4×, with no-learning controls) |
| L2 improver improvement | **NOT ESTABLISHED** (improver does not beat frozen default) |
| L3 second-order | **NOT ESTABLISHED** (meta-improver never adopts) |
| L4 generational | **NOT ESTABLISHED** (flat) |
| L5 compounding | **NOT ESTABLISHED** |
| L6 transfer | **NOT ESTABLISHED** (same list-processing domain only) |

## Reproduce

```bash
git clone https://github.com/cainstudio/cain42-lsd-large-scale-discovery
cd cain42-lsd-large-scale-discovery
PYTHONHASHSEED=0 python3 -m cain.lsd.verify        # ladder + curriculum + learning effect
PYTHONHASHSEED=0 python3 -m cain.lsd.experiment --seeds 0,1,2 --gens 3 --workers 1 --out results/run
```

Standard library only. No network, no API keys, no third-party packages.
