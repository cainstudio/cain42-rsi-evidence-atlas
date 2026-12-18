# KSR-143R: code, seeds and rows for the KSR-81R equal-compute correction

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

External verification so far: **Amanda** (signed, paid offline review; a review, not a re-run) · **Darla Brown** (signed, self-declared independent reproduction of the frozen KSR-81R engine, 14 of 14 main checks). Neither covered KSR-143R. **Independent scientific replication of RSI: not obtained.**

Published 18 December 2026 with the project owner's approval. This folder is additive; the original 8 December 2026 files are copied unchanged into `code/` and `record/`.

## Why this matters

KSR-143R is the study behind the 15 December 2026 correction of KSR-81R. KSR-81R's "compute-matched" controls reset their library every generation. KSR-143R ran the missing control, a frozen improver that keeps its library, and found:

| Phase | Contrast (final solve rate, 40 seeds) | Control compute / recursive compute | Difference | 95% CI | Decision |
|---|---|---:|---:|---|---|
| 2b | recursive − frozen improver at 3× budget | 1.001 | **+0.0433** | +0.0208 to +0.0659 | SIGNIFICANT_BELOW_SESOI (bar 0.05) |
| 2b | recursive − frozen improver at 4× budget | 1.162 | −0.0067 | −0.0325 to +0.0191 | INFORMATIVE_NULL |
| 2 | recursive − frozen improver at 2× budget | 0.763 | +0.1167 | +0.0808 to +0.1526 | CONFIRMED, but the control failed the equal-compute gate (0.85–1.15) |

Preregistered verdict: **NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE**.

## What is here

| Path | What | Origin |
|---|---|---|
| `code/cain/ksr143r/run.py`, `run2b.py`, `analyze.py` | The original runners and analysis | private CAIN repository, commit `a44b2e7` (8 Dec 2026), unchanged |
| `code/cain/ksr143r/verify_ksr143r_offline.py` | The original bundle verifier | same; it needs the original signed bundle, which no longer exists (see Limitations) |
| `code/scripts/` | Original freeze, build, tamper and worker scripts | same |
| `record/` | Preregistrations, freeze records, reports, deviations D1–D3, tamper record, phase-1 forensic audit | same |
| `SEEDS.json` | Seeds (B: 2000–2039; 2b: 3000–3039) and experiment A's committed and revealed salts | from the preregistrations and the report |
| `regenerated_rows/expB/`, `regenerated_rows/expB2/` | One JSON file per seed: every arm's full engine summary | **regenerated 18 Dec 2026** (see below) |
| `regenerated_rows/RUN_INFO.json`, `*.log` | Environment, commands, wall time | 18 Dec 2026 run |
| `verify_ksr143r_public.py` | Offline verifier, standard library only, imports no CAIN code | new, 18 Dec 2026 |
| `reproduce.sh` | Re-run B and 2b from public files and verify | new, 18 Dec 2026 |

### Rows are regenerated, not the original files

The 8 December per-seed rows were kept outside version control on the machine that ran them, and that machine's copy was not preserved. The rows here were **regenerated on 18 December 2026** by running the original `run.py` and `run2b.py`, unchanged, on the same frozen KSR-81R engine. The engine files' SHA-256 values equal the preregistration's pins. Every arm used here is deterministic under the KSR-81R determinism contract; only `SHUFFLED_FAILURE_MEMORY` is not, and it is not used. The verifier recomputes **every** number in the original 8 December reports from the regenerated rows: **all 139 checks pass**: every mean, paired contrast, decision, hypothesis and verdict equals the original report to within 1e-9, including **+0.0433 (95% CI +0.0208 to +0.0659) at 1.001× compute** and the verdict **NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE**. The regenerated rows therefore **match** the published numbers exactly.

## Verify (seconds, offline)

```bash
python3 -I verify_ksr143r_public.py .
```

It checks the checksum list (and rejects unlisted files), the freeze binding of both preregistrations, and the code hashes pinned in the preregistrations. It then recomputes every mean, paired contrast, decision, hypothesis and verdict of experiment B and phase 2b from the rows, and compares them with the original reports to within 1e-9. It exits non-zero on any failure.

## Reproduce (about 9 minutes on 2 CPU cores; the 18 Dec container run took 3 min 04 s for B and 5 min 21 s for 2b)

```bash
./reproduce.sh /path/to/workdir
```

It downloads the frozen engine (`cain-43-independent-reproduction` at `c65c37a`) and `cain/decidability/stats.py` (`cain-42-compounding-engine` at `e40b813`), and checks both against the preregistration's hashes. It then runs the original code with only the output folder redirected, verifies your rows and compares them with ours, seed by seed. The engine is not copied into this folder because its licence (`cain-43-independent-reproduction/LICENSE-CODE`) restricts redistribution.

## Limitations

* **Experiment A (KSR-20 re-run on two fresh salts) cannot be re-run from public files.** It uses the private KSR-20 engine (its file hashes are pinned in `record/KSR143R_PREREGISTRATION.json`), and its 96 per-world rows were not preserved. Only its report is here.
* The original Ed25519-signed bundle (manifest, Merkle root, signature) was not preserved, so `code/cain/ksr143r/verify_ksr143r_offline.py` cannot be run as written. `verify_ksr143r_public.py` replaces it for experiment B and phase 2b.
* Phase 2b was preregistered after phase 2's result (deviation D1). `analyze.py` gained `analyze_b2()` after the phase-2 freeze (D2). The phase-2b preregistration pins the new hash, and this folder ships that version. The original verifier and bundle builder were written after both runs (D3).
* Tamper tests (18 Dec): one changed row value (with a recomputed checksum list), one deleted seed file and one added file were each rejected (exit code 1).
* Constructed task domains, one engine, the same team's code: this is an **internal** study. Re-running it is an engine reproduction, not an independent scientific replication.

## Related

* Engine audit and clean-room KSR-81R re-run (internal, 18 Dec 2026): [`cain-43-independent-reproduction/docs/engine-audit-2026-12-18/`](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/docs/engine-audit-2026-12-18)
* The KSR-81R correction: [`cain42-ksr81r-evidence/CORRECTION_2026-12-15.md`](https://github.com/cainstudio/cain42-ksr81r-evidence/blob/master/CORRECTION_2026-12-15.md)
