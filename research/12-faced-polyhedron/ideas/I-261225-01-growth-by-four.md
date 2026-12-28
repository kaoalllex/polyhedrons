---
id: I-261225-01
title: Growth by gluing - the known solids with 11, 12 and 16 faces are smaller solids laid over solids with 7 or 8 faces, with four common planes
date: 2026-12-25
status: tried
origin: [I-261223-13, I-261224-02]
---

**One line**: 11 = 8 + 7 - 4, 12 = 8 + 8 - 4, 16 = 12 + 8 - 4. So 15 = 12 + 7 - 4 = 11 + 8 - 4.

**Seen** ([counts and programs](../reviews/2026-12-25-blocks/README.md), NUMERICAL): every known solid with 11 faces contains one solid with 8 faces and, among five with 7, one that covers all planes together with it; the two share four planes and have the same inner sides. Two thirds of the 3,350 types with 12 faces are two solids with 8 faces in the same way, also P1, P2 and the solid of the even rule. The planes with 16 faces are four groups of four in a ring.
Two sessions that saw the solids but none of our ideas found the same thing. The second one saw it in space: a *beam* of three planes laid along the line in which two thin plates (four planes) cross. Beam and plates together are a solid with 7 faces.

**What the pattern is worth** (corrected in the evening of 2026-12-25): a beam adds three faces, a solid with 8 adds four, so the next odd ones would be 13 = 10 + 3 ([I-261225-02](I-261225-02-beam-on-ten-faces.md)) and 15 = 12 + 3. But the pattern rests on 11 = 8 + 3 alone. 7 = 4 + 3 says nothing, because any four planes in general position carry a tetrahedron, and 5 and 9 fit only because there is no solid with 2 or 6 faces.
The part with 8 faces inside 11 is the solid of Röst and Vígh, the first one of the even rule. So the sharper question is: does a beam also fit the rule with 12 faces?

**How to search** (`glue.cpp`): keep the type of the larger solid, start at a random place of its planes, bring the new planes into the signs of the smaller solid, then walk to balance; every balanced type gets a complete search. Two filters for the beam hold in every known solid with 11 faces: the plane x lies in two blocks, and the planes have a core.
No limit of exceptions from "a cell in both parts is solid, a cell in none is empty": the limit of 12 loses nearly all known types with 12 faces. Without the random start the search is nearly blind ([final checks](../reviews/2026-12-25-final-checks/README.md)).

**Where to look first for 15**: on the 494 types with 12 faces that contain the solid of Röst and Vígh as 11 does, at the 3,952 places where the beam lies on it in the same way.

**Control**: 11 faces blindly, about one walk with a solid in two core-minutes.
**What would kill it** for 15 faces: both nights of [E-261225-01](../experiments/E-261225-01-beam-on-twelve-faces/README.md) without a solid while the control passes in each. That parks this form and excludes nothing.

**2026-12-25, night**: the sharper question got a first answer, no beam found on the rule with 12 faces ([amendment 1](../experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces), NUMERICAL, no exclusion). The other 493 types are for night 1.

**2026-12-26**: night 1 found no beam at the first places of the 494 types ([conclusion](../experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md)). Night 2 takes their other places.

**2026-12-26, later**: why the beam fits ([I-261226-01](I-261226-01-one-sheet-of-every-plate.md)): it takes one sheet of each plate. "Laid along the line where two thin plates cross" is only how it looks.

**2026-12-26, evening**: the other sum, 15 = 11 + 8 - 4, was never tested with the repaired search (one run of 45 min with the old start and `EXC=12`). It is the step by four that 11, 12 and 16 show; week plan item 9.

**2026-12-26, night** ([page](../reviews/2026-12-26-judgement/README.md)): the 494 types are 362 up to mirror images. Night 2 was stopped after a quarter without a solid, and the form 12 + beam is parked at 105 core-hours. All these searches keep only balanced planes, which is a property of the known solids and not of all. The price of 15 = 11 + 8 - 4 is measured: 23,040 places, 1.7 s a walk, so one round over all places costs 11 core-hours; at the 176 places that look like the known ones, short walks found nothing.

2026-12-28: tried: run with thin sheets, beams and free growth, no solid with 15 faces ([strategy review](../reviews/strategy-review-2026-12-28.md)).
