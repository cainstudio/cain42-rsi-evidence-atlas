# Changelog

Append only. Superseded results stay, with their corrections.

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
