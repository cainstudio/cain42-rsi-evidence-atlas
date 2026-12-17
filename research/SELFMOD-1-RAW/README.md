# SELFMOD-1: raw held-out rows (published 17 Dec 2026)

The raw output of the SELFMOD-1 run, published with the project owner's approval so that anyone can rerun its scoring.

| file | what | SHA-256 |
|---|---|---|
| `heldout.jsonl` | 2,880 rows = 20 seeds × 8 arms × 18 held-out tasks. Fields: arm, seed, task, solved, status, ops, cpu_s, wall_s, program_sha256 | `919047dc462ae5d73f7418e094065fe37a64903ade1984aa9934bbf12ab3f973` |
| `arms_meta.json` | per-arm metadata, including the SELF_MOD edit chain and accept/reject records (Outcome B) | `23299d10f4691c2b8281d9a701a089101d74444e87bca860b06b8b5a4980c84b` |
| `seeds.txt` | the 20 seeds, copied byte for byte from [Genesis ∞ `selfmod/seeds.txt` at 7e6d7ee](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/blob/7e6d7ee/selfmod/seeds.txt) | see `SHA256SUMS.txt` |

These files were written by the run on 17 Dec 2026 at 19:41 UTC. They are published unchanged. The KSR-146 baseline reconstruction cites the same two hashes.

## Rerun the scoring (no CAIN code needed)

```bash
cd research
python3 -I KSR-146/KSR146_CLEAN_ROOM_VERIFIER/verify.py SELFMOD-1-RAW/heldout.jsonl SELFMOD-1-RAW/arms_meta.json SELFMOD-1-RAW/seeds.txt
```

Expected (rerun 17 Dec 2026): `SELF_MOD-FROZEN est=+0.0250 lower95=-0.0694`, corrected Outcome B `2->5->6->6 => PARTIAL`, final line `PASS`. Section 4 of that script (R7 "+0.2 margin OK") is superseded by KSR-147; see `KSR-146/PUBLICATION_NOTE.md`.

The frozen scorers are in [Genesis ∞ `selfmod/` at 7e6d7ee](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7ee/selfmod): `scorer.py` (A) and `scorer_b/` (B, written from the preregistration only).

## Limits
- **Result: SELFMOD-1 NOT ESTABLISHED.** Self-modification did not beat any control at a significant level, and the human-designed arm (HAND) scored higher.
- `solved` is the runner's own verdict. The **protected fresh-input re-check** (re-evaluating each solved program on fresh inputs under a secret seed) has **not been run**.
- The task names come from the SELFMOD-1 held-out set. That set has been declared used, so it must not be reused as untouched held-out data.
- This is an internal study. Independent scientific replication of RSI has not been obtained. External verification of other parts of CAIN-42: Darla Brown (signed reproduction of the frozen KSR-81R engine, 14 of 14) and Amanda (signed, paid offline review).

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED
