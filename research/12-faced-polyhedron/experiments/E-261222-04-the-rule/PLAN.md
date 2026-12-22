# E-261222-04: the rule behind 8, 12 and 16 faces, one corner at a time

Pre-registration, 2026-12-22. No run was made before this commit. Definitions: [notes](../../reviews/2026-12-22-joint-annealing/two-pencils/NOTES.md).

* **ROADMAP row / scores**: week item 4, T 2 D 1 F 2 G 2 R 2 (T + D = 3), J 2, exploit.
* **Question**: is there a design of one corner with m lines and w walls that fits a fixed grid pattern, for growing even m and w?
* **Hypotheses moved**: H-261222-04. Only an exact solid at a new n or a proved construction moves it up; misses do not move it.
* **H1 / H0**: the frame pattern (cell (i, j) solid when i or j is odd) has a corner for every even m, w >= 4 / it stops at m = w = 4.
* **Why**: with the grid pattern fixed the two corners are independent. A solid with m + w faces needs one corner with m lines and w walls and
  one with w lines and m walls. In the 8-face solid the corner is one turn of four lines in the central layer.
* **What is different** from the tests of the review (`crn`, `mitm`, `np`): there the pattern was free and random corners had to agree on it by
  luck. Here the pattern is fixed first, and every face is made one disk by a local rule.

## The corner problem C(m, w)

Planes x = a_i z + c_i + d_i t (i = 1..m, by slope) and walls t = T_j (j = 1..w). Each cell of the arrangement is solid or void.

1. For z to plus infinity the state is the grid pattern; every other unbounded cell is void.
2. At every point on three planes the surface is a disk or absent.
3. Every two of the m planes share an edge here.
4. Wall face: one disk that contains all its top strips. Line face: every component is a disk with exactly one top strip.
5. Pairs (first or last line, inner wall) or, seen from the other corner, (first or last wall, inner line): one of the two versions holds.

Rules 1 to 5 in both corners, with compatible slopes and walls, give a closed solid with m + w pairwise adjacent faces near the
limit (argument to be written; every solid is checked exactly anyway).

* **Method**: random planes, with the half-turn, then a SAT solver (CaDiCaL) for the cells, connectivity by lazy cuts. A move search over planes if
  random planes are too rare. Code in this folder, engine from the review folder.
* **Controls**: positive: C(2, 2) and C(4, 4) are SAT, and the solids glued from them (4 and 8 faces) pass `verify_candidate.py --all-pairs` and
  `verify_s1_cells.py`. Negative: C(2, 4) and C(4, 2) are not both SAT, because six faces are impossible (PROVED-1).
* **Order**: C(4, 6) with C(6, 4) (10 faces), C(6, 6) (12), C(8, 8) (16), C(6, 8) with C(8, 6) (14). Then other patterns with the same rule 4:
  those of the known 11- and 12-face solids, and all patterns invariant under the symmetry when they are few.
* **Second part**: describe the known 16-face solid: which rules above it breaks, exact sections, pairs per place.
* **Predictions**: C(4, 4) SAT (95%); C(6, 6) with the frame pattern SAT (30%); some other pattern with m = w = 6 SAT (60%); a solid at a
  new n in this session (7%).
* **Outcomes**: SAT is a candidate until the glued solid passes the exact checks and `candidate-check`. UNSAT is `UNSAT-SOLVER` for the sampled planes
  and the pattern only. A pattern without a hit is not excluded unless a written argument covers all planes.
* **Power statement**: random planes hit C(4, 4) at a measured rate; for m >= 6 the rate is unknown, so a miss at m = 6 counts only next to the
  number of arrangement types seen.
* **Budget**: today at most two cores beside the running night, 1.5 core-hours; two sessions in all. **Proofs**: none, no negative claim.
* **Counter calibration**: no float diagnostic enters a verdict. **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: a hit at m >= 6: read the design, generalise it, build the next m directly. A hit at a new n: `candidate-check`.
* **Stop rule**: no rule after two sessions, or a failed control. **STATUS / ROADMAP**: new STATUS section, week item 4 updated.

## Amendments
