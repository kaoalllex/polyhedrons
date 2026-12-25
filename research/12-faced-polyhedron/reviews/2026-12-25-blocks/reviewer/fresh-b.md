> Report of an AI session that got the known solids and a tool, but none of our ideas (2026-12-25). Unchanged; its scripts were not kept. What we took from it is on the [page of this folder](../README.md).

# Construction and search: report of the second look (folder `b`)

**No solid with 13, 15 or another new odd number of faces was found.**
**None of my generators passed the control you asked for:** none made a solid with 11 faces from solids with at most 10 faces or from nothing.
The 20-minute search on 13 used a step that had passed only a weaker control (10 faces from a known 8-face base). It has little weight.
Work took about 2.5 hours instead of 60 to 90 minutes, and for some 20 minutes a short test ran beside a background run, against your rule of one process.
The project's CLAUDE.md and memory index came with my context. I did not use their plan or status and opened nothing in the project. "Tool" is `tool/solids.py`. Times are for one core.

## What matters most

1. **Blind sampling cannot reach 11, so it cannot reach 15.** A half-turn set of 11 planes has 9 free numbers. I took 11-faces-a, redrew one group
   of numbers at a time and kept the rest. The solid survived in 0.5 %, 0.07 % (one hit in 1,500), 3.2 %, 0.4 % and 5.7 % of the draws. If the groups were
   independent, that is about 3 in 10^11. Fifteen planes have six more numbers. Only steps from known solids, or a search that also chooses the planes, have a chance.
2. **The solids with 8 and 10 faces come from thin plates, and 11 is "8 plus 3".** A *plate* is a pair of planes that can be pulled together (distance times 0.02)
   without losing the solid. The pair is then the two sides of a thin sheet.
   * Four plates in the planes of a tetrahedron give solids with 8 faces. Both files with 10 faces are such a solid with ONE plane replaced by THREE nearly equal planes.
   * 11 faces = four plates (planes 2 to 9 of the files) plus three planes (0, 1, 10). In solid b, after its planes were moved without losing the solid,
     these three bound a thin three-sided bar, the *beam*. It runs along the line where two of the plates meet (picture `spine_b.png`).

## Proved

* V = 2n - 4 + 4g, so V = 2n mod 4. (From E = 3V/2 and V - E + n = 2 - 2g.)
* **Mirror symmetry: at most 5 faces.** A face that is not perpendicular to the mirror m stays on one side of m, or it would cross its image. Take two such faces
  U, W above m. U and the image of W can only share an edge inside m, so all these planes contain one line of m. Then the edge of U and W lies on that line and is
  also an edge of their images: four faces at one edge. So there is at most one mirrored pair, and all other faces are parallel to the normal of m. The solid
  then stands over a simple polygon and each wall touches only its two neighbours, so there are at most 3 walls.
* **No point symmetry:** a plane and its image are parallel, or the plane is its own image with its sides swapped.
* **Half-turn: at most one plane is its own image, and it is perpendicular to the axis.** A plane through the axis would have its sides swapped; two perpendicular ones are parallel.
* **Rotation of order k >= 4: k divides n.** Otherwise one face lies across the axis, and it contains the axis point. The axis must leave the bounded solid elsewhere.
  It cannot do so inside another face, nor at an edge or vertex, because three faces allow no rotation of order 4 or more.
* **For odd n >= 7 all symmetries are rotations, and the group is C_k or D_k with k odd, or a half-turn.** (Two half-turns with perpendicular axes, or a turn with
  reflection, would swap the sides of the plane across the axis. One orbit alone never gives a bounded solid.)
  So 11 allows only a half-turn. 13 allows a half-turn or a 3-fold axis. 15 allows a half-turn, C3, C5, D3 or D5.

## Checked

* **The tool with a half-turn is not complete for even n.** The sign of the mirrored plane matters. On 600 random half-turn sets of 8 planes it found 5 solids when the image
  is written (-a,-b,c,d), 8 others when it is written (a,b,-c,-d), and all 13 without symmetry. Run both signs. For odd n the plane across the axis fixes the sign, so 13 and 15 are not affected.
