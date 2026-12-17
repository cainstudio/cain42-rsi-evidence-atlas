# KSR-154 — improvement of the improver (core experiment)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

Design-stage. This is the central second-order question: can CAIN improve the *mechanism that discovers
improvements*, not merely the solver?

## Separated components (each independently modifiable and ablatable)

task solver · search strategy · invention mechanism · evaluation mechanism · acceptance mechanism ·
resource-allocation mechanism · learning/inheritance mechanism.

## Frozen baseline improver

G0 = a fixed improver (diagnose → propose → test → accept) over the KSR-152 benchmark. All later
generations are compared to G0 and to its compute-matched controls.

## What the improver may modify about itself

hypothesis generation · search efficiency · candidate ranking · failure diagnosis · experiment selection ·
resource allocation · mutation/synthesis strategies · adaptation to unfamiliar problems.

## Controls (equal compute, all op-costs counted)

frozen baseline · random modifications · equal-compute additional search · best static configuration ·
shuffled/corrupted candidate selection · human-designed improvement (disclosed).

## Success criterion (second-order)

The modified improver must discover *more or better* improvements per unit compute than G0, on held-out
tasks, and the gain must survive the random/shuffled/compute controls. Producing more candidates is not
improvement; discovering better ones at ≤ cost is.

## Status

**DESIGNED · NOT EXECUTED.** No confirmatory run is authorized; the reliability gate (KSR-151) and
independent review must precede it.
