---
id: I-261223-19
title: One table for all n - good states with n planes are starts for n - 1, n + 1 and n + 2
date: 2026-12-23
status: parked
origin: [I-261223-04, I-261223-17]
---

**One line**: one archive of good states for every n from 8 to 16, with and without the half-turn. Moves lead to n + 2 (a plane becomes three), n + 1 (a repair plane) and n - 1 (a plane is taken away, two are merged); annealing follows every move, and the best states stay in the table.

**From outside**: the pipeline with the present records of the Heilbronn problem ([arXiv:2611.38364](https://arxiv.org/abs/2611.38364)) works like this: starts from neighbouring n, ruin and recreate, symmetric starts, exact check at the end.

**What we have**: `grow.cpp`, `rep.cpp` and `fb.cpp` in the [fresh-look folder](../reviews/2026-12-23-fresh-look/README.md) read and write the same lines. By hand the chain 8, 10, 12, 14 took about four minutes on one core, 10 to 11 by repair a second.
**What differs from E-261222-02 and E-261223-05**: these had one source and one target each; here every n is a control for its neighbours, and 13 and 15 get starts from both sides.

**Gate**: from the solids with 8 faces alone the table fills 10, 11, 12 and 14 within an hour on 8 cores.
**What would kill it**: 13 and 15 stay empty for a night in which 16 fills.

2026-12-25: parked before it was built: the exact step from 8 to 11 faces takes seconds, so a table filled by annealing would be the slower way.
