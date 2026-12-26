# The hub taken apart, 2026-12-26 (exploratory)

First step of [I-261226-03](../../ideas/I-261226-03-hub.md), after the [fresh sessions](../2026-12-26-fresh-look-15/README.md). NUMERICAL unless a label says otherwise. **No solid with 15 faces.** At most two processes, no run longer than two minutes; night 2 of E-261225-01 ran beside it on six cores.

**In short.**

* The hub is an exact limit. In it the planes become a few **points in a plane and their mirror images**, so there are finitely many cases.
* **The 12 known types with 11 faces are 3 x 2 x 2**: three limits and two switches that work independently of each other.
* Around these 12 the list is closed: one step further there are only sign patterns without planes, as far as we can find.
* With 7 faces nearly every descent inside the limit ends at the Szilassi polyhedron. With 11 a blind descent needs about 50 core-seconds for a solid (2 hits only). With 15 it stays far away.

## The limit

The half-turn is (h0, h1, h2, h3) -> (-h0, -h1, h2, h3), the fixed plane F = (0, 0, 0, 1), the hub p = (1, 0, 1, 0). A plane through p is (1, y, -1, z): a point (y, z). What the determinants of four planes become:

| Four planes | Sign in the limit |
|---|---|
| three through p, one through p' | side of the point triangle |
| two and two | slope of the line ij plus slope of the line kl: a comparison with the mirror image |
| two, one, and F | order of the y |
| plane E, its copy C and two others | where the line of E and C lies in the plane E (first order e) |
| four through p | which planes pass p on which side; for A, B, D, F one sign in all |

Shifts and scales of y and of z change nothing. So four points have four free numbers, the copy three more.

**Every known type sits at the same hub**: planes E = 0, C = d (the copy), A = a, B = 1, D = 2', and x, in the names of [why the beam fits](../2026-12-26-why-the-beam-fits/README.md#the-planes) (`frame.py`).
Types 1, 2 and 3 are limits themselves: all 330 signs agree (`fit.cpp`). The other nine differ in the pairs of signs EBbD and CbDF only, with their images. There E and its copy C lie on different sides of a point through which E passes in the limit.

| | EBbD as in the limit | EBbD turned over |
|---|---|---|
| CbDF as in the limit | 1, 2, 3 | 5, 6, 4 |
| CbDF turned over | 9, 10, 11 | 7, 8, 12 |

`flip.cpp` checks this: turning over the pairs leads from type to type as in the table. Within a row of three the steps are ECaB (3 and 1) and ECaD (1 and 2).

## Is the list of 12 complete?

* `closure.cpp` turns over every pair of signs at every type, keeps what is an arrangement, searches it completely with the half-turn and goes on from every type with a solid. It ends with **20 types: the 12 known ones and 8 that exist as signs only**. All eight have EBDd turned over. 160 other types carry no solid (corrected, first 168).
* **The eight have no planes** ([proof of four lines](../2026-12-26-judgement/README.md#no-planes-for-the-eight-sign-patterns), EXACT, found the same evening). So the 12 are closed under single steps. What had been tried before: for the eight no planes were found: annealing and steps of linear programming (`realize.py`) always stop at two wrong signs, while seven of seven steps between known types succeed at once. A guess for a short proof failed: the identities of three planes and their images allow all 64 patterns of the six signs involved.
* So the 12 are complete among the types that can be reached from them through types with a solid. Not covered: types that are not connected in this way, and planes without a half-turn.

## Descent inside the limit

`hubwalk.cpp` is the descent of [E-261226-03](../../experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md) with the points and the copies as unknowns; it reads no known solid.

| Planes | Form | Result |
|---|---|---|
| 7 | three points, no copy | 8,535 of 8,536 walks reach a solid, 5 s |
| 11 | four points, one copy | 2 solids (types 2 and 3) in 100 s, 145 walks |
| 11 | five points and no copy; three points and two copies (of one or of two points) | none in 25 s each; the lowest walks at 2, 2 and 1 missing orbits |
| 15 | five points and two copies, random start | lowest 13 missing orbits in 50 s |
| 15 | the same, begun at a limit with 11 faces | lowest 11 in 38 s for each of three forms |

**Fault, repaired the same evening**: with 15 planes two runs ended with the message `cells ...`. The limit does not change under scales, so in long walks numbers drifted to 1e16 and signs were lost; numbers above 1,000 are refused now ([checks](../2026-12-26-judgement/README.md)).

## What next

1. The same picture for the even rule and for 12 faces: which limits are they? A form that covers 7, 8, 11 and 12 would say what to add for 15.
2. Why the solid with 11 faces needs exactly one copy: the outer part has nine planes, so its solids can be listed completely.
3. 15 planes with starts at all 12 types.

Point 1 is answered: the four solids with 8 faces and the solid of the rule with 12 are exact limits with four and six points and no copy. But the frame explains little: every second random set of planes fits it as well as the 12 types do ([page](../2026-12-26-judgement/README.md)).

## How to repeat

    cd research/12-faced-polyhedron/reviews/2026-12-26-hub
    export T=$(mktemp -d) CC=../2026-12-24-balanced-planes/cc.sh K=../2026-12-24-words-for-fifteen/solids-11.txt
    python3 frame.py $T/frames.txt
    $CC $T/fit fit.cpp 11 && $T/fit $T/frames.txt 1 1 0
    $CC $T/flip flip.cpp 11 && $T/flip $T/frames.txt
    $CC $T/closure closure.cpp 11 && $T/closure $T/frames.txt 1 $T/new.txt
    python3 realize.py $T/frames.txt 12
    (mkdir -p ../../overnight/work/E-261226-03 && cd ../../experiments/E-261226-03-descent-from-glued-solids && python3 -c "import descend; descend.binaries(11)")
    $CC $T/hub11 hubwalk.cpp 11 -I ../../overnight/work/E-261226-03 -I ../2026-12-24-balanced-planes && $T/hub11 1 50 5000 14 0.25 3000 $T/solids.txt "0" $K

The line before the last makes the patched headers that `hubwalk.cpp` needs. Python with numpy and scipy.
