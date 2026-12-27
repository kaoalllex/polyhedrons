# The known solids are glued from solids with 7 and 8 faces, 2026-12-25 (exploratory, not a pre-registered experiment)

Checks made for the [strategy review](../strategy-review-2026-12-25.md). **No solid with a new number of faces.** Counts come from programs with floating-point signs (NUMERICAL, planning only) unless a label says otherwise; a search without a hit excludes nothing.
All solids here have a half-turn; planes are named as in [words for fifteen](../2026-12-24-words-for-fifteen/README.md): core a b c d, pairs of sheets 0 0', 1 1', ..., and x, the plane that the half-turn keeps.

**In short.** A solid with 11 faces is a solid with 8 and one with 7 faces laid over each other so that they share four planes: 8 + 7 - 4 = 11. In the same way 8 + 8 - 4 = 12, and the planes with 16 faces are four groups of four in a ring.
Seen in space, the three planes that make 8 into 11 are a *beam* along the line where two thin plates cross; beam and plates are the solid with 7 faces. So 7 = 4 + 3 and 11 = 8 + 3, while 5 = 2 + 3 and 9 = 6 + 3 fail because there is no solid with 2 or 6 faces. The next ones would be 13 = 10 + 3 and 15 = 12 + 3 = 11 + 4.
Two other sessions that saw the solids but none of our ideas found the same structure by themselves, one the gluing ([report a](reviewer/fresh-a.md)), one the beam ([report b](reviewer/fresh-b.md)).

**Corrections, evening of 2026-12-25** ([cross-review](../strategy-review-2026-12-25-cross.md), [final checks](../2026-12-25-final-checks/README.md)). The text and the numbers below are left as they were.

* K1, K2 and K3 are one solid with three half-turns, that of Röst and Vígh and of the even rule; K4 is Mizhaev's. Without asking for the half-turn a solid with 11 faces holds five solids with 7 faces; one of them covers all planes together with the 8.
* "7 = 4 + 3" says nothing: any four planes in general position carry a tetrahedron. The pattern "even + 3" rests on 11 alone.
* All searches below began every walk at the same planes and missed most solids for that reason. `glue.cpp` now has a random start (`BURN`).
* The control with 12 faces was not blind: K3 and K4 were cut out of known solids with 12 faces.
* `EXC=12` loses nearly all known types with 12 faces. Do not use it for a search that is meant to say something.
* 2026-12-26: the "3,350 types" with 12 faces are 2,647, mirror images were counted twice; and they are one family of many. **Balance is no law**: every second one of them is 8 to 12 steps away, a new family with genus 8 is 36 to 60 away ([page](../2026-12-26-judgement/README.md)).

## The rule

A *smaller solid inside* is a solid carried by some of the planes, with the same inner sides (`structure.py inner`, `unions`, `plain`, `blocks`).

| Faces | Looked at | Smaller solids that share four planes and cover all planes |
|---|---|---|
| 11 | 12 types (all known) and 17 solids of other searches | always exactly one pair: 7 and 8 |
| 12 | 3,350 types | 8 and 8 in 2,255 types; 1,077 have only inner solids that do not cover, 18 none |
| 12, P1, P2 and the solid of the even rule | 3 | 8 and 8 |
| 16 | the one known set of planes (172 solids) | four groups of four planes in a ring, neighbours carry a solid with 8 |
| 10 | 3 registered solids | 8 and 8 over **six** planes: the even rule adds two planes at a time |
| 14 | 1 | none (two parts of eight planes are too small), but 18 solids with 8 inside |

* **Solids with 8 faces with a half-turn: four variants**, K1 to K4 ([list](solids-8.txt)); the older list had only K1 and K2. Eleven faces use K1 or K2 with the Szilassi polyhedron.
  With 12 faces: K3 and K3 964 types, K3 and K4 782, K4 and K4 15, K1 and K1 429, K1 and K2 65. One type among the 65 is the solid of the even rule; it is the only one in which K1 and K2 share two planes of the tetrahedron and two of the caps, as 11 faces do.
