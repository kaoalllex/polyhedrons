# Joint annealing of planes and cells (2026-12-22)

Session tools behind [`strategy-review-2026-12-22.md`](../strategy-review-2026-12-22.md), kept for the experiments proposed there. They are not a
pre-registered experiment. The registered objects are `witnesses/s1_11_genus8.json` and `witnesses/s1_16_genus21.json` with their `_polished` copies, checked by `verification/verify_all.py`.

## Search

    clang++ -O3 -march=native -ffast-math -std=c++17 -o an15 an15.cpp
    RB=1 SG=-1 PD=.5 PR=.5 MD=1 EM=3.3 S2=300000 T2A=.35 T2B=.48 TRY=60 ZM=.15 TD=1e-9 TV=1e-11 \
      ./an15 C2 g,g,g,g,g,i 2800 1101 .5 .4 1000000 .93 1 1.6 1.6 1

The arguments are the group, one letter per plane orbit (g general, i normal along the axis, h along a half-turn axis, t along the diagonal), seconds, seed,
two temperatures, steps per run, the share of cell flips and the four energy weights. For more than 18 planes add
`-Xclang -fexperimental-max-bitint-width=256 -DWIDE=256`. Output files: `a9_*` solids, `nm_a9_*` near-misses, `st_a9_*` good states.
A line holds n, the n planes and the solid cells as sign masks. Positive controls: `C2 g,g,g,g` (8 faces) and `D2 g,g,g` (12 faces), hits within a minute.

| File | What it does |
|---|---|
| `an9.cpp`, `an9p.cpp`, `an12.cpp`, `an14.cpp`, `an15.cpp`, `an16.cpp` | engine versions: first hit; near the two-pencil limit; corner types; zoom moves (batches 5-7); required multiplicities (batch 8); regions of two pencils with corrected rotation moves (batch 11, the 16-face solid). Before `an16` the rotation moves near the limit were scaled wrongly, so the earlier near-limit misses at 16 faces are weak evidence |
| `an19.cpp` | `an16` with three more start modes: walk through a family, add a plane orbit, merge two swapped faces. **Use this one for new runs** |
| `merge_seeds.py` | start states for the merge mode |
| `eng.hpp`, `eng3.hpp`, `eng4.hpp`, `grp.hpp` | energy, cells and symmetry groups |
| `deg24.cpp`, `deg.lst`, `deg.log` | classes with forced multiple points |
| `batches/`, `logs/` | scripts and result lines of the batches; the scripts expect the binaries one folder up (`an10` in batches 2 and 3 is `an9.cpp`). Runs of the first, faulty engines are not kept and not counted |

Commands of the new modes (results in [`logs/families_shape_merge.log`](logs/families_shape_merge.log); compile as above):

    # all solids reachable from a hit by flips, 40 s: 112 classes for the 16-face solid (at least 128 face maps)
    WALK=1 RB=1 SG=-1 PD=.5 TD=1e-9 TV=1e-11 ZM=.3 ZF=.1 SOL=hits/a9_D2_g.g.g.g_1402_91047.txt T2A=.35 T2B=.45 S2=30000 \
      ./an19 D2 g,g,g,g 40 3 .5 .4 1000000 .9 1 1.6 1.6 1
    # 15 faces from the 16-face family: 2688 start states, then the walk (prepared, not run yet)
    python merge_seeds.py families/16-faces-112-solids.txt m15.txt
    MERGE=m15.txt PR=.5 GR=.3 GD=1 RB=1 SG=-1 PD=.5 MD=1 EM=3.3 TRY=60 TD=1e-9 TV=1e-11 ZM=.1 ZF=0 S2=300000 T2A=.25 T2B=.35 \
      ./an19 C2 g,g,g,g,g,g,g,i 55 SEED .5 .4 1000000 .93 1 1.6 1.6 1

The control for the second command is 12 -> 11 faces: the same options with `C2 g,g,g,g,g,i` and start states from a run of `D2 g,g,g`.

## Shape of a known solid

| File | What it does |
|---|---|
| `shape.cpp`, `shape_io.py`, `expand.py`, `mkpol.py` | make the smallest feature of a given map as large as possible, then find small integers; the polished witnesses come from here |
| `active.py` | the tightest places of a solid |
| `from_rule.py` | a solid of the rule for any four even sizes as a start for `shape.cpp` |
| `on_planes.py`, `on_planes.cpp` | all solids on the planes of a given solid, with the search of E-261223-10 (10 planes: 0.2 s, 11: 4 s, more are refused) |
| `flat.cpp`, `axes.py`, `mergecheck.py` | can two swapped faces be made flat, and is the merged solid valid |

    python shape_io.py to SOLID.json in.txt D2 && ./shape in.txt out.txt 25 5 .2 .002 1 && python shape_io.py back SOLID.json out.txt result.json

The solid with 14 faces of the viewer, about three minutes on one core (each `back` is followed by `to` for the next step):

    python from_rule.py 6,2,4,2 14 5 a.json a.txt C1 && ./shape a.txt b.txt 50 2 .25 .002 1        # narrowest gap 4.1e-4
    ./shape b2.txt c.txt 20 3 .1 .003 1 .8                                                          # balance, gap 3.3e-4
    TI=45 SHARE=.85 ./shape c2.txt d.txt 2 5 .01 .003 1 .9 100 > d.log                               # integers up to 100, gap 2.0e-4

