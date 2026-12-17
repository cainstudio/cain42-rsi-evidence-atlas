# KSR-144 — second-order power validation (DESIGN STAGE — SYNTHETIC)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic. Numbers from `simulations.py` (S3). Primary contrast: SELF_MOD vs FROZEN at equal compute,
SESOI 0.02, n=30 seeds/lineages, one-sided α=0.05, paired.

## 1. Power at n=30, SD=0.022

| effect | base power | Holm (α/10) |
|---:|---:|---:|
| 0 (null) | .05 | .005 |
| 0.01 (below SESOI) | .784 | .410 |
| 0.02 (at SESOI) | .999 | .983 |
| 0.05 (strong) | 1.0 | 1.0 |

At the SESOI the design has 99.9% power (98% after Holm). Below the SESOI (0.01) power is 41–78% — which
is the *intended* behavior: an effect smaller than the minimum meaningful one should not be reliably
detected, so a below-SESOI gain is reported as "not second-order improvement" rather than over-claimed.

## 2. Distinguishing from compute-only / memory-only gain

The central threat is that a SELF_MOD "gain" is really extra compute or accumulated memory. Two explicit
contrasts are preregistered and simulated:

- **Compute-only confound:** if SELF_MOD and COMPUTE_MATCHED both gain the same 0.02 over FROZEN (the
  gain is pure compute), the contrast SELF_MOD − COMPUTE_MATCHED has true difference 0 and is declared
  significant only at the type-I rate (0.05). The design therefore does **not** credit a compute-only
  gain as second-order.
- **Memory-only confound:** if MEMORY_ONLY (inherits structures, not the procedure) reproduces the gain,
  the SELF_MOD − MEMORY_ONLY contrast is null and second-order is rejected.

A second-order success requires SELF_MOD to beat FROZEN **and** RANDOM_EDIT **and** SHUFFLED_EDIT
**and** COMPUTE_MATCHED **and** MEMORY_ONLY, each at equal compute, with the primary contrast fixed in
advance (not selected after seeing results).

## 3. Selection after the fact is prohibited

The primary contrast (SELF_MOD vs FROZEN) is fixed in the preregistration. The control contrasts are a
pre-specified family. No arm may be promoted to primary or dropped after observing results; every arm
and every negative is reported.

## 4. Gains that do / do not persist

- A gain that **disappears on held-out tasks** is a development overfit and is reported as such (the
  internal-adoption step uses only development data; the external gate uses only held-out data).
- A gain that **persists across independent task families** is required for the transfer claim and is
  tested in the transfer protocol's cross-domain matrix.

## 5. Verdict

**30 seeds is adequate** for the second-order primary (99.9% power at SESOI 0.02; 98% after Holm), and
the control matrix cleanly separates self-chosen edits from random/shuffled/compute/memory/human
alternatives. The design is capable of *falsifying* second-order RSI: if self-modification adds nothing
over the frozen procedure plus matched controls, the test returns null.
