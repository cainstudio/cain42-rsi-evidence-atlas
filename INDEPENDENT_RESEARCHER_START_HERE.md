# Independent researcher: start here

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED**

CAIN-42 does not ask you to believe its claims. This page gives you everything you need to check them: the evidence, controls, code, limitations and steps to reproduce. It takes about 15 minutes, and you need only Python 3.11 or newer, git, openssl, numpy and scipy.

## 1. What CAIN-42 is

CAIN-42 is a research program by FIRME AI CORPORATION. It studies whether a program-search system can improve itself, and whether it can improve the way it improves itself. The experiments run in constructed task worlds ("Micro-IR" domains: algebraic, graph, sequential and dynamic tasks). Each study compares arms at counted compute: every operation is logged in a full ledger.

## 2. The scientific questions

1. **First order:** does the system find better solvers or search procedures than a human design, at equal or lower compute?
2. **Second order:** does it improve its *own improver*, beyond what equal-compute controls achieve?
3. **Compounding and transfer:** do gains add up over generations and carry over to unseen tasks?
4. **Method:** can a confirmatory study's reliability gate be made statistically valid under clustered errors?

## 3. The strongest results

| Result | Numbers | Why it is strong | Why it is limited |
|---|---|---|---|
| **Stream V2** beats the human design at lower compute | +0.1500 solve, 95% CI +0.1307 to +0.1693, 0.6728× ops, 30 untouched seeds, 0 FP | Re-executed on 17 Dec 2026: 90/90 rows identical | First order; same task families; capped human baseline |
| **IMPROVER-1**: an evolved improver is better at improving solvers | +4.36 points (CI 3.23 to 5.46) | Two scorings agree; equal budget | The original improver making the same edits did as well |
| **KSR-147**: a statistical method was shown not to generalize | R7 +0.2 margin: 0.920 coverage at ρ = 0.5 (bar: 0.95) | Three separate code paths; reruns byte-identical | A negative, methodological result; it is not RSI evidence |

Details: [RSI_EVIDENCE_DASHBOARD.md](RSI_EVIDENCE_DASHBOARD.md) and [research/RSI_EVIDENCE_REGISTER.md](research/RSI_EVIDENCE_REGISTER.md).

## 4. Claims that are not established

Second-order RSI · multi-generation compounding · transfer of second-order gains · self-modification as the cause of a better improver (SELFMOD-1 null, IMPROVER-1 P2 not supported) · KSR-81R's second-order gain (corrected: +0.0433, below its 0.05 bar) · a valid and powered reliability gate · AGI · Level E.

## 5. Clone the repositories

```bash
git clone https://github.com/cainstudio/cain42-rsi-evidence-atlas.git
git clone https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence.git
git clone https://github.com/cainstudio/cain-43-independent-reproduction.git   # KSR-81R frozen engine
```

Pinned commits used in this audit: HDA-1/Stream V2 `b18e5baa00d6ee5801e593961784df5dc4a246b0`; KSR-147 `86ff1fe` (atlas branch `ksr148-publication`).

## 6. Install dependencies

```bash
python3 --version        # 3.11 or newer; results were produced on 3.14
python3 -m pip install numpy scipy    # only for the KSR-147 statistics scripts
openssl version          # used to check the RFC 3161 timestamps
```

The verifiers import no CAIN code and need no network.

## 7. Run the public verifiers

```bash
# Atlas integrity: hashes, counts, cards and wording rules
cd cain42-rsi-evidence-atlas && python3 -I tools/check_atlas.py && cd ..

# HDA-1 + Stream V2 + RSI-SO-1 (expects "OVERALL: PASS (17/17)")
cd cain42-hda1-stream-v2-rsi-evidence
M=CAIN42_HDA1_RSI_MISSION_2026-12-11
python3 -I $M/CAIN_REPRODUCTION_PACKAGE/verify_mission_offline.py $M .
cd ..

# KSR-147 statistics (on branch ksr148-publication until PR #1 is merged)
cd cain42-rsi-evidence-atlas/research/KSR-147
sha256sum -c SHA256SUMS.txt
python3 r7_generalization.py          # about 1 minute each
python3 r7_independent_verify.py
python3 r7_escalation_and_power.py
```

## 8. Re-run an experiment (Stream V2)

The re-run code is published at `src/cain_hda2_rsi/`, and its SHA-256 values match `CAIN_REPRODUCTION_PACKAGE/ENVIRONMENT.json`. It imports `cain.hda2_rsi`, but `reproduce.sh` expects a different layout, so build a tree first:

```bash
mkdir rerun && cp -r cain42-hda1-stream-v2-rsi-evidence/cain rerun/ \
  && cp -r cain42-hda1-stream-v2-rsi-evidence/src/cain_hda2_rsi rerun/cain/hda2_rsi \
  && touch rerun/cain/__init__.py
cd rerun
python3 -I ../cain42-rsi-evidence-atlas/research/reruns/stream-v2-2026-12-17/rerun_v2_30.py "$PWD" \
  ../cain42-hda1-stream-v2-rsi-evidence/CAIN42_HDA1_RSI_MISSION_2026-12-11/CAIN_COMPUTE_MATCHED_COMPARISONS.json
```

This takes a few minutes on one core. It re-runs 3 arms × 30 confirmatory seeds and compares every row with the published raw rows. The expected last line is `rows 90 mismatches 0 FP 0`.

**What you cannot re-run from public files yet:**
- the frozen HDA-1 confirmation (`cain/hda/verify_hda1_offline.py` is not published);
- the replication kit's BOUND-6 (fails at import: `cain.config` missing);
- anything that needs a sealed test set (ITI-1's set stays sealed until its scoring locks);
- the SELFMOD-1 *run* itself (its held-out set is declared used). Its **scoring** can be re-run from the published raw rows: `cd research && python3 -I KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py SELFMOD-1-RAW/heldout.jsonl SELFMOD-1-RAW/arms_meta.json SELFMOD-1-RAW/seeds.txt` (expects `PASS`).

The KSR-144 to KSR-146 statistics scripts are public in `research/` and need only numpy and scipy. KSR-145 `r6_methods.py` uses unseeded draws, so its output differs slightly from run to run (C-4).

## 9. Inspect checksums

Every file in this atlas is listed in [`SHA256SUMS.txt`](SHA256SUMS.txt), and `tools/check_atlas.py` checks them. Each evidence package has its own list. Two old mismatches are known and disclosed, not hidden: `KSR146_BASELINE_RECONSTRUCTION.md` (edited after its manifest; correction C-6) and KSR-145 `r6_results.json` (unseeded RNG; correction C-4).

## 10. Report your reproduction

Open an issue in this repository titled `Reproduction: <experiment id>`. Include:

1. the commit SHAs you used;
2. the exact commands, Python version and OS;
3. full verifier output, including failures;
4. whether you are affiliated with FIRME AI CORPORATION or CAIN-42;
5. optionally, a signed attestation (Ed25519 or GPG) over the output's SHA-256.

Failed and negative reproductions are just as welcome as successful ones, and they are recorded the same way. Earlier outside work: [EXTERNAL_VALIDATION/AUDIT_REPORT.md](EXTERNAL_VALIDATION/AUDIT_REPORT.md).

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**
