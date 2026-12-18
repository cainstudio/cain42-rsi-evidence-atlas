#!/usr/bin/env python3
"""KSR-164 external pilot: break -> detect -> fix on a REAL repository (psf/requests).

Demonstrates the external transfer harness end-to-end on real, independently-authored
software: baseline test run, an injected bug, detection via failing tests, and a fix that
restores the suite. Records compute and content hashes. The CURRENT CAIN solver (a
symbolic program-induction toy) cannot itself generate such a Python patch; this is the
capability gap documented in KSR164_EXTERNAL_REALITY.md.
"""
import os
import json
import subprocess
import shutil

import ksr164_external_harness as H

REPO = "https://github.com/psf/requests.git"
PILOT = "/tmp/opencode/requests-pilot"
HELP_PY = os.path.join(PILOT, "src", "requests", "help.py")
TEST_CMD = ["python3", "-m", "pytest", "tests/test_help.py", "-q"]
TEST_ENV = {"PYTHONPATH": "src"}

BUG_BEFORE = 'system_ssl_info = {"version": f"{system_ssl:x}" if system_ssl is not None else ""}'
BUG_AFTER = 'system_ssl_info = {"version": ""}'


def main():
    H.clone(REPO, PILOT)

    baseline = H.run_tests(PILOT, TEST_CMD, TEST_ENV)
    sha0 = H.repo_sha(PILOT)

    # inject a real bug
    txt = open(HELP_PY).read()
    assert BUG_BEFORE in txt
    open(HELP_PY, "w").write(txt.replace(BUG_BEFORE, BUG_AFTER))
    r = subprocess.run(["git", "diff"], cwd=PILOT, capture_output=True, text=True)
    bug_diff = r.stdout
    sha_bug = H.repo_sha(PILOT)

    after_bug = H.run_tests(PILOT, TEST_CMD, TEST_ENV)

    # apply the fix: restore the original file from git (a reference patch)
    subprocess.run(["git", "checkout", "--", "src/requests/help.py"], cwd=PILOT, capture_output=True)
    after_fix = H.run_tests(PILOT, TEST_CMD, TEST_ENV)
    sha_fix = H.repo_sha(PILOT)

    out = dict(repo=REPO,
               baseline=baseline["returncode"] == 0,
               bug_injected=(sha0 != sha_bug),
               bug_detected=(after_bug["returncode"] != 0),
               fixed=(after_fix["returncode"] == 0),
               restored=(sha_fix == sha0),
               elapsed=dict(baseline=baseline["elapsed"],
                            bug_run=after_bug["elapsed"],
                            fix_run=after_fix["elapsed"]),
               failing_test_tail=after_bug["tail"][-400:])
    json.dump(out, open("ksr164_external_pilot.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
    print("\nbug diff (excerpt):")
    print("\n".join(bug_diff.splitlines()[:12]))


def reverse_diff(diff):
    """Reverse a unified diff by swapping +/- header markers on hunks."""
    lines = []
    for ln in diff.splitlines():
        if ln.startswith("+++") or ln.startswith("---"):
            lines.append(ln.replace("+++", "---").replace("---", "+++"))
        elif ln.startswith("+") and not ln.startswith("+++"):
            lines.append("-" + ln[1:])
        elif ln.startswith("-") and not ln.startswith("---"):
            lines.append("+" + ln[1:])
        else:
            lines.append(ln)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
