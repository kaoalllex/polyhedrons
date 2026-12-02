---
id: I-261202-02
title: Genus-4 all-pairs solids in the known eight-plane arrangements (solid-first at E >= 42)
date: 2026-12-02
status: tried
direction: [DR12]
origin: [E-261113-03, E-261107-01]
---

## Idea

Ask the cell-selection model `code/solid_cpsat.best_solid` for an eight-face all-pairs solid with at least 42 edge
runs (genus >= 4 for a cubic solid) on Roest-Vigh's and Mizhaev's planes and on the four SOLID cells of E-261113-03.

## Why it might help

E-261113-03 asked its 25 531 cells for any all-pairs solid with E >= 30 (genus free): 25 527 INFEASIBLE (genus 4 there
excluded at solver level), four SOLID with Roest-Vigh's map; those four and Mizhaev's arrangement were never asked for
E >= 42. A solid on a fixed arrangement is an exact geometric object, no bridge needed.

## Cheapest test

Arm B of E-261202-01: six arrangements, cap 60 s each; control `target_edges=36` returns each known solid. Kill: all
INFEASIBLE (CP-SAT, no proof: planning only).

Source: `reviews/strategy-review-2026-12-02-claude.md` (proposed diff, arm B), `-final.md` point 9.

## Tried (2026-12-02)

Arm B of E-261202-01: all six arrangements SOLID at >= 36 edge runs (control) and INFEASIBLE at >= 42 (CP-SAT,
no certificate; planning). STATUS 3bq.
