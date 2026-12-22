# Joint annealing of planes and cells (2026-12-22)

Session tools behind [`strategy-review-2026-12-22.md`](../strategy-review-2026-12-22.md), kept for the experiments proposed there. They are not a
pre-registered experiment. The registered objects are `witnesses/s1_11_genus8.json` and `witnesses/s1_16_genus21.json`, checked by `verification/verify_all.py`.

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
| `eng.hpp`, `eng3.hpp`, `eng4.hpp`, `grp.hpp` | energy, cells and symmetry groups |
| `deg24.cpp`, `deg.lst`, `deg.log` | classes with forced multiple points |
| `batches/`, `logs/` | scripts and result lines of the batches; the scripts expect the binaries one folder up (`an10` in batches 2 and 3 is `an9.cpp`). Runs of the first, faulty engines are not kept and not counted |

## Exact checks (activated research environment)

| File | What it does |
|---|---|
| `classify.py`, `cls11.py`, `enumcls.py`, `gen.py` | exact check and type of solids; 11-face family; genus of hits |
| `nmchk.py`, `nmclass.py`, `par10.py`, `sw.py`, `gpar.py`, `missing2.py` | near-misses: embedding, genus, missing pairs, multiplicities, parity relations |
| `links2cells.py`, `polish_sym.py`, `roundsym.py`, `round_d2.py`, `tocand.py`, `sol2lk.py`, `regroup.py` | conversions, polishing and rounding |
| `note-draft-11-faces.md`, `check_note.py` | draft note with exact tables; a check that reads only the note (78 altered copies with recomputed vertices were all rejected) |
| `reviewer/` | the separate checker of the 11-face solid, written from `SPEC.md` alone, with its controls and transcripts; `16-faces/`: the same for the 16-face solid by another agent |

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
