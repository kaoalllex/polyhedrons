# Why the beam fits: the solids with 11 faces over the even rule, 2026-12-26

Items 3 and 2 of the [week plan](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25); one session. NUMERICAL unless a label says otherwise. **No solid with a new number of faces.**

**In short.**

* The eight inner planes of all 12 known types with 11 faces are exactly the arrangement of the even rule (2, 2, 2, 2): four plates of two sheets each.
* **The beam does not lie on two whole plates.** Beam and Szilassi polyhedron share one sheet of each of the four plates. So the beam makes the *tetrahedron* of the rule into the Szilassi polyhedron: 7 = 4 + 3, and 11 = 8 + 3 is the same picture with all four faces of the tetrahedron doubled.
* **All 12 types are one shape.** Nine positive numbers describe the planes. 119 inequalities are the same for all types, and only four more expressions change their sign from type to type.
* Two of the plates can be as thin as one likes, the other two cannot.
* The smallest example has coefficients up to 16.

## The planes

L0, L1, L2, L3 are the planes a, c, 0', 0; the half-turn changes L0 with L1 and L2 with L3. Of the other pairs one plane is given, the half-turn gives the second.

| Plane | Form | Role |
|---|---|---|
| L0, L1 | | outer sheets of the two *thick* plates |
| 2, 2' | L0 - k L1 - A L2 + B L3 | their inner sheets |
| L2, L3 | | inner sheets of the two *thin* plates |
| b, d | -(L2 + t L0 - u L1 + e L3) | their outer sheets |
| p, p' | s L0 - L1 - C L2 + r L3 | beam (the pair 1, 1' of the older pages) |
| x | L0 + L1 + L2 + L3 | beam, kept by the half-turn |

All nine numbers are positive, with k < s < r < A < B < C < 1, t < s u, A u < e and more (`beam_frame.py signs`, polynomials exact, signs from the known planes).
The four expressions that tell the types apart are B u - e k, C u - e s, B(1 - s^2) - C(1 - k s) - r(k - s) and one longer one. Of their 16 sign patterns 12 occur; eight walks of 1.6 to 1.8 million steps inside the 119 inequalities met these 12 and no other, with 30 solids together, the known number.

**Limit.** Near r = s, C = 1 the beam planes s(L0 + L3) - (L1 + L2), s(L1 + L2) - (L0 + L3) and x go through one line, L0 + L3 = L1 + L2 = 0. It joins a point of the edge line L0 = L3 = 0 with one of L1 = L2 = 0. That is why it looks like a thin three-sided bar.

**Small numbers** (EXACT, both exact checks): k, A, B, t, u, e, s, C, r = 3, 13, 14, 1, 4, 7, 8, 15, 10, each over 16. These planes carry four solids with 11 faces, V 50, E 75, genus 8. With x = L0, y = L1, z = L2 - L3 the planes are, as (a, b, c, d) for a x + b y + c z + d = 0 ([file](solid-11-small-integers.json)):

    (1 0 0 0) (0 1 0 0) (2 2 3 1) (2 2 -3 1) (98 -16 -81 1) (-16 98 81 1) (-52 -22 -27 -23) (-22 -52 27 -23) (38 -106 -75 -5) (-106 38 75 -5) (5 5 0 1)

## Thin and thick plates

The frame is fixed by x, so "how far is the second sheet from the first" means something. Walks inside the type (`thin.cpp`):

