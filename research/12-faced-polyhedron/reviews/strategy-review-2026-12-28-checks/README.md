# Checks behind the strategy review of 2026-12-28

For the [review](../strategy-review-2026-12-28.md); about four core-hours on at most ten cores. Labels as in `SPEC.md` §5; everything is NUMERICAL and planning only unless a label says more. A search without a hit excludes nothing. The *code on the axis* is explained in [I-261228-01](../../ideas/I-261228-01-pattern-on-the-axis.md).

## Two laws of all known solids

`axiscode.py laws` reads 751 stored solids with 7 to 32 faces and 920 codes (many are shapes of the same map; 16 faces dominate). **No exception to either law.**

1. **No corner has three concave edges.**
2. **An edge on the axis is convex exactly if it ends where its line enters the inner side of the end plane.** The two outermost pairs may also be convex and leave. A concave edge that ends by entering would be a corner of law 1.

* No proof. In near solids both laws fail often while many pairs are missing (15 faces, 8 missing orbits: 17 % of the states have a concave corner, 24 % of the codes break law 2) and hold in all 114 states with one missing orbit looked at. So they do not tell the walls with 15 faces from the right way. Of 142 states with two missing orbits 31 have a concave corner, so a proof of law 1 must use nearly all pairs.
* Law 2 gives the types from the ends: of 143 million codes with 15 faces 2.7 million are left (`count`).
* The number of convex corners is n - 4 in the even rule (8 to 32 faces) and in all solids with 16 faces, 6 with 7 and 11 faces, 4, 6 or 8 with 12.

## Codes are made of switches: three codes foretold and found

The 16 codes of the known family with 16 faces read the same from both ends, so half of each says all: pair 1 ends at 5 (convex), 4 or 2 (concave), pair 2 at 3 (convex) or 1 (concave), pair 3 at 2 (convex) or 4 (concave). All 12 combinations occur, and four more with pair 1 at 2 (convex). The new codes of the night look the same: 5 of the 8 combinations of three switches, 23{4r,2c}5{4c,6r}{8r,5r}17 with c c . c . . r c for the types. **The other three were foretold and tried, 5 minutes on two cores each**:

| Code | Solids | First after | Exact checks |
|---|---|---|---|
| 23254817 cccccrrc | 55 | 20 s | 24 of 24 tried pass, 18 face maps |
| 23256517 ccccrrrc | 6 | 108 s | 6 of 6, 6 maps |
| 23256817 ccccrrrc | 7 | 78 s | 7 of 7, 7 maps |

All 31 face maps are new to us, neither in the known family nor among the 253 of the night ([solids](16-faces-three-codes.json); each passed both exact checks, `--all-pairs` and the one from the cells; not in `verify_all.py` yet, so below the label EXACT). None of the three had been tried in the night; growth without a given code had met one of them once, with ten missing orbits. The sixth new code of the night, 53236564, is half of one code of the known family and half of another.

**The halves of the two kinds do not mix**: eight codes with one half of each, 80 s each, stop at 5 to 18 missing orbits, one has no start; a right code shows three or fewer within seconds.

## 15 faces

* **112 codes made in the same way, none looks right**: every end next to its pair on the axis (48 codes with 5 pairs above X), and halves of real codes put together (64), 15 to 20 s from solids with 11 and with 12 faces. Lowest 4 missing orbits; 96 of 224 runs have no start. The 64 codes `three` were not run.
* **The two walls share one conflict** (`price15`, 32 families with one missing orbit): keep the planes and the cells on the axis and force the missing pair to touch. Then five to eight orbits are lost, six in 29 of 32. **If X must touch the second pair below it, it always loses the second pair above it, and the other way round.** 5 of 9 codes with two missing orbits lack one of these two pairs as well, so it is common, not general.
* **A starting point for paper**, the neighbours of X in order around it, half of the way (the other half are the images), numbers as in the code. 11 faces: `1 3 5' 1 4 3' 2`; the second pair below X (4) and the second above it (2) lie side by side there, with only 3' between them. 15 faces, near misses: `1 2' 7 3' 1 5 4 1 7'` without 6, the second pair below; `1 5 3 4 7 5 1' 6 7` without 2, the second pair above.
* **The price is no guide.** With 16 faces it is 2 on the right code (19 of 20). But with 11 faces it is 9 or more in all 17 states of the right code with two missing orbits. So a high price does not prove a wall.

