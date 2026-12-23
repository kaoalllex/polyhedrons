# E-261222-02: conclusion (pilot and night 1, 2026-12-22/23)

* **Runs**: owner launch, commit c0ffadee, eight processes instead of ten, 2026-12-22 16:27 to 2026-12-23 01:30 (local), no gap, 79.9 of 80 core-hours plus the pilot of 1.19. All 240 units done; `progress.sh` makes the table again.

  | Faces, setting | Core-h | Runs | Steps | Near-misses per core-h | Solids | Face maps |
  |---|---|---|---|---|---|---|
  | 16, box 0.3, T to 0.6 | 14.0 | 44,787 | 2.9e10 | 1,118 | 2 | 2 known |
  | 16, box 0.3, T to 0.5 | 14.0 | 46,661 | 3.0e10 | 1,332 | 2 | 1 known, 1 new |
  | 16, box 0.1, T to 0.6 | 14.0 | 47,038 | 3.1e10 | 1,389 | 0 | |
  | 16, box 0.1, T to 0.5 | 14.0 | 49,281 | 3.2e10 | 1,549 | 1 | 1 known |
  | 15, merged starts | 16.0 | 87,983 | 2.6e10 | 141 | 0 | |
  | 11, merged starts (control) | 8.0 | 149,521 | 4.5e10 | 9,640 | 28 | 4 known |

* **Controls**: valid night. 28 solids at 11 faces (about 35 expected); engine stops cost at most 5 % of the time of a setting.
* **Exact verification**: every hit passed both exact checks in the run. The solid with the new map, [16_cdf9104c2943.json](results/solids/16_cdf9104c2943.json): (V, E, F) = (112, 168, 16), genus 21, all pairs adjacent (S1).
* **One family of 16-face solids** (NUMERICAL): walks of 40 to 50 s from the new solid and from the old hit reach the same solids. The walk program counts classes by the number of common edges of each pair; there are 112 of them. They contain more face maps:
  127 in 560 saved solids, 111 of the 112 listed before and 16 more, so **at least 128 face maps in 112 classes** ([list](results/walk-face-maps.txt)). The older sentence "112 face maps" was a miscount of classes for maps and is corrected in the ledger. All six random hits at 16 faces belong to this family.
* **15 faces**: no solid in 2.6e10 steps; best energy 1.6 (2,248 runs), that is one orbit of faces with one extra piece. NUMERICAL, never an exclusion.
* **Prediction vs outcome**: about 20 hits at 16 faces expected from the recorded rate, 5 found. The rate "one hit per 2.8 core-hours" is withdrawn; observed: one per 11 core-hours. The rate r at 15 is 141 < 250 and there is no second family.
* **Hypotheses**: H-261222-01 (15 faces) stays open, unchanged. H-261222-02 (a second 16-face family) stays open, a little weaker: five more random hits, all in the old family.
* **What may NOT be claimed**: that 15 faces are impossible; that there is only one family with 16 faces; that 128 is the full number of maps.
* **Verdict**: LOW-YIELD@16 core-h at 15 faces, valid control. By the plan no second night on 15 without the owner.
* **Next step**: none by annealing. The formula of [E-261223-01](../E-261223-01-nine-faces-one-formula/README.md) grows solids by two faces (12 of 16 tries from 8 to 10) and is the better way to odd numbers of faces.
