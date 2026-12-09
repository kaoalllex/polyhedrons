# Strategy review, 9 December 2026 | Final proposal for owner approval

Fund one bounded test of genus reduction on four known solids. Registration comes first. The whole-arrangement solver search stays parked.

## Decisions on the cross-review

[D](strategy-review-2026-12-09.md) denotes the draft, [C](strategy-review-2026-12-09-claude.md) the cross-review at 8f866e2e. Log and script names refer to the local strategy-review-2026-12-09-checks/ directory. [README](https://github.com/fransys-code/face-neighborly-polyhedra/blob/6f45447a02a507fc4e6eed9f16e15f21877fcb28/README.md) is pinned. CLAIMED marks reported inputs pending formal replay, NUMERICAL marks timing observations. Decisions and forecasts are planning judgments.

| Point | Decision | Evidence and consequence |
|---|---|---|
| 1. Value | accept | PROVED-1 (D:67), cubic F=12 gives E=30+6g≥66. CLAIMED (C:14–15, D:30), P1/P2 witness g=11 and the cited scan found no example at g≤10. A hit improves that bound even in a known arrangement. |
| 1. Repeatability | accept | PROVED-1 (D:69), inclusion-exclusion predicts the change. Sustained work requires a successful prediction on a second solid chosen before testing (D:107). |
| 2. Six cases | accept | PROVED-1 argument (C:22–24). Step-3 Fraction replay of walls.py:104–139 on the two hash-matched inputs gave 24 moves and three four-element orbits per parent, eight canonical classes and minimum-labelling counts 4,1,1,1 for each parent and its neighbours. |
| 3. Published overlap | unresolved | CLAIMED (README:38–42,85,90). The described search ties cells. The six asymmetric neighbours cannot be D2 types. Membership of the parents, the definition of “nearby” and free-cell coverage for the 175 exclusions need the inventory or author. |
| 4. Remove the 90 s discovery gate | accept | NUMERICAL (C:47–50). Both free one-worker E=96 runs returned UNKNOWN at 240 s. Eight workers at 120 s were tested on P1 alone (free8_P1.log:1). A timeout on a 60 s neighbour is a forecast. |
| 4. Model and line orders | accept | PROVED-1 (D:67), ten endpoints allow five runs. CLAIMED implementation audit (C:35–38), the old wrapper enforces ≥E and three runs. Use exact pilot.arrangement and plant at E=96 directly in best_solid. |
| 5. Planted and tied controls | accept | CLAIMED (C:46,52–53), the two planted solids pass at four and five runs and fail at three. D2 ties recovered both types on both parents. The eight local variants per parent remain candidates pending formal checks. |
| 5. Inside-cell nesting | accept | CLAIMED review computation (orbits5.py:29,58,89, orb5_P1.log:1, orb5_P2.log:1). Removing eight inside cells on P1 takes 82 to 74. Adding eight on P2 takes 70 to 78. P2-type lies inside P1-type in both. |
| 5. Explanation of README line 40 | unresolved | CLAIMED (README:40,82). Complementing among the 165 bounded cells reverses inclusion (83 versus 91 and 87 versus 95). Whether the author used that convention requires clarification. |
| 6. Replace six CP-SAT units with patch enumeration | accept | NUMERICAL (C:53–56), 2,989 patches on the published P1 seed, 0.009–0.015 s per sampled patch. Four seeds at that rate project to about 0.05 core-h. The 4+4 neutral moves per arrangement supply a measured control. |
| 6. Cutoff and genus accounting | accept | PROVED-1 (D:67,69), E≤90 includes every cubic genus 6–10. For a multi-cell patch use χ(C) in the attachment formula below. Facet connectivity alone does not establish χ(C)=1. |
| 7. Scope of a miss | accept | PROVED-1 (price.py:24–38), extending singletons by one adjacent same-side cell generates all connected pure changes through the chosen size by spanning-tree order. Other arrangements, mixed changes and larger patches remain open. |
| 8. Whole-arrangement re-entry | accept | NUMERICAL (C:47–52,67), require unhinted free-cell E=96 recovery on a parent within the proposed unit cap (about 60 s, ≤8 cores). Try that parent first if its free-cell scope is open. Alternative engines remain unpriced. |
| 8. Automatic switch to patches on neighbours | reject | CLAIMED (C:64–65), all four starting selections belong to the parent arrangements. Confirmed free-cell exclusions on both parents would retire their target search. Neighbour patches first need a transferred, verified seed and a priced control. |
| 9. Audit scope | accept | NUMERICAL (C:10), reported review cost about 0.8 core-h. CLAIMED (C:53–54), 1,041 D2 orbit unions gave two E=96 hits. The 30 timing outcomes were unrecorded. No E≤90 solver unit or exhaustive radius-four test was run. |
| Scores and credences | accept | NUMERICAL basis (C:54–56,73–74), wall search T/D/F/G/R=1/1/0/1/2 (T+D=2), patches 2/2/2/1/2 (T+D=4), both J=2. D:99–102 supplies the prior judgments. |

## Week plan for ROADMAP

| Priority | Test and decision | Budget and lab |
|---|---|---|
| 1. Register the external controls | Credit fransys-code under CC BY 4.0, pin the commit and both byte hashes (D:20–27), convert once and register both all-pairs PASS records (64,96,12,−20) in verify_all. Reuse unchanged lower-rung checks. Record P1/P2 planted acceptance at four runs and rejection at three, and inside-cell nesting with the README question open. A failed control stops item 2. | One prep session. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. |
| 2. Test one connected patch | On each parent use exact pilot.arrangement, classify inside cells by rational ray parity and recover the partner by the D2-invariant ±8-cell scan. From each of the four seeds enumerate every distinct facet-connected set of 1–4 bounded cells wholly added or wholly removed. Gate on all four removals and four additions per arrangement yielding embedded all-pairs genus 11 with Δg=0. On the eight-face genus-three controls require zero all-pairs genus-two hits (Mizhaev Theorem 1, CLAIMED). | One committed PLAN for both stages after approval of the row. Owner job permission, laptop, 8 shards, ≤8 cores, ≤10 min wall and ≤0.25 core-h total. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. Candidate review by Opus 5.5 high / Codex gpt-6-astra high. |

For a valid addition C to S, predict Δg=χ(S∩C)−χ(C) by inclusion-exclusion and χ(∂S)=2χ(S). For a removal use the negative of the reverse addition, with the retained solid in the intersection. Record both Euler terms, the prediction and the independent boundary recount for every valid patch (PROVED-1, D:69).

A hit needs candidate-check, verify_candidate.py FILE --all-pairs PASS, F=12, all 66 multiplicities, cubic counts and E≤90. At g=6 also require --target S0 PASS for a strict result. Process one parent at a time across shards. On a first-parent hit, freeze the patch type and prediction before testing the other parent. A last-parent hit needs a fresh second case before claiming transfer.

A failed control stops the run. A cap, missing shard or unexpected checker error leaves coverage unresolved. A complete controlled miss parks this four-seed pure-patch search and resumes the pause. Record per-seed, sign and size totals before making a family-scope statement. Eight-plane deletions remain in reserve, free-C2 (8,4), S0 and O5 remain parked (D:55–57).

## Proposed STRATEGY and credence changes

- Focus (§1): move from the completed (8,4) slices to one S1 genus-reduction test at F=12, g≤10. A second successful prediction is the threshold for sustained work. Keep the existing (8,4) stopping decision (D:18,107).
- Evidence: on registration record the external genus-11 witnesses, multiplicities through four and unequal face sizes. Retire the equivelarity premise and the relaxed twelve-face existence forecast of 0.40. Record the 175-type claim at its published scope (D:24–25,99–102).
- Credences (planning judgments, D:102): (8,4) 0.35, nine faces 0.28, S0 0.20/0.55/0.25, S5 (8,2) and (9,3) each 0.01/0.99/0, (10,4) 0.10/0.50/0.40, S6 (10,3) 0.25. Leave (12,10) unquantified.
