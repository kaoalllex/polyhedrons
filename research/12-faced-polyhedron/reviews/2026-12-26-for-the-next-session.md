# For the next session: what was found on 2026-12-26, what may be wrong, what to do next

Written at the owner's word for a session with the highest effort. Its job (week plan, items 6 to 10): **judge the ideas, look for errors, correct the order**, then go on. Nothing here is approved as a plan; the order is my proposal. **No solid with 15 or 13 faces exists yet.**

## Found today

| What | Result | Label | Where |
|---|---|---|---|
| Four sheets in the thin plates | nothing at 13 and 15, controls valid | NUMERICAL | [E-261226-01](../experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md) |
| Missing pairs as temperature | 17 solids with 11 faces from random planes in 5 core-hours | solids EXACT | [E-261226-02](../experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md) |
| The same from glued solids | 11 faces five times faster; with 15 planes the best of 171 walks stop at 4 missing pair orbits | NUMERICAL | [E-261226-03](../experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md) |
| **Hub** | recipe from 7 to 11 faces, 158 solids from 3,600 plane sets; found by a fresh session | solids EXACT | [page](2026-12-26-fresh-look-15/README.md) |
| **The hub taken apart** | exact limit: points and their mirror images; the 12 types with 11 faces are 3 x 2 x 2; 8 more sign patterns without known planes | NUMERICAL | [page](2026-12-26-hub/README.md) |
| Lean | the solids with 10 and 11 faces proved | see page | [page](../lean/README.md) |

Core-minutes for one solid with 11 faces: annealing of 2026-12-22 about 111, temperature from random planes 18, from glued solids 3.5, gluing search 2, descent inside the hub about 1 (2 hits only), hub recipe 0.03 (its ranges were read from known solids, so it is no blind search).

## Where I may be wrong (please attack these first)

1. **Eight sign patterns.** "No planes" rests on searches that stop at two wrong signs. Either a proof or planes; planes would be new types with 11 faces. My first idea for a proof failed, and its script was not kept.
2. **`hubwalk.cpp` with 15 planes** stopped twice with `cells ...`: a set of signs was no arrangement. Suspects: the assumed order of the small numbers (t against e squared), the table of orders taken from random samples, rounding near a tie. The other limit programs share this table.
3. **Names of types** come from a 64-bit fingerprint that is not proved to separate types. Exact normal forms exist (`key` in `2026-12-26-fresh-look-15/hub.py`). Repeat the counts 12, 20 and 102 of the hub page with them. A quick float comparison misled me once today.
4. **One hub for all.** The frame fits the 12 known types. It may be a property of this one shape, not of solids with many faces. Nothing was tested at 8, 10, 12 or 16 faces.
5. **Lower cells set empty** (at most (n - 3)/2 planes on the inner side) in E-261226-03: true for the 30 known solids with 11 faces, an extrapolation at 15.
6. **Coarse temperature at 15**: 57 % of the searches hit the limit of 300 nodes and counted as too warm. "Stops at 4" may be the limit and not the landscape.
7. **E-261226-03 ended between its registered outcomes** (4, where 1 to 3 or 5 and more were foreseen). "No night" is my reading.
8. **The gate of E-261226-02** was passed with 17 for 15; the true rate may lie on either side.
9. **n = 3 (mod 4)** for a half-turn needs that every swapped pair has an odd number of common edges. It is no argument against 13 in general.
10. **7 + 7 - 3** was called weak after a rough estimate of chance (pairs taken as independent).

## Ideas, in the order I would try them

1. **Limits of 8 and 12 faces, then 10 and 16** ([I-261226-03](../ideas/I-261226-03-hub.md)). Are they hubs, how many points and copies? The even rule is a limit at a tetrahedron, whose corners may be hubs. One picture for 7, 8, 11 and 12 would say what to add for 15. Seconds of compute. *Stop*: 8 and 12 have no hub of this kind.
2. **The outer part as a complete list.** Without the copy the limit for 11 faces has nine planes, five of them through one point. List its solids and all places for the copy; the known types must come out.
3. **15 as hub**: from all 12 types, one point and one copy more, both at once; two scales; two hubs. Only after the fault in point 2 above. The fresh session tried one more step on finished solids: nothing in 11,361 plane sets.
4. **15 = 11 + 8 - 4** ([I-261225-01](../ideas/I-261225-01-growth-by-four.md)). The step by four is seen three times (7 to 11, 8 to 12, 12 to 16), the step by three once (8 to 11), and the nights test the step by three. The only run (45 min) had the old start and `EXC=12`, so it says nothing. `glue.cpp` can do it; 12 types instead of 494. Measure the price first.
5. **A finer temperature** ([I-261226-02](../ideas/I-261226-02-missing-pairs-as-temperature.md)): count faces in two pieces too; more nodes near the bottom. Most walks with 11 faces stop at two missing orbits.
6. **Let programs evolve a rule** ([I-261029-06](../ideas/I-261029-06-llm-guided-plane-generator-search.md), the owner's idea): a language model changes a short function that makes n planes from n; score: temperature at n = 7, 8, 10, 11, 12. Control: it finds the even rule again. No model of our own: there are too few examples to learn from.
7. **Why not 5, 9, 13?** ([I-261222-03](../ideas/I-261222-03-second-parity-invariant.md)). The parity of the number of reflex edges decides nothing (tested today).

## Questions of the owner

* **Site of fransys-code**: [table](https://totocaedres.fransys.io/en/totocaedres) and [recent publications](https://totocaedres.fransys.io/en). The owner read there that there is none for 11 faces. Read both (not done on purpose): what exactly is said about 11, is it "not found" or "impossible"; what was searched and does it cover our solid; anything useful for 13 and 15, new methods or data. Text there is CLAIMED until checked. Whether to write to the author is the owner's decision.
  Ours: 11 faces, genus 8, V 50, E 75, found on 2026-12-22 ([witness](../witnesses/README.md)), two exact checks and Lean.
* **A paper?** My view: yes, about the even rule with 11 faces as a second result, not about 11 alone. Before it: the rule in Lean or a human reader; arXiv holds the author responsible for every line. Possible journals: Discrete & Computational Geometry, Experimental Mathematics, The Art of Discrete and Applied Mathematics, Geombinatorics; their rules on AI were not read. No decision yet.
