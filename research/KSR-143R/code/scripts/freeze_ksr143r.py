"""Freeze KSR-143R phase 2: fresh KSR-20 salts (0600, revealed in the report), seed list, hypotheses,
engine hashes. Refuses to overwrite an existing freeze."""
import hashlib, json, os, secrets, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; ART = ROOT / "artifacts/ksr143r"; PRIV = Path("/root/.cain-ksr143r")
ENGINE = sorted(str(p.relative_to(ROOT)) for p in list((ROOT / "cain/ksr20").glob("*.py")) + list((ROOT / "cain/ksr81r").glob("*.py"))
                + [ROOT / "cain/ksr143r/run.py", ROOT / "cain/ksr143r/analyze.py", ROOT / "cain/decidability/stats.py"])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
ART.mkdir(parents=True, exist_ok=True); PRIV.mkdir(mode=0o700, exist_ok=True)
if (ART / "KSR143R_FREEZE.json").exists(): sys.exit("freeze exists")
com = {}
for lab in ("a", "b"):
    f = PRIV / f"salt_A_{lab}.txt"
    if not f.exists(): f.write_text("ksr143r-" + secrets.token_hex(24)); os.chmod(f, 0o600)
    com[lab] = hashlib.sha256(f.read_text().strip().encode()).hexdigest()
prereg = {
 "study": "KSR-143R", "phase": 2, "owner_brief": "KSR-143 (KSR-144 fusion = phase 3)",
 "audit": "docs/evolution-ksr143/PHASE1_FORENSIC_AUDIT.md",
 "experiment_A": {"what": "re-run frozen KSR-20 engine on 2 fresh salts x 48 worlds, genome shared,4,2, then its evaluator",
   "originals": {"F_train": 0.6063, "A_train": 0.4071, "F_transfer": 0.3294, "A_transfer": 0.2114, "E_2x_train": 0.5872},
   "hypotheses": {"A1": "F_operator_best - A_frozen train CONFIRMED pooled (SESOI 0.05) and >=0.05 on each salt",
                  "A2": "transfer F - A CONFIRMED pooled", "A3": "F - E_2x_compute CI95 lower bound > -0.05 (non-inferior)",
                  "A4": "meta-step G_full_recursive - F not CONFIRMED (original negative reproduces)",
                  "A5": "causal memory - shuffled memory not CONFIRMED (original null reproduces)",
                  "A6": "evaluator: 0 capability mismatches, 0 sealed/dev overlap"},
   "salt_commitments": com},
 "experiment_B": {"what": "frozen KSR-81R engine, 40 fresh seeds, arms FULL_RECURSIVE_META, FROZEN_META, FROZEN_META_2X (library kept, base budget 520), HUMAN_DESIGNED_META",
   "seeds": list(range(2000, 2040)), "seed_note": "disjoint from KSR-81R pilot 0..5 and confirmatory 1000..1039; smoke-tested only on seed 9999",
   "hypotheses": {"B1": "FULL - FROZEN_META CONFIRMED (reproduces 81R P1)",
                  "B2": "FULL - FROZEN_META_2X CONFIRMED (second-order gain at equal compute)",
                  "B2c": "mean ops FROZEN_META_2X / FULL within 0.85..1.15",
                  "B3": "HUMAN - FULL CONFIRMED (descriptive; 81R found +0.041)"},
   "prediction": "B2 expected NOT confirmed if the 81R gain was inheritance rather than meta-improvement; published either way"},
 "verdicts": {"reproduction": "KSR20_REPRODUCED iff A1 A2 A3 A6", "second_order": "SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE iff B2 and B2c"},
 "limits": ["constructed domains", "same team's engines (internal reproduction, not external)", "one host", "0 model calls",
            "KSR-81R held-out tasks are seed-derived, not salted"],
 "engine_sha256": {e: sha(ROOT / e) for e in ENGINE},
 "status": "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"}
(ART / "KSR143R_PREREGISTRATION.json").write_text(json.dumps(prereg, indent=1, ensure_ascii=False))
(ART / "KSR143R_FREEZE.json").write_text(json.dumps({"frozen_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "prereg_sha256": sha(ART / "KSR143R_PREREGISTRATION.json"), "salt_commitments": com}, indent=1))
print("frozen")
