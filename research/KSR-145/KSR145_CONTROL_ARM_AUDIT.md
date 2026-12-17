# KSR-145 — control-arm audit

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Verifies that KSR-144's arms have genuinely comparable resources, using the SELFMOD-1 run as the concrete
realization (its arm set mirrors KSR-144's control family).

## 1. Resource accounting per arm (SELFMOD-1, from raw rows)

| arm | held-out search ops | meta ops | total | role |
|---|---:|---:|---:|---|
| FROZEN | 20 413 972 | 0 | 20.4M | baseline |
| SELF_MOD | 18 683 070 | 30 980 834 | **49.7M** | test object |
| RANDOM_EDIT | 20 413 972 | (charged in M, not shown) | 20.4M + meta | control |
| EXTRA_SEARCH | 46 972 483 | 0 | 47.0M | compute-matched |
| MEMORY_ONLY | 20 413 972 | 0 | 20.4M | memory control |
| HAND | 18 330 703 | 0 | 18.3M | human control |
| BEST_STATIC | 3 700 305 | 0 | 3.7M | static control |
| SHUFFLED | 19 509 664 | 0 | 19.5M | causal-novelty control |

## 2. Findings

1. **Compute-matched arm is approximately matched.** EXTRA_SEARCH's budget = B + M/(N·T) with
   M = 30 980 834; its realized 47.0M total ≈ SELF_MOD's 49.7M total (search + meta). The 2.7M residual
   difference is because SELF_MOD solved more cells and stopped earlier (fewer search ops), i.e. the
   residual *favors the control*. **FAIR.**
2. **RANDOM_EDIT / SHUFFLED meta cost is not separately reported in the row-level total.** The RANDOM_EDIT
   arm's meta ops are computed in `build_arms` but the scorer only shows its held-out search (20.4M). For
   KSR-144 this must be corrected: **report every arm's meta + search total in one number.**
3. **BEST_STATIC is not compute-matched** (3.7M, cap_rate 0.0 — it exhausts quickly and stops). It is a
   "fast but weak" control; its low total ops are not a hidden advantage (it *under*performs at 0.1111),
   but it is not a like-for-like compute match. KSR-144 should either match its budget or relabel it a
   "cheap static" control, not a compute-equivalent one.
4. **Human intervention is bounded and disclosed** (HAND and the strategy language are human-written;
   HAND is 0.2, the highest arm — reported, never scored as autonomous).
5. **No arm runs extra cells** (identical 8×20×18 grid). **VERIFIED.**

## 3. KSR-144 arm-parity requirements (to be written into the preregistration)

- Report **search + meta + calibration + proposal** ops as one total per arm.
- Give EXTRA_SEARCH (and COMPUTE_MATCHED) the SELF_MOD arm's *total* meta cost as extra budget.
- Give RANDOM_EDIT / SHUFFLED_EDIT the *same* meta budget as SELF_MOD, not a smaller one.
- Either budget-match BEST_STATIC or label it a non-compute-equivalent diagnostic.
- Equalize: total compute, tool/search operations, evaluation opportunities, memory access, development
  budget, number of attempted modifications, and human intervention — each explicitly audited.

## 4. Verdict

Control-arm parity is **largely present but not complete**: the compute-matched arm is fair, but the
meta-cost reporting (finding 2) and the BEST_STATIC budget (finding 3) must be fixed before any KSR-144
superiority claim. **PARTIAL.**
