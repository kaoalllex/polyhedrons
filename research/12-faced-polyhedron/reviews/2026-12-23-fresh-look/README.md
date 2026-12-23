# Fresh look, 2026-12-23 (exploratory, not a pre-registered experiment)

Findings: [I-261223-17](../../ideas/I-261223-17-repair-plane.md).

| File | What it does |
|---|---|
| `fa.cpp` | annealing inside the core tetrahedron: sides of all sheets given, the solid is always closed upwards, infinity is a + b + c + d; `NEAR=m` writes near-solids with at most m missing pairs (orbits) |
| `rep.cpp` | one more plane x for every near-solid: all places with the half-turn (`C2`) or random ones (`1`), all pieces that x can cut off or glue on |
| `chk.py` | exact check of the output of both |
| `16-faces-integers-300.txt` | integer planes for [the thicker solid with 16 faces](../2026-12-22-joint-annealing/families/16-faces-2626-start.json), sizes (2, 6, 2, 6), half-turn about y |

    clang++ -O3 -march=native -ffast-math -std=c++17 -o fa fa.cpp && clang++ -O3 -march=native -std=c++17 -o rep rep.cpp
    NEAR=1 ./fa C2 3 3 0 40 31 300000 .7 .35 .4 near10.txt && ./rep C2 near10.txt 0 1 0 1 > eleven.txt && python chk.py eleven.txt      # 4 solids with 11 faces

16 faces, narrowest gap: 1.9e-4 for the start file, 1.2e-4 with integers up to 300, 1.5e-4 up to 1000; the model on the site has 2.1e-5. Other sizes are worse (best of the rest 4.9e-5). Not registered yet.

**Fault found**: `search.hpp` of E-261223-10 keeps 2(N - 2) bits in `uint16_t cand`, enough for 9 and 10 planes. With 11 planes `on_planes.py` can miss solids. The run on nine planes is not affected. Not repaired yet.
