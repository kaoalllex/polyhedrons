---
id: I-261227-12
title: Starts without a core - look for 15 faces next to the solids that are not built around a tetrahedron
date: 2026-12-27
status: tried
origin: [owner, FD16, I-261223-16, I-261226-04]
---

**One line**: all present near-solids with 15 faces belong to one family, the one with a [core tetrahedron](I-261223-16-core-tetrahedron.md); three solids with 12 faces do not, and next to nothing has been grown from them.

**Seen** (NUMERICAL): 59 near-solids with 15 faces and one to three missing orbits were looked at, nine that miss one orbit and samples of 25 that miss two and three; every one has exactly one core. The growth, the walk through sign tables and the guesses of outlines start from them. None of these programs demands a core, only their starts have one. With 11 faces 4 of 63 near-solids have none.

**Audit of the starts** (NUMERICAL, the same evening; face maps compared up to names and mirror image, control: the 22 solids with 8 holes give one map). The list from which 15 faces were mostly grown has 4,480 lines with 12 faces. One of the three solids without a core is in it, line 11 of `solids-12.txt`, with 8 lines; the two others are not. More than that: of the 26 maps with 10 holes that the [annealing without filters](I-261226-04-search-without-filters.md) found **17 are not in the list**, and the map with 8 holes is not either. A wider list, used once, has that one and at least four of the 26. First lines of the 18 unused maps: 5, 6, 7, 9, 14, 24, 25, 27, 32, 35, 39, 42, 43, 44, 48, 57, 58, 60.

**Pilot** (one core for 50 s each, [`grow.cpp`](../reviews/2026-12-27-day/grow.cpp), 12 + 3 planes, planes of the starts turned so that bit 1 is the inner side): from the three solids without a core and from three with one the walks come equally far, to 9 missing orbits. Too short to compare.

**Test**: the same growth from both kinds of starts with the same time, at most 50 min on two cores. Count the least number of missing orbits, and how many of the good states still have no core: a beam may bring one back.
**Next to it**: the unused maps of the audit as starts, with or without a core; they are ready and cost nothing.
**If states without a core come to one to three missing orbits**: they are new sources for the guesses of outlines and for the walk.
**What would kill it**: the growth stops clearly earlier than from the usual starts, or all good states have a core again.

**Why a core is so common is not known.** One reason may be that a plane between the two blades crosses the plates of both and so meets many others at once. Another is the choice of starts: 52 of the 64 solids came from planes near a [hub](I-261226-03-hub.md), the three without a core as well.

**The 18 unused starts, first result** (NUMERICAL, pilot of [E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/PLAN.md), 42 core-minutes with the new step of `grow.cpp`): ten face maps with three missing orbits, none lower; four of the ten were not known. They are among the starts of that night. The planes of all 64 solids also carry complete solids with only six face maps in all (three programs agree), so for a growth the type of the planes counts more than the map.

**After the night** ([page](../reviews/2026-12-27-evening/README.md)): growth of 8 + 4 planes from the solids with 8 faces inside the three without a core gave a fourth one with 12 faces (new face map, EXACT) in 25 s. 12 + 4 planes from the three gave near-solids whose last step leads to three full maps with 16 faces, new, with signs, without planes yet. For 15 faces nothing: both kinds of starts came to three missing orbits. **Next**: planes for the three maps; if one is a solid without a core, look for a rule.

2026-12-28: tried: done in the evening of 2026-12-27 and in E-261227-04 ([strategy review](../reviews/strategy-review-2026-12-28.md)).
