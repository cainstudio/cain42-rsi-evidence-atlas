# CAIN-42 — research index

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED**

External verification so far: Amanda (signed, paid offline review, 165 checks across 100 repositories) · Darla Brown (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; independence self-declared). Every other study here is an internal study.

Start here: [INDEPENDENT_RESEARCHER_START_HERE.md](../INDEPENDENT_RESEARCHER_START_HERE.md) · [RSI_EVIDENCE_DASHBOARD.md](../RSI_EVIDENCE_DASHBOARD.md) · [master register](RSI_EVIDENCE_REGISTER.md) · [corrections](../SCIENTIFIC_CORRECTIONS.md)

The status words follow the scale in the [master register](RSI_EVIDENCE_REGISTER.md#classification-scale). "Independently verified" here means a separately written code path inside the project, never an outside team.

---

## By scientific category

### First-order improvement

| Study | Status | Result | Protocol / code | Raw data | Verifier / re-run |
|---|---|---|---|---|---|
| Stream V2 | EXECUTED · REPRODUCED (re-run) · PARTIALLY SUPPORTED | +0.1500 at 0.6728× ops | [stream_v2.py](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0/src/cain_hda2_rsi) | [CAIN_COMPUTE_MATCHED_COMPARISONS.json](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_COMPUTE_MATCHED_COMPARISONS.json) | [offline verifier](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_REPRODUCTION_PACKAGE) · [re-run 17 Dec](reruns/stream-v2-2026-12-17/) |
| HDA-1 | EXECUTED · NOT ESTABLISHED as RSI | +0.0783 at 1.84× ops; +0.0317 at MULT=3 | [preregistration](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0/artifacts/hda) · [frozen code](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0/cain) | [HDA1_FORENSIC_AUDIT_AND_FRESH20.json](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/HDA1_FORENSIC_AUDIT_AND_FRESH20.json) | offline verifier 17/17 |
| Primitive invention | EXECUTED | +0.0967 ablation | [primitive_inventor.py](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_AUTONOMOUS_PRIMITIVE_INVENTOR) | [CAIN_PRIMITIVE_VALIDATION_RESULTS.json](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_PRIMITIVE_VALIDATION_RESULTS.json) | re-run 17 Dec |
| SELFMOD-1 | EXECUTED · NOT ESTABLISHED | +0.025, p = 0.44 | [Genesis ∞ selfmod/](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7ee/selfmod) | [SELFMOD-1-RAW](SELFMOD-1-RAW/) (2,880 rows) | KSR-146 clean-room verifier: PASS |
| GENESIS-INF-1 | DISPROVEN | shuffled prior = learned prior | [Genesis ∞ inf1/](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/c347053b46a3e3484c6eb9a745407fa8a7bf46f5/inf1) | same | three scoring paths |

### Second-order improvement (improving the improver)

| Study | Status | Result | Source |
|---|---|---|---|
| KSR-81R | Engine REPRODUCED externally · second-order claim SUPERSEDED → NOT ESTABLISHED | +0.0433 at equal compute, below 0.05 | [correction](https://github.com/cainstudio/cain42-ksr81r-evidence/blob/master/CORRECTION_2026-12-15.md) · [reproduction](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown) |
| KSR-143R | EXECUTED · REPRODUCED (internal re-run of B and 2b, 18 Dec: every reported number matches) · second-order gain NOT ESTABLISHED | +0.0433 (CI +0.0208 to +0.0659) at 1.001× compute, below 0.05; −0.0067 at 1.162× | [KSR-143R/](KSR-143R/): original code, preregistrations, seeds, regenerated rows, `verify_ksr143r_public.py`, `reproduce.sh` |
| IMPROVER-2 | EXECUTED · NOT ESTABLISHED (self-directed edits, successor, compounding all null) · raw output re-run 18 Dec: identical | self-directed meta changed no policy; G2 = G3 = G1 | [IMPROVER-2/](IMPROVER-2/) (deviations from plan listed in its PUBLICATION_NOTE) |
| Genesis V3 meta diagnostics | EXPLORATORY · outputs re-run 18 Dec: identical | meta-successor −0.14 v parent; 2× budget +1.23 | [GENESIS-V3-META-DIAGNOSTICS/](GENESIS-V3-META-DIAGNOSTICS/) |
| Evaluator fidelity (Genesis V3 toy, V4 micro-IR pilot) | EXECUTED · RELATED BUT NOT RSI · rechecked 18 Dec (toy: headline reproduced, rows not byte-identical; micro-IR: rescored, identical) | visible scorer inflated +0.26 / +1.49, real gain unchanged; train-only gate 85.7% false positives | [EVALUATOR-FIDELITY/](EVALUATOR-FIDELITY/RECHECK_2026-12-18.md) |
| ROUNDS-1 (development) | DEVELOPMENT ONLY (8 seeds, nothing frozen) | rounds8 +1.89 held-out, but one long run with a recheck +2.00: a repair, not a method | [ROUNDS-1-DEV/](ROUNDS-1-DEV/) |
| RSI-SO-1 | EXECUTED · NOT ESTABLISHED | +0.0200 (CI −0.0248 to +0.0648) v first order | [results](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_SECOND_ORDER_RSI_RESULTS.json) · [preregistration](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_SECOND_ORDER_RSI_PREREGISTRATION.md) |
| IMPROVER-1 | PARTIALLY SUPPORTED | +4.36; not shown to be self-caused | [repo e3a298f](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526) · [card](../EXPERIMENTS/IMPROVER-1.md) |
| ITI-1, IMPROVER-2 | PROPOSED (no result) | — | [Genesis ∞](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY) · [card](../EXPERIMENTS/ITI-1.md) |

### Statistical methodology and reliability

| Study | Status | Content |
|---|---|---|
| [KSR-144](KSR-144/) | PROPOSED (design) | preregistration draft, control matrix, power analysis, reliability protocol; i.i.d. bound shown anti-conservative |
| [KSR-145](KSR-145/) | EXECUTED | R6 calibration (DISPROVEN), SELFMOD-1 scoring validation, decision register |
| [KSR-146](KSR-146/) | SUPERSEDED | R7 +0.2 ICC margin, scorer and random-state corrections, clean-room verifier |
| [KSR-147](KSR-147/) | EXECUTED · INDEPENDENTLY VERIFIED (internal) | R7 does not generalize (0.920 at ρ = 0.5); ICC floor 0.5 valid only to ρ = 0.5 with zero power; the safeguard adds nothing |
| KSR-148 | publication step | this PR series; [integrity audit](../KSR147_PUBLICATION_INTEGRITY_AUDIT.md) |

### Verification, reproduction and audits

- [Master evidence register](RSI_EVIDENCE_REGISTER.md) (R-14 lists every verifier package and its status)
- [Re-runs performed for this release](reruns/)
- [Scientist reproduction guide](../SCIENTIST_REPRODUCTION_GUIDE.md) · [Independent researcher start page](../INDEPENDENT_RESEARCHER_START_HERE.md)
- [External validation audit](../EXTERNAL_VALIDATION/AUDIT_REPORT.md) · [Second reading](../SECOND_READING.md) · [Evaluator independence](../EVALUATOR_INDEPENDENCE.md)
- [Compute accounting](../COMPUTE_ACCOUNTING.md) · [Causal attribution](../CAUSAL_ATTRIBUTION.md)

### Corrections, failures and disclosures

- [SCIENTIFIC_CORRECTIONS.md](../SCIENTIFIC_CORRECTIONS.md): every correction, superseded additively
- [FAILED_AND_INCONCLUSIVE_RESULTS.md](../FAILED_AND_INCONCLUSIVE_RESULTS.md) · [FAILURES/](../FAILURES/)
- [HDA-1 public research disclosure](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_PUBLIC_RESEARCH_DISCLOSURE.md)
- [LIMITATIONS.md](../LIMITATIONS.md) · [SCIENTIFIC_LIMITATIONS.md](../SCIENTIFIC_LIMITATIONS.md)

### Architecture

- [RSI mechanism taxonomy](../RSI_MECHANISM_TAXONOMY.md) · [Supporting mechanisms](../SUPPORTING_MECHANISMS.md) · [Generations and lineage](../GENERATIONS_AND_LINEAGE.md)
- [How this atlas is built and updated](../UPDATE_PROCESS.md)

---

## Chronological

| Date (2026) | Item | Status |
|---|---|---|
| 7–8 Dec | Amanda's signed offline review | external review |
| 11 Dec | HDA-1, Stream V2, primitive inventor, RSI-SO-1 | see above |
| 15 Dec | KSR-81R correction; Darla Brown's engine reproduction; HDA-1 timestamp packaging fix | — |
| 17 Dec | HDA-1 frozen files restored, verifier 17/17 (`b18e5ba`) | — |
| 17 Dec | IMPROVER-1 final, GENESIS-INF-1 final, atlas v1.0–v1.2.1 | — |
| 17 Dec | KSR-144 → KSR-147 statistical line; SELFMOD-1 scored | see above |
| 17 Dec | KSR-148 publication (PR #1) and this evidence presentation (PR #2), including the Stream V2 re-run | PR #1 merged (`f0f6c54`); PR #2 is this release |

## Open scientific questions

1. Can any estimator be both valid (≥ 0.95 coverage) and adequately powered in the clustered rare-failure regime at feasible cluster counts?
2. Does a better improver make a better improver again, beyond equal-compute controls (ITI-1, IMPROVER-2)?
3. Do Stream V2's gains survive on task families it was not developed on?
4. Will an unaffiliated researcher re-implement an RSI experiment and report the result?

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**