**The order of the sizes decides how thin a solid is.** 14 faces, best gap after at most two minutes: 4.1e-4 for (6, 2, 4, 2), 1.1e-4 for (4, 4, 4, 2), 9.7e-5 for (6, 2, 2, 4), 5.1e-5 for (6, 4, 2, 2); (8, 2, 2, 2) did not start in double precision.
So the two large bundles belong at X and X^2, as in the solid with 12 faces (4, 2, 4, 2). The first solid with 16 faces is of the type (4, 4, 4, 4). After 45 s each (2, 6, 2, 6) has a gap of 1.8e-4, six other orders at most 4.9e-5; with a half-turn (`C2y`), balance and integers up to 300 it is the one in the viewer, gap 1.2e-4 ([start](families/16-faces-2626-start.json)).
For 24 faces (10, 2, 10, 2), (8, 4, 8, 4) and the same turned by one place do not start in double precision.
On the ten planes of `s1_10_genus6.json` there are 16 solids, that one is number 1. After 6 s each the best gaps lie between 1.6e-3 and 2.2e-3. Number 3 is the most compact one: balance 1.5e-3 at a gap of 1.3e-3, the model of the site has 0.8e-3 at 1.4e-3
([start](families/10-faces-rounder-start.json)). With integers up to 300 it is in the viewer: balance 1.3e-3 at a gap of 1.7e-3.

## Exact checks (activated research environment)

| File | What it does |
|---|---|
| `classify.py`, `cls11.py`, `enumcls.py`, `gen.py` | exact check and type of solids; 11-face family; genus of hits |
| `nmchk.py`, `nmclass.py`, `par10.py`, `sw.py`, `gpar.py`, `missing2.py` | near-misses: embedding, genus, missing pairs, multiplicities, parity relations |
| `conv.py` | raw hits to JSON with links after an exact check |
| `links2cells.py`, `polish_sym.py`, `roundsym.py`, `round_d2.py`, `tocand.py`, `sol2lk.py`, `regroup.py` | conversions, polishing and rounding |
| `note-draft-11-faces.md`, `check_note.py` | draft note with exact tables; a check that reads only the note (78 altered copies with recomputed vertices were all rejected) |
| `reviewer/` | the separate checker of the 11-face solid, written from `SPEC.md` alone, with its controls and transcripts; `16-faces/`: the same for the 16-face solid by another agent |
| `to_fransys.py` | a witness in the format of the fransys-code checkers |
| `planes56.py` | all closed surfaces in five and in six planes: no solid with 5 or 6 pairwise adjacent faces ([note](notes_five_six.md)) |

Checked by another author's programs on 2026-12-22: `verify_faces.py` and `verify_triangles.py` of [fransys-code](https://github.com/fransys-code/math-computations/tree/main/face-neighborly-polyhedra)
(commit `5ee1a2f`, read before the run, standard library only) accept the four files `witnesses/s1_11_genus8*.json` and
`witnesses/s1_16_genus21*.json` with our counts. They reject two broken controls of that project and a copy of our 16-face file with
two vertices of a face swapped. Their CGAL program was not run. This is not a human review.
`verify.py` of the same author accepts the four files too. It is kept in [`literature/fransys-eight-face-polyhedra/`](../../literature/fransys-eight-face-polyhedra/ATTRIBUTION.md) with
1325 solids with 8 faces, and `verification/test_external_checker.py` compares it with our verifier in every run of `verify_all.py`.

## Solver tests on fixed planes (CaDiCaL; answers without proofs)

    clang++ -O3 -march=native -std=c++17 -I<cadical>/src -o enumsat enumsat.cpp <cadical>/build/libcadical.a

| File | What it does |
|---|---|
| `enumsat.cpp`, `subsat.cpp`, `pairsub.cpp`, `sat9.cpp`, `satnm.cpp` | all solids on given planes; plane subsets; near-miss planes without symmetry or with less symmetry |
| `split.cpp`, `aug.cpp` | one more face: split a face plane in two; add a plane anywhere |
| `cor.cpp`, `corner.py`, `slices.py` | 12 and 16 faces near the two-pencil limit |
| `two-pencils/` | [notes](two-pencils/NOTES.md) on the structure near two lines, normal forms of the solids, reading tools |
| `cor2.cpp`, `np.cpp`, `crn.cpp`, `mitm.cpp`, `cyc.cpp`, `prod.cpp`, `sub4.cpp` | random planes near two pencils; few strips; one corner; two corners joined; cyclic planes; two parallel families; orbits of a D2 solid. Results in `logs/two_pencils.log`. `mitm.cpp` needs `inst_only.hpp`: `bsat.hpp` from the line `struct Inst{` on |
| `fw.cpp` | walk through solids by edge flips |

`notes_parity.md` holds the parity lemmas (PROVED-1). `hits/`, `near-misses/` and `families/` hold the objects.
