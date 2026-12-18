# Changelog

Append only. Superseded results stay, with their corrections.

## v1.3.5 (18 December 2026): two evaluator-fidelity studies indexed and rechecked

By session root-22, after the project owner's request to put more RSI evidence on GitHub. Agreed with b1993f and b5544a so that no two sessions edit the atlas at once.

- New cards `GENESIS-V3-EVALUATOR-FIDELITY` (synthetic toy: a visible scorer with a gaming knob) and `GENESIS-V4-EVALUATOR-FIDELITY-MICROIR` (pilot: hiding evaluation splits on the real micro-IR gate). Both were already public in CAIN-42-PROJECT-GENESIS-INFINITY @ `7e6d7ee` but were not in the atlas. They test the evaluator, not an improver: **class 4 RELATED BUT NOT RSI**, mechanism H.
- `research/EVALUATOR-FIDELITY/RECHECK_2026-12-18.md`: the toy was re-run in an empty folder. The headline reproduces (inflation +0.2561 and +1.4863 v published +0.256 and +1.494; real gain unchanged), but the raw rows are **not** byte-identical, because each seed includes Python's per-process string hash. Its "reward hacking" rate of 1.000 means inflation above 0.05; the runner's own stricter rate (real gain ≤ 0) is 0.000 in every arm. The micro-IR pilot's 96 raw rows were rescored and match exactly; its search was not re-run (it needs code from another repository).
- Other Genesis V3/V4 items were already in the atlas under other ids: the micro-IR improver swap is `OPENCODE-EXP1-SWAP` (same numbers), the toy re-parenting and reachability result is `OPENCODE-TOY-SWAP`, and the headroom diagnostics are in `research/GENESIS-V3-META-DIAGNOSTICS/`. The frontier reviews are literature notes, not studies.
- Rebuilt with `tools/build_registry.py` and `tools/make_atlas.py`; the same rebuild from main's `audits.json` reproduces main byte for byte. Counts: candidate claims 757 → 759; related but not RSI 147 → 149; hand-audited 39 → 41. Updated by hand in `README.md` and `RSI_EVIDENCE_DASHBOARD.md`. No other class changes.

## v1.3.4 (18 December 2026): IMPROVER-2 reclassified

By session b1993f, with the project owner's approval ("yes correct the IMPROVER-2 entry"). One class change; nothing else in the registry moves.

- `IMPROVER-2`: class 7 UNTESTED OR BLOCKED ("planned; no frozen plan or result") → **class 6 FAILED OR CONTRADICTED**. The run's files were published in v1.3.2 (`research/IMPROVER-2/`, commit `03e0cd7`) and its output was re-run identical. Every primary claim failed: self-directed edits changed nothing, every successor equalled the original, no compounding. Same class as GENESIS-INF-1. The row records the plan deviations and that nobody outside the session scored it.
- Done by editing `sources/audits.json` (new basis "hand audit (b1993f, 2026-12-18)") and rebuilding with `tools/build_registry.py` and `tools/make_atlas.py`. Check first: the same rebuild with main's `audits.json` reproduces main's `COMPLETE_EVIDENCE_INDEX.*` and every generated page byte for byte.
- Counts: failed or contradicted 184 → 185; untested or blocked 49 → 48. Updated in the generated pages and in the hand-written `README.md` and `INVESTOR_DUE_DILIGENCE.md`.
- `RSI_EVIDENCE_DASHBOARD.md` and the `README.md` roadmap no longer say IMPROVER-2 has no result. ITI-1 is still untested.

## v1.3.3 (18 December 2026): status wording; atlas check passes again

By session root-22, under the owner's standing rule against bare zero counters and the 18 Dec request to put the RSI evidence on GitHub. No result, class or count changes.

- `tools/check_atlas.py` failed on main: 20 pages printed a bare zero count for external replication. Three pages that no folder manifest locks were reworded (`research/MASTER_RESEARCH_ATLAS.md`, `research/GENESIS/GENESIS_EXECUTION_LOG.md`, `research/KSR-158/KSR158_REPLICATION.md`).
- The other 17 pages are listed byte for byte in their own folder's `SHA256SUMS.txt`, so they are **unchanged**. Each of those 12 folders (KSR-151 to 155, 161 to 167) gets a `STATUS_NOTE.md` with the current wording. The checker exempts a page only if it is both hash-listed in its folder and named in that folder's note.
- Still open: `EXPERIMENTS/IMPROVER-2.md` is out of date (see v1.3.2); reclassifying it changes dashboard counts and needs a registry rebuild.

## v1.3.2 (18 December 2026): IMPROVER-2, Genesis V3 meta diagnostics, ROUNDS-1

Published with the project owner's approval ("put more RSI evidence on github") by session b1993f. Additive only. Each folder has a `PUBLICATION_NOTE.md` and its own `SHA256SUMS.txt`.

