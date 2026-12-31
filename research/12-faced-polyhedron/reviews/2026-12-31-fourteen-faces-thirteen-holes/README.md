# 14 pairwise adjacent faces with 13 holes (2026-12-31)

Two solids, [`solid-1.json`](solid-1.json) and [`solid-2.json`](solid-2.json): 14 faces, every two of them share an edge, V 76, E 114, 13 holes. Before, the fewest holes known with 14 faces were the 15 of the even rule.
Their face maps differ (faces with 14 to 19 and with 13 to 19 corners).

* **Checks**: `verify_candidate.py --all-pairs` and `witnesses/verify_s1_cells.py` say PASS and OK. A third program, [`check/verify14.py`](check/verify14.py), written from `SPEC.md` alone by another AI session that was asked to refute the claim, accepts both, too, and refuses six damaged copies: `python3 reviews/2026-12-31-fourteen-faces-thirteen-holes/check/verify14.py .` from the research folder, 40 s. All in whole numbers. No human has checked it.
* **Thin**: smallest distance between a corner and a foreign face about 2e-7 of the diameter in the raw solid. Polished for the viewer, the thinnest place is 0.13 mm in a model 20 cm across ([witness](../../witnesses/README.md)).

## How they were found

[`free.cpp`](free.cpp): growth without any symmetry. It takes the planes of a known solid with 12 faces and 8 holes (122 of them), adds two planes in general position, moves all planes, and is led by the fewest missing pairs over all solids with at most 14 holes; the search over the cells is the complete one of [`fast.hpp`](../2026-12-27-day/fast.hpp), which works without a symmetry, too. Six processes that share their states; the first solid came after 83 s. In 54 core-minutes three solids, two face maps.

    D=../2026-12-27-day; P=../2026-12-24-balanced-planes; mkdir -p a14
    bash $P/cc.sh free14 free.cpp 14 -I $D -I $P
    DIR=a14 SAME=.5 VMAX=2 ./free14 SEED SECONDS 14 a14/hits-SEED.txt BASES

BASES: the lines of [`bases12c.txt`](../../experiments/E-261227-04-fifteen-from-eleven/bases12c.txt) whose solid has 8 holes. Control: from 8 faces the same program finds a solid with 10 faces and 6 holes in 21 s.

**Why not before**: a solid with 14 faces and a half-turn was never found, and all fast searches asked for one. The only trial without a symmetry laid two new sheets on one face, infinitely close; that always missed one pair (2026-12-27).

## How they are built

* **Four bundles of nearly equal planes, 4 + 4 + 4 + 2.** The solids with 12 faces and 8 holes have the bundles 4 + 4 + 2 + 2 (117 of the 122 used); two new sheets go into one of the small bundles. Leave these two out, and the 12 planes that are left carry the solid with 12 faces and 8 holes again; no other choice of 12 planes carries a solid with 12 faces.
* **Two holes fewer than the even rule**, as with 12 faces: the rule has 10 and 15 holes for these sizes. Inside a bundle of four sheets the rule has 13 or 14 edges, these solids 8 to 11.
* With at most 12 holes: none in 16 core-minutes, fewest missing pairs 3 (NUMERICAL).

## Later the same day: 13 face maps

* **13 different face maps** with 14 faces and 13 holes, all EXACT by both checks.
* **What helped**: the new pair of sheets starts as a *plate parallel to the plate that a small bundle already has*, with gap and thickness as in the first solids (`PRIOR=1`); then long walks, and when a state lacks one pair, all processes on this state. About one solid in one or two core-minutes; without the plate about one in 18.
* The same step with a half-turn gave [16 faces with 19 holes](../2026-12-31-sixteen-faces-nineteen-holes/README.md). A program with more options: [`gwalk.cpp`](../2026-12-31-walk-with-a-group/README.md).
