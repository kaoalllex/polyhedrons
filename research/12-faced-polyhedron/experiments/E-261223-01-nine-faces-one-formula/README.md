---
id: E-261223-01
title: Nine pairwise adjacent faces with a symmetry - planes and cells in one formula, every genus, with checked proofs
date: 2026-12-23
status: running
origin: [I-261223-03, E-261119-02, E-261116-09, E-261222-04]
tests: [H-261223-01, H-261123-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2 | budget: one session, at most 50 min wall on at most 8 cores.

## Goal

Decide whether a solid with nine pairwise adjacent faces (SPEC S1) can have a symmetry, for all genera at once. The earlier census (E-261119-02) went map by map and stopped at genus 4.
Here one SAT formula has the types of the plane arrangement and the solid cells as unknowns (I-261223-03); [SOUNDNESS](SOUNDNESS.md) says why it loses no solid.

## Files

* [onesat.cpp](onesat.cpp): the formula and the search; [build.sh](build.sh). [certify.sh](certify.sh): the pre-registered run (formula, proof, check, hashes).
* [evaluate.py](evaluate.py): the formula on real solids. [realize.py](realize.py): integer planes for a solution. [forced.py](forced.py): general position. `pilot/`: the exploratory programs of the night before the plan.

## Next

See [PLAN](PLAN.md).
