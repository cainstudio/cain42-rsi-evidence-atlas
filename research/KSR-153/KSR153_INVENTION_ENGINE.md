# KSR-153 — invention engine (framework)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. Objective: investigate whether CAIN can discover genuinely useful new computational
mechanisms, and distinguish invention from rediscovery.

## The invention cycle

`IDENTIFY BOTTLENECK → ANALYZE ALGORITHM → RESEARCH PRIOR ART → FORM HYPOTHESIS → GENERATE CANDIDATE →
IMPLEMENT → TEST vs FROZEN BASELINE → MEASURE (perf + compute) → REJECT / ACCEPT → RECORD EVIDENCE`.

## Mechanism families under investigation

novel search operators · adaptive optimization strategies · program transformations · algorithmic
simplification · dynamic resource allocation · improved candidate selection · search-space reduction ·
automated algorithm composition · hybrid symbolic-statistical methods · self-generated primitives.

## Novelty discipline (binding)

- Prior-art search **before** any novelty claim. A renamed existing operator is not an invention; a
  recombination of known operators is recorded as RECOMBINATION, not NEW.
- Provenance ledger (`KSR146_NEW_MECHANISM_REGISTRY.json` schema): parent hashes, edit path, dev/held-out
  evidence, novelty class.
- Measure the *actual benefit* (compute-normalized) of every accepted mechanism; "novel" without "useful"
  is not an invention.

## Evaluation

Frozen baseline solver(s); equal-compute controls; held-out task families; negative results preserved.
An accepted invention must transfer (raise held-out solve at ≤ compute) or it is rejected.

## Status

**DESIGNED · NOT EXECUTED.** No mechanism has been invented and validated; the registry remains empty.
