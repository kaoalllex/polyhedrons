---
id: I-261226-04
title: Search without filters - known solids are one family of many
date: 2026-12-26
status: open
origin: [E-261222-02, I-261226-03]
---

**One line**: rules read from known solids (balance, core, smaller solids inside) keep a search inside the known families; run the plain annealing of planes and cells again, from random planes, with a half-turn.

**Seen** ([page](../reviews/2026-12-26-judgement/README.md)): a control with 12 planes met a family of genus 8, far from balance, and others of genus 10 and 11 on planes that are not in our list. The list had been made by walks from known solids.

**Cheapest test**: [E-261226-04](../experiments/E-261226-04-annealing-without-filters/PLAN.md): 12 faces for the rate and the best setting, then 13 and 15.

**What would kill it** for odd numbers: a night on 13 and 15 at the setting that finds 12 every few minutes, without a solid and with energies that stay as high as in the earlier runs. That parks it and excludes nothing.
