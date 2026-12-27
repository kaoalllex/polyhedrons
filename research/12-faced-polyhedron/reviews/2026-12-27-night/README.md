# Side results of the night to 2026-12-27

Beside the experiments [E-261226-05](../../experiments/E-261226-05-walks-in-the-hub/PLAN.md), [E-261227-01](../../experiments/E-261227-01-twelve-faces-three-half-turns/PLAN.md), [E-261227-02](../../experiments/E-261227-02-new-sheets-led-by-missing-pairs/PLAN.md) and [E-261227-03](../../experiments/E-261227-03-threefold-axis-all-types/PLAN.md). One AI session.

## Can 12 faces with 7 holes be excluded by a list of maps? No (week plan item 15)

A solid with 12 pairwise adjacent faces, genus 7 and three faces at every corner has 48 corners and 72 edges. For genus 6 there are 59 maps of this kind, so all could be tried; how many are there for genus 7?

[`mapcount.cpp`](mapcount.cpp) walks by edge flips through the maps in which all pairs of faces are adjacent and no three faces meet in two corners (three planes have one common point only). NUMERICAL:

| Faces | Genus | Maps found | Known number |
|---|---|---|---|
| 7 | 1 | 1 | 1 |
| 8 | 2 | 2 | 2 |
| 9 | 3 | 203 | 203 |
| 10 | 4 | 1,117 | 1,117 |
| 11 | 5 | 3,986 | 3,986 |
| 12 | 7 | 235,332 in 2.5 core-minutes | |

The last row is two runs of 75 s with 117,578 and 117,754 maps and **not one in common**. If both runs are fair samples, there are more than a thousand million maps (a guess: the steps of such a walk hang together, and nobody has shown that it mixes). The 235,332 maps alone are far above the limit of 10,000 in the plan. So genus 7 cannot be excluded map by map, and in a paper it stays an open question.
What is known about it: with three half-turns there is none on a nearly complete list of types of planes ([E-261227-01](../../experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md)), and one half-turn needs two or six swapped pairs of faces with an even number of common edges ([parity](../../../../proofs/parity.md)).

    cd research/12-faced-polyhedron/reviews/2026-12-27-night && export T=$(mktemp -d)
    c++ -O3 -std=c++17 -o $T/mapcount mapcount.cpp && $T/mapcount 10 4 40 2 20
    CODES=$T/a $T/mapcount 12 7 75 11 20 && CODES=$T/b $T/mapcount 12 7 75 12 20
    sort $T/a > $T/a1 && sort $T/b > $T/b1 && comm -12 $T/a1 $T/b1 | wc -l

## 15 faces, 101 of 105 pairs

[near-15-faces-101-of-105.json](near-15-faces-101-of-105.json): a closed polyhedron without self-intersections, (V, E, F) = (98, 147, 15), genus 18, one half-turn. EXACT: `verify_candidate.py` without `--all-pairs` passes, and `verify_s1_cells.py` names the four missing pairs. **Not a solid with pairwise adjacent faces.** It is the closest to 15 faces that this project has seen.

It is a solid with 11 faces whose two thin plates have four sheets each instead of two. One of the new sheets misses a plane of the beam and one sheet of the other plate, its image the same. The walks of E-261227-02 end at this solid again and again, never closer.

## Six curved faces with a half-turn (Codex)

Solids with a half-turn are known for 4, 7, 8, 11, 12 and 16 faces, and nearly complete lists have none for 5, 6, 9 and 10 (E-261227-01). Is that a law of topology? Codex (gpt-6.3-astra, high) was asked for a proof and answered with two counterexamples: closed surfaces in space with six pairwise adjacent faces, a half-turn and a different set of three faces at every corner.

* **First**: genus 2, 16 corners, one swapped pair with two common edges. The map is checked exactly here; that it sits in space with a true half-turn is Codex's argument (a torus that crosses the axis twice, lifted to the branched double cover; PROVED-1).
* **Second**: genus 1, 12 corners, all three swapped pairs with two common edges. **All its edges are straight**, and repeated edges of a pair lie on one line; only the faces are curved. The map and the embedding are checked exactly.

So the law, if it is one, needs flat faces. More in [I-261222-03](../../ideas/I-261222-03-second-parity-invariant.md).

    python3 research/12-faced-polyhedron/reviews/2026-12-27-night/six_faces.py

## A threefold axis

