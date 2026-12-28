---
id: I-261227-09
title: Hot and cold copies - walks at different temperatures that trade their states
date: 2026-12-27
status: parked
origin: [I-261227-06, I-261227-04, I-261029-09]
---

**One line**: hot copies of the walk jump far, cold ones finish carefully, and now and then neighbours in temperature trade places (parallel tempering).

**Why**: every walk of [`signwalk.cpp`](../reviews/2026-12-27-day/blind/signwalk.cpp) is alone and raises the price of a torn face in cycles of six seconds. With 15 faces the walks come back to the same seven maps again and again.

**How**: some eight copies, from cheap to dear torn faces; two neighbours trade by the usual rule, which keeps the balance of each temperature. The moves stay as they are.

**Known before**: named in one line of [rare-event sampling](I-261029-09-rare-event-level-sampling.md), for the strict problem with 12 faces; parked there and never run.

**Cheapest test**: 11 faces from the same eight near-solids with one missing orbit. The present walk ends in a full solid in 3 of 16 tries of 12 s; that is too few to compare, so both programs get the same core-seconds and some hundred tries.
**What would kill it**: no more full solids for the same core-seconds.
**If it passes**: 15 faces, counted by new maps with one missing orbit and not by time.

2026-12-28: parked: a faster walk is not what 15 faces lack ([strategy review](../reviews/strategy-review-2026-12-28.md)).
