"""KSR-143R phase 2b (follow-up, preregistered after phase 2): phase 2's 2x control spent only 76% of
FULL's evaluation ops, failing the equal-compute gate. Here the frozen-improver control brackets FULL's
compute from above: FROZEN_META at 3x and 4x base budget (library kept), on 40 fresh seeds 3000..3039.
Frozen KSR-81R engine unchanged."""
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from cain.ksr143r.run import load_guard, atomic  # noqa: E402
PRIV = Path("/root/.cain-ksr143r/expB2"); SEEDS = list(range(3000, 3040))
ARMS = {"FULL_RECURSIVE_META": ("FULL_RECURSIVE_META", 1), "FROZEN_META_3X": ("FROZEN_META", 3),
        "FROZEN_META_4X": ("FROZEN_META", 4)}

def unit(seed):
    from cain.ksr81r import engine as E
    out = {"seed": seed, "arms": {}}
    for name, (arm, mult) in ARMS.items():
        load_guard()
        r = E.run_arm_for_seed(seed, arm, base_budget=E.BASE_EVAL_BUDGET * mult)
        out["arms"][name] = {"summary": r["summary"], "wall_s": r["wall_s"], "engine_arm": arm, "budget_multiplier": mult}
    return out

if __name__ == "__main__":
    w, n = int(sys.argv[1]), int(sys.argv[2]); PRIV.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(SEEDS):
        f = PRIV / f"seed_{s}.json"
        if i % n == w and not f.exists():
            atomic(f, unit(s)); print("expB2 seed", s, "done", flush=True)
