# KSR-150 — reproducibility

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Environment

Python 3.11+; `numpy`, `scipy`. No CAIN modules.

## Reproduction

1. Verify hashes: `sha256sum -c SHA256SUMS.txt`.
2. `python3 -I estimator_comparison.py` → `estimator_comparison.json` (byte-identical on re-run; frozen
   seed `20261217`, all scipy draws pass `random_state=rng`).
3. `python3 -I independent_impl.py` → the second implementation; must reproduce the same coverage
   classifications.

## Independent-implementation note

Two code paths compute the Bayesian beta-binomial bound: `estimator_comparison.py` (vectorized grid,
marginalizes over ρ via `logsumexp`) and `independent_impl.py` (per-cluster loop with an explicit
`gammaln` log-B computation). They do not share the core estimator function. They must agree on coverage
classifications for every scenario; a deliberate-error test is included to confirm the audit detects
mismatches.

## Known limitation to re-check

The μ grid is linear (31 points, 0 → 0.06); near μ=0 this quantizes the bound and can over-state coverage
for very small μ. A log-spaced μ grid is recommended in the review package before confirmatory use.
