# Week plan item 6: the briefing of 2026-12-26 judged, and a new solid with 12 faces

One session with the highest effort, on the [briefing](../2026-12-26-for-the-next-session.md). NUMERICAL unless a label says otherwise; at most two processes beside night 2 of E-261225-01, no run longer than ten minutes. **No solid with 13 or 15 faces.**

**In short.**

* **New: a solid with 12 pairwise adjacent faces and genus 8** (V 52, E 78; before it 10 was our lowest genus, P1 and P2 have 11). It came out of a control: the annealing of 2026-12-22 with 12 random planes and a half-turn, first near a hub, then also without this restriction.
* **Our list of solids with 12 faces is far from complete.** Nine hits in an hour of pilots, none on the 2,647 types of planes we knew. (Control: of 24 older solids with three half-turns 18 are in the list, 6 are not.)
* **Balance is no law.** The new solid is 36 to 60 steps away from it, and every second known type with 12 faces is 8 or 12 steps away. The gluing search for 15 keeps only planes in exact balance, so night 1 and night 2 look at a narrower class than we thought.
* **The descent with 15 planes was nearly blind**: its limit of 300 nodes hid 99 of 104 better neighbours. "Stops at 4 missing orbits" says nothing about 15 faces.
* **The list of the 12 types with 11 faces is closed**: the eight open sign patterns have no planes (EXACT, a proof of four lines).
* The hub is no explanation, every second random set of planes fits the frame as well as the 12 types do. But it is the best place to search: 13 solids with 12 faces against one without it.

## The ten points of the briefing

