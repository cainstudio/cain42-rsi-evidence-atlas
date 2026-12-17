# Generations and lineage

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Running generations is not the same as improving across generations.** Every multi-generation study is listed here with what each step actually showed.

| Study | Generations | Each step better than its parent? | Better at improving? | Source |
|---|---|---|---|---|
| GENESIS-INF-1 | G0 → G1 → G2 (learned prior) | G1 v G0 solve +0.064, not reliable; G2 = G1 | no (M2 x1.38 < 1.5; shuffled prior equal) | [card](EXPERIMENTS/GENESIS-INF-1.md) |
| IMPROVER-1 | I0 → A8 (8 self-upgrades) | yes for improving solvers | not for making improvers (P1) | [card](EXPERIMENTS/IMPROVER-1.md) |
| V12 | 5 versions teaching the next | +1.06 over improving once, then flat after G3 | no; direct search wins | [card](EXPERIMENTS/V12.md) |
| CIE-1 | inheritance over generations | yes, +12.9 (still rising after G2) | no (T9 +0.28 < 1) | [card](EXPERIMENTS/CIE-1.md) |
| RSI-HO-16 | Gen-1 → Gen-2 catalog | yes on calibrated tasks | no (random construction equal) | [card](EXPERIMENTS/RSI-HO16-GENERATIONS.md) |
| KSR-113–124 | six generations of editors | — | **worse** editors than the original | [card](EXPERIMENTS/REPO_cain43-ksr113-124.md) |
| RSI-SO-4F | successor improvers | advantage from generation 1 | within-run gain ≈ 0 | [card](EXPERIMENTS/RSI-SO-4F__cain-42-meta-evolution-2026-12-12_.md) |
| PROOFOPT-1 | five practice generations | no; blind search better | no | [card](EXPERIMENTS/PROOFOPT-1.md) |

The machine-readable lineage of the Genesis ∞ line (generation ids = sha256 of the record, parent links, gates, both axes kept separate) is in [GENERATIONS/](GENERATIONS/).
