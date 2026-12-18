# KSR-154 — Second-order RSI experiment (infrastructure + preregistration + exploratory result)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Question and the primary contrast

First-order: does the **solver** improve? Second-order: does the **improver** improve?
This experiment targets the second order only.

An *improver* takes training examples + a compute budget and outputs a solver strategy
(an op ranking). The improver's procedure is parametrized by `(diagnostic, selection)`.
A **self-modified improver** spends compute searching that config space (meta-search) and
uses the best config. The primary question:

> Does a self-modified improver produce a better solver than the **original improver
> handed the same edits (config)** — i.e. does the *self-modification process itself*
> contribute anything beyond the configuration it selects?

The mandatory control is **C (ORIGINAL_IMPROVER_WITH_EQUIVALENT_EDITS)**. If C matches B,
the self-modification hypothesis fails regardless of any solver improvement.

## 2. Arms (all recorded with compute)

| arm | meaning |
|---|---|
| A FROZEN_IMPROVER | fixed config (`weak` diagnostic), no meta-search |
| B SELF_MODIFIED_IMPROVER | meta-search over its own config, then use the best |
| C ORIGINAL_IMPROVER_EQ_EDITS | frozen improver handed B's config, no meta-search |
| D RANDOM_MODIFICATION | a random config |
| E EXTRA_SEARCH | frozen improver, meta-budget re-invested as solver budget |
| F BEST_STATIC | the best fixed config chosen with no task observation |
| G SHUFFLED_MODIFICATION | B's config with the ranking shuffled |

## 3. Preregistration (for the confirmatory run — NOT executed here)

- **Primary hypothesis**: B's solver outperforms C's solver on the sealed held-out family.
- **Primary endpoint**: held-out solve-rate difference B − C.
- **Minimum practically meaningful effect size**: +0.05 (a 5-point solve-rate gap).
- **Sample size rationale**: powered at α=0.05, β=0.2 for a 0.05 difference assuming a
  0.02 SE on solve rate (≈ 600–1000 held-out binary outcomes, task-clustered).
- **Statistical method**: cluster-aware one-sided difference test (task = cluster).
- **Multiplicity**: single pre-specified contrast (B vs C); other arms are descriptive.
- **Stopping rules**: single confirmatory run; no peeking at the sealed set.
- **Exclusion rules**: none post hoc; failures recorded.
- **Compute budget**: equalized across arms (see harness).
- **Failure criteria**: declare the hypothesis unsupported if B − C < +0.05 OR B ≤ A.
- **Held-out tasks**: frozen, sealed, generated once and hashed; not readable here.

## 4. Exploratory result (seed 20261217, synthetic, NOT confirmatory)

| arm | held-out solve |
|---|---|
| A FROZEN_IMPROVER | 0.3153 |
| B SELF_MODIFIED | 0.4083 |
| **C ORIGINAL_EQ_EDITS** | **0.4083** |
| D RANDOM_MODIFICATION | 0.3153 |
| E EXTRA_SEARCH | 0.4000 |
| F BEST_STATIC | 0.4083 |
| G SHUFFLED | 0.4917 |

- **B − A = +0.093** (the self-modified improver improved the *solver*).
- **B − C = 0.000** (self-modification contributes **nothing** beyond the config it
  selected; the original improver handed that config matches exactly).
- **B − F = 0.000** (a static config chosen without observation matches).
- **G (shuffled) ≥ B** (0.4917 > 0.4083): the selected ranking is not reliably better
  than a random reordering, so the config selection itself is not even robustly helpful.

## 5. Verdict

**The second-order (improve-the-improver) hypothesis is NOT SUPPORTED in this
exploratory run.** The self-modified improver's gain is entirely first-order (a better
config → a better solver); the self-modification *process* adds no value over the
original improver given equivalent edits, and a static config or a shuffled ranking
match or exceed it.

This is a failure of the self-modification hypothesis and is published as such. A
confirmatory run against sealed data may be authorized separately; this harness is the
infrastructure for it and is **not** a confirmatory result.

## 6. Reproduction

```bash
cd research/KSR-154
python3 -I ksr154_improver_harness.py   # -> ksr154_improver_results.json
```

## 7. Limits

- Single task family, synthetic; diagnostics limited to two fixed strategies; the
  meta-search space is 4 configs (human-specified).
- Cost accounting is simplified (diagnostic compute is approximated); a confirmatory run
  must instrument op-level cost per arm.
- The sealed held-out set is **not** used; the exploratory run uses a fresh synthetic
  held-out split from the same generator.
