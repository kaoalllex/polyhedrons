---
id: I-261225-03
title: Sides first - choose the inner side of every face, then fill the cells by the monotone rule
date: 2026-12-25
status: tried
origin: [I-261223-16]
---

**One line** (from the second session, 2026-12-25): fix for every plane the side on which the solid lies; then a cell that is on the inner side of more planes than a solid cell is solid too. Search over this choice and the lowest solid cells, not over all cells.

**Why**: the rule is a theorem and already used inside the exact search. What is new is the order: sides with balanced points first, which leaves few choices of sides for 13 planes and no symmetry, where no search has a control so far.
**Cheapest test**: the planes of a solid with 11 faces without using the half-turn: time to the solid with sides first against the present 4 s to minutes. One session.
**What would kill it**: a gain below a factor of ten.

2026-12-28: tried: the search on given planes works this way since `search.hpp` ([strategy review](../reviews/strategy-review-2026-12-28.md)).