Walks with a threefold axis stop again and again at the same number of missing pairs: two orbits of pairs with 7 faces, three with 9. The complete search says the same: never fewer than two on 200 random sets of 7 planes, always three on 400 sets of 9, all sides.
The reason is a [count](../../../../proofs/rotations.md#order-3-what-the-numbers-allow) (PROVED-1): only some numbers e of orbits of edges are possible.

| Faces | Orbits of pairs | Numbers e near it that the count allows | All pairs adjacent needs | Seen: fewest missing orbits |
|---|---|---|---|---|
| 7 | 7 | 5, 11 | e = 11, 3 holes | 2, complete |
| 9 | 12 | 9, 13, 15 | e = 13, 3 holes, or more | 3, complete |
| 10 | 15 | 12, 14, 18, 20 | e = 18, 5 holes, or more | 2, on 40,000 random sets of planes |
| 12 | 22 | every even number | 6 holes or more | 3, walks only |
| 13 | 26 | 23, 27, 29, 33, 35 | 8, 9, 11, 12, ... holes, never 10 or 13 | 1 in 8 of 1,523 walks, always with 11 holes; mostly 3 |

So with 7, 9 and 10 faces all pairs can be adjacent only with at least 4, 1 or 3 more orbits of edges than orbits of pairs, and the complete searches find no such set of planes. For 12 and 13 faces the count forbids nothing but some numbers of holes.

[`rot.cpp`](rot.cpp) makes the walks for any order of rotation; with `LOW=0` and many nodes every score in it is complete for its planes.

    cd research/12-faced-polyhedron/reviews/2026-12-27-night && export T=$(mktemp -d) E=../../experiments/E-261226-05-walks-in-the-hub
    for n in 7 9 10; do ../2026-12-24-balanced-planes/cc.sh $T/rot$n rot.cpp $n -DORDER=3 -I ../2026-12-24-balanced-planes -I $E; LOW=0 $T/rot$n 5 10 3000000 12 .25 300 $T/out; done
    ../2026-12-24-balanced-planes/cc.sh $T/half10 rot.cpp 10 -DORDER=2 -I ../2026-12-24-balanced-planes -I $E
    LOW=0 SAVE=1 LIM2=20000 DEEPV=3 Q=.3 $T/half10 21 100 1000 16 .25 1500 $T/ten && python3 missing.py $T/ten.near 2

## Smaller finds (NUMERICAL)

* **No solid contains one with one face fewer.** Without any one plane the 30 known solids with 11 faces carry no solid with 10 faces, and three solids with 12 (genus 8, 10 and 11) none with 11 (complete searches without symmetry; a planted solid is found). The page on [balanced planes](../2026-12-24-balanced-planes/README.md) had this for a few cases. So 13 = 12 + 1 is no good way.
* **14 faces with 13 holes: not by two new sheets.** Two sheets are laid on one face of a solid with 12 faces and 8 holes, no half-turn. In more than 2,000 walks 90 of 91 pairs were reached about 200 times, all pairs never. The control works: from solids with 10 holes the same program finds a solid with 14 faces and 15 holes, as ours, in one of 363 walks (EXACT, both checks), with only seven near-solids. Our own solid with 14 faces holds such solids with 12 faces, too: leave out two neighbouring sheets.
* **Not a lemma.** Three parallel sheets in place of any face (solid, thin gap, thin plate) seem to give n + 2 faces with only three pairs missing. But every neighbour then has a second, thin piece of face between the sheets, and a plane may carry one face only.
* **15 = 14 + 1** (a near-solid with 14 planes, then the plane across the axis at all places): the control works, all 30 solids with 11 faces come back from their ten planes. But with 14 planes no near-solid came below three missing pair orbits, where one is needed.
* **10 faces with a half-turn: the gap mostly sits at an even swapped pair**, not always (7 of 123 further states break it, 2026-12-27). In the first 71 best states (one missing orbit of pairs) a swapped pair has no common edge (41), or a face of a swapped pair with two common edges misses another face (30). In worse states this is not so ([I-261222-03](../../ideas/I-261222-03-second-parity-invariant.md)).
* **Spiral order** along the axis: [I-261227-01](../../ideas/I-261227-01-spiral-order.md).
* **How many convex pieces?** Each piece is cut out by some of the planes of the solid, the pieces may overlap, the least number is computed: 7 faces 3, 8 faces 4, 11 faces 11, 12 faces 10 or 12 (8 holes), 6 to 8 (10 holes), 12 or 13 (11 holes); 16 solids looked at. For 8 faces A. Henriksson states that 4 is least (`L:henriksson2026`).

## Trials without success (NUMERICAL, a few core-minutes each, no exclusion)

They are here so that nobody repeats them without a change. Only runs with a half-turn unless said otherwise.

| Trial | Control | 13 to 21 faces |
|---|---|---|
| A beam of three planes anywhere on a solid | 8 to 11: 4 solids in 113 walks from solids cut out of known ones, none in 134 from others | 12 to 15: 117 walks, lowest 4 missing orbits |
| The same without symmetry | 8 to 11: none in 289 walks, 17 core-minutes, lowest 2 missing pairs | not tried |
| A solid and a Szilassi polyhedron laid over each other, then a walk, without symmetry | 8 and 7 to 11: none in 299 walks, lowest 4 missing pairs | not tried |
| Two new pairs of planes anywhere | 7 to 11: 1 solid in 489 walks | 11 to 15: 19 walks, lowest 8 |
| New sheets infinitely close to old planes, and up to 8 other cells may change | 8 to 12: 3 solids in 187 walks, without changes 3 in 200 | 11 to 15: 167 walks, lowest 2 |
| New sheets inside a plate at a finite distance (the thin plates of 11 faces have corners of other planes between their sheets, so this is not the same) | 8 to 12: none in 294 walks at all pairs of planes, three times one missing orbit | 11 to 15 in the thin plates: 23 walks, lowest 4, 72 % of the searches cut |
| A pool of good states instead of single walks | 12 planes: 1 solid in 75 s; 11 planes: none | 15 planes: lowest 10 |
| Random planes without symmetry | 7 and 8 faces in seconds, 10 faces none in 300 s | not tried |
| All types of planes of a larger group | | 14 (C7, D7), 20 (C10, D10): one or two types each; 21 (D7 `gv`): 1,022 types, nearly all; 16 (D4 `gg`): 311,071 types, far from all; no solid |
| Threefold axis, 13 planes | | 6,278 random sets, all of different types: no list is in reach |
