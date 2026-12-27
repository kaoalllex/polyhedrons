# The day of 2026-12-27: maps, handles and growth

One AI session, after a word of the owner: look at every moment when a new solid was found, see what helped, repeat it. What had helped each time was a new program, a restriction taken away or a view without our ideas, and the first hit came within hours. So this day built new programs. All searches here use a half-turn unless said otherwise. **No new solid with 13 or 15 faces.**

**In short.**

* **15 faces, 17 holes, 103 of 105 pairs share an edge** ([planes and map](fifteen-103-of-105.json), EXACT; before today 101). A closed polyhedron without self-intersection, not a solution.
* **12 faces, 6 holes, 62 of 66 pairs share an edge** ([planes and map](twelve-62-of-66.json), EXACT; [in 3D](https://kaoalllex.github.io/polyhedrons/#lab_12_genus6_62pairs), [two shapes for the eye](../../witnesses/README.md#near-miss-with-12-faces-and-6-holes-provenance-and-scope)). All twelve faces are 11-gons, so every number is that of the strict 12-face problem; 58 pairs share one edge, 4 pairs two, 4 pairs none. Not a solution either. The best partial solid before had 3 holes and 48 pairs.
* **What the three long faces of the beam look like** is the same in all known solids with 11 faces. As a guide for the search it led to the first line within minutes.
* **How many different maps does a search meet at each number of missing pairs?** This count says after minutes whether a start is promising and when a region is exhausted.
* **[One formula](#one-formula-for-all-face-maps) for all face maps with a half-turn** finds the solids with 7 and 8 faces from nothing. It says that no full solid shares four chosen face outlines with two of the three best maps with 15 faces, and it finds the solid with 16 faces from the outlines of six of them.
* **[A walk through sign tables](#a-walk-through-sign-tables-with-faces-that-may-fall-into-pieces)** in which a face may fall into pieces for a while: new maps with 15 faces and one missing orbit, seven in all now.
* 13 faces with 8 holes and a threefold axis: none of the 2,629 maps has planes (UNSAT-SOLVER).

## Has this map planes? An answer in seconds

[`oracle.hpp`](oracle.hpp) takes a face map (for every face the cyclic list of its neighbours) and asks CaDiCaL for signs of all determinants of four planes, with the rules of [`code/omsat.py`](../../code/omsat.py) in the form for repeated edges, merged by a symmetry. SAT gives signs only, planes still have to be found. UNSAT is UNSAT-SOLVER and holds for this map and this symmetry.

| Faces | Symmetry | Time for one map |
|---|---|---|
| 11, 12 | half-turn | 0.05 to 0.3 s |
| 13 | threefold axis | 0.1 to 5 s |
| 15, 16 | half-turn | 2 to 3 s |
| 14 | none | 9 to 62 s |

**Near a known near-solid it is 20 to 100 times faster** ([`forced.hpp`](forced.hpp)). A handle can be taken off a polyhedron without harm to the rest, so every set of planes for the map with the handle is one for the map without it. The signs that the near-solid forces are therefore computed once (0.3 s for 11 faces, 3 s for 15) and are constants in all later tests. With 11 faces about 55 % of the signs are forced and a test costs 0.008 s; with 15 faces 67 % in the old family of near-solids and 0.03 s.

## A census of maps

[`symcount.cpp`](symcount.cpp) walks through all maps with a symmetry in which every two faces touch, [`decide.cpp`](decide.cpp) asks the oracle for each.

| Faces, holes | Symmetry | Maps | With signs |
|---|---|---|---|
| 7, 1 | half-turn, 3 edges on the axis | 1 | 1, the solid of Szilassi |
| 8, 3 | half-turn, 4 edges on the axis | 756 | **2, the solids of Röst and Vígh and of Mizhaev** |
| 13, 8 | threefold axis, 3 corners on it | 2,629 | **0** |

The number of maps comes from a walk that no longer finds new ones (8 faces: 447,319 and 543,026 samples with the same 756; 13 faces: two counts with the same 2,629), so it is NUMERICAL. The line with 8 faces is the control. 13 faces with a threefold axis and 9 holes have about 820,000 maps, 12 faces with a half-turn and 7 holes about 172,000, half of them open after 20,000 conflicts: not done.

## Handles

* **Bar**: three planes p, q, r make a prism between two faces s and t. One hole, six edges and four corners more.
* **Tube** (found by Codex in the blind session below): the tetrahedron of four planes a, b, c, d joins an edge ab with an edge cd. Also one hole, six edges, four corners.

[`peel.cpp`](peel.cpp) takes them off the known solids, one pair of images after the other, and asks the oracle each time. Nearly all maps on the way have signs.

| Solid | Edges | Goes down to |
|---|---|---|
| Mizhaev, 8 faces | 36, 24, 12 | **two tetrahedra**, joined by 4 bars |
| P1 (by fransys-code), 12 faces | 96, 84, 72, 60, 48, 36, 24 | **a truncated tetrahedron and a tetrahedron**, joined by 12 bars |
| P2, 12 faces | 96 to 48 | 12 faces, 3 holes |
| 11 faces, 4 maps | 75, 63, 51, 39 | 2 holes |
| 12 faces, 8 holes | 78, 66, 54 | 4 holes |

The way back works for 8 faces: from two tetrahedra, on the second level 252 maps, one with signs, the map of Mizhaev's solid.

**The last handle.** Each of the four known maps with 11 faces is a near-solid with 63 edges that misses one or two orbits of pairs, plus one pair of handles. [`repair.cpp`](repair.cpp) puts every possible pair of handles into a near-solid and asks the oracle.

| Near-solids | Full maps | With signs |
|---|---|---|
| 11 faces, five opened solids (control) | 739 | **all 4 known maps**, one of them not among the opened |
| 11 faces, 279 from random planes | 19,223 (bars only) | 1, known |
| 11 faces, 45 from walks in the hub, two core-minutes with the walk | 4,392 | 2, known |
| 11 faces, 93 grown from 7 faces, three core-minutes with the growth | 7,738 | **all 4 known maps** |
| 13 faces, threefold axis, 2 with one missing orbit and 251 with three | 1,869 | 0 |
| 13 faces, half-turn, 2 | 160 | 0 |
| 15 faces, 56 near the solid with 101 of 105 pairs | 3,240 | 0 |

Only near-solids that miss one or two orbits are of use. In those with more, and in the rigid ones, no handle fits at all, not even one that repairs a part (0 of about 20,000).


## Growth: a known solid and new planes in general position

[`grow.cpp`](grow.cpp) takes the planes of a known solid, adds new ones anywhere (last night they were thin sheets next to old planes) and walks over their positions, led by the least number of missing pair orbits. Two changes made it strong:

* **Good states are shared.** A start and all that grows from it is a family. States that reach a new low go into a common pool, and new walks begin there, families that were tried often less so. Of every level about half of the families reach the next one, so the price of a solid can be read off early.
* **The old planes stay fixed.** The new planes of 8 to 11 and of 12 to 15 are a pair and the kept plane, a **beam** with three sides across the axis: four numbers. This is the form of [E-261225-01](../../experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md) (105 core-hours, no solid), but without its filter of balanced planes and with shared states.

| Way | Result (one core) |
|---|---|
| 7 to 11, single walks for 60 s, then the last handle for two core-minutes | all 4 known maps |
| 7 to 11, shared states | first solid after 18 s |
| 8 to 11, planes fixed, eight planes of the right type | first solid after 16 s, 2 of 37 families |
| 8 to 11, the same for the three other types | none in 40 to 60 s |
| 8 to 11 without symmetry (control for 13 = 10 + 3) | none in 15 core-minutes, lowest 3 missing pairs |

## What the beam looks like

In all 30 known solids with 11 faces the three long faces of the beam have nearly the same outline ([`outline.cpp`](outline.cpp)). X is the kept face, Y and y are images of each other, P Q the inner planes, R S the outer ones, small letters are images; neighbours in order around the face:

| Faces | X | Y |
|---|---|---|
| 7 | Q P **y** q p **Y** | P Q q **X** p **y** |
| 11 | P Q **Y** S (p) R **y** p q **y** s (P) r **Y** | R p P S **X** Q q s r P **X** r **y** |

X is a strip between Y and y. With 7 faces it has no notch, with 11 faces one on each side, between P and Q. A notch is a layer between two planes: X stops there and Y runs on through the slit. The guess (CONJECTURE) was that 15 faces have two notches, so three edges X-Y and one edge Y-y.

**As a guide it paid at once.** Walks led by missing pairs alone always ended in the same dead end, a map with 129 edges that four independent families reached. With two extra points of cost for every edge X-Y that is short of three, the walks passed through other maps, and after about five minutes on 8 cores a state with one missing orbit was there. In the end the best maps do not keep to the guess: X has one notch there and longer ends. So it is a way out of a dead end, not a law.

## 15 faces: how far it came

Growth from solids with 12 faces and a beam, number of families that reached at most so many missing orbits (NUMERICAL):

| Run | Core-minutes | Families | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|---|
| all planes move, 64 known starts and 30 with 11 faces | 232 | 406 | 41 | 19 | 7 | 0 | 0 |
| old planes fixed, all 5,188 classes of twelve planes with a solid | 104 | 560 | 52 | 16 | 4 | 0 | 0 |
| the same, only the 796 classes with 8 or 10 holes, continued from the row above | 253 | 1,835 | 236 | 87 | 21 | 6 | 0 |
| all states so far, then the guide of the last section, then without it | about 300 | | | | | 16 | **2** |
| the 4,403 classes with 10 or 11 holes, with the guide and without it side by side | 160 | 352 | 27 | 10 | 3 | 0 | 0 |

* A class: two types of twelve planes whose fifteen subsets of eight planes agree. The types are those that single steps from solid to solid reach from the 64 known ones ([`types.cpp`](types.cpp)); the list with 11 holes is not complete.
* **What is missing.** In the three best maps the kept face X, or Y, misses one single plane and its image; everything else is complete. In many states on the way all twelve old planes touch each other, X touches all, and only Y lacks four or five.
* **The old planes must move at the end.** With fixed old planes the walks stop in the dead end; with moving ones it opened from 2 missing orbits to 1.
* **The last handle does not fit**: 2,700 maps around the best three, none has signs. Taking a pair of handles off first and putting it back in another way: 573 maps without signs, 330 open.

## How many maps are there at each level?

Different face maps, up to names and mirror images, that the searches met at each number of missing orbits ([`iso.cpp`](iso.cpp)); in brackets how often maps of this level were met (NUMERICAL):

| Search | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 11 faces from the right two types of eight planes, 4 core-minutes | 2 (2) | 11 (25) | 105 (347) | 302 (858) |
| 11 faces from the two other types, 1 core-minute | 0 | 0 | 31 (39) | 92 (143) |
| 15 faces, all runs of the day | 0 | 3 (41) | 10 (162) | 83 (862) |
| 12 faces, at most 8 holes, 26 core-minutes | 0 | 3 (6) | 212 (676) | 1,020 (2,170) |
| 12 faces, at most 7 holes, 26 core-minutes | 0 | 0 | 20 (92) | 203 (622) |

Two uses. A start that leads to a solid shows maps with one missing orbit early. And when every map of a level has been met many times, a longer run of the same kind brings nothing: this holds for 15 faces from solids with 12 faces and 8 holes.

## One formula for all face maps

[`onemap.py`](onemap.py) writes one formula in which the face map itself is unknown. For every possible edge (faces a and b meet between the corners a b c and a b d) there is a variable, for every four planes a sign, all merged by the half-turn. The conditions: every two faces share an edge; every corner has its three edges and is used once; the signs are an oriented matroid; through a point of three planes that is no corner at most one of the three lines has an edge; at a corner the three folds fit together. [`onemap.cpp`](onemap.cpp) refuses maps in which a face falls into several rings, one after the other. The number of holes is free. The idea is of a blind session (Codex) that asked why the best maps with 15 faces cannot be completed; the program was written anew for every n. SAT is a map with signs, UNSAT is UNSAT-SOLVER.

**It loses no solid that we know**: 584 real solids satisfy it, all that were tried (7, 8, 11, 12, 15 and 16 faces; those with missing pairs without the first condition).

| Faces | Given | Answer |
|---|---|---|
| 5, 6 | nothing | none, 0.1 s |
| 7 | nothing | the solid of Szilassi, 0.2 s |
| 8 | nothing | 36 edges, 3 holes, 1 to 6 s |
| 9 | the kept face meets each other face once | open after 15 min |
| 11 | the outline of the kept face | open after 15 min |
| 11 | the outlines of 4 of the 11 faces | the known solid, 1 s |
| 15 | the outlines of the faces 2, 3, 12, 13 of the solid with 103 of 105 pairs | **none, 27 s** |

**Dead ends.** The last line says: no solid with 15 pairwise adjacent faces and a half-turn, with any number of holes, has these four outlines. The same holds for the second of the three best maps; for the third the formula was still open after 80 s, and the program of Codex excludes it with the outlines of the faces 4, 5, 6, 7. So the last pair is not what is wrong with these maps.

**How much must be known?** ([`guesses.py`](guesses.py), [`invent.cpp`](invent.cpp)) Take a known solid, write the outlines of a few faces into the formula and let the solver choose all others. Every try starts afresh.

| Solid | Outlines given | Kissat | CaDiCaL |
|---|---|---|---|
| 16 faces, half-turn | 3 of 8 orbits | **3 to 7 s**, 8 of 8 | 2 to 45 s, 7 of 8 |
| | 2 of 8 orbits | 62 to 91 s, 3 of 8 in 95 s | |
| 11 faces, half-turn, 4 maps | 2 of 6 orbits | | 0.2 to 17 s, 60 of 60 |
| | 1 of 6 orbits | 6 to 13 s, 3 of 12 in 50 s | 15 to 34 s, 4 of 16 in 45 s |
| 14 faces, no symmetry | 7 of 14 faces | | 4 s |
| | 5 of 14 faces | | 102 s |
| 10 faces, no symmetry | 3 of 10 faces | | 18 s |

So a quarter to a third of the outlines is enough, with a half-turn or without. A right guess is confirmed within seconds or a few minutes; what stays open for longer is probably wrong. This turns the search for 13 and 15 faces into guessing a few outlines, many guesses of less than a minute each. The guess has to be written into the formula as facts; handed over as assumptions it costs the solver five to twenty times as long.

**Near-solids as guesses.** Only a face that touches all others can keep its outline, so a near-solid gives few guesses; the same guess is tried once.

| From | Kept | Guesses | Refused | Open | Found |
|---|---|---|---|---|---|
| 255 near-solids with 11 faces, at most 3 missing orbits (control) | 3 or 4 of 6 orbits | 100 | 100 | 0 | 0 |
| | 2 of 6 | 336 | 264 | 71 | **1** |
| 14 maps with 12 faces, two swapped faces made one (control) | 2, 3 or 4 of 6 | 121 | 121 | 0 | 0 |
| 318 near-solids with 15 faces, at most 4 missing orbits | 5 or 6 of 8 | 58 | 58 | 0 | 0 |
| | 4 of 8 | 213 | 210 | 3 | 0 |
| the 7 best of them, half-turn given up | 11 or 12 of 15 faces | 67 | 65 | 2 | 0 |
| 5 near-solids with 13 faces, at most 4 missing pairs, no symmetry | 6 or 7 of 13 faces | 40 | 3 | 37 | 0 |

## A walk through sign tables, with faces that may fall into pieces

The second blind session, an hour long, saw only the near-solids and the checkers. Its main tool is [`blind/signwalk.cpp`](blind/signwalk.cpp): it carries a solid through sign tables with a half-turn and changes one sign and its image at a time, about 3.5 million tries a second. **A face may fall into several polygons**, at a price that goes up in every cycle of six seconds. My searches never allowed that. Start states come from [`blind/flips.cpp`](blind/flips.cpp). It finds sign tables, not planes.

* **Control with 11 faces** (repeated here): from the eight near-solids with one missing orbit, two walks of 12 s each, 3 of 16 walks end in a full solid, two of them at once. From near-solids with two or three missing orbits none of four walks of 30 s does. From a convex start it finds 8 faces in 3 s and never 11.
* **15 faces**: three new maps with one missing orbit after six minutes ([near-one-new.map](blind/near-one-new.map)), so there are six. Eight walks from all six, about 65 core-minutes so far: one more map, the same seven maps again and again, no full solid.
* **Why the best solid cannot be mended at its gap** (exact, repeated here). Along the common line of planes 4 and 14 the other planes follow in the order 11, 7, 1, 8, **12, 2**, 6, 0, 10, 13, 3, 9. Face 4 lies on it from 1 to 12, face 14 from 2 to 13, and only the empty piece from 12 to 2 parts them. To touch there the two faces need a corner of the planes 2, 12, 14. These planes have one common point, and it is already a corner of the solid.
* **All 105 pairs, but two faces in two pieces.** The walk passes through sign tables in which every two of the 15 planes share an edge, with 147 edges, 98 corners and 17 holes, but one plane and its image carry two polygons each. The same happens with 11 faces close to the full solids. For one of the tables there are [real planes](#sign-tables-with-all-105-pairs).
* **Parity.** The half-turn has an even number of fixed points on the surface: the centre of the kept face, and one for each plane that meets its image in an edge across the axis. If all seven pairs do so, the number of holes is odd; 14, 16 or 18 holes need five such pairs or one. In all 16 maps with one or two missing orbits it is seven (15 or 17 holes). With three or four missing orbits 119 of 295 maps have five, so the other kind is there, it has only never come close.

## Sign tables with all 105 pairs

**One of them has real planes** ([planes and polygons](../../witnesses/near_15_planes_105pairs.json), EXACT; [in 3D](https://kaoalllex.github.io/polyhedrons/#lab_15_planes_105pairs)): a closed solid without self-intersection, 17 holes, 98 corners, 147 edges, and every two of its 15 planes share an edge. Planes 5 and 6, images of each other, carry an 11-gon and a 6-gon each, so there are 17 faces and not 15. It is not a solution.

* **From signs to planes** ([`blind/signs-to-planes.py`](blind/signs-to-planes.py)): every determinant is linear in one plane, so one plane after the other moves by a linear programme, its image with it. The start is the nearest table of real planes; here 38 of 1,820 signs differ. The program finds planes for this table with some of its seeds. The other tables had only short tries, without success. [`blind/calm.cpp`](blind/calm.cpp) then made the shape calmer.
* **Why the two pieces cannot just be joined.** Two steps away from this table (a plane passes over a corner, twice) there is a solid in which faces 5 and 6 are whole. The bridge runs through the gap where the pieces nearly touch, and it takes the only edge that faces 5 and 15 share, and the same for 6 and 15. So it has 103 of 105 pairs, like the near miss above. One defect is traded for the other.
* **A way round?** Not on these planes: a complete search over all solids with this half-turn on the 15 planes of the file ([`onplanes.cpp`](onplanes.cpp), all 64 choices of the solid side, one program) finds none with whole faces and 103 or more of the 105 pairs.
* **Close by?** The control speaks against it: around three torn tables with 11 faces, where full solids exist, complete searches on 93,359 tables up to seven steps away ([`around.cpp`](around.cpp)) found no full solid.

    python3 signs-to-planes.py all-105-pairs.json planes.txt
    python3 ../../../verification/check_pieces.py ../../../witnesses/near_15_planes_105pairs.json

(in the folder [`blind`](blind)).

## 12 faces with 7 holes

Not found, not excluded. Growth from 8 faces with an upper limit of 7 holes stops at two missing orbits. The control with a limit of 8 holes, where a solid exists, did not find it in the same time (it came to one missing orbit), so the run says nothing about 7. A list of all maps with a half-turn is out of reach too: 172,000 were met, and of 107 tried the solver refuted 57 and left 50 open after 20,000 conflicts.

**What it brought instead**: 24 maps with 6 holes and 66 edges that miss only two orbits, so 62 of 66 pairs touch. 38 solids of this kind passed both exact checks, two of them with twelve 11-gons. None of the 24 misses only one orbit. For the strict problem 59 maps are possible, and a preprint claims that none of them has planes ([pirozhkov2026](../../literature/README.md), CLAIMED).

**From there on.** The owner asked whether these near-solids are starting points. A strict solution has no symmetry (FD5), so the formula was written without the half-turn and with a limit on the holes; `invent.cpp` kept some of the faces that touch all others (four or six of the twelve) and chose the rest (UNSAT-SOLVER):

| Kept | Choices | At most 6 holes: refused | open | At most 7 holes: refused | open |
|---|---|---|---|---|---|
| 6 of 12 faces | 5 | **5** | 0 | 0 | 5 |
| 5 of 12 faces | 30 | **30** | 0 | 0 | 30 |
| 4 of 12 faces | 94 | **93** | 1 | 0 | 94 |

So for the strict problem these near-solids are no good start: a solution shares not even four complete outlines with them, one choice left open. For 7 holes nothing is refused, there they are real starting points. After nine minutes on four cores, up to 1.6 million conflicts for a guess, the 35 guesses with five or six faces were still open and nothing was found.

**Can one pull the tips together?** The owner saw in the viewer that faces 4 and 10, which do not touch, both end in a tip at the same side. They do: both tips lie on face 11, two short edges apart, 11-3 and 11-6. Shrinking an edge to a point and opening it the other way swaps the pair that meets there. The first swap is free, faces 3 and 11 touch twice; the second gives 4-10 and takes 6-11. So this chain trades one missing pair for another. Longer chains without symmetry, eight walks of 55 s and more than two billion tries, never had fewer than four missing pairs. Rebuilding three to eight faces at once with the formula, 321 random choices with at most 6 holes, never gave fewer either. 62 of 66 is a firm local best.

Controls: the known solids with 11 faces are accepted without symmetry in 264 tries with 6 kept faces and never refused; with a limit below their number of holes they are refused, at their number they are accepted (11 faces without symmetry, 12 faces with the half-turn).

*Corrected the same day.* The first version of this page counted 22,176 refused choices for 6 of 12 faces. All but five were empty: a face that misses another one can never keep its outline.

## What sits inside a solid with 11 faces, seen again

Known since [2026-12-25](../2026-12-25-blocks/README.md) and [2026-12-26](../2026-12-26-why-the-beam-fits/README.md): 11 = 8 + 7 - 4, the beam makes the tetrahedron of the even rule into Szilassi's solid, and nine numbers describe all 12 types. The session found this again from the other end before it read those pages. What is added (NUMERICAL):

* Eight planes with a half-turn have 285 types, four of them carry a solid. **Only two of these four occur in the 30 solids with 11 faces**, the solids with 12 faces mostly contain the two others. A growth from 8 to 11 must start from the right one: first solid after 16 s, from the others none.
* The solid with 16 faces contains solids with 12 faces on 10 of 28 sets of planes and with 8 faces on 15 of 70.

**A picture with six numbers.** A plane is a point (x, s, d): it meets the three edges of the beam at the places x, (s + d)/2 and (s - d)/2, so it is 2X - dY - (2x - s)Z - s = 0 for the beam between the planes Y + Z = 1, -Y + Z = 1, Z = 0. The half-turn is (x, s, d) to (-x, -s, d). In these coordinates all 30 solids look the same: the outer quad is the inner one, **enlarged, reflected and with its sides turned over**.

* inner quad: (1, 1, -t) and (u, v, -0), outer quad: (r, q, q t) and (r u, q v, -0), with r and q nearly equal; -0 is a small negative number;
* sides: -, +, +, -.

[`zigzag.cpp`](zigzag.cpp) puts random numbers into it: 6 of 19,461 types of planes carry a solid, the first after 0.8 s. One example with whole numbers: (18, 36, 0), (25, 37, 2), (24, 49, 10), (32, 49, 1), [eleven-by-formula.json](eleven-by-formula.json). **EXACT**: both checkers pass, (V, E, F) = (50, 75, 11), genus 8. No new solid: the maps are known, and the example of 2026-12-26 has smaller numbers.

**The next quad does not follow.** With a third quad where the picture puts it the best start misses 12 orbits of pairs, hardly better than a random place.

## Evening: why the best near-solids lead nowhere, and a faster step

All numbers NUMERICAL, "refused" UNSAT-SOLVER.

* **The region of the day is nearly used up.** 64 core-minutes of growth from all its states met 37 face maps with at most three missing orbits, 33 of them known; 112 are known in all, 18 with one or two. The last pair of handles was tried in 9 of these 18: 7,563 full maps, no solution found. Correction of 2026-12-28: not all were refused. The solver stopped at 3,000 conflicts, and the number of open maps was not kept; in the same kind of run of the [evening](../2026-12-27-evening/README.md) 889 maps with 15 faces stayed open.
* **What is missing in all of them is a solid with 11 faces** ([I-261227-15](../../ideas/I-261227-15-the-missing-eleven.md)). 37 near-solids hold complete solids with 7, 8 and 12 faces, none with 11, and the solids with 11 faces have only 12 types of planes.
* **A faster step.** With 15 faces two thirds of the searches of [`grow.cpp`](grow.cpp) ended without an answer, because the solid was put together from nothing each time. Now all cells stay except those around the places where the planes changed and around the line of one missing pair (`LAYERS`, `FOCUS`), the old planes keep their type (`TYPE`), new ones start near old ones (`NEARP`). From 11 faces four missing orbits came after 6 core-minutes, before after 25 and more. Without these options the program does exactly what it did before (same states for the same seed).
* **The night** with it: [E-261227-04](../../experiments/E-261227-04-fifteen-from-eleven/PLAN.md).

| Tried | Result |
|---|---|
| Guessed outlines, 15 faces, 3 orbits of a near-solid | 437 refused, 233 open after 20 s and more, none found |
| Guessed outlines, 15 faces, 2 orbits | 9 refused, 44 open after 60 to 150 s, none found |
| 5 or 6 of 8 orbits of edges as a guess, 15 faces | 40 refused, 246 open |
| Control, 11 faces, 2 orbits of a near-solid | 1 right of 223 and 1 right of 639 guesses |
| The formula in the mode for solutions (`kissat --sat`, `cadical --sat`), 16 faces, 45 % of the edges known | about 45 s in 4 of 6 runs for one task, before 5 to 7 min; two harder tasks open after 80 s |
| The same formula, variables numbered anew, signs last | 14 to 56 s, with the first numbering open after 90 s |
| New planes thrown next to old ones, no walk, 7 to 11 | 850,000 throws, no solid; a walk needs about 5 core-minutes |
| Two sheets as a thin wedge around a line through many faces | no solid; 10 faces from 8 not even in the control |
| More weight for the pairs of the beam | helps with 11 faces, not with 15 |
| Walk through sign tables from 48 random near-solids with 11 faces, 12 s each | none complete |
| Local shape at the old corners kept as a condition | true for 12 to 16 faces (56 of 60 corners), false for 7 to 11 |

**A line through all faces.** In each of our solids with 8, 10, 12, 14 and 16 faces some straight line crosses every face; with 7 and 11 faces the most is 6 and 10, since a line meets a closed surface an even number of times. The second solid of fransys-code with 12 faces is the exception: 10.

## Without success

* **Moving planes and whole handles without a solver** (outside git): six million steps a second, yet the second pair of bars for 8 faces was never found in 150 core-seconds, the solver finds it in 252 tests.
* **Merging two swapped faces**: the solid with 12 faces and 78 edges becomes a map with 11 faces and 75 edges, as many as all known ones have. But 342 maps within three turns of an edge are all without signs.
* **A blind session** (Codex in an empty folder, only the known solids and the oracle): an exact way from the map with 7 to the map with 11 faces (one face becomes five, plus four tubes), the tubes above, and "no known solid with 12 or 14 faces becomes one with 13 or 15 by a single flat cut" (finite argument and solver, not checked by a person). Its way repeated from 11 to 15 gives 400 maps, all without signs, half of them decided here after its time was over.
* **13 faces as 10 + 3 planes without symmetry**: 20 core-minutes, at least 3 missing pairs. The control 8 + 3 = 11 did not find a solid in 15 core-minutes either.
* **Both inner solids at once.** If 15 were built like 11, it would hold a solid with 11 and one with 12 faces over eight common planes. Such sets of planes exist, 91 were glued from two lists of realizations. Walks that keep both never came below 11 missing orbits (one core, 75 s).
* **Solids with 12 faces less one plane**: 5,126 sets of eleven planes, the best with 4 missing pairs; most searches were cut short.

## Corrections made today

A review by Codex of the night's pages, checked and accepted: the gap at 10 faces is not always at an even swapped pair (7 of 123 further states), the share of searches without an answer in E-261227-02 (64.7 % for 15 faces without half-turn), a data race in [`scan.cpp`](../2026-12-24-balanced-planes/scan.cpp), and claims that went too far in [STATUS](../../STATUS.md) 3cp. All repaired in place.

## Commands

    cd research/12-faced-polyhedron/reviews/2026-12-27-day && export T=$(mktemp -d) B=../2026-12-24-balanced-planes E=../../experiments/E-261226-05-walks-in-the-hub C=PATH-TO-CADICAL
    for x in decide symcount peel repair onemap invent blind/flips; do c++ -O3 -march=native -std=c++17 -I$C/src -o $T/$(basename $x) $x.cpp $C/build/libcadical.a; done
    c++ -O3 -march=native -std=c++17 -o $T/signwalk blind/signwalk.cpp
    for x in grow zigzag types iso outline; do bash $B/cc.sh $T/$x $x.cpp 11 -I $B -I $E; done
    MAPS=$T/maps.txt $T/zigzag 1 15 5000 3 $T/solids.txt
    python3 onemap.py 8 $T/8.cnf 5 && $T/onemap $T/8.cnf $T/8.names 8 30 0 1 $T/8.map

The first line of every program says what it reads and writes. Python needs `python-sat`.
