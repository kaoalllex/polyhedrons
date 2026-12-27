# The evening and night of 2026-12-27: water, foam, shape, starts

Work of a second session beside the lab session of the week plan, started by questions of the owner. Everything here is exploratory and NUMERICAL unless a label says more. Nothing excludes a solid with 15 faces. The night growth is the other session's: [E-261227-04](../../experiments/E-261227-04-fifteen-from-eleven/PLAN.md).

## For the strategy review, in short

0. **The number of missing pairs is a poor guide** ([measured with 11 faces](#how-far-is-a-near-solid-from-a-full-one)): a near-solid with one missing orbit is usually as far from every full solid as one with eight. The number of edges tells more: the near ones have 12 or 24 edges fewer than the full solid. The night was changed because of this.
1. **A complete solid need not be built around a tetrahedron** (STATUS FD16, EXACT). Three of the 64 solids with 12 faces of E-261226-04 have no [core](../../ideas/I-261223-16-core-tetrahedron.md); one is a [witness](../../witnesses/README.md#s1-with-12-faces-genus-10-without-a-core-provenance-and-scope) and in the viewer.
2. **What they are instead**: [two solids with 8 faces, each with its own core](#three-wedges). A guess for a rule, with a test that runs tonight.
3. **All 59 near-solids with 15 faces looked at have a core**, and 18 maps with 12 faces were never used as starts ([I-261227-12](../../ideas/I-261227-12-starts-without-a-core.md)). The other session grows from them since 20:25.
4. **Next to the near-solids with 15 faces the last pair opens only by cutting a face in two**; with 11 faces also by a swap of edges or by two more holes at once ([I-261227-10](../../ideas/I-261227-10-soap-foam.md)).
5. **The torn solid with all 105 pairs**: within 12 cells no solid has plane 5 whole and three or fewer missing pairs, with or without symmetry (UNSAT-SOLVER, [I-261227-06](../../ideas/I-261227-06-water-on-a-torn-face.md)).
6. **Electric resistance foresees nothing** ([I-261227-07](../../ideas/I-261227-07-electric-current.md)); balance of forces (08), hot and cold copies (09), rising water level (11) are untried.

## Three wedges

[`halves.py`](halves.py) looks for solids with 8 faces and the half-turn on every four of the six pairs of planes (complete search on these planes, [`onplanes8.cpp`](onplanes8.cpp)).

| Solid with 12 faces | Solids with 8 faces inside | Their cores | Number of solids |
|---|---|---|---|
| **no core** | 2 | 2 different | 3 |
| one core | 2 | 2 different | 17 |
| one core | 2 | the same | 2 |
| one core | 3 | 3 different | 25 |
| one core | 6 | 3 different | 10 |
| one core | 1 | 1 | 4 |
| one core | none | | 3 |

In each of the three solids without a core the two inner solids share four planes, 8 + 8 - 4 = 12, and their two tetrahedra share one pair of planes. So there are three wedges: one common to both, and one more on each side. This is what one sees in the viewer. With a core the tetrahedron of one inner solid is the core of the whole in the two cases looked at (lines 1 and 5), and without a core neither is.

**Guess** (CONJECTURE): the next member has 16 faces, three inner solids in a chain or around one common wedge, 12 + 8 - 4. **Test**: growth of 12 + 4 planes from these three solids, against three solids with a core; then `cores` on what comes out.

## Runs

| Run | Cores, time | Result |
|---|---|---|
| 12 + 3 planes from the three solids without a core, old `grow.cpp` | 1 core, 20:12 to 20:48, cut short when the night began | 3 maps with 3 missing orbits, 1 with 4 |
| the same from three with a core | the same | 3 maps with 3, 6 with 4: no difference that counts |
| 8 + 4 planes, new `grow.cpp`, from the six solids with 8 faces inside the three without a core | 1 core, 25 s | **2 full solids with 12 faces, both without a core** (read from the cells; no exact check yet) |
| two more holes for near-solids with 15 faces ([`repair.cpp`](../2026-12-27-day/repair.cpp)); control with 11 faces passed (2 full maps, 5 s) | 3 cores, 2 min | 3,032 more full maps refuted (UNSAT-SOLVER), none left |
| 12 + 4 planes, 16 faces, new program, from the three without a core | 51 core-minutes, 20:49 to 21:29 | no solid; 2 maps with 2 missing orbits, 102 with 3. The comparison run from solids with a core was stopped when the night began, so this says nothing about the guess yet |
| the same in pieces of 4 minutes, from both kinds of solids, whenever the loop below is idle | the same core, `overnight/work/evening-2026-12-27/fill.sh` | running; `grow/fill.log` there |
| the last step for every new near-solid of the night, `overnight/work/evening-2026-12-27/hand/loop.sh` | 1 core, 21:29 to 07:30 | running; `loop.log` there, a hit would be in `full15.map` |

## How far is a near-solid from a full one?

Asked by the other session, answered with 11 faces, where the 12 full types are known. Data: the control of the night, growth from 7 faces, 1,622 families, 11,254 states (NUMERICAL). Distance: the number of sign orbits (of 170) in which a state differs from the nearest full type, over all names of the planes and the mirror image, the solid on the same sides ([`distance.cpp`](distance.cpp)). It is a lower bound for the number of planes that must pass over corners. Control: the program finds 12 types in the list, and full states are at distance 0.

| Missing orbits | States | 10 % | Middle | 90 % |
|---|---|---|---|---|
| 1 | 102 | 25 | 38 | 45 |
| 2 | 1,806 | 27 | 39 | 45 |
| 4 | 2,280 | 30 | 41 | 48 |
| 8 | 804 | 31 | 42 | 50 |

* **Going down in missing pairs does not bring a state closer.** The five families that reached a full solid were close early: 19 at four missing orbits, against 41 for the others.
* **The number of edges is a ladder of 12.** The full solids have 75 edges. All 62 states with one or two missing orbits that are close (12 or less) have 63; of 738 with another number none is close. At three and four missing orbits the close ones have 51 or 63, three have 57. One step is one orbit of two more holes.
* **The last step agrees** ([`repair.cpp`](../2026-12-27-day/repair.cpp), maps different up to names and mirror image): maps with 63 edges give a full solid from 20 with one missing orbit 4 times, from 60 with two 2 times, from 60 with three never. **These six hits are all four known maps with 11 faces.** Every other class gives none: 75 edges (13 maps), 69 (41), 57 (7), 51 (28).
* **One rung lower** the same step, with one missing orbit allowed, gave nothing: 1,669 maps from 11 near-solids with 51 edges. Too few to judge, under one in a hundred of such states is close.
* **Seen at the start**: easy starts are worse. Families that begin with nine or more missing orbits come close in 7.6 % of cases, with six or fewer in 1.7 %.
* **Order on the axis**: in all twelve types the two pairs of planes added to a solid with 7 faces are never neighbours on the axis. This is **no general rule**: with 12 and 16 faces they often are. For 15 it is an analogy.
* **Which pair is missing does not matter**, more solids with 8 faces inside go with a smaller distance (middle 40, 37, 31, 23 for none, one, two, three).

**For 15 faces** (CONJECTURE): the number of edges E of a full solid is unknown, but its neighbours should have E - 12. If E is 153, the maps with one missing orbit and 141 edges are the last rung, and about one in five should have been completed; so far none was. If E is 141, those maps are dead ends and maps with 129 edges matter.

## Code review for the night program

The faster search of the other session was read here at the request of the owner (snapshot of 21:00, not run). The falling bound inside the recursion is sound: it only gets tighter, and every child checks it again. Two findings, both repaired by the other session before 21:23 (commit 490bc49a): a state in which a full search had found a good solid was closed for later walks, and counting bits of 192-bit words shifted by the full width, harmless so far.

## Commands

    B=../2026-12-24-balanced-planes E=../../experiments/E-261226-05-walks-in-the-hub D=../2026-12-27-day
    bash $B/cc.sh /tmp/on8 onplanes8.cpp 8 -I $D -I $B -I $E && python3 halves.py /tmp/on8
