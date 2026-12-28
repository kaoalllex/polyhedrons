---
id: I-261227-06
title: Water on a torn face - look for the cheapest bridge between its pieces, and drop the half-turn for the repair
date: 2026-12-27
status: parked
origin: [owner, I-261227-04]
---

**One line**: pour water on the plane of a face in two pieces; where it runs from one piece to the other, a bridge can be built. Count what the bridge costs, and use this as a quick repair of many torn solids, not of one.

**What is different**: the walk through sign tables, `around.cpp` and `onplanes.cpp` keep the half-turn, so they mend both torn faces in the same way at once. Here the solid may lose the symmetry; the planes keep it.

**Seen** on the [solid with 15 planes and all 105 pairs](../witnesses/README.md#15-planes-with-two-faces-in-two-pieces-provenance-and-scope) (planes counted from 1; its torn planes are 5 and 6):

* The water does run through: between the pieces of plane 5 there is a gap of air and no wall ([picture](../reviews/2026-12-27-water/gap-and-bridge.svg)).
* A bridge needs 6 changed cells, not fewer (UNSAT-SOLVER for 5). The [cheapest one found](../reviews/2026-12-27-water/joined-101-of-105.json) makes plane 5 whole and loses four pairs: 5-15, 9-15, 11-15 and 1-11. EXACT by `check_pieces.py`: 101 of 105 pairs, genus 16, plane 6 still torn. Not a solution.
* The reason: the rim of the gap is the only edge that planes 5 and 15 share, and the bridge covers it.
* With at most 12 changed cells there is no solid with plane 5 whole and three or fewer missing pairs, even if plane 6 stays torn (UNSAT-SOLVER, 8 s). From 14 cells on the tries ran out of time after half a minute: not decided.

**Program**: [`bridge.py`](../reviews/2026-12-27-water/bridge.py), all solids within a number of cells of a given one, no symmetry. Controls: it accepts the torn solid itself, and from the bare planes of a solid with 11 faces it finds a full solid in 13 s.

**Cheapest test, do this first**: torn sign tables with 11 faces from the walk, where full solids exist. Give each its planes ([`signs-to-planes.py`](../reviews/2026-12-27-day/blind/signs-to-planes.py)) and ask `bridge.py` for a full solid within 12 cells. **What would kill it**: no repair among some dozens of them. **If it passes**: the same for the torn tables with 15 faces.

**Expectation**: low. The symmetric searches around three torn tables with 11 faces found no full solid. Not worth a run: all solids on these 15 planes without symmetry; it will hardly end, and a "no" holds for these planes only.

**A by-product**: the price of the cheapest bridge is a number finer than the count of missing pairs. [Warmer or colder](I-261226-02-missing-pairs-as-temperature.md) asks for such a number. Two cheap stand-ins, the resistance and the number of cells on the way, foresee nothing ([test](I-261227-07-electric-current.md)).

2026-12-28: parked: low expectation by its own page ([strategy review](../reviews/strategy-review-2026-12-28.md)).