* (b, 0') and (d, 0) go down to 10^-6 and less in all 12 types.
* (a, 2) and (c, 2') never went below 0.28 in eight walks for each type. So a formula in which all plates are thin cannot give 11 faces of these types.

**How a thin plate meets the other nine planes** (`touch`, types 0 and 9). Written are the colours below, between and above the two sheets, on both sides of the other plane.

| Other plane | Places |
|---|---|
| a, c, 0, d, 2, p' | 010 / 000, or 111 / 010: both sheets have an edge at the same place. Two more sheets between them would get theirs for free, as in the rule |
| x, p | 000 / 011 for the outer sheet, 010 / 011 or 110 / 111 for the inner one, at different places. For p the second place is the gap between the sheets of the other thin plate |
| 2' | only special places, one sheet at each |

So nothing local forbids four sheets, but 2' and the gap at p need the new sheets in special positions.

## Four sheets instead of two (2, 2, 4, 4)

Not decided. [E-261223-05](../../experiments/E-261223-05-growth-from-plates/CONCLUSION.md) excluded it for one of the 30 solids, with new sheets that lie like the old ones (UNSAT-SOLVER). A single plate with four sheets would give 13 faces and failed there, too; with 2n new vertices, as in the rule, it contradicts [parity](../../../../proofs/parity.md), while two plates at once do not. So the failure for 13 says nothing about 15.

`grow.cpp` keeps all thick cells of a known solid, puts two new sheets into each of the two thin plates and searches the thin layers completely. That takes 0.07 s instead of 30 to 60 s for the free search.

| Start | Types of planes | With a solid |
|---|---|---|
| rule (2, 2, 2, 2), blind | 57,166 | 13, all genus 10 |
| the eight planes inside the solids with 11 faces, blind | 54,541 | 4 |
| solids with 11 faces, to 15 | 4,387 | 0, far too few |
| the eight planes inside, one plate and no half-turn, to 10 faces | 71,568 | 8 |
| solids with 11 faces, the same, to 13 | 9,058 | 0, too few |

Next: [E-261226-01](../../experiments/E-261226-01-thin-plates-with-four-sheets/PLAN.md), the rows to 13 and 15 with enough types.

## A beam without the half-turn (item 2, for 13 = 10 + 3)

The beam has to be laid on one sheet of each bundle of (4, 2, 2, 2), not on two plates. The common tetrahedron is a frame, so any planes of the type of the rule and any planes of the Szilassi polyhedron can be laid over each other; only four scales are free and all sides are known. `join.cpp` does this with random planes of both types, walks to balance and searches each new type of planes completely. The control is 8 + 3 = 11 without the half-turn.

* Test: on the planes of the 12 known types it finds a solid every time, 90 in all (30 of them have the half-turn). They are balanced without one plane, as with the half-turn.
* **Too expensive.** At the right matching of the tetrahedron 41,133 balanced types and 27,027 others gave no solid. The balanced ones took 0.34 core-hours; a blind search has 24 matchings, two of them right, so this is worth about 4 core-hours without a hit. The limit of the plan was one core-hour for a hit (probability of this result at that rate: 2 %).
* So no search for 13 faces was started this way. The cheaper way to a beam on (4, 2, 2, 2) is E-261226-01: the beam is known and the plate grows, 3 ms instead of 30 for a type of planes.

## How to repeat

    cd research/12-faced-polyhedron/reviews/2026-12-26-why-the-beam-fits
    export T=$(mktemp -d) CC=../2026-12-24-balanced-planes/cc.sh
    $CC $T/solids8 ../2026-12-25-blocks/solids.cpp 8 && $CC $T/solids11 ../2026-12-25-blocks/solids.cpp 11
    $CC $T/grow12 grow.cpp 12 && $CC $T/grow15 grow.cpp 15 && c++ -O3 -std=c++17 -o $T/thin thin.cpp
    python3 beam_frame.py plates && python3 beam_frame.py signs && python3 beam_frame.py walk $T 1 45
    python3 beam_frame.py small $T $T && python3 beam_frame.py touch $T 9 && python3 beam_frame.py bases $T $T
    python3 beam_frame.py frame file | $T/thin 1 1 0 4
    $CC $T/free10 grow.cpp 10 -DFREE && $T/free10 $T/b8.txt 2 30 $T/ten.txt 2 6
    $CC $T/join11 join.cpp 11 && SPREAD=0 PERWALK=1 IDLE=1 $T/join11 $T/b11.txt 1 5 $T/known.txt 1 && $T/join11 $T/b11.txt 1 60 $T/eleven.txt 1
    $T/grow12 $T/rule.txt 1 45 $T/twelve.txt 2 6 && $T/grow12 $T/b8.txt 2 45 $T/twelve.txt 2 6

`beam_frame.py` needs numpy and sympy. Compute of all checks: about two core-hours, no run longer than two minutes, at most seven processes.
