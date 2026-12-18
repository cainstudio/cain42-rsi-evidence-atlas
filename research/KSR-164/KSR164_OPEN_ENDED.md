# KSR-164 — Open-ended invention + blinded I/O-only learning

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Two reconstructions (PROJECT REBIRTH Parts 1 & 3)

1. **Answer advantage removed.** The improver receives only raw input/output pairs — no
   hidden program labels. Features are inferred by testing candidate programs against I/O.
   (This closes the KSR-152/162/163 solution leak documented in `SOLUTION_LEAKAGE_AUDIT.md`.)
2. **Invention space opened.** The search strategy is a real-valued weight vector over four
   feature primitives (flat, slot-1, slot-2, pair frequency). The engine searches this
   continuous 5-dimensional space (random search), discovering weight combinations that are
   not in any fixed list.

## 2. Result (seed 20261217)

| strategy | held solve (unseen I/O) |
|---|---|
| flat (fixed) | **0.5333** |
| positional (fixed) | 0.5042 |
| pair (fixed) | 0.3292 |
| INVENTED (open-ended search) | 0.4861 |

The invention engine's best found weights were ≈ `[0.476, 0.476, 0.476, 0.476, 0.476]`
(uniform weighting of all features) — a genuinely *different* strategy from flat, and it
scored **worse** than flat (−0.047).

## 3. What this establishes

1. **CAIN was, in earlier experiments, partly selecting from supplied answers** — the leak
   audit confirms KSR-152/162/163 passed hidden program labels. This experiment removes it.
2. **With the answer advantage removed and a genuinely open-ended (real-valued) invention
   space, the invention engine does not beat the fixed flat baseline.** It discovered a
   novel strategy (uniform weighting) that is *worse* than flat.
3. **There is no improver headroom in these worlds.** Flat frequency counting remains the
   best-known strategy; open-ended search confirms rather than overturns this.

The conclusion is invariant across every architecture tried (KSR-154/155/162/163/164):
the toy symbolic worlds are simple enough that a single fixed strategy is already optimal,
so second-order improvement is not merely absent — there is nothing for it to improve.

## 4. Reproduction

```bash
cd research/KSR-164
python3 -I ksr164_open_ended.py   # -> ksr164_open_ended_results.json
```
