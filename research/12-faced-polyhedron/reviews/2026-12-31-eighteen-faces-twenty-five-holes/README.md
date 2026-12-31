# 18 pairwise adjacent faces with 25 holes (2026-12-31)

Four solids with different face maps, [`solid-1.json`](solid-1.json) to [`solid-4.json`](solid-4.json): 18 faces, every two of them share an edge, V 132, E 198, 25 holes, no symmetry. The even rule has 28 holes with 18 faces; no other solid with 18 faces was known.

* **Checks** (EXACT): `verify_candidate.py --all-pairs` PASS, `witnesses/verify_s1_cells.py` OK, the independent [`verify14.py`](../2026-12-31-fourteen-faces-thirteen-holes/check/verify14.py) PASS for all four. Copies without one cell fail in all three. One copy without two cells passed; it is a solid of its own, number 4. No human has checked them.
* **How it was found**: the [solid with 16 faces and 17 holes](../2026-12-31-sixteen-faces-seventeen-holes/README.md) gets two more sheets in the first or last gap of one of its four bundles, sides in turn, along the arc of the old ones ([`sheets.py`](../2026-12-31-walk-with-a-group/sheets.py), last argument 0). Then all planes walk ([`gwalk.cpp`](../2026-12-31-walk-with-a-group/gwalk.cpp), no group, at most 27 holes): after about six core-minutes one family lacked two pairs, with five processes on it the first solids came within 85 s.
* **The same start with older solids** (16 faces with 19 holes, plates outside the bundles) had stopped at five missing pairs after 38 core-minutes.
* With at most 24 holes: two missing pairs in four core-minutes from these solids (NUMERICAL, no exclusion). The count of edges allows 18.
