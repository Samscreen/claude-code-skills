# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `improvement-programs` **With:** `six-sigma-and-variation`: running a problem-solving project and proving its gain; `value-stream-mapping`: finding which problem to work on first; `workplace-and-flow-tools`: 5S, changeover and kanban inside a wider program. **See:** `uptime-and-downtime`; manufacturing: `shop-quality`, `work-instructions`, `work-methods-and-layout`.
- `value-stream-mapping` **First:** `work-methods-and-layout` (manufacturing): takt, Little's law and the bottleneck. **With:** `improvement-programs`: finding which problem to work on first; `time-study`: timing each step on the map; `workplace-and-flow-tools`: which fix suits each wait on the map. **See:** `uptime-and-downtime`; optimization-and-scheduling: `overrides-and-slack`; human-factors: `studying-work`; manufacturing: `work-instructions`.
- `workplace-and-flow-tools` **First:** `work-methods-and-layout` (manufacturing): takt, Little's law and line balance. **With:** `improvement-programs`: 5S, changeover and kanban inside a wider program; `value-stream-mapping`: which fix suits each wait on the map. **See:** `uptime-and-downtime`; optimization-and-scheduling: `dispatching-rules`, `overrides-and-slack`; manufacturing: `machine-safety`, `machine-upkeep`, `stock-and-material-planning`, `work-instructions`.
- `six-sigma-and-variation` **First:** `probability-and-statistics` (data): standard deviation and the normal curve. **With:** `first-statistics-course` (data): spread, sampling and which test fits; `improvement-programs`: running a problem-solving project and proving its gain; `shop-quality` (manufacturing): gauge studies, capability and charts on real parts. **See:** research-and-decisions: `designing-experiments`; mechanical-and-electrical-engineering: `reliability-and-risk`; data: `small-data-statistics`; manufacturing: `work-instructions`.
- `time-study` **With:** `quoting-and-selling` (manufacturing): labor hours a price is built on; `uptime-and-downtime`: the ideal cycle time that OEE rests on; `value-stream-mapping`: timing each step on the map; `work-methods-and-layout` (manufacturing): a standard time from timings, rating and allowances. **See:** mechanical-and-electrical-engineering: `engineering-calculations`; human-factors: `human-factors`, `studying-work`; data: `probability-and-statistics`, `small-data-statistics`; manufacturing: `work-instructions`.
- `uptime-and-downtime` **With:** `machine-data` (operations): turning run and stop signals into honest uptime; `time-study`: the ideal cycle time that OEE rests on. **See:** `improvement-programs`, `value-stream-mapping`, `workplace-and-flow-tools`; research-and-decisions: `engineering-economics`; manufacturing: `machine-safety`, `machine-upkeep`, `work-instructions`, `work-methods-and-layout`; mechanical-and-electrical-engineering: `reliability-and-risk`.
