# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `optimization-and-scheduling` **See:** `algorithms-and-data-structures` (computer-science),
  `dispatching-rules`, `human-factors` (human-factors), `overrides-and-slack`,
  `stock-and-material-planning` (manufacturing), `work-methods-and-layout` (manufacturing). **Leads
  to:** `plan-checking`, `rosters-and-replanning`.
- `plan-checking` **First:** `optimization-and-scheduling`: solver statuses, constraints and
  settings being checked. **See:** `simulation`, `test-oracles` (testing).
- `rosters-and-replanning` **First:** `optimization-and-scheduling`: hard and soft rules, weights
  and fatigue limits. **With:** `overrides-and-slack`: re-planning after people change the plan.
  **See:** `human-factors` (human-factors).
- `dispatching-rules` **With:** `simulation`: comparing sequencing rules on a simulated shop.
  **See:** `optimization-and-scheduling`, `overrides-and-slack`, `workplace-and-flow-tools`
  (process-improvement).
- `overrides-and-slack` **With:** `rosters-and-replanning`: re-planning after people change the
  plan. **See:** `dispatching-rules`, `optimization-and-scheduling`, `simulation`,
  `value-stream-mapping` (process-improvement), `work-methods-and-layout` (manufacturing),
  `workplace-and-flow-tools` (process-improvement).
- `simulation` **First:** `probability-and-statistics` (data): random draws, repeats and confidence
  intervals. **With:** `dispatching-rules`: comparing sequencing rules on a simulated shop. **See:**
  `overrides-and-slack`, `plan-checking`, `plant-flow-and-balance` (crushing-and-screening),
  `work-methods-and-layout` (manufacturing).
