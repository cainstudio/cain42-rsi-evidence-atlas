#!/usr/bin/env bash
# Re-run KSR-143R experiment B (40 seeds) and phase 2b (40 seeds) from public files, then verify.
# Needs: git, python3 >= 3.10 (standard library only), network for the two downloads below.
# Time: about 9 min on 2 CPU cores (measured runs: see regenerated_rows/RUN_INFO.json and README.md).
# Usage: ./reproduce.sh [WORKDIR]   (default ./ksr143r-rerun)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(mkdir -p "${1:-ksr143r-rerun}" && cd "${1:-ksr143r-rerun}" && pwd)"
ENGINE_REPO=https://github.com/cainstudio/cain-43-independent-reproduction.git
ENGINE_COMMIT=c65c37afa1ba1fd5d9639f6cc711c63335f06b90
STATS_URL=https://raw.githubusercontent.com/cainstudio/cain-42-compounding-engine/e40b8137199754c2fb89d8844d3c6d29c50f880c/cain/decidability/stats.py

echo "== 1. fetch the frozen KSR-81R engine ($ENGINE_COMMIT) and the stats module"
[ -d "$W/engine-src" ] || git clone -q "$ENGINE_REPO" "$W/engine-src"
git -C "$W/engine-src" checkout -q "$ENGINE_COMMIT"
mkdir -p "$W/tree/cain/decidability" "$W/out/expB" "$W/out/expB2"
cp "$W/engine-src/cain/__init__.py" "$W/tree/cain/"
rm -rf "$W/tree/cain/ksr81r"; cp -r "$W/engine-src/cain/ksr81r" "$W/tree/cain/"
curl -fsSL "$STATS_URL" -o "$W/tree/cain/decidability/stats.py"
: > "$W/tree/cain/decidability/__init__.py"
rm -rf "$W/tree/cain/ksr143r"; cp -r "$HERE/code/cain/ksr143r" "$W/tree/cain/"

echo "== 2. check every file against the hashes pinned in the preregistration"
python3 -I - "$HERE/record/KSR143R_PREREGISTRATION.json" "$W/tree" <<'PY'
import hashlib, json, sys
from pathlib import Path
pins = json.load(open(sys.argv[1]))["engine_sha256"]; t = Path(sys.argv[2]); bad = []
for f in ["cain/decidability/stats.py", "cain/ksr143r/run.py"] + [f"cain/ksr81r/{m}.py" for m in ("__init__", "diagnosis", "domains", "engine", "meta", "micro_ir")]:
    h = hashlib.sha256((t / f).read_bytes()).hexdigest()
    print(("OK  " if h == pins[f] else "BAD ") + f); bad += [f] if h != pins[f] else []
sys.exit(1 if bad else 0)
PY

echo "== 3. run experiment B and phase 2b with the original code (output folder redirected only)"
cd "$W/tree"
run_b() { python3 -c "import sys; from pathlib import Path; import cain.ksr143r.run as r; r.PRIV = Path(sys.argv[1]); r.exp_b(int(sys.argv[2]), int(sys.argv[3]))" "$W/out" "$1" 2; }
run_2b() { python3 -c "
import sys; from pathlib import Path
import cain.ksr143r.run2b as r
out = Path(sys.argv[1]); w = int(sys.argv[2])
for i, s in enumerate(r.SEEDS):
    f = out / f'seed_{s}.json'
    if i % 2 == w and not f.exists():
        r.atomic(f, r.unit(s)); print('expB2 seed', s, 'done', flush=True)
" "$W/out/expB2" "$1"; }
time ( run_b 0 & run_b 1 & wait )
time ( run_2b 0 & run_2b 1 & wait )

echo "== 4. verify your rows against the original reports"
rm -rf "$W/check"; mkdir -p "$W/check/regenerated_rows"
cp -r "$HERE/code" "$HERE/record" "$HERE/SEEDS.json" "$HERE/verify_ksr143r_public.py" "$W/check/"
cp -r "$W/out/expB" "$W/out/expB2" "$W/check/regenerated_rows/"
(cd "$W/check" && find . -type f ! -name SHA256SUMS.txt | sed 's|^\./||' | LC_ALL=C sort | xargs sha256sum > SHA256SUMS.txt)
python3 -I "$W/check/verify_ksr143r_public.py" "$W/check"
echo "== 5. compare your per-seed summaries with ours (wall-clock fields are ignored)"
python3 -I - "$W/out" "$HERE/regenerated_rows" <<'PY'
import json, sys
from pathlib import Path
a, b = Path(sys.argv[1]), Path(sys.argv[2]); diff = 0; n = 0
for d in ("expB", "expB2"):
    for f in sorted((b / d).glob("seed_*.json")):
        x, y = json.loads((a / d / f.name).read_text()), json.loads(f.read_text())
        for arm in y["arms"]:
            n += 1
            if x["arms"][arm]["summary"] != y["arms"][arm]["summary"]:
                diff += 1; print("DIFFERENT", d, f.name, arm)
print(f"{n - diff}/{n} seed-arm summaries identical"); sys.exit(1 if diff else 0)
PY
