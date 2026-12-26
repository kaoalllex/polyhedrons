# What the 20 solids with 11 faces share, and how to build 15 faces

## Main findings

1. **All 11-face solids are built around one hub point.** One plane of every pair, and the fixed plane, pass almost through
   a common point p. The mirrored planes pass through the mirrored point p'. One pair is almost doubled: planes E and
   C nearly coincide and pass p on opposite sides, with a tiny tetrahedron of the planes A, b, D, F between them.
   CHECKED on 20 of 20.
2. **This is an exact limit, not an accident.** The tetrahedron and the gap between the copies can be made 100 times
   smaller together and the solid stays. CHECKED for 10 types directly; for types 01 and 02 the recipe below gives solids
   at that small size.
3. **It gives a recipe that builds 11-face solids from 7-face solids.** 188 of 2,100 trials gave a solid (9 %), and 57 of
   2,100 (2.7 %) with much wider ranges. Random half-turn planes gave 0 in 109,521 classes (first report).
   `tool/check.py` accepted all 48 recipe solids that I passed to it. CHECKED.
4. **The same step from 11 to 15 faces found nothing** in 11,361 plane sets. One size down, the same procedure finds a
   solid in 0.3 % of trials, so about 30 hits would be expected at an equal rate. So 15 faces probably needs more than
   one more step of this kind. GUESS.

## 1. The geometry

Names: pairs A/a, B/b, C/c, D/d, E/e and the fixed plane F. Capital and small letters are swapped by the half-turn.

| Feature | Seen on | Status |
|---|---|---|
| C lies 0.05 from e (median, largest 0.16); all other pairs of planes are at least 0.5 apart | 20 of 20 | CHECKED |
| the corners AbD, AbF, ADF, bDF lie between the two copies | 20 of 20 | CHECKED |
| B and D cross the half-turn axis at almost the same point | 12 of 12 types | CHECKED |
| the planes A, D, E, F carry a 7-face solid, and so do B, D, E, F | 20 of 20 | CHECKED |
| all old planes keep their solid side when A, D, E, F grows to 11 faces | 200 of 200 plane sets | CHECKED |

(For the second face map the same planes have other names; the statements are the same.)

* **7 faces have the hub too.** When all planes are squeezed onto the hub, 96 of 97 random 7-face solids survive. Three
  random planes through a hub carry a 7-face solid in 29 % of cases, random planes in 10 %. CHECKED.
* **The hub explains why the solids looked so fragile.** In the first report a random shift of 1 % destroyed about 90 % of
  them. If the hub is kept exact, moving a plane by 5 % keeps 12 to 98 %, typically about half. CHECKED.

## 2. The old descriptions on all 20 solids

| # | Description | Result |
|---|---|---|
| A | half-turn with one fixed face | survives, 20 of 20, CHECKED |
| B | solid and empty alternate along the axis | survives, 20 of 20, CHECKED |
| C | monotone set of cells, no majority corner | survives, PROVED before; 0 violations on 20 |
| D | solid cells only on levels 6, 7, 8 | FAILS for the 8 "second" solids: they have 2 cells on level 5 |
| D' | no solid cell has more than k + 3 positive signs (k = number of pairs) | holds on 20 of 20 and on all test solids; GUESS for 15 |
| E | weighted vote of the planes | refuted before |
| F | a larger solid contains the planes of a smaller one | much stronger than I thought: always A, D, E and B, D, E |
| G | hidden rotation of the pairs | refuted: each surface has only 2 symmetries, on 20 of 20 |

* Every plane set I tried that carries an 11-face solid also carries one that uses only levels 6, 7, 8. CHECKED (257 sets).
* What would refute the hub: an 11-face solid in which no choice of one plane per pair nearly meets in a point.
* My five old files were only three types: 01, 03 and 09 (three times).

## 3. The recipe from 7 to 11

Put p = (1, 0, 1, 0) and F = (0, 0, 0, 1) in homogeneous coordinates, with the half-turn diag(-1, -1, 1, 1). A plane close to p is
(1 + o, y, -1 + o, z), where o is its small offset from p. Then:

1. E = (0, 0), D = (-1, 1), A = (a1, a2) with a1 from 2 to 66 and a2/a1 from 0.1 to 0.7. These three planes carry a 7-face
   solid.
