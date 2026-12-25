> Report of an AI session that got the known solids and a tool, but none of our ideas (2026-12-25). Unchanged; its scripts were not kept. What we took from it is on the [page of this folder](../README.md).

# Structure of the solids with pairwise adjacent faces: 7 and 11 against 5, 9, 13, 15

No new solid was found. No file here is a candidate for 13, 15 or another new number.

Words used:
- **Inner side** of a face plane: the side on which the solid lies next to that face (it is the same along the whole face).
- **Crossing point**: a point where three of the n planes meet. There are n(n-1)(n-2)/6 of them. A **corner** is a crossing point that is a vertex of the solid.
- **Swapped pair**: two planes exchanged by a half-turn (rotation by 180 degrees).
- **Partner planes**: two planes with opposite inner sides and no crossing point of the plane set in question between them.

## What matters most

**1. PROVED: a solid with a rotation of order k >= 4 has n divisible by k.** So 13 faces with a 4-fold axis is impossible. A search in that class can stop.
For 13 only two rotation symmetries are left: one half-turn, or one 3-fold axis. The full list is in A1 to A3.

**2. CHECKED: the 11-face solid is a 7-face and an 8-face solid put together over four common planes. 7 + 8 - 4 = 11.**
The inner sides agree on all planes. P1 and P2 are two 8-face solids in the same way: 8 + 8 - 4 = 12. The four common planes each get a partner.
Each such step adds 4 planes. GUESS: it can be repeated. Then 7 leads to 11, 15, 19, and 4 leads to 8, 12, 16, but nothing leads to 9 or 13.
It describes three solids. It is not a recipe yet: random gluing did not even find 11 again (section C), and the case 15 is still undecided.

## A. Proved (proofs by an AI, read by nobody else)

**A1. Order k >= 4 forces k | n.** Let r be the rotation, a its axis.
- A plane fixed by r is perpendicular to a. If it contained a (only possible for k = 2, or for a power of r that is a half-turn), r would swap its two sides but keep the face. So the solid would lie on both sides of the face.
- At most one plane is fixed. Two would be parallel and share no edge.
- A plane that is not fixed has exactly k images. If they contained a (k odd), two of them could share an edge only on a, and r would give the same edge to a third face. So they do not contain a. They meet a in one common point, or are all parallel to a.
- A surface point lies on at most 3 faces. So the surface cannot meet a on a plane that has k >= 4 images. It can meet a only on the fixed face.
- A fixed face is a disc turned into itself, so it contains its centre, and a crosses it exactly once. But a line crosses a bounded solid's surface an even number of times. So there is no fixed plane, and k | n.
- This holds for exact symmetry. A solid that is only nearly 4-fold (a point with 4 planes on the axis, broken up by a small move) is not covered.

**A2. Half-turn.** Odd n: exactly one fixed plane. Even n: none. Let e be the number of swapped pairs with an even number of common edges.
Then e = (n+1)/2 mod 2 for odd n, and e = n/2 mod 2 for even n.
- Proof: the common line of a swapped pair is reversed by the half-turn. The number of common edges is odd exactly when the axis goes through one of them, and there the axis crosses the surface. Add the fixed face. The total must be even.
- So 7, 11, 15, 19 can have one common edge for every swapped pair. 5, 9, 13, 17 need a swapped pair with at least two.
- CHECKED: 32 symmetries of the given solids and 882 random solids with 7 or 8 faces, no violation (`axis.py`). In 7 and 11, e = 0.

**A3. All rotation groups for odd n.** Two half-turns with perpendicular axes force 4 | n, so odd n leaves only: none; one half-turn; one axis of odd order k (k = 3: n = 0 or 1 mod 3; k >= 5: k | n); or an axis of odd order k with k half-turn axes across it, and then n = k(2j+1).
- Proof of the first part: a plane fixed by one half-turn is perpendicular to its axis. The second half-turn sends it to a parallel plane, or swaps its sides. Both are impossible, so all planes come in fours.
- 13: half-turn, or 3-fold. 15: half-turn, 3-fold, 5-fold, and the last two also with half-turns. 17: half-turn. 19: half-turn, 3-fold.
- 3-fold axis: the number of corners on the axis is odd for n = 1 mod 3 (so for 13), even for n = 0 mod 3.

**A4. The solid is a monotone rule.** If a cell is solid, every cell that is on the inner side of the same planes and of more planes is solid too.
- Proof: a straight path between the two cells crosses only planes from the outer to the inner side, and such a step never leaves the solid.
- CHECKED on 16 files, no violation (`monotone.py`).

**A5.** The number of corners V satisfies V = 2n mod 4 (Euler). A2 and the mod 4 remarks below all come from this parity.

## B. Checked, with controls

**B1. Gluing** (`subs.py`, `coreor.py`, `unions.py`, `commonfour.py`).
- 11-faces-a: exactly one of 165 sets of 8 planes carries a solid, and all 8 inner sides agree. Exactly one 7-solid with the same inner sides completes it to 11 with 4 common planes: planes 0,1,2,3,4,5,10 and 2..9.
- P1 and P2: 4 of 495 sets of 8 carry a solid, all with the same inner sides. They form two pairs. Each pair covers all 12 planes with exactly 4 in common.
- Controls: three random sets of 11 or 12 planes contain no 8-solid. Only 2 of 10,000 random sets of 8 planes carry one. Random inner sides would agree in 1 of 128 cases.
- Corner count: 50 = 14 + 24 + 3*4 and 64 = 24 + 24 + 4*4. GUESS: V = V' + V'' + (n'-4)(n''-4). With A5 this allows 11 + 8 -> 15 and 12 + 7 -> 15, but not 10 + 7 -> 13.
- 12-faces-genus10 is also a union of two 8-solids, but the common planes are two partner pairs, and the count above fails (60, not 64).
- 11 contains no 9- or 10-solid. P1 and P2 contain no 10- or 11-solid. So they do not grow plane by plane.

