# E-261227-04: 15 faces grown from 11 and from 12

Follow-up of the [growth of 2026-12-27](../../reviews/2026-12-27-day/README.md#growth-a-known-solid-and-new-planes-in-general-position) and of [E-261227-02](../E-261227-02-new-sheets-led-by-missing-pairs/CONCLUSION.md), whose plan left out new planes at a finite distance.

* **Scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, exploit.
* **Question**: does a known solid with 11 faces become one with 15 pairwise adjacent faces when two pairs of planes are added at any distance, or a known solid with 12 faces when a beam of three planes is added? Half-turn throughout.
* **Hypothesis moved**: H-261222-01 (15 faces). Only a verified solid moves it.
* **What is new**
  * *The step.* A step moves a plane; the complete search then runs only over the cells around the places where the planes changed and around the line of one missing pair, all other cells stay. One step in ten searches everywhere. Before, two thirds of the searches with 15 faces ended without an answer.
  * *The old solid stays possible.* The old planes move only inside their type.
  * *The starts.* 111 shapes of all 12 types with 11 faces, about ten of each. 300 types with 12 faces: the 64 solids of E-261226-04, 18 of them named by an audit as never used ([I-261227-12](../../ideas/I-261227-12-starts-without-a-core.md)), and 236 from the classes of the day.
* **Pilots before this commit** (NUMERICAL, seeds below 100, trial versions, about 6 core-hours):

| Pilot | Core-minutes | Fewest missing pair orbits |
|---|---|---|
| 7 to 11, new planes near old ones, old type kept, several settings | 21 | 0 in 4 of 16 runs |
| 11 to 15, step of the day | 40 | 5 |
| 11 to 15, new step | 6, then 17 | 4 |
| 12 to 15 from the 18 unused starts, new step | 42 | 3; 28 families at 5 or fewer, the day had 41 after 232 |
| 12 to 16, new step (the solid with 16 faces is known) | 46 | 2 |

  In all 37 near-solids with 15 faces and at most three missing orbits from the day no 5 pairs with the kept plane carry a solid with 11 faces. The 17 face maps with four missing orbits that the pilots from 11 faces met are all new. The unused starts with 12 faces mostly fall back into the older region: of 10 maps with three missing orbits 4 are new. The older region is nearly used up: 64 core-minutes from its states met 37 maps with at most three missing orbits, 4 of them new, 112 in all.

| Phase | Step | Starts | Units | Seconds | Seeds |
|---|---|---|---|---|---|
| control-11 | 7 to 11 | 38 shapes | 8, each with its own states | 240 | 1001 to 1008 |
| control-16 | 12 to 16 | 4 solids, 5 shapes each | 48 | 600 | 2001 to 2048 |
| from-11 | 11 to 15 | 111 shapes | 230 | 600 | 3001 to 3230 |
| from-12 | 12 to 15 | 300 types | 90 | 600 | 4001 to 4090 |

* **Grid**: temperature .25 or .5, 0 or 2 layers of free cells, share .1 or .3 of moves of the old planes; eight settings, the seed chooses. The units of a phase share their states.
* **Positive controls**: control-11, at least 2 of 8 units find a solid (the pilots: 4 solids in 16 runs of 80 s, so 4 of 8 are expected), else the night says nothing. control-16, a solid with 16 faces: if it comes, the method is shown to work at the size of the target; if not, "none with 15 faces" stays underpowered.
* **Negative controls** (`run.sh test`): stored solids pass both exact checks, damaged copies fail, the code of a face map does not depend on names, sanitized walks.
* **Counters**: a *solid* is a raw hit in whole numbers that passes both exact checks ([`exact.py`](../E-261226-05-walks-in-the-hub/exact.py)). A *map* is a face map up to names and mirror image; maps with at most four missing orbits are kept.
* **Predictions**: control-11 passes (95 %); control-16 finds a solid (50 %); from-11 reaches two missing orbits (70 %) and one (35 %); from-12 meets more than 30 maps with at most three missing orbits that the day did not know (50 %); a solid with 15 faces (4 %).
* **What the numbers will mean**: with 11 faces the same growth meets 118 maps with at most two missing orbits for 2 complete ones. If from-11 meets hundreds of maps with at most two missing orbits, most of them more than once, and none is complete, this way of growing is closed for planning. If it stays at three or more, it is underpowered, not negative.
* **Budget**: 376 units, 62 core-hours, about 8 hours on 8 cores. **Proofs**: none. **Stop rule**: the units of the table; any raw hit with 15 faces stops everything.
* **Outcomes**: a hit: `candidate-check`. New maps with at most two missing orbits: next day the last pair of handles ([`repair.cpp`](../../reviews/2026-12-27-day/repair.cpp)) for each.
* **Not covered**: solids without a half-turn, other types with 11 faces than the 12 known, 13 faces.

## Amendments

**1 (2026-12-27, 21:25, after 24 of 376 units; the owner stopped the run for it).** Same question, starts, controls and stop rule; a faster program and other settings. State at the stop: control-11 passed (4 of 8 units, 7 solids); lowest so far 2 missing orbits from 11, 1 from 12, 2 in control-16.

* *Program.* [`fast.hpp`](../../reviews/2026-12-27-day/fast.hpp) in place of `search.hpp`: the same rules, tables built without scans over all cells, one search with a falling budget in place of one search per value. On 2,308 recorded searches all values and all tables agree with the old version. A second AI session read it and found no wrong answer; three of its remarks are in: a place where a solid was found is no longer closed to later walks, a start from the pool costs 300 nodes and not 20,000, half of the walks take only the maps of their own part (`PARTS`).
* *Settings, each measured on states of this run.* Limit 60 nodes in place of 300 (keeps 754 of 771 finds; 95 % of them come within 55 nodes). At most 32 changed signs up to five missing orbits, 48 up to eight, 160 above (before 100 and 300): steps with 32 and more took half of the time there and gave 3 % of the improvements. Searches everywhere in 5 % of the steps, deep ones in 0.5 %, only at two or fewer missing orbits (before 10 % and 15 %; together 38 % of the time).
* *Effect.* 356 scores a second before, about 1,500 after. In 7.5 core-minutes from the same states 46 different maps with at most four missing orbits in place of 40, 167 with at most five in place of 131, measured before the limit on changed signs.
* *Units.* from-11 gets 300 (seeds 3001 to 3300), 446 in all; 7 cores. Records carry the name of the program.

**2 (2026-12-27, 21:55, after 38 units).** The question, the exact checks and the stop rule stay. The phases control-16, from-11 and from-12 are closed at 3, 21 and 6 units; new phases with two changes that were measured with 11 faces (two sessions together; details in the [page of the evening](../../reviews/2026-12-27-evening/README.md)).

* *Few walks for a family.* 3,809 families of growths from 7 to 11 faces gave 11 solids, three in the first walk of the family, all by the fourth. A family that ends in a solid is near it from the start: 18 changes of sign orbits at the median, the others 39. Going down from four missing orbits to one brings nothing nearer. So at most four walks for a family (`VMAX`), half of all walks are new starts.
* *The rule of the axis* (NUMERICAL). The axis of the half-turn meets each pair of planes and the kept plane X in one point. In all solids known with 7, 8, 11 and 16 faces (38, 70, 111 and 3 shapes) and in 56 of 64 types with 12 it goes in or out at every one of these points; between infinity and X there are 1 and 2 pairs with 7 faces, 2 and 3 with 11. All 12 solids that grew from 7 to 11 have the new pairs in one order on the axis, of a dozen that this leaves, and so have the 7 that grew from 8 (X and the new pair in the middle). For 15 faces the same rule means 3 and 4 pairs, and one order for each kind of start. In the units before this amendment 1 of 48 low families from 11 faces had it. 187 of the 300 starts with 12 faces break the rule themselves.
* *Effect with 11 faces*: about 2 complete solids a core-minute, before 0.2.
* *Phases*, units of 600 s, own pools, 7 cores, 400 units:

| Phase | Starts | Order on the axis | Units | Seeds |
|---|---|---|---|---|
| axis-11 | 111 shapes with 11 faces | the one of the solids with 11 (`AXIS=7`) | 130 | 5001 to 5130 |
| axis-11-any | the same | any that the rule allows (`AXIS=1`) | 50 | 5501 to 5550 |
| axis-12 | 173 shapes with 12 faces that obey the rule | the one of the solids with 11 | 130 | 6001 to 6130 |
| axis-12-any | the same | any | 50 | 6501 to 6550 |
| axis-16 | 4 solids with 12 faces, 5 shapes each | any | 40 | 7001 to 7040 |

* *Predictions*: axis-16 finds a solid with 16 faces (70 %); axis-11 and axis-12 meet maps with one missing orbit (75 %); more maps with at most two missing orbits in the first 60 units than the 30 units before (80 %); a solid with 15 faces (15 %).
* *What the numbers will mean*: if axis-16 finds its solid and the phases with 15 faces meet hundreds of maps with one or two missing orbits, none completed by the last pair of handles either, the analogy with 11 faces ends here, and that is worth knowing. NUMERICAL in any case.

**3 (2026-12-27, 21:58).** Program only: tables made anew by a second AI session (Opus), about twice as fast again, 3,600 scores a second. All 2,308 recorded searches and 1,200 on random planes give the same values; walks with 11 and with 15 planes go the same way step by step (219 and 114 saved states); no reports from the sanitizers. Units that start later use it (`program` in the records).

**4 (2026-12-28, 00:20, after the units of amendment 2 that had run).** The phases of amendment 2 are closed. Their one order on the axis is not the right one for 15 faces: axis-11 stayed at four or more missing orbits; axis-16 came to one.

* *The axis pattern* (second session, [`axis.py`](../../reviews/2026-12-27-evening/axis.py); NUMERICAL). Number the pairs along the axis from X, first on the side where the solid is. The edge of pair i through the axis ends at the planes of one pair: 2 3 1 in all 38 shapes with 7 faces, 2 3 1 5 1 in all 111 with 11; and these edges are convex or reflex always in the same order, c c r and c r c r r. `grow.cpp` can now stay inside one pattern (`RING`, `TYPES`).
* *Effect with 11 faces*: with the pattern given 78 of 280 families end in a complete solid, 187 a core-minute (2 with the rule of the axis alone, 0.2 on the evening before). With 16 faces a known pattern comes to one missing orbit within a minute, no complete solid in 13 core-minutes.
* *For 15 faces the pattern is not known.* 8, 12 and 16 faces have several (3, 6 and 3 in the solids known). Patterns copied from the step 7 to 11 did worse than no pattern.
* *New phase, a tournament* ([`patterns.py`](patterns.py)): all 4,228 patterns of the states saved so far (at most 12 missing orbits), one process of 12 s each; then the best quarter gets 40 s, the best quarter of these 120 s, then 360 s and 600 s, always at least four patterns. Rank: rate of families, one with v missing orbits counts 8^-v (with 11 faces a level has about ten times as many families as the next lower one). Control: the same with the 600 lowest patterns with 16 faces on one of the 8 cores.
* *Does the rank find the right pattern?* With 11 faces, complete solids left out, the pattern 2 3 1 5 1 comes out as number 5 of 291 (growth without rules), 2 of 337 (7 to 11 with the rule of the axis) and 1 of 184 (8 to 11).
* *Predictions*: the control finds a solid with 16 faces (45 %); some pattern reaches one missing orbit with 15 faces (75 %); a solid with 15 faces (12 %).
* *What the numbers will mean*: patterns that no state has shown yet are not tried, and a right pattern can lose in round 0. So "none" says only that none of these patterns is as easy as the one with 11 faces.
* *Budget*: 8 cores until about 07:30.

**5 (2026-12-28, 01:50, after 2,900 of the 4,228 patterns of amendment 4 had their first 12 s).** The tournament becomes a genetic search over patterns. Reasons, both seen in its own numbers:

* *The harvest does not hold the right patterns.* None of the patterns of the three known solids with 16 faces (4 1 2 3 6 7 8 5 rrcrrcrr, 5 3 4 3 6 5 6 4 ccrrrrcc, 2 3 2 8 1 7 6 7 cccrrccc) is among the 2,585 collected with 16 faces. The first two differ from the two best ones in one pair and its mirror image: another end and another type at once.
* *Good patterns lie near good patterns*: over 6,837 pairs of patterns that differ in one sign the correlation of the results is 0.32 (random pairs 0.00).
* *The rank was led by old states*: the first six places were harvested, not found by the tournament.

What changes:

* The value of a pattern counts only what the tournament found itself, per second.
* Asynchronous halving: as soon as a pattern is in the best quarter of its round it may get the next, longer one.
* Four of ten jobs try new patterns, seven of ten of these are children of a good one: one pair, sometimes two, gets another end and type. With 16 faces the children are symmetric to the reversed axis, like the three known ones.
* *Predictions*: the control meets at least one of the three known patterns (80 %) and finds a solid with 16 faces (45 %); a child is in the first ten places with 15 faces (80 %); one missing orbit with 15 faces (75 %); a solid with 15 faces (10 %).
* *Budget*: 7 cores until about 07:30, the last of them for the control.

**6 (2026-12-28, 02:40, after 113 children of amendment 5).** Three repairs of the genetic search, from its first 50 minutes:

* *Children found no start.* 72 of 107 children gave no solid of any level in 4 s from fresh planes; the known pattern 4 1 2 3 6 7 8 5 with 16 faces was among them. A child now starts from the 30 best states of its parent; only the pairs with another end or type are drawn anew, at the same place on the axis (`PARENTS`, `PLACE` in [`grow.cpp`](../../reviews/2026-12-27-day/grow.cpp); no plane keeps its type). Tried on the two known patterns with 16 faces: 8 and 6 families in 20 s, down to five missing orbits and to one.
* *Walls took the time.* One pattern had 297 families at three missing orbits and none below. A pattern with 25 families at its lowest level (60 at two missing orbits, 150 at one) gets no more time.
* *The control changes its question.* It runs the two known patterns with 16 faces, 300 s in turn, and measures how long a right pattern needs for a complete solid. Without this number nobody can say how long a pattern with 15 faces has to run before its failure means something.

Checked: without parents the program walks as before (103 of 103 states equal), no report from the sanitizers. *Predictions*: a solid with 16 faces from a known pattern before 07:30 (50 %); 15 faces as in amendment 5. *Budget*: 8 cores, one of them the control.

**7 (2026-12-28, 02:55).** Two things happened in amendments 5 and 6 that change the search.

* **The control found a solid with 16 faces** (EXACT, both checks: V 112, E 168, genus 21; [file](results/solids/16-faces.json)). Its axis pattern 5 3 2 3 6 5 6 4 cccrrrcc is none of the three known ones and is not symmetric to its own mirror image; its face map is not among the four saved ones nor in the list of 127 maps of the known family (E-261222-02).
  It came in the 360 s round of the second-best pattern, after 938 walks, with 17 families at one missing orbit, 18 at two and 56 at three. So the method reaches this size, with 1 of about 18 families at one missing orbit going on to a solid, and a pattern that works shows families at every low level, not a wall.
* **The search for 15 faces had left out most positions of the kept face X.** The side of X where the solid is has an odd number of pairs. `grow.cpp` allowed only the middle one, 3 of 7, by analogy with 1 of 3 (7 faces) and 3 of 5 (11 faces). That analogy rests on one face map with 7 and one with 11 faces. In a first test 5 of 7 comes as low as 3 of 7 in the same time (from 12 faces, 25 s: two families at three missing orbits against one), 1 of 7 nearly as low, 7 of 7 much worse.
* **The position joins the search**: it is part of the pattern (`SIDE`, or a digit after `TYPES`; nothing is changed where it is not given). Eight processes collect starts for 5 of 7 (from 11 and from 12 faces) and 1 of 7 (from 12) for 8 minutes; their patterns join the tournament and are mutated like the others, always inside one position.
  After these 8 minutes (1.1 core-hours): 5 of 7 has patterns with one (from 12) and two missing orbits (two from 11), 1 of 7 two with two missing orbits. 3 of 7 needed more than ten core-hours for one pattern with two.

* **Less time for patterns that stay behind.** The pattern that gave the solid had one missing orbit in its first 12 s. A pattern now goes on only with at most 4, 3, 2 and 1 missing orbits after 12, 52, 172 and 532 s; the time goes to new patterns. The last core repeats the three patterns known to be right for 65 minutes, then joins the search for 15 faces.

*Dropped after one test*: 11 faces from solids with 12 faces less one pair plus X. 633 families in 90 s, 54 of them at one missing orbit, no solid (7 to 11 with the same rules: about 2 a minute). So 15 from 16 less one pair is not tried.

*Predictions*: a pattern of the new positions is among the first ten (60 %); one missing orbit with 15 faces in any position (75 %); a solid with 15 faces (12 %). *Budget*: as before.

**8 (2026-12-28, 03:00). Mutations go where a pair is missing.** The best pattern of the new position, 3 5 4 6 4 3 5 rrcrccr with 5 of 7, has 22 families at one missing orbit and none below; in all 22 it is the same pair, X and the sixth. Other walls are as uniform: 2 1 2 6 4 7 6 ccccrrr always lacks the fourth pair with X and with the seventh.

The three patterns with 16 faces that carry solids say what to do. Each of them differs from the nearest wall only in pairs that belong to a missing pair of that wall: 4 3 2 3 6 7 6 5 lacks (2, 8) or (1, 7), and 4 1 2 3 6 7 8 5 differs in the places 2 and 7; 5 3 2 3 6 7 6 4 lacks (1, 6), (2, 8) or (3, 8), and the two solids differ from it in 6 and in 3 and 6. Three cases, found after the fact.

So a child now changes, in 85 of 100 cases, a pair that is short of a neighbour in the lowest states of its parent. *Prediction*: among the children tried from now on the share with at most three missing orbits is at least three times that of the harvested patterns (1.3 %).

**9 (2026-12-28, 03:35).** What the half hour of amendment 8 showed, and what follows.

* **The aimed mutations failed.** Of 922 children 553 have no start at all, and 0.3 % come to at most three missing orbits; the harvested patterns tried in the same time 8.1 %. The prediction (three times the share of the harvested ones) is wrong by a factor of 80. Single entries of a pattern cannot be changed at will.
* **A pattern that works keeps working.** 5 3 2 3 6 5 6 4 cccrrrcc gave three more solids with 16 faces in 10 minutes of one core. The two other known patterns gave none in 15 and 10 minutes.
* **A sign that tells a wall from a right pattern.** The families at one missing orbit of the working pattern lack four different pairs (24, 10, 3 and 3 of 40). Every wall with 15 faces lacks the same pairs in all its lowest families. So a pattern stops when its 12 lowest families lack the same pairs.
* **The working pattern came from free growth**, with one family at two missing orbits in 80 core-minutes. The new positions of X have had 48 (5 of 7) and 16 core-minutes (1 of 7).

Change: growth without a given pattern in the new positions, 120 s a unit, becomes the source of new patterns (about half of the time); every pattern it finds with at most six missing orbits joins the tournament. Children get 5 %. The control ends; all eight cores work on 15 faces until about 07:15.
*Prediction*: a pattern with 15 faces whose lowest families lack different pairs at one missing orbit (50 %); a solid with 15 faces (12 %).

**10 (2026-12-28, 04:42, the control of this amendment had just started).**

* **Free growth in the new positions repeats itself.** 145 units of 120 s (4.8 core-hours) found 2,100 new patterns, but only one with one missing orbit (3 5 4 6 4 3 5 rrcrccr, in 37 units, always X and the sixth pair) and five with two. All were tried on their own: walls. With 16 faces 1.3 core-hours had given 12 patterns with one missing orbit.
* **The rule of the axis costs nothing.** In all states with 15 faces and at most three missing orbits, also in the phases without the rule, all seven pairs cross the axis.
* **12 faces, the same two stages from 8 faces** ([`stage.py`](stage.py)): 688 patterns with 8 s each, five of them carry solids, 32 solids in 40 core-seconds: 2 6 2 6 3 5, 4 6 6 5 1 5, 2 6 2 1 1 3, 2 6 1 5 1 5, 2 6 2 6 1 5 (three classes, two read in both directions). All were known. A right pattern with 12 faces shows itself within seconds, as with 11.
* **What the control had left open**: the new solid with 16 faces grew from 12-face solids that sit inside known solids with 16. For 15 faces there is no such hint; the starts are all known solids with 12 (173 shapes, 24 patterns) and with 11 faces.

New control, the same two stages for 16 faces from the general list of 173 shapes: 8 minutes of free growth on 8 cores, then 12 s for each pattern, the lowest first, 20 minutes.
*Prediction*: it finds a solid with 16 faces (50 %). If it does, the failure with 15 faces after several times this effort counts against 15 faces with a half-turn that contain a known solid with 11 or 12 faces. If it does not, the failure says little.

**11 (2026-12-28, 05:40).** The control of amendment 10 passed, and more:

* **16 faces from the general list, no hint**: free growth found solids after 425 s on 8 cores (three of eight processes, 8 solids of one valley); 800 patterns with 12 s each gave two more patterns with 6 solids. With the earlier hits 18 solids, all through both exact checks, **13 face maps, none of them known before** ([list](results/solids/16-faces.txt)); axis patterns 5 3 2 3 6 5 6 4 cccrrrcc, 2 3 4 5 4 8 1 7 ccrccrrc, 2 3 4 5 4 5 1 7 ccrccrrc and 2 3 2 5 4 5 1 7 cccccrrc. All have 112 corners, 168 edges, 21 holes.
* **What sits inside 16 faces**: a complete search on all choices of six pairs in 15 solids with 16 faces (17,024 cases) finds solids with 12 faces in each, 6 to 12 of them, and of three patterns only: 2 1 4 5 4 3 rrrccr, 3 1 4 5 4 2 crrccc and 2 3 2 6 1 5 cccrrc. In the known family these are the three axes of one solid. The list of starts for 15 faces had no solid of the first two patterns and ten shapes of the third.
* So 15 faces were grown from these inner solids, too: 4 minutes of free growth on 8 cores in each position of X, then 5 minutes of tests. Seen so far: at best 4 (5 of 7), 2 (1 of 7) and 3 missing orbits (3 of 7), no solid.

**Last run, the clean comparison.** For 15 faces exactly what the control did for 16: the same list of 173 shapes with 12 faces, 8 minutes of free growth on 8 cores, 20 minutes of tests with 12 s for each pattern, once for each position of X (5, 1 and 3 of 7), until about 07:15.
*Prediction*: no solid (92 %). *What it will mean*: with 16 faces one such run gives solids of three patterns; three runs with 15 faces that give none say that solids with 15 faces and a half-turn that contain a known solid with 12 faces are at least several times rarer, or do not exist. It is not an exclusion.

## Amendment 12 (2026-12-28, 07:10, after the conclusion): 12 faces with at most 7 holes

The first question of this project, with the two stages of amendment 10 and nothing new in the program: growth from the 70 solids with 8 faces under the rule of the axis, then every code on its own; the search for cells takes only solids with at most `GMAX` holes. On 2026-12-27 the control with 8 holes failed, so nothing could be said about 7. Tonight 19 of 39 solids with 12 faces have 8 holes without any limit, so the control should pass now.

* **Control**, `GMAX=8`: 2 min of growth, 5 min of tests. Fewer than 3 solids: no statement about 7 holes.
* **Run**, `GMAX=7`: 6 min of growth, 12 min of tests. 8 cores, 3.3 core-hours in all.
* **Predictions**: the control passes, 85 %. At most 7 holes: one missing orbit is reached, 60 %; a solid, 4 %. A hit goes to `candidate-check` first.

*Seen (07:16)*: the control failed, no solid in 2 min of growth and 200 of the 4,941 codes that the limit leaves; the run at 7 holes was stopped. **No statement about 7 holes.**

## Amendment 13 (2026-12-28, 07:30): are the new solids with 16 faces a family of their own?

H-261222-02 names the test: a verified solid whose face map is not in the known family and whose own walk does not reach it. The walk: `grow.cpp` with two lines changed (it goes on after a full solid is reached, and a step may be as small as 1e-7), one half-turn, every accepted state a full solid. First looks of a minute: from the new solids 45 face maps, none of the known 128; from the 112 known solids, along each of their three half-turns, not one step in about a million keeps all pairs adjacent, also when up to three pair orbits may be missing on the way.

* **Run**: 5 minutes on 8 cores from the new solids, in rounds of 30 s that start from the solids of the round before; one solid of every map goes through both exact checks.
* **Prediction**: 60 to 150 maps, 80 %; one of the known family among them, 5 %.
* **What it cannot say**: the known solids are a hundred times thinner, and with one half-turn the walk does not even lead from one of them to the next (that needs two changes at once). So "not reached" is evidence for a second family, no proof.

*Seen (08:09)*: 253 face maps, all solids pass both exact checks, none of the known family; 8 families of maps joined by single steps (123, 48, 37, 35, 7 maps, and 3 single maps). The first runs always started from the same solids and seemed to close at 54 maps; with the same number of walks from every map the list went on growing. An earlier sentence is corrected: the known family has 16 codes on its axes, not three, all of them the same from both ends.

*Seen later (strategy review, 2026-12-28)*: amendment 12 was void by design. Under the rule of the axis the number of holes with 12 faces is even, so a limit of 7 meant 6. See [I-261228-02](../../ideas/I-261228-02-two-silent-pairs.md).
