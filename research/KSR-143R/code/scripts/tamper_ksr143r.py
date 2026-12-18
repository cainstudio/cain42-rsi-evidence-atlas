"""Tamper suite: each mutation is applied to a copy, the manifest is re-hashed and RE-SIGNED with the
study key, so only recomputation inside the verifier can reject it."""
import hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
from cryptography.hazmat.primitives import serialization
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "artifacts/ksr143r/bundle"
K = serialization.load_pem_private_key(Path("/root/.cain-ksr143r/ksr143r_bundle.pem").read_bytes(), password=None)
sys.path.insert(0, str(ROOT)); from scripts.evolution_ksr136.build_ksr136 import canon, sha, merkle  # noqa

def resign(d):
    m = json.loads((d / "MANIFEST.json").read_text()); m.pop("signature")
    m["files"] = {f: sha((d / f).read_bytes()) for f in m["files"] if (d / f).exists()}
    m["merkle_root"] = merkle(m["files"].values()); m["signature"] = K.sign(canon(m)).hex()
    (d / "MANIFEST.json").write_text(json.dumps(m, indent=1, sort_keys=True)); (d / "MERKLE_ROOT.txt").write_text(m["merkle_root"] + "\n")

def jedit(p, fn):
    o = json.loads(p.read_text()); fn(o); p.write_text(json.dumps(o))

def ra(d): return d / "expA/ROWS_a.json"
def sb(d): return d / "expB2/seed_3000.json"
CASES = {
 "verdict_flip": lambda d: jedit(d / "KSR143R_REPORT.json", lambda o: o["phase2b"].update(verdict="SECOND_ORDER_GAIN_AT_EQUAL_OR_GREATER_CONTROL_COMPUTE")),
 "reproduction_flip": lambda d: jedit(d / "KSR143R_REPORT.json", lambda o: o.update(reproduction_verdict="KSR20_NOT_REPRODUCED")),
 "row_train_value": lambda d: jedit(ra(d), lambda o: o["rows"][0]["arms"]["A_frozen"].update(train=0.0)),
 "seed_solve_rate": lambda d: jedit(sb(d), lambda o: o["arms"]["FROZEN_META_3X"]["summary"].update(final_all_solve_rate=0.0)),
 "seed_ops_inflated": lambda d: jedit(sb(d), lambda o: o["arms"]["FROZEN_META_3X"]["summary"].update(eval_ops_total=1)),
 "salt_swap": lambda d: jedit(d / "SALTS.revealed.json", lambda o: o.update(a="x")),
 "evaluator_mismatch": lambda d: jedit(d / "expA/EVAL_b.json", lambda o: o.update(capability_mismatches=3)),
 "prereg_edit": lambda d: jedit(d / "KSR143R_PHASE2B_PREREGISTRATION.json", lambda o: o.update(seeds=[1])),
 "seed_deleted": lambda d: sb(d).unlink(),
}
res = {}
for name, fn in CASES.items():
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "b"; shutil.copytree(B, d); fn(d); resign(d)
        p = subprocess.run([sys.executable, "-I", str(d / "verify_ksr143r_offline.py"), str(d)], capture_output=True, text=True)
        res[name] = "REJECTED" if p.returncode else "ACCEPTED"
print(json.dumps(res, indent=1)); (ROOT / "artifacts/ksr143r/KSR143R_TAMPER.json").write_text(json.dumps(res, indent=1))
sys.exit(0 if all(v == "REJECTED" for v in res.values()) else 1)