* **The 17 files with 11 faces hold only two plane sets:** a, and b to q. The solids b to q are the 2^4 choices of four independent yes/no changes.
* **Plates.** Four random planes, each doubled: 614 of 4000 sets carry an 8-face solid with a half-turn (15 %), and 144 of 2000 without symmetry (7 %).
  Control, random planes: 8 of 2000 with a half-turn, 0 of 1000 without.
* **10 from 8.** In 10-faces-a and b, planes 1, 2, 3 can be pulled together (6 of 6 centres, factor 0.03). The pairs (4,5), (6,7), (8,9) are plates.
  12-faces-genus10 is the same step on a mirrored pair: planes 1, 2, 3 and their images. In both cases the frozen search below rebuilt the solid from the 8-face one.
* **Small solids inside.** In the 10-face solids any two of planes 0 to 3, with the other six, carry an 8-face solid (6 of 6). For 12 (genus 10), 14 and 16 faces the number of such
  8-subsets in samples of 400 agrees with the same rule. Each of the two 11-face plane sets contains exactly one 8-face solid and none with 10 faces (all subsets tried).
* **The inner 8-face solid of 11 is made of thin plates:** 40 of 40 at every thickness down to 1 %, for a and b. The 11-face solid itself is not thin. In b, seven planes can be pushed
  onto one common line (factor 0.001), but then making the other two plates half as thick destroys it (0 of 21 centres).
* **Counting.** With K = n/2, 11 of the 13 even files have V = 4 C(K,2) and genus C(K-1,2), as if every two plates were joined once. The exceptions are 12-faces-P1 and P2.
* **One plane into two (n to n+1): no hit.** 0 in 9,120 tries on 14 solids with 7 to 16 faces (11-faces-a left out: numerical failure).
* **15 planes with D5** (two free numbers): 2,171 different arrangements met in 12,000 random sets, none with a solid. Not every arrangement was met: 123 of the last 3,000 sets were still new.
  Faces made of only one or two cells of their plane were not allowed.

GUESS: a beam on K plates gives n = 2K + 3 and V = 4 C(K,2) + 8K - 6. This fits 7 (V 14) and 11 (V 50), but two points fit easily. It would mean 13 = five plates + beam
(V 74, genus 13) and 15 = six plates + beam (V 102, genus 19). Parity allows both.

## Prices and controls

| way | sets or tries | time each | hits |
|---|---|---|---|
| random half-turn planes, tool: 7 / 8 / 10 / 11 / 12 faces | 2000 each | 0.24 / 0.25 / 1.6 / 6.5 / 23 ms | 157 / 8 / 0 / 0 / 0 |
| the same: 13 / 15 faces | 300 / 20 | 0.15 / 10.8 s | 0 / 0 |
| CONTROL 11: random 8-face solid + random pair + F (plane across the axis) | 56,500 | 7.5 ms | 0 |
| CONTROL 11: planes near a tetrahedron, filtered by small solids | 102,000 drawn, 8,446 searched | 2.4 ms per draw | 0 |
| CONTROL 11: four plates + beam, filtered (shape learnt from the 11 files, planes not) | 212,860 drawn, 53,501 searched | 3.5 ms per draw | 0 |
| CONTROL 11: 7-face solid, mirrored pair into 3 + 3 | 8,840 | 6.8 ms | 0 |
| control 10: one plane into three, correct 8-face base given (from 10-faces-a / b) | 3,000 / 3,000 | 12 ms | 5 / 0 |
| control 10: the same from nothing | 8,937 | 17 ms | 0 |
| control 12: mirrored pair into 3 + 3, correct base given | 2,300 (tool), 300 (frozen) | 45 / 158 ms | 0 / 0 |
| **SEARCH 13: one plane of an 11-face solid into three** | 15,776 (all 17 files, 6 planes each) | 76 ms | **0** |
| 15: mirrored pair of an 11-face solid into 3 + 3 | 56, timing only | 0.72 s (tool: over 40 s) | 0 |

*Frozen search* (`thinsym.py`): all cells away from the split planes keep their state; a SAT solver fills the thin layers completely.
The search on 13 says only this: if some plane worked as well as the correct base of 10-faces-a does (5 in 3,000), it would have been found with chance about 2 in 3
for solid a (655 tries per plane) and 1 in 5 for a single one of b to q (123 tries per plane).

## Ideas, in the order I would try them

