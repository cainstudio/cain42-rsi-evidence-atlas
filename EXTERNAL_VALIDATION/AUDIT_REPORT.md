# CAIN-42: independent validation and external replication audit

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Audit date: 17 December 2026. Auditor: Claude session b08152. The auditor is part of the CAIN-42 team, so this audit is internal. It checks what outsiders have done; it is not itself outside work.

## The answer

| Question | Answer |
|---|---|
| Has anyone outside the team run CAIN-42 code and signed the result? | **Yes, two people, three signed documents.** Amanda ran 165 offline verifiers across 100 repositories (signed 7 and 8 December; paid; independence not established). Darla Brown re-ran the frozen KSR-81R engine and reproduced its 14 of 14 primary results (signed 15 December; independence self-declared). All three signatures were checked again today and pass. |
| Has anyone outside the team reproduced a scientific experiment? | **Yes, one, with a signature:** KSR-81R, by Darla Brown. A second, earlier run of the same experiment (11 December) was reported by the company with a log only; it is not verified. |
| Has anyone outside the team replicated a recursive self-improvement result? | **No.** The one reproduced experiment, KSR-81R, shows no second-order gain at equal compute after its 15 December correction, so reproducing it does not replicate an RSI result. Nobody has re-implemented any RSI study. |
| Has anyone outside the team replicated the complete RSI system? | **No.** No attempt is recorded. |
| Has anyone outside tested MCPGate, ClawX or CAIN Studio? | **None found.** |

So a single number cannot describe external validation. Outside checks exist for components, artifacts and one experiment. They do not exist for any RSI claim. Both facts must be stated together.

## 1. Evidence inventory

**Searched:**
- 27 repositories whose names concern review, replication, reproduction or verification, read in full.
- The README of every one of the 954 public cainstudio repositories, as scanned on 17 December, searched for zero counters. The 61 flagged repositories were re-read live.
- Every issue and pull request in the organisation by anyone other than cainstudio.
- The organisation's discussions.
- Forks.
- GitHub repository search for the project names.
- Hugging Face.
- Zenodo.

The full list, and what could not be searched, is in [`EXTERNAL_VALIDATION_REGISTRY.json`](EXTERNAL_VALIDATION_REGISTRY.json) (`searched_and_found_nothing`, `not_searched`).

**Found:** four records of outside work (EXT-001 to EXT-004 below). Nothing else: the 18 outside issues and pull requests are all dependabot, the three forks are all Amanda's, the replication kit has no submissions, and there are no Hugging Face entries.

## 2. Classification matrix

See [CLASSIFICATION_MATRIX.md](CLASSIFICATION_MATRIX.md). It is computed from the registry and checked by `external_validation_check.py`. In short:

- **A:** components executed by an outsider: 2 documented (Amanda), 2 signature-verified.
- **B:** benchmark results reproduced: none found.
- **C:** experiment reproduced: 1 signed and verified (Darla Brown, KSR-81R), plus 1 reported but unverified run.
- **D:** seals, manifests and tamper tests checked: 2 (Amanda).
- **E:** self-modification experiment reproduced: 1. This is Darla Brown's KSR-81R run: KSR-81R's engine changes its own primitive library and meta-settings.
- **F:** recursive self-improvement claim replicated: none found.
- **G:** complete RSI system replicated: none found.

No outside party's independence is established by evidence. Amanda was paid $500, and Darla Brown's independence is self-declared.

## 3. Verified counts

| Record | Who | What | Authenticated | Independence |
|---|---|---|---|---|
| EXT-001 (7 Dec) | Amanda | 47 offline checks on two repositories; 10 of 12 tamper rejections | signature PASS | not established (paid) |
| EXT-002 (8 Dec) | Amanda | 165 offline verifiers, 100 repositories, PASS | signature PASS | not established (paid; no commit pins) |
| EXT-003 (11 Dec) | unnamed, reported by FIRME AI CORPORATION | KSR-81R re-run, log only | **no** | not established |
| EXT-004 (15 Dec) | Darla Brown | KSR-81R frozen engine re-run, 14/14 primary, 2/2 structural | signature 11/11 PASS | self-declared |

## 4. Full-system RSI replication count

**None.** No outsider has attempted it. The atlas's own verdict is unchanged: no CAIN-42 result meets "verified bounded RSI", and two are partially verified ([RSI_VERDICT.md](../RSI_VERDICT.md)).

## 5. Missing or disputed evidence

1. **Darla Brown's raw output is not public.** Zenodo 25246277 holds only the signed attestation and a digest. The signature proves who signed; the 14/14 can be checked against the digest only once the raw seed output is published.
2. **Independence is unproven for every outside party.**
   - Amanda's review was paid, and her account was created on the day of the first attestation.
   - Darla Brown's independence is a signed self-declaration.

   This audit did not and cannot check either person's relationship to the company.
