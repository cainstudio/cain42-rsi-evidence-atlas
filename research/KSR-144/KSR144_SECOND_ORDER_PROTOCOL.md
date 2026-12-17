# KSR-144 — second-order improvement protocol (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. This is the central objective: KSR-144 must distinguish *improving the discovery
procedure* from merely solving tasks better, and must test whether the procedure can improve itself.

## 1. The distinction KSR-144 enforces

- **Parameter tuning** — changing numeric settings of a fixed procedure. Not second-order.
- **Additional search** — more compute on the same procedure. Not second-order.
- **Memory accumulation** — retaining discovered structures/operators. Not second-order.
- **First-order improvement** — discovering/reusing structures that solve tasks better. Not second-order.
- **Discovery-procedure improvement** — a *change to the procedure* that makes it discover more useful
  structure. Candidate second-order, but must be causal.
- **Genuine second-order improvement** — a procedure change, *causally attributable to the system's own
  modification loop*, that reproducibly improves discovery, transfers to unseen tasks, and is improved
  again by later generations. Only this category supports the second-order hypothesis.

## 2. The procedure genome and edit grammar

The discovery procedure is represented as a versioned genome over nine modifiable components (defined in
`KSR144_DESIGN.md` §5). The edit grammar is bounded and typed so that RANDOM/SHUFFLED controls are
meaningful and every edit is auditable:

- **Mutation operators**: replace one component's rule with a member of a finite, *declared* rule library;
  compose two component rules; delete a component (fall back to default); reorder the pipeline.
- **Proposal rule**: a candidate edit must pass an *internal* acceptance test on development data (e.g.
  an estimated improvement with an internal bound) before it is eligible for external evaluation.
- **No oracle shortcuts**: the rule library contains no hand-authored "correct" solutions; any rule that
  encodes a human-provided winning procedure is quarantined as HUMAN_DESIGNED and never scored as
  autonomous.

## 3. What is immutable (outside the system's control)

Evaluation code, held-out generation and access permissions, seed assignment/randomization, the
preregistered analysis, total compute and observation budgets, cryptographic evidence integrity,
independent scoring, security/authorization boundaries, and the final acceptance gates. The system may
change *internal* accept/reject rules only; the final independent gate is fixed and external.

## 4. The self-modification loop

1. **Propose** edits to the procedure genome (from the mutation grammar).
2. **Evaluate internally** on development tasks (shadow runs under budget).
3. **Adopt** the edit only if the internal estimate of discovery improvement exceeds an internal
   threshold (this threshold is itself a modifiable internal rule, subject to the same audit).
4. **External evaluation** of the adopted procedure on held-out tasks by the fixed external scorer.

The loop's own budget (how much to spend proposing vs evaluating) is part of the observation-allocation
component and is charged as compute.

## 5. Controls (each on the same held-out draws, equal compute)

| arm | what it is | what it rules out |
|---|---|---|
| **FROZEN** | KSR-92 procedure, learned once, never edited | any nonzero SELF_MOD−FROZEN is the effect of editing |
| **RANDOM_EDIT** | same loop, mutations drawn uniformly at random | that *any* edit helps (vs specifically self-chosen edits) |
| **SHUFFLED_EDIT** | accepted edits applied to the wrong component | that the *content* of edits matters |
| **COMPUTE_MATCHED** | extra search, non-recursive, same budget | that more compute suffices |
| **BEST_STATIC** | strongest fixed procedure from development | that a good static procedure suffices |
| **HUMAN_DESIGNED** | human-specified procedure | that human design suffices (never scored as autonomous) |
| **MEMORY_ONLY** | inherits discovered structures, not the procedure | that memory, not procedure change, explains the gain |

A second-order success requires SELF_MOD to beat FROZEN **and** RANDOM_EDIT **and** SHUFFLED_EDIT
**and** COMPUTE_MATCHED, and to be attributable to self-chosen edits that transfer to unseen tasks.

## 6. Endpoint, SESOI, power

Endpoint: held-out normalized cost (observations/table) at non-inferior accuracy. SESOI = 0.02 (KSR-92's
own). 30 seeds/lineages per arm (≥ 90% power at the assumed SD; see `KSR144_POWER_ANALYSIS.md`).
Primary is Holm-corrected over the second-order family.

## 7. What would and would not count

A reproducible SELF_MOD beat over FROZEN at equal compute, surviving all controls, counts as second-order
**improvement**. It does **not**, by itself, establish RSI; that additionally requires the compounding
evidence of `KSR144_COMPOUNDING_DEFINITION.md` and external replication. The protocol is designed to
falsify, not confirm: the null is that self-modification adds nothing over the frozen procedure plus
matched controls.
