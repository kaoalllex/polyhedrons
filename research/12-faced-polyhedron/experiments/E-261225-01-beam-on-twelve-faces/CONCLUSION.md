# E-261225-01: conclusion

The day part is [amendment 1](PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces). Night 2 has not run yet.

## Night 1 (item 1b), 2026-12-26: valid control, no solid with 15 faces

* **Runs**: commit aa781132, 78.2 core-hours. Started with 10 shards, restarted by the owner after 47 s with 8, then 9 h 46 min without a gap. All 936 units ended, none lost, no search cut ([records](results/)). Everything here is NUMERICAL.
* **Controls**: 34 walks with a solid with 11 faces in 13 units (13 needed), each unit has at least one, all at the 8 right places. That is 34 of 1,975 walks at a right place, 1.7 % (2.0 % by day).
* **15 faces**: 95,928 walks at 3,952 first places (least 13, median 24, most 40), 1,267,129 complete searches, no solid. At 742 places no type of planes was met.
* **Power** (CONJECTURE: 15 faces have the rate of 11): one right gluing would have been found with probability 0.39 at a rate of 1 % and 0.57 at the 1.7 % of this night, four with 0.86 and 0.96. At a tenth of 1 % it is 0.05 for one and 0.38 for ten.
* **Prediction vs outcome**: a solid in night 1 (12 %), no. A walk cost 2.9 s, planned 2.4.
* **One failed check, explained**: the solid of `night-control-8` was refused with "no plane at infinity found". The fault was ours: the iteration that looks for this plane stopped too early when the gap is small. `beam.py` now solves a linear program instead. All 83 solids with 11 faces of day and night pass both exact checks, and all 83 are refused after one cell is taken away. No line with 15 faces was ever written, so the night has lost nothing.
* **What may NOT be claimed**: that no beam fits. Not covered: the other 55,328 places, solids without a half-turn, planes that fail the two filters, a much lower rate at 15 faces.
* **Verdict**: LOW-YIELD@78 core-h on the first places.
* **Next step**: night 2 as registered ([amendment 3](PLAN.md#3-night-2-2026-12-26-prepared)), by day items 3, 2, 4.
