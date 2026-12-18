"""KSR-143R phase 2: reproduce the strongest bounded-RSI positive and run a missing control.

Experiment A — KSR-20 reproduction. The frozen KSR-20 engine (cain/ksr20, unchanged) is run on two
fresh salts (48 worlds each, genome shared,4,2), then its independent evaluator. Rows -> analysis.

Experiment B — KSR-81R missing control. The frozen KSR-81R engine (cain/ksr81r, unchanged) on 40
fresh seeds (2000..2039) with four arms:
  FULL_RECURSIVE_META   (base budget 260)
  FROZEN_META           (base budget 260)      -- KSR-81R's own first-order baseline
  FROZEN_META_2X        (FROZEN_META, base budget 520, library kept) -- the equal-compute control
  HUMAN_DESIGNED_META   (base budget 260)
KSR-81R's published "compute-matched" arms reset the library every generation; FROZEN_META_2X does not.

Resumable: each unit is written atomically and skipped on restart. A load guard pauses work while
load per core exceeds 1.6.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
PRIV = Path("/root/.cain-ksr143r")
SEEDS_B = list(range(2000, 2040))
ARMS_B = {"FULL_RECURSIVE_META": ("FULL_RECURSIVE_META", 1), "FROZEN_META": ("FROZEN_META", 1),
          "FROZEN_META_2X": ("FROZEN_META", 2), "HUMAN_DESIGNED_META": ("HUMAN_DESIGNED_META", 1)}


def load_guard(max_per_core: float = 1.6) -> None:
    cores = os.cpu_count() or 1
    while os.getloadavg()[0] / cores > max_per_core:
        time.sleep(30)


def atomic(path: Path, obj) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, sort_keys=True, default=list))
    tmp.replace(path)


def exp_a(procs: int) -> None:
    out = PRIV / "expA"
    out.mkdir(parents=True, exist_ok=True)
    for label in ("a", "b"):
        rows = out / f"ROWS_{label}.json"
        if not rows.exists():
            load_guard()
            salt = (PRIV / f"salt_A_{label}.txt").read_text().strip()
            tmp = out / f"ROWS_{label}.partial.json"
            subprocess.run([sys.executable, "-m", "cain.ksr20.run", "--salt", salt, "--worlds", "48",
                            "--procs", str(procs), "--llm-genome", "shared,4,2", "--out", str(tmp)],
                           cwd=ROOT, check=True)
            tmp.replace(rows)
        ev = out / f"EVAL_{label}.json"
        if not ev.exists():
            subprocess.run([sys.executable, "-m", "cain.ksr20.evaluate", str(rows), str(ev)], cwd=ROOT, check=True)
        print(f"expA {label} done", flush=True)


def _b_unit(seed: int) -> dict:
    from cain.ksr81r import engine as E
    res = {"seed": seed, "arms": {}}
    for name, (arm, mult) in ARMS_B.items():
        load_guard()
        r = E.run_arm_for_seed(seed, arm, base_budget=E.BASE_EVAL_BUDGET * mult)
        res["arms"][name] = {"summary": r["summary"], "wall_s": r["wall_s"], "engine_arm": arm,
                             "budget_multiplier": mult}
    return res


def exp_b(worker: int, workers: int) -> None:
    out = PRIV / "expB"
    out.mkdir(parents=True, exist_ok=True)
    for i, seed in enumerate(SEEDS_B):
        if i % workers != worker:
            continue
        f = out / f"seed_{seed}.json"
        if f.exists():
            continue
        atomic(f, _b_unit(seed))
        print(f"expB seed {seed} done", flush=True)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("exp", choices=["A", "B"])
    ap.add_argument("--procs", type=int, default=2)
    ap.add_argument("--worker", type=int, default=0)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    exp_a(a.procs) if a.exp == "A" else exp_b(a.worker, a.workers)
