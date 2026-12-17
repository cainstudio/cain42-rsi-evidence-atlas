# KSR-146 — Phase 1: KSR-145 baseline reconstruction

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Status tags: VERIFIED / REPRODUCED / PARTIAL / FAILED / BLOCKED / HUMAN APPROVAL REQUIRED / NOT TESTED.

Purpose (from mandate Phase 1): inspect all 12 KSR-145 deliverables, verify
`KSR145_SHA256SUMS.txt`, reproduce SELFMOD-1 from raw data, inspect the scorer metadata-key defect,
determine why Outcome B became null, reconcile raw observations/original scoring/corrected
scoring/reported aggregates, reproduce the R6 coverage failures, inspect arm resource-accounting
records, and establish an immutable KSR-146 baseline inventory.

Integrity and scientific validity are treated as **separate** requirements throughout.

## 1. Artifact inventory inspected

| artifact | source | status |
|---|---|---|
| KSR-145 package (12 .md + 3 data) | `cain-work/ksr145-20261217/` | read in full |
| KSR-144 package (24 files) | `cain-work/ksr144-20261217/` | read in full |
| SELFMOD-1 raw rows | `cain-work/selfmod-run-20261217/results/heldout.jsonl` (2 880 rows) | present |
| SELFMOD-1 arm meta | `cain-work/selfmod-run-20261217/results/arms_meta.json` | present |
| SELFMOD-1 independent scorer | `cain-work/genesis-infinity-review-20261217/repo/selfmod/scorer.py` | inspected |
| R6 methods calibration | `cain-work/ksr145-20261217/r6_methods.py` + `r6_results.json` | inspected + re-run |

## 2. Integrity verification — result and one disclosure

`sha256sum -c KSR145_SHA256SUMS.txt` (from inside the KSR-145 directory):

- **13 of 14 files verified OK** (all 12 deliverables, `ksr144_baseline.sha256`, `r6_methods.py`,
  `selmod1_score.json`).
- **`r6_results.json`: FAILED** after this session re-ran `r6_methods.py` in place, which regenerated
  that file with a different hash.

### 2.1 Disclosure of a session-made change

This KSR-146 session executed `python3 -I r6_methods.py` inside `cain-work/ksr145-20261217/`, and the
script's `__main__` block writes `r6_results.json` back to disk. Three consecutive runs produced three
different hashes:

| run | `r6_results.json` SHA-256 |
|---|---|
| recorded in `KSR145_SHA256SUMS.txt` | `86df48c63e2ea79…` |
| KSR-146 run #1 | `ea7b360456306d9e…` |
| KSR-146 run #2 | `0f30ca757da658d4…` |

The recorded artifact was overwritten and is **not recoverable** (no git tracking, no backup bundle for
the KSR-145 directory). This is a genuine integrity event, disclosed here rather than concealed. The
consequence is limited: the *conclusions* of `r6_methods.py` (see §5) are Monte-Carlo robust and survive
all three runs; only the exact JSON artifact is not bit-stable.

### 2.2 Root cause: the "fixed seed" scripts are not actually bit-reproducible

`r6_methods.py` seeds `rng = np.random.default_rng(SEED)` but its DGP generation calls
`scipy.stats.beta.rvs(...)` and `scipy.stats.binom.rvs(...)` **without a `random_state` argument**, so
those draws come from the *unseeded legacy global* NumPy RNG, not from `rng`. The same defect exists in
`KSR-144/simulations.py` (lines 68–69). Demonstrated in-session:

```
np.random.default_rng(20261217)      # does NOT seed the legacy global state
stats.beta.rvs(1,1,size=3)           # differs on every process
```

**Consequence for the claim "reproducible (fixed seeds)":** the *code* is deterministic in intent but not
in fact. The coverage/false-acceptance numbers reported are Monte-Carlo estimates that fluctuate across
runs by roughly the binomial simulation noise (≈ ±0.02–0.03 at 500 trials). The conclusions in
`KSR145_R6_METHODS_CALIBRATION.md` and `KSR144_SYNTHETIC_SIMULATION_REPORT.md` are therefore **robust but
not bit-reproducible as published**. This is a real correction to the reproducibility ledger and is
carried forward as a hard requirement for the KSR-146 R7 engine (Phase 2): every draw must pass through a
seeded `Generator`/`random_state`.

## 3. SELFMOD-1 — reproduction from raw rows

Raw data: 2 880 rows = 8 arms × 20 seeds × 18 tasks. **0 duplicate cells, 0 missing `solved`** — VERIFIED
(independent stdlib check, `reproduce_selmod1.py`).

Per-arm aggregates re-derived from raw rows (match `selmod1_score.json` exactly):

| arm | solve | cap rate | total ops |
|---|---:|---:|---:|
| FROZEN | 0.1417 | 0.8583 | 20 413 972 |
| SELF_MOD | **0.1667** | 0.8333 | 18 683 070 |
| EXTRA_SEARCH | 0.1444 | 0.8556 | 46 972 483 |
| RANDOM_EDIT | 0.1417 | 0.8583 | 20 413 972 |
| MEMORY_ONLY | 0.1417 | 0.8583 | 20 413 972 |
| HAND (human) | **0.2000** | 0.8000 | 18 330 703 |
| BEST_STATIC | 0.1111 | 0.0000 | 3 700 305 |
| SHUFFLED | 0.1417 | 0.8583 | 19 509 664 |

**VERIFIED.** The +0.025 SELF_MOD−FROZEN point difference equals exactly 9 cells of 360.

## 4. SELFMOD-1 — Outcome A and the bootstrap-sensitivity finding

Running the *exact* published scorer (`scorer.py`, seed 20261217) reproduces the KSR-145 numbers
bit-for-bit:

| contrast | estimate | lower95 | p(≤0) | source |
|---|---:|---:|---:|---|
| SELF_MOD−FROZEN | +0.0250 | −0.0694 | 0.441 | scorer.py (exact) |
| SELF_MOD−EXTRA_SEARCH | +0.0222 | −0.0750 | 0.453 | scorer.py |
| SELF_MOD−RANDOM_EDIT | +0.0250 | −0.0694 | 0.441 | scorer.py |
| SELF_MOD−SHUFFLED | +0.0250 | −0.0694 | 0.441 | scorer.py |
| SELF_MOD−MEMORY_ONLY | +0.0250 | −0.0694 | 0.441 | scorer.py |

**REPRODUCED.** The KSR-145 conclusion (NOT ESTABLISHED) is correct.

However, the two-way bootstrap is **highly sensitive to the resampling scheme**. `scorer.py` resamples
seeds and tasks *independently* (two nested `choice` loops). An independent re-derivation using the
equally-standard *joint cell* resampling (`reproduce_selmod1.py`, same seed, 10 000 resamples) yields:

| contrast | estimate | lower95 | p(≤0) |
|---|---:|---:|---:|
| SELF_MOD−FROZEN | +0.0250 | **+0.0000** | **0.0618** |

Both are "not significant" and both keep the null conclusion, but the p-value moves by a factor of ~7
(0.44 → 0.06) purely from the bootstrap resampling choice. This is a real fragility in the primary
inference and is escalated to Phase 3 (`KSR146_SCORER_CORRECTION_AUDIT.md`) for explicit treatment: the
point estimate is stable, but the CI lower bound is not robust to resampling scheme. It does **not**
change the verdict (SELFMOD-1 remains NOT ESTABLISHED under every scheme), but it must be acknowledged
rather than papered over.

## 5. R6 — coverage failure reproduction

Re-running `r6_methods.py` reproduces the R6 failure in every run (representative run):

```
M0_iid_CP    min_coverage = 0.730   (want ≥ 0.95)
M1_deff_CP   min_coverage = 0.770
M2_cluster_boot min_coverage = 0.170
M3_cluster_t    min_coverage = 0.170
M4_beta_binom_EB min_coverage = 0.170
gate-pass at mu=0.01: M0=0.034 M1=0.030 M2=0.082 M3=0.164 M4=0.156
```

**REPRODUCED (robust).** No tested estimator reaches the preregistered 0.95 coverage; the deff-adjusted
Clopper–Pearson (M1) improves on i.i.d. CP but does not fix it. This confirms the KSR-145 finding that
R6 is disproven as proposed, and that the R7 redesign is necessary. The exact point values drift
±0.02–0.03 across runs (§2.2), which does not affect the conclusion.

