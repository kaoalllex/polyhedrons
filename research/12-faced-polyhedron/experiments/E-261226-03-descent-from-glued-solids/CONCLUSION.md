# E-261226-03: conclusion

* **Result**: the control passed, no solid with 15 faces. With 15 planes the descents stop at 4 or more missing pair orbits. NUMERICAL, no exclusion.
* **Runs**: 2026-12-26, 17:15 to 18:06, laptop, 6 shards, commit 054bf513, 5.0 core-hours. 18 of 18 units, none lost ([records](results/)). An AI session with one process and a Lean session with at most two cores ran beside it.

| Phase | Core-minutes | Walks | Missing orbits at the start | Lowest of the walks | Solids |
|---|---|---|---|---|---|
| control, 11 faces from 8 + 3 | 60 | 1,004 | 2 to 12 | 0: 17, 1: 96, 2: 724, 3 or more: 167 | 17 (10 needed) |
| target, 15 faces from 12 + 3 | 237 | 171 | 20 to 33 | 4: 2, 5: 6, 6: 7, 7: 16, 8 to 10: 97, 11 or more: 43 | 0 |

* **Controls**: 17 solids in 60 core-minutes, all pass both exact checks. One in 3.5 core-minutes: five times the rate from random planes (E-261226-02), still slower than the gluing search alone (about 2).
* **Prediction vs outcome**: the gate (55 %), yes. Best walk with 15 planes at 3 or fewer (50 %), no. A solid (2 %), no.
* **The outcome lies between the registered ones**: the plan asks for 1 to 3 for a night and gives it up if all walks stay at 5 or more; the best two reached 4. I read it as no night: with 11 planes 83 % of the walks reach 2 or fewer and still only 1.7 % reach 0.
* **Weak point**: 57 % of the searches with 15 planes hit the limit of 300 nodes and counted as too warm, so the walks were led by a coarse temperature.
* **What may NOT be claimed**: that 15 faces do not exist, or that no beam fits on a solid with 12 faces.
* **Verdict**: ~~LOW-YIELD~~ **underpowered** at 15 faces (corrected the same evening, [page](../../reviews/2026-12-26-judgement/README.md)); as a method for 11 faces it works.
* **Why corrected**: around six states with 15 planes the limit of 300 nodes cut 1,042 of 1,716 neighbours and hid 99 of 104 better ones. The control ran with 5,000 nodes and shows nothing about this limit. So "4 missing orbits" is a property of the limit, not of 15 faces.
* **Next step**: not a longer run of this kind. The [hub](../../ideas/I-261226-03-hub.md) found by a fresh session on the same day builds solids with 11 faces hundreds of times faster and should come first.
* **Rows updated**: STATUS 3cm and 3cn, DR20, ROADMAP, H-261222-01, I-261226-02, experiment-log (2026-12-26).
