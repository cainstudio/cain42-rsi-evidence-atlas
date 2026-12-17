# ITI-1 — completion and validation (Blocker B)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Status: INCOMPLETE (and it must remain so until authorized)

ITI-1 is an **internal study** with a **DRAFT preregistration that is not frozen**. It has **no result**.
The sealed held-out set (25 tasks, 6 families, hash `fcdca26a…`, plus the protected re-check secret whose
commitment is `ab5dfce0…`) **must remain inaccessible**. An incomplete experiment must remain incomplete;
no completion is manufactured here.

## 2. What exists and what it shows

- `PLAN.md` (draft): 5 lineages × 4 transitions (G0→G4), 12 arms, 25 held-out tasks, budget 30 000
  ops/cell, two-way bootstrap over lineages×tasks (10 000 resamples, seed 20261218), SESOI 0.04, Holm
  over H1–H3.
- `dev/explore_B20k.jsonl`: 6 rows of an exploratory scan (development tasks only). Reported: G0 solves
  0.077, "direct first" 0.231, four other single edits change nothing. HAND was written after this scan
  (disclosed in the plan).
- `pilot_v1_oldcode_stopped/`: a stopped pilot under old code.
- `equivalence.py`, `explore.py`, `strategy.py`, `meta.py`, `run_iti1.py`: implementation present but the
  held-out evaluation has not run.

## 3. Why it is incomplete (root causes, not manufactured blockers)

1. **Sealed held-out set** is not accessible under the current authorization (procedural seal; the plan
   itself notes "all agents share root", so the seal is procedural, not cryptographic — a disclosed
   limitation).
2. **Lineage/evaluation seeds come from a future drand round**, not yet named, so the evaluation cannot
   be seeded.
3. **The preregistration is DRAFT**, not frozen; a held-out run before freezing would be a post-hoc
   design.
4. **The pilot is exploratory** (6 rows), far below any scorable result.

## 4. Implementation-defect review (code inspection only; no sealed access)

- The plan's arms table and the "never editable" list are internally consistent.
- Two scorers lock output hashes before either opens (dual-scoring agreement rule) — sound.
- The budget rule ("solved but ops > budget → unsolved") is stated and applied by both scorers.
- **Flag:** the plan records the equivalence check as "52 of 52 development cells identical"; this was
  not re-verified in this session and should be re-run before freeze (NOT TESTED here).
- **Flag:** development pool includes the 12 INF-1 tasks the owner session has seen results for
  (development only) — disclosed, but it is a mild information advantage to the author and should be
  declared in the final report.

## 5. Contamination / leakage risks

- Held-out import is `python3 -B` with `PYTHONDONTWRITEBYTECODE=1`; the module path is not committed.
  Sound, but again procedural (shared root).
- The protected re-check (b08152, 50 fresh inputs/task) is the substantive anti-leakage defense and is
  **not** part of this session.

## 6. What is permitted vs blocked

- **Permitted (done):** inspect the plan, pilot, and code; enumerate defects; confirm the held-out set is
  sealed and unaccessed.
- **Blocked:** freezing the plan, generating the drand seeds, running the 5 lineages, and any held-out
  evaluation — each requires separate authorization.

## 7. Verdict

**ITI-1 = BLOCKED / INCOMPLETE.** No result exists and none is inferred. The KSR-144/KSR-145 freeze
cannot count ITI-1 as resolved; it remains a genuine open dependency whose eventual result must be
incorporated before the KSR-144 preregistration is frozen.