## 7. Outcome B null — root cause confirmed

`scorer.py` reads `meta.arms.SELF_MOD.meta.records` (line: `sm_meta = meta.get("arms", {}).get("SELF_MOD",
{}).get("meta", {})`), but the runner writes `meta.arms.SELF_MOD.records` (no `.meta` level). Hence
`outcome_B_machinery = null`. The data is intact and the curve is recovered directly from
`arms.SELF_MOD.records`:

- generational dev invention curve (parent→child): **2 → 5 → 6 → 6** (accepted, accepted, rejected).
- accepted edits: `set_head_emits` (G1), `set_order_key` (G2); one edit rejected at G3.
- self-mod meta cost M = **30 980 834** ops.

**VERIFIED.** Confirmed as a scorer path defect, trivially repairable, with the underlying data present.
This is escalated to `KSR146_SCORER_CORRECTION_AUDIT.md` for the corrected re-score (Phase 3).

## 8. Arm resource-accounting records (raw)

Per-arm total search ops and meta ops from the run (search from `heldout.jsonl`, meta from
`arms_meta.json`):

| arm | search ops | meta ops | total | role |
|---|---:|---:|---:|---|
| FROZEN | 20 413 972 | 0 | 20.4M | baseline |
| SELF_MOD | 18 683 070 | 30 980 834 | 49.7M | test object |
| RANDOM_EDIT | 20 413 972 | (charged, not shown in total) | 20.4M+meta | control |
| EXTRA_SEARCH | 46 972 483 | 0 | 47.0M | compute-matched |
| MEMORY_ONLY | 20 413 972 | 0 | 20.4M | memory control |
| HAND | 18 330 703 | 0 | 18.3M | human control |
| BEST_STATIC | 3 700 305 | 0 | 3.7M | static control |
| SHUFFLED | 19 509 664 | 0 | 19.5M | causal-novelty control |

**VERIFIED** against `KSR145_CONTROL_ARM_AUDIT.md`: the two parity gaps identified there (RANDOM_EDIT /
SHUFFLED meta cost not folded into a single reported total; BEST_STATIC not compute-matched) are real and
remain open. Escalated to Phase 5 (`KSR146_RESOURCE_PARITY_AUDIT.md`).

## 9. Immutable KSR-146 baseline inventory

The following are treated as frozen inputs to KSR-146. Their SHA-256 values are recorded in
`KSR146_SHA256SUMS.txt` (produced in Phase 9). KSR-146 must not modify any KSR-144/145 source artifact;
the one overwrite in §2.1 is disclosed here and recorded as an exception in the evidence manifest.

- KSR-145 deliverables (12 .md) — verified OK (§2).
- `ksr144_baseline.sha256` — verified OK.
- `selmod1_score.json` — verified OK.
- `r6_methods.py` — verified OK.
- SELFMOD-1 raw rows `heldout.jsonl` + `arms_meta.json` — hash recorded in Phase 9.
- SELFMOD-1 `scorer.py`, `seeds.txt` — hash recorded in Phase 9.

## 10. What this baseline establishes

1. KSR-145's **conclusions** are reproduced: SELFMOD-1 = NOT ESTABLISHED; R6 disproven; Outcome-B null
   explained by a scorer path bug with intact underlying data; two control-arm parity gaps open.
2. KSR-145's **bit-reproducibility claim** is overstated for two simulation artifacts
   (`r6_results.json`, `simulations_summary.json`) because of unseeded `scipy.stats.rvs` draws. The
   numbers are Monte-Carlo robust; the hashes are not stable. This is a correctness-of-ledger issue, not
   a correctness-of-science issue, and it must not be repeated in KSR-146.
3. The **primary SELFMOD-1 inference** has a bootstrap-scheme sensitivity that was not previously
   documented (p 0.44 vs 0.06). The verdict is unchanged; the fragility is real.

KSR-146 proceeds on this reconstructed baseline, carrying these three findings forward as its first
corrections to the research system.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
