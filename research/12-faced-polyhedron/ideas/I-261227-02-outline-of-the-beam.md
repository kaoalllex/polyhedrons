---
id: I-261227-02
title: The three long faces of the beam have one outline in all solids with 11 faces - as a guide for 15
date: 2026-12-27
status: tried
origin: [I-261225-01, E-261225-01, E-261227-02]
---

**One line**: the kept face X of the beam is a strip with one notch on each side, always; with 7 faces it has none. Look for 15 faces with two.

**Seen** ([`outline.cpp`](../reviews/2026-12-27-day/outline.cpp), NUMERICAL, all 30 known solids with 11 faces): X has the neighbours P Q **Y** S (p) R **y** p q **y** s (P) r **Y**; the bold ones are the two other long faces, small letters images. The solid of Szilassi: Q P **y** q p **Y**.

**Used** ([page](../reviews/2026-12-27-day/README.md#what-the-beam-looks-like)): walks with 15 planes got extra cost while X and Y share fewer than three edges. Walks without it always ended in one dead end with two missing orbits; with it a state with one missing orbit (103 of 105 pairs, EXACT) came after about five minutes on 8 cores.

**What it is worth**: a way out of a dead end, no law. The best maps have one notch and longer ends, and the last step failed from all of them.
