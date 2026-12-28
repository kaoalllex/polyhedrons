---
id: I-261225-02
title: Thirteen faces as a solid with ten faces and a beam of three planes
date: 2026-12-25
status: tried
origin: [I-261225-01, H-261223-02]
---

**One line**: 13 = 10 + 7 - 4. Take a solid with 10 faces of the even rule, choose two of its thin plates and lay a beam of three planes along their common line, so that beam and plates are a solid with 7 faces.

**Why**: 11 = 8 + 3 is of this kind, and solids with 10 faces exist in many shapes. One case is a hint, not more (7 = 4 + 3 says nothing, [I-261225-01](I-261225-01-growth-by-four.md)).
**What is harder than for 15**: no known solid with 10 faces has a half-turn, so the beam has nine free numbers instead of four, and a complete search on 13 planes without symmetry takes minutes instead of a fraction of a second.

**Cheapest test**: first the control without symmetry, a beam on a solid with 8 faces: planes 0, 1 and 10 of a solid with 11 faces forgotten and found again. The second fresh session measured about one hit in 16,000 to 100,000 random beams; signs of the solid with 7 faces and balance as in `glue.cpp` should raise this a lot. Then the same on ten faces, with cells far from the beam kept. Every walk starts at a random place of the planes; without that the searches of 2026-12-25 were nearly blind ([final checks](../reviews/2026-12-25-final-checks/README.md)). The price of the control comes before any plan for a night.
**What would kill it**: the control needs more than an hour per hit, or a few hundred solids with 10 faces without a hit at the rate of the control.

**Correction, 2026-12-26** ([page](../reviews/2026-12-26-why-the-beam-fits/README.md)): in all known solids with 11 faces the beam and the Szilassi polyhedron use one sheet of each of the four plates, not two whole plates. So the beam belongs on one sheet of each bundle of (4, 2, 2, 2), and it looks for a tetrahedron that it makes into the Szilassi polyhedron. For the control 8 + 3 the nine numbers and 119 inequalities of that page say where the beam is; the half-turn has to be given up there.

**2026-12-26, control**: 8 + 3 = 11 without the half-turn found no solid in 41,133 balanced types of planes at the right place, worth about 4 blind core-hours; the limit was one core-hour for a hit ([page](../reviews/2026-12-26-why-the-beam-fits/README.md#a-beam-without-the-half-turn-item-2-for-13--10--3)). This search is parked, not the idea: [E-261226-01](../experiments/E-261226-01-thin-plates-with-four-sheets/PLAN.md) reaches (4, 2, 2, 2) and a beam from the other side.

**2026-12-26, later**: E-261226-01 found no solid with 13 faces either ([conclusion](../experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md)).

2026-12-28: tried: its control without the half-turn failed ([strategy review](../reviews/strategy-review-2026-12-28.md)).
