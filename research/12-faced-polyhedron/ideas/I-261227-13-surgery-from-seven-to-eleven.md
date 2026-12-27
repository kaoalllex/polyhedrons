---
id: I-261227-13
title: From 7 to 11 faces by one local rule, and how much of a small face map stays in the next one
date: 2026-12-27
status: tried
origin: [I-261227-03, I-261227-05]
---

**One line**: the map with 11 faces is the map with 7 faces with four new faces cut in, by a rule that can be written down; the same rule applied to 11 faces gives nothing with 15.

**The rule** (found by Codex, repeated here): take three neighbours c, a, b in a row on the kept face X, new faces P, Q and their images P', Q' (small letters with a prime are images). On X put `Q c P` between a and b. On c put `P X Q Q' P' b'` between a and X. On b put `P a' c' P Q Q' P' Q` between X and a. The formula of [I-261227-03](I-261227-03-one-formula-for-all-maps.md) then gives all four known maps with 11 faces in 0.2 to 0.3 s each. These four are one map with two independent swaps of an edge.

**How much stays** (NUMERICAL, all known maps, best naming that respects the half-turn):

| Step | Corners that stay corners | Edges that stay the same |
|---|---|---|
| 7 to 11 | 12 of 14 | 13 of 21 |
| 8 to 12 | 18 of 24 | 17 of 36 |
| 12 to 16 | 54 of 60 | 66 of 90 |

The new faces run around the whole body and cut edges in many places. The corners they need are few and lie apart.

**From 11 to 15** (UNSAT-SOLVER for "refused"):

| What the formula is given | Cases | Refused | Open |
|---|---|---|---|
| the rule on X, b and c, at every place of the four maps | 180 | 180 | 0 |
| X and b by the rule, c only in its old parts | 93 of 180 | 93 | 0 |
| X and c by the rule | 90 | 0 | 90 (60 s each) |
| all edges far from four opened corners, X and c by the rule | 188 of 234 | 188 | 0 |
| the same without the rule on c | 3 | 0 | 3 (25 s each) |

**In real planes it is no small step.** Of the 14 corners of the solid of Szilassi inside a solid with 11 faces only four keep even the local shape of the body. The even steps are different: from 12 to 16 faces 56 of 60 corners keep it.

**Next**: longer runs of the open rows, with the solver in its mode for formulas that have a solution (`--sat`): a control with 16 faces went from 5 to 7 minutes down to about 45 s.
