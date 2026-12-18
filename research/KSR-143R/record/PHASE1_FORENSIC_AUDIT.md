# KSR-143 phase 1 — forensic audit of the bounded-RSI record (2026-12-08)

Read-only audit of the sealed records. Nothing re-executed yet. Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.

## What holds up (first-order mechanisms)

| study | mechanism | result | strength |
|---|---|---|---|
| KSR-20 | diagnosis-guided improver genome (`shared,4,2`) | sealed train 0.606 vs frozen 0.407; transfer 0.329 vs 0.211; not below a 2x-compute control (0.587) at 25.7% of its evaluations | strongest clean positive; 96 worlds, 2 salts |
| KSR-92 | reusable class-level structure (low-degree polynomial) | held-out cost 0.153 vs 1.0 with no sharing (CONFIRMED); invariance learning CONFIRMED | positive vs a weak control only |
| E141 (live) | config-level search on integer sequences | 21 accepted improvements up to 2026-12-04, then 0 in ~19,000 candidates | stalled by a saturated acceptance test (KSR-136 tests the repair) |

## What failed or is null (second-order and compounding)

- KSR-20 meta-step (choose the improver by one-generation development score) chose the worse genome in most worlds; no compounding; causal memory = shuffled memory. Bottleneck stated: **the selection signal**.
- KSR-92: vs strong per-task search INFORMATIVE_NULL; vs human-designed shared model INFORMATIVE_NULL; second-order vs frozen INFORMATIVE_NULL; compounding vs compute-matched INFORMATIVE_NULL; cross-domain UNDERPOWERED.
- Consistent with PRS-1, META-1, IOP-2, ORG-1, CLW, KSR-34, KSR-113..116K: no replicated second-order gain.

## KSR-81R — headline needs re-examination before any reuse

KSR-81R reports 14/14 Holm-passed contrasts, including "beats 2x and 3x compute". Its own arm table shows:

- `COMPUTE_MATCHED_NONRECURSIVE` invents **24.8** primitives (FULL: 17.5) yet scores **0.388** overall, below `FROZEN_META` (0.530) that used half the compute. `LARGER_BUDGET_NONRECURSIVE` invents 31.1 and scores 0.474. More compute and more inventions giving a *lower* score than the frozen arm suggests the non-recursive controls are structurally handicapped rather than outperformed.
- `HUMAN_DESIGNED_META` beats `FULL_RECURSIVE_META` (0.767 vs 0.726; transfer 0.630 vs 0.593) at **6,560 vs 26,715** evaluation ops. The strongest mechanism in that study is the hand-designed one.
- Failure-memory ablations are null (`NO_FAILURE_MEMORY` 0.728, `SHUFFLED` 0.748 vs FULL 0.726).

KSR-81R's P7/P8 ("beats compute-matched/larger budget") and P13 (compounding) should not be cited as evidence of recursive improvement; see the code inspection below.

## Implication for KSR-143

The reproducible foundation is **first-order**: the KSR-20 diagnosis improver and KSR-92 class reuse. The stated bottleneck across studies is the **selection signal** (how a candidate improver is judged), which is also what stalled E141. KSR-136 (running) tests exactly that repair on the live engine's lineage. KSR-143 phase 2 should (1) reproduce KSR-20 from its frozen package on fresh salts, (2) run KSR-81R's missing control, and (3) test a cross-fitted selection signal on KSR-20's improver choice, under matched compute.

## Update: KSR-81R control inspected (code, read-only)

`cain/ksr81r/engine.py` lines 518-524: at the start of **every generation**, the arms
`COMPUTE_MATCHED_NONRECURSIVE` and `LARGER_BUDGET_NONRECURSIVE` reset `library`, `lifted_schemas`,
`failure_memory` and `meta_proc` to empty/default. They therefore cannot accumulate first-order
knowledge at all. They are **no-inheritance** controls with extra budget, not "same knowledge, more
compute" controls. That explains why they score below `FROZEN_META` (which keeps its library).

Consequence: P7, P8 and P13 compare "recursive meta + inheritance" against "no inheritance". They do
not isolate a second-order gain. The control that would — `FROZEN_META` (library kept, meta frozen)
at the same total evaluation ops as `FULL_RECURSIVE_META` (~26.7k vs 12.5k) — was not run.
`HUMAN_DESIGNED_META` still beats `FULL_RECURSIVE_META` (0.767 vs 0.726) at a quarter of the ops.

Phase 2 will run that missing control on fresh seeds, and reproduce KSR-20 from its frozen package.
