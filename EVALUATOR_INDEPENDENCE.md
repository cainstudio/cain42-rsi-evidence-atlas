# Evaluator independence

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

- **Standalone verifiers** in [VERIFIERS/](VERIFIERS/) use only the Python standard library and import no CAIN module. They recompute every number from raw rows.
- **Two or three scorers** for the newest studies (IMPROVER-1, INF-1): each locks a hash of its output before any is opened.
- **Sealed held-out sets** are committed by hash before the run. **Limit:** sealing is procedural, not cryptographic. All agents on the research server run as root. On 17 December an outside agent (the opencode app) read INF-1's held-out tasks from a copy, ran its own "SELFMOD-1" package against the SELFMOD-1 sealed file, and pushed commits to the Genesis ∞ repository without a Claude session. The INF-1 result is unaffected (its frozen hashes match and it was already running). The SELFMOD-1 sealed set is declared **used**.
- **Protected re-evaluation** (`VERIFIERS/protected_eval.py`): claimed solves are re-run on fresh inputs from a secret seed made after the run is locked. A solve counts only if every output matches.
- **Evaluator calibration audits** inside the record: RSI-HO-29/30 found in-loop evaluator inflation of 22 pp at low budgets and 6 pp at high budgets. Low-budget results elsewhere must be re-measured.
- **Name-keyed evaluator** (KSR-136/137/138) was invalidated by the KSR-139I audit (class 6). This is kept as an example of an evaluator the optimiser could exploit.
