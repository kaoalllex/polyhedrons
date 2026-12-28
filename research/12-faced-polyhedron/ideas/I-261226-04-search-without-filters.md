---
id: I-261226-04
title: Search without filters - known solids are one family of many
date: 2026-12-26
status: tried
origin: [E-261222-02, I-261226-03]
---

**One line**: rules read from known solids (balance, core, smaller solids inside) keep a search inside the known families; run the plain annealing of planes and cells again, from random planes, with a half-turn.

**Seen** ([page](../reviews/2026-12-26-judgement/README.md)): a control with 12 planes met a family of genus 8, far from balance, and others of genus 10 and 11 on planes that are not in our list. The list had been made by walks from known solids.

**First result, the same evening** ([amendment 1](../experiments/E-261226-04-annealing-without-filters/PLAN.md#1-result-of-tune-12-and-a-second-part-by-day-2026-12-26-written-before-its-run)): 30 solids with 12 faces in 6.7 core-hours, of genus 8, 10 and 11. One rule from the known solids does help: planes near a hub ([I-261226-03](I-261226-03-hub.md)) gave 13 of the 30, plain random planes one. Cooler runs gave 8. Second part: 34 more, but none with 11, 13 or 15 faces in 2.0, 1.0 and 1.0 core-hours. So the method works for 12 faces and has no control yet for odd numbers.

**Cheapest test**: [E-261226-04](../experiments/E-261226-04-annealing-without-filters/PLAN.md): 12 faces for the rate and the best setting, then 13 and 15.

**What would kill it** for odd numbers: a night on 13 and 15 at the setting that finds 12 every few minutes, without a solid and with energies that stay as high as in the earlier runs. That parks it and excludes nothing.

**2026-12-27, what became of its solids**: 17 of the 26 maps with 10 holes were never put into the main list of starts for 15 faces ([audit](I-261227-12-starts-without-a-core.md)), and nobody had looked at their shape; three have no core (STATUS FD16). For 12 faces the method is good (with the hub about four core-minutes for a solid) and gives other maps than walks from known solids. That is its use now: a source of different starts.

2026-12-28: tried: E-261226-04 is concluded, its solids are among the starts of the growth ([strategy review](../reviews/strategy-review-2026-12-28.md)).
