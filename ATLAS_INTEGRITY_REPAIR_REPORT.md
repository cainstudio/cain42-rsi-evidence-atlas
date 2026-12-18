# Atlas integrity repair report

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED**

18 December 2026, session 0aa395 (a Claude session working for the project owner). It audits main at `9fe79c7`. This is an internal audit, not an outside review. No research file, result, class or claim count is changed by it.

Machine-readable record: [`inventory/integrity-2026-12-18/audit.json`](inventory/integrity-2026-12-18/audit.json), made by [`audit_atlas.py`](inventory/integrity-2026-12-18/audit_atlas.py) (read-only; run it from the atlas root at `9fe79c7` to get the same file). The top-level manifest as it was before this change is kept in [`SHA256SUMS_at_9fe79c7.txt`](inventory/integrity-2026-12-18/SHA256SUMS_at_9fe79c7.txt).

## Summary

| Finding (from the 18 Dec audits) | Checked against git history | Result |
|---|---|---|
| 70 newer files were missing from `SHA256SUMS.txt` | Commit `027257b` (v1.3.1) added exactly 70 files to the list that were tracked but unlisted at its parent `4924dc5` | **Confirmed and correctly repaired in v1.3.1.** For 70/70, the hash listed then equals the file at `4924dc5`, and `027257b` did not touch any of them. "Content unchanged" was true. |
| 20 bare zero replication counters | `tools/check_atlas.py` run at `2212b99` (the commit before v1.3.3) reports exactly 20 | **All 20 resolved, none silenced.** 4 lines in 3 unlocked pages were reworded. 16 lines in 16 hash-locked pages were left byte for byte and are covered by a `STATUS_NOTE.md` in their folder. The v1.3.3 changelog says "17 pages"; the correct count is **16** pages (in 12 folders). |
| The checker | Tamper tests on clean clones | **4 defects found and fixed here** (below). |

## 1. The 70 files

The list was added by `027257b`. These files came in with commits `f0cd964` to `4924dc5` (KSR-151 to KSR-167, `MASTER_RESEARCH_ATLAS.md`, `GENESIS/`) without updating `SHA256SUMS.txt`.

| Class | Files |
|---|---|
| Authoritative evidence: data and results (`.json`) | 16 |
| Authoritative evidence: code that produced or checks results (`.py`) | 16 |
| Folder seals (`research/KSR-*/SHA256SUMS.txt`) | 12 |
| Supporting documentation (reports) | 25 |
| Generated output (`research/MASTER_RESEARCH_ATLAS.md`, from `tools/assemble.sh`) | 1 |

