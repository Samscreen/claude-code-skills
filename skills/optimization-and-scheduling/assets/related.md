# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `optimization-and-scheduling` **See:** `dispatching-rules`, `overrides-and-slack`; computer-science: `algorithms-and-data-structures`; human-factors: `human-factors`; manufacturing: `stock-and-material-planning`, `work-methods-and-layout`. **Leads to:** `plan-checking`, `rosters-and-replanning`.
- `plan-checking` **First:** `optimization-and-scheduling`: solver statuses, constraints and settings being checked. **See:** `simulation`; testing: `test-oracles`.
- `rosters-and-replanning` **First:** `optimization-and-scheduling`: hard and soft rules, weights and fatigue limits. **With:** `overrides-and-slack`: re-planning after people change the plan. **See:** human-factors: `human-factors`.
- `dispatching-rules` **With:** `simulation`: comparing sequencing rules on a simulated shop. **See:** `optimization-and-scheduling`, `overrides-and-slack`; process-improvement: `workplace-and-flow-tools`.
- `overrides-and-slack` **With:** `rosters-and-replanning`: re-planning after people change the plan. **See:** `dispatching-rules`, `optimization-and-scheduling`, `simulation`; process-improvement: `value-stream-mapping`, `workplace-and-flow-tools`; manufacturing: `work-methods-and-layout`.
- `simulation` **First:** `probability-and-statistics` (data): random draws, repeats and confidence intervals. **With:** `dispatching-rules`: comparing sequencing rules on a simulated shop. **See:** `overrides-and-slack`, `plan-checking`; crushing-and-screening: `plant-flow-and-balance`; manufacturing: `work-methods-and-layout`.
