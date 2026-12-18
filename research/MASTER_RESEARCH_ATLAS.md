# CAIN-42 — Master Research Atlas

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION OF RSI: NOT YET OBTAINED**

Central navigation for the CAIN-42 recursive self-improvement research program. Status tags:
IMPLEMENTED · EXECUTED · REPRODUCED · INDEPENDENTLY VERIFIED · UNRESOLVED · FAILED · SUPERSEDED.
Links point to the evidence atlas (`cainstudio/cain42-rsi-evidence-atlas`) and the source repos.

## 1. Statistical reliability (the measurement layer)

| item | status | finding | evidence |
|---|---|---|---|
| i.i.d. Clopper–Pearson | FAILED | under-covers under clustering (0.62–0.86) | `research/KSR-147/`, `research/KSR-150/` |
| deff-CP point ICC (R6) | DISPROVEN | ICC bias grows with ICC | `research/KSR-150/KSR150_FAILURE_ANALYSIS.md` |
| deff-CP +0.2 margin (R7) | SUPERSEDED | fails at ρ≥0.4–0.5 | `research/KSR-147/` |
| deff-CP ICC floor 0.5 | VALID, zero power | interval ≈3× true rate | `research/KSR-150/` |
| Bayesian beta-binomial | UNRESOLVED | under-covers (0.65–0.80) with correct grid | `research/KSR-151/` |
| Escalation + margin gate | RECOMMENDED (design) | C≈1000–2000 needed | `research/KSR-151/KSR151_STATISTICAL_FOUNDATION.md` |

## 2. First-order self-improvement (task solving)

| study | status | result |
|---|---|---|
| CIE-1 inheritance | EXECUTED | first-order gain; no second-order (T9 +0.3) |
| SEQREC-1 / ONJOB-1 | EXECUTED | learning sometimes pays |
| Stream V2 | EXECUTED·REPRODUCED | +0.1500 at 0.67× ops |
| HDA-1 | EXECUTED | +0.0783 at 1.84× ops |
| SELFMOD-1 | EXECUTED·REPRODUCED | **NOT ESTABLISHED** (+0.025, p=0.44; HAND 0.20 > SELF_MOD 0.1667) |

## 3. Second-order RSI (improving the improver)

| study | status | result |
|---|---|---|
| IMPROVER-1 | EXECUTED | +4.36 S1; **not self-caused** (F8 matched), P1 missed |
| KSR-81R | SUPERSEDED | +0.0433 at equal compute, below 0.05 |
| KSR-113–124 | FAILED | improvers-of-improvers made slightly worse editors |
| SELFMOD-1 | NOT ESTABLISHED | human control beat self-mod; plateau 2→5→6→6 |

## 4. Invention, transfer, meta-learning

| item | status |
|---|---|
| Primitive invention (HDA-1) | EXECUTED (+0.0967 ablation) |
| Invention mechanisms A–J (KSR-146/147) | DESIGNED, not validated |
| Cross-domain transfer | UNDERPOWERED (KSR-92) / DESIGNED (KSR-144/156) |
| Meta-evaluation / adaptive experimentation | DESIGNED |

## 5. Governance and reproducibility

- Zero-CAIN-import verifiers for every number; SHA-256 manifests; frozen seeds.
- Correction register (`SCIENTIFIC_CORRECTIONS.md`): 8+ entries.
- Independent reproductions: 1 (Darla Brown, KSR-81R engine). **Independent scientific replication of an
  RSI result: none.**

## 6. Status boundary

Infrastructure progress ≠ experimental progress ≠ demonstrated RSI. Levels 0–6 in
`research/KSR-147/KSR147_RSI_EVIDENCE_CLASSIFICATION.md`: **Level 0 only** (hypotheses proposed).

## 7. Where the program stands

First-order: shown in constructed worlds. Second-order: **not established** (SELFMOD-1, IMPROVER-1 P1,
KSR-81R, KSR-113–124). Compounding: **not established**. Transfer: underpowered/designed. Independent
scientific replication of RSI: **not yet obtained** (external checks so far: Darla Brown's signed, self-declared independent rerun of the KSR-81R engine; Amanda's signed paid offline review). The measurement layer (reliability estimator) is now honestly characterized: the
binding constraint is cluster count, and the gate must be reformulated as a margin-based test with
escalation. The improver itself remains the open scientific target (KSR-152–154).
