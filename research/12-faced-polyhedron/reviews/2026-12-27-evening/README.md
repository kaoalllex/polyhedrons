# The evening and night of 2026-12-27: water, foam, shape, starts

Work of a second session beside the lab session of the week plan, started by questions of the owner. Everything here is exploratory and NUMERICAL unless a label says more. Nothing excludes a solid with 15 faces. The night growth is the other session's: [E-261227-04](../../experiments/E-261227-04-fifteen-from-eleven/PLAN.md).

## For the strategy review, in short

**End of the night (07:30)**: no solid with 15 faces. The last step was tried on 145 different near-solids with one to three missing orbits: all their full maps are refuted, none open (the list has 32,527 maps, 7,563 of them from the other session; UNSAT-SOLVER; [scope](#three-new-full-maps-with-16-faces)). New: a fourth solid with 12 faces without a core (EXACT), and three full maps with 16 faces that have signs but no planes yet. The night of growth is summed up in the [conclusion of E-261227-04](../../experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md).

00. **A pattern on the axis recognises the right valley** ([231 with 7 faces, 23151 with 11, always](#the-axis-pattern)); until midnight no near-solid with 15 faces had a pattern that continues it.
0. **The number of missing pairs is a poor guide** ([measured with 11 faces](#how-far-is-a-near-solid-from-a-full-one)): a near-solid with one missing orbit is usually as far from every full solid as one with eight. The number of edges tells more: the near ones have 12 or 24 edges fewer than the full solid. The night was changed because of this.
1. **A complete solid need not be built around a tetrahedron** (STATUS FD16, EXACT). Three of the 64 solids with 12 faces of E-261226-04 have no [core](../../ideas/I-261223-16-core-tetrahedron.md); one is a [witness](../../witnesses/README.md#s1-with-12-faces-genus-10-without-a-core-provenance-and-scope) and in the viewer.
2. **What they are instead**: [two solids with 8 faces, each with its own core](#three-wedges). A guess for a rule: the next one has 16 faces. Not decided: the 13 new solids with 16 faces of the night all have exactly one core (EXACT), but none of them was grown for this; the three full maps below were, and wait for planes.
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
| 8 + 4 planes, new `grow.cpp`, from the six solids with 8 faces inside the three without a core | 1 core, 25 s | **2 full solids with 12 faces, both without a core**, 10 holes, one and the same face map, not among the 31 maps of the 64 solids ([file](no-core-12-from-8-and-4.json); EXACT: `--all-pairs` and the check from cells) |
| two more holes for near-solids with 15 faces ([`repair.cpp`](../2026-12-27-day/repair.cpp)); control with 11 faces passed (2 full maps, 5 s) | 3 cores, 2 min | 3,032 more full maps refuted (UNSAT-SOLVER), no full map with signs. Its log was not kept, so the number left open is not known; the same near-solids went first into the loop below |
| 12 + 4 planes, 16 faces, new program, from the three without a core | 51 core-minutes, 20:49 to 21:29 | no solid; 2 maps with 2 missing orbits, 102 with 3. The comparison run from solids with a core was stopped when the night began, so this says nothing about the guess yet |
| the same in pieces of 4 minutes, from both kinds of solids, whenever the loop below is idle | the same core, `overnight/work/evening-2026-12-27/fill.sh` | stopped at 00:21 for the 889 undecided maps with 15 faces; no solid, three full maps (below); `grow/fill.log` there |
| the last step for every new near-solid of the night, `overnight/work/evening-2026-12-27/hand/loop.sh` | 1 core, 21:29 to 02:57 | no full map; joined into `hand/all/all.sh` (below) |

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

**For 15 faces** (CONJECTURE): the number of edges E of a full solid is unknown, but its neighbours should have E - 12. If E is 153, the maps with one missing orbit and 141 edges are the last rung, and about one in five should have been completed; none was ([below](#three-new-full-maps-with-16-faces)). This is weak evidence against 153: the states with one missing orbit seen until midnight all have one axis pattern, so they count as about one try, not as many. If E is 141, those maps are dead ends and maps with 129 edges matter.

## The axis pattern

The other session joined the ladder of edges with the theorem on parity: in all known solids with 7, 8, 11 and 16 faces the edge of every pair p, p' crosses the axis (with 12 faces in 56 of 64). What follows from this is proved here, the assumption itself is not.

**Lemma** (PROVED-1). Let a bounded solid of genus g have a half-turn about a line l, and let l meet its surface only inside edges of pairs p, p' and in the centre of the kept face X, in f points. (a) Along l the inner sides of these planes point alternately up and down, beginning with up. (b) f = 2g + 2 (mod 4). (c) If n is odd and every pair crosses, then n = 3 (mod 4), and one step of the genus is 2, that is 12 edges.
*Proof.* (a) l is inside the solid between the 1st and 2nd point, the 3rd and 4th and so on. The turn exchanges p and p' and keeps l, so both planes have the same sign on every point of l; near the point, on l, the solid is where both are on the inner side, for a convex and for a reflex edge. (b) The turn acts on the surface with f fixed points, so 2 - 2g = 2(2 - 2h) - f with h the genus of the quotient. (c) f = (n + 1)/2 is even; f is fixed by n, so g is fixed mod 2; E = 3(n - 2 + 2g).

**For growth by two pairs with the old sides kept**, both solids crossing everywhere, (a) leaves few orders on the axis, and each fixes the sides of the new planes. With X in the middle (3 and 4 pairs on its sides) from 11 to 15 there are five, up to the direction, n a new pair: `nooXoono`, `nnooXooo`, `onnoXooo`, `oonnXooo`, `nooXooon` (enumeration). From 7 to 11 there are four, and only the first kind, `noXono`, occurs in real solids.

**The pattern** ([`axis.py`](axis.py), NUMERICAL): on the common line of p, p' the turn is a reflection, so the edge through the axis ends at planes q and q' of one pair. Number the pairs from X along the axis and write down for every pair the number of q:

| Solids | Pattern |
|---|---|
| 7 faces, 38 forms | 231, always |
| 11 faces, 111 forms, all 12 types | **23151**, always |
| 12 and 16 faces | several |

So 1-2-3 is a ring, and 4 hangs on 5 and 5 on 1. **It recognises the right valley without knowing the answer**, on the states with 11 faces of the night: with one or two missing orbits 38 of 62 close states have it and none of 444 distant ones; with three or four 9 of 33 close and 1 of 1,098 distant.

**15 faces**: all 30 states with one missing orbit have one pattern, 3542435, so they are one valley. No state with up to three missing orbits has a pattern that begins with 23151. CONJECTURE: the right one continues 231, 23151, for instance 2315171. Starts and families can be chosen by it; how it goes on is a guess.

## Three new full maps with 16 faces

The last step ([`repair.cpp`](../2026-12-27-day/repair.cpp)), run on the 104 near-solids with 16 faces that grew from the three solids without a core, gave three full maps: 168 edges, 21 holes, all 120 pairs, from maps with 156 edges and three missing orbits ([maps](full-maps-16.map)). None of them is among the maps of the 112 known forms with 16 faces. They have signs that satisfy the formula (SAT), **but no planes yet, so they are not solids**, and whether they have a core is unknown. Next: signs with `decide.cpp`, planes with `signs-to-planes.py`, then the exact checks. If one has planes and no core, the guess of three wedges gets its next member.

The ladder of 12 edges holds here too.

**The last step for 15 faces, near-solids with one or two missing orbits, until 02:19**: 25 different near-solids (one missing orbit and 141 edges, two and 129, two and 141). All their full maps are refuted (UNSAT-SOLVER, no proof checked); the list has 14,756 maps, 7,563 of them from the other session. At first 889 were open at 3,000 conflicts; 742 fell with 20,000 and the last 147 with 200,000. Scope: one orbit of handles added to these 25 near-solids, with the signs that the near-solid forces taken as constants. It says nothing about other near-solids or longer ways.

**Three missing orbits**: the three full maps with 16 faces came from near-solids with three, not with one or two. So from 02:21 to 02:47 the same step ran for 97 near-solids with 15 faces and three missing orbits: no full map with signs, 103 full maps open at 20,000 conflicts.

**From 02:57 to 07:30** one loop on two cores took every new near-solid with 15 faces, one missing orbit first. New ones came from a place that the search had left out until 02:55: 5 of the 7 pairs on the solid's side of X instead of 3 (found by the other session). After 05:10 no new one came. **In all 145 different near-solids** (21 with 1 missing and 141 edges, 23 with 2 missing and 129 edges, 29 with 2 missing and 141 edges, 10 with 3 missing and 117 edges, 50 with 3 missing and 129 edges, 12 with 3 missing and 141 edges): all full maps refuted (UNSAT-SOLVER), none with signs, none open; the ones open at 20,000 conflicts fell with 200,000. Scope as above: one orbit of handles, forced signs as constants. Lists: `overnight/work/evening-2026-12-27/hand/all`.

**The three maps with 16 faces** are not among the 13 new ones of E-261227-04 either.

**Convex edges on the axis** (a hint for the order of the search, no rule): 2 of 3 with 7 faces, 0 or 2 of 4 with 8, 2 of 5 with 11, 2 to 4 of 6 with 12. So for 15 faces patterns with 4 or 5 convex edges of 7 look less likely than those with 2 or 3; with 7 and 11 faces the only ring has three pairs.

## Code review for the night program

The faster search of the other session was read here at the request of the owner (snapshot of 21:00, not run). The falling bound inside the recursion is sound: it only gets tighter, and every child checks it again. Two findings, both repaired by the other session before 21:23 (commit 490bc49a): a state in which a full search had found a good solid was closed for later walks, and counting bits of 192-bit words shifted by the full width, harmless so far.

## Commands

    B=../2026-12-24-balanced-planes E=../../experiments/E-261226-05-walks-in-the-hub D=../2026-12-27-day
    bash $B/cc.sh /tmp/on8 onplanes8.cpp 8 -I $D -I $B -I $E && python3 halves.py /tmp/on8