* **Blocks.** The inner normals of eight planes with a solid have twelve positive five-sets: a tetrahedron with four caps. All 12 types with 11 faces hold exactly three such blocks, two of them with x, and five pairs of planes in no block. With 12 faces there are several classes.
* **Balance.** Without one plane all others are balanced: for 7 faces this holds for four planes, for 11 faces for two (b and d). With 12 and 16 faces the solids are balanced or nearly so.
* **The parts do not survive unchanged**: of the 14 and 24 corners of the two parts of a solid with 11 faces only 6 and 12 are corners of the whole.
* **Cells.** Outside the smaller solid and outside all other planes: always empty. In the smaller solid and inside three of the three or four others: always solid (11 and 12 faces; a few exceptions with 16).
  With both parts known: a cell in both is solid and a cell in none is empty, with at most 8 exceptions for 11 faces and for the solid of the even rule with 12, and 10 for 16 faces (up to 50 for other types with 12). A limit of 12 exceptions (`EXC=12`) makes the exact search for 15 faces 13 times faster (0.4 s instead of 5 s) and is not complete.

**Correction.** The ten planes left in a solid with 11 faces without b have one *neighbourly complex*, but 12 different arrangements; the page of 2026-12-24 said "one and the same type".

## Searches

| Step | Program | Result |
|---|---|---|
| 8 to 11 (control) | `step3.cpp`: pair and x at once, balance without b, blocks | 2 of 5 runs of 40 to 45 s find a solid |
| 8 and 7 to 11 (blind control) | `glue.cpp`, all places | 3 types with a solid in 7 core-minutes, eight seeds; in the right places alone 7 in half a minute |
| 8 and 8 to 12 (blind control) | `glue.cpp`, all places | 10 types with a solid in 4 core-minutes, three seeds; in the right places alone 366 in 45 s (genus 11), and the solid of the even rule after 3 s |
| 12 and 8 to 16 | `glue.cpp` | no control: 3 s for one search even with `EXC=12`, and the known planes were not met among 40,000 balanced types |
| 12 to 15, direct | older version of `step3.cpp`, 3 x 45 min | 36,597 types of 14 planes, 222,122 places of x, searched completely (10 cut), no solid |
| 12 and 11 to 15 over a common 8 | older version without balance, 2 x 45 min | 61,800 types, no solid; almost none of them balanced |
| 12 of the even rule and 11 to 15 | `glue.cpp`, `EXC=12`, 45 min | 6,890 balanced types, no solid; estimate of all: 30,000 to 70,000 |
| 11 and 8 to 15 over b d 0 0' | `glue.cpp`, `EXC=12`, 45 min | 27,143 balanced types, 7,731 with a core and searched, no solid |
| **12 and 7 to 15** | `glue.cpp`, `EXC=12`, `XBLOCKS=2` | 5 x 14.5 min: 158,100 balanced types from about 15 % of the places, 36,677 of them with x in two blocks and a core, each searched in about 30 ms; no solid. **The next step**: the other places, and more types per place |
| 11 and 11 to 15 over a common 7 | `glue.cpp` | never balanced in 396 gluings (at least 28 points off), so not searched |

* **A solid with 12 faces without any one pair of planes and with one new plane x is never a solid with 11 faces** (`structure.py replace`): all 3,350 types, 1,288 different sets of ten planes, 57,960 places of x, complete. From 8 to 7 faces it works for every pair.
* **Where a part can be glued.** On a solid with 11 faces there are ten choices of two pairs of planes for a new solid with 8 faces. Nine of them allow balance (in 3 to 35 % of the gluings), b d with 2 2' never did in 262 gluings. Most often one of the two pairs lies in the tetrahedron of the new block and one among its caps. The gluings of the first night (12 and 11 faces, tetrahedron on tetrahedron) were balanced once in about 260 gluings, those with the solid of the even rule in half of them.
* **What the blind control with 12 faces says about 15.** 88 classes of places (variants, and which pairs of the tetrahedron and of the caps meet) have balanced planes, about six of them carry solids, and there about one type in a thousand does. With 15 faces the same would mean 10 to 40 core-hours for a first solid, if there is one. The searches above are far below that.

## Rotation groups

**Lemma (PROVED-1, [proof](../../../../proofs/rotations.md)).** *If a solid has a rotation of order k >= 4, then n is a multiple of k and n >= 2k.* Both other sessions found the first part independently.

