# CAIN-42 — research index

**Central navigation for the CAIN-42 research program · FIRME AI CORPORATION**

| AGI | RSI | Second-order RSI | LEVEL E | Independent scientific replication of RSI |
|:---:|:---:|:---:|:---:|:---:|
| **NOT ESTABLISHED** | **EXPERIMENTAL** | **NOT ESTABLISHED** | **NOT ESTABLISHED** | **NOT OBTAINED** |

Status legend used across this index:

- **PROPOSED** — a hypothesis or design is written down.
- **IMPLEMENTED** — code exists and runs.
- **TESTED** — a controlled run produced a result.
- **REPRODUCED** — the result was re-derived internally from raw artifacts.
- **INDEPENDENTLY VERIFIED** — a second, separately written internal codebase reaches the same result. Here this means separate code paths written by different Claude Code sessions on the same server, not independent teams.
- **EXTERNALLY REPLICATED** — an outside party reproduced it. Not claimed for any RSI result here. Outside checks of other parts of CAIN-42: Darla Brown (signed KSR-81R engine reproduction) and Amanda (signed, paid offline review).

A claim is only labeled with a status its underlying evidence supports. If a result was produced by a
concurrent session, that provenance is stated; authorship is not reassigned.

---

## Latest verified findings

- **KSR-146 R7 "+0.2 ICC margin" does NOT generalize** (INDEPENDENTLY VERIFIED: three separately written engines, all internal). At
  μ=0.01, 100 clusters, coverage is 0.920 at ICC 0.5 and 0.876 at ICC 0.6, below the 0.95 bar. See [KSR-147](KSR-147/).
- **The permutation/cluster-t safeguard adds no measurable coverage** (INDEPENDENTLY VERIFIED).
- **The conservative ICC floor 0.5 is valid only up to ρ=0.5 and has zero gate power** (INDEPENDENTLY
  VERIFIED, internal). Its intervals are about 3× wider.
- **SELFMOD-1 negative result preserved:** +0.025, p=0.44; human HAND (0.20) beat SELF_MOD (0.1667).
  First-order self-improvement NOT ESTABLISHED.

## Current research status

| Research dimension | Current status |
|---|---|
| First-order self-improvement | NOT ESTABLISHED by SELFMOD-1 |
| Second-order RSI | NOT ESTABLISHED |
| R6 statistical method | DISPROVEN |
| KSR-146 R7 calibration | NOT VALIDATED FOR GENERAL USE |
| R7 independent generalization | FAILED UNDER TESTED CONDITIONS |
| Conservative ICC floor | PROMISING, POWER COST DISCLOSED |
| Improvement mechanisms A–J | DESIGNED, NOT EXPERIMENTALLY VALIDATED |
| Independent scientific replication of RSI | NOT OBTAINED (outside checks so far: Darla Brown, signed KSR-81R engine reproduction; Amanda, signed paid offline review) |
| AGI | NOT ESTABLISHED |
| LEVEL E | NOT ESTABLISHED |

## Statistical methodology

- [KSR-147: R7 independent generalization disclosure](KSR-147/KSR147_R7_INDEPENDENT_GENERALIZATION_DISCLOSURE.md)
- [KSR-147: statistical limitations](KSR-147/KSR147_STATISTICAL_LIMITATIONS.md)
- [KSR-147: reproducibility](KSR-147/KSR147_REPRODUCIBILITY.md)
- [Correction register](../SCIENTIFIC_CORRECTIONS.md)

## Experiments

- **SELFMOD-1** (first-order self-modification): NOT ESTABLISHED. See [scoring validation](KSR-145/SELFMOD1_SCORING_VALIDATION.md), [raw rows + rerun command](SELFMOD-1-RAW/), [clean-room verifier](KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py) and [KSR-147 baseline
  verification](KSR-147/KSR147_BASELINE_VERIFICATION.md). The protected fresh-input re-check has not been run.
- **Second-order RSI:** no controlled result yet; mechanisms A–J are DESIGNED, not validated.

## Failed and negative findings (preserved)

- R6 deff-CP under-coverage (DISPROVEN).
- KSR-146 +0.2 ICC margin (dev-overfit, NOT GENERALIZED).
- SELFMOD-1 null (HAND > SELF_MOD; machinery plateau 2→5→6→6).
- Reproducibility defect in `r6_methods.py` (unseeded RNG).

## Reproducibility and independent verification

- [KSR-147 evidence + scripts](KSR-147/)
- [SELFMOD-1 raw rows](SELFMOD-1-RAW/): rerun the scoring with `python3 -I KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py SELFMOD-1-RAW/heldout.jsonl SELFMOD-1-RAW/arms_meta.json SELFMOD-1-RAW/seeds.txt` (from `research/`).
- Clean-room instructions in [KSR-147 reproducibility](KSR-147/KSR147_REPRODUCIBILITY.md).

## Research history

- **[KSR-144](KSR-144/)** — preregistration design (draft, never frozen; synthetic power simulations only); identified R6 estimator risk. [Publication note](KSR-144/PUBLICATION_NOTE.md).
- **[KSR-145](KSR-145/)** — baseline + SELFMOD-1 scoring + R6 disproof + decision register. [Publication note](KSR-145/PUBLICATION_NOTE.md).
- **[KSR-146](KSR-146/)** — reconstruction, clean-room verifier, R7 calibration (later disproven), scorer/random-state corrections, mechanism designs. [Publication note](KSR-146/PUBLICATION_NOTE.md).
- **KSR-147** — independent verification of R7; generalization failure established.

## Open scientific questions

1. Can any estimator be both valid (≥0.95 coverage) and adequately powered in the clustered rare-failure
   regime at feasible cluster counts?
2. Does cluster-count escalation (C ≥ 500) restore the reliability gate, and at what cost?
3. Is the ANOVA ICC downward bias removable with a better (shrinkage / UCB / Bayesian) ICC estimator?
4. Do the improvement mechanisms A–J produce causal, transferable, persistent second-order gains?

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED.** External verification: Darla Brown (signed reproduction of the frozen KSR-81R engine, 14/14) and Amanda (signed, paid offline review, 165 checks across 100 repositories).
