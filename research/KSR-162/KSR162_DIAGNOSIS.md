# KSR-162 — Root-cause diagnosis of the second-order ceiling

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

This document answers the two "why" questions directly from the source code, then
states the unifying bottleneck. It is a diagnosis, not a proposal.

## 1. Why KSR-154 self-modified == equivalent-edits (0.4083 == 0.4083)

In `ksr154_improver_harness.py`:

- The improver's config space is `CONFIGS = [(weak,freq), (full,freq),
  (weak,freq_depth), (full,freq_depth)]` — **four human-specified configurations**.
- "Self-modification" = `improver_meta_search`, which evaluates each config on a
  validation slice and picks the best. This is **config selection**.
- The equivalent-edits control hands that same config to the frozen improver.

Because the selected config is identical, both produce the identical ranking and
identical solver and identical score. The "self" contributes **zero** work — the
modification space has no structure that only self-application could exploit. This is
not a search failure; it is that *config selection is not self-modification*.

## 2. Why KSR-155 recursive G4 == one-shot (0.5017 == 0.5017)

In `ksr155_multigeneration.py`:

- The inherited state is a `Counter` of op frequencies.
- `observe()` increments counts; `ranking_from()` sorts by count.
- The `Counter` is **commutative and additive**: accumulating counts over five
  generations is mathematically identical to observing all the data once.

Therefore recursive (inherit + add a slice each generation) ≡ one-shot (observe the
union once). **Inheritance passes a commutative summary statistic, not a procedure.**
There is no non-commutative procedural state, so "multi-generation" is a relabeling of
"one-shot". The +0.0709 product gain is real; the +0.0000 compounding is structural.

## 3. Why KSR-162 richer improver (positional) ≈ flat

In `ksr162_second_order.py`, the "richer" positional improver separates slot-1 and
slot-2 frequencies instead of conflating them. Result: positional (0.0301) ≈ flat
(0.0347) at budget 2000 — no improver-level advantage.

The flat frequency prior already identifies the frequent ops, and the depth-2 solver's
binding constraint is its search budget, not the ranking's precision. **The improver is
already at the ceiling for these toy worlds** — "find the op ranking" is trivially solved
by any reasonable procedure, so there is no improver headroom to improve.

## 4. The unifying bottleneck: no self-representation

Across KSR-154/155/162, the improver's *improvement procedure* is a hardcoded Python
function (`count frequencies, sort`). To improve the improver, the procedure itself must:

1. be **represented as data** (a strategy object / program),
2. be **subject to improvement operators**, and
3. have those **improvement operators themselves be improvable**.

None of the three improvers has any of these. The self-modification space is a fixed
config set; the inherited state is a commutative statistic; the procedure is not data.
Without a self-representation, "improve the improver" is undefined in the system, and no
amount of generational looping creates it.

## 5. Generational information-flow audit (what is passed, what is lost)

| generation | inherits | discards |
|---|---|---|
| G0→G1 | op-frequency `Counter` | which modifications were tried, which failed, why |
| G1→G2 | same `Counter` (+slice) | credit assignment (which op choice caused the gain) |
| G2→G3 | same `Counter` (+slice) | search policy (the solver's ordering is re-hardcoded) |
| G3→G4 | same `Counter` (+slice) | procedural knowledge (the improvement *method* is never inherited) |

The **only** inherited state across every generation is the commutative `Counter`. Every
procedural element is re-derived from scratch each generation by the same hardcoded
function. The user's hypothesis is confirmed: **CAIN inherits the results of improvement
but not the method that produced them**, because there is no method object to inherit.

## 6. Which of the 12 candidate explanations are supported

| explanation | supported? |
|---|---|
| 1. insufficient self-modification space | **yes** (4 configs; config selection ≠ self-modification) |
| 2. impoverished improver state representation | **yes** (a commutative Counter) |
| 3. weak mutation/invention operators | **yes** (none — operators are hardcoded) |
| 4. inadequate causal credit assignment | **yes** (no attribution of gain to choice) |
| 5. insufficient memory of success/failure | **yes** (no failure memory) |
| 6. inability to discover reusable strategies | **yes** (no strategy object to discover) |
| 7. weak selection/acceptance | partial (acceptance is a fixed threshold) |
| 8. poor compute allocation | not tested |
| 9. lack of persistent meta-learning | **yes** (nothing meta-learned) |
| 10. evaluator measures solver not improver | **yes** (all metrics are solver solve-rate) |
| 11. combination | **yes** — 1,2,3,4,5,6,9,10 together |
| 12. other bottleneck | **yes** — the toy worlds are too simple for the improver to matter at all |

## 7. The honest conclusion

The ceiling is **architectural and fundamental**, not a tuning failure. The current
improver has no self-representation, so "improve the improver" is undefined. And the toy
task worlds are simple enough that the improver is already optimal, so even a
self-representational improver would have no second-order signal to find *in these
worlds*. Genuine second-order RSI requires (a) an improver whose procedure is represented
as improvable data, and (b) a task space non-trivial enough that the improvement
procedure itself is a learnable, non-trivial algorithm. Neither is present.
