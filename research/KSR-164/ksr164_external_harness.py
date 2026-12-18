#!/usr/bin/env python3
"""KSR-164 — external reality harness: real software, isolated, verifiable.

This harness loads a REAL external repository into an isolated workspace, runs its
test suite, applies a candidate patch, re-runs, and records correctness, regression,
and compute — without modifying the upstream repository.

It is infrastructure for testing whether CAIN's improvement mechanisms transfer to
external software. It does NOT itself generate patches (the current CAIN solver is a
symbolic program-induction toy, not a code writer — see KSR164_EXTERNAL_REALITY.md).

Deterministic, stdlib + subprocess only.
"""
import os
import subprocess
import shutil
import time
import json
import hashlib


def clone(repo_url, workdir, depth=1):
    if os.path.exists(workdir):
        shutil.rmtree(workdir)
    r = subprocess.run(["git", "clone", "--depth", str(depth), "--quiet", repo_url, workdir],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"clone failed: {r.stderr[:500]}")
    return workdir


def run_tests(repodir, test_cmd, env=None):
    t0 = time.time()
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    r = subprocess.run(test_cmd, cwd=repodir, capture_output=True, text=True, env=full_env)
    dt = time.time() - t0
    tail = (r.stdout + r.stderr)[-3000:]
    return dict(returncode=r.returncode, elapsed=round(dt, 3), tail=tail)


def apply_patch(repodir, diff_text):
    r = subprocess.run(["git", "apply"], cwd=repodir, input=diff_text, capture_output=True, text=True)
    return dict(returncode=r.returncode, stderr=r.stderr[:500])


def repo_sha(repodir):
    h = hashlib.sha256()
    for root, _, files in os.walk(repodir):
        if ".git" in root:
            continue
        for fn in sorted(files):
            p = os.path.join(root, fn)
            try:
                h.update(open(p, "rb").read())
            except OSError:
                pass
    return h.hexdigest()


def evaluate(repodir, test_cmd, diff_text):
    """Baseline -> patch -> re-run. Returns pass/fail, regression, compute."""
    baseline = run_tests(repodir, test_cmd)
    before_sha = repo_sha(repodir)
    patch = apply_patch(repodir, diff_text)
    after = run_tests(repodir, test_cmd) if patch["returncode"] == 0 else None
    after_sha = repo_sha(repodir)
    return dict(baseline=baseline, patch=patch, after=after,
                baseline_sha=before_sha, after_sha=after_sha,
                changed=(before_sha != after_sha),
                test_command=" ".join(test_cmd))


if __name__ == "__main__":
    # pilot: clone requests, run a small real test file, report
    workdir = "/tmp/opencode/reqtest-harness"
    clone("https://github.com/psf/requests.git", workdir)
    cmd = ["python3", "-m", "pytest", "tests/test_help.py", "-q"]
    res = run_tests(workdir, cmd)
    print(json.dumps(dict(repo="psf/requests", test="tests/test_help.py",
                          baseline=res), indent=1))
