# Fresh look, 2026-12-23 (exploratory, not a pre-registered experiment)

The [survey](SURVEY.md) of the whole project and of the news from outside; findings: [I-261223-17](../../ideas/I-261223-17-repair-plane.md) (repair plane), [I-261223-18](../../ideas/I-261223-18-planes-instead-of-faces.md) (planes instead of faces), [I-261223-19](../../ideas/I-261223-19-one-table-for-all-n.md) (one table for all n), [I-261224-01](../../ideas/I-261224-01-words-on-the-core-edges.md) (words on the core edges).

| File | What it does |
|---|---|
| `fb.cpp` | annealing inside the core tetrahedron, the solid is always closed upwards, infinity is a + b + c + d. A plane moves only to its next event, the counts are kept up to date; `CHECK=k` compares them with a full count (0 wrong in all tests after the repairs). Also starts from given states (`START`) |
| `grow.cpp` | n to n + 2 (with the half-turn n + 4): a plane becomes three nearly equal ones, layers as in the [even rule](../../experiments/E-261222-04-the-rule/README.md); only the places of the new planes are searched. Makes starts for `fb` |
| `rep.cpp` | n to n + 1: one more plane x for every near-solid: all places with the half-turn (`C2`) or random ones (`1`), all pieces that x can cut off or glue on |
| `fa.cpp` | the first, slower annealer; `NEAR=m` writes near-solids with at most m missing pairs (orbits). Still the one that feeds `rep` best |
| `chk.py`, `parts.py`, `cellsjson.py` | exact check; exact list of the pieces of every face; a state as JSON for `witnesses/verify_s1_cells.py` |
| `words.py`, `wordtest.py` | the order of the planes on the core edges; does a random arrangement with a given order carry a solid |
| `symm.py`, `lastx.py` | keep the states with a half-turn; move the fixed plane to the end |
| `start-8-faces.txt` | four solids with 8 faces, the start of everything below |
| `solids-new-annealer.txt` | 12 faces (four without symmetry, one with the half-turn), 14 faces (one). Line format: n, planes in core coordinates, plane at infinity, solid cells |
| `near-misses.txt` | 9, 13, 13, 15 planes with all pairs adjacent but two faces on some planes; 15 planes with two missing pairs and two such planes |

Commands (runs are limited by seconds, so the counts change a little; energy: 1 for a missing pair, 1.6 for an extra piece of a face, with the half-turn both per orbit):

    for f in fa fb rep grow; do clang++ -O3 -march=native -std=c++17 -o $f $f.cpp; done
    NEAR=1 ./fa C2 3 3 0 40 31 300000 .7 .35 .4 near10.txt && ./rep C2 near10.txt 0 1 0 1 > eleven.txt && python chk.py eleven.txt                      # 4 to 11 solids with 11 faces
    EDEF=3.3 PER=10 ./grow 1 start-8-faces.txt 0 1 14 3 0 400 > g.txt; START=g.txt ./fb 1 3 3 0 25 1 100000 .4 .2 .4 ten.txt                          # 6 to 11 solids with 10 faces
    EDEF=5.1 PER=4 ./grow 1 ten.txt 0 1 20 5 0 400 > g.txt; START=g.txt ./fb 1 4 4 0 32 2 100000 .35 .15 .4 twelve.txt                               # 3 with 12
    EDEF=6.1 PER=4 ./grow 1 twelve.txt 0 1 20 21 0 400 > g.txt; START=g.txt ./fb 1 5 5 0 32 21 100000 .35 .15 .4 fourteen.txt                         # 1 with 14
    EDEF=8.1 PER=4 ./grow 1 eleven.txt 0 1 25 5 0 400 > g.txt; START=g.txt EMAX=3.7 PER=3 ./fb 1 5 4 0 34 32 100000 .35 .15 .4 thirteen.txt           # none, lowest 3.2

## Results and failures

| Way | Control | Target |
|---|---|---|
| growth by two planes, no symmetry | 8 to 10: 11 solids in 25 s; 10 to 12: 4 in 64 s; 12 to 14: 1 in 32 s; 14 to 16 from one start: none in 36 s, lowest 3.2 | 11 to 13: none in about 300 s, lowest 3.2 (all 78 pairs, two extra pieces) |
| growth by four planes, half-turn | 8 to 12: 1 in 30 s | 11 to 15: none in about 300 s, lowest 2.6 (one pair orbit and one piece orbit), then 3.2 (all 105 pairs). The merged starts of [E-261222-02](../../experiments/E-261222-02-fifteen-faces-by-merging/CONCLUSION.md) came closer: 1.6 |
| repair plane at random places | known near-solids with 10 faces: 7 solids from 20 | near-solids with 12 faces of `fb`: none in 40 s; the same with its near-solids with 10 faces, so no conclusion |
| near-solids with 14 faces, half-turn | - | lowest 3.2 in 60 s; about 2 is needed |
| taking a plane away | 12 to 11: none in 36 s, lowest 2.6 | 14 to 13: lowest 4.2; the control failed, so no conclusion |

The two near-misses with 13 faces of [E-261223-03](../../experiments/E-261223-03-thirteen-faces-threefold/README.md) have no core tetrahedron, so these programs cannot represent them.

**`on_planes.py` repaired**: with eleven planes a variable of `search.hpp` was two bits too short and solids were lost. Now 16 of 16 known solids are found on the planes of `families/11-faces-16-solids.txt` and 4 on those of `s1_11_genus8.json` (before: none). The run on nine planes was never affected.
