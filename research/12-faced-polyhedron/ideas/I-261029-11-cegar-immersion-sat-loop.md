---
id: I-261029-11
title: CEGAR loop on the immersion SAT
date: 2026-10-29
status: parked
direction: [DR8]
origin: []
---

## Idea
Abstract immersion SAT solution, check exact realizability/embedding, add a refinement clause, repeat with incremental CaDiCaL.

## Why it might help
Turns TIMEOUTs into a learning loop.

## Cheapest test
Start from the simple-only SAT model of type 0 (527 s).

## Source
ideas/cross-field-ideas.md Y5

2026-12-25: parked: it serves an older target (the strict problem with 12 faces, or a fixed genus); not tried, not refuted ([strategy review](../reviews/strategy-review-2026-12-25.md)).
