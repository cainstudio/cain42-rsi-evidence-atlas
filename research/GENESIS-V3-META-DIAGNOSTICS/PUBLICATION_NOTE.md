# Genesis V3 meta-improvement diagnostics: publication note (18 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED**

External verification so far: **Amanda** (signed, paid offline review; a review, not a re-run) · **Darla Brown** (signed, self-declared independent reproduction of the frozen KSR-81R engine, 14 of 14 main checks). Neither covered this study; it is an **internal study** by CAIN team agent sessions. **Independent scientific replication of RSI: not obtained.**

Published 18 Dec 2026 with the project owner's approval. These files are from `genesis-v3` (17 Dec 2026) and were left out of the earlier Genesis V3 publication in `CAIN-42-PROJECT-GENESIS-INFINITY/project-genesis-v3-2026-12-17/genesis-v3/exp1_swap/`; the shared headers (`core.h`, `domains.h`, `meta.h`, `sealed.h`) are copied with them so the folder builds alone. They are **exploratory diagnostics with small n, not preregistered**.

## Results (all re-run on 18 Dec 2026: outputs identical to the stored files, except the elapsed-time line)
| Test | Command | Finding |
|---|---|---|
| Headroom | `./headroom 32 1500 60` | A better improver exists: on dev, HAND +19.2 pp > I0 +10.9 > weak P0 0. One local hill-climb from I0 lost 4.1 pp on dev and gained 2.7 on protected. |
| Meta-climb (paired, common random numbers) | `./meta_climb 6 12 40 1000 30` | Meta-successor − parent on protected domains: **−0.14** [−1.80, +1.01], n=6. Simply giving the parent 2× budget: **+1.23** [+0.76, +1.78]. Meta-search did not beat extra compute. |
| Coordinated (population) meta-improver | `./coordinated 3 6 20 500 8 3` | Coordinated − parent: **−1.52** [−2.80, +0.05]; random coordinated − parent +1.45; n=3. No gain. |

Build: `g++ -O3 -std=c++17 -o NAME NAME.cpp`.

`INF1_LINEAGE_CORRECTION.md` corrects the description of the GENESIS-INF-1 lineage (G1/G2 priors are learned, not null) and states that the causal result is unchanged: INF-1's learned prior is content-inert (shuffled prior = learned prior). **Edit on publication:** its two status lines printed a bare zero replication counter; they now read "Independent scientific replication of RSI: not obtained". Nothing else was changed.
