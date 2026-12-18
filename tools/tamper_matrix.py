#!/usr/bin/env python3
"""Atlas TAMPER MATRIX (added 18 Dec 2026). Stdlib + git; offline after clone; about 30 s.
  python3 -I tools/tamper_matrix.py
Clones this checkout at HEAD, damages each clone in one way, and requires
`tools/check_atlas.py --expect-commit HEAD` to fail with the problem meant to catch it.
A clean control clone must pass first. Exit 0 only if every row is as expected."""
import hashlib, json, os, re, subprocess, sys, tempfile, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIT = ["git", "-c", "user.name=tamper", "-c", "user.email=tamper@invalid", "-c", "commit.gpgsign=false"]
RJ = "research/KSR-165/cain43_synthesis_results.json"

def sh(cwd, *c): subprocess.run(list(c), cwd=cwd, check=True, capture_output=True)
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def edit(d, rel, old, new):
    p = os.path.join(d, rel); t = open(p).read(); assert old in t, (rel, old); open(p, "w").write(t.replace(old, new, 1))
def flip_digit(d, rel):
    p = os.path.join(d, rel); t = open(p).read(); i = re.search(r"\d", t).start()
    open(p, "w").write(t[:i] + str((int(t[i]) + 1) % 10) + t[i + 1:])
def reline(d, sums, rel, name=None):
    p = os.path.join(d, sums); name = name or rel
    new = sha(os.path.join(d, os.path.dirname(sums), name) if name != rel else os.path.join(d, rel))
    out = [(f"{new}  {name}" if l.split(None, 1)[1].strip().lstrip("*") == name else l) for l in open(p).read().splitlines() if l.strip()]
    open(p, "w").write("\n".join(out) + "\n")
def commit(d): sh(d, *GIT, "commit", "-qam", "tamper")

CASES = {
 "result_file_edit": (lambda d: flip_digit(d, RJ), "hash differs: " + RJ),
 "result_edit_plus_top_sums": (lambda d: (flip_digit(d, RJ), reline(d, "SHA256SUMS.txt", RJ)), "folder seal research/KSR-165/SHA256SUMS.txt"),
 "result_edit_plus_top_and_folder_sums_committed": (lambda d: (flip_digit(d, RJ), reline(d, "research/KSR-165/SHA256SUMS.txt", RJ, "cain43_synthesis_results.json"),
        reline(d, "SHA256SUMS.txt", RJ), reline(d, "SHA256SUMS.txt", "research/KSR-165/SHA256SUMS.txt"), commit(d)), "!= expected commit"),
 "missing_evidence_file": (lambda d: os.remove(os.path.join(d, RJ)), "file missing: " + RJ),
 "unexpected_extra_file_in_sealed_folder_listed": (lambda d: (open(os.path.join(d, "research/KSR-165/extra.json"), "w").write("{}\n"),
        open(os.path.join(d, "SHA256SUMS.txt"), "a").write(f"{sha(os.path.join(d, 'research/KSR-165/extra.json'))}  research/KSR-165/extra.json\n")),
        "not covered by its seal: extra.json"),
 "duplicate_sums_line": (lambda d: open(os.path.join(d, "SHA256SUMS.txt"), "a").write(open(os.path.join(d, "SHA256SUMS.txt")).read().splitlines()[0] + "\n"), "duplicate entry"),
 "malformed_sums_line": (lambda d: open(os.path.join(d, "SHA256SUMS.txt"), "a").write("not a hash line\n"), "malformed"),
 "disclosed_exception_file_edited": (lambda d: (open(os.path.join(d, "research/KSR-145/r6_results.json"), "a").write(" "),
        reline(d, "SHA256SUMS.txt", "research/KSR-145/r6_results.json")), "folder seal research/KSR-145/KSR145_SHA256SUMS.txt"),
 "status_note_edit_plus_sums_committed": (lambda d: (open(os.path.join(d, "research/KSR-161/STATUS_NOTE.md"), "a").write("All proven.\n"),
        reline(d, "SHA256SUMS.txt", "research/KSR-161/STATUS_NOTE.md"), commit(d)), "!= expected commit"),
 "checker_weakened_plus_sums_committed": (lambda d: (edit(d, "tools/check_atlas.py", 'if p not in listed: bad.append', 'if False: bad.append'),
        reline(d, "SHA256SUMS.txt", "tools/check_atlas.py"), commit(d)), "!= expected commit"),
 "wrong_commit": (lambda d: sh(d, *GIT, "commit", "-q", "--allow-empty", "-m", "other"), "!= expected commit"),
}

def check(d, head):
    p = subprocess.run([sys.executable, "-I", "tools/check_atlas.py", "--expect-commit", head], cwd=d, capture_output=True, text=True, timeout=300)
    return p.returncode, p.stdout + p.stderr

def main():
    t0 = time.time(); head = subprocess.run(["git", "-C", A, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    rows, ok_all = [], True
    with tempfile.TemporaryDirectory(prefix="atlas-matrix-") as td:
        def clone(n):
            d = os.path.join(td, n); sh(td, "git", "clone", "-q", "--no-hardlinks", A, d); sh(d, "git", "checkout", "-q", head); return d
        rc, out = check(clone("control"), head)
        ok = rc == 0 and "ATLAS CHECK PASS" in out
        rows.append({"case": "CONTROL_clean_clone", "rc": rc, "ok": ok}); ok_all &= ok
        print(f"{'ok ' if ok else 'BAD'} CONTROL_clean_clone rc={rc}")
        for name, (mut, want) in CASES.items():
            d = clone(name); mut(d)
            rc, out = check(d, head)
            ok = rc != 0 and "ATLAS CHECK FAIL" in out and want in out
            rows.append({"case": name, "rc": rc, "expected_problem": want, "ok": ok}); ok_all &= ok
            print(f"{'ok ' if ok else 'BAD'} {name}: rc={rc} {'(caught: ' + want + ')' if ok else [l for l in out.splitlines() if 'PROBLEM' in l][:3]}")
    print(f"ATLAS TAMPER MATRIX: {'PASS' if ok_all else 'FAIL'} ({sum(r['ok'] for r in rows)}/{len(rows)}, {time.time() - t0:.1f} s, commit {head[:12]})")
    return 0 if ok_all else 1

if __name__ == "__main__":
    sys.exit(main())
