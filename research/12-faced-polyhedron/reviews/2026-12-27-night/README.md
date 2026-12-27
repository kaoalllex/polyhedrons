# Side results of the night to 2026-12-27

Beside the experiments [E-261226-05](../../experiments/E-261226-05-walks-in-the-hub/PLAN.md), [E-261227-01](../../experiments/E-261227-01-twelve-faces-three-half-turns/PLAN.md) and [E-261227-02](../../experiments/E-261227-02-new-sheets-led-by-missing-pairs/PLAN.md). One AI session.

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

The last row is two runs of 75 s with 117,578 and 117,754 maps and **not one in common**. If both runs are fair samples, there are more than a thousand million maps (NUMERICAL). The limit in the plan was 10,000. So genus 7 cannot be excluded map by map, and in a paper it stays an open question.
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

## Smaller finds (NUMERICAL)

* **No solid contains one with one face fewer.** Without any one plane the 30 known solids with 11 faces carry no solid with 10 faces, and three solids with 12 (genus 8, 10 and 11) none with 11 (complete searches without symmetry; a planted solid is found). The page on [balanced planes](../2026-12-24-balanced-planes/README.md) had this for a few cases. So 13 = 12 + 1 is no good way.
* **14 faces with 13 holes**: the solid with 12 faces and 8 holes takes two new sheets up to 90 of 91 pairs, about 230 times, but never to a solid. Our solid with 14 faces has 15 holes.
* **15 = 14 + 1** (a near-solid with 14 planes, then the plane across the axis at all places): the control works, all 30 solids with 11 faces come back from their ten planes. But with 14 planes no near-solid came below three missing pair orbits, where one is needed.
* **Spiral order** along the axis: [I-261227-01](../../ideas/I-261227-01-spiral-order.md).
