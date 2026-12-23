# E-261223-08: all solids with eight pairwise adjacent faces

Pre-registration, written before the list for eight faces was run. Seen before it (exploratory): the numbers of arrangements 1, 1, 11, 2628; seven faces: exactly one of the 11 arrangements has a solid, and only one; the arrangements of two known solids with eight faces give one solid each; 15 of the 2,628 arrangements, all empty, about 2.6 s each.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 1 R 2, J 1, exploit.
* **Question**: which solids with eight pairwise adjacent faces exist, for every genus?
* **Hypotheses moved**: H-261123-01 only through the method and its price.
* **H1 / H0**: there is a solid with another face map than the two known ones / there are only the two known maps, 24 vertices, genus 3.
* **Method, soundness**: [README](README.md).
* **Units**: 1 chunk with the 11 arrangements of seven planes, 219 chunks with the 2,628 arrangements of eight planes; chunk c goes to process c mod SHARDS. No time limit for a formula.
* **Controls**: positive: the numbers of arrangements; seven faces give the Szilassi map (14 vertices) in one arrangement; both known maps with eight faces occur; for every solution an independent routine finds the plane at infinity again. Negative: every kind of solution goes through integer planes and both exact checks.
* **Outcomes**: *only the two known maps*: the list is complete for all genera, UNSAT-SOLVER for the empty arrangements; proofs with a checker are then a small extra step (about 2,628 formulas of 3 s) for a claim in a note. *Another map*: planes, both exact checks, `candidate-check`. *A control fails*: no statement, find the error.
* **Follow-up tree**: complete: price of proofs; the same method for nine faces has 9,276,595 arrangements and about 10 times the time for each, far too much without a new idea; use the list as a control for the pillar form.
* **Predictions**: P1 all controls pass (0.9). P2 only the two known maps (0.85). P3 the number of arrangements with a solid is below 20 (0.6).
* **Power**: complete for the class S1 with eight faces if the soundness argument and the program are right. **Proofs**: none in this run. **Scenario move**: none for S0.
* **Budget**: 3 core-hours, at most 50 min wall on 5 or 6 cores in a session. **Stop rule**: all chunks done.

## Amendments
