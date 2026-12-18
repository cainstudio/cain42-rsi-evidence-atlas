# KSR-162 — Second-order architectures: what was tested and what happened

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

Companion to `KSR162_DIAGNOSIS.md`. Records the architectures built and tested, and the
machine-readable failure taxonomy.

## 1. Architectures tested (the seven directions, mapped to actual runs)

| direction | what was built | outcome |
|---|---|---|
| A persistent meta-learning | `meta_improver` (choose flat vs positional via validation) | chose `flat`; no advantage (+0.005) |
| B causal improvement memory | (not separable from C; see below) | not built as a distinct object |
| C adaptive invention operators | `positional_improver` (a richer procedure than flat) | ≈ flat (−0.005) |
| D recursive strategy discovery | meta-search over {flat, positional} | no reusable strategy found |
| E meta-level credit assignment | not built (no strategy object to attribute to) | blocked by §4 of diagnosis |
| F generational distillation | the `Counter` inheritance (KSR-155) | already shown ≡ one-shot |
| G adaptive compute allocation | `EXTRA_SEARCH` (fixed 2× budget) | 2× budget was the largest effect (+0.028) |

## 2. Result table (seed 20261217, 6 unseen families, frozen held set, budget 2000)

| arm | held solve rate (full-solve) |
|---|---|
| FROZEN_FLAT | 0.0347 |
| RICH_POSITIONAL | 0.0301 |
| EQUIVALENT_POSITIONAL | 0.0301 |
| META (chose flat) | 0.0347 |
| RANDOM | 0.0440 |
| EXTRA_SEARCH (2×) | 0.0625 |

- rich − flat = **−0.005** (the richer improver does not help)
- meta − equivalent = **+0.005** (self-modification adds nothing)
- extra_search − flat = **+0.028** (compute, not procedure, is the only real lever)

All differences are within Monte Carlo noise (±0.04 on 36 held tasks). The honest reading:
**no candidate architecture produced an improver-level advantage; compute dominated.**

## 3. Failure taxonomy (machine-readable summary)

| id | class | mechanism | why it failed |
|---|---|---|---|
| F1 | architecture | KSR-154 meta-search | config selection, not self-modification (space = 4 human configs) |
| F2 | inheritance | KSR-155 Counter | commutative statistic; recursive ≡ one-shot |
| F3 | architecture | KSR-162 positional | flat prior already at ceiling; no improver headroom |
| F4 | evaluation | all | metrics are solver solve-rate, not improver capability |
| F5 | search | all | EXTRA_SEARCH dominates → compute is the binding constraint |
| F6 | memory | all | no failure memory, no credit assignment, no strategy object |

Full machine-readable taxonomy: `research/KSR-162/ksr162_failure_taxonomy.json`.

## 4. Answers to the mission's questions

1. **Why KSR-154 failed** — self-modification is config selection over 4 human configs;
   the "self" does no work (see diagnosis §1).
2. **Why KSR-155 recursive == one-shot** — inheritance passes a commutative frequency
   Counter; accumulation ≡ one batch (diagnosis §2).
3. **What information is missing** — the improvement *method* is never represented or
   inherited; only the frequency Counter is (diagnosis §5).
4. **Which architecture most improved improver-level performance** — none; all within
   noise, EXTRA_SEARCH (compute) was the only lever.
5. **Any genuine second-order improvement?** — no.
6. **Any multi-generation improvement?** — only the product (+0.071), fully explained by
   accumulated data (KSR-155).
7. **Any compounding beyond one-shot?** — no (+0.0000).
8. **Transfer to unseen families?** — KSR-162 evaluates on 6 unseen families; no
   improver-level advantage transferred (the improver is already at ceiling).
9. **What failed and why** — table above.
10. **Strongest defensible result** — bounded first-order improvement: an engine can
    discover a reusable primitive (KSR-153) and learn a frequency prior (KSR-152/155),
    improving held-out solve; but improver improvement, self-caused improvement,
    second-order RSI, and compounding remain unsupported.
11. **Most decisive next experiment** — an improver whose improvement *procedure is
    represented as improvable data* (a strategy DSL + improvement operators) on a task
    space non-trivial enough that the procedure itself is learnable. Until that exists,
    "improve the improver" is undefined and no second-order signal can be found.

## 5. Reproduction

```bash
cd research/KSR-162
python3 -I ksr162_second_order.py   # -> ksr162_second_order_results.json
```
