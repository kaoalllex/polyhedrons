# What the 7- and 11-face solids share, and what to expect at 15 faces

## Main findings

1. **All seven solids have the same half-turn.** It keeps one face and swaps the others in pairs (3 pairs for 7 faces,
   5 pairs for 11), up to a projective change of coordinates. CHECKED. A solid with 15 faces should have 7 pairs and
   one fixed face. GUESS.
2. **Of the sizes 7, 11 and 15, only 15 lets this half-turn fit into a larger symmetry, D3** (one threefold axis, three
   half-turns): 15 = 6 + 6 + 3. For 7 and 11 faces D3 is impossible. PROVED (section 3). It cuts the search from 15 free
   numbers to 5.
3. **I tested D3 for 15 faces and found no solid.** 405,950 inequivalent plane sets were each searched to the end in
   9.3 minutes. In the last full minute 95.6 % of new random plane sets were already covered. CHECKED, within the limits
   listed in section 4. This is strong evidence, not a proof.
4. **A short exact description of these solids.** Orient every plane so that the solid is on the positive side of its
   face. Then the solid is closed under "make one more sign positive", and no corner is a majority corner. PROVED from
   the definition, CHECKED on all seven. It made the search in point 3 possible.

So a 15-face solid probably has only the half-turn, not D3. GUESS.

## 1. What the solids look like (CHECKED)

| | 7 faces (a, b) | 11 faces (a to e) |
|---|---|---|
| corners, edges, genus | 14, 21, 1 | 50, 75, 8 |
| pairs of faces with 1 / 2 / 3 common edges | 21 / 0 / 0 | 38 / 14 / 3 |
| solid cells | 10 | 47 |
| solid cells by number of positive planes | 2, 5, 3 at levels 4, 5, 6 | 16, 22, 9 at levels 6, 7, 8 |
| symmetries of the surface alone | 42 | 2 |
| symmetries of the solid | half-turn | half-turn |

* Both 7-face solids have the same surface. All five 11-face solids also have the same surface.
* 11-face solids a, d and e even have equivalent plane arrangements. b and c differ from them by a few sign changes.
* 11 faces is not an economical case. 57 edges would satisfy the count, the solids have 75. With 15 faces the count
  allows exactly one edge per pair: 70 corners, 105 edges, genus 11. PROVED (counting only, not existence).

## 2. Descriptions I compared

| # | Description | Test | What would refute it | Result |
|---|---|---|---|---|
| A | Half-turn, one fixed face, the rest in pairs | fit a projective map | a solid without it | holds on 7 of 7, CHECKED |
| B | Along the axis, solid and empty alternate at every plane | walk along the axis | two solid or two empty intervals in a row | holds on 7 of 7, CHECKED |
| C | Monotone set of cells without majority corners | all cells and corners | one violation | PROVED, 0 violations |
| D | Solid cells lie only on levels (n+1)/2, +1, +2 | count positive planes | a solid cell on another level | holds on 7 of 7, CHECKED; for 15 (levels 8, 9, 10) GUESS |
| E | Weighted vote: solid where a weighted sum of signs is large | linear program | no exact weights exist | REFUTED on 7 of 7 |
| F | Growth: a larger solid contains the planes of a smaller one | search all sets of 3 pairs + fixed face | an 11-face solid with no such set | not refuted, but weak |
| G | A hidden rotation of the pairs (order 3 or 5) | symmetries of the surface | surface symmetry group too small | REFUTED for 11 faces |

Notes:

* **B, for the economical case.** If a swapped pair has one common edge, the half-turn maps that edge to itself, so the axis
  crosses it. The fixed face is a disk turned onto itself, so the axis crosses it too. With k pairs there are k + 1
  crossings, and this number must be even. So k is odd and n = 3, 7, 11, 15, ... PROVED.
* **F.** 12 of the 50 sets of "3 pairs + fixed face" inside the 11-face solids carry a 7-face solid (24 %); each solid
  has 2 or 3. Random half-turn sets of 7 planes do so in 10 % of cases. Adding two random pairs to 7-face planes gave no
  11-face solid in 5,000 trials.

I chose A + B + C. D is not used in the final search, so the result does not depend on it.

### Why C is true (PROVED)

* A face is one connected polygon. If the solid changed sides between two neighbouring parts of a face, the solid would
  occupy two opposite quadrants at the edge between them, and the surface would not be simple there. So each face has
  the solid on one fixed side, and stepping to the positive side of a plane never leaves the solid.
* At a corner of three planes there are 18 monotone patterns that are neither empty nor full. Only "at least two of three
  signs positive" fails to be a simple corner of degree 0, 2 or 3.

