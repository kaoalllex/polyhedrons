# E-261225-01: conclusion

The day part is [amendment 1](PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces). Night 2 was stopped by the owner after a quarter ([below](#night-2-2026-12-26-stopped-after-188-of-720-units-no-solid-with-15-faces)).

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

## Night 2, 2026-12-26: stopped after 188 of 720 units, no solid with 15 faces

* **Runs**: 15:08 to 15:53 with 8 shards, 18:19 to 19:59 with 6, then stopped by the owner to free the cores for [E-261226-04](../E-261226-04-annealing-without-filters/PLAN.md). 16.0 core-hours, 192 units, none lost, no search cut. The manifests name commit aa781132 of night 1; night 2 ran on later ones with the same `glue.cpp`. Shards 8 and 9 (`ended rc=1`) are left from the first start.
* **Controls**: 7 walks with a solid with 11 faces in 4 units, so valid by the rule of amendment 2.
* **15 faces**: 103,384 walks at 43,368 of the 55,328 places, 843,189 complete searches, no solid. NUMERICAL.
* **Power** (same CONJECTURE): one right gluing among these places is found with probability 0.04 at a rate of 1 %. That is almost nothing.
* **Two corrections** ([page](../../reviews/2026-12-26-judgement/README.md)): the 494 types are 362 up to mirror images, so 132 of them were visited twice as often. And the search keeps only planes in exact balance; every second known type with 12 faces and whole families found on 2026-12-26 are not balanced. So this experiment tested the shape of the known solids with 11 faces, not beams in general.
* **Verdict** for the whole experiment: LOW-YIELD@105 core-h.
* **Closed 2026-12-28**: the rest of night 2 is not to be run. [E-261227-04](../E-261227-04-fifteen-from-eleven/CONCLUSION.md) grows the same three planes on the solids with 12 faces, led by the missing pairs, finds the control solids hundreds of times as fast and got to one missing pair orbit, but to no solid.
* **Next step** (as written on 2026-12-26): the form is parked. The other 532 units can be resumed with `launch.sh 1225-01 start 8`; not recommended before E-261226-04 has been read.
