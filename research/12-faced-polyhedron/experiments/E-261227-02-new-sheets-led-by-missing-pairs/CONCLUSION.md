# E-261227-02: conclusion

* **Result**: no solid with 13 or 15 faces. Two or four new sheets, infinitely close to any planes of the 12 known types with 11 faces, never make all pairs adjacent. NUMERICAL, no exclusion.
* **Runs**: laptop, four shards, commit 7d1c5847, 2026-12-27 from 03:06 to 05:50, 158 units, none lost, 10.6 core-hours ([records](results/)).

| Phase | Walks | Solids | Fewest missing, by plane or pair of planes |
|---|---|---|---|
| control-10, 8 to 10 faces | 15,449 | 139 (10 needed) | 0 at all four |
| control-12, 8 to 12 | 4,156 | 81 (10 needed) | 0 at all four |
| target-13, 11 to 13 | 19,253 | 0 | pairs: a 4, b 3, 0 4, p 3, 2 5, x 6 |
| target-15, 11 to 15, half-turn | 3,859 | 0 | orbits of pairs: a 5, b 2, 0 3, p 5, 2 5 |
| target-15-any, two places, no half-turn | 4,970 | 0 | pairs: 6 |

* **Controls**: both passed. All 220 solids pass both exact checks (V 40, genus 6 and V 60, genus 10).
* **The nearest object**: 15 faces, 18 holes, 101 of 105 pairs, a closed polyhedron without self-intersections (EXACT, [file](../../reviews/2026-12-27-night/near-15-faces-101-of-105.json)). 168 of 777 walks at b end with two missing orbits, none lower. It is not a solution of any target.
* **Prediction vs outcome**: controls pass (95 %), yes; 13 (1 %) and 15 faces (2 %), no; the pilots' fewest stay the fewest (80 %), no: four places went lower (a 4, p 3, 2 5 for 13 faces, 0 3 for 15), the best values 3 and 2 stayed.
* **Searches without an answer** (added after a review by Codex, from the records): control-10 none, control-12 0.07 %, target-13 0.15 %, target-15 14.5 %, target-15-any 64.7 %. So the result for 13 faces has weight within this model, that for 15 with the half-turn less, and that for 15 without it next to none.
* **Rate**: in the controls 0.9 and 1.9 of 100 walks end at a solid, at every place. The targets had 2,900 to 3,800 walks for each plane and 700 to 930 for each pair, so a step that worked as often would have been seen at every place, if the search had always answered (line above).
* **What may be claimed**: the table with its label. **What may NOT be claimed**: that 13 or 15 faces do not exist, or that solids with 11 faces cannot grow in another way. Not covered: changed thick cells (pilots with 2 to 10 of them gave nothing better), sheets at a finite distance, other solids with 11 faces.
* **Beside it** (pilots, exploratory): from the solid with 12 faces and 8 holes two new sheets give 14 planes with 13 holes and one missing pair, about 230 walks, never a solid; the control gives one solid for 8 to 22 such walks.
* **Verdict**: LOW-YIELD@10.6 core-h. Growth of the solids with 11 faces by thin sheets is closed for planning, as registered.
* **Next step**: none by itself. The strategy review decides how to go on with 15 faces.
* **Rows updated**: STATUS 3cp and DR20, ROADMAP item 18, H-261222-01, H-261223-02, experiment-log (2026-12-27).
