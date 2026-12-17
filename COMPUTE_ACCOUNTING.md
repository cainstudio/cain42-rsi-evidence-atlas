# Compute accounting

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

| Study | Unit | Learning counted? | Ratio to control | Verdict on cost |
|---|---|---|---|---|
| IMPROVER-1 | counted operations, equal practice and compute per arm; LONG = 9x one upgrade | yes | equal by design | gain is not from extra compute |
| GENESIS-INF-1 | ops per task (B = 60,000), learning ops 3.14M (G0) and 2.50M (G1) | yes, as a separate line | held-out ops G1/G0 = 0.929 | equal; no capability gain |
| SEQREC-1 | steps | yes (H4: equal total steps including practice) | x3.93 over never learning | learning repays its cost |
| CIE-1 | work units | yes (T3) | +18.9 points at equal total work | repays its cost |
| V12 | CPU-equal | yes | direct search solved more | recursion does not repay |
| V11 | CPU time | n/a | 1/34 of the CPU time | efficiency gain only |
| RSI-HO-16 | ops (459,370 total) | catalog build counted | GEN2 cheaper per task | representation, not process |

Hardware: one 2-core CPU server; no GPU; no paid model API in these studies (SOP-6 used claude-haiku-5-5). Wall time is recorded where runners record it; where only counted operations exist, that is stated in the claim card. **Efficiency gains are reported as efficiency, never as recursive self-improvement.**
