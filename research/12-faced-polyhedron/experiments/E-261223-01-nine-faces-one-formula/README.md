---
id: E-261223-01
title: Nine pairwise adjacent faces with a symmetry - planes and cells in one formula, every genus, with checked proofs
date: 2026-12-23
status: done
origin: [I-261223-03, E-261119-02, E-261116-09, E-261222-04]
tests: [H-261223-01, H-261123-01]
produces: [FD14, I-261223-04, I-261223-05]
preregistered: true
concluded: 2026-12-23
verdict: no solid with nine pairwise adjacent faces has a symmetry; both formulas CERTIFIED, written argument PROVED-1
---

> Scores T D F G R: 2 2 2 2 2 | budget: one session, at most 50 min wall on at most 8 cores.

## Goal

Decide whether a solid with nine pairwise adjacent faces (SPEC S1) can have a symmetry, for all genera at once. The earlier census (E-261119-02) went map by map and stopped at genus 4.
Here one SAT formula has the types of the plane arrangement and the solid cells as unknowns (I-261223-03); [SOUNDNESS](SOUNDNESS.md) says why it loses no solid.

## Result

**No solid with nine pairwise adjacent faces has a symmetry other than the identity, at any genus** ([CONCLUSION](CONCLUSION.md)). Both formulas are unsatisfiable, with LRAT proofs accepted by the verified checker `cake_lpr` ([logs](results/run2)).
The argument that the formulas and Lemma M cover every solid is PROVED-1 ([SOUNDNESS](SOUNDNESS.md)); a second AI system wrote its own program with the same answers and refereed the text ([REVIEW](REVIEW.md)); no human has read it. Nine faces without symmetry stay open.

## Files

* [onesat.cpp](onesat.cpp): the formula and the search; [build.sh](build.sh). [certify.sh](certify.sh): the pre-registered run (formula, proof, check, hashes).
* [evaluate.py](evaluate.py): the formula on real solids. [realize.py](realize.py): integer planes for a solution. [forced.py](forced.py): general position. `pilot/`: the exploratory programs of the night before the plan.
* [second-program](second-program/report.md) and [referee](referee/report.md): the work of the second AI system. [explore](explore/README.md): other symmetries, one plane becomes three, the price of nine faces without symmetry.

## Next

The first run used the checker `lrat-check`, which is unsound; only `results/run2` counts ([amendment 1](PLAN.md#amendments)). Follow-up ideas: [I-261223-04](../../ideas/I-261223-04-one-plane-becomes-three.md), [I-261223-05](../../ideas/I-261223-05-infinity-next-to-the-hull.md).
