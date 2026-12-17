# CAIN-42

## RECURSIVE SELF-IMPROVEMENT EVIDENCE ATLAS

A comprehensive, source-linked, reproducible record of CAIN-42's recursive self-improvement research.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 📌 LATEST RESEARCH: KSR-147 (17 December 2026) — statistical correction

The KSR-146 R7 reliability-gate method (design-effect-adjusted Clopper–Pearson with a **+0.2 ICC margin**) has been **independently verified NOT to generalize**. Three independent engines converge: at ICC 0.5 coverage falls to **0.920**, at ICC 0.6 to **0.876** (required: 0.95). The permutation/cluster-t safeguard adds **no measurable coverage**. The conservative ICC floor 0.5 is valid only up to ICC 0.5 and has **zero gate power** (intervals ≈3× wider). Cluster escalation only rescued the tested method at ≈500 clusters.

| Research dimension | Current status |
|---|---|
| First-order self-improvement | NOT ESTABLISHED by SELFMOD-1 |
| Second-order RSI | NOT ESTABLISHED |
| R6 estimator | DISPROVEN |
| KSR-146 R7 calibration | NOT VALIDATED FOR GENERAL USE |
| KSR-147 reliability generalization | FAILED UNDER TESTED CONDITIONS |
| Conservative ICC floor | PROMISING, POWER COST DISCLOSED |
| Improvement mechanisms A–J | DESIGNED, NOT EXPERIMENTALLY VALIDATED |
| Independent scientific replication of RSI | NOT OBTAINED (outside checks so far: Darla Brown, signed KSR-81R engine reproduction; Amanda, signed paid offline review) |
| AGI | NOT ESTABLISHED |
| LEVEL E | NOT ESTABLISHED |

→ Also published 17 Dec: **[KSR-144](research/KSR-144/)** (design) · **[KSR-145](research/KSR-145/)** (SELFMOD-1 scoring: NOT ESTABLISHED) · **[KSR-146](research/KSR-146/)** (clean-room verifier; R7, later disproven) · **[SELFMOD-1 raw rows](research/SELFMOD-1-RAW/)** (rerun the scoring yourself)

→ **[KSR-147 evidence](research/KSR-147/)** · [generalization disclosure](research/KSR-147/KSR147_R7_INDEPENDENT_GENERALIZATION_DISCLOSURE.md) · [correction register](SCIENTIFIC_CORRECTIONS.md) · [research index](research/index.md)

