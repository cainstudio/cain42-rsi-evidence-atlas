# CAIN-42 — master RSI evidence register

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED**

External verification so far: **Amanda** (signed, paid offline review: 165 checks across 100 repositories; a review, not a re-run) · **Darla Brown** (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks, attestation 11/11; independence self-declared; [Zenodo 10.5281/zenodo.25246277](https://doi.org/10.5281/zenodo.25246277)). Neither covered any study below except KSR-81R.

This register lists the headline results a reviewer is most likely to ask about, with every field the review needs. Each row was checked against its source on 17 December 2026 (UTC). The full census of 757 candidate claims, with their classes, is in [`COMPLETE_EVIDENCE_INDEX.json`](../COMPLETE_EVIDENCE_INDEX.json) and [`RSI_CLAIMS_REGISTRY.md`](../RSI_CLAIMS_REGISTRY.md). Where this register and the census disagree, the lower RSI credit applies.

## Classification scale

| Label | Meaning here |
|---|---|
| PROPOSED | A design or hypothesis is written down. Nothing has run. |
| IMPLEMENTED | The code exists and runs. No controlled result yet. |
| EXECUTED | A controlled run produced a result, and the result is published. |
| REPRODUCED | The result was re-derived again: from the raw rows by a verifier, or by a rerun. The row says which. |
| INDEPENDENTLY VERIFIED | A second codebase, written separately, reaches the same result. Here this is always **internal** (another Claude session), unless the row says otherwise. |
| PARTIALLY SUPPORTED | Some preregistered tests pass and at least one critical test is missing or fails. |
| NOT ESTABLISHED | The decisive test was run, and it did not meet its bar. |
| DISPROVEN | The decisive test shows that the claim is false under the tested conditions. |
| SUPERSEDED | A later correction replaces the claim. The original files stay unchanged. |

Two labels can apply to one row. For example, a run can be EXECUTED and its hypothesis NOT ESTABLISHED.

---

## R-01 · KSR-81R confirmatory engine (second-order claim)

| Field | Value |
|---|---|
| Question | Does a recursive (meta-improving) arm beat non-recursive arms at equal compute? |
| Hypothesis | Second-order gain ≥ 0.05 solve rate at equal compute. |
| Design | Frozen engine, preregistered checker, Micro-IR task domains (algebraic, graph, sequential, dynamic). |
| Controls | Compute-matched and larger-budget arms (P7, P8), compounding contrast (P13). |
| Compute accounting | Full-ledger operation counts. **Defect:** the P7/P8/P13 control arms reset their library every generation. |
| Sample / seeds | Original run as published; the correction (KSR-143R) used 40 fresh seeds. |
| Result | Corrected: with the library kept, the recursive arm leads by **+0.0433** (95% CI +0.0208 to +0.0659) at 1.001× compute. That is **below the study's 0.05 bar**. |
| Reproduction | **REPRODUCED externally (engine only):** Darla Brown, signed, 14/14 primary and 2/2 structural results match; the attestation verifies 11/11. |
| Independent scientific replication | Not obtained. The reproduction re-ran the frozen engine. It is not a new test of the hypothesis. |
| Limitations | Constructed task worlds; the original controls were flawed (corrected 15 Dec 2026). |
| Source | [cain42-ksr81r-evidence `CORRECTION_2026-12-15.md`](https://github.com/cainstudio/cain42-ksr81r-evidence/blob/master/CORRECTION_2026-12-15.md) (`f1bf280`) · [cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown) (`c65c37a`) |
| **Classification** | Engine: **REPRODUCED**. Second-order claim: **SUPERSEDED → NOT ESTABLISHED** (no second-order gain at equal compute). |

## R-02 · HDA-1 (AI-designed search vs human design)

| Field | Value |
|---|---|
| Question | Does the AI-designed search mechanism (`AI_SG`) beat the human-designed one (`HUMAN`) on KSR-81R tasks? |
| Hypothesis | `AI_SG − HUMAN` ≥ +0.05 solve rate (preregistered SESOI), with 0 false positives. |
| Design | Frozen HDA-1 (8 files, RFC 3161 timestamp); paired seeds; budget multipliers MULT = 3, 6, 12. |
| Controls | `HUMAN` at the same multiplier; `HUMAN` at 4× budget (`HUMAN_M12_4X`); brute-force `AI_BF`; `DEFAULT`. |
| Compute accounting | Full-ledger ops. Deviation D1: `confirm.py` used `eval_ops_total`; the verifier enforces full-ledger ops. |
| Sample / seeds | Frozen confirmation: 60 fresh drand seeds at MULT=6 (salts A and B). Re-confirmation: 20 fresh seeds (`cain42\|phase1_20seed_confirm_v1`, offset 510000). |
| Result | MULT=6 frozen: **+0.0756** (95% CI +0.0634 to +0.0878, salt A) and **+0.0589** (+0.0459 to +0.0718, salt B), at **1.878× / 1.865×** the human's ops. 20-seed re-confirmation: MULT=6 **+0.0783** (CI +0.0606 to +0.0961) at **1.836×** ops; MULT=3 **+0.0317** (CI +0.0093 to +0.0540) at 1.339× ops, **below the SESOI**. `HUMAN_M12_4X − HUMAN` = **+0.0000**: the human design is stream-exhausted, not budget-bound. |
| Shapley attribution (2⁴ factorial of human components) | Fail-fast screening **+0.1063** solve / −33,570 ops; diagnostic prior **+0.0396** / −11,665 ops; `dedup_semantics` and `adv_screen_first` **0.0000** (inert). |
| Frontier / primitive invention | 37/40 KSR-81R tasks reachable with library two-stage composition, 39/40 with dual stage-1 list primitives, 40/40 with depth-3 composition. The inventor found `cc_min_val`, `running_min` and `horner_97_vec`, which unlocked the three 0%-solved tasks. |
| Reproduction | Offline verifier **17/17 PASS** on a fresh clone (17 Dec 2026, this audit), after the eight frozen files were restored (`b18e5ba`). The HDA-1 arms were not re-executed in this audit. |
| Independent verification | None outside. The atlas's two internal readers disagreed (class 3 v class 4); class 4 is used. |
| Limitations | The MULT=6 win costs ~1.84–1.88× compute, so it is less efficient per operation than `HUMAN`. The gain is attributed to human-designed components. Same organisation's benchmark. `reproduce.sh` expects `cain/hda2_rsi/*.py`, but the code is published at `src/cain_hda2_rsi/`. Copying it restores the re-run (shown for Stream V2). `cain/hda/verify_hda1_offline.py`, the frozen HDA-1 verifier, is not in the package. |
| Source | [cain42-hda1-stream-v2-rsi-evidence](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/b18e5baa00d6ee5801e593961784df5dc4a246b0) `HDA1_FINAL_CONFIRMATORY_REPORT.md`, `HDA1_COMPONENT_ABLATIONS.json`, `HDA1_FORENSIC_AUDIT_AND_FRESH20.json` |
| **Classification** | **EXECUTED; statistics REPRODUCED by the offline verifier.** As RSI: **NOT ESTABLISHED** (atlas class 4, related but not RSI). |

## R-03 · Stream V2 (adaptive discovery stream v. human design)

| Field | Value |
|---|---|
| Question | Can a redesigned search stream beat `HUMAN` at **lower** actual compute? |
| Hypothesis | `STREAM_V2_FULL_M3 − HUMAN_M3` ≥ +0.05 with CI > 0, full-ledger ops ratio ≤ 1.0, 0 false positives. |
| Design | Design iterations on dev seeds only; then **30 untouched confirmatory seeds** (`cain42\|v2_confirm_v1`, offset 710000). |
| Controls | `HUMAN_M3`, `HUMAN_4X_M12`, `FROZEN_AI_BF_M3/M6`, `EXISTING_AI_SG_M6`; ablations `NO_INVENTION`, `NO_DIAGNOSIS`, `SINGLE_GEN`, `RANDOMIZED`. |
| Compute accounting | Full-ledger ops. Stream V2 used **14,791.4** v HUMAN **21,985.6** = **0.6728×**. |
| Result | Solve **0.9789** v **0.8289**: **+0.1500** (95% CI **+0.1307 to +0.1693**), 30 wins / 0 losses, **0 false positives**. Unseen `dynamic` domain: +0.1400 (CI +0.1038 to +0.1762). Invention ablation (`FULL − NO_INVENTION`): **+0.0967** (CI +0.0852 to +0.1082) at 1.0028× compute. `STREAM_V2_FULL_M2`: 0.9622 at 0.603× ops. |
| Reproduction | (1) The offline verifier recomputes the diff, CI, ops ratio and FP count from the raw rows: **PASS**. (2) **Re-executed on 17 Dec 2026** from the public code: 3 arms (`STREAM_V2_FULL_M3`, `STREAM_V2_NO_INVENTION`, `HUMAN_M3`) × 30 confirmatory seeds. **All 90 rows are identical** to the published raw rows (solve, ops, transfer, FP), and the re-run gives +0.1500 [0.1307, 0.1693], 0.6728×, and +0.0967 [0.0852, 0.1082]. Script and output: [`research/reruns/stream-v2-2026-12-17/`](reruns/stream-v2-2026-12-17/). The code is public in `src/cain_hda2_rsi/`, and its hashes match `ENVIRONMENT.json`. It imports `cain.hda2_rsi`, so copy it to `cain/hda2_rsi/` first (see START_HERE §8). |
| Independent verification | None outside. The atlas's internal readers: class 5 v class 4; class 5 (inconclusive) is used. |
| Limitations | **First-order only.** Stream V2 is a better fixed search procedure. It was written during the mission, and the package does not show that the system produced its own design. The seeds are untouched, but the **task families are the same** KSR-81R families the design and the inventor were developed on; only the seeds are new. The human baseline does not improve with 4× budget, so "less compute" is measured against a capped baseline. Dev seeds are described inconsistently (`100001-100002` v `offset 150000`). |
| Source | [`CAIN_COMPUTE_MATCHED_COMPARISONS.json`](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_COMPUTE_MATCHED_COMPARISONS.json), [`CAIN_FINAL_EVOLUTION_REPORT.md`](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_FINAL_EVOLUTION_REPORT.md) |
| **Classification** | **EXECUTED; REPRODUCED (internal re-execution, 90/90 rows identical). First-order: PARTIALLY SUPPORTED** (held-out seeds, not held-out tasks). Second-order: not tested by this experiment. |

## R-04 · RSI-SO-1 (preregistered second-order test inside the HDA-1 package)

| Field | Value |
|---|---|
| Question | Does a system that also improves its meta-improver (`SECOND_ORDER_RSI`) beat one with a fixed meta-improver? |
| Hypothesis | Preregistered (RFC 3161 timestamp); decision rule in `CAIN_SECOND_ORDER_RSI_PREREGISTRATION.json`. |
| Design | Four generations; meta-levers M and meta-meta upgrade operators P (both **human-defined** search spaces). |
| Controls | `FIRST_ORDER_STATIC_META`, `FROZEN_M0_EQUAL_COMPUTE`, `RANDOM_META_EQUAL_COMPUTE`, `SINGLE_GEN_META`, `HUMAN_DESIGNED_META`, `NO_INHERITANCE_ABLATION`, `INHERITANCE_ONLY_FROZEN_M`. |
| Compute accounting | Full-ledger ops; v first-order 1.0856×; v frozen M0 1.3084×. |
| Sample / seeds | 20 fresh drand seeds. |
| Result | **Second-order v first-order: +0.0200** (95% CI −0.0248 to +0.0648), 7 wins / 7 losses: **no detectable difference**. Pure-mechanism Gen-4: +0.0222 (−0.0273 to +0.0717). v frozen M0 at equal compute: +0.0250 (−0.0173 to +0.0673); **transfer v frozen M0: −0.1100 (−0.1686 to −0.0514), significantly worse.** v human-designed meta: −0.0217. Generation steps: Gen1→2 −0.022, Gen2→3 +0.022, Gen3→4 +0.050, none significant. Cold start (`P_final` v `P0` within the second-order arm): **+0.0778** (+0.0216 to +0.1340). Inheritance v no inheritance: +0.0267 (−0.0207 to +0.0740). Inheritance only v frozen M0: **−0.0750** (−0.0909 to −0.0591). |
| Reproduction | Offline verifier recomputes mean, CI, verdict and FP count: **PASS** (this audit). |
| Limitations | The package's own verdict is `SECOND_ORDER_RSI_PARTIALLY_SUPPORTED` under its preregistered rule, but the primary second- v first-order contrast is null. The +0.0778 cold-start figure compares two improvers from the same arm. It is **not** a transfer result (see the atlas card). |
| Source | [`CAIN_SECOND_ORDER_RSI_RESULTS.json`](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_SECOND_ORDER_RSI_RESULTS.json) |
| **Classification** | **EXECUTED. Second-order RSI: NOT ESTABLISHED.** Multi-generation compounding: NOT ESTABLISHED. |

## R-05 · IMPROVER-1 (evolved improver v original improver)

| Field | Value |
|---|---|
| Question | Is an improver that edited itself for 8 rounds better at improving solvers than the original? |
| Result | S1 **+4.36** points (95% CI 3.23 to 5.46); S2 on sealed kinds +4.15 (3.28 to 4.99). P1 "better at making improvers" +0.9992 (0.27 to 1.70), mark 1.0 **not met**. P2 "self-editing was the cause" −0.69 (−1.56 to 0.17) **not supported**: the original improver making the same edits did as well (S4). |
| Controls | Frozen E0, E0-made edits (S4), equal budget. |
| Source | [cain42-improver-1-self-improvement-test `e3a298f`](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526) · atlas card [`EXPERIMENTS/IMPROVER-1.md`](../EXPERIMENTS/IMPROVER-1.md) |
| **Classification** | **PARTIALLY SUPPORTED** (atlas class 2: a better improver, but not shown to be self-caused or to compound). |

## R-06 · E172 (system-selected improvement policy)

| Field | Value |
|---|---|
| Result | The system-selected policy beat its own earlier policy (+0.067) and a random policy; replicated internally (+0.077). |
| Limitations | Designed policy space; deliberately weak start; no equal-trial random-search control. |
| Source | atlas census row `RSIE-75775a6e` ([card](../EXPERIMENTS/RSIE-75775a6e.md)) |
| **Classification** | **PARTIALLY SUPPORTED** (atlas class 2). |

## R-07 · SELFMOD-1 (improver rewrites its own search code)

| Field | Value |
|---|---|
| Question | Does self-modification of the improver beat a hand-written improvement at equal budget? |
| Sample | 20 seeds × 8 arms × 18 held-out tasks = 2,880 rows. Controls: FROZEN, EXTRA_SEARCH, RANDOM_EDIT, MEMORY_ONLY, SHUFFLED, HAND. |
| Result | Primary (Outcome A): SELF_MOD − FROZEN **+0.025** (bootstrap 95% lower bound −0.069, p(≤ 0) ≈ 0.44), and the same null against every other control; the hand-written arm HAND (0.20) beat SELF_MOD (0.1667). Machinery curve (Outcome B, after a scorer-key fix): 2 → 5 → 6 → 6, a plateau. |
| Provenance | The run package was written and run by an outside agent (the opencode app), not by the study's owner; the original sealed set is therefore declared **used** (atlas provenance correction). |
| Caveat | The protected fresh-input re-check was **not** run. The scores trust the runner's own `solved` field. |
| Reproduction | **REPRODUCED (internal).** The raw rows are public in [`research/SELFMOD-1-RAW/`](SELFMOD-1-RAW/): `heldout.jsonl` (2,880 rows, SHA-256 `919047dc…f973`), `arms_meta.json`, and `seeds.txt` (from Genesis ∞ `7e6d7ee`). The KSR-146 clean-room verifier, re-run on them on 17 Dec 2026, gives **PASS** (+0.0250, lower 95% −0.0694; Outcome B 2→5→6→6). Command: `cd research && python3 -I KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py SELFMOD-1-RAW/heldout.jsonl SELFMOD-1-RAW/arms_meta.json SELFMOD-1-RAW/seeds.txt`. |
| Source | [`research/KSR-145/SELFMOD1_SCORING_VALIDATION.md`](KSR-145/SELFMOD1_SCORING_VALIDATION.md), [`selmod1_score.json`](KSR-145/selmod1_score.json), [KSR-146 clean-room verifier](KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py); summaries: [`research/KSR-147/KSR147_BASELINE_VERIFICATION.md`](KSR-147/KSR147_BASELINE_VERIFICATION.md) §5, [`SCIENTIFIC_CORRECTIONS.md`](../SCIENTIFIC_CORRECTIONS.md) C-3. Plan, runner and scorers A + B are public at [Genesis ∞ `7e6d7ee` `selfmod/`](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7ee/selfmod); runner: [cain42-recursive-self-improvement-proof](https://github.com/cainstudio/cain42-recursive-self-improvement-proof), provenance [Genesis ∞ `82638f4`](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/82638f4) |
| Stale record | The atlas card [`EXPERIMENTS/SELFMOD-1.md`](../EXPERIMENTS/SELFMOD-1.md) still says "not run" (class 7). That card predates the scoring. It is left unchanged, and this row supersedes it. |
| **Classification** | **EXECUTED. First-order self-modification: NOT ESTABLISHED.** |

## R-08 · GENESIS-INF-1 (learned search-order prior)

| Field | Value |
|---|---|
| Result | G1 − G0 solve +0.0636 (lower bound 0.000, p 0.353); G2 − shuffled −0.0045; the shuffled prior equals G1 on every family. All gates FAIL. |
| Controls | G0 no prior, SHUFFLED_G2, RANDOM_ORDER, equal 60,000-op budget, 20 drand seeds. |
| Verification | Three internal scoring paths written separately (scorer A `014defc`, scorer B `e66c731`, `inf1_verify.py`) agree. |
| Source | [Genesis ∞ `c347053`](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/c347053b46a3e3484c6eb9a745407fa8a7bf46f5/inf1) |
| **Classification** | **EXECUTED; INDEPENDENTLY VERIFIED (internal); hypothesis DISPROVEN under the tested conditions.** |

## R-09 · KSR-144 (preregistration design for a confirmatory RSI study)

| Field | Value |
|---|---|
| Content | Design, control matrix, power analysis, reliability protocol and synthetic simulations for a future confirmatory second-order study. |
| Finding | Identified that the i.i.d. Clopper–Pearson reliability bound is anti-conservative under clustered errors (coverage 0.75 at ICC 0.3). |
| Availability | Published in this release: [`research/KSR-144/`](KSR-144/) (design and synthetic simulations only; the preregistration draft was never frozen). See its `PUBLICATION_NOTE.md`; correction C-1. |
| **Classification** | Design: **PROPOSED**. i.i.d. bound: **DISPROVEN** as a gate. |

## R-10 · KSR-145 (R6 estimator; SELFMOD-1 scoring)

| Field | Value |
|---|---|
| Finding | R6 (design-effect-adjusted Clopper–Pearson with point ICC) under-covers: best 0.919 at 500 clusters; boundary false acceptance 0.124 at ρ = 0.3; minimum 0.700 over the KSR-147 held-out grid. |
| Defect | `r6_methods.py` drew from an unseeded RNG (three runs, three hashes). Disclosed as C-4. |
| Availability | Published in this release: [`research/KSR-145/`](KSR-145/). `r6_results.json` fails its original manifest because of the unseeded RNG (disclosed, C-4). R6 is also re-tested by `r7_generalization.py` (point-ICC column). |
| **Classification** | R6: **DISPROVEN**. |

## R-11 · KSR-146 (R7 reliability gate: +0.2 ICC margin)

| Field | Value |
|---|---|
| Original claim | Design-effect CP with ICC + 0.2 (capped at 0.9) reaches 0.969–0.997 coverage, plus a permutation/cluster-t safeguard. |
| Availability | Published in this release: [`research/KSR-146/`](KSR-146/). The original manifest has one stale entry (C-6). The clean-room verifier's §4 still prints "+0.2 margin OK at ρ=0.3", which KSR-147 supersedes. |
| **Classification** | **SUPERSEDED by KSR-147 → DISPROVEN for general use.** |

## R-12 · KSR-147 (independent generalization test of R7)

| Field | Value |
|---|---|
| Question | Does the KSR-146 +0.2 ICC margin keep ≥ 0.95 coverage outside its calibration grid (ρ ≤ 0.3)? |
| Design | Calibration grid of KSR-146: ρ ∈ {0.05, 0.1, 0.3}, C ∈ {100, 200}, cluster sizes 2–20. Held-out conditions: μ ∈ {0.005, 0.01, 0.02}, ρ from 0.3 to 0.6, C from 50 to 500, uniform and skewed cluster sizes, Beta-mixture misspecification. All draws use seeded generators. |
| Result | +0.2 margin: coverage **0.920 at ρ = 0.5** (μ = 0.01, C = 100, unequal sizes; false acceptance 0.08; R6 in the same cell: 0.8195) and **0.876 at ρ = 0.6** (bar: 0.95); rescued only at **≈ 500 clusters**. ICC floor 0.5: minimum coverage **0.961** over ρ ≤ 0.5, intervals **≈ 3× wider**, gate power **0.000** (P(bound ≤ 1%) at a true rate of 0.5%), and it fails at ρ = 0.6 (0.928–0.945). Permutation/cluster-t safeguard: **no measurable coverage contribution** (the full R7 gate gives 0.9205 in the same cell). |
| Verification | Separately written engines agree on every decisive number: `r7_generalization.py`, `r7_independent_verify.py` (written by a concurrent session) and `r7_escalation_and_power.py`. All three were written by Claude sessions on the same machine: they are separate code paths, not independent teams. On 17 Dec 2026 a peer session re-ran all three, and the JSON outputs are byte-identical to the published files. |
| Reproduction | `cd research/KSR-147 && sha256sum -c SHA256SUMS.txt && python3 r7_generalization.py`. Needs numpy and scipy; no CAIN imports. |
| Source | [`research/KSR-147/`](KSR-147/) (first published in `86ff1fe`; merged to main in PR #1, `f0f6c54`) |
| **Classification** | **EXECUTED; INDEPENDENTLY VERIFIED (internal).** R7 +0.2 margin: **DISPROVEN** for general use. ICC floor 0.5: **PARTIALLY SUPPORTED** (valid only to ρ = 0.5, with no power). The confirmatory reliability gate remains **unsolved**. |

## R-15 · LSD-ENGINE (large-scale discovery + recursive improver, development)

| Field | Value |
|---|---|
| Question | Does a compositional discovery engine with a discovery memory and a three-level improver (solver → improver → meta-improver) produce higher-order improvement? |
| Hypothesis | Accumulated discovery memory causes solver improvement (first-order), and the recursive improver then improves capability further (second-order). |
| Design | Typed functional LIR, measured L1–L4 complexity ladder (verified solvability + separation), structured discovery memory, 6 causal arms (no-library, no-improver, no-inheritance, random-modification, frozen baseline, full recursive), 3 generations × 3 seeds, held-out tasks never used for improvement. |
| Controls | No-learning (no library), no-improver, no-inheritance, random-modification, frozen baseline. Equal budget (3000 eval-ops/task), exact eval-ops accounting including improver/meta probes. |
| Result | Learning effect is clean and causal: library-enabled arms solve 0.52–0.57 of held-out tasks vs 0.00–0.14 without the library (≈4×). The recursive improver adds **no** capability over the frozen default at equal solve rate, and spends ~5× more compute. |
| Improver | Does not beat the frozen default. From a naive start it discovers the key lever (`use_library`) in only 1–2 of 6 seeds; it is blind to the L4 value of library reuse because its probe set (L3) does not exercise L4. |
| L2 improver improvement | **PARTIAL** (18 Dec 2026): an improver that validates on *hard* (L4, library-requiring) tasks discovers `use_library` in 7/8 seeds vs 1–2/8 for the frozen easy-probe improver; held-out 0.554 vs 0.482 vs 0.143 (no-improver). Not more compute-efficient. |
| L3 second-order | **PARTIAL** (18 Dec 2026): the meta-improver adopts `probe_levels=hard` in ~25–38% of seeds vs 0% for the no-meta control. Not reliable. |
| B5 candidate-generation invention | **PARTIAL** (18 Dec 2026): candidate generation refactored into a modifiable *recipe* (ordered rule groups). A recipe-mutable improver discovers the `library_reuse` rule in 3/8 seeds vs 0/8 for parameter-tuning-only; held-out 0.446 vs 0.482 (parameter tuning) vs 0.143 (frozen naive) vs 0.143 (2× extra search). The improver *selects and inserts* a human-designed rule (level-2 recombination); it does not invent a new operator. |
| B6 discovery-mechanism evolution | **PASS on B5's three bottlenecks** (18 Dec 2026): structural-first selection (evaluate every missing rule) makes `library_reuse` discovery reliable (8/8 vs 3/8); a predictive cheap pre-screen halves improver compute (108k→50.5k ops) at equal held-out (0.571); causal vs 2× extra search (0.571 vs 0.143). Still selects human-designed rules — no autonomous operator/algorithm invention (levels 4–6 not tested). |
| B7 autonomous invention of the improvement engine | **NULL / NOT-IMPROVED (honest)** (18 Dec 2026): the predictor was parameterized (probe/budget/score/top_k) and searched, but the config space is flat — no config beats the human default (all 50,330 ops). Diagnosis: the 29-task single-domain bank is hand-tuned/saturated, so there is nothing better to invent; genuine invention requires a harder/different task distribution (the L6 gap). Literature: MetaSkill-Evolve shows the meta-loop's value is largest when the task level is *not* saturated. |
| Compounding / higher order | **None.** Held-out rate flat across generations; L4/L5/L6 NOT ESTABLISHED. |
| Source | [`cainstudio/cain42-lsd-large-scale-discovery`](https://github.com/cainstudio/cain42-lsd-large-scale-discovery) @ `42660bf` · [detail](LSD-ENGINE/README.md) |
| **Classification** | **DEVELOPMENT RESULT; EXECUTED.** L1 solver improvement via learning: **SUPPORTED** (clean causal effect, internal, constructed tasks). L2/L3/B5: **PARTIAL**. L4/L5/L6: **NOT ESTABLISHED**. |

## R-16 · LIB-1 (LA node, public substrate): inherited self-invented library

| Field | Value |
|---|---|
| Question | Does a lineage that invents library primitives by compressing its own solved programs, gates them on validation tasks and passes them to the next generation (G0 → G3) solve more held-out tasks than the alternatives? |
| Design | 32 drand-seeded worlds (round 6739940); 6 arms: BASE, MATCHED (same total compute, no library), LIB_INHERIT, LIB_RANDOM, FRAGMENT_CACHE, FRESH_LINEAGE; held-out motif, unseen-motif and structural tasks. Preregistration frozen in `78ea96b` before the seed round (self-reported committer time). **Public substrate on the LA node, not Miami's private RSI-X engine.** |
| Result | vs random library **+0.233** [+0.170, +0.302]; vs fresh lineage **+0.172** [+0.119, +0.231]; **vs equal-compute plain search −0.020 [−0.091, +0.056] (primary, not supported)**; gap to compute shrinks G1→G3 **−0.061** [−0.102, −0.023]; unseen-motif transfer −0.200; structural tasks vs no library −0.061 (harm) |
| Independent review | Non-author session b731b1: all 32 worlds re-executed byte-identical; contrasts recomputed with separate code (match); tamper suite 6/6. Gate rejected 9/210 candidates and 118/201 promotions had zero measured gain; every unfamiliar-task loss vs no library is budget exhaustion (190/190 structural, 105/105 unseen). Verifier gap found: a pre-commit forgery outside the predictable 4-world rerun sample passes `verify.py --rerun 4` (published data unaffected) |
| Deviations | Seeds derived from one drand relay at derivation time (preregistration required two; four agree later). Single author family; internal verification is not independent replication |
| Source | [`la-lib1-90ab58` @ `d5005f4` REPORT.md](https://github.com/cainstudio/cain43-rsi-improver-001/blob/d5005f4452880581386997a28899a5b5712e7f28/REPORT.md) · [review `la-arx-review-b731b1` @ `47bf21c`](https://github.com/cainstudio/cain43-rsi-improver-001/blob/47bf21c4ac84b51f106c4f73b404837579eacc9c/evidence/adaptive-recursive-evolution/00_LIB1_FORENSIC_REVIEW.md) · [verifier red team](https://github.com/cainstudio/cain43-rsi-improver-001/blob/47bf21c4ac84b51f106c4f73b404837579eacc9c/evidence/adaptive-recursive-evolution/15_VERIFIER_RED_TEAM.md) |
| **Classification** | **EXECUTED; PREREGISTERED; REPRODUCED INTERNALLY (32/32).** Verdict `INHERITANCE_SPECIFIC_BUT_COMPUTE_EXPLAINED`. L1 vs equal-compute search: **NOT ESTABLISHED**. Compounding: **evidence against** in this setting. Transfer: **negative**. Independent external replication: **none yet**. |

## R-13 · KSR-148 (publication and integrity step)

| Field | Value |
|---|---|
| Content | Publication of KSR-147, the correction register C-1 to C-6 and the publication integrity audit. |
| Status | PR #1 merged on 17 Dec 2026 (`f0f6c54`). |
| **Classification** | Not an experiment. It is a research-integrity milestone. **It is not evidence of RSI.** |

## R-14 · Verifier packages that exist publicly

| Package | What it checks | Status on 17 Dec 2026 |
|---|---|---|
| [HDA-1/Stream V2 `verify_mission_offline.py`](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/blob/b18e5baa00d6ee5801e593961784df5dc4a246b0/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_REPRODUCTION_PACKAGE/verify_mission_offline.py) | integrity, timestamps, recomputed statistics | **17/17 PASS** (fresh clone, this audit) |
| [KSR-147 engines](KSR-147/) | R7 coverage and power | 11/11 hashes OK; all 3 scripts re-run, outputs byte-identical (17 Dec 2026) |
| [`tools/check_atlas.py`](../tools/check_atlas.py) | atlas hashes, counts, cards, no zero counters | **PASS** on this branch |
| [cain-43-independent-reproduction `verify_cain42_external.py`](https://github.com/cainstudio/cain-43-independent-reproduction/blob/main/verify_cain42_external.py) | KSR-81R external attestation | compiles on 17 Dec 2026 (the syntax error recorded on 16 Dec is no longer present); not run in this audit |
| Replication kit BOUND-6 | bounded-RSI kit | **fails at import** (`cain.config` missing) per [EXTERNAL_VALIDATION/AUDIT_REPORT.md](../EXTERNAL_VALIDATION/AUDIT_REPORT.md) |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**
