---
id: I-261227-04
title: Walk through sign tables with a solid in hand, and let a face fall into pieces for a while
date: 2026-12-27
status: tried
origin: [E-261227-02, I-261227-02]
---

**One line**: change one sign of the oriented matroid at a time, not a plane; carry the solid along; a face in two pieces costs something but is allowed.

**Why it may work**: every time a new solid was found, a restriction had been taken away before. All walks of this project kept every face in one piece. This one does not, and it makes millions of steps a second instead of hundreds. The program comes from a blind session, an hour long ([page](../reviews/2026-12-27-day/README.md#a-walk-through-sign-tables-with-faces-that-may-fall-into-pieces)).

**Seen**: with 11 faces it goes from near-solids with one missing orbit to a full solid (3 of 16 walks of 12 s). With 15 faces it found new maps with one missing orbit within minutes, and sign tables in which all 105 pairs of planes touch while two faces are in two pieces.

**Limits**: signs, not planes, so a hit still needs planes. It stays near its start; from nothing it finds 8 faces, not 11.

**Next**: a night from all near-solids with one to three missing orbits, also from those with 14, 16 and 18 holes; the same freedom in the growth with real planes ([`grow.cpp`](../reviews/2026-12-27-day/grow.cpp)); the control with 11 faces inside the run.
