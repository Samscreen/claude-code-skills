# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `improvement-programs` **With:** `six-sigma-and-variation`: running a problem-solving project and
  proving its gain; `value-stream-mapping`: finding which problem to work on first;
  `workplace-and-flow-tools`: 5S, changeover and kanban inside a wider program. **See:**
  `shop-quality` (manufacturing), `uptime-and-downtime`, `work-instructions` (manufacturing),
  `work-methods-and-layout` (manufacturing).
- `value-stream-mapping` **First:** `work-methods-and-layout` (manufacturing): takt, Little's law
  and the bottleneck. **With:** `improvement-programs`: finding which problem to work on first;
  `time-study`: timing each step on the map; `workplace-and-flow-tools`: which fix suits each wait
  on the map. **See:** `overrides-and-slack` (optimization-and-scheduling), `studying-work`
  (human-factors), `uptime-and-downtime`, `work-instructions` (manufacturing).
- `workplace-and-flow-tools` **First:** `work-methods-and-layout` (manufacturing): takt, Little's
  law and line balance. **With:** `improvement-programs`: 5S, changeover and kanban inside a wider
  program; `value-stream-mapping`: which fix suits each wait on the map. **See:**
  `dispatching-rules` (optimization-and-scheduling), `machine-safety` (manufacturing),
  `machine-upkeep` (manufacturing), `overrides-and-slack` (optimization-and-scheduling),
  `stock-and-material-planning` (manufacturing), `uptime-and-downtime`, `work-instructions`
  (manufacturing).
- `six-sigma-and-variation` **First:** `probability-and-statistics` (data): standard deviation and
  the normal curve. **With:** `improvement-programs`: running a problem-solving project and proving
  its gain; `shop-quality` (manufacturing): gauge studies, capability and charts on real parts.
  **See:** `designing-experiments` (research-and-decisions), `reliability-and-risk`
  (mechanical-and-electrical-engineering), `small-data-statistics` (data), `work-instructions`
  (manufacturing).
- `time-study` **With:** `quoting-and-selling` (manufacturing): labor hours a price is built on;
  `uptime-and-downtime`: the ideal cycle time that OEE rests on; `value-stream-mapping`: timing each
  step on the map; `work-methods-and-layout` (manufacturing): a standard time from timings, rating
  and allowances. **See:** `engineering-calculations` (mechanical-and-electrical-engineering),
  `human-factors` (human-factors), `probability-and-statistics` (data), `small-data-statistics`
  (data), `studying-work` (human-factors), `work-instructions` (manufacturing).
- `uptime-and-downtime` **With:** `machine-data` (operations): turning run and stop signals into
  honest uptime; `time-study`: the ideal cycle time that OEE rests on. **See:**
  `engineering-economics` (research-and-decisions), `improvement-programs`, `machine-safety`
  (manufacturing), `machine-upkeep` (manufacturing), `reliability-and-risk`
  (mechanical-and-electrical-engineering), `value-stream-mapping`, `work-instructions`
  (manufacturing), `work-methods-and-layout` (manufacturing), `workplace-and-flow-tools`.