For 13 faces this leaves the half-turn and the threefold rotation. For 15 faces: half-turn, threefold and fivefold rotation, the odd ones also with half-turns across the axis. The scans of the 13-fold and 15-fold rotation (one type each, no solid) agree with it.

**A hole in the control of `scan.cpp`** (now closed). The name of a type did not say which of the planes kept by the group is at infinity, but the search depends on it. With a half-turn and an even number of planes one name stood for several cases, and the control D2 with 8 planes found 0 to 3 types with a solid, depending on the seed; only one seed had been looked at.
Now it finds 96 types and always 6 with a solid (nine seeds). With an odd number of planes a half-turn keeps one face, which fixes the choice, so the older results for 13 and 15 stand; the numbers of types agree.

| Planes | Group, orbits | Types | Solids |
|---|---|---|---|
| 8 (control) | D2 gg | 96, all | on 6 types, every seed |
| 12 | D3 gg | 10,361, nearly all (69 of them new in the second pass) | none |
| 13 | C4 fggg | 86,833 of about 88,500 | none; excluded by the lemma |
| 15 | D5 vg | 132, all (three runs of different kinds agree) | none |
| 15 | C5 ggg | 18,339, nearly all (2026-12-24) | none |
| 15 | D3 vgg | 3,663,484 in 5.3 core-hours; of the last random sets 12 % were new. Continued 2026-12-27: 7,715,353 after 6.7 more core-hours, 1.2 % new ([E-261227-01](../../experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md)) | none |

To finish the last row took about as long again; its state file (1 GB) is kept on the laptop in `overnight/work/E-261227-01`, outside git. It has a low priority: except for the tetrahedron no known solid has a rotation of odd order.

## Files

| File | What it does |
|---|---|
| `structure.py` | smaller solids inside, unions, blocks, complexes, cell tables, replacing a pair by one plane |
| `glue.cpp` | two known solids over each other, exact search on every new type of planes; `TEST` recognizes known solids |
| `step3.cpp` | known solid + pair of sheets + x |
| `blocks.hpp` | balance, blocks, exact search in core coordinates |
| `solids.cpp` | all solids on given planes (complete search; planes from standard input). With a half-turn and an even number of planes the signs of the given vectors choose one of two cases |
| `solids-7.txt`, `solids-8.txt`, `solid-12-rule.txt` | the smaller solids with a half-turn, and the solid of the even rule with 12 faces |
| `../2026-12-24-balanced-planes/scan.cpp` | rotation groups, now with threads, steps across walls and a saved state |

    cd research/12-faced-polyhedron/reviews/2026-12-25-blocks
    export T=$(mktemp -d) W=../2026-12-24-words-for-fifteen CC=../2026-12-24-balanced-planes/cc.sh
    for n in 7 8 11; do $CC $T/solids$n solids.cpp $n; done
    python3 structure.py unions $W/solids-11.txt $T
    $CC $T/glue11 glue.cpp 11 -DNA=8 -DNB=7 && BAL=0 $T/glue11 solids-8.txt solids-7.txt 1 60 $T/eleven.txt
    $CC $T/glue12 glue.cpp 12 -DNA=8 -DNB=8 && BAL=0 $T/glue12 solids-8.txt solids-8.txt 7 60 $T/twelve.txt
    $CC $T/scan8 ../2026-12-24-balanced-planes/scan.cpp 8 && RAYS=8 PASSES=3 $T/scan8 D2 gg 1 5 $T/out

12 and 7 to 15 with the old settings (new command: [final checks](../2026-12-25-final-checks/README.md#how-to-repeat)) needs $T/s12.txt, the 3,350 types with 12 faces that `walk.cpp` of [words for fifteen](../2026-12-24-words-for-fifteen/README.md) makes in about a minute:

    head -1 solids-7.txt > $T/s7.txt && $CC $T/glue15 glue.cpp 15 -DNA=12 -DNB=7
    BAL=0 XBLOCKS=2 EXC=12 NOCORE=2 JB="0 1" $T/glue15 $T/s12.txt $T/s7.txt 1 2700 $T/fifteen.txt

`structure.py` needs numpy.
