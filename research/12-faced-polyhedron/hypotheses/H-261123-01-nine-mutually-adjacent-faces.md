---
id: H-261123-01
title: Nine mutually adjacent faces (S1, genus 4 or higher) exist as an embedded polyhedron
date: 2026-11-23
status: weakened
origin: [H-261101-07, owner]
---

## Statement

CONJECTURE (credence 0.28, `ROADMAP.md` credence table, lead review 2026-11-23): an embedded polyhedron with nine
mutually adjacent faces (SPEC S1, 36 pairs, genus free, so genus >= 4 beyond the decided (9, 3)) exists.

## Rival

No such object exists, or none exists on the families the laptop can decide.

## Evidence so far

Weakening of the (9, 3) case is recorded in H-261101-07 (decided UNSAT-VERIFIED at formula scope, STATUS 3i).

* E-261117-04 stage C (STATUS 3bn): all 1071 admissible equivelar (9, 4) classes have an UNSAT-SOLVER plain formula;
  its `tests:` link is empty by the plan, so the evidence is cited here. Non-equivelar (9, 4) and genus >= 5 untouched.
* E-261119-02 (STATUS 3bf, 3bg, 3bh, 3bm): the symmetric route (C3 3+3+3, C2 4 x 2 + 1) ends at genus 4: all (9, 4)
  symmetric formulas UNSAT-SOLVER, C3 (9, 5) has no map, the random 10 % of the C2 (9, 5) list (97830) UNSAT-SOLVER.
* E-261119-03 (STATUS 3bj): no admissible face-transitive nine-face map at genus 7.
* E-261123-01 (STATUS 3bo): the full cubic (8, 3) census leaves only the two known maps SAT; no non-equivelar (9, 4)
  laptop run follows from the gate (owner decision O4 only).
* E-261123-02 (STATUS 3bp): P3 with guarded label breaking decided no (8, 30) cube at 225 s; parked, no nine-face
  formula run. Both gates closed; the owner parked nine faces on 2026-11-23 (O5). Status stays open, credence
  unchanged (the lead re-scores it).

* E-261223-01 (STATUS 3ca, FD14): such an object has **no symmetry** (every genus; computation CERTIFIED, argument PROVED-1). So only asymmetric objects are left, and every search with a half-turn or
  a threefold rotation at nine faces is pointless. Exploratory: the same method without symmetry would take more than about 1,500 core-hours. Status stays open; the lead re-scores the credence.

* E-261223-02 (STATUS 3cb), single cases, UNSAT-SOLVER: none over the frames of five known solids (36 cases without symmetry), none from the planes of known solids with 10 to 16 faces (6,055 subsets). Nine faces with two frames of four planes: open; the whole class would take
  more than 1,000 core-hours. With eight faces this class holds only the two known solids.

No UNSAT-SOLVER entry is a negative result (SPEC §4); credence history in `ROADMAP.md`.

## What would move it

An `--all-pairs` PASS with nine faces (then `candidate-check`) proves it. Checked replays of the formula-scope UNSATs
with census coverage would weaken it for those slices.

2026-12-23, [E-261223-04](../experiments/E-261223-04-odd-bundles/CONCLUSION.md): no solid with the planes in bundles of 3, 2, 2 and 2 near a tetrahedron (UNSAT-SOLVER, no weight against existence). The known solids with 7, 8 and 10 faces share a pattern that leaves four natural cases for nine ([I-261223-09](../ideas/I-261223-09-nine-faces-between-eight-and-ten.md)).

2026-12-23, [E-261223-06](../experiments/E-261223-06-nine-between-eight-and-ten/CONCLUSION.md): the closest cases between the solids with eight and ten faces are empty (38 complete, UNSAT-SOLVER, one open). A small weight against existence near a tetrahedron, none in general.

2026-12-23, [E-261223-08](../experiments/E-261223-08-all-solids-with-eight-faces/CONCLUSION.md): with eight faces there are exactly two solids, in 2 of 2,628 arrangements (UNSAT-SOLVER for the rest). All known larger solids contain one of these two arrangements of eight planes, so the natural place for nine faces is one of them and one more plane ([I-261223-13](../ideas/I-261223-13-seed-of-eight-planes.md)). No weight for or against existence.

2026-12-23, [E-261223-09](../experiments/E-261223-09-nine-faces-from-few-pieces/CONCLUSION.md): no solid is the union of five tetrahedra in 561 of 975 systems (UNSAT-SOLVER), 414 open. The whole question is now one night: [E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/README.md).

2026-12-24, [E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md): **no solid in the complete list** of the 9,276,595 arrangements of nine planes, any genus (UNSAT-SOLVER). Status weakened, not refuted: that needs a proof somebody else can check. The second, independent program gives the same answer ([E-261223-11](../experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)). The lead re-scores the credence.
