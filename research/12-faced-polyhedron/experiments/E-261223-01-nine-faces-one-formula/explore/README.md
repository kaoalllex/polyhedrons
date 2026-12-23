# Exploratory tests with one formula (2026-12-23)

Follow-up tree of the [plan](../PLAN.md). Everything here is UNSAT-SOLVER at most and holds only for the stated case; the additions of these programs are not covered by [SOUNDNESS](../SOUNDNESS.md).
"Complete" means that the solver finished; "open" is no information. Times are for one core.

    C=$HOME/.cache/sat-build/cadical; clang++ -O3 -march=native -std=c++17 -I$C/src -o anygroup anygroup.cpp $C/build/libcadical.a     # hull.cpp and types/sat.cpp in the same way
    patch -o price.cpp anygroup.cpp price.patch                                                                                        # the price test
    python3 groups.py D3 g,g,x d3_15.grp; OUTWARD=1 GROUP=d3_15.grp ./anygroup G 15 2700                                               # another rotation group
    python3 bundle.py SOLID.json 1,1,3,1,1,1,1,1,1,1,1 x.fix x.cells; NOGAUGE=1 FIX=x.fix CELLS=x.cells ./anygroup 1 13 600            # one plane becomes three
    python3 extra.py SOLID.json 1 x.fix; NOGAUGE=1 FIX=x.fix ./anygroup 1 8 600                                                        # one more plane, free cells
    MAX=0 QUIET=1 CFG=sat ./hull 6 7 60                                                                                                # seven faces, hull type 6

## Other symmetries

| Planes | Rotations | Result |
|---|---|---|
| 8 | three half-turns, two free orbits | complete, 96 sign solutions (names not normalised), 1.6 s |
| 12 | all twelve rotations of the tetrahedron, one free orbit | complete, no solution, 15 s |
| 11 | half-turn, five pairs and one fixed face (control: a solid is known) | not found within 43 min, stopped |
| 10 | rotation by 120 degrees, three free orbits and one fixed face | open after 43 min, stopped |
| 13 | rotation by 120 degrees, four free orbits and one fixed face, two runs | open after about 12 min, stopped |
| 15 | 120 degrees and three half-turns (6 + 6 + 3), two runs | open after about 12 min, stopped |

The missed control at 11 faces says that these runs have no power from 11 faces on. With the frames of a known solid fixed the same solver finds the 11 faces within seconds ([E-261223-02](../../E-261223-02-growth-over-two-frames/README.md)).

## One plane becomes three nearly equal planes

The other planes and all cells between different bundles keep their state; the thin cells and the order of the three planes are free.

| From | To | Result |
|---|---|---|
| 8 faces | 10 | works in 12 of the 16 cases tried |
| 7 faces (Szilassi's solid) | 9 | complete, no solution for any plane |
| [11 faces](../../../witnesses/s1_11_genus8.json) | 13 | complete, no solution for any of the 11 planes |
| 7 faces, one more plane anywhere, all cells free | 8 | complete, no solution (two types of Szilassi's solid, 28 s each) |

## Nine faces without symmetry: the price

* Form of `anygroup.cpp`, one of about 12 to 21 classes (which planes have a corner on the line of two chosen planes: `AT=2,4,5,7`), 12 random branches with ten signs fixed: 6 refuted within 1 s, 2 after about 12 min, 4 open after 15 min. So this class alone costs
  at least 119 core-hours, all of them more than about 1,500.
* **Plane at infinity next to the convex hull** (`hull.cpp`). A projective map can move the plane at infinity close to a facet of the convex hull of the solid. Then the corners of this facet are the last points on their three lines, which gives 18 equalities of signs for each of three corners.
  Every solid has one of nine types: A or B (a face plane supports the solid), 0 to 6 (it does not; which planes the three corners share). Seven faces: 24 sign solutions of type A (Szilassi's solid) in 21 s, none of the types B and 2 to 6 in at most 2 s each; the types 0 and 1 need more planes.
  Eight faces: types B, 2, 3, 6 not finished after 1,000 s and ten million conflicts each. So nine faces are still too expensive.
* In all solids known here with 8, 10, 11, 12, 16 and 24 faces the convex hull is a tetrahedron, no face plane supports the solid, and every hull facet has type 4 (`hull_types.py`). Szilassi's solid has two supporting planes and two facets of type 6.
* **Type by type** (`types/`). Simple arrangements of 5, 6, 7, 8 planes in projective space: 1, 1, 11, 2,628 types (own count, pseudo-planes included); nine planes: 9,276,595 in the literature ([arXiv:2303.14212](https://arxiv.org/abs/2303.14212), rank 5, the same number by duality), about 9.5 million by our sample.
  For one type only the cells are unknown (42 for seven planes, 93 for nine). For seven planes two programs (`census.cpp`, `sat.cpp`) find 259 closed surfaces with all adjacencies in the 11 types; only one of them has a side without a one-sided loop of cells, as every bounded solid needs; so this one is Szilassi's.
  But one type costs 25,000 conflicts already with seven planes, so nine million types with nine planes are out of reach in this form.