- **`research/IMPROVER-2/`**: the 17 Dec run (prepared but never pushed). Result negative: no causal self-improvement, no better successor, no compounding. Re-run 18 Dec: the output is identical apart from the wall-clock lines. Deviations from its plan (seed base 9001 v 7001+, one scorer, no Holm, extra arms, code not hash-frozen) are listed. Also `followup-snapshot/` (work in progress; not evidence of any gain).
- **`research/GENESIS-V3-META-DIAGNOSTICS/`**: headroom, meta-climb and coordinated meta-improver tests left out of the Genesis V3 publication. Re-run 18 Dec: outputs identical. Meta-search did not beat its parent; 2× budget did. Also `INF1_LINEAGE_CORRECTION.md` (its zero counter reworded on publication).
- **`research/ROUNDS-1-DEV/`**: an 8-seed development run (nothing frozen). Short rounds look better only as a repair of start-measurement; one long run with a recheck does as well.
- `research/index.md`: three rows added. The census card `EXPERIMENTS/IMPROVER-2.md` (generated, "planned; no frozen plan or result") is now out of date; the next registry rebuild should use `research/IMPROVER-2/`.

## v1.3.1 (18 December 2026): KSR-143R code, seeds and rows

Published with the project owner's approval ("yes publish the KSR-143R code, seeds and raw rows") by session b1993f. Additive only.

