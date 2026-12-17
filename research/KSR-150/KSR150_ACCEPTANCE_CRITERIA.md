# KSR-150 — frozen acceptance criteria

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Frozen before evaluating the held-out validation scenarios. No post-hoc goalpost movement.

## 1. Coverage criterion

An estimator is **valid for a scenario** if the empirical one-sided coverage over N Monte Carlo trials has
its **lower 95% Monte Carlo confidence bound ≥ 0.95** (i.e. `coverage − 1.96·sqrt(coverage·(1−coverage)/N)
≥ 0.95`), not merely a point estimate ≥ 0.95. With N=300, this requires point coverage ≥ ~0.974.

## 2. Power criterion

An estimator/design is **usable** only if, at the pre-specified target rate (0.5%), the probability that
the upper bound is ≤ 1% (gate power) is ≥ a pre-specified floor (0.5, provisional). A method with valid
coverage but zero power is recorded as "valid but unusable" (e.g. the ICC floor).

## 3. Reported quantities

coverage (+ Monte Carlo CI) · lower-tail coverage · interval width (mean/median) · gate power ·
false-acceptance at the boundary · sensitivity to ICC error · sensitivity to cluster imbalance ·
computational cost.

## 4. Development vs held-out separation

Scenarios are frozen and split into development (used to understand behavior) and held-out validation
(used once to certify). No estimator is tuned on held-out scenarios. Seeds are frozen (`20261217`).

## 5. Coverage-vs-power trade-off must be reported

A method is chosen on the joint criterion, and the trade-off is published. Hiding power loss to make
coverage look good is prohibited.

## 6. Refusal conditions

An estimator must refuse to return a confirmatory result when: no failures observed (no signal), fewer
than the minimum clusters, degenerate cluster sizes, or the posterior/CI is not well-defined. Refusal is
reported, not treated as a pass.
