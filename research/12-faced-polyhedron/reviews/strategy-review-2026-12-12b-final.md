# Decision after the paired pilot

The owner directly approved the bounded sweep proposed in the [Codex review](strategy-review-2026-12-12b.md)
at 32651b37 after [E-261212-02](../experiments/E-261212-02-paired-orientations/CONCLUSION.md) at 64ef5279.
No separate Claude cross-review or independent human mathematical review took place.
The approval covers this week plan. The laptop computation requires its own one-line permission.

## Decisions

| Point | Decision and basis |
|---|---|
| Target | Retain [S1 at twelve faces and genus ≤10](../STRATEGY.md#1-targets) and all exact checks. Keep the forecasts unchanged. |
| Previous trials | Park all twelve completed representatives for planning only, UNSAT-SOLVER. Keep their artifacts intact. |
| Cut library | Park this version. The [archive check](strategy-review-2026-12-12b-checks/archive.log) confirms the miss on the registered cost rule despite fewer cut rounds. |
| Coverage | Use [the inventory](strategy-review-2026-12-12b-checks/inventory.log), PROVED-1. Compare both complete partitions before target work. Leave all chamber variables free. |
| Controls | Retain discovery, planted, negative and timeout checks. [Sign transport](strategy-review-2026-12-12b-checks/row_signs.log) tests bit handling. A genuinely non-invariant positive remains unavailable. |
| Budget | One bounded baseline pass on the remaining orbits, with a reserve for later cases and local timeout recovery. Report all unresolved IDs. |
| Stop | A verified hit goes to the lead for a predeclared transfer. A complete solver-level miss returns reserve A for a decision. No retries, plane changes or automatic continuation. |

## Handover

Use [E-261212-03](../experiments/E-261212-03-orbit-sweep/) and the [week plan](../ROADMAP-archive.md#week-plan-for-the-orbit-sweep-2026-12-12)
on `lab/2026-12-12`. Register the full runner and plan on the laptop before controls.
