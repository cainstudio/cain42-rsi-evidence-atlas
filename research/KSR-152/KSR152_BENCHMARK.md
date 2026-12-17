# KSR-152 — self-improvement benchmark

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Exploratory, non-confirmatory. Executable v0.1 (`benchmark.py` → `ksr152_baseline.json`).

## Research question

Can CAIN measurably improve its own problem-solving and optimization *capability* — not merely accuracy on
memorized tasks — across difficulty levels and held-out families, at controlled compute?

## What it measures (beyond accuracy)

solve rate · search cost (ops) · generalization (train→held gap) · compute efficiency · adaptation to
unfamiliar task families · improvement retention. A generation that memorizes scores high on train and
low on held-out; genuine improvement must raise held-out solve at controlled compute.

## Task worlds

Symbolic sequence transformations (15 ops: rev/sort/neg/cum/diff/uniq/…). A task is a hidden chain of
`depth` ops; a solver enumerates short programs under an op budget. Difficulty = chain depth.

## Frozen baseline (v0.1, seed 20261217, 20 train / 20 held per depth)

| depth | train solve | held solve | gap |
|---|---:|---:|---:|
| 1 | 0.929 | 0.917 | small |
| 2 | 0.950 | 0.883 | appears |
| 3 | 0.163 | 0.329 | noisy (baseline cannot solve depth-3) |

v0.1 is a structural prototype; the depth-3 row is statistically unstable (small n, mostly-unsolvable
tasks) and must be re-run with more inputs/trials before it is treated as a real baseline.

## How improvement is claimed (not yet run)

Compare a candidate improver/solver against the frozen baseline at equal ops, on held-out families it was
never trained on, with a preregistered effect size and cluster-robust uncertainty. No confirmatory claim
until the reliability gate (KSR-151) is resolved.

## Status

**IMPLEMENTED (prototype) · baseline EXECUTED · improvement NOT TESTED.**