| # | Doubt | Verdict |
|---|---|---|
| 1 | eight sign patterns without planes | **Settled: there are none**, with or without a half-turn ([below](#no-planes-for-the-eight-sign-patterns)) |
| 2 | `hubwalk.cpp` stops with 15 planes | **Found and repaired.** The limit does not change under scales, so in long walks numbers drift to 1e16 and more and signs are lost: 2 to 3 % of the sets of signs in random walks. Numbers above 1,000 are refused now: none in 508,000. The assumed order of the small numbers and the table are right (24,570 signs compared with real planes in exact arithmetic) |
| 3 | names of types from a fingerprint | **Right for all lists we have** (exact normal form, [`canon.hpp`](canon.hpp)); 12, 20 and 102 stand. **Two other counts were wrong**: mirror images were counted twice. The "3,350 types" with 12 faces are 2,647, the 494 of the nights are 362. The nights stay valid, 132 types were visited twice as often. On the hub page 168 must be 160 |
| 4 | one hub for all | **Weak as an explanation.** With one nearly equal pair excused, 55 % of random planes with a half-turn have at most two corners outside the common cell, as the 12 types do, 11 % have none. But exact limits are common: all four solids with 8 faces, the solid of the rule with 12 and the new solid, all without a copy ([`squeeze.py`](squeeze.py)) |
| 5 | lower cells set empty | **Holds** for all registered solids, sizes of the rule up to 24 faces and the new ones: never below n/2, for odd n never below (n - 1)/2. Still no proof. The upper limit n/2 + 2 is wrong: the new solids reach n/2 + 3 |
| 6 | coarse temperature at 15 | **Worse than feared** ([`probe.py`](probe.py)): around six states the limit cut 1,042 of 1,716 neighbours; of these at least 99 are better, while 5 better ones were seen. With 30,000 nodes 883 are still undecided, so more nodes are no remedy |
| 7 | E-261226-03 between its outcomes | No night was right, the reason was not: at 15 faces the run is **underpowered**, not low-yield |
| 8 | gate of E-261226-02 | 17 hits stand for 10 to 27, so the rate may miss the gate. More important: `archb` of 2026-12-24 does the same among balanced planes and is faster (2 solids in 7 core-minutes with six new seeds); the briefing left it out |
| 9 | n = 3 (mod 4) | Right. Sharper: for n = 1, 2 (mod 4) the number of swapped pairs with an even number of common edges is odd. No argument against 13 |
| 10 | 7 + 7 - 3 | Weak: neighbouring types without a solid have as many such pairs (5 to 160) as the known ones (52 to 116) |

One more: "the step by four is seen three times" (idea 4) counts the solids with 11 faces twice, once as 7 + 4 and once as 8 + 3.

## The new solid

[`s1_12_genus8.json`](../../witnesses/s1_12_genus8.json): planes with whole numbers up to 38, a half-turn, narrowest gap 2.1e-3 of the diameter. 54 pairs of faces share one edge, 12 share two. Origin, checks and scope: [witness list](../../witnesses/README.md#s1-with-12-faces-genus-8-provenance-and-scope).

* **How it was found**: `an19.cpp` with 12 random planes and a half-turn ([runner](../../experiments/E-261226-04-annealing-without-filters/anneal.py)), first with all planes near a hub. The same family comes up without it, but the hub is much faster: 13 solids with 12 faces against one in the same time ([amendment 1](../../experiments/E-261226-04-annealing-without-filters/PLAN.md#1-result-of-tune-12-and-a-second-part-by-day-2026-12-26-written-before-its-run)). On 2026-12-22 an older engine had made 6.2e9 steps with 12 planes and one half-turn without a hit; `an19.cpp` had not been tried.
* **It is a family**: a walk of 45 s over neighbouring types met 77, each with a solid of genus 8, V 52 and the same face sizes ([`family.cpp`](family.cpp)); all 77 pass both exact checks, 39 of them only after another choice of the plane at infinity. Most of those looked at (4 of 6) are again two solids with 8 faces over four common planes.
* **The numbers are not new, the property may be** (pages named by the owner): R. Mizhaev published a [solid with 12 faces and 8 holes](https://www.researchsquare.com/article/rs-8536858/v1) in January 2026, V 52, E 78 as here. [One page](https://www.orchidpalms.com/polyhedra/toroids/toroids1.html) lists it as face-neighbourly. Its file says no: 60 of 66 pairs share an edge, six pairs do not meet ([`offcheck.py`](offcheck.py), exact arithmetic, and a second count from the vertices). [fransys-code](https://totocaedres.fransys.io/en/totocaedres) (CLAIMED) has a third solid with the same numbers and a threefold rotation, again with 60 of 66 pairs, and its solids with all pairs have 11 holes. So of three solids with these numbers only ours has all 66 pairs. A few web searches found nothing else; that is no proof of novelty.
* **It is not the strict problem** (genus 6, one edge per pair), which has no solution with a half-turn (FD5).
* **The shape shown on the site** (chosen by the owner on 2026-12-26 from several): [`look.cpp`](look.cpp) moves the planes and asks for a hole to look through, no long thin cuts or spikes, and gaps of at least 6e-4 of the diameter; [`flat.py`](flat.py) draws the faces flat, one row for each shape. An earlier draft of the program reported gaps that were up to 2.4 times too wide when a coordinate of a plane ran to zero; fixed, and the gaps of the shown shape were computed a second time.

## No planes for the eight sign patterns

Planes E e, C c, A a, B b, D d, F as on the [hub page](../2026-12-26-hub/README.md); |WXYZ| is the size of a determinant. For planes a, b and c, d, e, f

    [abcd][abef] - [abce][abdf] + [abcf][abde] = 0,

so a product with a sign of its own is larger than each of the others. In all eight patterns this gives

    |EeCc| |EcBD| > |EecB| |ECcD|        |ECBD| |cBDd| > |EcBD| |CBDd|
    |EeCb| |ECcD| > |EeCc| |ECbD|        |ECbD| |CBDd| > |ECBD| |CbDd|

With a half-turn |EecB| = |EeCb| and |cBDd| = |CbDd|. Then the product of the four lines says that a number is larger than itself. Without the half-turn 16 such lines do the same. [`no_planes.py`](no_planes.py) checks both in whole numbers and finds no contradiction for the 12 known types.
So of the 102 types next to the 12 none has a solid and planes: 96 carry no solid (complete search, UNSAT-SOLVER), six have no planes. Types that are not connected in this way are not covered.

## Prices for the plan

* **15 = 11 + 8 - 4** (old item 9): 23,040 places, 1.7 s for a walk, so 11 core-hours for one visit to each, 5.4 with the solid of Röst and Vígh alone. Control 7 + 8 - 4 = 11: 33 of 1,102 walks at the right places find a solid. The 96 places that look like those of the 11 never come near balance, the 80 that look like those of the 12 repeat night 1 ([`places.py`](places.py)).
* **Descent in the hub with 11 planes** (four points, one copy): five solids in 5.3 core-minutes, blind except for the form.
* **Annealing without filters**, one core: 8 faces 880 solids in a minute (hub). 12 faces one in 4 minutes in the hub, one in 23 without it (pilots included). 11 faces none in 20 minutes (the rate of 2026-12-22 was one in 111). 15 faces: lowest energy 3.2 in ten minutes (0 is a solid, a missing pair costs 1, a face in two pieces 1.6).
* **Site of fransys-code** (old item 8, read through a reading agent, CLAIMED): 11 faces "674,000 | nothing", so not found and not called impossible. The same table has "nothing" for 10, 14 and 16 faces, where solids exist, so its "nothing" for 13 and 15 is no evidence.

## Corrected order

Written into [`ROADMAP.md`](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25), items 7 to 13: publish at the owner's word; 12 faces with 7 holes; the night for 15 and 13 faces in the hub; the new solid in Lean; a near-solid and one plane; 15 = 11 + 8 - 4; programs that evolve a rule. Parked: complete lists for the hub.

## How to repeat

    cd research/12-faced-polyhedron/reviews/2026-12-26-judgement
    export T=$(mktemp -d) CC=../2026-12-24-balanced-planes/cc.sh B=../2026-12-25-blocks W=../2026-12-24-words-for-fifteen
    (cd ../2026-12-26-hub && python3 frame.py $T/frames.txt)
    bash $CC $T/types11 types.cpp 11 && $T/types11 closure $T/frames.txt $T/types.txt && python3 no_planes.py $T/types.txt
    bash $CC $T/types12 types.cpp 12 && $T/types12 count $B/state/s12.txt
    bash $CC $T/corners corners.cpp 12 && EX=1 $T/corners $W/solids-11.txt && EX=1 $T/corners random 11 20000 1 && python3 squeeze.py
    python3 places.py $T $B/state/s12.txt
    bash $CC $T/family12 family.cpp 12 && $T/family12 start-12-genus8.txt 1 45 $T/family.txt && bash $CC $T/laws12 laws.cpp 12 && $T/laws12 $T/family.txt

`state/s12.txt` (outside git) is made as on the [blocks page](../2026-12-25-blocks/README.md#files). `python3 probe.py $T 1 3` (point 6) works only on the laptop that ran E-261226-03: it reads two of the starts of that run, which are not in git. Python with numpy.
