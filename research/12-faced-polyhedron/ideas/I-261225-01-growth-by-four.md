---
id: I-261225-01
title: Growth by gluing - the known solids with 11, 12 and 16 faces are smaller solids laid over solids with 7 or 8 faces, with four common planes
date: 2026-12-25
status: open
origin: [I-261223-13, I-261224-02]
---

**One line**: 11 = 8 + 7 - 4, 12 = 8 + 8 - 4, 16 = 12 + 8 - 4. So 15 = 12 + 7 - 4 = 11 + 8 - 4.

**Seen** ([counts and programs](../reviews/2026-12-25-blocks/README.md), NUMERICAL): every known solid with 11 faces contains one solid with 7 and one with 8 faces with the same inner sides; they share four planes and cover all. Two thirds of the 3,350 types with 12 faces are two solids with 8 faces in the same way, also P1, P2 and the solid of the even rule. The planes with 16 faces are four groups of four in a ring.
Two sessions that saw the solids but none of our ideas found the same thing. The second one saw it in space: a *beam* of three planes laid along the line in which two thin plates (four planes) cross. Beam and plates together are a solid with 7 faces.

**Why it fits the numbers that are missing**: a beam adds three faces, a solid with 8 adds four. Then 7 = 4 + 3 and 11 = 8 + 3 exist, and 5 = 2 + 3 and 9 = 6 + 3 do not, because there is no solid with 2 or 6 faces. The next odd ones would be 13 = 10 + 3 ([I-261225-02](I-261225-02-beam-on-ten-faces.md)) and 15 = 12 + 3. This is a pattern in four cases, not a reason.

**How to search** (`glue.cpp`): keep the type of the larger solid, move its planes, bring the new planes into the signs of the smaller solid, then walk to balance. Every balanced type gets a complete search in which the two solids predict the cells and few exceptions are allowed (at most 8 with 11 faces and in the solid of the even rule with 12, 10 with 16).
A second filter for the beam: in every known solid with 11 faces the plane x lies in two blocks; only 1 or 2 % of the balanced types do that.

**Controls**: 11 faces blindly about every two minutes, 12 faces about every half minute on one core.
**What would kill it** for 15 faces: ten thousand balanced types in every class of places without a solid, in runs whose blind controls pass.
