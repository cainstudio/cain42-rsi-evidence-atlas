# Changelog

Append only. Superseded results stay, with their corrections.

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
