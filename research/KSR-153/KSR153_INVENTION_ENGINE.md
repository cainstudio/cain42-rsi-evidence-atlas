# KSR-153 — Computational invention engine (executable)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Question

Can an engine **discover** a useful reusable computational mechanism (a new primitive)
from unsolved training examples — not select it from a human-authored list — and does
that invention survive cost accounting and the causal controls?

## 2. World and the invention under test

A task is a single hidden token: either one of 15 base ops over small integer sequences
(`rev, sort, neg, add1, sub1, dbl, half, cum, diff, even, pos, uniq, rot, mod5, sq`), or
a hidden **COMPOSITE** token = the two-base-op program `dbl` then `add1` (x → 2x+1). The
composite occurs in ~40% of tasks. The frozen solver knows only the 15 base ops and
searches depth 1, so it solves every base-op task but **cannot** express any composite
task (which is 2 base ops).

The invention under test: does the engine discover the composite from unsolved training
examples and add it as one reusable primitive?

## 3. Provenance discipline (the crucial distinction)

| component | who specified it |
|---|---|
| base ops, the composite, the candidate-pair space (15×15 ordered pairs) | **human** |
| generating candidate composites and testing them against examples | **automated (CAIN)** |
| validating candidates against training examples | **automated** |
| selecting the composite that generalizes to held-out | **automated** |

The engine is credited only for the automated discovery/validation/selection over a
human-specified search space. It is **not** credited with the search space itself.

## 4. Discovery procedure (executable)

1. Run the frozen solver on training tasks; collect the **unsolved** ones (the
   bottleneck set).
2. For the first unsolved task, test every ordered pair `(a,b)`: does `b∘a` match every
   I/O example? Collect matching pairs. Disambiguate with further unsolved tasks until a
   single pair survives.
3. **Validate** the surviving composite by adding it as a primitive and measuring
   held-out solve. Accept only if it generalizes.

## 5. Results (seed 20261217, 40 train + 80 held, budget 2000 op-evals/task)

| arm | held-out frac solved | op-eval cost | note |
|---|---|---|---|
| FROZEN_BASELINE (depth-1 base) | 0.625 | 19,200 | solves base, not composite |
| **INVENTED (dbl→add1)** | **1.000** | **28,960 net** (7,200 discovery + 21,760 solve) | discovered, true composite |
| EXTRA_SEARCH (depth-2, equal budget) | 0.625 | 162,560 | deeper search, budget too small to find the 2-op program |
| COMPUTE_MATCHED_SEARCH (depth-2, net budget) | 0.625 | 29,440 | matched to invention's net budget; still fails |
| EXTRA_SEARCH_SUFFICIENT (depth-2, budget 4000) | 1.000 | **321,280** | brute force reaches 1.0 at **~11×** the invention's net cost |
| RANDOM_EDIT (wrong composite `add1∘sub1`) | 0.625 | 21,760 | a wrong primitive does not help |
| SHUFFLED (reversed `add1∘dbl`) | 0.625 | 21,760 | the specific order matters |

## 6. Honest reading

1. **The engine discovered the correct composite** (`dbl→add1`) from unsolved training
   examples, and it is the unique survivor of disambiguation.
2. **The invention is causal and specific**: it raises held-out solve 0.625 → 1.000,
   while a random primitive (RANDOM_EDIT) and a shuffled one (SHUFFLED) leave solve at
   0.625. It is not an artifact of "adding any symbol."
3. **The invention is a compute-efficiency gain**: brute-force depth-2 search reaches
   the same 1.000 only at ~11× the invention's *net* cost (321,280 vs 28,960). The
   discovered abstraction compresses the search space (depth-1-over-16 vs depth-2-over-15).
4. **Discovery cost is accounted and small** (7,200 op-evals, ~25% of the total net cost).
   The improvement does **not** disappear after accounting for discovery cost.

## 7. Limits (not hidden)

- The composite is human-*placed* in the distribution; the engine rediscovers it. The
  engine did not invent an op that no human anticipated.
- One task family, one composite, synthetic data. Transfer and multi-generation behavior
  are KSR-155/156, not shown here.
- The discovery loop is a bounded, specific algorithm (enumerate pairs + disambiguate),
  not a general invention mechanism.

## 8. Claim status

- "CAIN can discover a reusable composite primitive from unsolved examples and use it to
  solve previously-unsolvable held-out tasks": **SUPPORTED (exploratory, single family)**.
- "The improvement is caused by the specific discovered mechanism, not random/shuffled
  edits": **SUPPORTED** (both controls below baseline improvement).
- "The invention is more compute-efficient than brute-force deeper search": **SUPPORTED**
  (~11× at this scale).
- "CAIN invented a mechanism with no human antecedent": **NOT CLAIMED** (human specified
  the search space and placed the composite).

## 9. Reproduction

```bash
cd research/KSR-153
python3 -I ksr153_invention_engine.py   # -> ksr153_invention_results.json
```
Deterministic (stdlib `random`, frozen seed). numpy/scipy not required.
