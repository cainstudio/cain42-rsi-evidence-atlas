# KSR-146 — improvement bottleneck analysis

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## The ten bottleneck hypotheses (from the mandate), with the SELFMOD-1 evidence bearing on each

| # | hypothesis | SELFMOD-1 evidence | status |
|---|---|---|---|
| 1 | invention bottleneck | improver exhausted edits by G3 (rejected) | **consistent** |
| 2 | diagnosis quality insufficient | accept margin 1 task; single dev seed | **consistent** |
| 3 | proposal generation too constrained | 2 edit types accepted; shallow grammar | **consistent** |
| 4 | evaluation rejects useful changes | G3 rejected at parent=child=6 | plausible |
| 5 | successful changes fail to transfer | dev 2→6 but held-out null | **consistent** |
| 6 | inherited improvements → diminishing returns | 5→6 smaller than 2→5 | **consistent** |
| 7 | repeated rediscovery of existing primitives | not observable in recorded meta | NOT TESTED |
| 8 | architecture limits improvement | single-strategy language; 2-coordinate edits | plausible |
| 9 | meta cost swamps gain | M=31M for +0.025 | **consistent** |
| 10 | seed/variance under-power | 20 seeds insufficient for 2.5pt effect | **consistent** |

## Diagnosis (evidence-based, not asserted)

The dominant, jointly-consistent story is **#1 + #3 + #9**: a shallow edit grammar that the improver
exhausts within three generations, at a meta cost far exceeding any gain, so the dev improvement never
reaches held-out significance. Hypotheses #7, #8 are unobservable in the current records and need new
instrumentation (a discovery provenance log) to test.

## What this implies for Phase 4

New mechanisms must target the *identified* bottlenecks (deeper/novelty-aware proposals, better diagnosis,
cost-aware acceptance, transfer-aware evaluation) — not just "more edits". Each proposed mechanism in
`KSR146_META_IMPROVEMENT_RESEARCH.md` is tied to a specific bottleneck hypothesis.