- **Folder seals.** 50 of the 70 are also listed in their folder's own seal, and every folder seal verifies at `9fe79c7`.
- **Not in any folder seal (20).** These are the 12 seals themselves, `MASTER_RESEARCH_ATLAS.md`, `GENESIS/GENESIS_EXECUTION_LOG.md`, `GENESIS/gap_analysis.json`, and the design-stage pages of KSR-156, 157, 158 (2) and 160. The top-level list covers them.
- **Edited after their first commit (6, all before being listed).** These are not tampering:
  - **4 reports:** `KSR151_KSR150_FORENSIC_RECONCILIATION.md`, `KSR152_BENCHMARK.md`, `KSR153_INVENTION_ENGINE.md` and `KSR155_MULTIGENERATION.md`. Each was first committed as a design-stage stub in `986fc4c` (author "root", the unattended agent's `ksr151` branch), then replaced by the final report in `e9d6f6c`, `b667b9f`, `78fb492` and `f6dae48`. Their folder seals list the final versions.
  - **2 seals:** `KSR-155/SHA256SUMS.txt` and `KSR-164/SHA256SUMS.txt` gained lines in `1e8ae97` and `3d543ea`.
- **Edited after listing (3):** `MASTER_RESEARCH_ATLAS.md`, `GENESIS/GENESIS_EXECUTION_LOG.md` and `KSR-158/KSR158_REPLICATION.md`, in `2af3f55`. That is the v1.3.3 wording fix, and the list was updated in the same commit.

## 2. The 20 zero counters

From `audit.json`, part C. Line text is before → at `9fe79c7`.

| Page | How resolved |
|---|---|
| `research/MASTER_RESEARCH_ATLAS.md` lines 3 and 64 | Reworded ("…not yet obtained", with outside checks credited) |
| `research/GENESIS/GENESIS_EXECUTION_LOG.md:94` | Reworded |
| `research/KSR-158/KSR158_REPLICATION.md:3` | Reworded |
| KSR-151 (2 pages), 152, 153, 154, 155, 161, 162 (2), 163 (2), 164 (2), 165, 166, 167: 16 pages | Unchanged (each is listed in its folder seal). Each folder's `STATUS_NOTE.md` names the page and gives the current wording. The checker exempts a page only if both conditions hold. |

My pattern also matches 4 other lines that the checker exempts for recorded reasons. Two quote old wording in `EXTERNAL_VALIDATION/FIX_LIST.md`. The other two are in the hash-locked `KSR145_FINAL_READINESS_REPORT.md` and `KSR146_FINAL_READINESS_REPORT.md`, whose `PUBLICATION_NOTE.md` gives the current wording.

## 3. Defects in `tools/check_atlas.py` (found by tamper tests at `9fe79c7`, fixed here)

| # | Tamper (clean clone of `9fe79c7`) | Before | After this change |
|---|---|---|---|
| D1 | Edit a sealed result (`research/KSR-165/cain43_synthesis_results.json`) **and** its line in the top-level `SHA256SUMS.txt` | **PASS**. The folder seal fails under `sha256sum -c`, but the checker never read folder seals | FAIL: rule 7 verifies all 23 folder seals |
| D2 | The same, plus the folder seal and its top-level line, committed. Or a `STATUS_NOTE.md` edit, a weakened checker, or a different commit | **PASS**. Nothing outside the atlas anchors it | FAIL with `--expect-commit <sha>`. Without it the checker prints **UNANCHORED**, and an uncommitted edit fails as a dirty tree |
| D3 | Duplicate line in `SHA256SUMS.txt` | Caught only by chance (the last line wins). A duplicate with the same hash passed | FAIL (duplicate, malformed and unsafe lines) |
| D4 | Extra file in a sealed folder that is also added to the top-level list | PASS | FAIL: a sealed folder may hold nothing outside its seals except `STATUS_NOTE.md` / `PUBLICATION_NOTE.md` (and KSR-147's second manifest, which is verified too) |

**Exceptions that remain (documented, pinned, printed nowhere as PASS by accident):**
- `research/KSR-145/r6_results.json` fails against the original `KSR145_SHA256SUMS.txt`, because `r6_methods.py` uses unseeded scipy draws (see that folder's `PUBLICATION_NOTE.md`).
- `research/KSR-146/KSR146_BASELINE_RECONSTRUCTION.md` fails against `KSR146_SHA256SUMS.txt`: two sessions wrote it (correction C-6).
- The checker accepts these two only with their exact current bytes, pinned in `SEAL_EXCEPTIONS`. Any other content fails. The original manifests are not edited.
- The 12 `STATUS_NOTE.md` files are outside their folder seals by design. They are covered by the top-level list and by the anchor.

`tools/tamper_matrix.py` repeats the tests on 11 damaged clones plus a clean control; see §4 for the measured result.

## 4. How to check

```bash
git clone https://github.com/cainstudio/cain42-rsi-evidence-atlas && cd cain42-rsi-evidence-atlas
python3 -I tools/check_atlas.py --expect-commit <commit you took from outside the atlas>
python3 -I tools/tamper_matrix.py      # about 6 s: control must pass, all 11 damaged clones must fail
```

Measured on the branch commit that adds this report (fresh clone, network blocked, Python 3.14, 2 vCPU): see the pull request description for the commit and the exact output. `ci/verify.yml` (still not active: it needs a maintainer with the `workflow` scope) now runs the anchored check and the tamper matrix. It replaces the five hand-written folder checks, which rule 7 now covers.

## 5. What this does not establish

The anchor is only as good as where the expected commit comes from. Git commit ids are SHA-1. Hash checks show that the files are the ones published. They do not show that the experiments were run as described, or that any RSI claim is true. For that, see `RSI_EVIDENCE_DASHBOARD.md` and the per-study verifiers.
