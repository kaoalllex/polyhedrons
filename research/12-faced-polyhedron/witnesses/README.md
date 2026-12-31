# Witnesses: our notable exact objects

This is a curated list of exact objects worth showing or citing: the ones this project built, then four by another
author. It is one entry per object in `witnesses.json`; the data stays in its source file, so nothing is copied twice.
The [solid with 24 faces](#s1-with-24-faces-genus-55-provenance-and-scope) is described below and not in `witnesses.json` yet: it is too thin to show.

| id | Object | Target | Source | Why it matters |
|---|---|---|---|---|
| `lab_s1_16_genus21` | 16 faces, genus 21, all 120 pairs adjacent (103 pairs share one edge, 6 two, 2 three, 4 four, 1 five, 2 six, 2 seven) | S1 | `s1_16_genus21_rule_polished.json` (shown); the first solid with 16 faces: `s1_16_genus21_polished.json`, `s1_16_genus21.json` | every two faces share an edge; the largest such face count in the searched literature is 12 (2026-12-22); since the same day we also have 24 faces, see below |
| `lab_s1_11_genus8` | 11 faces, genus 8, all 55 pairs adjacent (38 pairs share one edge, 14 two, 3 three) | S1 | `s1_11_genus8_polished.json` (shown), `s1_11_genus8.json` | every two faces share an edge; the searched literature (2026-12-22) has such solids with 4, 7, 8 and 12 faces only |
| `lab_s1_14_genus15` | 14 faces, genus 15, all 91 pairs adjacent (76 pairs share one edge, 6 two, 3 three, 3 four, 1 five, 2 six) | S1 | `s1_14_genus15_polished.json` (shown), `s1_14_genus15.json` | we know of no earlier solid with 14 pairwise adjacent faces; a member of the series for every even number of faces |
| `lab_s1_20_genus34` | 20 faces, genus 34, all 190 pairs adjacent (160 pairs share one edge, 16 two, 4 three, 2 four, 6 five, 2 eight) | S1 | `s1_20_genus34_polished.json` (shown), `s1_20_genus34.json` | the lowest genus known to us for 20 pairwise adjacent faces, two below the even rule |
| `lab_s1_18_genus25` | 18 faces, genus 25, all 153 pairs adjacent (131 pairs share one edge, 11 two, 3 three, 4 four, 4 five) | S1 | `s1_18_genus25_polished.json` (shown), `s1_18_genus25.json` | the lowest genus known to us for 18 pairwise adjacent faces, three below the even rule |
| `lab_s1_16_genus17` | 16 faces, genus 17, all 120 pairs adjacent (104 pairs share one edge, 12 two, 4 four) | S1 | `s1_16_genus17_polished.json` (shown), `s1_16_genus17.json` | the lowest genus known to us for 16 pairwise adjacent faces, four below the even rule |
| `lab_s1_16_genus19` | 16 faces, genus 19, all 120 pairs adjacent (98 pairs share one edge, 8 two, 14 three) | S1 | `s1_16_genus19_polished.json` (shown), `s1_16_genus19.json` | two below the even rule |
| `lab_s1_14_genus13` | 14 faces, genus 13, all 91 pairs adjacent (74 pairs share one edge, 11 two, 6 three) | S1 | `s1_14_genus13_polished.json` (shown), `s1_14_genus13.json` | the lowest genus known to us for 14 pairwise adjacent faces, two below the even rule |
| `lab_s1_12_genus8` | 12 faces, genus 8, all 66 pairs adjacent (54 pairs share one edge, 12 two) | S1 | `s1_12_genus8_polished.json` (shown), `s1_12_genus8.json` | the lowest genus known to us for 12 pairwise adjacent faces; far from the shape of the solids known before |
| `lab_s1_12_genus10` | 12 faces, genus 10, all 66 pairs adjacent (53 pairs share one edge, 6 two, 5 three, 2 five) | S1 | `s1_12_genus10_polished.json` (shown), `s1_12_genus10.json` | a member of the series for every even number of faces |
| `lab_s1_12_genus10_no_core` | 12 faces, genus 10, all 66 pairs adjacent (53 pairs share one edge, 2 two, 11 three) | S1 | `s1_12_genus10_no_core.json` | not built around a core tetrahedron, as almost all other solids known to us are; a source of new starts for 15 faces |
| `lab_s1_10_genus6` | 10 faces, genus 6, all 45 pairs adjacent (34 pairs share one edge, 8 two, 2 three, 1 four) | S1 | `s1_10_genus6_compact.json` (shown); the member of the series: `s1_10_genus6_polished.json`, `s1_10_genus6.json` | we know of no earlier solid with 10 pairwise adjacent faces (search of 2026-12-23) |
| `lab_s1_16_genus21_second_kind` | 16 faces, genus 21, all 120 pairs adjacent (103 pairs share one edge, 2 two, 6 three, 2 four, 7 five) | S1 | `s1_16_genus21_second_kind.json` | one of 284 face maps that are not in the family of the solid above; one half-turn instead of three |
| `lab_s1_32_genus105` | 32 faces, genus 105, all 496 pairs adjacent (462 pairs share one edge, the others two to fifteen) | S1 | `s1_32_genus105.json` | a large member of the series for every even number of faces, built in a tenth of a second |
| `lab_15_genus17_103pairs_b`, `_a`, `_c` | 15 faces, genus 17, 103 of 105 pairs adjacent | none, near misses | `near_15_genus17_103pairs_b.json`, `_a`, `_c` | the nearest to a solid with 15 faces so far; in all eleven known the face on the axis lacks one pair of the others |
| `lab_15_planes_105pairs` | 15 planes, genus 17, all 105 pairs of planes adjacent, but two planes carry two faces each | none, a near miss | `near_15_planes_105pairs.json` | every two of 15 planes share an edge of an embedded surface; not a solid with 15 faces |
| `lab_12_genus6_62pairs` | 12 faces, genus 6, 62 of 66 pairs adjacent (58 pairs share one edge, 4 two) | none, a near miss | `near_12_genus6_62pairs.json` (shown), `near_12_genus6_62pairs_open.json` | the counts of the strict problem S0, but four pairs of faces share no edge; not close to a solution |
| `lab_type0_genus3` | 12 faces, genus 3, 48 of 66 pairs adjacent, all adjacencies single | S3 | `experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable_polished.json` | the best exact object: its map can be completed combinatorially to target type 0 by 3 handles (`verification/certificates/type0_handle_completion/`); the subject of ROADMAP E-261101-03 |
| `lab_solid_genus3` | 12 faces, genus 3, 48 of 66 pairs, another map | S3 | `experiments/E-261030-02-solid-first-exact-inner-n12/results/genus3_12faces_48pairs_polished.json` | found from random planes without a given map (solid-first); a dead-end map |
| `lab_s6_10_genus2` | 10 faces, genus 2, 36 of 45 pairs, single adjacencies | S6 (10,2) | `s6_10_2_polished.json` (polished copy of `s6_10_2.json`) | face-minimal in SPEC's cubic single-adjacency class; a positive control on 10 planes; literature novelty not established |
| `fransys_p1`, `fransys_p2` | 12 faces, genus 11, all 66 pairs adjacent | S1 | `external_s1_g11/P1.json`, `P2.json` | by [fransys-code](https://github.com/fransys-code/math-computations/tree/main/face-neighborly-polyhedra), 2026; the first S1 solids with 12 faces known to us |
| `fransys_8_genus2` | 8 faces, genus 2, 26 of 28 pairs adjacent | embedded | `external_octahedra/octahedron_two_holes.json` | by [fransys-code](https://github.com/fransys-code/math-computations/tree/main/eight-face-polyhedra), 2026; see below |
| `fransys_8_torus` | 8 hexagons, genus 1, 24 of 28 pairs adjacent, all adjacencies single | embedded | `external_octahedra/torus_eight_hexagons.json` | by [fransys-code](https://github.com/fransys-code/math-computations/tree/main/eight-face-polyhedra), 2026; see below |

None of them is a solution of the 12-face problem: only `verification/verify_candidate.py FILE --target S0` PASS is one (`SPEC.md` §1).

## S1 with 11 faces, genus 8: provenance and scope

Found on 2026-12-22 by the joint annealing of planes and cells described in `reviews/strategy-review-2026-12-22.md`
(C2 symmetry, seed 604; raw hit in `reviews/2026-12-22-joint-annealing/hits/`). This was a session search, not a
pre-registered experiment. The planes were then moved with the map unchanged and rounded to integers of size at most 5.
Two later runs (seeds 1101 and 801) found solids of the same family of ten types.

* Counts: V=50, E=75, F=11, chi=-14, genus 8. Face sizes: 13 (eight faces), 14, 16, 16. A half-turn maps the solid to itself.
* The file holds the planes, the coherently oriented links and the 47 cells of the arrangement that form the solid.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells, signs of
  points only) share no code; both are in `verify_all.py`, so the label is EXACT. A third checker, written from
  `SPEC.md` alone by a separate AI agent, accepted the raw hit and this file. No human has reviewed it.
* Degeneracies (`SPEC.md` §3): no four planes through a point, no parallel planes, no zero edge. Five triples of planes,
  each made of a swapped pair and the plane fixed by the half-turn, meet only at infinity; none of them is a vertex.
* Smallest features, as shares of the diameter: shortest edge 6.5e-3, narrowest gap 1.0e-3.
* `s1_11_genus8_polished.json` is the same map with the planes moved to open the gaps: narrowest gap 2.8e-3, integers up to 40. The site shows it.
* A walk through valid solids with the half-turn reaches 30 solids with the same counts; they have only 4 different face maps (NUMERICAL; each solid passed one exact check).
* Scope: an S1 object. It is not S0 or S6 (pairs share several edges) and not S5 (genus 8 allows more faces). Novelty
  rests on searches that found nothing, not on a proof.

## S1 with 16 faces, genus 21: provenance and scope

Found on 2026-12-22 by the same joint annealing, kept near two pencils of planes (D2 symmetry, seed 1402, the only hit in 2.8
core-hours; raw hit in `reviews/2026-12-22-joint-annealing/hits/`). A session search, not a pre-registered experiment. The planes
were then moved with the map unchanged, rounded to integers of size at most 35 and stretched 20 times along y for a compact shape
(size at most 128).

* Counts: V=112, E=168, F=16, chi=-40, genus 21. Face sizes: 20 (four faces), 21 (eight), 22 (four). Three half-turns map the solid to itself.
* The file holds the planes, the coherently oriented links and the 292 cells of the arrangement that form the solid.
* Exact checks as for the 11-face solid, both in `verify_all.py`, so the label is EXACT. The planes as found pass at six rounding scales from
  1e-6 to 1e-15. A third checker, written by a separate AI agent, accepted the raw hit and this file. No human has reviewed it.
* It has thin places: shortest edge 6.3e-4 of the diameter, narrowest gap 8.0e-6. Three of the four plane orbits are nearly parallel.
* `s1_16_genus21_polished.json` is the same map with the planes moved to open the gaps: narrowest gap 2.1e-5, integers up to 196. The site showed it until 2026-12-23.
* **The site shows another solid**, `s1_16_genus21_rule_polished.json`: `rule.py` with the sizes (2, 6, 2, 6), planes moved ([commands](../reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid)), integers up to 300. Same counts, another map: face sizes 17 (two),
  19 (four), 21 (two), 22 (two), 23 (four), 24 (two); one half-turn. Narrowest gap 1.2e-4 of the diameter, five times the gap of the first solid. Exact checks as above, in `verify_all.py`; the checker of fransys-code and the one of the separate AI agent accept it. Label EXACT; no human has reviewed it.
* A walk through valid solids with the same symmetry reaches 112 classes of solids with the same counts, by the number of common edges of each pair; they hold at least 128 different face maps (NUMERICAL; [E-261222-02](../experiments/E-261222-02-fifteen-faces-by-merging/CONCLUSION.md)).
  For every one of them the shape search stops at a narrowest gap of 3.8e-5 or less, so a clearly thicker solid needs another family.
* Scope: an S1 object, not S0, S5 or S6. Novelty rests on searches that found nothing, not on a proof.

## S1 with 24 faces, genus 55: provenance and scope

Found on 2026-12-22 in E-261222-04: planes by the [fan rule](../experiments/E-261222-04-the-rule/README.md#the-rule) (four bundles of six nearly equal planes, three
half-turns), cells by annealing, integers of size at most 6,570,816 with the same signs of all determinants as the raw hit.

* Counts: V=264, E=396, F=24, chi=-108, genus 55. Face sizes: 30 (four faces), 33 (eight), 34 (twelve). All 276 pairs adjacent: 250 share one edge, 12 four, 6 five, 4 eight, 4 nine.
* Exact checks as for the 11-face solid, both in `verify_all.py`, so the label is EXACT. The checker of fransys-code and a checker written from the definition by a
  separate AI agent ([scripts](../experiments/E-261222-04-the-rule/reviewer/)) accept it and reject broken copies. No human has reviewed it.
* Degeneracies: no four planes through a point, no three planes with parallel intersection lines, no parallel planes.
* It is extremely thin: the six planes of a bundle differ by 1e-7 to 0.2 of their coefficients. No polished copy yet, so it is not in `witnesses.json` and not on the site.
* Scope: an S1 object, not S0, S5 or S6. Whether 24 faces are new was not searched again; the search of 2026-12-22 for this problem found at most 12.

## S1 with 12 faces, genus 10, without a core: provenance and scope

Found on 2026-12-26 in [E-261226-04](../experiments/E-261226-04-annealing-without-filters/CONCLUSION.md) (unit scale-12-2005, planes near a hub, line 42 of its [list](../experiments/E-261226-04-annealing-without-filters/results/solids-12.txt)) and counted there as one of 64. Its shape was noticed on 2026-12-27, when the owner asked why all solids look alike.

* Counts: V=60, E=90, F=12, chi=-18, genus 10. Face sizes: 14 (four faces), 15 (six), 17 (two). A half-turn maps the solid to itself. Its face map is another one than that of `s1_12_genus10.json`.
* **No core**: for any four face planes and any choice of their sides some cell of the solid is outside two of them ([`shape.py`](../reviews/2026-12-27-outer-shape/shape.py), read from the cells; [what a core is](../ideas/I-261223-16-core-tetrahedron.md)). Lines 11 and 39 of the list have none either; the three face maps are different.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both and the test for a core are in `verify_all.py`, so the label is EXACT. No human has reviewed it.
* The planes were moved with the map unchanged, first for the eye, then so that the narrowest places grow, and rounded to integers of size at most 5200. Narrowest gap 1.0e-3 of the diameter; for `s1_12_genus10_polished.json` it is 6.9e-4, so this solid is not a thin one.
* Scope: S1, genus 10. No solution of the 12-face problem. Twelve faces with ten holes are not new, the shape is new to us; the literature was not searched for it.

## S1 with 20 faces, genus 34: provenance and scope

Found on 2026-12-31 by growth with a half-turn from the solid with 16 faces and genus 17 ([page](../reviews/2026-12-31-twenty-faces-thirty-four-holes/README.md)).

* Counts: V=172, E=258, F=20, chi=-66, genus 34. A half-turn maps the solid to itself.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. The third checker, written from `SPEC.md` by a separate AI agent, accepts four solids with different maps and refuses damaged copies. No human has reviewed it.
* `s1_20_genus34_polished.json` is the same map with integers of size at most 1000, narrowest gap 5.6e-4 of the diameter.
* Scope: S1, genus 34; the count of edges allows genus 23.

## S1 with 18 faces, genus 25: provenance and scope

Found on 2026-12-31 by growth without a symmetry from the solid with 16 faces and genus 17 ([page](../reviews/2026-12-31-eighteen-faces-twenty-five-holes/README.md), four face maps).

* Counts: V=132, E=198, F=18, chi=-48, genus 25. No symmetry.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. The third checker, written from `SPEC.md` by a separate AI agent, accepts all four maps and refuses damaged copies. No human has reviewed it.
* `s1_18_genus25_polished.json` is the same map with integers of size at most 300, narrowest gap 6.5e-4 of the diameter.
* Scope: S1, genus 25; the count of edges allows genus 18.

## S1 with 16 faces, genus 17: provenance and scope

Found on 2026-12-31 by a walk that keeps a symmetry of order four, from Mizhaev's solid with 8 faces ([page](../reviews/2026-12-31-sixteen-faces-seventeen-holes/README.md), two face maps).

* Counts: V=96, E=144, F=16, chi=-32, genus 17. Eight faces have 17 corners, eight have 19. The turn (x, y, z) -> (-y, x, -z) maps the solid to itself; its square is a half-turn.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. The third checker, written from `SPEC.md` by a separate AI agent, accepts it, too; damaged copies fail in all three. No human has reviewed it.
* `s1_16_genus17_polished.json` is the same map with integers of size at most 53, narrowest gap 3.8e-3 of the diameter, more than ten times that of the solid with genus 19.
* Scope: S1, genus 17; the count of edges allows genus 13.

## S1 with 16 faces, genus 19: provenance and scope

Found on 2026-12-31 by growth with a half-turn from the solids with 12 faces and genus 8 ([page](../reviews/2026-12-31-sixteen-faces-nineteen-holes/README.md), five face maps). The even rule and all 412 face maps known before have genus 21.

* Counts: V=104, E=156, F=16, chi=-36, genus 19. Face sizes 18 to 21. A half-turn maps the solid to itself.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. A third checker, written from `SPEC.md` by a separate AI agent for the solids with 14 faces, accepts all five raw solids and refuses damaged copies. No human has reviewed it.
* `s1_16_genus19_polished.json` is the same map with integers of size at most 300, narrowest gap about 3e-4 of the diameter, wider than that of the solid with genus 21 (1.2e-4).
* Scope: S1, genus 19; the count of edges allows genus 13.

## S1 with 14 faces, genus 13: provenance and scope

Found on 2026-12-31 by growth without any symmetry from the solids with 12 faces and genus 8 ([page](../reviews/2026-12-31-fourteen-faces-thirteen-holes/README.md)). The even rule has genus 15 with 14 faces.

* Counts: V=76, E=114, F=14, chi=-24, genus 13. Face sizes 14 to 19. No symmetry.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. A third checker, written from `SPEC.md` by a separate AI agent that was asked to refute the claim, accepts two solids of the same family with other face maps and refuses damaged copies. No human has reviewed it.
* Degeneracies (`SPEC.md` §3): no four planes through a point, no parallel planes. `s1_14_genus13_polished.json` is the same map with integers up to 194, narrowest gap 6.8e-4 of the diameter, wider than that of the solid with genus 15.
* Scope: S1, genus 13; the count of edges allows genus 10. Whether the literature has a solid of this kind was not searched again; none was known on 2026-12-22 for more than 12 faces.

## S1 with 12 faces, genus 8: provenance and scope

Found on 2026-12-26 in a pilot of [E-261226-04](../experiments/E-261226-04-annealing-without-filters/PLAN.md): the annealer of planes and cells from random planes with a half-turn, seed 101, all planes within 0.02 of one point and its image. A run without this restriction (seed 122) met the same family
([story](../reviews/2026-12-26-judgement/README.md#the-new-solid)). The planes were then moved with the map unchanged and rounded to integers of size at most 38.

* Counts: V=52, E=78, F=12, chi=-14, genus 8. Face sizes: 11 (two faces), 13 (six), 14 (four). A half-turn maps the solid to itself.
* Exact checks: `verify_candidate.py --all-pairs` (from the links) and `verify_s1_cells.py` (from the cells) share no code; both are in `verify_all.py`, so the label is EXACT. The checker of fransys-code accepts it and rejects broken copies.
  A checker written from the definition by a separate AI agent accepted the raw hit and this file, and refused all 77 copies of the raw hit without one cell. No human has reviewed it.
* Degeneracies (`SPEC.md` §3): no four planes through a point, no parallel planes. Narrowest gap 2.1e-3 of the diameter, three times that of the solid with genus 10.
* `s1_12_genus8_polished.json` is the same map with the planes moved for the eye: the long thin cuts and spikes of the faces are gone (sharp corners, below 15 degrees, reach at most 10 % of the diameter instead of 55 % in an earlier draft), and one hole stays open to the eye.
  Integers up to 94, narrowest gap 6.0e-4 of the diameter. The site shows it.
* It has 12 edges more than 66 pairs need; genus 10 has 24 more, P1 and P2 have 30 more. It lies in a family: 77 types of planes met in 45 s of a walk carry a solid with the same counts and face sizes (all 77 pass both exact checks).
* Scope: an S1 object, not S0, S5 or S6. The strict problem needs genus 6 and one edge per pair, and has no solution with a half-turn (FD5).
* **Earlier work**: the four numbers (52, 78, 12, genus 8) are not new. Two solids by other authors have them, too, and in both only 60 of the 66 pairs of faces touch: R. Mizhaev's [equivelar dodecahedron](https://www.researchsquare.com/article/rs-8536858/v1) of January 2026 (exact check here, `L:mizhaev2026c`) and the near-neighbourly dodecahedron of [fransys-code](https://totocaedres.fransys.io/en/totocaedres) with a threefold rotation (the site says so, not checked here). In ours all 66 touch. No earlier solid of this kind with genus below 11 turned up by another author (these pages and a few web searches on 2026-12-26); that is no proof of novelty.

## S1 with 16 faces, genus 21, the second kind: provenance and scope

Found in the night to 2026-12-28 by [E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md): solids grown from 12 faces, then walks from them.

* Counts: V=112, E=168, F=16, chi=-40, genus 21; 103 pairs of faces share one edge, 2 two, 6 three, 2 four, 7 five. One half-turn.
* It is record 25 (from 0) of `results/solids/16-faces-walk.json` there, code on the axis 23454817 ccrccrrc. Here the planes are moved with the map unchanged, for the eye: integers up to 46500, narrowest gap 1.4e-4 of the diameter. The faces are not calm, several are needles; no better shape was found among the 253 maps of that night.
* Exact check: `verify_candidate.py --all-pairs` and `verify_s1_cells.py`, both in `verify_all.py`, so the label is EXACT. No human has reviewed it.
* Scope: S1 only, not S0, S5 or S6. That no path leads from the first kind to this one is NUMERICAL (H-261222-02).

## S1 with 32 faces, genus 105: provenance and scope

Made on 2026-12-28 to see one solid of the series with more than 100 holes: genus (n - 2)(n - 4)/8 is 91 with 30 faces and 105 with 32.

* Planes and cells come from [`rule.py`](../experiments/E-261222-04-the-rule/rule.py) with the sizes (8, 8, 8, 8), 1/eps = 40, 1/delta = 6 and other constants: f_1 = 93/100, g_1 = -3/10, and for i > 1 g_i = 3/2 - 1/i, f_i = 17/20 - g_i/4 + g_i^2/100. With the constants of the rule the solid has four spikes, nine times as long as the tetrahedron in its middle; their length is f_1 / |g_1|, here 3.1, and does not depend on the number of faces.
* Counts: V=480, E=720, F=32, chi=-208, genus 105. Three half-turns.
* It is extremely thin: in a model 20 cm across the thinnest wall would have 3e-10 mm. So the site keeps 15 digits of its corners.
* Exact check: `verify_candidate.py --all-pairs` and `verify_s1_cells.py`, both in `verify_all.py`, so the label is EXACT for this solid. The written proof uses the constants of the rule, not these.
* Scope: S1 only.

## Near misses with 15 faces and 17 holes: provenance and scope

Eleven solids with 15 faces are known in which 103 of the 105 pairs of faces share an edge. The first came on 2026-12-27 ([story](../reviews/2026-12-27-day/README.md)), ten more in the night after it ([E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)). Three are shown.

* Counts of all eleven: V=94, E=141, F=15, chi=-32, genus 17, one half-turn. The face that the half-turn keeps in place, number 15, misses one pair of faces that the half-turn exchanges.
* `near_15_genus17_103pairs_b.json` has the map of the first one; `_a` and `_c` are records 1 and 6 (from 0) of [the ten](../experiments/E-261227-04-fifteen-from-eleven/results/near/15-faces-103-of-105.json). The planes are moved with the maps unchanged, for the eye: integers up to 3898, narrowest gaps 3.1e-4, 5.7e-4 and 4.9e-4 of the diameter.
* Exact check: `verify_candidate.py` (embedding) and the number of adjacent pairs, in `verify_all.py`, so the label is EXACT.
* Scope: not S1. Nothing follows from them for or against a solid with 15 faces.

## 15 planes with two faces in two pieces: provenance and scope

Found on 2026-12-27 by a walk through sign tables that lets a face fall into pieces; planes for the table were found afterwards ([story](../reviews/2026-12-27-day/README.md#sign-tables-with-all-105-pairs)).

* Counts: V=98, E=147, 17 polygons in 15 planes, genus 17. Every two planes share an edge of the surface (105 of 105 pairs). Planes 5 and 6 carry an 11-gon and a 6-gon each. A half-turn maps the solid to itself. Integers up to 10,000.
* Exact check: `verification/check_pieces.py`, which allows several faces in one plane; it is in `verify_all.py`, so the label is EXACT. On 15 known solids it agrees with `verify_candidate.py`, and it refuses damaged copies of them. No human has reviewed it.
* Scope: not S0 to S6. A face of S1 is one simple polygon, so this is no solid with 15 pairwise adjacent faces. In the viewer the pieces are faces 5 and 6, and 7 and 8.

## Near miss with 12 faces and 6 holes: provenance and scope

Found on 2026-12-27 while solids with at most 7 holes were searched, by growth from solids with 8 faces ([story](../reviews/2026-12-27-day/README.md#12-faces-with-7-holes)); one of 38 solids of this kind.

* Counts: V=44, E=66, F=12, chi=-10, genus 6, every face an 11-gon. 58 pairs of faces share one edge, 4 pairs two, 4 pairs none. A half-turn maps the solid to itself.
* Exact check: `verify_candidate.py` (embedding) here and on the unpolished solid, which the cell checker `exact.py` accepts too. Both polished files are in `verify_all.py` with the number of adjacent pairs, so the label is EXACT. No human has reviewed it.
* Two shapes of the same map, planes moved for the eye: `near_12_genus6_62pairs.json` has calm faces without long thin cuts (integers up to 9706, narrowest gap 6.3e-4 of the diameter), the site shows it; `near_12_genus6_62pairs_open.json` shows two of its holes at once (integers up to 4393, narrowest gap 6.0e-4).
* Scope: not S0, S1, S3, S5 or S6. A solution of S0 has no half-turn (FD5).

## S1 with 10 and 12 faces from the rule: provenance and scope

Written down on 2026-12-23 in E-261222-04 without any search: `rule.py` with the sizes (4, 2, 2, 2) and (4, 2, 4, 2). The [proof](../../../proofs/even-number-of-faces.md)
(PROVED-1) gives such a solid for every even number of faces from 8 on; these two are the examples we can also show.

| File | V, E, F | Genus | Face sizes | Edges per pair | Integers up to | Shortest edge, narrowest gap |
|---|---|---|---|---|---|---|
| `s1_10_genus6_polished.json` | 40, 60, 10 | 6 | 11 (four), 12 (three), 13 (two), 14 | 34 pairs one, 8 two, 2 three, 1 four | 29 | 2.1e-3, 1.4e-3 of the diameter |
| `s1_10_genus6_compact.json` | 40, 60, 10 | 6 | 11 (five), 12 (two), 13, 14 (two) | 34 pairs one, 8 two, 2 three, 1 four | 300 | narrowest gap 1.7e-3 |
| `s1_12_genus10_polished.json` | 60, 90, 12 | 10 | 13 (two), 14 (four), 16 (four), 17 (two) | 53 pairs one, 6 two, 5 three, 2 five | 59 | 1.8e-3, 6.9e-4 |

* `s1_10_genus6_compact.json` is not a member of the series: it is another of the 16 solids on the ten planes of `s1_10_genus6.json`, chosen because it can be made more compact; its planes were then moved. The site shows it.
* `s1_10_genus6.json` and `s1_12_genus10.json` are the same maps as the polished files, with the planes of the rule (eps = delta = 1/100, narrowest gap 1e-10). The solid with 12 faces has a half-turn symmetry.
* Exact checks as for the 11-face solid, all five files in `verify_all.py`, so the label is EXACT. The checker of fransys-code accepts them and rejects broken copies; a checker written from the definition
  by a separate AI agent accepted the two solids with the planes of the rule. No human has reviewed them.
* Twelve faces were known at genus 11 only (P1, P2 above); this one has genus 10. Since 2026-12-26 there is one with [genus 8](#s1-with-12-faces-genus-8-provenance-and-scope). It is no S0 solution: that needs genus 6 and exactly one edge per pair.
* Scope: S1 objects, not S0, S5 or S6. We know of no earlier solid of this kind with 10 faces; this rests on searches that found nothing, not on a proof.

## S1 with 14 faces from the rule: provenance and scope

Written down on 2026-12-23 without any search: `rule.py` with the sizes (6, 2, 4, 2), the same series as the solids with 10 and 12 faces.

* Counts: V=84, E=126, F=14, chi=-28, genus 15. Face sizes: 15 (two faces), 16 (two), 17 (two), 18, 19 (three), 20 (three), 21.
* `s1_14_genus15.json` has the planes of the rule (eps = delta = 1/100). `s1_14_genus15_polished.json` is the same map with the planes moved to open the gaps
  ([commands](../reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid)): integers up to 100, shortest edge 5.4e-4 and narrowest gap 2.0e-4 of the diameter, ten times the gap of the 16-face solid. The site shows it.
* Exact checks as for the 11-face solid, both files in `verify_all.py`, so the label is EXACT. The checker of fransys-code accepts both and rejects broken copies; a [checker written from the definition](../experiments/E-261222-04-the-rule/reviewer/check.py)
  by a separate AI agent accepts both. No human has reviewed them.
* Degeneracies: no four planes through a point, no three planes with parallel intersection lines, no parallel planes.
* Scope: an S1 object, not S0, S5 or S6. Novelty rests on searches that found nothing, not on a proof.

## S6 (10,2): provenance and scope

Found by Claude's `s6_native.py`, seed 903, iteration 4, in dialogue `2026-11-10-strategy`;
recovered and verified by Astra. This was a bounded session check, not a pre-registered experiment.
The session logs contain 45 numerical trials (44 with 30 adjacent pairs, one with 36);
four other workers failed to start because `timeout` was unavailable. No success-rate estimate is claimed.
The source rounds the saved planes to integers at scale 1e9 and coherently orients the face cycles.
Both 1e9 and 1e12 rationalizations passed the standard embedding verifier and a separately written
rational checker; their maps agree. `verify_s6_10_2.py` preserves the latter implementation without
importing project geometry. The canonical source is checked by `verify_all.py`.

The found planes are nearly degenerate (beauty 1.8e-4: margin 5e-7, shortest edge 3e-4 of the diameter,
thinnest face 0.04; one vertex far out, principal axes 10 : 1). The site shows `s6_10_2_polished.json`:
the same map, planes moved by the `code/polish_solid.py` hill climb (a move is kept only if the map is unchanged,
the embedding energy stays 0 and `code/beauty.py` does not decrease), then rounded at scale 1e9. Beauty 4.8e-2
(margin 8.5e-3, edge 5.7e-2, fat 0.22), axes 2.4 : 1. Both verifiers check both files; counts and face sizes agree.
The polished copy adds no mathematical claim; longer polishing reached a plateau (+2 % in 20 more core-minutes).

Counts: V=24, E=36, F=10, chi=-2, genus 2; face sizes 6,6,7,7,7,7,7,8,8,9.
Checks include simple faces, cubic closed connected orientable topology, all 45 face-pair intersections,
distinct vertices, nonzero edges, independent normal triples and nonconcurrent plane quadruples.
The independent algorithm's justification is PROVED-1; AI checks are not human review.
This establishes an object in the S6 class, not a new minimality theorem or literature novelty.
It does not settle S6 (10,3), S1 with nine faces, or S0; there is no claimed geometric continuation to them.

## S6 (10,2) controls of E-261113-02 (`s6_10_2_controls/`)

The 16 realized SAT models of the E-261113-02 calibration rung (`submap=True` (10, 2) formulas, frozen bridge),
copied verbatim from the raw candidate files with their provenance (unit, seed, map hash, raw file sha256).
`candidate-check` on 2026-11-17: all 16 pass `verify_candidate.py --target S6` and `verify_s6_10_2.py` (ACCEPT; V=24,
E=36, F=10, genus 2, 36 adjacent pairs, no unintended intersections). Planes are integers, so every check is exact;
there is no rounding margin to re-check. They lie on 13 distinct maps (canonical map hashes), the drawn Lutz maps listed in the E-261113-02 conclusion,
none of them #739, the map of `s6_10_2.json`: one
witness per map, named by the map's canonical hash prefix, and the three second models as `variants/*_b.json` (the
witness of each pair is the one with the longer shortest edge). The shortest edge is small on some files (squared
length 7.8e-8 on `7a8cea998e09`, 1.4e-10 on the variant `10ff5482cc2b_b`) but exactly positive.
Evidence label EXACT (reproduced by `verify_all.py`). They are control objects for E-261117-03 (C1), not site
models, not a headline, never S0 or S5 objects; literature novelty is not examined.

## Two solids with 8 faces by fransys-code (`external_octahedra/`)

Two of the 1,325 records of the author's [collection of polyhedra with 8 faces](https://github.com/fransys-code/math-computations/tree/main/eight-face-polyhedra),
found there by random sampling (a lower bound, not a complete count). Data licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit for the solids belongs to the source.

* `octahedron_two_holes.json`: V=20, E=30, F=8, genus 2. 26 of the 28 pairs are adjacent, the most among the 339 records
  of genus 2; 16 records reach it, and this one was chosen for its shape.
* `torus_eight_hexagons.json`: V=16, E=24, F=8, genus 1. Every face is a hexagon that touches six of the other seven.
* The `source` field of each file names the repository, commit, file, SHA-256 and record key, and lists the changes: a linear stretch
  by an integer matrix for a compact shape (the map does not change), the sign of the plane constant, neighbour lists instead of vertex cycles.
* `export_site.py --check` in `verify_all.py` verifies both exactly (closed, embedded, expected genus).

## Rules

* **Who adds an entry.** The `candidate-check` skill, after `verify_candidate.py` passes and the object is in a
  `verify_all` check. Each entry needs `id`, `title`, `source`, `target`, `genus` and a short `summary`; a longer
  `note` is optional. An object of another author also needs `who` (the short name in the catalog), `credit` (with the licence) and `url`.
  `variant`, two or three words, tells solids with the same numbers of faces and holes apart. A very thin solid needs `digits` (13 to 15 instead of 6 for its
  corners); then the page also uses a finer tolerance, and the Holes view must show as many loops as there are holes.
  Also optional: `checked` (the section of this file about its checks), `links` (more links), `view` (the direction from which the page
  first shows the solid; choose one with many open holes) and `colors` (for every face a number in the palette of the page).
* **How the site is built.** `export_site.py` re-verifies every entry exactly and writes it into the root `index.html`,
  between the LAB markers.
  * Our models link to their source file on GitHub, the others to their author. The page opens on the first entry.
  * Never edit that block by hand. After changing `witnesses.json`, run `python3 witnesses/export_site.py`.
  * The page sorts its catalog itself: full solids, then partial ones, each by faces and holes. The order of `witnesses.json` counts only between equal
    numbers, and the first entry is the solid that the page opens with. The older solids of other authors are written by hand in `index.html`.
* **Points.** A new solid in the viewer also gets a line in `SOLIDS` of [`images/scale.py`](../../../images/scale.py): its author. The script measures the rest, draws the chart of the main README and prints the table of links; paste the table into the README.
* **What checks it.** `verification/verify_all.py` runs `export_site.py --check`, so the site and this list
  cannot drift apart.
* **Larger data.** The 247-realization archive (`experiments/E-261030-10-realization-archive-climb/results/arch/archive.json`) is a dataset, not a list of
  witnesses. Add one of its records here only if it has a reason of its own to be shown.
