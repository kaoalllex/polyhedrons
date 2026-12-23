# E-261223-10: all arrangements of nine planes

Pre-registration. Seen before it (exploratory): seven planes: 1 of 11 arrangements has a solid; eight planes: 2 of 2,628, the same two as in E-261223-08; about 700 random arrangements of nine planes, none; the known solids with 10 and 11 faces are found on their own planes in 0.2 s and 4 s, each time with 15 more solutions; the list for nine planes: 88,132,665 extensions, 9,276,595 classes.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 1, exploit.
* **Question**: is there a solid with nine pairwise adjacent faces, of any genus?
* **Hypotheses moved**: H-261123-01 (nine faces).
* **H1 / H0**: at least one arrangement carries a solid / none does.
* **Method, soundness**: [README](README.md).
* **Units**: `seed`: the arrangements that contain one of the two arrangements of eight planes with a solid (every known larger solid does, I-261223-13); `all`: the whole list in 928 pieces of 10,000. Piece c goes to process c mod SHARDS.
* **Controls**: positive: 40 relaxed problems on nine planes (one or two planes need no neighbours, 180 solutions) before every piece, any wrong count stops the process; lists for seven and eight planes. Independent program of the reviewer: equal numbers of solutions on 40 relaxed problems with eight planes and 511 with nine (330 with solutions, 1,509 in all). Negative: a solution counts only after the full test, integer planes and both exact checks.
* **Outcomes**: *a solution*: all processes stop; planes, both exact checks, `candidate-check`, tell the owner at once. If a list of cells has no planes (not every arrangement of pseudoplanes comes from planes): keep it, let the run go on, no claim. *None in the whole list*: no solid with nine faces, by one program, UNSAT-SOLVER level. *Stopped early*: only the share that was done.
* **Follow-up tree**: none: the second program over the whole list (about 45 core-hours), then the written proof for a note with both programs, owner's decision. A solid: its family, publication at the owner's word. Either way: the same search for given planes of 12 to 15 faces, where the planes come from known solids.
* **Predictions**: P1 all controls pass (0.97). P2 no solid with nine faces (0.88). P3 the price is between 45 and 75 core-hours (0.8).
* **Power**: complete for S1 with nine faces if the argument and the program are right. **Proofs**: none in this run. **Scenario move**: none for S0.
* **Budget**: about 55 core-hours. Stage 1 in a session: `seed` and the first pieces, at most 50 min wall, together with everything else at most 8 cores. Stage 2: owner night, 8 cores, about 7 h, same command. **Stop rule**: a solution that passes the full test, or all pieces done.

## Amendments

* 2026-12-23, 17:40, after stage 1 and before the night. Stage 1 ran on 6 processes from 17:27: all 16,621 `seed` arrangements and the first pieces of `all`, no solution, all controls right, 21.5 ms for one arrangement. After the [review](reviewer/search-review.md) the driver stops on a short read or a wrong control, and `run_all.py check` was added; the search itself is unchanged, so the finished pieces stay valid. One more positive control before the night: on the planes of the stored near-miss with nine faces (`near-misses/9-faces-C1-35-of-36.txt`) the search with one open pair finds it, 35 pairs, 26 vertices, genus 3, and one more solution.
