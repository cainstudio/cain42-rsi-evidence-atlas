# KSR-155 — Controlled multi-generation improver experiment

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Question (estimand E: multi-generation compounding)

Does an improver keep improving across generations G0→G4, and does **inheritance**
(passing the accumulated improvement state) beat a **non-inheriting** improver at equal
total compute? This measures the *improver*, not a solver score.

## 2. Design

- World: depth-2 symbolic programs over a non-uniform op distribution (so a better op
  frequency prior → a better ranking → a better solver).
- Improver state = accumulated op-frequency prior (its "knowledge").
- Three arms, **equal total compute**:
  - **RECURSIVE** — G0..G4 each inherit the prior and add a fresh 40-task slice.
  - **FROZEN** — G0 re-run each generation on its own 40-task slice, no accumulation.
  - **ONE_SHOT** — a single improver given the recursive arm's total data (200 tasks) in
    one diagnostic.
- Primary contrast: RECURSIVE G4 vs ONE_SHOT. If inheritance is worth anything beyond
  accumulating data, RECURSIVE must beat ONE_SHOT.

## 3. Results (seed 20261217, 100 held tasks, solver budget 800)

| generation | RECURSIVE (inherits) | FROZEN (no inheritance) |
|---|---|---|
| G0 | 0.4308 | 0.4308 |
| G1 | 0.4708 | 0.5042 |
| G2 | 0.5108 | 0.4050 |
| G3 | 0.4917 | 0.4242 |
| G4 | 0.5017 | 0.4142 |

ONE_SHOT (200 tasks, one diagnostic): **0.5017**.

- recursive G4 − G0 = **+0.0709** (the improver's solver *does* improve).
- recursive G4 − ONE_SHOT = **0.0000** (inheritance across generations adds nothing).
- Trajectory is **non-monotonic** (G2 0.5108 → G3 0.4917), not a clean compounding curve.

## 4. Verdict

**Multi-generation compounding is NOT SUPPORTED.** The recursive improver improves from
G0 to G4, but its final capability is *exactly* equal to a single improver given the same
total data in one shot. The "multi-generation" advantage is fully explained by
accumulated data, not by an improving improvement mechanism. Inheritance does not compound
here; it merely sums data.

This is consistent with KSR-154 (self-modification adds nothing beyond the config it
selects) and KSR-143R (no second-order gain at equal compute). Product improvement is
real; improver improvement and compounding are not demonstrated.

## 5. Reproduction

```bash
cd research/KSR-155
python3 -I ksr155_multigeneration.py   # -> ksr155_multigeneration_results.json
```

## 6. Limits

- Single task family; the improver's "state" is a single frequency prior; the
  self-modification/inheritance mechanism is a fixed data-accumulation rule (human-specified).
- Not confirmatory; no sealed data.
