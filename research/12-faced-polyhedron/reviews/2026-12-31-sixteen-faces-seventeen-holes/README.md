# 16 pairwise adjacent faces with 17 holes (2026-12-31)

[`solid-1.json`](solid-1.json): 16 faces, every two of them share an edge, V 96, E 144, 17 holes. Of the 120 pairs 104 share one edge, 12 two, 4 four. The even rule has 21 holes with 16 faces; [19](../2026-12-31-sixteen-faces-nineteen-holes/README.md) was found earlier the same day.

* **Symmetry of order four**: a quarter turn together with a reflection, (x, y, z) -> (-y, x, -z); its square is a half-turn. Mizhaev's solid with 8 faces has the same one. All planes come in fours, so there are four shapes of faces.
* **Four planes with small whole numbers** give it, the turn gives the other twelve ([witness](../../witnesses/README.md#s1-with-16-faces-genus-17-provenance-and-scope)):

      -4 x + 3 z - 3 = 0
      17 x + 43 y + 36 z + 24 = 0
      53 x - 38 y + 47 z - 24 = 0
      -38 x - 7 y - 31 z + 32 = 0

* **Not thin**: the narrowest gap is 3.8e-3 of the diameter, 0.76 mm in a model 20 cm across (the other solids with 16 faces: at most 0.06 mm). The best possible for this face map is about 4.2e-3; dropping the symmetry does not help (NUMERICAL).
* **A second face map** with 17 holes, [`solid-2.json`](solid-2.json), numbers up to 60, met by drift and again by a new search. Drift also gives two maps with 21 holes that have this symmetry.
* **A core of its own**: on its planes, with the sides as they are, there is no other solid with 7, 8 or 10 to 15 faces (UNSAT-SOLVER, 9,846 questions, once up to the symmetry; nine faces not asked). The solid with 11 faces is the same kind; the solids with 12, 14 and 16 faces and 8, 13 and 19 holes are a chain.
* **Checks** (EXACT): `verify_candidate.py --all-pairs` PASS, `witnesses/verify_s1_cells.py` OK, the independent [`verify14.py`](../2026-12-31-fourteen-faces-thirteen-holes/check/verify14.py) PASS (written from `SPEC.md` alone by another AI session), for the raw solid, the one with small numbers and the second map. Damaged copies fail in all three. No four planes through a point. No human has checked it.

## How it was found

The solids with 12 faces and 8 holes share a core with 8 faces, and this core has an extra symmetry that no search with 12 or 16 faces had used. The walk of the day, [`src/free.cpp`](src/free.cpp), got a group instead of one half-turn (`G4=2`: order four; `G4=1`: three half-turns; `G4=3`: a third of a turn), the search over the cells in [`src/fast.hpp`](src/fast.hpp), too. With 16 planes only four are free.

1. From a tetrahedron the walk finds Mizhaev's solid with 8 faces: 5,391 solids in 8 s on one core.
2. From these, two new sets of four planes, at most 18 holes, wide steps: 6 processes with shared states, 85 s.
3. **A mistake found by the exact check**: the search did not ask whether the solid stays away from infinity. One of the first 6 reported solids and 8 of the next 12 were no real solids. All elements of the group keep one plane, so this plane can be put at infinity and the condition goes into the search (`INF`, on by default with `G4`). With it a new search found the solid again in 140 core-seconds.

Commands, from this folder. One process may need many minutes for step 2; several with different first numbers share their states through `DIR`:

    D=../2026-12-27-day; P=../2026-12-24-balanced-planes; mkdir -p s4
    bash $P/cc.sh walk8 src/free.cpp 8 -I src -I $D -I $P
    bash $P/cc.sh walk16 src/free.cpp 16 -I src -I $D -I $P
    G4=2 LOW=0 LIM=200 IDLE=300 FRESH=.8 TYPE=0 OLD=.5 OLDLOW=.5 NEARP=.3 ./walk8 2 8 0 eight.txt src/tetrahedra.txt
    G4=2 DIR=s4 FRESH=.7 VMAX=4 IDLE=1200 LIM=100 OLD=.3 OLDLOW=.5 TYPE=0 LOWER=1.2 BMAX=60 NEARP=.8 MAXLOW=80 MAXMID=120 MAXCH=400 ./walk16 1 100 18 hits.txt eight.txt

**Controls**: with three half-turns the program finds P1 and P2 with 12 faces from a tetrahedron (67 solids in 70 s; before the condition at infinity 18 in 40 s, two face maps, EXACT). It accepts the planes of the known solid with 16 faces, 21 holes and three half-turns, but did not find such a solid by itself in about 19 core-minutes, so "none" with three half-turns and 16 faces says nothing.