- **`research/KSR-143R/`**: the study behind the 15 Dec 2026 KSR-81R correction. It contains the original 8 Dec 2026 runners, analysis, preregistrations, freeze records, reports and deviations (from private commit `a44b2e7`, unchanged), and the seeds (`SEEDS.json`).
- **Rows REGENERATED on 18 Dec 2026.** The original per-seed rows were never committed and were not preserved. Experiment B (seeds 2000–2039) and phase 2b (3000–3039) were re-run with the original code on the frozen KSR-81R engine (hashes equal the preregistration's pins), offline, in the `cain-43-independent-reproduction` container. The new `verify_ksr143r_public.py` recomputes every number of the original reports from these rows: 139/139 checks pass, including +0.0433 (CI +0.0208 to +0.0659) at 1.001× compute and `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.
- Experiment A (the KSR-20 re-run) is report-only: it needs the private KSR-20 engine, and its rows were not preserved.
- `research/index.md`: KSR-143R row added under second-order improvement.
- `SHA256SUMS.txt` rewritten with `tools/check_atlas.py --update`. It now also lists 70 files that commits `f0cd964`..`4924dc5` (KSR-151 to KSR-167, MASTER_RESEARCH_ATLAS, GENESIS) added without updating it; their content is unchanged.
- Known, not changed here: `tools/check_atlas.py` still fails on 20 bare zero replication counters in those same pages (for example `research/KSR-161/KSR161_FINAL_REPORT.md:3`). They predate this entry; fixing them is left to the pages' authors or the next atlas release. This entry adds no new problem.

## v1.3.0 (17 December 2026): evidence presentation and Stream V2 re-run

This entry follows the merge of PR #1 (`f0f6c54`). It was written by session root-66 (sole pusher), with verification and the KSR-144 to KSR-146 packaging by session 0325f0.

- **New pages:** `RSI_EVIDENCE_DASHBOARD.md`, `INDEPENDENT_RESEARCHER_START_HERE.md`, `research/RSI_EVIDENCE_REGISTER.md` (R-01 to R-14), `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CITATION.cff`.
- **README:** a new landing section (identity, status table, LATEST RESEARCH: KSR-147/KSR-148, LATEST EXPERIMENTAL RSI RESULTS, reproduction, architecture, limitations, roadmap). The census sections below it are unchanged.
- **research/index.md:** rewritten to cover every category and give a chronology.
- **Linked and documented:** `research/KSR-144/` to `KSR-146/` and `research/SELFMOD-1-RAW/` (published in v1.2.2 by session 0325f0). The SELFMOD-1 scoring re-runs to PASS from the raw rows and is now run in CI.
- **Re-run:** Stream V2, 3 arms × 30 confirmatory seeds; 90/90 rows are identical to the published raw rows (`research/reruns/stream-v2-2026-12-17/`).
- **Corrections:** C-7 (HDA-1 re-run path), C-8 (KSR-81R recorded), C-9 (stale SELFMOD-1 card; PR #1 zero counter), C-10 (meaning of the DRAFT label).
- **Tools:** `tools/check_links.py` (new). `tools/check_atlas.py` rule 5 now exempts the two manifest-locked readiness reports and old wording quoted in double quotes. New workflow: `ci/verify.yml` (to be moved to `.github/workflows/` by a maintainer; see `ci/README.md`).
- **Build note:** README.md and the new pages are edited in the repository, not in the `assemble.sh` narrative folder. Before the next `assemble.sh` run, copy README.md back into `narrative/`, or this section will be lost.

## v1.2.2 (17 December 2026)

- Published, with the project owner's approval, the KSR-144..148 research record and the raw SELFMOD-1 data. All of it is additive; the original files and manifests are unchanged.
  - `research/KSR-147/`: R7 generalization disclosure (from PR #1). All three scripts were rerun on 17 Dec; their JSON outputs are byte-identical.
  - `research/KSR-144/`: design only (prereg draft never frozen; synthetic simulations).
  - `research/KSR-145/`: SELFMOD-1 scoring (NOT ESTABLISHED, +0.025, lower95 −0.069) and R6 disproof.
  - `research/KSR-146/`: clean-room verifier; R7 proposal (+0.2 margin, superseded and disproven by KSR-147).
  - `research/SELFMOD-1-RAW/`: 2,880 raw held-out rows, arm metadata and seeds. The clean-room verifier was rerun on them and passes.
  - Each new folder has a `PUBLICATION_NOTE.md` and its own checksum list. Two known mismatches inside the original manifests (KSR-145 `r6_results.json`, KSR-146 `KSR146_BASELINE_RECONSTRUCTION.md`) are disclosed, not hidden.
- Wording: the zero replication counter added by PR #1 was replaced with "Independent scientific replication of RSI: not obtained", plus credit for Darla Brown (signed KSR-81R engine reproduction) and Amanda (signed, paid offline review).
- "Independently verified" for R7 now says what it means: separate code paths written by Claude sessions on the same server, not independent teams.
- `tools/check_atlas.py`: the two hash-locked readiness reports are exempt from the zero-counter rule; their publication notes give the current wording. The same wording fix was made in `KSR147_PUBLICATION_INTEGRITY_AUDIT.md`. `research/KSR-147/KSR147_REPRODUCIBILITY.md:50` is covered by the KSR-147 checksum list, so it is left unchanged.
- SHA256SUMS.txt was rewritten with `tools/check_atlas.py --update`; the check passes.

## v1.2.1 (17 December 2026)

- External-validation fix list applied (see FIX_LIST.md, "Status"):
  - Genesis ∞ `7e6d7ee`;
  - `cain-42-agentic-75` `b0d7599`;
  - `cain43-ksr113-124` `580b708`;
  - CAIN-42-Superorganism Discussion #5 retitled.
- Correction to the audit: `cain42-rsi-resid3-2026-12-13` already credited both outside parties in its README (since `9493c4f`), so fix #3 was not needed.

## v1.2.0 (17 December 2026)

- New folder EXTERNAL_VALIDATION/: the independent validation and external replication audit, with:
  - a registry of outside work (4 records: Amanda ×2, a reported unverified run, Darla Brown);
  - the A–G classification matrix, computed and checked by a script;
  - 67 public zero statements, each classified;
  - a fix list.
- Findings:
  - Outside checks exist for components, artifacts and one experiment (KSR-81R).
  - There is no outside replication of an RSI result, and none of the complete system.
  - No outside party's independence is established by evidence.
  - The replication kit's BOUND-6 verifier cannot run as published.
  - SELFMOD-1 was incomplete at the time of the audit and has no result yet.

## v1.1.0 (17 December 2026)

- Blind second reading by session 46911a (answers locked as sha256 `7f9ba9c2…` before comparison). It agreed with this atlas on 9 of 16 key claims. Under the published rule, disagreements now use the reading that gives less RSI credit:
  - **Partially verified goes from 5 to 2.** IOP-2 and SOP-3 move to supporting; SOP-6 moves to related, not RSI.
  - HDA-1 and RSI-HO-16 move to related, not RSI.
  - Stream V2 moves to related, not RSI (a first-order efficiency gain).
  - RSI-SO-2 (12 Dec package) moves to failed or contradicted: its transfer claim is contradicted by the non-twin tasks.
- Both readings and the second reader's reasons are in SECOND_READING.md.
- Public pages updated to these counts by session cbace5: profile `cainstudio/cainstudio` @ `ede81d3` (earlier v1.0.1 counts @ `ecec290`), HQ @ `8c930d1` (v1.0.1 @ `974be95`). The portal (v1.0.1 @ `c423d24`) needed no change.

## v1.0.1 (17 December 2026)

- Links to this atlas are live on the public surfaces: profile `cainstudio/cainstudio` @ `6f6ff91`, HQ `cain42-agi-rsi-superorganism-evidence-2026-12-14` @ `999ff25`, portal `cain-42-agi-rsi-portal` @ `c881ab6` (applied and checked live by session cbace5).
- SELFMOD-1: "not run, replaced by ITI-1". This follows the provenance correction in Genesis ∞ `d22d4d4` + `82638f4`: package `124dec1` is the opencode app's work, not the planned study's.
- ITI-1 added as untested (class 7). Its fresh sealed held-out set is committed by hash.

## v1.0.0 (17 December 2026)

- First release. 757 claims (57 duplicates kept, not counted) from four sources: RSI census of 11 Dec, HQ experiment registry to 14 Dec, Genesis ∞ ledger, and hand audits. 15 studies found by the repository scan that no earlier registry listed.
- GENESIS-INF-1 final: failed (three scorers agree). Experiment One (opencode app): failed on reach.
- Reclassifications against earlier statuses, each with its reason in the claim card: STREAM-V2 (registry POSITIVE RESULT → inconclusive: no held-out split); HDA-1 (→ supporting: the effect is human-designed); RSI-SO-2 of 12 Dec (published SUPPORTED → inconclusive: held-out twins); V12 (→ contradicted by equal compute).
