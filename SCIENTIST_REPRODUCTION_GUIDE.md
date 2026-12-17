# Scientist reproduction guide

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Needs: Linux or macOS, `git`, `python3` (3.10+), `g++` (C++17). No network after cloning, no GPU, no CAIN code imported by the verifiers.

## 1. Check the atlas itself (seconds)

```
git clone https://github.com/cainstudio/cain42-rsi-evidence-atlas && cd cain42-rsi-evidence-atlas
python3 -I tools/check_atlas.py
```
Expected: `ATLAS CHECK PASS`. It confirms file hashes, recomputes every dashboard number from the registry, and confirms that each hand-audited claim has a card.

## 2. Reproduce the strongest result: IMPROVER-1 (about 15 minutes)

```
git clone https://github.com/cainstudio/cain42-improver-1-self-improvement-test && cd cain42-improver-1-self-improvement-test
git checkout e3a298f2c0ca1c85c83fdb3740bd4047d5261433
./verify.sh rerun 5001        # hashes, planned tests, rescoring, and lineage 5001 repeated from nothing
./verify.sh all               # rescore all 24 lineages (about 2 hours)
./tamper_test.sh
```
Expected: `PASS`. To challenge the result, run new lineages with seeds of your own choice (`lineage.cpp`; see its README). Then test whether S1/S2 survive and whether P1/P2 change.

## 3. Reproduce GENESIS-INF-1 (verification about 3 minutes; full re-run about 2 hours)

```
git clone https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY && cd CAIN-42-PROJECT-GENESIS-INFINITY
python3 -I verifier/inf1_verify.py . --json inf1.json
```
Expected verdicts: every gate NOT MET; integrity PASS. (Raw results are published by the Genesis ∞ maintainer; until then this step needs them.)

## 4. Check a contamination claim (RSI-SO-2)

```
./verify.sh      # in CAIN-42-PROJECT-GENESIS-INFINITY: clones the SO-2 package @0c8f275 and runs the standalone verifier and its 21 tamper tests
```
Expected: INTEGRITY PASS; SCIENCE FAIL only on the 3 twin tasks.

## Known failure conditions

Python below 3.10; missing g++; a different compiler may change floating-point output in rare cells (the IMPROVER-1 checks compare text exactly). Report any difference as an issue: a failed reproduction is a result.