1. **Beam on six plates (15) or five plates (13).**
   Why: 11-faces-b has this shape, and 7-face solids can have it (131 of 2,000 random sets with five planes near one line). Parity allows 13 and 15.
   Next test: forget planes 0, 1, 10 of an 11-face solid and find them again. The hit rate is about 1 in 10^5 (product of measured factors; directly I saw 1 in 16,000), so 10 to 15 minutes per hit with the tool.
   Then 12-face solids with a half-turn as bases. This needs the frozen search in C++. At a hoped-for 10 ms, 10^5 to 10^6 beams cost 0.3 to 3 core-hours per base.
   Killed by: some hundred bases without a hit, or a proof that only two plates can cross a beam.
2. **One plane into three, with a filter first.**
   Why: this step makes 10 and 12. The filter asks that every two of the three new planes, with the other three plates, carry an 8-face solid. It passed 17 % of the tilts (small random changes of the three planes) on the correct base and kept the hit rate: 5 in 2,800 tilts with it, 5 in 3,000 without.
   Next test: the 8 planes inside the 11-face solids as a base for 10 faces. So far about 420 tilts passed and none gave 10 faces. One more core-hour decides whether they are a correct base at all.
   Killed by: no 10-face solid there after some thousand passed tilts.
3. **Merge two 11-face solids that share seven planes (7 + 4 + 4 = 15).**
   Why: the seven planes on the common line stay, and only the two crossing plates change.
   Next test: collect other plates that fit the same seven planes. I found 1 in 12,000 for b and 0 in 12,000 for a, so very roughly 90 s per find; 100 finds would cost 2 to 3 core-hours. Then try all pairs.
   Killed by: all finds lie in one small region around the known plates.
4. **Let the solver choose the planes too.**
   Unknowns: the signs of all determinants of four planes, and the cells. For 11 planes with a half-turn I estimate a few hundred thousand clauses (not built).
   Why: it is the only way here in which "no" would say something about all planes. A "yes" still needs real planes for the signs.
   Next test: 7 and 8 faces in minutes, then 11 in a night. Killed by: 11 not found in a night.
5. **15 with C5 (four numbers) or D3 (five numbers).**
   Why: few free numbers, so the family can be nearly exhausted. Next test: a faster solver; mine (`symsat.py`) needs 3 to 4 s per set. It allows many planes through one point of the axis, which the tool does not.
   There can be no 11-face control here (proved above). Killed by: the list of arrangements runs out.

## Tried and failed

* **A walk on planes and cells together, guided by the number of defects** (missing pairs, extra pieces of faces, bad vertices; `anneal.cpp`). 7 faces: about 9 hits per second.
  8 faces: 1 hit in about 150 s. 11 faces: at best 3 defects left. 15 faces: 12 left. The number of defects is a poor guide: 8-plane sets with 2 to 6 defects carry a solid in 0.6 to 2 % of cases, random ones in 0.4 %.
* **False hits.** 51 "solids" with 10 faces in 11,269 tries passed every local test but met every plane of space, so none can be made bounded. Searches in projective space must forbid this.
* **Three-fold axis with the tool:** 0 hits for 7 (85,204 sets), 10 (12,452), 12 (3,388), 13 (529) and 15 faces (31). The last two are far too few to mean anything.
* **Pulling all planes of 11-face solids to a tetrahedron:** the solid is lost before the limit.

## Scripts

`rates.py`, `cluster.py`, `plates.py`, `book.py` (hit rates); `sub.py`, `sub11.py`, `thin10.py`, `plates10.py`, `thin8.py`, `ctl12.py` (small solids, pulling together); `squeeze.py`, `limscale2.py`, `twoscale.py`, `near_b.py`,
`draw_spine.py` (shape of 11); `step3.py`, `lim11.py`, `beam11.py`, `beam11b.py`, `toolsplit.py` (failed controls); `split.py`, `split2.py`, `thinsym.py`, `lift.py`, `split_w.py`, `ctl10.py`, `ctl12t.py`, `filt.py`,
`go13.py`, `go15.py` (splitting); `platesfor.py` (idea 3); `symsat.py`, `five.py`, `d5all.py`, `symgroups.py` (rotations); `signs.py` (sign test of the tool); `anneal.cpp`, `guided.py` (walk).
