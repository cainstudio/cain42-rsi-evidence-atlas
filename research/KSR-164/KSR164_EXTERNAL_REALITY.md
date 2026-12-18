# KSR-164 — The external reality test

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 0. A discrepancy, stated first

This directive cites KSR-163 results ("G0 0.2778", "G5 recursive 0.3083", an
"expression-tree improver that collapsed to a constant"). **Those results are not in this
repository.** The KSR-163 committed here (`f0cd964`) is a self-representational
meta-learning selector whose result was "flat always wins". Either the cited numbers come
from a different, unpushed session, or from a different repository. I did not reproduce
them, and I will not claim them. This report is based only on what is actually in the repo.

## 1. What was built and executed

`ksr164_external_harness.py` + `ksr164_external_pilot.py` load a **real, independently
authored repository** (`psf/requests`), run its test suite in an isolated workspace, inject
a real bug, detect it, and fix it — recording compute and content hashes.

Pilot result (real code, `tests/test_help.py`):

| step | outcome |
|---|---|
| baseline | 3 passed |
| bug injected (`system_ssl` version blanked) | detected — `test_system_ssl` FAILED (`assert '' != ''`) |
| fix applied (reference patch) | 3 passed, content hash restored |

The harness works end-to-end on real software. This is the infrastructure for external
evaluation; it is not, by itself, a CAIN result.

## 2. The honest answer to "can CAIN solve real software problems?"

**No — not with the current implementation.**

CAIN's solver, across every KSR-151..164 experiment, is a **symbolic program-induction
search over a fixed 15-operation library on small integer sequences**. It cannot read,
generate, or edit real Python source. It has no code-writing capability. The external
harness demonstrates that a *code-capable* system could be evaluated here, but the current
CAIN is not that system.

This is the single most important finding of the external reality test: **the improvement
mechanisms that have been studied are bound to the synthetic op-search world, and do not
transfer to real software engineering** — not because transfer is hard, but because the
underlying solver cannot even express a real software change.

## 3. External benchmark feasibility

| benchmark | feasible here? |
|---|---|
| SWE-bench (full) | no — requires Docker images, ~2000 instances, large compute |
| small real repos with runnable tests | yes — demonstrated on `psf/requests` |
| algorithmic/optimization tasks with verifiers | yes, but need an executable verifier |

## 4. Answers to the directive's final questions

1. Solve real software problems? **No** (solver is a symbolic toy).
2. Solve without the strategy supplied? **No** (strategy is hardcoded in the toy).
3. Generalize across unfamiliar repositories? **Untested** (cannot solve even one).
4. Does KSR-163's recursive advantage survive external evaluation? **N/A** — the cited
   numbers are not in this repo; the actual KSR-163 showed "flat always wins".
5. Discover new reusable mechanisms? No (KSR-164 open-ended search found nothing better
   than flat).
6. Improver measurably better? No.
7. Second-order improvement? No.
8. Successive-generation advantage? No (recursive == one-shot, KSR-155).
9. Beat compute-matched one-shot? No (+0.0000).
10. Narrow/unproven? Everything beyond bounded first-order solver improvement.
11. Strongest reproducible finding? The external harness detects real regressions on real
    code; CAIN's own improvement claims remain bounded to the synthetic world.

## 5. The fundamental gap, made explicit

The ambitious directives describe CAIN-42 as an LLM-driven agent. The executable research
in this repository is a set of deterministic symbolic-search programs over toy op
libraries. **There is a large gap between the described system and the implemented
system.** The external reality test makes this gap visible: the harness is ready for a
code-capable CAIN, and the current CAIN is not one. Until CAIN has a real
code-generation/editing capability, every external-software claim is out of scope by
construction — not by experimental failure.

## 6. Reproduction

```bash
cd research/KSR-164
python3 ksr164_external_harness.py      # clone + run a real repo's tests
python3 ksr164_external_pilot.py        # break -> detect -> fix on psf/requests
```
