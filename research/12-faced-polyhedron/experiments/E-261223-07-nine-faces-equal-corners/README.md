---
id: E-261223-07
title: Nine faces in the pillar form with the same order at two corners
date: 2026-12-23
status: killed
concluded: 2026-12-24
verdict: "killed before its night: E-261223-10 covers the class and found no solid; stage 1 passed its controls and left the nine-face words open"
origin: [I-261223-10, E-261223-06]
tests: [H-261123-01, H-261223-03]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | budget: see the PLAN.

> **Killed** 2026-12-24 before its night, which would only repeat a part of E-261223-10 ([CONCLUSION](CONCLUSION.md)).

## Goal

Every solid can be seen from a corner of its convex hull as a triangular pillar with n - 3 roofs ([idea](../../ideas/I-261223-10-pillar-form.md)). All known solids with 7, 8, 10 and 11 faces have such a corner from which two edges of the pillar meet the roofs in the same order. Is there a solid with nine faces of this kind? Pre-registered in [PLAN](PLAN.md).

## Files

* [equal.py](equal.py) makes one formula per unit of [units.json](units.json). Runner, records, planes and both exact checks are `link.py` of [E-261223-06](../E-261223-06-nine-between-eight-and-ten/).
* [sides.patch](sides.patch) is the patch of E-261223-06 with one more line: the monotone rule.
* [reviewer/](reviewer/report.md): the prompt and the report of the independent reading of the pillar form (Codex).

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-07 start 8      # then status, stop
