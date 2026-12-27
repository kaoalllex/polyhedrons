# E-261226-05: conclusion

* **Result**: no solid with 13 faces and none with 12 faces and fewer than 10 holes. The run was ended after 29 of 189 units because another experiment took away the reason for the rest. NUMERICAL, no exclusion.
* **Runs**: laptop, night to 2026-12-27, 4.85 core-hours in 29 units, none lost ([records](results/)); pilots of the session about 4 core-hours.

| Phase | Walks | Solids | Fewest missing pair orbits |
|---|---|---|---|
| control-11 | 984 | 15 with 11 faces (8 needed) | 0 |
| holes-8, control for 12 faces with at most 8 holes | 244, pilots 1,741 | 0 | 2 |
| holes-7 | 1,869, pilots 2,083 | 0 | 2 |
| thirteen, six forms | 2,016 | 0 | 1 (one walk), 2 (four) |
| thirteen-b, three forms | 1,633 | 0 | 2 (three walks) |

* **Controls**: control-11 passed. holes-8 failed, so holes-7 says nothing and was stopped (amendment 2). control-12 was not reached; as a pilot it gave 5 solids in nine core-minutes.
* **Why it ended**: with 10 faces no type of planes with a half-turn carries a solid ([E-261227-01](../E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md)). 13 belongs to the same class (n = 1 or 2 mod 4). All units for 13 had a half-turn. [I-261222-03](../../ideas/I-261222-03-second-parity-invariant.md) had warned of this on 2026-12-23; the plan overlooked it.
* **Learned**: with 12 planes only the form with three doubled points finds solids, one in 100 walks, all of genus 10. The genus-8 solid is not in these limits' reach.
* **Around the genus-8 solid** (pilots, exploratory): single steps from solid to solid reach 3,280 types of planes with at most 8 holes, all with one face map, none with 7. With one missing pair orbit and at most 9 holes allowed, 284,311 types were visited and 777,367 neighbours searched: again only these 3,280.
* **Prediction vs outcome**: control-11 (95 %), yes; holes-8 (50 %), no; holes-7 (2 %), no; 13 faces (3 %, later 2 %), no.
* **What may be claimed**: the table. **What may NOT be claimed**: that 12 faces with 7 holes or 13 faces do not exist.
* **Verdict**: LOW-YIELD@4.9 core-h. 13 faces with a half-turn are closed for planning unless the pattern of I-261222-03 breaks. The program stays useful for 11, 12 and 15 planes.
* **Next step**: none for 13 with this program. For 15 faces walks from nothing stop at 6 or more missing orbits; the closest are the grown solids of [E-261227-02](../E-261227-02-new-sheets-led-by-missing-pairs/PLAN.md).
* **Rows updated**: STATUS 3cp, ROADMAP items 8 and 9, H-261223-02, I-261226-03, experiment-log (2026-12-27).