3. **EXT-003 is unauthenticated.** No signature, no raw output, no named reviewer. It may be an earlier run by the same person as EXT-004, because the device type is the same. It is not counted as a verified reproduction.
4. **The external replication kit cannot be run as published.** In `cain42-external-replication-kit-2026-12-14` @ `37fc406` on 17 December:
   - BOUND-6's verifier stops at import (`cain/__init__.py` imports `cain.config`, `cain_sdk` and `cain.guard`, which are not in the kit). The Dockerfile copies the same files, so it fails the same way.
   - SCHEMA-2 verified (7,488 rows replayed, all nine flags supported).
   - GRAM-2 did not finish within 200 seconds on this shared 2-core server. It was not re-run, so as not to compete with the active SELFMOD-1 run; its status is unknown.
   - The kit cannot have produced an outside BOUND-6 replication, and its "0 attempted" may partly reflect this.
5. **Reported syntax error not found.** A known syntax error was reported at line 85 of `cain-43-independent-reproduction/verify_cain42_external.py`. At `c65c37a`, that file parses under Python 3.14.4.

## 6. Incorrect or misleading historical statements

[`STATEMENTS_AUDIT.json`](STATEMENTS_AUDIT.json) lists 67 zero-count statements (README lines of 61 repositories, one discussion title, two commit messages, and two registry files), each classified:

| Classification | Count | Meaning |
|---|---|---|
| study-scoped and true | 42 | e.g. "no external reproduction" of KSR-43. Nobody outside has covered that study, and the sentence says so about that study only. No change needed. |
| zero counter that reads as programme-wide | 20 | e.g. an "Independent replications" counter set to zero, or a "Live-engine reproductions" counter set to zero (11 Dec, outdated since 15 Dec), "0 external attestations" (4 Dec, outdated since 7 Dec). 15 already carry the 16 December `EXTERNAL_VERIFICATION.md` note because their READMEs are sealed. The other 5 are listed in [FIX_LIST.md](FIX_LIST.md). |
| outdated in a reviewed repository | 3 | "no external reviewer" / "0 external attestations" in repositories that Amanda's 8 December review covered. 2 of these (both in one repository) already have a note; 1 is in the fix list. |
| false positive | 2 | e.g. "reproduce them? 0/31" in a results table. |

**Answer to the directive's Phase 4 question.** The recurring zero statement is:
- **correct only** for the narrower claim (no outside replication of an RSI result, and none of the complete system);
- **ambiguous** where it is printed without a scope;
- **outdated** where it was written before 7 December or 15 December and reads as covering everything.

The registry was not incomplete: both outside records were already in the project's own ledgers.

## 7. Corrected public disclosures

Living pages are corrected by session cbace5 from [FIX_LIST.md](FIX_LIST.md). Sealed or frozen READMEs are not edited; they get a dated note file. Commit messages cannot be changed and are recorded here. Applied corrections, with commit ids, are appended to the atlas [CHANGELOG](../CHANGELOG.md).

## 8. SELFMOD-1 reporting (directive Phase 6)

- **Status on 17 Dec 2026, ~19:00 UTC: not complete.**
  - The 2,880-cell run (8 arms × 18 tasks × 20 seeds, run by the opencode app under the frozen package `124dec1`) had written 720 rows.
  - No SELFMOD-1 result exists until both scorers lock their output.
  - Its held-out set had been loaded by the runner before the run (see the package's own blocker note and `selfmod/REVIEW_cbace5_2026-12-17.md`), so it is not a clean held-out test.
- **What SELFMOD-1 modifies:** strategy structure (which generators run, their order, pruning, budget split, head selection). It does **not** modify the learning rule. No page found calls it learning-rule modification. ITI-1 is the planned study that edits the learning and meta rules.
- **Checks of the public record:**
  - `genesis-v3/RSI_CLAIMS_REGISTRY.json` (commit `2e55825`, 17:06 UTC) lists SELFMOD-1 as "NOT YET EXECUTED". That was correct at the time.
  - The same commit's summary phrase "self-modification null" refers to earlier studies, not to SELFMOD-1.
  - No page states a SELFMOD-1 outcome.

## 9. How to verify this yourself

```bash
# the registry and matrix
python3 -I EXTERNAL_VALIDATION/external_validation_check.py
# Amanda's signatures
git clone https://github.com/cainstudio/cain-42-external-review-ledger && cd cain-42-external-review-ledger
git checkout 9595674 && python3 -I verify_ledger.py            # expect CONSISTENT
# Darla Brown's signature
git clone https://github.com/cainstudio/cain-43-independent-reproduction && cd cain-43-independent-reproduction
git checkout c65c37a && python3 -I attestation/verify_attestation.py external_reproductions/2026-12-15-darla-brown/ATTESTATION.json   # expect 11/11
# the replication kit
git clone https://github.com/cainstudio/cain42-external-replication-kit-2026-12-14 && cd cain42-external-replication-kit-2026-12-14
git checkout 37fc406 && bash verify_all.sh                      # BOUND-6 fails at import (finding 5.4)
```

## 10. Evidence manifest

Every file in this folder is listed with its SHA-256 in the atlas `SHA256SUMS.txt`, and the release tag pins the commit.

**The manifest is not signed with a personal key.** A signature by the team's own server would show only that the team published it, which the git history already shows. Signatures that matter here are those of outside parties, listed above.

## Reporting rule from now on

Any count of outside validation names what was checked, who checked it, the evidence, and whether it is authenticated. A zero is written only for a named category (for example, "no outside replication of an RSI result"), and always next to the outside checks that do exist.
