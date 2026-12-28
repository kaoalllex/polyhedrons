---
id: I-261228-03
title: Torn faces refused inside the solver - the one formula for other axes
date: 2026-12-28
status: open
origin: [I-261227-03, I-261227-14]
---

**One line**: the [one formula](I-261227-03-one-formula-for-all-maps.md) loses its time on faces that fall into several pieces; refuse such a face as soon as one of its rings closes, while the solver runs.

**Ready**: [`formula.cpp`](../reviews/strategy-review-2026-12-28-checks/formula.cpp) does it for the half-turn, about 250 refusals a second with 11 faces (before: whole models, 100 a minute with 15 faces). For the half-turn it is not enough: the right code with 11 faces is not found in 40 s.

**Cheapest test**: 15 faces with an axis of order 5 and with order 5 plus half-turns. Lists of planes already say none (NUMERICAL); an UNSAT here would hold without a list.
**What would kill it**: order 5 is still open after an hour.
