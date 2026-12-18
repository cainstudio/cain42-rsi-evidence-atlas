#!/usr/bin/env python3
"""Build the KSR-143R phase 2/2b bundle locally (artifacts/ksr143r/bundle). Publishes nothing."""
import json, os, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from scripts.evolution_ksr136.build_ksr136 import canon, sha, merkle  # noqa: E402
SRC, PRIV = ROOT / "artifacts/ksr143r", Path("/root/.cain-ksr143r")
OUT, KEY = SRC / "bundle", PRIV / "ksr143r_bundle.pem"
NAME = "ksr143r-bounded-rsi-reproduction-2026-12-08"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"

def key():
    if KEY.exists(): return serialization.load_pem_private_key(KEY.read_bytes(), password=None)
    k = Ed25519PrivateKey.generate()
    KEY.write_bytes(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())); os.chmod(KEY, 0o600)
    return k

def main():
    p2 = json.loads((SRC / "KSR143R_REPORT.raw.json").read_text()); p2b = json.loads((SRC / "KSR143R_PHASE2B_REPORT.json").read_text())
    rep = {"study": "KSR-143R", "status": STATUS, "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "A": p2["A"], "B": p2["B"], "phase2b": p2b, "reproduction_verdict": p2["reproduction_verdict"],
           "phase2_second_order_verdict": p2["second_order_verdict"], "phase2b_verdict": p2b["verdict"]}
    (SRC / "KSR143R_REPORT.json").write_text(json.dumps(rep, indent=1, default=str))
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(PRIV / "expA", OUT / "expA", ignore=shutil.ignore_patterns("*.partial*"))
    shutil.copytree(PRIV / "expB", OUT / "expB"); shutil.copytree(PRIV / "expB2", OUT / "expB2")
    (OUT / "SALTS.revealed.json").write_text(json.dumps({k: (PRIV / f"salt_A_{k}.txt").read_text().strip() for k in ("a", "b")}, indent=1))
    for n in ("KSR143R_PREREGISTRATION.json", "KSR143R_FREEZE.json", "KSR143R_PHASE2B_PREREGISTRATION.json",
              "KSR143R_PHASE2B_FREEZE.json", "KSR143R_REPORT.json", "KSR143R_DEVIATIONS.json"):
        shutil.copy2(SRC / n, OUT / n)
    shutil.copy2(ROOT / "docs/evolution-ksr143/PHASE1_FORENSIC_AUDIT.md", OUT / "PHASE1_FORENSIC_AUDIT.md")
    shutil.copy2(ROOT / "cain/ksr143r/verify_ksr143r_offline.py", OUT / "verify_ksr143r_offline.py")
    A, B, C = p2["A"], p2["B"], p2b
    (OUT / "REPORT.md").write_text("\n".join([
        "# KSR-143R — reproducing the bounded-RSI record (phase 2 and 2b)", "",
        f"**Experiment A — KSR-20 re-run on 2 fresh salts (96 worlds): `{p2['reproduction_verdict']}`.** "
        f"Diagnosis improver {A['means']['F_operator_best']['train']:.4f} vs frozen {A['means']['A_frozen']['train']:.4f} "
        f"(+{A['A1_train_F_vs_frozen']['mean_diff']:.4f}); transfer +{A['A2_transfer_F_vs_frozen']['mean_diff']:.4f}; "
        f"equal to a 2x-compute control at ~1/4 of its evaluations. The meta-step remains worse "
        f"({A['A4_meta_step_G_vs_F']['mean_diff']:+.4f}); causal memory = shuffled memory.", "",
        f"**Experiment B — KSR-81R with its missing control (40 fresh seeds).** FULL beats the frozen improver at base "
        f"budget (+{B['B1_full_vs_frozen']['mean_diff']:.4f}, reproduces 81R P1). Against a frozen improver that keeps its "
        f"library at 2x budget, FULL wins +{B['B2_full_vs_frozen_2x']['mean_diff']:.4f}, but that control spent only "
        f"{B['compute_ratio_2x_over_full']:.0%} of FULL's compute: `{p2['second_order_verdict']}`.", "",
        f"**Phase 2b (preregistered after B, 40 fresh seeds).** Control at 3x spent {C['ops_ratio_FROZEN_META_3X']:.3f}x FULL's "
        f"compute: FULL wins only {C['FULL_vs_FROZEN_META_3X']['mean_diff']:+.4f} (p={C['FULL_vs_FROZEN_META_3X']['p']:.2g}, "
        f"{C['FULL_vs_FROZEN_META_3X']['decision']}, SESOI 0.05). At 4x ({C['ops_ratio_FROZEN_META_4X']:.3f}x compute): "
        f"{C['FULL_vs_FROZEN_META_4X']['mean_diff']:+.4f}. Verdict `{C['verdict']}`. Transfer at equal compute "
        f"{C['FULL_vs_FROZEN_META_3X_transfer']['mean_diff']:+.4f} ({C['FULL_vs_FROZEN_META_3X_transfer']['decision']}, secondary).", "",
        "KSR-81R's published +0.196 to +0.338 'second-order' gains came from controls that reset their library every "
        "generation. Given its library and equal compute, the frozen improver comes within +0.043.",
        "The hand-designed meta still beats the recursive one "
        f"(+{B['B3_human_vs_full']['mean_diff']:.4f}) at ~1/4 of the compute.", "",
        "Limits: constructed domains; same team's frozen engines (internal reproduction, not external); one host; 0 model calls; "
        "KSR-81R held-out tasks are seed-derived, not salted.", "", STATUS]) + "\n")
    files = sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in ("MANIFEST.json", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json"))
    hs = {str(p.relative_to(OUT)): sha(p.read_bytes()) for p in files}; k = key()
    man = {"schema": "cain42.ksr143r.manifest.v1", "study": "KSR-143R", "name": NAME, "status": STATUS, "created_at": rep["generated_at"],
           "verifier": "verify_ksr143r_offline.py", "files": hs, "merkle_root": merkle(hs.values()), "engine_withheld": True,
           "pubkey_ed25519": k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex(),
           "external_review": "NOT_OBTAINED", "model_calls": 0}
    man["signature"] = k.sign(canon(man)).hex()
    (OUT / "MANIFEST.json").write_text(json.dumps(man, indent=1, sort_keys=True)); (OUT / "MERKLE_ROOT.txt").write_text(man["merkle_root"] + "\n")
    p = subprocess.run([sys.executable, "-I", str(OUT / "verify_ksr143r_offline.py"), str(OUT)], capture_output=True, text=True)
    (OUT / "VERIFICATION_RESULTS.json").write_text(p.stdout or p.stderr); print((p.stdout or p.stderr)[-1200:]); return p.returncode

if __name__ == "__main__":
    raise SystemExit(main())
