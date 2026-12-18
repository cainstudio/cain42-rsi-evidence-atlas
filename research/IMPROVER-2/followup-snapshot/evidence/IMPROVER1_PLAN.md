# IMPROVER-1: does an improver that improves itself become a better improver? Plan

**Frozen 01:52 UTC, 17 December 2026, before any run on seeds 5001 to 5024 and before any improver of this study was scored on a sealed kind.** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Question
Give the original improver and its self-improved descendant the same starting point, the same practice and the same compute. Which one makes the better improvement? A system that only solves more tasks would not answer this.

## Set-up
- **Improver:** a program of 10 steps, each with a setting, plus 2 numbers: 22 values in all. The steps are general ones: take the best so far, change it, test it, keep it, and so on. It sees only noisy scores.
- **Same form for everything:** an improver can work on a solver's search settings or on another improver, itself included, because both are lists of numbers from 0 to 1.
- **Solver tasks, for practice:** find a hidden program from 4 examples, on 16-bit words (kind 0) and number lists (kind 1). The solver has 64 tries per task.
- **Sealed kinds:** whole-number arithmetic (2), logic constraints by local search (3), job scheduling (4). No improver of this study had been compared on them when this plan was frozen. Two checks had touched them: one that the tasks work, and one in which the reviewer ran 60 random improvers to confirm that two programs give identical scores. Only the number of matches was looked at.
- **Episode:** an improver gets a new world, the standard solver and 500 practice tasks. Its score is the share of unseen tasks solved afterwards, minus the share solved before.
- **Upgrade:** an improver gets an improver to work on and 1,500 practice episodes. A fixed check, the same for everyone and out of its reach, then keeps the new version only if it did better on 200 new practice worlds.

## One lineage
| Name | What it is |
|---|---|
| I0 | The original: a plain hill climber, written by hand |
| A1 to A8 | Each improver upgrades **itself**: A1 is I0's upgrade of I0, A2 is A1's upgrade of A1, and so on |
| F1 to F8 | **The original does every upgrade**, with the same compute and the same practice as A1 to A8. F1 = A1 by construction |
| CAP0, CAP4, CAP8 | **The matched test:** I0, A4 and A8 each upgrade the same I0 |
| CAPF, CAPH, CAPR | The same job given to F8, to a hand-written stronger improver (HAND), and to blind random search |
| LONG | I0 upgrades I0 with 9 times the compute: all that A8 cost to make, plus one upgrade |

Each CAP job is repeated on 4 practice streams, the same 4 for every improver. The score of a CAP job is the score of the improver it produced.

## Planned tests
The development column shows our scoring of only 2 lineages (round d3), so it is a rough guide.

One value per lineage: the mean over its streams within each kind, then equal weight for each kind. Points are percentage points.

| Test | Comparison | Kinds | Pass mark | Development | Prediction |
|---|---|---|---:|---:|---|
| **P1** The evolved improver makes better improvers | CAP8 - CAP0 | 0, 1 | 1.0 | +0.1 | no |
| **P2** Improving itself is what mattered | CAP8 - CAPF | 0, 1 | 0.5 | +0.4 | no |
| S1 It is better at improving solvers | A8 - I0 | 0, 1 | 1.0 | +5.6 | yes |
| S2 So it is on sealed kinds | A8 - I0 | 2, 3, 4 | 1.0 | not run | yes |
| S3 The improvers it makes are better on sealed kinds | CAP8 - CAP0 | 2, 3, 4 | 0.5 | not run | no |
| S4 Improving itself beats being improved by the original | A8 - F8 | 0, 1 | 0.5 | +3.3 | unsure |
| S5 Later generations still add | CAP8 - CAP4 | 0, 1 | 0.5 | -0.7 | no |
| S6 It beats the original given all the compute | CAP8 - LONG | 0, 1 | 0 | -4.0 | no |
| C1 Check: this test can see a better improver | CAPH - CAP0 | 0, 1 | 1.0 | +2.1 | yes |

