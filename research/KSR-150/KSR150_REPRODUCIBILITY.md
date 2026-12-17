# KSR-150 — reproducibility

**Environment:** Python 3.14 (works 3.11+), `numpy` 2.x, `scipy` 1.16.x. No CAIN code; no other deps.

**Seed:** 20261217. Every random draw goes through a seeded `numpy.random.Generator`; no unseeded
`scipy.stats.rvs` calls (the KSR-145 reproducibility defect is excluded by construction).

## Files

| file | role |
|---|---|
| `ksr150_benchmark.py` | dev + validation + adversarial comparison of 9 methods |
| `ksr150_escalation.py` | Bayesian-prior comparison + cluster-count escalation |
| `ksr150_results.json` | benchmark output (hashed) |
| `ksr150_escalation.json` | escalation output (hashed) |
| `ksr150_independent_impl.py` | second, independent implementation (cross-check) |

## Run

```bash
python3 -I ksr150_benchmark.py     # ~60 s
python3 -I ksr150_escalation.py    # ~25 s
python3 -I ksr150_independent_impl.py   # cross-check (fast)
```

`-I` isolates the interpreter (no site-packages, no `cain` on `sys.path`).

## Expected outputs (to check)

- `ksr150_results.json` `dev/mu=0.01_rho=0.5_C=100`: `M2_margin.coverage ≈ 0.913`,
  `M3_floor.coverage = 1.000`, `D_bayes.coverage ≈ 0.660`.
- `ksr150_escalation.json` `escalation/mu=0.005_rho=0.3_C=1000`: `power ≈ 0.78`; `C=2000`: `power ≈ 0.98`.

Re-running reproduces these bit-exactly (deterministic). `SHA256SUMS.txt` covers every artifact.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