Outside verification so far: **Darla Brown** made a signed reproduction of the frozen KSR-81R engine (14 of 14 main checks; this reproduces the engine, and KSR-81R's own second-order claim failed). **Amanda** made a signed, paid offline review (165 checks across 100 repositories); that is a review, not a re-run. **No independent scientific replication of any RSI result exists yet.** Every RSI result below is an internal study.

Built 17 December 2026 by Claude sessions working for FIRME AI (registry and pages: session b08152; repository scan: session cbace5). Every number in the dashboard is computed from [`COMPLETE_EVIDENCE_INDEX.json`](COMPLETE_EVIDENCE_INDEX.json) by [`tools/make_atlas.py`](tools/make_atlas.py).

**Outside validation, audited 17 Dec 2026:** two outside people have run CAIN-42 code and signed the result. Amanda ran 165 offline verifiers (paid). Darla Brown reproduced the frozen KSR-81R engine. Nobody outside has replicated an RSI result. See [EXTERNAL_VALIDATION/AUDIT_REPORT.md](EXTERNAL_VALIDATION/AUDIT_REPORT.md).

## The answer in five lines

1. **What has CAIN-42 demonstrated?** Many first-order gains in constructed task worlds at equal compute: learning from its own finds, inheriting them, and inventing reusable parts. Once, an improver that had been evolved was better at improving solvers (IMPROVER-1).
2. **Which results meet a defensible RSI definition?** **None meets "verified bounded RSI".** 2 are partially verified, and each one is missing at least one critical test. A blind second reading by another session agreed on 9 of 16 key claims; where the readers differed, the lower class is used ([SECOND_READING.md](SECOND_READING.md)).
3. **How strong is the evidence?** Integrity is strong: hashes, timestamps and standalone verifiers. The science is weaker: all of it is internal, in constructed worlds, and the best result was not self-caused and did not repeat.
4. **What remains unproven?** That self-modification causes a better improver; that a better improver makes a better improver again; transfer to unrelated task families; and outside replication.
5. **How can someone check?** [SCIENTIST_REPRODUCTION_GUIDE.md](SCIENTIST_REPRODUCTION_GUIDE.md). Clone, run the verifiers, rerun the strongest experiment. Two short commands are given there.

## Dashboard

Computed by `tools/make_atlas.py` from `COMPLETE_EVIDENCE_INDEX.json`.

| Measure | Value |
|---|---|
| Public repositories inventoried | 954 |
| Repositories scanned (file list + README) | 953 |
| Repositories that look like full experiment packages (tier A) | 69 |
| Candidate RSI claims in the registry (duplicates not counted) | 757 |
| Claims hand-audited against code/data, or README-level hand classified | 39 + 15 |
| **Verified bounded RSI** | 0 |
| Partially verified RSI | 2 |
| Supporting RSI mechanisms | 203 |
| Related but not RSI | 147 |
| Inconclusive | 172 |
| Failed or contradicted | 184 |
| Untested or blocked | 49 |
| Generational studies, hand-audited | 4 |
| Packages whose own verifier passed a clean-room run (integrity, not science) | 371 |
| Independent artifact reproductions | 1 (Darla Brown, KSR-81R engine) |
| Independent scientific replications of an RSI result | none yet |

## Strongest result first, with what limits it

**IMPROVER-1: an evolved improver is better at improving solvers** ([repo @ e3a298f](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d5261433), class 2)

| | |
|---|---|
| What improved | The improver: the program that edits solvers. It edited itself over 8 rounds (A8). |
| Compared with | The original improver I0, from the same start, with the same practice and the same compute; 24 full repeats. |
| Result | Better at improving solvers: **S1 +4.36 points (95% CI 3.23 to 5.46)**; on sealed kinds **S2 +4.15 (3.28 to 4.99)**. Pass mark 1.0. Both scorings agree. |
| Controls | The original making the same 8 rounds of edits (F8); a hand-written improver; LONG (the original with 9 times the compute). |
| **What limits it** | **Not self-caused:** F8, the original's edits, did as well (P2 −0.69). **Not better at making improvers:** P1 +0.9992 against a mark of 1.0 in one scoring and +1.31 in the other; the plan needs both, so not supported. Constructed worlds. Internal scoring only. |
| Reproduced here (internal) | Fresh clone, `verify.sh rerun 5001`: file hashes match, planned tests reproduced exactly, lineage 5001 repeated exactly from nothing: **PASS** ([log](REPRODUCTIONS/IMPROVER-1_verify_rerun_5001.txt)). New untouched seeds not yet run. |

**The other partially verified result: E172** (census, 11 Dec; confirmed by the blind second reading). The system chose its own improvement policy, and that policy produced better improvements on fresh campaigns than its starting policy and a random one, replicated on a second salt. **Limits:** the choice was made inside a policy space designed by people; there was one step only; there was no equal-trial random-search control. IOP-2, SOP-3 and SOP-6 were class 2 in the census. The second reading lowered them to supporting or related, and the reasons are in [SECOND_READING.md](SECOND_READING.md).

**The most important negative results**

- **GENESIS-INF-1 (17 Dec): the learned search prior failed.** Three scorers agree: no gain on unseen functions, no compounding, and a shuffled prior does exactly as well. [EXPERIMENTS/GENESIS-INF-1.md](EXPERIMENTS/GENESIS-INF-1.md)
- **Improvers-of-improvers failed.** KSR-113–124 (six generations of evolved editors made slightly worse editors), V8 RECUR-8 (−0.002), CIE-1 T9, PRS-1, RGN-1, LINEAGE-1/2/3.
- **Recursion loses to plain compute.** V12 (direct search solved more), MERT-3 (direct search won by 12 to 41 points), PROOFOPT-1, CAIN-43 Genesis (worse than the human baseline).
- **RSI-SO-2's held-out gain is contaminated.** It rests on 3 tasks that run the same function as development tasks. Its numbers recompute exactly; the claim is not established.

## Where to go

| If you are… | Read |
|---|---|
| An investor | [EXECUTIVE_EVIDENCE_SUMMARY.md](EXECUTIVE_EVIDENCE_SUMMARY.md), [INVESTOR_DUE_DILIGENCE.md](INVESTOR_DUE_DILIGENCE.md) |
| A researcher | [RSI_VERDICT.md](RSI_VERDICT.md), [RSI_CLAIMS_REGISTRY.md](RSI_CLAIMS_REGISTRY.md), [CAUSAL_ATTRIBUTION.md](CAUSAL_ATTRIBUTION.md), [SCIENTIST_REPRODUCTION_GUIDE.md](SCIENTIST_REPRODUCTION_GUIDE.md) |
| Looking for failures | [FAILED_AND_INCONCLUSIVE_RESULTS.md](FAILED_AND_INCONCLUSIVE_RESULTS.md), [FAILURES/](FAILURES/) |
| Checking coverage | [COMPLETE_REPOSITORY_INVENTORY.md](COMPLETE_REPOSITORY_INVENTORY.md), [REPOSITORY_COVERAGE.json](REPOSITORY_COVERAGE.json) |

All pages: [RSI_MECHANISM_TAXONOMY](RSI_MECHANISM_TAXONOMY.md) · [VERIFIED_RSI_RESULTS](VERIFIED_RSI_RESULTS.md) · [PARTIALLY_VERIFIED_RSI](PARTIALLY_VERIFIED_RSI.md) · [SUPPORTING_MECHANISMS](SUPPORTING_MECHANISMS.md) · [GENERATIONS_AND_LINEAGE](GENERATIONS_AND_LINEAGE.md) · [COMPUTE_ACCOUNTING](COMPUTE_ACCOUNTING.md) · [GENERALIZATION_AND_TRANSFER](GENERALIZATION_AND_TRANSFER.md) · [EVALUATOR_INDEPENDENCE](EVALUATOR_INDEPENDENCE.md) · [INDEPENDENT_REPRODUCTIONS](INDEPENDENT_REPRODUCTIONS.md) · [EXTERNAL_REPLICATION_STATUS](EXTERNAL_REPLICATION_STATUS.md) · [SCIENTIFIC_LIMITATIONS](SCIENTIFIC_LIMITATIONS.md) · [CHANGELOG](CHANGELOG.md)

## Researcher challenge

We want this record attacked. Please: (1) reproduce IMPROVER-1; (2) audit the code; (3) inspect the controls; (4) challenge the causal reading; (5) test held-out generalization; (6) look for contamination or leakage; (7) report conflicting results; (8) submit an independent replication. Open an issue in this repository. **An invitation is not a replication.** Nothing here is externally validated until someone outside does it.
