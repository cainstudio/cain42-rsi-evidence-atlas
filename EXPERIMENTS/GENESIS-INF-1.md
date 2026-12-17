# GENESIS-INF-1

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Class 6: FAILED OR CONTRADICTED** (hand forensic audit (b08152, 2026-12-17))

- **study:** GENESIS-INF-1 learned search-order prior
- **repository:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY
- **commit:** c347053
- **evidence url:** https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/c347053b46a3e3484c6eb9a745407fa8a7bf46f5/inf1
- **mechanism:** C
- **result:** I1 G1-G0 solve +0.0636 (lower 0.000, p 0.353); I2 G2-shuffled -0.0045; M1 log2 ops -0.54 (threshold not met); M2 inventions per op x1.38 (mark 1.5); G2 over G1 NOT MET; shuffled prior equals G1 on every family
- **controls:** G0 no prior, SHUFFLED_G2, RANDOM_ORDER, equal 60,000-op budget, 20 drand seeds
- **independent verification:** scorer A (014defc), scorer B (e66c731, written separately), third path verifier/inf1_verify.py (b08152), all agree; results published c347053; internal
- **limitations:** learned state is a search-order prior over a fixed space; the learning rule is fixed
- **verdict:** failed: NO_IMPROVEMENT, NOT_COMPOUNDING; integrity PASS
