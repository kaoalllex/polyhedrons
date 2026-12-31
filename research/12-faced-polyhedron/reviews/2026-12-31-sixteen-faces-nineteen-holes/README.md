# 16 pairwise adjacent faces with 19 holes (2026-12-31)

Six solids with different face maps, [`solid-1.json`](solid-1.json) to [`solid-6.json`](solid-6.json): 16 faces, every two of them share an edge, V 104, E 156, 19 holes, a half-turn. When they drift, that is move at random and stay complete, eight more maps appear: [14 face maps](face-maps.txt), one line for each, all through both exact checks. All 412 face maps known before have 21, the number of the even rule.

* **Checks**: `verify_candidate.py --all-pairs` and `witnesses/verify_s1_cells.py` say PASS and OK for all six raw solids (two have the same map), damaged copies fail. The independent program [`verify14.py`](../2026-12-31-fourteen-faces-thirteen-holes/check/verify14.py), written from `SPEC.md` alone by another AI session, accepts all five and refuses two damaged copies. All in whole numbers. No human has checked them.
* **Structure** (solids 1 to 5): four bundles of four nearly equal planes. Two bundles (images of each other) are two parallel thin plates each, the two others two plates that cross. The solid with 12 faces and 8 holes has one plate in each of the first two bundles; [14 faces with 13 holes](../2026-12-31-fourteen-faces-thirteen-holes/README.md) have two and one.

| Faces | Parallel plates | Crossing plates | Holes | Even rule |
|---|---|---|---|---|
| 12 | 1 + 1 | 2 + 2 | 8 | 10 |
| 14 | 2 + 1 | 2 + 2 | 13 | 15 |
| 16 | 2 + 2 | 2 + 2 | 19 | 21 |

Solid 6 is of another kind: 2 + 2 + 6 + 6 sheets, the new plates lie at the two bundles that had two crossing plates each.

So each has two holes fewer than the rule. CONJECTURE: k + l parallel plates and 2 + 2 crossing ones give a solid for all k, l >= 1, with (n - 2)(n - 4)/8 - 2 holes and n = 2k + 2l + 8 faces.

## How they were found

[`src/grow.cpp`](src/grow.cpp) is the growth with a half-turn of 2026-12-27 with the two patches of E-261228-01 and a new start: a plate parallel to the plate that a bundle has, and its image. Gap and thickness of the new plate are drawn as in the solids with 14 faces.

1. From the 117 solids with 12 faces and 8 holes ([starts](../2026-12-31-fourteen-faces-thirteen-holes/starts-12.txt)), limit 20 holes, walks of 6,000 steps ([`src/symq.sh`](src/symq.sh)): after about 14 core-minutes one state with one missing orbit of pairs, axis code 68438717 crrrrcrc ([its family](src/start-one-orbit.txt)); 48 other families stopped at three.
2. All steps from this state, code fixed: 8 cores, 85 s, six solids, the first after 25 s.
