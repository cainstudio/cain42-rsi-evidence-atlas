"""KSR-143R phase 2 analysis: recompute every hypothesis from rows (no engine re-execution)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cain.decidability import stats as S  # noqa: E402

SESOI = 0.05  # KSR-20 and KSR-81R used 0.05; kept


def classify(s: dict, sesoi: float = SESOI) -> str:
    p, d, mde, sd = s["p"], s["mean_diff"], s["mde80"], s["sd_diff"]
    if sd == 0.0 and d == 0.0:
        return "IDENTICAL_BY_CONSTRUCTION"
    if p < S.ALPHA and d >= sesoi:
        return "CONFIRMED"
    if p < S.ALPHA and d <= -sesoi:
        return "NEGATIVE"
    if p < S.ALPHA:
        return "SIGNIFICANT_BELOW_SESOI"
    if mde <= sesoi:
        return "INFORMATIVE_NULL"
    return "UNDERPOWERED"


def contrast(xs, ys, sesoi=SESOI):
    s = S.paired(xs, ys)
    s["decision"] = classify(s, sesoi)
    return s


def analyze_a(d: Path) -> dict:
    out, rows = {}, {}
    for lab in ("a", "b"):
        R = json.loads((d / f"ROWS_{lab}.json").read_text())
        rows[lab] = R["rows"]
        out[f"evaluator_{lab}"] = json.loads((d / f"EVAL_{lab}.json").read_text())
    allr = rows["a"] + rows["b"]

    def v(rs, arm, m):
        return [r["arms"][arm][m] for r in rs]
    out["n_worlds"] = len(allr)
    out["means"] = {arm: {"train": sum(v(allr, arm, "train")) / len(allr),
                          "transfer": sum(v(allr, arm, "transfer")) / len(allr),
                          "evals": sum(v(allr, arm, "evals")) / len(allr)} for arm in allr[0]["arms"]}
    F, A = "F_operator_best", "A_frozen"
    out["A1_train_F_vs_frozen"] = contrast(v(allr, F, "train"), v(allr, A, "train"))
    out["A1_per_salt"] = {lab: sum(x - y for x, y in zip(v(rows[lab], F, "train"), v(rows[lab], A, "train"))) / len(rows[lab])
                          for lab in rows}
    out["A2_transfer_F_vs_frozen"] = contrast(v(allr, F, "transfer"), v(allr, A, "transfer"))
    out["A3_F_vs_2x_compute"] = contrast(v(allr, F, "train"), v(allr, "E_2x_compute", "train"))
    out["A4_meta_step_G_vs_F"] = contrast(v(allr, "G_full_recursive", "train"), v(allr, F, "train"))
    out["A5_memory_causal_vs_shuffled"] = contrast(v(allr, "MEM_causal", "train"), v(allr, "MEM_shuffled", "train"))
    ev_ok = all(out[f"evaluator_{lab}"]["capability_mismatches"] == 0 and out[f"evaluator_{lab}"]["sealed_dev_overlap"] == 0
                for lab in rows)
    out["hypotheses"] = {
        "A1_reproduces_diagnosis_gain": out["A1_train_F_vs_frozen"]["decision"] == "CONFIRMED"
        and all(x >= SESOI for x in out["A1_per_salt"].values()),
        "A2_reproduces_transfer_gain": out["A2_transfer_F_vs_frozen"]["decision"] == "CONFIRMED",
        "A3_non_inferior_to_2x_compute": out["A3_F_vs_2x_compute"]["ci95"][0] > -SESOI,
        "A4_meta_step_still_not_better": out["A4_meta_step_G_vs_F"]["decision"] != "CONFIRMED",
        "A5_causal_memory_not_better": out["A5_memory_causal_vs_shuffled"]["decision"] != "CONFIRMED",
        "A6_evaluator_clean": ev_ok,
    }
    return out


def analyze_b(d: Path) -> dict:
    units = [json.loads(f.read_text()) for f in sorted(d.glob("seed_*.json"))]

    def m(arm, key):
        return [u["arms"][arm]["summary"][key] for u in units]
    out = {"n_seeds": len(units)}
    arms = list(units[0]["arms"])
    out["means"] = {a: {k: sum(m(a, k)) / len(units) for k in
                        ("final_all_solve_rate", "transfer_dynamic_rate", "eval_ops_total", "library_size_final")}
                    for a in arms}
    out["B1_full_vs_frozen"] = contrast(m("FULL_RECURSIVE_META", "final_all_solve_rate"), m("FROZEN_META", "final_all_solve_rate"))
    out["B2_full_vs_frozen_2x"] = contrast(m("FULL_RECURSIVE_META", "final_all_solve_rate"), m("FROZEN_META_2X", "final_all_solve_rate"))
    out["B3_human_vs_full"] = contrast(m("HUMAN_DESIGNED_META", "final_all_solve_rate"), m("FULL_RECURSIVE_META", "final_all_solve_rate"))
    out["B4_transfer_full_vs_frozen_2x"] = contrast(m("FULL_RECURSIVE_META", "transfer_dynamic_rate"), m("FROZEN_META_2X", "transfer_dynamic_rate"))
    ratio = out["means"]["FROZEN_META_2X"]["eval_ops_total"] / out["means"]["FULL_RECURSIVE_META"]["eval_ops_total"]
    out["compute_ratio_2x_over_full"] = ratio
    out["hypotheses"] = {
        "B1_reproduces_81R_P1": out["B1_full_vs_frozen"]["decision"] == "CONFIRMED",
        "B2_second_order_beats_equal_compute": out["B2_full_vs_frozen_2x"]["decision"] == "CONFIRMED",
        "B2_compute_matched_within_15pct": 0.85 <= ratio <= 1.15,
        "B3_human_design_beats_recursive": out["B3_human_vs_full"]["decision"] == "CONFIRMED",
    }
    return out


def analyze(priv: Path) -> dict:
    A, B = analyze_a(priv / "expA"), analyze_b(priv / "expB")
    HA, HB = A["hypotheses"], B["hypotheses"]
    rep = HA["A1_reproduces_diagnosis_gain"] and HA["A2_reproduces_transfer_gain"] and HA["A3_non_inferior_to_2x_compute"] and HA["A6_evaluator_clean"]
    so = HB["B2_second_order_beats_equal_compute"] and HB["B2_compute_matched_within_15pct"]
    return {"A": A, "B": B,
            "reproduction_verdict": "KSR20_REPRODUCED" if rep else "KSR20_NOT_REPRODUCED",
            "second_order_verdict": ("SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE" if so else
                                     "NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE")}


if __name__ == "__main__":
    print(json.dumps(analyze(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/root/.cain-ksr143r")),
                     indent=1, default=str))


def analyze_b2(d: Path = Path("/root/.cain-ksr143r/expB2")) -> dict:
    """Phase 2b: FULL vs frozen improver given >= FULL's compute (3x, 4x)."""
    units = [json.loads(f.read_text()) for f in sorted(d.glob("seed_*.json"))]

    def m(arm, key):
        return [u["arms"][arm]["summary"][key] for u in units]
    out = {"n_seeds": len(units), "means": {a: {k: sum(m(a, k)) / len(units) for k in
           ("final_all_solve_rate", "transfer_dynamic_rate", "eval_ops_total")} for a in units[0]["arms"]}}
    full_ops = out["means"]["FULL_RECURSIVE_META"]["eval_ops_total"]
    for a in ("FROZEN_META_3X", "FROZEN_META_4X"):
        out[f"FULL_vs_{a}"] = contrast(m("FULL_RECURSIVE_META", "final_all_solve_rate"), m(a, "final_all_solve_rate"))
        out[f"FULL_vs_{a}_transfer"] = contrast(m("FULL_RECURSIVE_META", "transfer_dynamic_rate"), m(a, "transfer_dynamic_rate"))
        out[f"ops_ratio_{a}"] = out["means"][a]["eval_ops_total"] / full_ops
    eligible = [a for a in ("FROZEN_META_3X", "FROZEN_META_4X") if out[f"ops_ratio_{a}"] >= 1.0]
    out["control_used"] = eligible[0] if eligible else None
    win = bool(eligible) and out[f"FULL_vs_{eligible[0]}"]["decision"] == "CONFIRMED"
    out["verdict"] = ("SECOND_ORDER_GAIN_AT_EQUAL_OR_GREATER_CONTROL_COMPUTE" if win else
                      ("NO_CONTROL_REACHED_FULL_COMPUTE" if not eligible else "NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE"))
    return out
