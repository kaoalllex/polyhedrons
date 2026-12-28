---
id: I-261029-06
title: LLM-guided search for plane-set generators (FunSearch style)
date: 2026-10-29
status: parked
origin: [owner]
---

## Idea
Agents write programs that generate plane sets, scored by Gauss filter, period defect and violations (FunSearch / AlphaEvolve). Later small-budget variant: evolve the search code itself, with the exact verifier as the only judge.

## Why it might help
Search for generators, not objects; a benchmark exists (ladder n = 7, genus 3 -> 4); reward hacking happened three times, so only the exact verifier may judge.

## Cheapest test
20 generators x 1 min.

## Source
ideas/cross-field-ideas.md X6; ideas/search-algorithms.md item 11 and 'Evaluation' #4 (medium-low, later, small budget)

2026-12-25: parked: it serves an older target (the strict problem with 12 faces, or a fixed genus); not tried, not refuted ([strategy review](../reviews/strategy-review-2026-12-25.md)).

2026-12-26, open again (asked by the owner): what was missing is there now, a score that tells nearly good from bad ([missing pairs as temperature](I-261226-02-missing-pairs-as-temperature.md)). Evolve a short function that makes n planes from n, score at n = 7, 8, 10, 11, 12, exam at 15. Control: it finds the even rule again.

2026-12-28: parked: the even rule is proved, and reading the codes gave at once what a mutation of codes did not ([strategy review](../reviews/strategy-review-2026-12-28.md)).
