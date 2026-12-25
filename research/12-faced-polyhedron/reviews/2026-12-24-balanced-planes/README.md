# Balanced planes, 2026-12-24 (exploratory, not a pre-registered experiment)

What the known solids have in common, and searches for 13 and 15 faces that use it. No solid with a new number of faces. Ideas: [I-261224-02](../../ideas/I-261224-02-balanced-planes.md) (balance), [I-261224-01](../../ideas/I-261224-01-words-on-the-core-edges.md) (words).

| File | What it does |
|---|---|
| `balance.py` | exact: at every point of three planes, how many other planes have it on the inner side; for stored solids and for sizes of the even rule |
| `removable.py` | exact: planes that can be taken away so that the others are balanced, and the type of the rest (found in the afternoon, end of this page) |
| `structure.py` | exact: which kinds of cells are solid; planes that are neighbours (no point of three others between them) |
| `grp.hpp`, `arr21.hpp` | the search of [E-261223-10](../../experiments/E-261223-10-all-arrangements-of-nine-planes/README.md) for up to 21 planes with a symmetry, a number of allowed missing pair orbits, forced cells and a node limit |
| `cgeo.hpp`, `cgeo2.hpp` | planes in the coordinates of the [core tetrahedron](../../ideas/I-261223-16-core-tetrahedron.md) with one or two half-turns; `THR=1`: threshold rule (below) |
| `archb.cpp` | **the best search**: planes walk among balanced sets, energy = exact least number of missing pair orbits, a pool of types for every energy |
| `words.py`, `wordb.cpp`, `wordm.cpp` | all words on the core edges made of known pairs; balanced planes with a given word |
| `basesol.cpp`, `ext.cpp` | a known solid with 8 or 12 faces plus three planes |
| `balw.cpp`, `scan.cpp` | random balanced planes; random planes with any rotation group, every type once |

    export THR=1
    ./cc.sh archb11 archb.cpp 11 && M=100000 STOP=1 ./archb11 2 110 1 eleven.txt                       # 11 faces from nothing: 58 s, seed 3: 24 s
    python3 words.py all 13 w13.txt && ./cc.sh wordm13 wordm.cpp 13 && ./wordm13 w13.txt 0 1 1 1 1 o13.txt
    ./cc.sh balw8 balw.cpp 8 && ./balw8 1 3 1 e8.txt && ./cc.sh basesol8 basesol.cpp 8 && ./basesol8 e8.txt > b8.txt
    ./cc.sh ext11 ext.cpp 11 && RULES=3 CHAIN=30 ./ext11 b8.txt 2 100 eleven.txt

## What the known solids share

* **Balance** (exact for the stored solids with 10, 12, 14, 16 and 24 faces and 14 sizes of the even rule with 8 to 24): at every point where three planes meet, (n - 4)/2 or (n - 2)/2 of the other n - 3 planes have it on their inner side, never another number.
  With 11 faces the numbers are 3, 4, 5; with one more plane g all 12 planes are balanced (all 12 types with a half-turn). For 18 of 30 solids, and for Szilassi, g can be infinity turned over. Not strict: some solids with 12 faces and only a half-turn are one step away.
* **Cells**, even rule: every cell with the most inner planes is solid, and every cell one level lower that touches three or more of them; some that touch two; none that touch fewer. With 11 faces this fails.
* **Threshold** (all solids looked at): inside the core tetrahedron a cell with k or more of the other planes on its inner side is solid, with k - 3 or fewer empty, k = (n - 4)/2, for odd n (n - 3)/2; only two levels are open.
* **Smaller solids inside** (30 solids with 11 faces and six with 12 looked at): a solid with 11 faces contains one with 8 (three planes left out) and several with 7, none with 9 or 10. P1 with 12 contains two with 8, none with 7, 10 or 11. Outside the small solid and outside all new sheets everything is empty; inside it and inside all new planes everything is solid.
* Eleven faces with a half-turn: 12 types of planes, 30 solids; the walk from known solids and the walk over words both give this number. Twelve faces with a half-turn: at least 135 types.

