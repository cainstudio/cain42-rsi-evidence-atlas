# GENESIS-INF-1 — CORRECTED LINEAGE AUDIT (17 Dec 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent scientific replication of RSI: not obtained**

## 1. The correction (confirmed)

The authoritative results lineage `project-genesis-recursive-improver-20261217/inf1/results/lineage.json`
contains **learned, non-null priors**:

| Gen | prior | prior_sha256 | learn_ops | learn_seeds | inventions |
|---|---|---|---|---|---|
| G0 | `null` (baseline) | `null` | 3,137,840 | 610001–610005 | 24 |
| G1 | `{depth2:20, scan:hysteresis:16, win:sum:10, …}` | `d2efc6a4…` | 2,496,367 | 620001–620005 | 24 |
| G2 | `{depth2:39, scan:hysteresis:32, win:sum:20, …}` (accumulated) | `8b2a1eab…` | — | — | — |

The prior field is **null only for G0** (correct: G0 is the un-improved baseline). The earlier
"prior=None" interpretation conflated the **ledger copy** (`repo/ledger/lineage.json`, schema
`genesis-inf.lineage.v1`) — which shows a *different* G0 (the RSI-SO-2 hand-family G0) and no prior
field — with the actual results lineage. This is a factual correction, not a change to any result.

## 2. This correction does NOT change the causal result

The improver swap test (`improver-swap-test-20261217/`) already used the **actual G1 prior**
(`prior_sha256 = d2efc6a4…`, hash-verified against the preregistration) as its I1 arm, and scored it
with the frozen stdlib-only `swap_score.py` on 20 seeds × 11 held-out tasks:

| Rule | Requirement | Measured | Verdict |
|---|---|---|---|
| D1 | I1 − I0 ≥ 1/11, CI-low > 0 | +0.0864, CI [0.000, 0.259] | **FAIL** |
| D2 | I1 − SHUFFLE > 0 (content matters) | 0.0000 | **FAIL** |
| D3 | I1 − COMPUTE ≥ 1/11 | +0.0864 | **FAIL** |
| E | log2 ops I1 − I0 < 0 | −0.54 (p=0.031) | PASS (reordering) |

The entire I1−I0 reach difference is a single task (`inf_h12_latch_longest`), and **SHUFFLE ≡ I1 on
every cell**. So the learned prior's *content* is causally inert; it is a search-reordering effect.

## 3. Answers to the directive's final questions

1. **Do learned priors causally improve subsequent generations on independent held-out tasks?** — **No.**
   The priors exist and were learned, but the causal test (D1/D2/D3) fails: the prior does not extend
   reach beyond the preregistered threshold, and a permuted prior is indistinguishable (D2 = 0.0).
2. **Does the improvement mechanism itself become better?** — **No.** The learning *rule* is fixed
   (accumulate feature counts); only the *state* changes. The state's content is shown to be irrelevant
   (D2 = 0.0), and there is no tested mechanism by which the learning rule improves itself.

**Verdict:** INF-1 establishes **first-order** task-solving (with a budget-limited reach) and a
content-independent search-efficiency gain (E). It establishes **neither** improved learning machinery
**nor** second-order / recursive self-improvement. The correction changes the factual description of the
lineage, not the scientific conclusion.

*Footer:* `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent scientific replication of RSI: not obtained`
