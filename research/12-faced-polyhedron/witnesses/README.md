# Witnesses: our notable exact objects

This is a curated list of the objects this project built that are worth showing or citing. It is one entry per
object in `witnesses.json`; the data stays in its source file, so nothing is copied twice.

| id | Object | Target | Source | Why it matters |
|---|---|---|---|---|
| `lab_s1_16_genus21` | 16 faces, genus 21, all 120 pairs adjacent (102 pairs share one edge, 4 two, 6 three, 8 five) | S1 | `s1_16_genus21_polished.json` (shown), `s1_16_genus21.json` | every two faces share an edge; the largest such face count known to us (searched literature, 2026-12-22: at most 12) |
| `lab_s1_11_genus8` | 11 faces, genus 8, all 55 pairs adjacent (38 pairs share one edge, 14 two, 3 three) | S1 | `s1_11_genus8_polished.json` (shown), `s1_11_genus8.json` | every two faces share an edge; the searched literature (2026-12-22) has such solids with 4, 7, 8 and 12 faces only |
| `lab_type0_genus3` | 12 faces, genus 3, 48 of 66 pairs adjacent, all adjacencies single | S3 | `experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable_polished.json` | the best exact object: its map can be completed combinatorially to target type 0 by 3 handles (`verification/certificates/type0_handle_completion/`); the subject of ROADMAP E-261101-03 |
| `lab_solid_genus3` | 12 faces, genus 3, 48 of 66 pairs, another map | S3 | `experiments/E-261030-02-solid-first-exact-inner-n12/results/genus3_12faces_48pairs_polished.json` | found from random planes without a given map (solid-first); a dead-end map |
| `lab_s6_10_genus2` | 10 faces, genus 2, 36 of 45 pairs, single adjacencies | S6 (10,2) | `s6_10_2_polished.json` (polished copy of `s6_10_2.json`) | face-minimal in SPEC's cubic single-adjacency class; a positive control on 10 planes; literature novelty not established |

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
* `s1_16_genus21_polished.json` is the same map with the planes moved to open the gaps: narrowest gap 2.1e-5, integers up to 196. The site shows it.
* A walk through valid solids with the same symmetry reaches 112 solids with the same counts and 112 different face maps (NUMERICAL; each passed one exact check).
  For every one of them the shape search stops at a narrowest gap of 3.8e-5 or less, so a clearly thicker solid needs another family.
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

## Rules

* **Who adds an entry.** The `candidate-check` skill, after `verify_candidate.py` passes and the object is in a
  `verify_all` check. Each entry needs `id`, `label`, `title`, `source`, `target` and `genus`.
* **How the site is built.** `export_site.py` re-verifies every entry exactly and writes the "Our search" models
  into the root `index.html`, between the LAB markers.
  * Each model is prefixed `Lab ·` and links to its source file on GitHub.
  * Never edit that block by hand. After changing `witnesses.json`, run `python3 witnesses/export_site.py`.
  * The order of `witnesses.json` is the order in the viewer's list: the most important object first. Models of other
    authors follow our block in `index.html`, from the newest to the oldest (owner, 2026-12-22).
* **What checks it.** `verification/verify_all.py` runs `export_site.py --check`, so the site and this list
  cannot drift apart.
* **Larger data.** The 247-realization archive (`experiments/E-261030-10-realization-archive-climb/results/arch/archive.json`) is a dataset, not a list of
  witnesses. Add one of its records here only if it has a reason of its own to be shown.
