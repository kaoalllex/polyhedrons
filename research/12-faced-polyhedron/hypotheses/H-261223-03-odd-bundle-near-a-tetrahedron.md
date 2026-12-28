---
id: H-261223-03
title: There is a solid with an odd number of pairwise adjacent faces near a tetrahedron
date: 2026-12-23
status: parked
origin: [I-261223-01, E-261222-04]
---

CONJECTURE (S1, genus free). For some odd n there is a solid whose planes lie near the four faces of a tetrahedron, in four thin bundles of at least two planes each. The rival: every bundle of such a solid has an even number of planes, whatever n is.

Why it matters: in the rule for even n every bundle grows by two planes at a time. One odd solid with thin plates could be a seed that grows in the same way to all larger odd n. The odd solids known so far, with 7 and 11 faces, have no two planes that belong together, and none of them grows.

Evidence so far: the rule itself fails by very little for odd sizes. With (3, 2, 2, 2), (3, 4, 2, 2) and (3, 4, 4, 4) exactly one pair of faces is missing, the first and the third plane of the bundle of three, and only this third plane carries several pieces (3, 4 and 6; EXACT).
With nine faces no other bundle of three fits beside the three bundles of the rule (complete, UNSAT-SOLVER).

A verified solid proves it. A complete negative search for given sizes holds for these sizes only.

2026-12-23, [E-261223-04](../experiments/E-261223-04-odd-bundles/CONCLUSION.md): weaker. (3, 2, 2, 2) has no solution at all (UNSAT-SOLVER). The statement about bundles of at least two planes stays open for more faces; with single planes and a solid inside, bundles of three do occur (solids with ten faces).

2026-12-23, [E-261223-06](../experiments/E-261223-06-nine-between-eight-and-ten/CONCLUSION.md): nine faces with the bundles 2+2, 1+1, 1+1, 1+0 and a solid inside: none (complete, UNSAT-SOLVER). The solids with 11 faces that were looked at have no thin bundles at all.

2026-12-24, [E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md): with nine faces there is no solid at all (UNSAT-SOLVER, one program), so the statement now needs 13 or more faces.

2026-12-28: parked: every test so far was negative ([strategy review](../reviews/strategy-review-2026-12-28.md)).
