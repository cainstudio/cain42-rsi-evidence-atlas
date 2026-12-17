# KSR-150 — frozen acceptance criteria

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

These criteria were fixed **before** the held-out validation scenarios were evaluated, to prevent
post-hoc goalpost-moving. Every reported coverage carries its Monte-Carlo standard error
`se = sqrt(p(1−p)/n)` (n = trials), so "coverage ≥ 0.95" is judged with its own uncertainty, not by a bare
point estimate.

## Criterion 1 — Coverage (validity)

For a method to be *valid*, its empirical one-sided 95% upper-bound coverage must satisfy, in **every**
validation and adversarial scenario:

- point estimate ≥ 0.95, **and**
- the 95% Monte-Carlo confidence **lower bound** on coverage ≥ 0.92.

A method whose MC lower bound falls below 0.92 in any scenario is **REJECTED** as anti-conservative.

## Criterion 2 — False-acceptance control

At the gate boundary (true rate = 1%), false-acceptance `P(bound ≤ 1%)` must be ≤ 0.07
(nominal 0.05 + 2 Monte-Carlo SE). A method that "passes" the gate too often at the boundary is
anti-conservative.

## Criterion 3 — Power floor (usability)

At a true rate of 0.5% (half the target, i.e., a detector genuinely 2× better than the requirement), the
gate must **pass** (`bound ≤ 1%`) with probability ≥ 0.10 at the intended cluster count (C ≈ 100). A
method with power < 0.10 is **REJECTED as unusable** — it cannot distinguish a passing detector from a
failing one. (This is deliberately a *floor*, not the desired operating power; 0.10 only screens out the
vacuously-wide methods.)

## Criterion 4 — Joint requirement

A method is **USABLE** only if it passes Criteria 1, 2, and 3 *simultaneously*. Coverage and power are
reported as a **trade-off curve**, never collapsed into a single composite score. A valid-but-zero-power
method is not usable; a powered-but-invalid method is not valid.

## Criterion 5 — No tuning on held-out scenarios

The development grid (μ=0.01, ρ∈{0,0.1,0.3,0.5}, C∈{50,100}) is used only to verify correct code
behavior. The validation grid (interpolated ρ, different C, skew sizes, adversarial DGPs) is evaluated
**once**. No estimator parameter is changed after seeing validation results.

## Reporting rule

If **no** method passes Criteria 1–4, the honest finding is that the gate is **information-limited** at
C ≈ 100, and the required escalation (cluster count) must be reported from the escalation curve — not
hidden, and not "fixed" by relaxing the criteria after the fact.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
