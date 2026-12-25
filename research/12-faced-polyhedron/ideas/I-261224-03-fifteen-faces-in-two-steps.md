---
id: I-261224-03
title: Fifteen faces in two steps - a solid with 12 faces, one more pair of planes, then the fixed plane
date: 2026-12-24
status: tried
origin: [I-261224-02, I-261223-17, I-261223-13]
---

**One line**: every known solid with 11 faces is an arrangement with 8 faces, one more pair of planes and one plane x that the half-turn keeps. Try 15 = 12 + pair + x the same way, but one step after the other.

**Why two steps**: without x a solid with 11 faces is a closed solid with 10 faces that misses one orbit of pairs (29 of 29, [I-261223-17](I-261223-17-repair-plane.md)). So the pair alone must already give a near-solid, and most places of the pair can be dropped before x is tried.
The program `ext.cpp` of [2026-12-24](../reviews/2026-12-24-balanced-planes/README.md) places the pair and x together. For 15 faces it has tested only about 29,000 types; from 8 to 11 it needs about 70,000 for one hit.

**Step 1**: next to each known solid with 12 faces and a half-turn (at least 135 types) all places of a pair, exact search with one missing orbit allowed. **Step 2**: for every near-solid with 14 faces all places of x (one free number, 100 to 200 places), exact search for 15 faces.
**Help**: with 11 faces two planes, b and d of the core, are removable: the other ten are balanced and always have the same neighbourly complex (corrected on 2026-12-25; [exact](../reviews/2026-12-24-balanced-planes/README.md#the-same-afternoon)). If 15 faces are alike, 14 of the planes are balanced. In step 1 x is still missing, so the condition is weaker there.

**Gate**: the same program goes from 8 to 11 and finds the known types; this also gives the price.
**What would kill it**: the gate fails, or no near-solid with 14 faces next to any known solid with 12.

2026-12-25: tried in one step (pair and x together, [blocks](../reviews/2026-12-25-blocks/README.md)): 36,597 types next to all solids with 12 faces, no solid with 15. The two-step form rested on one missing orbit of pairs, which is no law. Goes on as [I-261225-01](I-261225-01-growth-by-four.md), which says where the new planes can lie.
