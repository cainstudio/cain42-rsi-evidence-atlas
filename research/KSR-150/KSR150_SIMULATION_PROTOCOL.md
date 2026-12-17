# KSR-150 — simulation protocol

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Data-generating mechanisms (all seeded, Generator `default_rng(20261217)`)

- **Base:** C clusters; `p_i ~ Beta(a,b)` with `a = μ(1−ρ)/ρ`, `b = (1−μ)(1−ρ)/ρ`; `k_i ~ Binom(m_i, p_i)`.
- **Cluster sizes:** `unequal` = Uniform{2..20}; `equal` = 10; `skew` = exp(Normal(2,1)) capped to 80.
- **Adversarial DGPs:**
  - `logit_normal` — rates on the logit scale (Normal with mean logit(μ), sd 0.8+1.5ρ), not Beta.
  - `two_component` — 85% of clusters at rate 0.2μ, 15% at rate μ+0.9(1−μ)ρ.
  - `outlier_cluster` — one cluster of size 300 with rate 20μ.
  - `missing` — 20% of observations dropped at random.
- **Non-binary outcomes, heavy tails, and heterogeneous effects** are approximated by the skew-size,
  logit-normal, and two-component/outlier scenarios (the outcome is binary by construction; the
  dispersion is the stress axis).

## Scenario split (frozen)

- **Development** (used to verify code correctness only): μ=0.01, ρ∈{0,0.1,0.3,0.5}, C∈{50,100}.
- **Validation** (evaluated once, never tuned on): interpolated ρ∈{0.15,0.4}, C∈{75,150}, skew sizes, and
  the four adversarial DGPs.
- **Escalation** (separate): floor-0.5 power vs C∈{100,200,500,1000,2000} at μ=0.005, ρ∈{0.3,0.5}.

## Estimands and metrics

- **Estimand:** one-sided 95% upper confidence bound on the weighted population rate μ.
- **Coverage:** P(bound ≥ μ), with Monte-Carlo SE `sqrt(p(1−p)/n)`.
- **False-acceptance:** P(bound ≤ 1%) at μ=1%.
- **Power:** P(bound ≤ 1%) at μ=0.5%.
- **Width:** mean upper bound.

## Reproducibility

Every random draw passes through the seeded `Generator` (`rng.beta`, `rng.binomial`, `rng.integers`,
`rng.normal`, `rng.random`); no `scipy.stats.*.rvs()` without `random_state` (the KSR-145 defect is
excluded by construction). `python3 -I ksr150_benchmark.py` reproduces `ksr150_results.json` bit-exactly.

## Interpretation limits

Synthetic coverage/power only. Not real-world evidence. Does not establish RSI, AGI, or LEVEL E.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
