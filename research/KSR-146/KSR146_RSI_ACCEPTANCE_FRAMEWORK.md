# KSR-146 — next-generation RSI acceptance framework (Phase 8)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Principle

Eight dimensions, each with its **own** prespecified acceptance criterion. No composite score. No
substitution between dimensions. Synthetic demonstration is never experimental evidence.

## The eight dimensions

| id | dimension | acceptance criterion (each prespecified, Holm-corrected) |
|---|---|---|
| A | first-order improvement | task solve improves vs FROZEN at equal compute |
| B | second-order improvement | the *improver* improves: SELF_MOD beats FROZEN **and** RANDOM_EDIT **and** SHUFFLED **and** COMPUTE_MATCHED **and** MEMORY_ONLY, CI-low > 0 |
| C | generational persistence | gain present in every generation after first appearance; no regression |
| D | transfer | gain holds on genuinely unseen domains (transfer protocol, ≥10% cost cut, non-inferior accuracy) |
| E | causal attribution | accepted edits (not random/shuffled/compute/memory) are the cause; ablation confirms |
| F | compounding | positive slope of per-generation *gains* (curvature) ≥ SESOI, surviving leave-one-lineage-out |
| G | inheritance | verified discoveries retained; harmful/regressive ones retired without cumulative loss |
| H | independent reproducibility | an external party reproduces the result from the clean-room package |

## Non-substitution rules (explicit)

- A≠B: a first-order gain is not second-order RSI.
- B≠D: second-order without transfer is not general improvement.
- B≠F: second-order without accelerating gain is not compounding.
- A–G ≠ H: nothing is "established" until independently reproduced.
- Synthetic ≠ experimental: simulations are design validation, never a capability claim.

## Status mapping

Each dimension is reported PASS / PARTIAL / FAIL / INCONCLUSIVE / NOT TESTED. **RSI is not established
unless B, C, D, E, F, and H are all met**; AGI/Level E require entirely separate criteria and do not
follow from any RSI result.

## Why this is stricter than KSR-144

KSR-144 measured A/B/C/D. This framework adds E (causal attribution as its own gate), F (curvature
compounding), G (inheritance without regression), and H (external reproduction) as separately-gated
dimensions, so a favorable benchmark score can never masquerade as RSI.
