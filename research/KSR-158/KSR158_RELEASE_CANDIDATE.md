# KSR-158 — Public engine release candidate evaluation

**Status: EVALUATION (recommendation only). No release, no license change, no package
visibility change without explicit approval.**

## 1. Candidates evaluated

| candidate | origin | self-contained? | deps | IP risk | scientific value | reproducible? |
|---|---|---|---|---|---|---|
| `ksr153_invention_engine.py` | this project (KSR-153) | yes | stdlib only | low (synthetic, no CAIN internals) | high (demonstrates automated discovery) | yes (deterministic, seeded) |
| `ksr152_self_improvement.py` | this project (KSR-152) | yes | stdlib only | low | medium | yes |
| `cain42-fast-synthesis-engine` | existing repo | ? | ? | ? | ? | ? (not yet inspected) |
| `cain42-exact-statistics` | existing repo | ? | ? | ? | ? | ? (not yet inspected) |
| `cain42-improver-1-self-improvement-test` | existing repo | ? | ? | medium (real improver) | high | ? (not yet inspected) |

The three "?" rows require per-repo inspection before recommendation; they are listed for
completeness, not evaluated.

## 2. Recommendation

**Primary release candidate: `ksr153_invention_engine.py`** (bounded invention engine).

Rationale:
- **Low IP exposure**: it is a synthetic, self-contained toy that rediscovers a human-placed
  composite; it discloses no CAIN architecture, no real improver, no production logic.
- **Reproducible**: stdlib `random` only, frozen seed, deterministic (byte-identical JSON).
- **Scientific value**: a clean, inspectable demonstration of the "discover a reusable
  primitive, validate, and account for discovery cost" idea — with the honest caveat that
  the search space is human-specified.
- **No private services**: runs fully offline.

## 3. Required release components (before any publication)

1. `README` with purpose + non-goals + install/run commands + expected output.
2. `LICENSE` (recommend Apache-2.0 or MIT — **not applied**).
3. Frozen benchmark fixtures + baseline (the generator is self-contained).
4. Control arms (already in the script).
5. Test suite (`pytest`) asserting determinism and the key result direction.
6. SHA-256 manifest (already generated).
7. `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, release tag (semver).
8. Known-limitations section (single family, human-placed composite, exploratory).

## 4. Blockers / approvals required

- License choice + application (owner approval).
- Package publication (PyPI/container) is **irreversible visibility** → explicit approval.
- No public engine is released until the IP review (`IP_EXPOSURE_REVIEW.md`) clears it.

## 5. Status

**RECOMMENDED · NOT RELEASED.** PROOFLOOP Community, FALSEWORK, and proofloop-verify were
not re-evaluated here (no per-repo inspection performed this pass); they remain on the
release queue.
