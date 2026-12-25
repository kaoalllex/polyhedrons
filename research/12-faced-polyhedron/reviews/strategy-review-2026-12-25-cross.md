# Cross-review of the strategy draft of 2026-12-25 (step 2 of the cycle)

Subject: the [draft](strategy-review-2026-12-25.md) with its [checks](2026-12-25-blocks/README.md), the reports [a](2026-12-25-blocks/reviewer/fresh-a.md) and [b](2026-12-25-blocks/reviewer/fresh-b.md), the [planted errors](2026-12-25-planted-errors/README.md) and the [lemma on rotations](../../../proofs/rotations.md).
**Reviewer: Claude Opus 5.6 in a new session, the model that also wrote the draft.** The cycle wants another model; the owner started this session for the task. So the weight lies on runs and on [a program of its own](2026-12-25-cross-checks/solids_sat.py), not on the opinion.
Everything counted here is NUMERICAL or UNSAT-SOLVER, planning only, unless a label says otherwise.

## Owner digest

1. **The target and "15 before 13" stay. The two nights must not start as planned**: with the settings of the draft they would be nearly blind, and their own control would probably call them invalid.
2. **The blind control for 11 faces was not repeated.** Draft: 3 types in 7 core-minutes. Here: none in 37, and one in 30 with the filters of the search for 15.
3. **Why: the walks are too short.** Every walk starts from the same planes and stops after 40 types. With 2,000 types per walk the same program finds 36 types with 11 faces in 27 core-minutes. For 12 faces the short walks are the better ones, so a night needs both.
4. **The filter `EXC=12` loses almost everything we know**: of 40 random types with 12 faces it lets none through, without it 29 are found. The main search for 15 (12 and 7) and two others used it.
5. **The kill rule has no meaning yet**: there are 402,000 places, "class of places" is not defined, and 10,000 types for every place would cost 31,000 core-hours.
6. **Confirmed by an independent program**: 11 = 8 + 7 - 4, 12 = 8 + 8 - 4 for P1, P2 and the even rule, none for 14; the 40 controls of the nine-face searches, 180 of 180 solutions. The lemma on rotations has no gap that I can find.
7. **New: the part with 8 faces inside 11 is the solid of Röst and Vígh, the first one of the even rule.** So the first candidate for 15 is the *rule* with 12 faces and a beam. A first look (72 core-minutes) found nothing and proves nothing.
8. The pattern "odd = even + 3" is weaker than the draft says: it rests on one case, 11.
9. Week plan: items 1 and 4 change, one small item is new ([below](#proposed-changes-to-the-week-plan)). Items 2, 3 and 5 stay.
10. Next: step 3, the final version. Nothing here changes `STRATEGY.md`, `ROADMAP.md` or `STATUS.md`.

## Major objections, each tested

**M1. The control rate for 11 faces.** `glue.cpp` unchanged, 8 and 7 faces, all 2,304 places:

| Setting | Time | Types with a solid |
|---|---|---|
| as in the draft (`BAL=0`), seeds 1 to 8, 201 to 203, 301 to 303 | 37 core-min | 0 |
| the same with the filters of the search for 15 (`EXC=12 XBLOCKS=2 NOCORE=2`), seeds 201 to 203, 301 to 303 | 30 core-min | 1 |
| only the 32 places where the known solids lie, 88 new starts of 4.5 s | 236,074 types | 39, one in 6,000 |
| the same places, 8 runs of 50 s | 78,884 types | 83, one in 950 |
| `PERWALK=400`, all places, seeds 401 to 403 | 27 core-min | 1 |
| **`PERWALK=2000`, all places, seeds 401 to 403** | 27 core-min | **36**, in every run |

At first I suspected an error in the program, because the rate in the right places depended on how many other places were in the run. It is not one: a program that starts every search from a clean state gives the same hits.
The solids lie deep: a walk begins at the same planes each time, and only the memory of types already seen pushes later walks further. The 36 types come from few visits (13 walks in right places), so the gain is large but its size is not known.
The kill rule "fewer than 10 types with 11 faces per core-hour: run invalid" would have stopped a night with the old settings.

**M2. The same is not true for 12 faces.** Short walks: 7 types in 3.7 core-minutes, two of four runs, which agrees with the draft (10 in 4). `PERWALK=2000`: none in 3.7, but these runs saw only 110 of 4,608 places. So depth is no general cure; it must be mixed.

**M3. `EXC=12`.** The draft says that it is not complete; it does not say how much is lost. `TEST` with 40 types drawn from the 3,350 (seed 5):

| At most so many exceptions | 12 | 16 | 24 | 32 | 40 | no limit |
|---|---|---|---|---|---|---|
| Known types found, of 40 | 0 | 0 | 2 | 11 | 11 | 29 |

The other 11 are not glued in this way at all. The filter passes all 12 types with 11 faces and the rule with 12, the cases from which it was made. This breaks the draft's own rule that a filter is first applied to all known solids.
Price without it, for 15 planes: about five times fewer exact searches per hour over all types, seven times fewer over the rule.

**M4. Budget and kill rule of item 1.** 12 and 7 faces have 402,000 places, 120 for every type with 12 faces. The first run of the draft saw 2 to 3 types in each place that it visited. Two nights on six cores give about 12 million types, 31 for every place: by M1 that is the depth at which even 11 faces are missed.
If only special types with 12 faces carry a beam, an even spread over 3,350 types cannot find it. So: few places, chosen with a reason, and deep. The estimate "10 to 40 core-hours" comes from the control for 12 faces, not from the beam, and should go.

**M5. What the pattern says.** The gluing itself is confirmed with exact signs. But:
* 7 = 4 + 3 has no content: four planes in general position carry a tetrahedron for *every* choice of inner sides (PROVED-1: four independent linear forms take all signs). In the same way "sharing four planes" says nothing about those four planes.
* A solid with 8 faces and three random planes holds a solid with 7 faces over four common planes in 24 of 288 cases (8 %). So 11 = 8 + 7 - 4, one family, is a hint, not strong evidence.
* 5 and 9 are "explained" only by the missing solids with 2 and 6 faces. A third of the types with 12 faces and the solids with 10 and 14 are not built with four common planes. P1 and P2 are also 8 + 7 - 3.
* I-261225-01 says that a solid with 11 faces contains *one* solid with 7. Without asking for the half-turn it contains five; exactly one of them covers all planes together with the 8.

**M6. K1 to K4 are two solids, not four.** K1, K2 and K3 are the same planes and sides with three different half-turns: Röst and Vígh, which is also the even rule with 8 faces. K4 is Mizhaev's solid. The part inside 11 faces is the first one. So "11 = even rule + beam", and the next cases are the rule with 10 and 12 faces and a beam.

**M7. A first look at the rule with 12 faces and a beam.** `solid-12-rule.txt`, all 120 places, 8 runs of 9 minutes, `PERWALK=200`, filters as in the draft: 86 places reach balance, 147,069 types, 14,496 exact searches, no solid. The same settings give *one* type with 11 faces in 167,000 types, so this null means very little. It has to be repeated deep and with a larger `EXC`.

## Smaller points

* **Lemma on rotations** (FD15): I went through (a) to (h) and the table and found no gap. Label unchanged, PROVED-1. The hypothesis H-261223-02 still says "except 13 itself" (line 27); n >= 2k excludes that too.
* **Planted errors**: accepted. My program knows neither the list nor the code of the two searches and gives the 180 solutions of the 40 problems, once every line leaves room for infinity (188 before that). It has not run on the list: 20 s for one entry.
* **Report a**: its 66,702 balanced unions without a hit mean nothing against gluing; by M1 a blind type is a hit once in about 400,000. **Report b**: "mirror symmetry: at most 5 faces" agrees with Lemma M, which also excludes 5.
* **The search "beside it"** in the hand-over (single runs of 50 minutes with the old command) should stop: old settings, no PLAN, and its places are not recorded. It belongs into item 1.
* **Unresolved, not tested**: "about as much again would finish" the threefold scan. One new type in eight sets measures the *share* of what is missing, not the number of rare types. No matter while the scan has low priority.
* **Palomar** (item 5): according to web pages about the registry it accepts proofs written by an AI and only the three standard axioms, as the draft says. It also wants a **named person** as author or maintainer. That is the owner's decision, before any work for the registry. The rules themselves were not read.

## Proposed changes to the week plan

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1a | **Repair the search first.** Depth mixed (`PERWALK` 40 and 2,000), `EXC` at least 32 or none unless the known types of that size pass, places recorded. Then the rule with 12 faces and a beam again, deep | a solid with 11 faces in fewer than 6 of 8 blind runs of 5 minutes with exactly the settings of the night: no night | 1b | 1 session, runs of at most 50 min | Opus high (a plan error costs a night) / Codex gpt-6-astra high |
| 1b | **Night 1 for 15 faces**, PLAN committed: a third of the time each for the rule with 12 faces, for the types with 12 faces that contain the solid of Röst and Vígh with the half-turn K1 or K2, the two that occur in 11, and for an even spread | control as in 1a, in the same night. No 15: record types for each place; the second night only for places with fewer than 2,000 types | `candidate-check`, then 19 faces | 1 night, the second as decided in O2 | night Sonnet medium / Codex gpt-6.1-sol medium |
| 3 | as in the draft, with a sharper question: **write the known beam in the coordinates of the even rule** (bundles 2, 2, 2, 2). Does the same formula work for 2, 2, 4, 4? Best done before night 1 | as in the draft | as in the draft | as in the draft | as in the draft |
| 4 | **Nine faces**: only the three new controls into both runners; the page on rotations is done | as in the draft | none | half a session | Sonnet medium / Codex gpt-6.1-sol medium |
| 6 | **Codex reads the [proof on rotations](../../../proofs/rotations.md)** (owner, 2026-12-25), one page, nothing else, when its weekly limit has been renewed | a gap: FD15 goes back to open | the label line of the page says who read it | 1 short session | Codex gpt-6-astra high |

Items 2 (13 = 10 + 3) and 5 (Lean) as in the draft. For item 2 the lesson of M1 holds too: measure how deep the control lies before giving a price.

## Credences

15 faces 0.60 and 13 faces 0.45: no change. The pattern is weaker (M5), but the searches without a hit weigh less as well (M1, M3). One formula for all odd n from 11 on, 0.30: no change; M6 makes the question sharper. Found by the end of January: 0.30 to **0.25**, because no price is known any more.

## How to repeat

`solids_sat.py` needs the research requirements; run it in [its folder](2026-12-25-cross-checks/). The runs of `glue.cpp` use the commands of the [blocks page](2026-12-25-blocks/README.md#files) with the settings named above; the places of M1 come from `TEST` and `PLACES` with `solids-11.txt`.

    python3 solids_sat.py inside ../../witnesses/s1_11_genus8.json 7,8
    python3 solids_sat.py kinds
    python3 solids_sat.py chance 1 40
    python3 solids_sat.py controls 0 8

Compute of this review: about five core-hours, every run at most nine minutes. For about two minutes 13 processes ran at once, more than the owner's limit of eight.
