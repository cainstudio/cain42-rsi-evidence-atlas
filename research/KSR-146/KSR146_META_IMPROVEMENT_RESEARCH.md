# KSR-146 — meta-improvement research plan (Phase 4)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design only. No mechanism is implemented or claimed to work here. Execution is not authorized.

## Guiding discipline

Do **not** implement ten mechanisms at once and claim success. Each mechanism is tested in a controlled
contrast against the FROZEN improver (and the relevant null control), on equal compute, with the
first-vs-second-order discriminators of `KSR145_RSI_EVALUATION_UPGRADE.md`. Negative results are recorded.

## The ten mechanisms (hypothesis, causal claim, control, success criterion)

| # | mechanism | hypothesis / causal claim | control | success criterion |
|---|---|---|---|---|
| A | adaptive diagnosis | rank weaknesses by their constraint on future gain | uniform diagnosis | improves downstream gain vs uniform, at equal meta budget |
| B | novelty-aware invention | suppress rediscovery of known primitives | no novelty filter | fewer rediscoveries, more genuinely new primitives |
| C | causal proposal generation | propose edits at the identified bottleneck | random proposal (RANDOM_EDIT) | higher accepted-edit transfer |
| D | adaptive experimentation | spend eval budget by uncertainty/IG | fixed eval schedule | more accurate accept decisions per op |
| E | meta-evaluation | predict which proposals will work | no predictor | accept decisions predict held-out better |
| F | knowledge inheritance | retain verified, retire harmful | inherit-everything | no regressions; sustained gain |
| G | cross-domain transfer | generalize discoveries across domains | no transfer | transfer protocol (KSR-144 §9) |
| H | improvement-mechanism modification | improve the process that selects improvements | fixed M | M_edited beats M0 (second-order, H3) |
| I | failure-driven discovery | use verified failures to generate hypotheses | ignore failures | novel hypotheses from failures |
| J | architecture-level improvement | extend the edit space to break bottlenecks | frozen grammar | reaches edits the frozen grammar cannot |

## Execution constraints (from the mandate)

- Each mechanism: state hypothesis, causal claim, expected benefit, failure mode, control, measurable
  criterion, generalization test, negative-result record.
- Controlled comparisons, isolated causal contributions.
- Held-out evaluation only by the external gate; no sealed access.

## Registry

Mechanism definitions, controls, and (eventually) results are versioned in
`KSR146_NEW_MECHANISM_REGISTRY.json`. This document is the plan; the registry is the ledger.

## Status

**Design stage. NOT EXECUTED.** No causal result exists yet.
