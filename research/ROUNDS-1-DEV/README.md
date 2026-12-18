# ROUNDS-1 (development, nothing frozen)
Question from IMPROVER-1: do many short checked rounds beat one long run by the SAME original improver, at equal total episodes, checks charged? Or do they only repair the original's habit of measuring its start once on 8 episodes?
Arms: long; long.start200; long.recheck; rounds2, 4, 8; rounds8.start200; rounds8.nocheck. Total 15,200 episodes each (what A8 and F8 cost in IMPROVER-1).
If rounds8 beats long but not long.start200 or long.recheck: a repair, not a method. Noise-free half: 3909319, outside puzzles.
Bug found before any run counted: the 200-episode start also reached the inner episodes. Fixed by a parameter; the smoke run was discarded.
Development seeds 7301-7308.
