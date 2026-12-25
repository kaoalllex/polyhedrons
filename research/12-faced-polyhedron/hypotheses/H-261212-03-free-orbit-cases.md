---
id: H-261212-03
title: One of the four selected non-invariant inward orientations admits a genus at most ten solid
date: 2026-12-12
status: weakened
origin: [I-261212-03]
---

CONJECTURE. At least one of the four arrangement and mask pairs selected in
[E-261212-02](../experiments/E-261212-02-paired-orientations/) admits an embedded cubic
S1 solid with F=12, all 66 pairs and V≤60. The rival is absence on those four inputs.
The two solvers per input test the same geometric case.

Only an exactly verified hit under [STRATEGY §1](../STRATEGY.md#1-targets) supports this.
UNSAT-SOLVER parks a completed formula for planning only. A timeout is UNKNOWN.
The eight invariant cases belong to H-261212-01. No other orbit is covered.

**2026-12-12**, [E-261212-02](../experiments/E-261212-02-paired-orientations/CONCLUSION.md): all four cases UNSAT-SOLVER with passing controls. No checked
proof, so the hypothesis stays open and the slice is parked.

2026-12-25: weakened: no solid on the orientations of P1 and P2 decided so far: 231 of 236 UNSAT-SOLVER, five open (STATUS 3bu) ([strategy review](../reviews/strategy-review-2026-12-25.md)).
