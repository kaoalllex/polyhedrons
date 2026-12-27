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
What is known about it: with three half-turns there is no such solid on nearly all types of planes ([E-261227-01](../../experiments/E-261227-01-twelve-faces-three-half-turns/PLAN.md)), and one half-turn needs two or six swapped pairs of faces with an even number of common edges ([parity](../../../../proofs/parity.md)).

    cd research/12-faced-polyhedron/reviews/2026-12-27-night && export T=$(mktemp -d)
    c++ -O3 -std=c++17 -o $T/mapcount mapcount.cpp && $T/mapcount 10 4 40 2 20
    CODES=$T/a $T/mapcount 12 7 75 11 20 && CODES=$T/b $T/mapcount 12 7 75 12 20
    sort $T/a > $T/a1 && sort $T/b > $T/b1 && comm -12 $T/a1 $T/b1 | wc -l

## 15 faces, 101 of 105 pairs

[near-15-faces-101-of-105.json](near-15-faces-101-of-105.json): a closed polyhedron without self-intersections, (V, E, F) = (98, 147, 15), genus 18, one half-turn. EXACT: `verify_candidate.py` without `--all-pairs` passes, and `verify_s1_cells.py` names the four missing pairs. **Not a solid with pairwise adjacent faces.** It is the closest to 15 faces that this project has seen.

It is a solid with 11 faces whose two thin plates have four sheets each instead of two. One of the new sheets misses a plane of the beam and one sheet of the other plate, its image the same. The walks of E-261227-02 end at this solid again and again, never closer.