2. Add B = (b1, 1 + d) with b1 from 0.5 to 2 and d from 0.003 to 0.1. This is a second plane of the kind of A, at the
   height of D.
3. Offsets of A, D, B: about 0.00002, with signs +, +, -.
4. Double E: E gets the offset +0.003, and its copy C the offset -0.0015 to -0.007. C is tilted by a similar small amount.

* All hits have one of the types 01, 02 and 03. No type outside your 12 appeared. CHECKED (245 plane sets).
* The ranges were read from the known solids. Without them, a blind version of the step gave 1 solid in 3,660 trials, from
  given planes A, D, E.
* A control with looser choices (random kind of new plane, any plane doubled) gave 65 solids in 21,600 trials. In all 65
  the doubled plane is E and the new plane can replace A. CHECKED.

## 4. The step from 11 to 15

**Construction.** Take an 11-face solid from the recipe. Squeeze its whole hub, copies included. Add a plane H through
the hub that can replace one old plane, so that a second 11-face solid appears. Then double one plane around the hub at
a larger scale.

**Filter.** Old planes keep their solid side only if a new plane crosses the axis in the old gap, or both new planes lie in
the same interval. The matching rule from 7 to 11 holds on 67 of 67 solids. GUESS for 15.

**Cheapest test.** One plane set: about 0.1 s. Two runs, 9 and 8 minutes:

| Run | New plane H can replace | Useful H | Plane sets | Solids |
|---|---|---|---|---|
| 1 | mostly A or B | 273 | 4,700 | 0 |
| 2 | mostly D, also C and E | 274 | 6,661 | 0 |
| control, 7 to 11 | mostly A | 1,200 | 21,600 | 65 |

No search was cut short at the last stage; a few sets of the final batch may have been skipped when time ran out.

**How exact is the test?** My solver (`work/proj.cpp`) gives the same number of solids as the supplied tools on 3,000 sets of
7 planes (255 solids) and 140 sets of 11 planes (530 solids), also for solids not bounded in symmetric coordinates. For
15 planes I also used D' and the matching lower limit. These limits lost none of 255 plane sets with 7 and 57 with 11
planes, but they are not proved for 15.

**What the negative result does not cover:** solids that break the level limits, bases of types 04 to 12, a hub whose two
steps have similar size, and two hubs. The expected number of hits assumes the 7 to 11 rate, which may not carry over.

## 5. Tried and dropped

* **Shrinking only the gap between the copies.** The solid is lost, because the small tetrahedron must shrink as well.
  This is how I found the second scale.
* **Random planes through a hub, without the other conditions.** 0 solids in about 180,000 plane sets with 11 planes. The
  hub alone is not enough.
* **H at the height of E and C.** It looked like the natural next step, but such a plane never replaced an old one in
  about 270 tries.
* **Guided walk** that lowers the number of face pairs without contact. From 7 to 11 it stopped at 4 to 17 missing
  pairs, at 15 planes at 36 or worse.
* **Predicting the large solid cell by cell from the 7-face solids inside it.** Only one weak rule held.
* **Plain exhaustive search at 15 planes.** Too slow, more than 200,000 steps per plane set. A SAT solver with the level
  limits needs about 0.15 s.

## 6. Next step

1. Find a proof or a counterexample for the level limit D'. It makes the search hundreds of times faster, so it matters
   most whether it is true.
2. Study the limit itself. In the limit, the outer part (planes exactly through p and p') and the small part at p separate. Solving
   the two parts one after the other would replace random trials by a finite list, first for 11 faces (it should return
   exactly the 12 types), then for 15.
3. In that list, allow two doubled pairs added at once, not only one step after an 11-face solid.

## 7. Conduct

* About 60 minutes, one computing process at a time, only this folder plus the Python named in README.md. No other project
  notes were used. The earlier message from another session (see report.md) was not used either.
* Files in `work/`: `m2.py` to `m10.py` (geometry), `copyframe.py` (the copy), `recipe.py` (7 to 11), `exact.py` (exact check),
  `types.py` (types), `all20.py` (old descriptions), `proj.cpp` and `satp.py` (solvers), `cmpp.py` (comparison with the tools),
  `to15.py`, `to15b.py` (11 to 15), `control.py` (control), `final15.txt`, `final15b.txt` (output).
* Repeat: `recipe.py 14 1 narrow`, `control.py 50 1`, `to15.py 530 2027 3`, `to15b.py 500 3031 3`.