## What tells the right way

Families by missing orbits, edges and convex corners (`axiscode.py levels`):

| Faces | Right way | Others |
|---|---|---|
| 11, at 1 or 2 missing orbits | all 23 states of the right code: 63 edges, 6 convex corners | wrong codes: the same in 66 of 271 |
| 12, at 3 | 78 edges and 6 corners: 7 of 79 families end in a solid; 66 and 8: 4 of 12 | 78 edges and 4 or 8 corners: 0 of 29 |
| 16, at 3 | 156 edges, 8 to 12 corners: 4 of 152 | 156 edges, 4 or 6 corners: 0 of 42 |

With 11 faces the last step adds 12 edges and keeps the number of convex corners. Together with the missing pairs this is a better label than the missing pairs alone. For 15 faces it does not help: the numbers of a full solid are unknown, and the best states (141 edges, 6 corners, no concave corner) look right already.

## 12 faces with an odd number of holes

* **The run for 7 holes in the night could not succeed.** It demanded that all six pairs meet on the axis. Then the axis crosses the surface six times and the number of holes is even ([parity](../../../../proofs/parity.md), Lemma 5, PROVED-1); 6 holes with a half-turn are excluded (FD5). 7, 9 and 11 holes need exactly two *silent* pairs, whose edges do not meet the axis (or six).
* **`silent.patch` adds them to `grow.cpp`** (`SILENT=2`). The states have 60, 72, 84 or 96 edges, that is 5, 7, 9 or 11 holes, as the lemma says. Control: two solids with 11 holes in six core-minutes from 8 faces, one face map, both exact checks passed.
* Codes of the known solids with 11 holes, `-` for a silent pair (`axiscode.py silent`): 2-43-5, 45--22, 55--22, 45--23, 2-5-34, 4-5-33.

* **First look at fewer holes, 8 minutes on 8 cores** (`GMAX`), no solid. At most 9 holes, 32 core-minutes: 14 walks end at one missing orbit (84 edges). At most 7 holes, 32 core-minutes: 19 walks end at two (72 edges), none at one. This says nothing against 9 or 7: a given code made the growth with all pairs on the axis hundreds of times as fast, and for silent pairs it is not built yet.

## The one formula with the code

`formula.py` writes the code into the formula of [2026-12-27](../2026-12-27-day/README.md#one-formula-for-all-face-maps), `formula.cpp` refuses torn faces while the solver runs, about 250 a second with 11 faces (the first try, with 15 faces: 100 a minute). 7 faces: of the 128 codes only 231 ccr is left (UNSAT-SOLVER for the others), each in a moment. 11 faces: one wrong code is refused in 16 s, with the laws as clauses at once; the right code is not found in 40 s, with or without them. So 15 faces cannot be closed code by code in this way.

## Commands

    export T=$(mktemp -d) C=PATH-TO-CADICAL && bash build.sh $T $C
    python3 axiscode.py laws
    python3 codes.py run 16 300 $T/three bases12i.txt,bases12c.txt 23254817:cccccrrc 23256517:ccccrrrc 23256817:ccccrrrc
    python3 codes.py check $T/three
    python3 codes.py run 15 20 $T/five bases11.txt $(python3 codes.py list five)
    python3 formula.py 11 3 $T/f11 laws && $T/formula $T/f11 11 40 0 "23151 crcrr"

`price15`, `price16`, `price11` read the states that `codes.py run` leaves (`s-*.txt`): `$T/price15 STATES 1 20 8 100000`. `silent12` takes the arguments and variables of `grow.cpp`, see `patterns.py` of E-261227-04. Python needs `python-sat` and `numpy`.
