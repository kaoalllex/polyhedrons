# E-261223-02: growth over two frames

Pre-registration, written before any run with 9, 13 or 15 faces; the pilot used only numbers of faces for which solids are known.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2. Budget: one session, batches <= 50 min wall on <= 8 cores.
* **Question**: is there a solid with 13, 9 or 15 pairwise adjacent faces (SPEC S1, genus free) whose eight frame planes lie like those of a known solid?
* **Hypotheses moved**: H-261223-02 (13 faces), H-261123-01 (9), H-261222-01 (15): a verified solid proves one of them; a complete case without solution only excludes this case and refutes nothing.
* **H1**: the solids with 11 faces are a member of a series 4 + 4 + r with odd r. **H0**: 11 is an exception.
* **Why this region**: all 62 tested solids have two frames; the even ones grow with r = 0, 2, 4, 8, 16 over the same frame planes. For odd n only r = 3 is known.
* **What is different from earlier tests**: "one plane becomes three" (I-261223-04) kept all signs between different planes of the solid with 11 faces. Here only the signs of the eight frame planes with infinity (126) and the position of every
  further plane relative to both frames (20 each) are kept, and the cells of the eight planes that are uniform in the known solid. All signs between further planes and all other cells are free.
* **Method**: `grow.py make` and `anygroup C2 N` (or `1 N` without symmetry), planes oriented outward, no gauge. A half-turn of a solid with an odd number of faces fixes a face plane, and then it exchanges the two frames: if it carried a frame to itself, it would
  reverse the order of the frame (at most one face plane is fixed), infinity would hold the middle place and no face plane at all would be fixed. Then a pair of further planes has one of three types, (+-, -+), (++, ++), (--, --), and the fixed plane one of two, ++ or --.
* **Bases** (frame planes with infinity): A line 1 of the family list with 11 faces, B the registered solid with 11 faces, C `11-merge-a_0` of E-261222-02, D the solid with 16 faces (the frames of all even solids of the rule), E a solid with eight faces of E-261223-01 whose frames are not those of D ([base_e.json](base_e.json), stage 3 only).
* **Stages**
  0. 11 faces, half-turn, bases A to D, all 6 combinations of types: which types occur (calibration, solids known).
  1. **13 faces, half-turn**: bases A to D, 2 pairs and the fixed plane, 12 combinations each, 48 cases, cap 900 s per case. Order: combinations of types that occur at 11 faces first.
  2. 9 faces with a half-turn (r = 1): negative control, no solution allowed (FD14).
  3. 9 faces without symmetry (r = 1), bases A to E, four types, first with the kept cells, then with all cells free, cap 900 s.
  4. 15 faces with a half-turn: only if stage 1 has a solution, or at least half of its cases are complete.
* **Controls**: positive: 11 faces must be found on A, B and C. Negative: stage 2. Every solution must have integer planes and pass `witnesses/verify_s1_cells.py`.
* **Pilot** (before this plan, 2026-12-23, 06:00 to 06:14; known numbers of faces only): 11 faces with half-turn complete on A, B, C with the type of the known solid: 36, 18 and 36 sign solutions in 14, 2 and 15 s; without symmetry found again in 77 s;
  10 faces without symmetry found in 3 s; 12 faces without symmetry open after 150 s; 11 faces on A with all cells free open after 160 s (one million conflicts). Growth from 10 to 12 and from 8 to 12 faces is running as a control of the growth step itself.
* **Predictions**: P1 stage 0 finds solutions only for types with a -- plane (0.6). P2 at least one of the 48 cases at 13 faces has a solution (0.35; decides between stage 4 and the follow-ups). P3 at least 24 of the 48 cases are complete within the cap
  (0.5; decides whether 15 faces and other bases are affordable). P4 no solution with nine faces (0.9).
* **Grid**: bases, types and "cells kept or free" as above.
* **Power statement**: only solids over these frames, with these cells and (stages 0 to 2 and 4) with a half-turn can be found. An open case is no information.
* **Proofs**: none (UNSAT-SOLVER). No negative claim beyond the single cases.
* **Outcomes**
  * solution: integer planes with `realize.py`, exact check, skill `candidate-check`; tell the owner at once. A sign solution without planes is not a solid.
  * complete without solution: the case is excluded (UNSAT-SOLVER); all 48 excluded weakens H1 for these frames only.
  * open: no information; the time per case goes into the plan of a night.
* **Follow-up tree** (allowed without amendment): (a) all cells free, or only cells kept that are uniform in all solutions of stage 0; (b) 13 faces without half-turn on the best base; (c) a list of all sign types of two frames with a half-turn, as further bases;
  (d) other r on the same bases; (e) a night on the open cases, prepared for the owner, not started.
* **Stop rule**: a verified solid with 9, 13 or 15 faces, or the end of the stages.
* **Ledger**: solid: STATUS row and section, witnesses, hypothesis proved. Otherwise a line in the hypotheses, STATUS section, ROADMAP state.

## Amendments

