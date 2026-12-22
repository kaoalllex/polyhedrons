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

### 1. The frame pattern, and a second limit (2026-12-22, same session)

* **Frame pattern** (UNSAT-SOLVER per arrangement type, planning only): controls as planned, C(4, 4) SAT with the D2 gluing, C(2, 4) with C(4, 2) never
  both. C(4, 6) SAT. C(6, 4): no hit on 22,000 types with and 25,000 without the half-turn; C(6, 6): none on 18,500. With all
  crossings in the central layer and the half-turn the 1,532 types are nearly all there are. The frame pattern stops at four lines.
* **The 16-face solid lies in another limit** (`limit_test.py`, `nested_test.py`: no sign change in 1,820 determinants while the deviations shrink from 1
  to 0.001). Its 16 planes are four bundles of four: a tetrahedron with every face replaced by k = 4 nearly equal planes. The bundle is nested:
  one sheet far from the other three, one of these far from the last two. All crossing lines cut the same corner of the triangle.
* **Rule candidate R(k)**: n = 4k planes from k - 1 such lines (`nested.py`). First look, before this amendment: planes made by the formula alone gave
  a 16-face solid within 40 s of cell search, 12 faces gave none (best energy 2.6), 20 and 24 faces none in 50 s each.
* **Next step**: a SAT solver on R(k) for k = 2 to 6, group D2, for several orders of the lines and nestings. **Reading**: SAT at k = 5 or 6 is a
  candidate for 20 or 24 faces (`candidate-check`); UNSAT holds for the one arrangement type; the time limit gives nothing.
* **Prediction**: R(2), R(4) SAT, R(3), R(5) UNSAT (70%); R(6) SAT for some order (35%). Budget: two cores, 50 min.

### 2. Corrections to amendment 1, and fans (2026-12-22, same session)

Corrections:

* C(6, 4) with the half-turn: 17,821 types (16,289 random, 1,532 with all crossings in the central layer), not 22,000.
* The first look at 8, 12, 20 and 24 faces used lines that cut both sides at the same fraction. Four planes then meet in a point, the engine drops
  such a set and goes on with a random one. That look says nothing about R(3), R(5) and R(6). The look at 16 faces is not affected.

Done before this amendment (NUMERICAL, a miss is not an exclusion):

* The formula-made 16-face solid passes both exact checkers after rounding ([planes](formula-16-faces.json), integers up to 323). Its face map is one of
  the 112 known ones.
* **Fans** (`fans.py`). In the known solid every one of the k - 1 lines of a bundle cuts off the corner V2, and every two lines meet beyond the side
  V1V2. Such sets of lines fall into finitely many classes: 2, 4, 16 and 128 for k = 2 to 5, at least 1,768 for k = 6. The lowest energy of the cell
  search depends almost only on the class.
* k = 2: both classes give a solid. k = 3: none of the four (UNSAT-SOLVER on five plane sets each). k = 4: exactly one class of 16, `-++ -`, 12
  solids on 22 plane sets; the other 15 classes gave none on 22 sets each.
* A search that walks from class to class finds the 16-face class from random starts in 2, 12 and 2 s on one core (control).

**Next step**: the same search at k = 5 and k = 6, one core each, 15 and 24 min, then as long as the session lasts. **Reading**: energy 0 is a candidate
for 20 or 24 faces (`candidate-check`). No hit leaves the classes open, because at k >= 5 one annealing often misses the lowest energy of a class.
**Prediction**: a solid at k = 5 (10%), at k = 6 (30%) in some class; in this session 3% and 10%.

### 3. Outcome of session 1 (2026-12-22, evening)

* **k = 6: a solid with 24 faces**, genus 55, EXACT ([witness](../../witnesses/s1_24_genus55.json)). The prediction gave it 10% for this session. The
  search over classes did not reach it. It came from reading the k = 4 table: the class that works there has one "-" and all triples "-", and the
  same class at k = 6 gave energy 0 in the first annealing.
* k = 5: none (3% for this session); the lowest energy of the predicted class is 4.2 in 22 runs. NUMERICAL, not an exclusion.
* Not done: gluing C(2, 2) and C(4, 4) and checking the result exactly. The frame pattern stops at four lines, so the solid would not lead further.
* **Added for the next step** (`cells.cpp`, `cells.py`): an annealer for the cells of fixed planes, up to 64 of them. Controls from random cells: the
  formula-made 16-face planes gave 79 solids in 113 runs, 14 s; the 24-face planes 1 in 6 runs, 40 s; the two known solids have energy 0.
* **Next step**: the class `-++++++` at k = 8, 32 planes. **Reading**: energy 0 is a candidate for 32 faces (`candidate-check`), V = 480 and genus 105
  expected; a miss moves H-261222-05 little. **Prediction**: 50% within one hour of one core
  (written while the first two runs were going, before any of their results). The other half of session 2 is the pattern in k.
* **First look at 32 planes** (two plane sets, 150 s each, `cells FILE SEED 150 40000000 .8 .3`): three full annealings with lowest energies 7.4, 25.0 and
  27.0, two more cut by the time limit. No hit; NUMERICAL, not an exclusion. The session was paused here, long before the budget of the prediction.
