---
id: I-261029-62
title: Face-local types with a prescribed reflex count
date: 2026-10-29
status: parked
direction: [DR11]
origin: []
---

## Idea

Per face, list the line arrangements whose polygon has the reflex count forced by the face-winding identity and the edge-orientation pattern fixed by the normal cell.

## Why it might help

Prunes the per-face join over the 13 contractions.

## Cheapest test

Enumeration per face.

## Source

reviews/fresh-eyes-review.md section 3 #9.

2026-12-25: parked: it serves an older target (the strict problem with 12 faces, or a fixed genus); not tried, not refuted ([strategy review](../reviews/strategy-review-2026-12-25.md)).
