# CI workflow (not yet active)

`verify.yml` runs the atlas checks, the link check, every evidence checksum list, the HDA-1 offline verifier (17/17), the SELFMOD-1 scoring from the raw rows, and the KSR-147 engines.

It is stored here because the account that pushed it lacks GitHub's `workflow` permission. To turn it on, a maintainer runs:

```bash
gh auth refresh -s workflow
mkdir -p .github/workflows && git mv ci/verify.yml .github/workflows/verify.yml
git commit -m "Enable verify-evidence workflow" && git push
```

Until then, run the same checks by hand (see CONTRIBUTING.md).
