# CAIN-42 — RSI evidence dashboard

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT OBTAINED**

Checked against the source files on 17 December 2026 (UTC). Every row links to a numbered entry in the [master evidence register](research/RSI_EVIDENCE_REGISTER.md), where you can find the design, controls, compute accounting, seeds, confidence interval, commit and limitations. The census of all 759 candidate claims is in [DASHBOARD.md](DASHBOARD.md).

CAIN-42 does not ask you to believe its claims. Each claim below links to the evidence, the controls, the code and the limitations you need to check it yourself.

## 1. First-order improvement (a better solver or search procedure)

| What | Result | Status | Register |
|---|---|---|---|
| Stream V2 v human-designed search, 30 untouched seeds | +0.1500 solve (95% CI +0.1307 to +0.1693) at **0.6728×** the human's operations, 0 false positives | **PARTIALLY SUPPORTED**: new seeds, but the same task families | [R-03](research/RSI_EVIDENCE_REGISTER.md#r-03--stream-v2-adaptive-discovery-stream-v-human-design) |
| Primitive invention (Stream V2 with v without invention) | +0.0967 (CI +0.0852 to +0.1082) at 1.0028× compute | EXECUTED; the inventor targeted tasks already known to be unsolved | R-03, R-02 |
| HDA-1 AI-designed v human design | +0.0783 at MULT=6, but at **1.84×** compute; +0.0317 at MULT=3, **below** the +0.05 bar | **NOT ESTABLISHED** as an efficiency gain | [R-02](research/RSI_EVIDENCE_REGISTER.md#r-02--hda-1-ai-designed-search-vs-human-design) |
| SELFMOD-1: the improver rewrites its own search code | +0.025 (lower 95% −0.069), p ≈ 0.44; hand-written HAND 0.20 > SELF_MOD 0.1667 | **NOT ESTABLISHED** | [R-07](research/RSI_EVIDENCE_REGISTER.md#r-07--selfmod-1-improver-rewrites-its-own-search-code) |
| GENESIS-INF-1: a learned search-order prior | +0.0636, lower bound 0.000; a shuffled prior does as well | **DISPROVEN** under the tested conditions | [R-08](research/RSI_EVIDENCE_REGISTER.md#r-08--genesis-inf-1-learned-search-order-prior) |

**What is shown:** CAIN-42's research process has produced search procedures that solve more KSR-81R-family tasks than the earlier human design, on seeds never used in development, and in Stream V2's case with fewer operations.
**What is uncertain:** whether the gain survives on new task families. Also, the human baseline is capped (4× budget adds +0.0000), and these designs were written by the research process. They were not produced by the system modifying itself.

## 2. Second-order improvement (does it improve its own improver?)

| Layer | Best evidence | Status |
|---|---|---|
| Improvement in task performance | Stream V2, HDA-1 (above) | first-order gains only; PARTIALLY SUPPORTED at best |
| Improvement in search strategy | Stream V2 ablations (`NO_INVENTION` −0.0967, `SINGLE_GEN` −0.1211 v the full design) | EXECUTED; the strategy is fixed, not self-improved |
| Improvement in the improver itself | IMPROVER-1: the evolved improver is +4.36 points better at improving solvers (CI 3.23 to 5.46). **However, the original making the same edits did as well**, so self-editing is not shown to be the cause. | **PARTIALLY SUPPORTED** ([R-05](research/RSI_EVIDENCE_REGISTER.md#r-05--improver-1-evolved-improver-v-original-improver)) |
| Improvement in the process that improves the improver | RSI-SO-1 second-order v first-order: **+0.0200 (CI −0.0248 to +0.0648)**; KSR-81R corrected: +0.0433, below its 0.05 bar; IMPROVER-1 P1 "better at making improvers" not met | **NOT ESTABLISHED** ([R-04](research/RSI_EVIDENCE_REGISTER.md#r-04--rsi-so-1-preregistered-second-order-test-inside-the-hda-1-package), [R-01](research/RSI_EVIDENCE_REGISTER.md#r-01--ksr-81r-confirmatory-engine-second-order-claim)) |
| Multi-generation compounding | RSI-SO-1 generation steps −0.022, +0.022, +0.050, none significant; SELFMOD-1 machinery plateau 2 → 5 → 6 → 6 | **NOT ESTABLISHED** |
| Transfer to untouched tasks | RSI-SO-1 transfer v frozen M0: **−0.1100 (significantly worse)**; Stream V2 unseen `dynamic` domain +0.1400, but it is first-order and from the same benchmark family | **NOT ESTABLISHED** for second-order |

**Answer:** No. CAIN-42 has not shown that it improves its own improvement mechanism in a way that beats equal-compute controls. IMPROVER-2 ran on 17 Dec and failed (no causal self-improvement, no better successor, no compounding; internal, with plan deviations: [`research/IMPROVER-2/`](research/IMPROVER-2/)). ITI-1, the sealed-set test that would decide this, is planned and has no result yet.

## 3. Generalization

| Does it survive… | Evidence | Answer |
|---|---|---|
| New seeds | Stream V2 (30 untouched), HDA-1 (20 + 60 fresh), RSI-SO-1 (20 fresh) | **Yes**, for the first-order results |
| New tasks | Stream V2 and the inventor were developed on the same KSR-81R families they were scored on; IMPROVER-1 S2 holds on sealed kinds (+4.15) | **Partly**: one result, internal |
| New environments | No result outside the organisation's constructed Micro-IR worlds | **Not tested** |
| Cold starts | RSI-SO-1 cold start +0.0778 (CI +0.0216 to +0.1340), but it compares two improvers within one arm and is not a transfer test | **Weak** |
| Independent implementations | KSR-147 statistics: three separately written code paths agree (all by Claude sessions; internal). INF-1: three scoring paths agree (internal). No outside re-implementation of any RSI experiment. | **Internal only** |
| Equal-compute controls | Stream V2 at 0.6728× (yes); HDA-1 at 1.84× (fails); KSR-81R with the library kept, +0.0433 (below the bar); RSI-SO-1 v frozen M0, +0.025 (null) | **Mixed**: first-order passes, second-order fails |

## 4. Reproducibility

| Package | How to run | Status (17 Dec 2026) |
|---|---|---|
| HDA-1 / Stream V2 / RSI-SO-1 offline verifier | see [INDEPENDENT_RESEARCHER_START_HERE.md](INDEPENDENT_RESEARCHER_START_HERE.md) §7 | **17/17 PASS**, fresh clone. **Stream V2 re-executed:** 90/90 rows identical to the published raw rows ([script and output](research/reruns/stream-v2-2026-12-17/)). HDA-1 and RSI-SO-1 arms were not re-executed in this audit. |
| KSR-147 R7 engines | `research/KSR-147/*.py` (numpy, scipy) | 11/11 hashes OK; all three re-run with byte-identical outputs |
| KSR-81R frozen engine | [cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction) | reproduced once outside (Darla Brown) |
| Atlas integrity | `python3 -I tools/check_atlas.py` | PASS on this branch |
| KSR-144, KSR-145, KSR-146 ([144](research/KSR-144/), [145](research/KSR-145/), [146](research/KSR-146/)) | each folder's `PUBLICATION_SHA256SUMS.txt` | **published in this release**; original manifests kept, with two disclosed mismatches |
| SELFMOD-1 scoring | KSR-146 clean-room verifier | **PASS** on the published raw rows ([SELFMOD-1-RAW](research/SELFMOD-1-RAW/), 2,880 rows): +0.0250, lower 95% −0.0694 |

## 5. Independent replication (reported separately from internal checks)

| Kind | Record |
|---|---|
| External offline review | **Amanda**: signed, paid, 165 checks across 100 repositories, 7–8 Dec 2026 ([ledger](https://github.com/cainstudio/cain-42-external-review-ledger)). A review, not a re-run. |
| External engine reproduction | **Darla Brown**: signed reproduction of the frozen KSR-81R engine, 14/14 primary and 2/2 structural results; attestation verifies 11/11; independence self-declared ([Zenodo](https://doi.org/10.5281/zenodo.25246277)). It confirms the engine's results, and those results (after correction) show **no** second-order gain. |
| Independent scientific replication of an RSI result | **Not obtained.** No unaffiliated researcher has re-implemented an RSI experiment and produced new evidence. |
| Internal verification | Separately written codebases by other Claude sessions (KSR-147, INF-1), blind second reading of the atlas (9 of 16 agreed). This is **not** external replication. |

## 6. Scientific limitations and open blockers

- **No validated reliability gate.** R6 is disproven; the R7 +0.2 margin is disproven for general use; the ICC floor 0.5 has zero power. A confirmatory second-order study cannot be preregistered until this is solved ([C-5](SCIENTIFIC_CORRECTIONS.md)).
- **Second-order tests are null or untested.** RSI-SO-1 is null, KSR-81R is below its bar, IMPROVER-2 failed, and ITI-1 has no result.
- **Constructed benchmarks**, all authored by the same organisation.
- **Human-defined search spaces.** In RSI-SO-1 the meta-levers and upgrade operators are human-written; in HDA-1 the gain is attributed to human components.
- **Re-execution gaps.** `reproduce.sh` in the HDA-1 package points at the wrong code path (a workaround is documented); the frozen HDA-1 verifier `verify_hda1_offline.py` is not published; SELFMOD-1's protected fresh-input re-check was never run; the replication kit's BOUND-6 fails at import.
- **Provenance.** SELFMOD-1 was run by an outside agent against its sealed set, which is now declared used, and its protected fresh-input re-check was not run.
- Full list: [FAILED_AND_INCONCLUSIVE_RESULTS.md](FAILED_AND_INCONCLUSIVE_RESULTS.md), [LIMITATIONS.md](LIMITATIONS.md), [SCIENTIFIC_CORRECTIONS.md](SCIENTIFIC_CORRECTIONS.md).

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**
