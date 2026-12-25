# From 12 to 15 faces by words, 2026-12-24 (exploratory, not a pre-registered experiment)

Checks made for the strategy review ([notes](../strategy-review-2026-12-24-notes.md)); the owner paused the session before midnight. No solid with a new number of faces. All counts come from short runs on up to six cores (NUMERICAL, planning only); a search without a hit excludes nothing.

**In short.** The step from 8 to 11 faces now works by itself, in minutes and without any knowledge of the solids with 11 faces. The same step from 12 to 15 has been looked at for a few minutes only.
A *word* is the order of the sheets on the edges of the core tetrahedron ([I-261224-01](../../ideas/I-261224-01-words-on-the-core-edges.md)); all solids here have a half-turn and are written in the coordinates of that core.

| File | What it does |
|---|---|
| `wordlists.py` | all words that extend the words of known solids by one pair of sheets and x, with starting planes; the 12 pair words |
| `extend.cpp` | **the control that works**: known solid + pair + x with a given word, balanced planes, exact search |
| `near.cpp`, `fixx.cpp` | two steps: known solid + pair as a near-solid that misses one pair orbit, then all places of x |
| `pairx.cpp`, `mktest.py` | both ideas in one program, **not finished** (see Next) |
| `walk.cpp` | walk over all types of planes that carry a solid, from known solids |
| `cellrule.py`, `common.py` | which cells are solid, seen from the smaller solid inside; helpers |
| `d2words.py`, `wordt.cpp`, `arch2.cpp`, `d2core.py` | the same with three half-turns, for 12 and 16 planes |

    cd research/12-faced-polyhedron/reviews/2026-12-24-words-for-fifteen
    export THR=1 T=$(mktemp -d) CC=../2026-12-24-balanced-planes/cc.sh
    $CC $T/extend11 extend.cpp 11 && $CC $T/walk12 walk.cpp 12 && $CC $T/extend15 extend.cpp 15
    python3 wordlists.py base-8.txt > $T/w11.txt && $T/extend11 $T/w11.txt 0 1 2 5 $T/eleven.txt
    python3 d2core.py ../2026-12-22-joint-annealing/families/12-faces-16-solids.txt > $T/b12.txt && cat base-12-rule.txt >> $T/b12.txt
    $T/walk12 $T/b12.txt 1 35 $T/s12.txt && python3 wordlists.py $T/s12.txt with11 > $T/w15.txt
    VERB=1 M=300000 $T/extend15 $T/w15.txt 0 1 2 1 $T/fifteen.txt

`d2core.py` needs numpy. The first search takes about two minutes on one core, the last one five.

## Results

* **8 to 11 by words.** 68 words extend the word of 8 faces by a pair and x. Solids appear on exactly one of them (number 37), and it is the known word of 11 faces. With this word given, 11 of the 12 types come out in 8 s on one core.
* **8 to 11 in two steps** (the gate of [I-261224-03](../../ideas/I-261224-03-fifteen-faces-in-two-steps.md)): passed. 467,000 types of 8 + pair in 240 core-seconds gave 1,133 near-solids; x repairs four of them. The one-step program `ext.cpp` had no hit in 303,000 types (its page says one in about 70,000).
* **How many types carry a solid** (half-turn): 11 faces 12 types and 30 solids, the same as before by another program. 12 faces at least 2,314 types (before: "at least 135"), all of genus 11 except one type of genus 10, the solid of the even rule, which stands alone.
* **The list of pair words was too short.** The solids with 12 faces have 20 words and show five pair words that the seven of `words.py` do not contain. So the lists of 1,763 and 2,008 words of I-261224-01 were not complete.
* **Cells**, all 30 solids with 11 faces: a cell on the inner side of all three new planes is solid even if it lies outside the smaller solid; a cell outside the smaller solid and both new sheets is empty. About 60 % of the cells follow from the kind of the cell alone.
* **15 planes**: 8,568 words extend a word of 12 faces, 137 of them also contain the word of 11. With about 2 s for each of the 137 no solid. Only two words reached balance on planes that carry a solid with 12 faces (below; 4 is the new pair); about 1,100 types looked at, most of them undecided. On the first word a complete search takes 0.37 s, 94 types, none. The 544 words over the solid of genus 10: under a second each, undecided. **Far too little to say anything.**

      3' 1' 0 2 4 4' 2' 0' 1 3 ; 1' 1 2' 2 3' 3 4' 0' 4 0 x ; 4' 2' 1 0' 3 3' 0 1' 2 4
      1' 3' 0 4 2 2' 4' 0' 3 1 ; 1' 1 2' 4' 2 4 3' 3 0' 0 x ; 2' 1 4' 0' 3 3' 0 4 1' 2

* **Three half-turns.** 12 faces are found from nothing in one or two seconds, always with the same four words. 16 planes: 207 words, 30 of them can be balanced, 16,700 types, no solid. The known family with 16 faces was not found either, so this method does not see very thin solids.
* **Failed**: core + one pair + x inside a solid with 11 faces is not the arrangement of the Szilassi polyhedron, so 7 to 11 to 15 is no pattern of this kind.

## Rotation groups for 13 and 15 faces

**2026-12-25: finished and corrected in [blocks](../2026-12-25-blocks/README.md#rotation-groups).** The rows with 8 and 12 planes below counted too few types, because a name did not say which plane is at infinity (the control had 3 of 30 types only with this seed); the rows with an odd number of planes stand. The fourfold rotation with 13 faces is now excluded by a short proof.

With `scan.cpp` of the [balanced planes](../2026-12-24-balanced-planes/README.md): random planes with the group, exact search on every new type. "All" means that no type was seen only once.

| Planes | Group, orbits | Types | Solids |
|---|---|---|---|
| 8 (control) | D2 gg | 30, all | on 3 types |
| 11 | C5 fgg, C10 fg | 8 and 1, all | none |
| 12 | D3 gg | 5,152, 75 seen once | none |
| 13 | C6 fgg, C12 fg, C13 g, D13 v | 9, 1, 1, 1, all | none |
| 13 | C4 fggg | 24,219, half of them seen once | none so far |
| 15 | D5 vg, C7 fgg, C14 fg, C15 g, D15 v | 132, 22, 1, 1, 1, all | none |
| 15 | C5 ggg | 18,339 nearly all (morning) | none |
| 15 | D3 vgg | 23,000, nearly all seen once | none so far |

Other groups cannot occur for an odd number of faces, with half-turn and threefold rotation left as the two large cases (short argument, one AI author, not reviewed): a rotation keeps at most one face, because two kept faces would be parallel; a half-turn keeps exactly one, and a second half-turn across it would move that face to a parallel one. Mirrors are excluded by [Lemma M](../../../../proofs/nine-faces-have-no-symmetry.md).

## Next

**2026-12-25: all three done, no solid with 15 faces** ([results](../2026-12-25-blocks/README.md)). `pairx10` passes its control (first solid after 2 to 34 s, four seeds). The step from 12 to 15 was searched directly for 45 minutes on five cores.

1. **`pairx10` with `UMAX=32`.** All its runs so far were blind: the limit for points off balance was 16 or 30, but the program counts both lifts, and all 12 known types have 32 (`mktest.py`). The default is now 32, not run yet. Control: it must find the solids with 11 faces from `base-8.txt` with `DICT`.
2. If it does: the same from 12 faces (`pairx14`), price from the control. If not: `extend15` over all 8,568 words, a few core-hours for a first pass.
3. Finish the two open scans, C4 for 13 and D3 for 15 planes: 1.4 and 3.7 ms per type; D3 needs about an hour on five cores (estimate from the repeated types).
