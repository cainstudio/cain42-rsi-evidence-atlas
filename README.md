# CAIN-42 — RSI evidence atlas

**CAIN-42** (FIRME AI CORPORATION) is a research program on recursive self-improvement (RSI) in program search. It asks two questions. Can a search system find better solvers than a human design, at counted compute? Can it improve the procedure that does the improving? This repository is the program's evidence hub. Every claim is linked to its code, raw data, controls, commit and limitations, and every failure is kept.

| AGI | RSI | Second-order RSI | Level E | Independent scientific replication of RSI |
|:---:|:---:|:---:|:---:|:---:|
| **NOT ESTABLISHED** | **EXPERIMENTAL** | **NOT ESTABLISHED** | **NOT ESTABLISHED** | **NOT OBTAINED** |

**External verification:** **Amanda** (signed, paid offline review: 165 checks across 100 repositories; a review, not a re-run) · **Darla Brown** (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; independence self-declared; [Zenodo](https://doi.org/10.5281/zenodo.25246277)). Every other result below is an internal study.

**Start here →** [Independent researcher guide](INDEPENDENT_RESEARCHER_START_HERE.md) · [RSI evidence dashboard](RSI_EVIDENCE_DASHBOARD.md) · [Master evidence register](research/RSI_EVIDENCE_REGISTER.md) · [Research index](research/index.md) · [Corrections](SCIENTIFIC_CORRECTIONS.md)

> CAIN-42 does not ask researchers to believe its claims. It gives them the evidence, controls, source code, limitations and reproduction steps they need to evaluate those claims independently.

## Status at a glance (17 December 2026)

| Question | Answer | Evidence |
|---|---|---|
| First-order improvement (better solver or search at counted compute) | **Partially supported**: new seeds, same task families | Stream V2, [R-03](research/RSI_EVIDENCE_REGISTER.md#r-03--stream-v2-adaptive-discovery-stream-v-human-design) |
| A better improver | **Partially supported**: not shown to be self-caused | IMPROVER-1, [R-05](research/RSI_EVIDENCE_REGISTER.md#r-05--improver-1-evolved-improver-v-original-improver) |
| Improver that improves its own improvement process (second order) | **Not established** | RSI-SO-1, KSR-81R, [R-04](research/RSI_EVIDENCE_REGISTER.md#r-04--rsi-so-1-preregistered-second-order-test-inside-the-hda-1-package) |
| Self-modification as the cause | **Not established** | SELFMOD-1, [R-07](research/RSI_EVIDENCE_REGISTER.md#r-07--selfmod-1-improver-rewrites-its-own-search-code) |
| Multi-generation compounding | **Not established** | RSI-SO-1 generation steps not significant |
| Valid reliability gate for a confirmatory study | **Not solved** | KSR-147, [R-12](research/RSI_EVIDENCE_REGISTER.md#r-12--ksr-147-independent-generalization-test-of-r7) |

## 📌 LATEST RESEARCH: KSR-147 / KSR-148 (17 December 2026): statistical verification and correction

**This is a research-integrity and method-validation milestone. It is not evidence of RSI.**

A confirmatory second-order study needs a reliability gate: an upper bound on the false-positive rate that stays valid when errors cluster within tasks. KSR-146 proposed "R7": design-effect-adjusted Clopper–Pearson with a fixed **+0.2 ICC margin**, plus a permutation/cluster-t safeguard. KSR-147 tested R7 outside its calibration grid (ρ ≤ 0.3).

- **The +0.2 margin does not generalize.** Coverage falls to **0.920** at ρ = 0.5 (μ = 0.01, C = 100) and to **0.876** at ρ = 0.6. The bar is 0.95. It reaches 0.95 only at about **500 clusters**, an order of magnitude beyond the design.
- **The safeguard adds nothing measurable.** The full R7 gate gives 0.9205 in the same cell.
- **The ICC floor 0.5 is valid only up to ρ = 0.5** (minimum coverage 0.961). Its intervals are **about 3× wider**, its gate power is **0.000**, and it also fails at ρ = 0.6 (0.928–0.945).
- **R6 (point-ICC) is disproven:** 0.8195 in the same cell.
- **Verification:** three separately written code paths agree. All of them are by Claude sessions, so they are internal, not independent teams. A re-run on 17 Dec 2026 reproduced all three outputs byte for byte.
- **Consequence:** the R7 method must not be used for confirmatory claims. No confirmatory second-order study can be preregistered until a valid, powered gate exists. SELFMOD-1 stays **not established**.
- **Corrections are additive:** see [C-1 to C-8](SCIENTIFIC_CORRECTIONS.md), including two old checksum mismatches that are disclosed rather than rewritten.

→ [KSR-147 evidence](research/KSR-147/) · [generalization disclosure](research/KSR-147/KSR147_R7_INDEPENDENT_GENERALIZATION_DISCLOSURE.md) · [KSR-144](research/KSR-144/) · [KSR-145](research/KSR-145/) · [KSR-146](research/KSR-146/) · [integrity audit](KSR147_PUBLICATION_INTEGRITY_AUDIT.md)

## 🔬 LATEST EXPERIMENTAL RSI RESULTS: HDA-1 and Stream V2

These results are on constructed KSR-81R Micro-IR task worlds. They are **first-order**: a better search procedure, not a system that improved its own improver. Source: [cain42-hda1-stream-v2-rsi-evidence @ b18e5ba](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0).

| Experiment | Condition and controls | n | Result (95% CI) | Compute (full-ledger ops) | Status |
|---|---|---:|---|---|---|
| **Stream V2** v human design | `STREAM_V2_FULL_M3` v `HUMAN_M3`; 10 other arms incl. 4× human budget | 30 untouched seeds | **+0.1500** (+0.1307 to +0.1693), 30 wins / 0 losses, 0 FP | **0.6728×** the human's | **Re-executed: 90/90 rows identical** ([re-run](research/reruns/stream-v2-2026-12-17/)) |
| Stream V2 invention ablation | `FULL` v `NO_INVENTION` | 30 | **+0.0967** (+0.0852 to +0.1082) | 1.0028× | re-executed |
| HDA-1 AI-designed v human, MULT=6 | 20 fresh seeds (plus 60 in the frozen run) | 20 | **+0.0783** (+0.0606 to +0.0961) | **1.84×**: less efficient than the human design | verifier 17/17 |
| HDA-1, MULT=3 | same | 20 | **+0.0317** (+0.0093 to +0.0540), **below the +0.05 bar** | 1.34× | verifier 17/17 |
| Human design at 4× budget | `HUMAN_M12_4X` v `HUMAN` | 20 | **+0.0000**: the human design is stream-exhausted | 4× | — |
| RSI-SO-1 second order v first order | preregistered, 7 control arms | 20 | **+0.0200** (−0.0248 to +0.0648): **no effect** | 1.0856× | **NOT ESTABLISHED** |
| RSI-SO-1 cold start (`P_final` v `P0`) | within the second-order arm | 20 | +0.0778 (+0.0216 to +0.1340); **not a transfer test** | — | weak |
| RSI-SO-1 transfer v frozen M0 | equal compute | 20 | **−0.1100** (−0.1686 to −0.0514): worse | 1.31× | negative |

Shapley attribution over the human design's components credits fail-fast screening (**+0.1063**) and the diagnostic prior (+0.0396); two components are inert (0.0000). Primitive invention found three missing building blocks and unlocked the three tasks no arm had solved before. **What this does not show:** gains on new task families, second-order improvement, compounding, or any result outside the organisation's own benchmarks.

## Reproduce in three commands

```bash
git clone https://github.com/cainstudio/cain42-rsi-evidence-atlas.git && cd cain42-rsi-evidence-atlas
python3 -I tools/check_atlas.py                                   # atlas integrity
git clone https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence.git ../hda && \
  python3 -I ../hda/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_REPRODUCTION_PACKAGE/verify_mission_offline.py \
  ../hda/CAIN42_HDA1_RSI_MISSION_2026-12-11 ../hda                 # expects 17/17
```

For full re-runs, see [INDEPENDENT_RESEARCHER_START_HERE.md](INDEPENDENT_RESEARCHER_START_HERE.md) §8.

## Architecture of the evidence

```
experiment repositories (code, frozen plans, raw rows, offline verifiers)
        │  commit-pinned links
        ▼
this atlas ── COMPLETE_EVIDENCE_INDEX.json (757 claims, 7 classes) ── tools/make_atlas.py → DASHBOARD.md
        ├── research/RSI_EVIDENCE_REGISTER.md   headline results, every field
        ├── research/KSR-144 … KSR-147/         statistical line, with scripts and hashes
        ├── research/reruns/                    re-executions done for a release
        ├── EXPERIMENTS/                        one card per hand-audited claim
        └── SHA256SUMS.txt + tools/check_atlas.py (CI workflow in ci/, to be enabled)
```

## Known limitations

All benchmarks are constructed by the same organisation. Second-order tests are null or untested. Stream V2 was developed and scored on the same task families. Its human baseline is capped. The R7 reliability gate is unsolved. The frozen HDA-1 verifier is not published. Every verification except Amanda's review and Darla Brown's KSR-81R reproduction is internal. Full list: [RSI_EVIDENCE_DASHBOARD.md §6](RSI_EVIDENCE_DASHBOARD.md#6-scientific-limitations-and-open-blockers).

## Roadmap (in priority order)

1. A valid, powered reliability gate (cluster escalation or a better ICC estimator), with an outside methods review.
2. ITI-1: a matched test of whether a self-improved improver makes better improvers, at equal compute, on a sealed set. (IMPROVER-2, a smaller unsealed test of this, ran on 17 Dec and failed.)
3. Stream V2 on task families it was not developed on.
4. An unaffiliated re-implementation of one RSI experiment.

---

## Census of all RSI claims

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
| Failed or contradicted | 185 |
| Untested or blocked | 48 |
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