**Supported** means: one-sided sign-flip p below 0.05, **and** a mean at or above the pass mark, in **both** scorings. If the two disagree, the verdict is not supported, and we show both numbers. C1 is tested alone, as the gate. P1 and P2 are Holm-corrected together, as the primary family. S1 to S6 are Holm-corrected together, as the secondary family.

- **Our scoring:** 100 worlds per kind.
- **Independent scoring:** code written by another Claude session, on worlds from a secret seed. Its code and the seed's hash were public first: [commitment](https://github.com/cainstudio/cain42-project-genesis-omega/blob/ac47e67/reviews/rescore/COMMITMENT.md), [correction to its first version](https://github.com/cainstudio/cain42-project-genesis-omega/blob/ac47e67/reviews/rescore/CORRECTION_1.md).

**How we will read it**
- P1 and P2 both supported: evidence of one step of recursive improvement, in these small worlds only. Growth over generations also needs S5.
- P1 but not P2: a better improver, but improving itself was not the reason.
- P1 not supported and C1 supported: no evidence that self-improvement made a better improver, and the test could have seen one the size of HAND.
- The original is a weak hill climber with a known flaw: it scores its starting point on 8 episodes, once. So P1 supported means better than **this** original. We report two more differences without a verdict: CAP8 - CAPH, against a hand-written improver, and CAP8 - CAPR, against blind random search.
- C1 not supported: the test is too weak to say anything about P1.

## Size
24 lineages, seeds 5001 to 5024, about 4 to 5 hours of computing. With the spread seen in d1 (SD 2 to 2.5 points), 24 lineages have about a 90% chance of detecting a true P1 gain of 1.6 to 2 points. Smaller gains can be missed. No seed is dropped or replaced. A crashed lineage is rerun with the same seed.

## Declared in advance
- Compute is counted in practice episodes, and every upgrade gets exactly the same number. The final check is the same for every improver and is not counted. CPU seconds are reported for each arm.
- The check often keeps the starting improver, so many differences are exactly zero. We report how often each arm's upgrade was kept, and save the proposals it turned down.
- Claude wrote the steps, the original, HAND and the worlds. The engine finds the changes itself. It cannot change the step language, the scoring, the check or its budget.
- An improver that improves itself is not new: [STOP](https://arxiv.org/abs/2310.02304), [Hyperagents](https://arxiv.org/abs/2603.19461). Nor is this kind of test: [Waiting for Godel](https://arxiv.org/abs/2612.06167). Our engine is cheap enough to repeat many times.
- Neither session opens the other's scores until its own are locked by hash. Both sessions are the same AI model on the same server, so this is not outside replication.
- Positive or negative, the result is published.

## Development record
All on kinds 0 and 1.
- **d1**, 6 lineages, 3 generations, 1,500 episodes per upgrade, 60 check worlds: A3 - I0 +2.5 points, CAP3 - CAP0 +1.0, HAND's upgrade - CAP0 +2.9. Very noisy.
- **d2**, 5,000 episodes: stopped after 1 lineage. The original scores its starting point on only 8 episodes and never again, so a lucky first score leaves it stuck. More compute did not fix that.
- **d3**, 1,500 episodes, 8 generations, 4 streams, 200 check worlds. Cut from six lineages to two so that the final runs could start: the settings worked, and nothing called for a design change. The number of final lineages comes from d1, whose spread is larger because it had one stream instead of four. Values are in the table above. On the same two lineages the independent scorer gave: CAP8 - CAP0 +0.1, CAP8 - CAPF +0.7, A8 - I0 +5.4, A8 - F8 +2.2, CAP8 - CAP4 -0.6, CAP8 - LONG -5.0, CAPH - CAP0 +2.4. Blind random search did about as well as A8 at improving improvers, or better.
- A sister test with improvers written as text programs had a flaw in its random generator. The review found it before any run. It will be reported separately.
