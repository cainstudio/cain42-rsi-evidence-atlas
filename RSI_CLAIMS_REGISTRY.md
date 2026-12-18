# RSI claims registry

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

One row per claim; machine-readable copies: [`COMPLETE_EVIDENCE_INDEX.json`](COMPLETE_EVIDENCE_INDEX.json), [`COMPLETE_EVIDENCE_INDEX.csv`](COMPLETE_EVIDENCE_INDEX.csv) (also as `CLAIMS_LEDGER.json`).

Sources (pinned by commit and sha256 in the JSON `built_from`): the RSI census of 11 Dec (sealed bundles and private-monorepo folders), the HQ experiment registry (to 14 Dec), the Genesis ∞ ledger (11-17 Dec), hand audits (`sources/audits.json`).

## By class

| Class | Claims |
|---|---|
| PARTIALLY VERIFIED RSI | 2 |
| SUPPORTING RSI MECHANISM | 203 |
| RELATED BUT NOT RSI | 149 |
| INCONCLUSIVE | 172 |
| FAILED OR CONTRADICTED | 185 |
| UNTESTED OR BLOCKED | 48 |

## Hand-audited claims (all classes)

| Class | Claim | Commit | Verdict | Evidence |
|---|---|---|---|---|
| 2 PARTIALLY VERIFIED RSI | `IMPROVER-1` | e3a298f | improver improvement at second order is shown; self-modification as its cause and repetition are not | [source](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d526) |
| 2 PARTIALLY VERIFIED RSI | `RSIE-75775a6e` |  | system-selected improvement policy beat its own earlier policy (+0.067) and a random policy, replicated (+0.077); designed policy space, deliberately weak start… | [source](https://clawx.click/evidence/e172-self-improved-process-2026-11-24/) |
| 3 SUPPORTING RSI MECHANISM | `CIE-1` | 9c32558 | useful inheritance (information), not a stronger improvement process | [source](https://github.com/cainstudio/cain42-cie-1-inheritance-study/tree/9c325586505c6f3e0a73f303c389846ba9) |
| 3 SUPPORTING RSI MECHANISM | `ONJOB-1` | 41aee07f6873789cd6ab8fbb39165c4961b9e423 | first-order learning repays its cost; recursion does not help | [source](https://github.com/cainstudio/cain42-onjob-1-learning-study/tree/41aee07f6873789cd6ab8fbb39165c4961b9e423) |
| 3 SUPPORTING RSI MECHANISM | `REPO:cain42-ksr107` |  | supporting: selection by a labelled probe; probe designed by hand | [source](https://github.com/cainstudio/cain42-ksr107) |
| 3 SUPPORTING RSI MECHANISM | `REPO:cain42-ksr109` |  | supporting | [source](https://github.com/cainstudio/cain42-ksr109) |
| 3 SUPPORTING RSI MECHANISM | `REPO:cain42-unified-loop-demo` |  | learning does nearly all the work | [source](https://github.com/cainstudio/cain42-unified-loop-demo) |
| 3 SUPPORTING RSI MECHANISM | `RSI-HO18-CANDGEN` |  | supporting inventor mechanism | [source](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/6690cfe861702058b6635b6c6e3ac715bc10818f/vault/CAIN42_RSI_HO18_CANDGEN_2026-12-12) |
| 3 SUPPORTING RSI MECHANISM | `RSI-HO34-FRESH-REPL` |  | supporting (verification mechanism), not recursive | [source](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/6690cfe861702058b6635b6c6e3ac715bc10818f/vault/CAIN42_RSI_HO34_FRESH_REPL_2026-12-12) |
| 3 SUPPORTING RSI MECHANISM | `RSI-PGI5R-POWERED-REPLICATION` |  | supporting evaluator-learning mechanism | [source](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/6690cfe861702058b6635b6c6e3ac715bc10818f/vault/CAIN42_RSI_PGI5R_POWERED_REPLICATION_2026-12-13) |
| 3 SUPPORTING RSI MECHANISM | `RSI-SO-4F [cain-42-meta-evolution-2026-12-12]` | 0c8f275 | better successor, no shown improvement of the improvement process | [source](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12/tree/0c8f275) |
| 3 SUPPORTING RSI MECHANISM | `RSIE-5623e754` |  | all 11 hypotheses on both salts incl. vs 4x compute; the update rule is human-designed and shared structure is built in | [source](https://clawx.click/evidence/sop3-drift-evidence-memory-2026-12-09/) |
| 3 SUPPORTING RSI MECHANISM | `RSIE-9593053b` |  | two meta steps from an operator-declared ladder, both salts; third order plateaus | [source](https://clawx.click/evidence/iop2-meta-research-2026-11-29/) |
| 3 SUPPORTING RSI MECHANISM | `RSIE-b75f688e` |  | diagnosis-guided improver +0.211, reproduced internally on fresh salts (KSR-143R); meta-step still worse; equals 2x compute | [source](https://clawx.click/evidence/ksr20-governed-rsi-2026-12-02/) |
| 3 SUPPORTING RSI MECHANISM | `SEQREC-1` | 0e8417b | self-generated training repays its cost; better training data, not a better training procedure | [source](https://github.com/cainstudio/cain42-seqrec-1-self-training/tree/0e8417b7bbc600c47eed68a15fb863c5b93e0cb4) |
| 4 RELATED BUT NOT RSI | `GENESIS-V3-EVALUATOR-FIDELITY` | 7e6d7ee | an optimiser exploits a visible scorer; evaluation safeguard result, not RSI | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7eecb24c617d9f931a53bf89814a5fbd279d/project-genesis-v3-2026-12-17/exp3-evaluator-fidelity) |
| 4 RELATED BUT NOT RSI | `GENESIS-V4-EVALUATOR-FIDELITY-MICROIR` | 7e6d7ee | weaker gates are exploited as expected; the test-hidden gate showed no inflation in this small pilot; evaluation safeguard result, not RSI | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7eecb24c617d9f931a53bf89814a5fbd279d/genesis-v4-20261217/evaluator-fidelity-microir) |
| 4 RELATED BUT NOT RSI | `HDA-1` |  | supporting at most; the improvement to the improver is human-designed | [source](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence) |
| 4 RELATED BUT NOT RSI | `MERT2-HC1-AUDIT` | f1c12b6d1867b57b057078e0c44f5d31841ebdc7 | 1 of 8 planned tests supported on 20 fresh seeds | [source](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit/tree/f1c12b6d1867b57b057078e0c44f5d31841ebdc7) |
| 4 RELATED BUT NOT RSI | `OPENCODE-CLAIMS-REGISTRY-2e55825` | 2e55825 | written and pushed by an outside agent (opencode app), not a Claude session; it prints a zero replication counter against the project's wording rule; this atlas… | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/2e55825) |
| 4 RELATED BUT NOT RSI | `REPO:cain-43-independent-reproduction` |  | artifact reproduction of a failed second-order claim (see RSIE-fe40dbdf) | [source](https://github.com/cainstudio/cain-43-independent-reproduction) |
| 4 RELATED BUT NOT RSI | `REPO:cain43-rsi-kit4` |  | reproduction kit, no outside run recorded | [source](https://github.com/cainstudio/cain43-rsi-kit4) |
| 4 RELATED BUT NOT RSI | `RSI-HO16-GENERATIONS` |  | representation compounding across generations, not improvement of the improver | [source](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/6690cfe861702058b6635b6c6e3ac715bc10818f/vault/CAIN42_RSI_HO16_GENERATIONS_2026-12-12) |
| 4 RELATED BUT NOT RSI | `RSI-HO30-DEPTH4-REAUDIT` |  | measurement audit; important correction to low-budget results elsewhere | [source](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/6690cfe861702058b6635b6c6e3ac715bc10818f/vault/CAIN42_RSI_HO30_DEPTH4_REAUDIT_2026-12-12) |
| 4 RELATED BUT NOT RSI | `RSIE-5a295b1a` |  | real model (claude-haiku-5-5); safe note policy is human-designed | [source](https://clawx.click/evidence/sop6-safe-self-notes-2026-12-09/) |
| 4 RELATED BUT NOT RSI | `V13-AUDIT` | 95d75af94bf165b31ccba802376c7f435ff6c865 | audit (correction to V13) | [source](https://github.com/cainstudio/cain42-v13-fair-baseline-audit/tree/95d75af94bf165b31ccba802376c7f435ff6c865) |
| 4 RELATED BUT NOT RSI | `V14` | 7eedf33f617e23ba99cdad27ab6e7866afda8f6c | evaluator capability, no improvement loop | [source](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment/tree/7eedf33f617e23ba99cdad27ab6e7866afda8f6c) |
| 5 INCONCLUSIVE | `HIERCOMP-1` | 6a0481f832084af1dd938244137eeb03c1c16698 | +22 points on circuits; missed the stricter planned test in its audit | [source](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study/tree/6a0481f832084af1dd938244137eeb03c1c16698) |
| 5 INCONCLUSIVE | `MERT-2` | c05eb42c913139d547ba1d00f4b3af91d236cee2 | mostly not established | [source](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi/tree/c05eb42c913139d547ba1d00f4b3af91d236cee2) |
| 5 INCONCLUSIVE | `OPENCODE-TOY-SWAP` |  | unchecked diagnostic; no class above 5 until re-run under a public plan | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/eaee3b6/project-genesis-v3-2026-12-17) |
| 5 INCONCLUSIVE | `REPO:cain42-superorganism-v11-unseen-test` |  | inconclusive for capability; efficiency gain only | [source](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test) |
| 5 INCONCLUSIVE | `RSI-SO-2` |  | E1 +0.0403 [+0.0109,+0.0696] at 1.006x ops; E4 vs compute-matched +0.1292 at 0.807x ops; E3 generational progression NOT met (+0.0231, CI crosses 0); 24 drand s… | [source](https://github.com/cainstudio/cain42-meta-evolution-rsi-so2-so3) |
| 5 INCONCLUSIVE | `STREAM-V2` |  | registry status POSITIVE RESULT downgraded by audit: without a held-out split the claim cannot be established | [source](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence) |
| 6 FAILED OR CONTRADICTED | `CHOOSER-1` | 620d498066c3f594b07ffbc507ec4b00eb54e3b5 | 11.6% against 12.0% without | [source](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
| 6 FAILED OR CONTRADICTED | `GENESIS-INF-1` | c347053 | failed: NO_IMPROVEMENT, NOT_COMPOUNDING; integrity PASS | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/c347053b46a3e3484c6eb9a745407fa8a7bf46f5/inf1) |
| 6 FAILED OR CONTRADICTED | `HIERCOMP-2` | 33013f09d90c8bfe539893e081b22204faf7045a | learned library +23.4 on circuits, -5.9 on sequences; second round added nothing; no test passes with family correction | [source](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi/tree/33013f09d90c8bfe539893e081b22204faf7045a) |
| 6 FAILED OR CONTRADICTED | `IMPROVER-2` | 03e0cd7 | failed: no causal self-improvement, no better successor, no compounding | [source](https://github.com/cainstudio/cain42-rsi-evidence-atlas/tree/03e0cd7/research/IMPROVER-2) |
| 6 FAILED OR CONTRADICTED | `MERT-3` | a659ba261b917ee8dd82a37e8a5b4b5b9c7fd144 | contradicted by direct search | [source](https://github.com/cainstudio/cain42-mert-3-feedback-study/tree/a659ba261b917ee8dd82a37e8a5b4b5b9c7fd144) |
| 6 FAILED OR CONTRADICTED | `OPENCODE-EXP1-SWAP` | 43c2794 | failed on reach; efficiency only (reordering) | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/43c2794) |
| 6 FAILED OR CONTRADICTED | `PROOFOPT-1` | 80a8d0fcb7c65c6f199d3836f27443dce2f0e651 | 87.9% against 92.9% for blind search at equal work; 0 of 6 planned tests supported | [source](https://github.com/cainstudio/cain42-proofopt-1-practice-study/tree/80a8d0fcb7c65c6f199d3836f27443dce2f0e651) |
| 6 FAILED OR CONTRADICTED | `REPO:cain-42-rsi-phase-1` |  | failed | [source](https://github.com/cainstudio/cain-42-rsi-phase-1) |
| 6 FAILED OR CONTRADICTED | `REPO:cain-42-rsi-rep-1` |  | failed | [source](https://github.com/cainstudio/cain-42-rsi-rep-1) |
| 6 FAILED OR CONTRADICTED | `REPO:cain-42-rsi-sel-1` |  | failed | [source](https://github.com/cainstudio/cain-42-rsi-sel-1) |
| 6 FAILED OR CONTRADICTED | `REPO:cain42-ksr96` |  | central claim null | [source](https://github.com/cainstudio/cain42-ksr96) |
| 6 FAILED OR CONTRADICTED | `REPO:cain42-superorganism-v10-equal-time-study` |  | failed | [source](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study) |
| 6 FAILED OR CONTRADICTED | `REPO:cain42-superorganism-v8-autonomous-scientific-evolution` |  | improver-improvement part failed; first-order guide helps only on own tasks | [source](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution) |
| 6 FAILED OR CONTRADICTED | `REPO:cain43-genesis` |  | failed v human baseline; first-order only | [source](https://github.com/cainstudio/cain43-genesis) |
| 6 FAILED OR CONTRADICTED | `REPO:cain43-ksr113-124` |  | improver-of-improvers failed | [source](https://github.com/cainstudio/cain43-ksr113-124) |
| 6 FAILED OR CONTRADICTED | `RSE-2` | 620d498066c3f594b07ffbc507ec4b00eb54e3b5 | new search 9.1% against 9.3% at twice the operations | [source](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
| 6 FAILED OR CONTRADICTED | `RSE-3` | 2985542a12c2ba4db7b94338df5a2a8884082d55 | +2.27 points against a bar of 10 | [source](https://github.com/cainstudio/cain42-rse-3-inverse-cv-study/tree/2985542a12c2ba4db7b94338df5a2a8884082d55) |
| 6 FAILED OR CONTRADICTED | `RSE-4` | 4f0070a4d1dd961c7c4db1ac72b011af4747c31d | -2.05 points at 7.74x operations | [source](https://github.com/cainstudio/cain42-rse-4-exact-state-dp-study/tree/4f0070a4d1dd961c7c4db1ac72b011af4747c31d) |
| 6 FAILED OR CONTRADICTED | `RSE-TARGETPOOL` | f4d22799a0ba91753b5d3b88a15b54940373049e | more candidates, same 12 of 220 solved | [source](https://github.com/cainstudio/cain42-target-pool-pilot/tree/f4d22799a0ba91753b5d3b88a15b54940373049e) |
| 6 FAILED OR CONTRADICTED | `RSI-HO-5 [cain-42-meta-evolution-2026-12-12]` | 0c8f275 | no higher-order effect | [source](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12/tree/0c8f275) |
| 6 FAILED OR CONTRADICTED | `RSI-SO-2 [cain-42-meta-evolution-2026-12-12]` | 0c8f275 | held-out claim not established: inconclusive, not failed | [source](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12/tree/0c8f275) |
| 6 FAILED OR CONTRADICTED | `RSI-SO-3 [cain-42-meta-evolution-2026-12-12]` | 0c8f275 | failed | [source](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12/tree/0c8f275) |
| 6 FAILED OR CONTRADICTED | `RSIE-fe40dbdf` |  | second-order claim failed; engine artifacts independently reproduced | [source](https://clawx.click/evidence/ksr81r-autonomous-invention-meta-improvement-2026-12-06/) |
| 6 FAILED OR CONTRADICTED | `SCI-1` | 949dad8b98542c99afe1664e61dc50cfddca70c8 | recursive part failed; learned order is first-order | [source](https://github.com/cainstudio/cain42-sci-1-physics-law-study/tree/949dad8b98542c99afe1664e61dc50cfddca70c8) |
| 6 FAILED OR CONTRADICTED | `V12` | 76043cc | contradicted by the equal-compute control | [source](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study/tree/76043cc1d42374fe90bf3925e10769ecaa94a9fb) |
| 6 FAILED OR CONTRADICTED | `V13` | eee366c47666021ece27d2cb41dc7fd4a20f13c2 | contradicted by its audit | [source](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer/tree/eee366c47666021ece27d2cb41dc7fd4a20f13c2) |
| 7 UNTESTED OR BLOCKED | `HEARTBEAT` |  | planning | private (not inspectable) |
| 7 UNTESTED OR BLOCKED | `ITI-1` |  | planned by session 46911a; fresh sealed held-out set committed by hash before code freeze (tasks fcdca26ab8c8212d60b354595fcb663caa843075797cc0a6220f44f9d671ff9… | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY) |
| 7 UNTESTED OR BLOCKED | `PROOF-1` |  | in development | private (not inspectable) |
| 7 UNTESTED OR BLOCKED | `REPO:cain-42-frontier-run-protocol` |  | untested | [source](https://github.com/cainstudio/cain-42-frontier-run-protocol) |
| 7 UNTESTED OR BLOCKED | `RGN-2` |  | preregistered 11 Dec (RFC 3161), never run, no result | [source](https://github.com/cainstudio/cain-42-rsi-evidence-2026-12-09/tree/main/rsi-census-2026-12-11) |
| 7 UNTESTED OR BLOCKED | `SELFMOD-1` |  | not run, replaced by ITI-1. The package at 124dec1 was written by an outside agent (opencode app), not by the SELFMOD-1 owner; its audit wrongly credits session… | [source](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/82638f4) |
| 7 UNTESTED OR BLOCKED | `SEQREC-2` |  | in development | private (not inspectable) |
