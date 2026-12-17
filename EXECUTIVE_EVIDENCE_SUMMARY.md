# Executive evidence summary

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**In one sentence:** CAIN-42 has shown many bounded first-order improvements, and one improver that became better at improving solvers. It has **not** shown that self-modification caused that gain, that the gain repeats across generations, or that it transfers to unrelated task families. No outside party has replicated an RSI result.

| Question | Answer | Evidence |
|---|---|---|
| Does CAIN-42 get better at tasks by learning from its own work? | **Yes**, in constructed worlds, at equal total compute | CIE-1 (+12.9 points; repays its cost +18.9), SEQREC-1 (x3.93 v never learning), ONJOB-1 |
| Has an improver become a better improver? | **Once**, at second order | IMPROVER-1 S1 +4.36, S2 +4.15 (two scorings) |
| Was self-modification the cause? | **No** | IMPROVER-1: the original's edits did as well (P2 −0.69) |
| Does a better improver make a better improver? | **Not shown** | IMPROVER-1 P1 +0.9992 against 1.0; KSR-113–124, V8, PRS-1, RGN-1, LINEAGE-1/2/3 failed |
| Does it compound over generations? | **No**; gains plateau | V12 levels off after generation 3; INF-1 G2 = G1 |
| Does it transfer? | Within a family; **not across unrelated families** | SEQREC-1 H8 (new field, same kind); SO-2 contamination; V8 EXTERNAL-8 −0.008 |
| Is the record trustworthy? | Integrity **yes** (hashes, timestamps, verifiers); science is **internal only** | 371 packages pass their own clean-room verifier; outside: Darla Brown (KSR-81R engine), Amanda (review) |

**What an investor should take away.** The asset is a rigorous, self-critical experimental and evidence system that reports its failures. It is not, today, a demonstrated recursively self-improving AI. The next milestone is a self-caused improver gain with an outside replication; see [RSI_VERDICT.md](RSI_VERDICT.md).
