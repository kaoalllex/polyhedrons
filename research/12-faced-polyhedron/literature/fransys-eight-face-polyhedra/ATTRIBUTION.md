# fransys-code / eight-face-polyhedra: 1325 solids with 8 faces and their checker

Exact realizations of 1325 types of closed surfaces with 8 planar faces, three faces at every vertex and 8 different planes: 13 of
genus 0, 973 of genus 1, 339 of genus 2. Found with a random search by the repository's author (fransys-code), who also wrote the
checker. Credit belongs to the source.

* Source: https://github.com/fransys-code/math-computations, folder `eight-face-polyhedra`, commit `5ee1a2fc201ce2b3aea3c95a9cf14e0267306603`, dated 2026-12-18.
* Licences: `verify.py` MIT (`LICENSE`), the three data files CC BY 4.0 (`LICENSE-DATA.md`). All files are copied unchanged. Not
  copied: `index.csv` (derived from the data), the control files and the shell script.
* Used by `verification/test_external_checker.py`, which runs in `verify_all.py`: the checker accepts our solids with 11, 16 and 24 faces and
  P1, P2; our verifier accepts all 1325 solids with the stated genus; both give the same verdict on copies with moved planes.
* `verify.py` was read completely before its first run (standard library only, reads the given files, writes nothing). The test
  executes only the version with the hash below.
* Status: the 1325 realizations and their genera are EXACT here. The author's program finds the 1325 types pairwise different; that
  part was run but not repeated with our own code. The author calls the list a lower bound, not a complete count. None of these solids
  has all 28 pairs of faces adjacent (at most 26).

| File | SHA-256 |
|---|---|
| `verify.py` | `0bd02e3a7eefb71377607f39a9d07ec8bb6bfb0fdf96a90df8805ea7226c901c` |
| `octahedra_genus0.jsonl` | `ddea676b9a10676dc0f286bae5e32838bbc18c9444f0d1906052234a6e83b3f6` |
| `octahedra_genus1.jsonl` | `2740c5b9ab5be236b7a79e31dfd2def35e8e49354c99970ca406f240f1089c2c` |
| `octahedra_genus2.jsonl` | `48377320b5fc3aba916821a64e2c849b5785749cc1c288835f8f009a66a65180` |

Two other checkers of the same author accepted our solids on 2026-12-22. They are in the folder `face-neighborly-polyhedra/verification` of the
same commit and are not copied, because their comments are in French and this repository is in English only:
`verify_faces.py` (SHA-256 `57f81240bea4fd51d880dd038f9a1498b616d3bf3ee8bc4747f5ee404f3319e1`) and
`verify_triangles.py` (SHA-256 `972a55bab4a020db2acb6eae20899c8969b03954921befc1944f38710487857e`).