**B2. Balance.** At every crossing point, count the other planes: how many have the point on their inner side, how many on the outer side. The two numbers differ by at most 2 (odd n) or 1 (even n).
- True for all 28 files tested and for 300 + 282 random solids with 7 and 8 faces (`levels.py`, `hitlev.py`).
- Random planes with random inner sides do this in 50% (7), 12% (8), 0.8% (10), 8% (11), 0.1% (12), 0.3% (15) of the cases. So it is a real law for even n and weak for odd n.
- For 8, 10, 12-genus10, 14, 16, 24 the inner count is even the same at all crossing points. Then the surface passes through every crossing point (seen on 7 files; 24 not tested for this).

**B3. The even solids (not P1, P2) have two classes of n/2 planes** (`colour.py`, for 8 to 16). No corner lies on three planes of one class. Two planes of one class share exactly one edge. V = n(n-2)/2 (also true for 24).
- For odd n this pattern needs n = 3 mod 4. But 7 and 11 do not have it: at least 2 corners (7) and 4 to 6 corners (11) break it. So this is not the common description.

**B4. The 17 files with 11 faces are one solid** with four independent switches. Each switch moves 4 corners around one small tetrahedron (`diff11.py`).

**B5. Szilassi's solid can be squeezed onto three planes** (three sheets, three sheets, one). The 11-face solid breaks when its near-parallel planes are pulled together by 20 to 50% (`contract.py`).

## C. Searches (a miss excludes only what is listed)

- **15 planes, 5-fold axis with 5 half-turn axes**, a family with only 2 parameters: 1,904 arrangement types, each decided completely, no solid. About 9% of the parameter space (by random sampling) is not seen yet. 21 planes with 7-fold: only 158 types, none (`five_axis.py`). The same solver re-finds 8, 11 (half-turn) and P1 within a second, but 16-faces-a stayed open after 60 s (`symcal.py`).
- **Replace one plane by two sheets**, every possible crossing line, all else fixed: none for 7, 8a, 11a, P1, P2. So 13 does not come from P1 or P2 in this way. Into three sheets crossing near one line: rebuilds 10 from 8, gives nothing for 11a (6,680 cases, only the most regular crossing lines, last plane not finished) (`exh.py`).
- **Gluing 7 + 8 to 11**: 66,702 balanced unions, no hit. 8 + 8 to 12: 3,964, no hit. If the types of both parts are kept as in the real solid, about 2 of 3,600 unions carry an 11-solid (`glue.py`, `glue2.py`, `typewalk.py`).
- **Gluing 11 + 8 to 15: not really tested.** 200 unions all hit the node limit I gave the tool (300,000 nodes), 7 more stayed open in my solver (`glue15sat.py`).
- Half-turn, no hit: random planes 20,000 (n = 9), 40,000 (10), 40,000 (11); balanced planes 17,049 (9), 32,236 (10), 8,346 (11), 2,402 (12); an 8-solid plus three random planes 60,000 (11); clustered planes 10,000 each (9 to 12) (`half.py`, `balwalk.py`, `ext.py`, `cluster.py`).
- 3-fold axis, no hit: 35,400 (7), 28,400 (9), 17,600 (10), 3,600 (12), 640 (13), 40 (15) (`three.py`).

## D. Ideas, in the order I would try them

1. **Use A1 to A3 to choose the search.** Drop 4-fold at 13. Prefer 15 and 19 to 13. For 13 with a half-turn, demand an odd number of swapped pairs with an even number of common edges. Why: it is proved and free. Test: look at the class list of the planned runs. Killed by: an error in the proof of A1 or A2.
2. **Finish the small families n = 3k, k odd (k-fold axis with half-turns): 15, 21, 27.** Why: 2 parameters, so each can be closed completely. Price: 15 about 20 minutes, 21 some hours (1.5 s per type). Killed by: all types decided. Known solids have no axis of odd order, so I expect "none".
3. **Glue 11 + 8 to 15.** Why: the only pattern that explains 11 and P1, P2 at once. First test: re-find 11 and 12 by gluing, 10^6 unions, about 2 hours. Killed by: no hit there. For 15 the solver must first get faster on balanced planes, for example by fixing the cells far from the common planes.
4. **Choose the inner sides first, then fill cells by the monotone rule (A4).** Why: it may make 13 planes without symmetry possible. Test: time it on the 11 planes with the known sides, one hour of work. Killed by: a gain below 10 times.
5. **3-fold axis at 13.** Why: only 8 parameters against 12 for a half-turn. Price: 25 ms per set, 10^6 sets in 7 hours. Killed by: 10^6 sets at n = 10 (15 minutes) without a hit.

## E. Tried and dropped

- "An odd solid is an even balanced one with one plane missing": no such plane exists (7 misfits of 35 points for Szilassi, shuffled control 9 to 11).
- "A cell is solid if enough planes of each class are inside": wrong for 12 to 160 cells per solid.
- "11 is P1 or P2 without a plane": at least 66 of 330 four-plane signs differ in every matching that respects the common 8-solid (`dist2.py`).
- "Only one arrangement of 8 planes works": false, 47 of 60 random 8-solids have the common type, 13 another.
- Balance as a filter did not raise the hit rate.

## F. How this was done

- About 110 minutes of work, more than planned, plus one pause. For some minutes two of my processes ran at once. One tool call ran 12 minutes before I stopped it. I stopped one script of mine by name, not by process number.
- I opened no project file. But the process list showed the names "scan15 D3" and "scan13 C4", so I knew of these two searches when I worked out A1. Project notes also came with my context; I did not use them.
