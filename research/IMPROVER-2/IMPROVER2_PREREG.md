# IMPROVER-2 Preregistration (frozen before final scores)

Date: 2026-12-17
Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Inherited from IMPROVER-1
IMPROVER-1 artifacts frozen in `core.h`, `meta.h`, `sealed.h`, `domains.h`.
- `I0()` = original improver (4-instruction search policy).
- `HAND()` = evolved/manual improver (10-instruction policy, higher cap/caution).
- `noise` binary = development-noise probe (not evidence).

## Hypotheses (pre-registered)
H1 (short-round): K short independently checked improvement rounds beat one long run at matched total practice trials, on BOTH independent scorers.
H2 (inherited mechanism): HAND/I2 beats I0 on solver improvement at matched budget.
H3 (second-order self-direction): I2 producing I3 via self-directed improvement beats I2 receiving equivalent non-self-directed edits (arm E) and original improver arm A/B.
H4 (compounding): generation g+1 improves the improvement mechanism again vs generation g, across fresh seeds and protected transfer domains, with positive slope.
H5 (economics): improvements persist at better or equal ops/trials per point.

## Arms
A. I0 improving solver.
B. I0 + equivalent manual edits (control).
C. I2 improving solver.
D. I2 improving its own improver -> I3 (self-directed).
E. I2 + equivalent non-self-directed edits (control).

## Frozen evaluation
- Solver worlds: domains 0 (bits),1 (lists),2 (nums), practice trials B=500.
- Protected transfer: SAT (d=3), scheduling (d=4), unseen before plan public.
- Independent scorers: Track 1 (primary) ep=heldout gain on fresh protected worlds with fixed seeds; Track 2 (shadow) same episodes but different heldout run stream and paired-world scoring.
- 16 fresh seeds per domain (7001+), disjoint from dev.
- Matched compute: identical total practice trial budget across arms (BRA=500, short rounds split 5x100 with independent checks between rounds).
- Confidence: 10k bootstrap 95% CI + sign tests; Holm across primary claims.

## Decision rules
- Claim requires both scorers to agree in direction and preregistered primary Track 1 to pass Holm p<0.05, CI lower>0, and practical delta>=2pp (or >=1pp for economics).
- If H4/H5 fail, report precise failure; no Level 6 / sustained RSI / AGI claim.
- Preserve raw JSONL, scores, edits, and lineage.

## Caveats
This is a bounded numerical-policy system, not a natural-language or neural agent. Self-direction means the improver is applied to its own numeric representation; it does not imply consciousness or agency.
