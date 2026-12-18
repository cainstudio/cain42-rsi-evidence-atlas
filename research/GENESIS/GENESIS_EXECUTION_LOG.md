# PROJECT GENESIS — Execution report (KSR-151 phase)

Date: 2026-12-18. Scope: Phase Zero audit + KSR-150 forensic reconciliation +
KSR-151 measurement foundation + KSR-152 first-order benchmark. Everything below is
verified against the live repositories and local execution, not documentation claims.

## 1. Repositories inspected

- `cainstudio/cain42-rsi-evidence-atlas` — primary evidence atlas (the KSR research
  home). Branches: `main`, `evidence-ascension`, `ksr148-publication`, `ksr150`,
  `ksr150-publication`, `ksr151`. ~90 public repos under `cainstudio`; the atlas is the
  single source of truth for RSI claim classification (756 claims, 7 classes).
- `cain-43-independent-reproduction` — Darla Brown's external engine reproduction
  (KSR-81R, 11/11 attestation). Not modified.
- Local working trees under `/root/cain-work/` (150+ dated directories) reviewed as
  development context; none were treated as authoritative over the pushed repos.

## 2. Branches and pull requests inspected

- **PR #3** (`ksr150-publication`, head `4156da43`) — open, unmerged. "Bayesian valid 5/6".
- **PR #4** (`ksr150`, head `fc61fc0`) — open, unmerged. "no estimator valid+powered".
- **PR #1** (`ksr148-publication`) — merged.
- **PR #2** (`evidence-ascension`) — merged.
- **PR #5** (this session) — open: KSR-151 independent verification.
- Branch `ksr151` (head `986fc4c` before this session) carried a prior program
  expansion (KSR-151..158 skeletons). This session added the independent verification.

## 3. Actual implementation status

- **Real and executable**: KSR-150 benchmark engines (both PRs), KSR-151 resolution
  script, KSR-152 symbolic benchmark. All run offline, deterministic, seeded.
- **Documentation-only skeletons**: KSR-153..158 exist as 16–42 line planning docs, not
  yet executable systems.
- **No confirmatory RSI experiment has been executed**; no sealed data accessed.

## 4. KSR-150 conflicts discovered

Two open PRs disagree on the Bayesian beta-binomial reliability estimator. Root cause:
PR #3 used a **linear** mu grid `linspace(1e-6, 0.06, 31)` (coarse, hard-capped at
0.06) → spurious coverage 1.0; PR #4 used a **log-spaced** grid → coverage 0.756.
A third, independent implementation (this session) confirms the Bayesian under-covers
(0.62–0.85 uniform prior; 0.38–0.80 Jeffreys) across the frozen + adversarial battery.
**PR #3 retracted; PR #4 confirmed.** No estimator is simultaneously valid and powered
at C≈100; escalation to C≈1000–2000 is required.

## 5. Scientific blockers

1. No valid-and-powered reliability estimator at C≈100 (the KSR-150 core).
2. The reliability **estimand** is not pinned down (marginal vs cluster-weighted vs
   new-cluster rate) — see OQ-7.
3. Bayesian coverage is prior-dependent; no principled prior-selection rule is frozen
   (OQ-3, OQ-10).
4. KSR-152 first-order gain is real but marginal (z≈1.9) and is smaller than the gain
   from additional compute (EXTRA_SEARCH).

## 6. Infrastructure blockers

- Confirmatory experiments are gated by the human approval architecture (MCPGate) —
  correctly blocking confirmatory runs until the measurement foundation is certified.
- Single-host compute: C≈1000–2000 synthetic clusters is a data-generation cost, not a
  wall; but no GPU/scale is assumed for downstream experiments.
- No external researcher has independently replicated RSI (still 0 / NOT OBTAINED).

## 7. Experiments that can safely run immediately

- Statistical estimator simulations (done: KSR-150/151).
- Synthetic first-order self-improvement benchmark (done: KSR-152).
- Synthetic invention-engine candidates and ablation (KSR-153) — offline.
- Second-order improver benchmark with the five controls (KSR-154) — offline.
- Synthetic multi-generation G0–G4 trajectory (KSR-155) — offline.

## 8. Experiments requiring authorization

- Any **confirmatory** RSI claim against sealed/held-out evaluation data.
- Anything that would change the public status labels.
- Anything that would mark external replication complete (only a real external party can).
- Merging any PR (human approval required).

## 9. Proposed implementation sequence

KSR-150 reconciliation (done) → KSR-151 foundation (done) → KSR-152 first-order
(done) → KSR-153 invention engine → KSR-154 second-order + controls → KSR-155
multi-generation → KSR-156 transfer/inheritance → KSR-157 governed cycle → KSR-158
replication package → KSR-159 atlas → KSR-160 integration.

## 10. First concrete code changes

- `research/KSR-151/ksr151_independent_impl.py` + results + reconciliation doc (PR #5).
- `research/KSR-152/ksr152_self_improvement.py` + results + benchmark doc (this commit).

## Status boundary (unchanged)

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED ·
LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT YET OBTAINED.
