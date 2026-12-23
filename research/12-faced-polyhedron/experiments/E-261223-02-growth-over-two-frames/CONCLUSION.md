# E-261223-02: conclusion

* **Result**: no solid with 9, 13 or 15 pairwise adjacent faces, and no exclusion of one: growth over two frames is too expensive for the present formulas. On the way:
  1. **With eight faces and two frames there are only the two known solids**, Mizhaev's and that of Roest and Vigh, at any genus and without any symmetry assumed: complete search over all 211 patterns, 8 core-minutes ([log](results/eight-faces.log)). UNSAT-SOLVER.
  2. **The idea behind the experiment is weak.** 1,065 of 1,082 recorded sets of planes with 8 to 32 pairwise adjacent faces have two frames, the other 17 after 2 to 6 harmless flips. But a control made only at the end shows that random planes have them too:
     1.6 % of the sets of 8 planes, 5 % for 9, 22 % for 11, 75 % for 16 ([I-261223-06](../../ideas/I-261223-06-two-frames.md), [log](results/known-solids.log)).
* **Runs** (2026-12-23, 06:14 to 07:53, 8 to 10 processes, for short moments more; no manifests; plan 689084b4, amendments d1453983, 541e3b1f, db8d5fc8, 562e0606, d0ca7ef3): one line per batch in [batches.log](results/batches.log), about 12 core-hours. In short:

| Question | Outcome (UNSAT-SOLVER where complete) |
|---|---|
| 11 faces, half-turn, over the frames of four solids (control) | found again on all three solids with 11 faces, only with the types of the known solids; none over the frames of the solid with 16 faces (4 of 6 cases complete) |
| 9 faces over the frames of five solids | 8 cases with the half-turn, 36 without: all complete, none |
| 9 faces, two frames, four patterns of known solids | all 8 formulas open after 45 min each |
| 13 faces, half-turn, only the frames kept | 4 of 48 cases run, all open after 15 min; the others not run |
| 13 faces, all old signs kept, two single planes doubled | half-turn: 66 of 66 complete, none. No symmetry: 85 of 102 complete, none, 17 open. Bundles of two planes: 14 of 15 open |
| 13 faces, two new planes like one old plane (stage 7) | half-turn, thick cells kept: 36 of 36 complete, none. Cells free, or no symmetry: 4 cases, all open |
| subsets of the planes of known solids, cells free | 9 planes: 6,055 subsets, none. 11 of 12, 14 and 16 planes: 848, none. 10 of 12: 6 of 132 carry a solid. 13 of 14: open; 13 of 16 and 18, 15 of 16 and 18: not run |

* **Controls**: 11 faces found on A, B, C; 9 faces with a half-turn none (FD14); 8 to 10 faces found by doubling (4 of 8 planes) and by stage 7 (4 of 8); 8 faces complete with exactly the two known solids; 12 arrangements changed by flips carry exactly one solid each in the formula program.
  **Without power**: 10 to 12 and 8 to 12 faces are open after 15 min, so an open case with 13 faces says nothing.
* **Price of nine faces with two frames, whole class**: at least 1,100 core-hours (18 random branches; the first estimate of 100 rested on 8 branches). Not proposed as nights.
* **Prediction vs outcome**: P1 yes. P2 (13 faces, 0.35) none. P3 (24 of 48 cases complete) no. P4, P6, P8, P10 (no solid) hold for all decided cases. P5 (whole class with nine faces) undecided. P7 (11 planes of an even solid) none. P9 (all eight decided, 0.4) no, none decided.
* **What may be claimed**: point 1 as UNSAT-SOLVER (one program, no proof, no written soundness argument); the counts of point 2 (EXACT signs; the flips by one program, 12 of 17 confirmed by a second one).
* **What may NOT be claimed**: that every solid has two frames; that 9, 13 or 15 faces are impossible, over two frames or at all; anything about S0, S5 or S6.
* **Hypotheses**: H-261223-02 (13 faces), H-261123-01 (9), H-261222-01 (15) stay open, no credence change proposed.
* **Verdict**: LOW-YIELD@12 core-h. Lesson: test a pattern on random planes before building on it.
* **Next step**: [E-261223-03](../E-261223-03-thirteen-faces-threefold/README.md), 13 faces with a rotation by 120 degrees, by annealing.
* **Rows updated**: STATUS 3cb, ROADMAP (this row, E-261223-03), I-261223-04, I-261223-06, H-261223-02, H-261123-01, H-261222-01, experiment-log (2026-12-23).
