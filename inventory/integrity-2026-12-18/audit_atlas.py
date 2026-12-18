#!/usr/bin/env python3
"""Atlas integrity audit (0aa395, 18 Dec 2026). Read-only; run from the atlas repo root.
Part A: the 70 files added to SHA256SUMS.txt in 027257b without having been listed before.
Part B: every research/*/SHA256SUMS.txt (folder seals) at HEAD.
Part C: the 20 zero-counter findings at the commit before v1.3.3, and how each is resolved at HEAD.
Writes audit.json next to this script."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent / "audit.json"
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
def gitb(*a): return subprocess.run(["git", *a], capture_output=True, check=True).stdout
def listed(c): return {l.split("  ", 1)[1]: l.split("  ", 1)[0] for l in git("show", f"{c}:SHA256SUMS.txt").splitlines() if l.strip()}
def tree(c): return set(git("ls-tree", "-r", "--name-only", c).splitlines())
def sha(b): return hashlib.sha256(b).hexdigest()
HEAD = git("rev-parse", "HEAD").strip()
before, after = "4924dc5", "027257b"  # parent of 027257b, and the v1.3.1 commit that listed the 70
added_by_after = set(git("diff", "--name-only", "--diff-filter=A", before, after).splitlines())
L0, L1 = listed(before), listed(after)
newly = sorted(set(L1) - set(L0) - added_by_after - {"SHA256SUMS.txt"})
headtree = tree("HEAD")
def first_commit(p): return git("log", "--diff-filter=A", "--format=%h", "--", p).split()[-1]
def kind(p):
    n = p.lower()
    if n.endswith((".json", ".jsonl", ".csv")) and "sha256sums" not in n: return "authoritative evidence (data/results)"
    if n.endswith(".py") or n.endswith(".sh"): return "authoritative evidence (code that produced or checks results)"
    if n.endswith("sha256sums.txt"): return "folder seal (manifest)"
    if "status_note" in n: return "supporting documentation (current-status note)"
    if "master_research_atlas" in n: return "generated output (assemble.sh)"
    if n.endswith(".md"): return "supporting documentation (report)"
    return "other"
A = []
for p in newly:
    fc = first_commit(p)
    b_first = gitb("show", f"{fc}:{p}")
    b_list = gitb("show", f"{after}:{p}")
    rowA = {"path": p, "first_commit": fc, "class": kind(p),
            "listed_hash_equals_first_commit": sha(b_first) == L1[p],
            "at_head": p in headtree}
    if p in headtree:
        b_head = Path(p).read_bytes()
        rowA["head_equals_listed_2026_12_18"] = sha(b_head) == L1[p]
        rowA["changed_after_listing_in"] = git("log", "--format=%h", f"{after}..HEAD", "--", p).split()
    folder = "/".join(p.split("/")[:2])
    fs = Path(folder) / "SHA256SUMS.txt"
    if p.startswith("research/") and fs.is_file():
        rel = p[len(folder) + 1:]
        fl = {l.split(None, 1)[1].strip().lstrip("*"): l.split()[0] for l in fs.read_text().splitlines() if l.strip()}
        rowA["in_folder_seal"] = rel in fl
        if rel in fl: rowA["folder_seal_hash_equals_first_commit"] = fl[rel] == sha(b_first)
    A.append(rowA)
B = []
for fs in sorted(Path("research").glob("*/SHA256SUMS.txt")):
    d = fs.parent
    fl = {}
    for l in fs.read_text().splitlines():
        if l.strip(): fl[l.split(None, 1)[1].strip().lstrip("*")] = l.split()[0]
    bad = [r for r, h in fl.items() if not (d / r).is_file() or sha((d / r).read_bytes()) != h]
    present = {str(x.relative_to(d)) for x in d.rglob("*") if x.is_file() and x.name != "SHA256SUMS.txt"}
    B.append({"folder": str(d), "listed": len(fl), "bad": bad, "unlisted_in_folder": sorted(present - set(fl))})
pre = "2212b99"  # last commit before v1.3.3
zero = re.compile(r"(replications?\W{0,3}(:|=|\|)\s*\**0\b)|(\b0\s+(independent\s+)?(external\s+)?replications?)", re.I)
C = []
for p in sorted(tree(pre)):
    if not p.endswith(".md"): continue
    t = gitb("show", f"{pre}:{p}").decode("utf-8", "replace")
    for i, line in enumerate(t.splitlines(), 1):
        if zero.search(line):
            row = {"path": p, "line": i, "text_before": line.strip()[:200]}
            if p in headtree:
                hb = Path(p).read_bytes()
                row["byte_identical_at_head"] = sha(hb) == sha(gitb("show", f"{pre}:{p}"))
                d = "/".join(p.split("/")[:2]); note = Path(d) / "STATUS_NOTE.md"
                row["status_note_names_it"] = note.is_file() and p.split("/")[-1] in note.read_text()
                fsp = Path(d) / "SHA256SUMS.txt"
                row["hash_locked_in_folder"] = fsp.is_file() and any(l.strip().endswith(p[len(d) + 1:]) for l in fsp.read_text().splitlines())
                row["text_at_head"] = (hb.decode("utf-8", "replace").splitlines()[i - 1].strip()[:200] if not row["byte_identical_at_head"] and len(hb.decode("utf-8","replace").splitlines()) >= i else None)
            C.append(row)
json.dump({"head": HEAD, "partA_newly_listed": A, "partB_folder_seals": B, "partC_zero_counters_at_" + pre: C}, open(OUT, "w"), indent=1)
print("HEAD", HEAD[:7])
print("A: newly listed", len(A), "| first-commit==listed:", sum(r["listed_hash_equals_first_commit"] for r in A),
      "| at head:", sum(r["at_head"] for r in A), "| head==listed:", sum(r.get("head_equals_listed_2026_12_18", False) for r in A),
      "| changed after listing:", [ (r["path"], r["changed_after_listing_in"]) for r in A if r.get("changed_after_listing_in")])
from collections import Counter
print("A classes:", dict(Counter(r["class"] for r in A)))
print("A in folder seal:", sum(r.get("in_folder_seal", False) for r in A), "| folder seal == first commit:", sum(r.get("folder_seal_hash_equals_first_commit", False) for r in A),
      "| not in any folder seal:", [r["path"] for r in A if not r.get("in_folder_seal")])
print("B: folders", len(B), "| with bad entries:", [(b["folder"], b["bad"]) for b in B if b["bad"]])
print("B unlisted files inside sealed folders:", [(b["folder"], b["unlisted_in_folder"]) for b in B if b["unlisted_in_folder"]])
print("C: zero-counter lines at", pre, ":", len(C), "in", len({r["path"] for r in C}), "files")
