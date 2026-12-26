# Checks behind the final version of the strategy, 2026-12-25 (evening)

For the [final version](../strategy-review-2026-12-25-final.md). NUMERICAL, planning only. **No solid with a new number of faces**; a search without a hit excludes nothing.
Words as on the [blocks page](../2026-12-25-blocks/README.md). A *place* says which planes of the two solids coincide, a *walk* is one visit to a place, a *right* place is one where a known solid lies.

**Correction, 2026-12-26**: the 494 types with 12 faces are 362 up to mirror images ([exact names](../2026-12-26-judgement/README.md)).

**In short.** The search was nearly blind because every walk began at the same planes, not because the walks were short. A random start (`BURN`, new in `glue.cpp`) repairs it for 11 and for 12 faces. The limit of 12 exceptions has to go. For 15 faces the known solids with 11 faces single out one place in fifteen.

## The start

Only right places (32 for 11 faces, 12 and 24 for 12 faces), the types of earlier walks forgotten (`CLEAR=1`), 45 to 50 s on one core for each row; the rows with filters are two runs each, without a limit of exceptions and with 32, which makes no difference here:

| Solids | Start of every walk | Types per walk | Walks with a solid |
|---|---|---|---|
| 11 faces | planes of the file | 40 | 1 of 1,072 |
| | planes of the file | 2,000 | 9 of 12 |
| | random | 40 | 7 of 973 |
| | random | 400 | 9 of 142 |
| 11 faces, `XBLOCKS=2 NOCORE=2` | random | 40 | 34 of 2,953 |
| | random | 200 | 39 of 1,239 |
| 12 faces from K1, K2 | planes of the file | 40 | 1 of 1,045 |
| | random | 40 | 7 of 898 |
| 12 faces from K3, K4 | planes of the file | 40 | 113 of 612 |
| | random | 40 | 33 of 758 |

* For 11 faces deep walks and random starts find about equally many solids per second, but random starts make 80 times as many visits. For 12 faces random starts are better (30 of 874 walks against 4 of 18 deep ones in the same time, all 36 places). So one setting, random start and 40 types, serves for everything.
* **The control with 12 faces was not blind.** K3 and K4 in `solids-8.txt` are eight planes of known solids with 12 faces (`checks.py start`), so their walks began next to a solution. That made them four times too good.
* Length of the random start: cross-ratios of the planes stop drifting after 10,000 steps at the latest for the solids with 8 faces and three types with 12, after about 30,000 for the solid of the even rule.
* Blind control for 11 faces with 10,000 steps, 40 types and both filters. All 2,304 places, seeds 601 to 608, 100 s each: 4 walks with a solid. The shorter list that the search for 15 uses (`JB="0 1"`, first line of `solids-7.txt`; 8 of its 192 places hold all 12 known types), seeds 701 to 708, 60 s each: 4 walks with a solid, about 4 expected from the table. So **one in two core-minutes**; the old settings gave one in 67.

## The limit of exceptions

| At most so many exceptions | 12 | 24 | 32 | no limit |
|---|---|---|---|---|
| Found of 40 types with 12 faces, drawn from the 494 glued with K1 or K2 | 0 | 2 | 40 | 40 |
| Found of 40 types, drawn from the 1,761 glued with K3 and K4 only | 0 | 0 | 0 | 40 |
| Seconds per walk with 15 planes, first places (below) of the 494 types | 0.8 | - | 3.0 | 2.4 |
| The same for the solid of the even rule | 2.3 | - | 4.6 | 15 |

A limit of 32 saves nothing except for the even rule, and with 15 planes there are twice as many cells, so more room for exceptions. The plan uses no limit. The prices come from 17 to 133 walks each, so they are rough. Over all places a walk without a limit costs 0.43 s for the 494 types and 1.4 s for the rule.

## First places for 15 faces

In the 12 known types with 11 faces the beam lies on K1 or K2 in 8 of 192 places ([`right-11.txt`](right-11.txt): solid, two pairs of planes, turned or not). Each of the 494 types glued with K1 or K2 has two such parts, so in 8 of its 120 places the beam lies on a part in the same way: 3,952 places of 59,280.
Two places that differ by the half-turn are the same gluing, so these are 1,976 gluings.

* On the first places 95 % of the types met (3,191 of 3,366) pass both filters that every known solid with 11 faces passes, on all places of the same types 40 % (1,380 of 3,432). For the solid of the even rule there is no difference (13 and 14 %).
* No solid with 15 faces in these price runs, 22 core-minutes in all. That says nothing yet.

## Repeated from the cross-review

`solids_sat.py`: K1, K2 and K3 are one solid (Röst and Vígh, the even rule), K4 is Mizhaev's. Inside 11 faces there are five solids with 7 faces and one with 8 on the same sides, and one pair covers all planes. Three random planes next to the solid with 8 faces hold a solid with 7 in 15 of 169 cases (9 %).

## How to repeat

`$T/s12.txt` is made as on the [blocks page](../2026-12-25-blocks/README.md#files). `checks.py` needs numpy.

    cd research/12-faced-polyhedron/reviews/2026-12-25-blocks
    export T=$(mktemp -d) CC=../2026-12-24-balanced-planes/cc.sh C=../2026-12-25-final-checks
    head -1 solids-7.txt > $T/s7.txt && $CC $T/solids8 solids.cpp 8
    $CC $T/glue11 glue.cpp 11 -DNA=8 -DNB=7 && $CC $T/glue12 glue.cpp 12 -DNA=8 -DNB=8 && $CC $T/glue15 glue.cpp 15 -DNA=12 -DNB=7
    BAL=0 BURN=10000 PERWALK=40 XBLOCKS=2 NOCORE=2 JB="0 1" $T/glue11 solids-8.txt $T/s7.txt 701 60 $T/eleven.txt
    python3 $C/checks.py sample $T/s12.txt $T $T
    TEST=$T/sample-k12.txt EXC=24 $T/glue12 solids-8.txt solids-8.txt 1 1 /dev/null
    python3 $C/checks.py places $T/types-k12.txt $C/right-11.txt $T $T/first.txt
    BAL=0 BURN=10000 PERWALK=40 XBLOCKS=2 NOCORE=2 JB="0 1" ONLY=$T/first.txt $T/glue15 $T/types-k12.txt $T/s7.txt 1 60 $T/fifteen.txt

The rows of the first table: `TEST` and `PLACES` with `solids-11.txt` (or 60 types with 12 faces) give the right places, `ONLY` and `CLEAR=1` keep to them. Compute of all checks: about 1.3 core-hours, at most eight processes, no run longer than two minutes.
