---
id: I-261202-01
title: Complete symmetric map slices at (8, 4) by vertex-triple orbits and invariant matchings (C4, free Klein four)
date: 2026-12-02
status: tried
direction: [DR12]
origin: [I-261030-07, I-261030-18, L:mizhaev2026b]
---

## Idea

Fix a group G of order 4 acting freely on the eight faces (C4 = <(0123)(4567)>, or the free Klein four group). In an
admissible cubic map the vertices are distinct face triples and each face pair's edges are a perfect matching of its
triples (Mizhaev's parametrization). A map with an automorphism inducing G on faces is a union of G-orbits of triples
(14 orbits of size 4; 7 at genus 4) with matchings invariant under each pair's stabilizer, single-cycle face walks
and a coherent orientation (completeness PROVED-1, cross-review 2026-12-02). Then the plain formula per class.

## Why it might help

At genus 3 the C4 family holds both realizable maps (38 classes), the Klein-four family Roest-Vigh's (25); at genus 4
the families are 112 and 201 classes, priced at about 0.2 s per plain formula (cross-review checks K3-K5, session
checks). The full (8, 4) census is out of reach.

## Cheapest test

E-261202-01 (week item 1): genus-3 equality with the E-261123-01 census filter, then all 313 genus-4 formulas. Kill:
every class UNSAT-SOLVER (park, no automatic move to the free-C2 family).

Source: `reviews/strategy-review-2026-12-02.md` (Codex draft, C4), `-claude.md` (Klein four, checks), `-final.md`.

2026-12-25: tried: E-261202-01; and there is no solid with eight faces at genus 4 (E-261223-08) ([strategy review](../reviews/strategy-review-2026-12-25.md)).