1. **Nine faces over every pair of frames (2026-12-23, 06:31; before any such run).** Stages 0, 2 and 3 are done: at 11 faces only the types of the known solids have solutions; nine faces have none, with a half-turn (8 cases) and without symmetry
   (36 cases, cells kept or free), all complete, at most 8 s each. So nine faces are cheap once the frames are given, and the whole class "nine faces, two frames without a common plane, no symmetry, any genus" comes into reach.
   * New stage 3b. The places of infinity (0 to 2 in both orders, the rest by reversal) and the directions of the planes of one frame relative to the other give 211 patterns with at least one sign type (`twoframes.cpp`, 786,864 types in all; list `patterns.txt`).
     One formula per pattern (`frame.cpp`): all other signs, the outward sides of the planes, the type of the ninth plane and all cells are free.
   * Control, done with known numbers only: the same program at eight faces is complete for all 211 patterns (8 core-minutes) and finds exactly two sign types, those of the known solids (the eight solids of E-261223-01 have these two types).
   * First a time test on 16 patterns, cap 600 s. If the projected total is at most 6 core-hours, all patterns run in this session in batches of at most 50 min on 8 cores; otherwise a night for the owner is prepared.
   * Prediction P5: no solution with nine faces (0.85). A complete negative is UNSAT-SOLVER and holds for this class only; a solution goes the way of the plan.
   * Growth controls ended without a decision: 10 to 12 faces (no symmetry, cells kept) and 8 to 12 (half-turn, cells free) are open after 900 s, so an open case at 13 faces says nothing.
2. **Growth inside bundles (2026-12-23, 06:41; before any such run with 9 or 13 faces).** Stage 1: the four most natural cases with 13 faces are open after 900 s each, so with only the frames kept 13 faces are too large for this program. New stage 5, `bundle.py`:
   every plane of a known solid stays, so all old signs are fixed; two new planes join bundles B1 and B2 of old planes. Where all planes of B lie on one side of a point of three other planes, the new plane does too; cells outside the bundle keep their state. "One plane becomes three"
   (I-261223-04) is the case B1 = B2 = one plane; new are two planes that become two each, and larger bundles.
   * 11 to 13 faces with the half-turn (B2 = image of B1), solids A, B, C: all B1 with at most four planes; then all sign solutions of stage 0 as starting points. 7 to 9 faces without symmetry: both types of Szilassi's solid, all pairs of bundles with at most three planes. Cap 60 s per case.
   * Control: 8 to 10 faces with B1 = B2 = one plane of `r8_1`: found for 4 of 8 planes within seconds. Prediction P6: no solution with 9 (0.9) or 13 faces (0.7).
3. **Planes of a known solid, cells free (2026-12-23, 06:52; before any such run with 9, 13 or 15 faces).** Time test of stage 3b: six random patterns are all open after 600 s and six million conflicts each, so the class costs at least 35 core-hours, probably far more: not in this session, no decision on P5.
   Stage 5 with bundles of two planes: 9 of 10 cases with the half-turn that are not refuted at once are open after 60 s; only single planes are affordable. (The 16 solids of the family list with 11 faces have the same planes; four of them have the half-turn. Runs on the others with the half-turn were pointless.)
   * New observation: if all signs are given, the cells are decided completely in 0.5 s for 10 faces and in 1 to 4 s for 11 (`subset.py`). Control: the planes of the solids with 11 faces give a solid again; 6 of 66 subsets of 10 of the 12 planes of `s1_12_genus10` carry a solid with 10 faces.
   * New stage 6: 13 of the planes of the solids with 14, 16 and 18 faces, 15 of 16 and 18, 9 of 10, 11, 12, 14 and 16, all subsets or random ones, cap 60 s each, one batch of at most 50 min on 8 cores. Calibration: 11 of 12, 14 and 16 planes.
   * Stage 5 goes on with single planes only: two planes that become two each, all pairs, on the solids with 11 (all 18) and 7 faces.
   * Prediction P7: some subset of 11 planes of an even solid carries a solid (0.3); P8: no solid with 9, 13 or 15 faces in stage 6 (0.85).
4. **Nine faces in the four patterns of the known solids (2026-12-23, 07:08; before the run).** The 100 and more recorded sets of planes with 8 to 32 faces fall into only four of the 211 patterns of stage 3b: (2, 2, +-+-, +-+-), (2, 2, +-+-, -+-+), (0, 0, -++-, -++-) and (1, 1, +-++, +-++).
   Random branches of the formulas put the price of all 211 patterns at about 100 core-hours, so the whole class is a matter for nights. Now only the four patterns, each with both types of the ninth plane: 8 formulas on 8 cores, cap 2,700 s, `frame.cpp` with FLIP=1 (a simplex of the arrangement that carries nothing can be
   turned inside out, so only one of the two sign types is kept). An open formula is no information. "13 of 14 planes" (stage 6) was stopped after 6 min without a decided case, "13 of 16", "13 of 18" and "15 of 16" planes were not run. Prediction P9: all eight decided (0.4); a solid with nine faces (0.05).
5. **New planes that are like an old plane (2026-12-23, 07:16; before any such run with 13 faces).** For every recorded solid with 11 faces there are 37 to 41 partitions of the planes into four or five bundles of nearly equal planes. Stage 7: two new planes, each like one old plane x: only the signs with triples that are
   transversal to x in one of these partitions are taken over from x (117 to 140 of 165 triples), the other signs of the new planes are free, thick cells keep their state. 11 to 13 faces with the half-turn, six solids (four of family A, B, C), x and its partner: 36 cases, cap 300 s, 2 cores.
   Control: 8 to 10 faces, both new planes like one of the planes 2, 3, 4, 5 of `r8_1`: found within 40 s. Prediction P10: no solution (0.8).