## 3. The construction for 15 faces

**Planes.** Two general planes and one plane perpendicular to a half-turn axis, each with all its images under D3.
This gives 6 + 6 + 3 = 15 planes. After removing scale changes, 5 free numbers remain.

**Why it fits (PROVED).**
* A plane that a half-turn maps to itself with the same solid side is perpendicular to the axis. Two such planes are
  parallel and cannot touch, and the number of faces is odd, so each half-turn keeps exactly one face.
* The three half-turns therefore keep three faces that form one orbit. Planes perpendicular to the threefold axis come in
  parallel pairs and are excluded. All other orbits have 6 planes, so n = 6a + 3. This excludes 7 and 11.
* If every swapped pair crosses its axis as in B, a must be even. The first cases are then 3 and 15.
* For the economical surface (genus 11) the counts also agree: the threefold axis must cross the surface 4 times, and the
  surface divided by D3 is a sphere.

**Search.** Take a plane set, require alternation on the half-turn axis, then decide the remaining cells exhaustively
with rule C, "every two faces touch" and "every face is one disk". Plane sets with equal cell structure are merged by a
64-bit hash. The cheapest test is one plane set: about 1 ms.

**Result.** No solid. No choice of cells passed all rules on any of the 405,950 classes, and no search was cut short.

**Checks of the search program (CHECKED).**
* 4,000 random sets of 7 planes: the program and `tool/solids7` + `tool/check.py` agree on all 49 sets with a bounded solid.
* It finds 11-face solids on the planes of a, b, d and e, and `tool/check.py` accepts all 30 hits. It does not find
  c, which was not bounded in any symmetric position I tried.
* `tool/solids15` was run to the end on 235 of the D3 plane sets (threefold rotation imposed) and also found nothing.
* There is no known D3 solid to test the D3 part itself. This is the weakest point of the check.

## 4. What the negative result does not cover

* **Solids that are bounded only after a non-symmetric projective change.** This matters: in the 7-plane comparison the
  supplied tool found 337 solids and only 49 were bounded in symmetric coordinates. Solid c is also of this kind.
* Solids in which a swapped pair touches only away from the axis (an even number of common edges).
* Very small regions of plane sets. About 4 % of random plane sets were still new at the end, and rare ones may never
  have been drawn.
* Other forms of symmetry, and solids with only the half-turn.

## 5. Tried and dropped

* **Annealing planes and cells together, 11 faces, half-turn only.** It finds 7-face solids in milliseconds (20 of 20
  accepted by `check.py`) but never found an 11-face solid; the best runs stop one mirrored defect short. So a miss by
  this method says nothing about existence.
* **The same for 15 faces with D3.** Within seconds all 105 pairs touch and all corners are valid, but six faces are in
  two pieces. In other runs all faces have the right count, but six corners are bad. The last defect never disappeared.
* **Repairing those near-solutions with only the half-turn.** No improvement in 14 runs.
* **Exhaustive search on the near-solution planes.** 75 + 150 plane sets, no solid.
* **Growing 11 to 15 with the old planes held fixed.** Worse than random starts.
* **Exact search with only the half-turn.** 11 faces: about 2,000 classes per second, 109,521 classes, no solid. This is
  the base rate: 11-face solids exist, yet random planes do not show them. 15 faces: only about 15 per second.

## 6. Next step

1. Repeat the D3 search without requiring boundedness in symmetric coordinates. This closes the largest gap and still has
   5 free numbers. `tool/solids15` can already do it at about 0.2 to 0.4 s per plane set, or about 30 hours for the
   classes seen here; a faster program needs a version of rule C that allows the sides to change at infinity.
2. If that is also empty, drop D3 and use the half-turn alone (15 free numbers). First make the method find an 11-face
   solid from random planes. Without that control a negative answer for 15 faces means little.

## 7. Conduct

* Time: about 50 minutes, one computing process at a time. Only this folder was used, plus the Python named in README.md.
* My context contained the user's general working rules and a short message from another session that named a folder about
  12-faced polyhedra. I did not open or use anything from there.
* Files in `work/`: `enum3.cpp` (final search), `final.txt` and `final.err` (its output), `cmp.py` (comparison with the
  tool), `mono.py` (rule C), `look.py`, `norm.py`, `iso.py`, `axis.py`, `vote.py` (descriptions), `joint.cpp` and `d3.cpp`
  (annealing), `exh.py` and `settle.py` (runs of the supplied tool).
* Repeat the final test: `CLASS=1 work/enum3 560 2026 0 1` (seconds, seed, node limit, random walk on).
