# 20 pairwise adjacent faces with 34 holes (2026-12-31)

Four solids with different face maps, [`solid-1.json`](solid-1.json) to [`solid-4.json`](solid-4.json): 20 faces, every two of them share an edge, V 172, E 258, 34 holes, a half-turn. The even rule has 36 holes with 20 faces. [All 16 solids of the search](solids-raw.txt) have 34 (planes in the chart of the program, NUMERICAL but for the first four).

* **Checks** (EXACT): `verify_candidate.py --all-pairs` PASS, `witnesses/verify_s1_cells.py` OK, the independent [`verify14.py`](../2026-12-31-fourteen-faces-thirteen-holes/check/verify14.py) PASS for the four solids; copies without one or three cells fail. No human has checked them.
* **How it was found**: the [solid with 16 faces and 17 holes](../2026-12-31-sixteen-faces-seventeen-holes/README.md) gets two more sheets in the first or last gap of a bundle, along the arc of the old ones, and their images under the half-turn ([`sheets.py`](../2026-12-31-walk-with-a-group/sheets.py), last argument 0,1). The walk ([`gwalk.cpp`](../2026-12-31-walk-with-a-group/gwalk.cpp), `GROUP=C2`, at most 35 holes) mixes new starts with the best families: 16 solids in 32 core-minutes, the first within 11; seven families came down to one missing orbit.
* Starts from the solids with 16 faces and 19 holes had stopped at six missing orbits after 46 core-minutes.