## Searches

| Way | Control | Target |
|---|---|---|
| exact search with the symmetry on given planes | 11 planes 0.5 ms, all 30 solids; 16 planes with two half-turns 0.44 s, 128 solids on each of three known sets | 15 planes: 30 ms on random balanced sets, seconds near good ones |
| random planes, all types with a symmetry | half-turn: 7 and 8 planes, all known solids, no other; 9 planes, 8,105 types, none | fivefold, 15 planes: 18,339 types, nearly all, none; threefold, 9 and 10 planes: none |
| words made of known pairs, balanced planes | 122 words with 11 planes: only the known one carries a solid, 3 of 359 types | 13 planes: 1,763 words, 163,761 types, none. 15 planes: 2,008 words, 68,460 balanced types, none; thin, 34 per word |
| solid + 3 planes | 8 to 11: one hit in about 70,000 types | 12 to 15: about 29,000 tests in short runs, partly the same types, none; far too few |
| `archb`, from nothing | 11 faces: 58 s and 24 s on one core (without balance 406 s and 358 s); 12 faces: none in 110 s, twice | see the end of this page |

**Failed**: balance as a term of the annealer `fb` (14 s runs, not better); a cheap energy with few nodes (everything reaches 1 and stays there); the 11 planes and g are no arrangement of a known solid with 12 faces, and no known one with 12 minus a plane carries 11.

**`archb` at 13 and 15 planes, 100 s on one core each** (`M=3000`, seed 3): 13 planes 7,831 types, 4.6 ms per search, no solid; the search never hit its last limit. 15 planes 2,624 types, 13 ms per search, no solid, 1,345 types left undecided after 20,000 nodes (`FULLM`). With this node limit the energies are only lower bounds; on 11 planes the exact energy (`M=100000`) was what helped, so its price at 13 and 15 has to be measured before a night.

## The same afternoon

**The gate for a night with `archb` is not passed.** Exact energy (`M=100000`), one core for each run:

| Planes | Time | Types | One search | Lowest energy | Solids |
|---|---|---|---|---|---|
| 12 (control) | 300 s, seeds 3 and 4 | 129,746 and 108,949 | 1.4 and 1.8 ms | 3 and 2 | none |
| 13 | 100 s | 3,502 | 15 ms | 7 | none |
| 15 | 100 s | 222 | 173 ms | 173 types undecided | none |

So the search from nothing is good for 11 faces only.

**A vote of the planes does not describe the solids** (failed idea): for the stored solids with 10, 11, 12, 14 and 16 faces there are no weights of the planes such that a cell is solid exactly if the weights of its inner planes reach a bound. Linear program, also with infinity as one more plane.

**New: two removable planes** (exact, [`removable.py`](removable.py)). In every solid with 11 faces looked at, the seven stored ones with integer planes and 29 fresh ones of `archb` (floating point), there are exactly two planes, b and d of the core, such that the other ten are balanced without any extra plane.
These ten planes always have the same neighbourly complex (corrected on 2026-12-25: the program compares which five planes have a positive relation, not the whole arrangement; the 12 types with a half-turn have 12 different arrangements of these ten planes, see [blocks](../2026-12-25-blocks/README.md)). It is not the complex on which the solids of the even rule with ten faces stand, and it has no two neighbouring planes, so it does not come from a bundle.
As a condition in the search (planes without b balanced, instead of the extra plane g) it is no breakthrough: 11 planes, three seeds of 50 s each, solids in two runs (after 8 s and 29 s), with the old condition in one (23 s). Too few runs to call it faster.

**Next**: not a night with this program. The proposal is [15 faces in two steps](../../ideas/I-261224-03-fifteen-faces-in-two-steps.md).
