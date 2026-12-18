# KSR-152 — First-order self-improvement benchmark (executable)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · EXTERNAL REPLICATION: 0 / NOT OBTAINED**

## 1. What this is

An executable benchmark for **first-order** self-improvement: does an adaptive
improvement loop (diagnose → hypothesize → modify → evaluate → accept/reject → G1)
raise held-out solve rate at matched compute, and do four controls rule out trivial
explanations? It does **not** test whether the improver itself improves (KSR-154).

## 2. World and task family

A "task" is a hidden program: a chain of `depth` ops (from a 15-op library over small
integer sequences: `rev, sort, neg, add1, sub1, dbl, half, cum, diff, even, pos, uniq,
rot, mod5, sq`). The solver sees ~12 input/output examples and must reconstruct a
matching program within a fixed op-evaluation budget.

The transferable regularity under test is a **non-uniform op distribution**: tasks are
drawn from weighted ops, so a solver that knows the op frequencies finds held-out
programs of the same distribution faster at equal compute.

Frozen seed `20261217`; deterministic (stdlib `random` only); synthetic only.

## 3. The improvement loop

1. **G0** = frozen baseline solver: enumerates candidate programs in shuffled order,
   alphabetical op ranking (no learning).
2. **Diagnose**: count op frequencies over the training task programs.
3. **Hypothesize/modify**: three executable search-strategy changes, each with a
   rationale and a predicted sign:
   - `M1_freq_first` — order candidates by learned op frequency (expect gain).
   - `M2_freq_reverse` — order by *rare* ops first (expect loss).
   - `M3_depth_first` — search short chains first (static heuristic; expect neutral).
4. **Evaluate**: each candidate on training, then validate on held-out.
5. **Accept** only if held-out solve exceeds G0 by > 0.02.

## 4. Results (seed 20261217, 40 train + 40 held tasks, depth 2, budget 700)

| arm | held-out solve | Δ vs G0 | decision |
|---|---|---|---|
| G0 frozen baseline | 0.2500 | — | — |
| M1_freq_first | 0.3042 | +0.054 | ACCEPT |
| M2_freq_reverse | 0.0771 | −0.173 | REJECT |
| M3_depth_first | 0.1854 | −0.065 | REJECT |
| **G1 (freq_first)** | **0.3042** | **+0.054** | — |

**Controls (held-out solve):**

| control | held-out solve | interpretation |
|---|---|---|
| FROZEN_BASELINE | 0.2500 | the thing being improved |
| RANDOM_EDIT (random op re-rank) | 0.0896 | random edits are harmful, not neutral |
| SHUFFLED (learned rank, shuffled) | 0.1583 | the *specific* ordering matters |
| BEST_STATIC (depth-first, no learning) | 0.1854 | a fixed heuristic does not match the gain |
| EXTRA_SEARCH (2× budget = 1414) | **0.4083** | more compute also works — and is larger |

## 5. Honest reading

1. **The adaptive modification is the only arm that beats G0 at equal compute**
   (+0.054). RANDOM_EDIT, SHUFFLED, and BEST_STATIC all fall *below* baseline,
   so the gain is attributable to the learned ordering, not to arbitrary edits,
   meaningless ordering, or a static heuristic.
2. **The gain is real but marginal.** With ~480 binary held-out outcomes, the
   +0.054 delta has a normal-approximation standard error ≈ 0.029 (z ≈ 1.9,
   two-sided p ≈ 0.06). This is suggestive, not decisive. A confirmatory run needs
   a pre-registered sample size and a cluster-aware SE (outcomes within a task share
   a program, so they are not independent).
3. **EXTRA_SEARCH beats the adaptive gain.** Doubling the search budget (700→1414)
   raises held-out solve to 0.408, larger than the +0.054 from the adaptive strategy.
   At this scale, compute is the more effective lever than the specific learned
   ordering. This is reported, not hidden.

## 6. Known simplifications (disclosed)

- The improver observes training **programs** to estimate op frequencies. A fully
  autonomous variant must infer the prior from input/output examples alone; that is a
  KSR-153 (invention) / KSR-154 (meta-improver) concern, not addressed here.
- Held-out uncertainty is a normal approximation over inputs, treating them as
  independent; the true SE is larger due to within-task clustering.
- All tasks are one task family (symbolic op-chains). Transfer across families is
  KSR-156.

## 7. Reproduction

```bash
cd research/KSR-152
python3 -I ksr152_self_improvement.py   # -> ksr152_self_improvement_results.json
```

## 8. Claim status

- "CAIN can raise held-out solve rate on a synthetic task family via a diagnostic
  modification loop at equal compute": **SUPPORTED (exploratory, z≈1.9)**.
- "The gain is caused by the adaptive mechanism rather than random edits, static
  heuristics, or meaningless ordering": **SUPPORTED (all three controls below baseline)**.
- "The gain beats additional compute": **NOT SUPPORTED** (EXTRA_SEARCH is larger).
- "Second-order RSI / AGI / Level E": **NOT ESTABLISHED** (not tested here).
