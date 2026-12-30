# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `manufacturing-terms` **See:** `engineering-drawings`, `shop-quality`, `technical-german`
  (humanities).
- `engineering-drawings` **With:** `shop-quality`: tolerances and datums an inspection checks
  against. **See:** `fasteners-and-finishes`, `machine-design`
  (mechanical-and-electrical-engineering), `manufacturing-terms`, `plate-and-sheet-forming`,
  `plate-cutting-and-machining`, `reading-electrical-prints`
  (mechanical-and-electrical-engineering), `solidworks-automation` (business-apps),
  `technical-german` (humanities), `welding-procedures`. **Leads to:** `cad-to-cut`.
- `cad-to-cut` **First:** `engineering-drawings`: which file governs, tolerances and notes to keep.
  **With:** `plate-and-sheet-forming`: bend allowance and K-factor for a flat pattern;
  `plate-cutting-and-machining`: process, smallest hole and edge quality the part can take. **See:**
  `algebra-geometry-and-trigonometry` (math-and-science-basics), `cutting-process-settings`,
  `quoting-and-selling`, `sheet-metal-forming`, `shop-floor-network` (operations),
  `solidworks-automation` (business-apps), `stock-and-material-planning`.
- `structural-and-wear-plate` **With:** `wear-surfacing`: when plain AR plate is enough. **See:**
  `crushing` (crushing-and-screening), `engineering-materials`
  (mechanical-and-electrical-engineering), `friction-and-wear`
  (mechanical-and-electrical-engineering), `quoting-and-selling`, `screen-media`, `shop-quality`,
  `stock-and-material-planning`. **Leads to:** `plate-and-sheet-forming`,
  `plate-cutting-and-machining`, `plate-rolling`, `welding-procedures`.
- `plate-cutting-and-machining` **First:** `structural-and-wear-plate`: grade and hardness that set
  preheat and heat limits. **With:** `cad-to-cut`: process, smallest hole and edge quality the part
  can take. **See:** `engineering-drawings`, `everyday-process-settings`, `plate-and-sheet-forming`,
  `plate-rolling`, `punching-and-perforating`, `tool-steel-and-thick-plate-welding`,
  `wear-surfacing`, `welding-procedures`. **Leads to:** `cutting-process-settings`.
- `plate-and-sheet-forming` **First:** `structural-and-wear-plate`: grade, thickness and heat limits
  before a bend. **With:** `cad-to-cut`: bend allowance and K-factor for a flat pattern. **See:**
  `engineering-drawings`, `fasteners-and-finishes`, `plastics-forming`,
  `plate-cutting-and-machining`, `plate-rolling`, `screen-media`, `spring-wire`,
  `tool-steel-tooling`, `wear-surfacing`, `welding-procedures`. **Leads to:** `sheet-metal-forming`.
- `welding-procedures` **First:** `structural-and-wear-plate`: grade and thickness that set preheat.
  **With:** `everyday-process-settings`: when a weld needs a written procedure, not a chart;
  `statics-and-strength` (mechanical-and-electrical-engineering): weld size for the load, and weld
  fatigue life. **See:** `cutting-process-settings`, `engineering-drawings`, `engineering-materials`
  (mechanical-and-electrical-engineering), `fasteners-and-finishes`, `heat-transfer`
  (mechanical-and-electrical-engineering), `plate-and-sheet-forming`, `plate-cutting-and-machining`,
  `plate-rolling`, `screen-media`, `shop-quality`, `wire-welding`. **Leads to:**
  `tool-steel-and-thick-plate-welding`, `wear-surfacing`.
- `wear-surfacing` **First:** `welding-procedures`: filler, preheat and hydrogen for hardfacing.
  **With:** `friction-and-wear` (mechanical-and-electrical-engineering): naming the wear mechanism
  before picking a surface; `structural-and-wear-plate`: when plain AR plate is enough. **See:**
  `crushing` (crushing-and-screening), `engineering-materials`
  (mechanical-and-electrical-engineering), `machine-safety`, `plastics-forming`,
  `plate-and-sheet-forming`, `plate-cutting-and-machining`, `tool-steel-and-thick-plate-welding`,
  `tool-steel-tooling`.
- `screen-media` **With:** `punching-and-perforating`: hole pattern, open area and life of
  perforated plate; `screening-and-sizing` (crushing-and-screening): opening, open area and wire for
  the cut size; `spring-wire`: wire strength and hook bends for tensioned screens. **See:**
  `fasteners-and-finishes`, `friction-and-wear` (mechanical-and-electrical-engineering),
  `plastics-forming`, `plate-and-sheet-forming`, `polymers-and-rubber`
  (mechanical-and-electrical-engineering), `rock-and-particles` (crushing-and-screening),
  `sheet-metal-forming`, `shop-quality`, `structural-and-wear-plate`, `welding-procedures`,
  `wire-welding`.
- `spring-wire` **With:** `screen-media`: wire strength and hook bends for tensioned screens.
  **See:** `fasteners-and-finishes`, `plate-and-sheet-forming`, `shop-quality`,
  `tool-steel-tooling`. **Leads to:** `wire-welding`.
- `tool-steel-tooling` **With:** `punching-and-perforating`: punch and die steel, and why one chips
  or galls; `tool-steel-and-thick-plate-welding`: grade and temper before repairing a tool. **See:**
  `engineering-materials` (mechanical-and-electrical-engineering), `plate-and-sheet-forming`,
  `sheet-metal-forming`, `spring-wire`, `wear-surfacing`.
- `plate-rolling` **First:** `structural-and-wear-plate`: yield strength and heat limits of the
  plate rolled. **See:** `plastics-forming`, `plate-and-sheet-forming`,
  `plate-cutting-and-machining`, `sheet-metal-forming`, `welding-procedures`.
- `sheet-metal-forming` **First:** `plate-and-sheet-forming`: gauge against decimal, air bending and
  bend test strips. **With:** `punching-and-perforating`: how close a hole can sit to a bend.
  **See:** `cad-to-cut`, `fasteners-and-finishes`, `plastics-forming`, `plate-rolling`,
  `screen-media`, `tool-steel-tooling`.
- `punching-and-perforating` **With:** `screen-media`: hole pattern, open area and life of
  perforated plate; `sheet-metal-forming`: how close a hole can sit to a bend; `tool-steel-tooling`:
  punch and die steel, and why one chips or galls. **See:** `cutting-process-settings`,
  `fasteners-and-finishes`, `machine-safety`, `plate-cutting-and-machining`.
- `plastics-forming` **First:** `polymers-and-rubber` (mechanical-and-electrical-engineering):
  softening temperature, creep and chemical limits of plastics. **See:** `engineering-materials`
  (mechanical-and-electrical-engineering), `plate-and-sheet-forming`, `plate-rolling`,
  `screen-media`, `sheet-metal-forming`, `wear-surfacing`.
- `cutting-process-settings` **First:** `plate-cutting-and-machining`: choosing the process, edge
  hardening and hole limits. **See:** `cad-to-cut`, `everyday-process-settings`, `machine-upkeep`,
  `punching-and-perforating`, `welding-procedures`.
- `everyday-process-settings` **With:** `welding-procedures`: when a weld needs a written procedure,
  not a chart. **See:** `cutting-process-settings`, `machine-safety`, `plate-cutting-and-machining`,
  `tool-steel-and-thick-plate-welding`, `wire-welding`.
- `wire-welding` **First:** `spring-wire`: wire strength and what heat does to it. **See:**
  `everyday-process-settings`, `fasteners-and-finishes`, `screen-media`,
  `tool-steel-and-thick-plate-welding`, `welding-procedures`.
- `tool-steel-and-thick-plate-welding` **First:** `welding-procedures`: preheat, heat input,
  hydrogen control and written procedures. **With:** `tool-steel-tooling`: grade and temper before
  repairing a tool. **See:** `everyday-process-settings`, `plate-cutting-and-machining`,
  `wear-surfacing`, `wire-welding`.
- `fasteners-and-finishes` **With:** `chemistry-and-corrosion`
  (mechanical-and-electrical-engineering): zinc and paint life, pickling, mixed-metal bolts;
  `statics-and-strength` (mechanical-and-electrical-engineering): bolt preload and joint slip.
  **See:** `engineering-drawings`, `friction-and-wear` (mechanical-and-electrical-engineering),
  `plate-and-sheet-forming`, `punching-and-perforating`, `screen-media`, `sheet-metal-forming`,
  `spring-wire`, `welding-procedures`, `wire-welding`.
- `shop-quality` **With:** `engineering-drawings`: tolerances and datums an inspection checks
  against; `six-sigma-and-variation` (process-improvement): gauge studies, capability and charts on
  real parts. **See:** `buying-machines`, `designing-experiments` (research-and-decisions),
  `human-factors` (human-factors), `improvement-programs` (process-improvement),
  `manufacturing-terms`, `quoting-and-selling`, `screen-media`, `small-data-statistics` (data),
  `spring-wire`, `stock-and-material-planning`, `structural-and-wear-plate`, `welding-procedures`,
  `work-instructions`.
- `machine-upkeep` **With:** `reliability-and-risk` (mechanical-and-electrical-engineering): failure
  records and what to inspect or replace when; `tracing-a-machine-fault`
  (mechanical-and-electrical-engineering): logging a fault that comes and goes, proving the fix.
  **See:** `buying-machines`, `controls-and-signals` (mechanical-and-electrical-engineering),
  `cutting-process-settings`, `machine-data` (operations), `machine-safety`,
  `reading-electrical-prints` (mechanical-and-electrical-engineering), `shop-safety-program`,
  `small-data-statistics` (data), `uptime-and-downtime` (process-improvement),
  `workplace-and-flow-tools` (process-improvement).
- `machine-safety` **With:** `buying-machines`: guards and lockout settled before the machine runs;
  `noise-control` (audio-and-acoustics): exposure limits and the hearing program for loud machines;
  `reading-fluid-schematics` (mechanical-and-electrical-engineering): trapped pressure and lockout
  before opening a line; `shop-safety-program`: guarding and lockout beside the wider OSHA duties;
  `tracing-a-machine-fault` (mechanical-and-electrical-engineering): lockout and safe testing on a
  live machine. **See:** `bulk-solids-handling` (crushing-and-screening),
  `everyday-process-settings`, `friction-and-wear` (mechanical-and-electrical-engineering),
  `hearing-and-perception` (audio-and-acoustics), `history-of-technology-and-failure` (humanities),
  `live-sound` (audio-and-acoustics), `machine-design` (mechanical-and-electrical-engineering),
  `machine-upkeep`, `punching-and-perforating`, `reliability-and-risk`
  (mechanical-and-electrical-engineering), `screening-and-sizing` (crushing-and-screening),
  `thermodynamics-and-fluids` (mechanical-and-electrical-engineering), `uptime-and-downtime`
  (process-improvement), `wear-surfacing`, `work-instructions`, `workplace-and-flow-tools`
  (process-improvement).
- `shop-safety-program` **With:** `machine-safety`: guarding and lockout beside the wider OSHA
  duties; `statics-and-strength` (mechanical-and-electrical-engineering): whether a sling, hook or
  shop-made lifter will hold. **See:** `chemistry-and-corrosion`
  (mechanical-and-electrical-engineering), `ethics-and-responsibility` (humanities),
  `fatigue-and-fracture` (mechanical-and-electrical-engineering), `machine-upkeep`,
  `polymers-and-rubber` (mechanical-and-electrical-engineering), `reading-fluid-schematics`
  (mechanical-and-electrical-engineering), `rock-and-particles` (crushing-and-screening),
  `work-instructions`.
- `work-instructions` **With:** `studying-work` (human-factors): seeing the real method before
  writing it. **See:** `human-factors` (human-factors), `improvement-programs`
  (process-improvement), `machine-safety`, `shop-quality`, `shop-safety-program`,
  `six-sigma-and-variation` (process-improvement), `technical-reports` (house-style), `time-study`
  (process-improvement), `uptime-and-downtime` (process-improvement), `user-help` (user-experience),
  `value-stream-mapping` (process-improvement), `work-methods-and-layout`,
  `workplace-and-flow-tools` (process-improvement), `writing-style` (house-style).
- `stock-and-material-planning` **With:** `quoting-and-selling`: what plate costs, and what's on
  hand to promise. **See:** `cad-to-cut`, `epicor-engineering-data` (business-apps),
  `epicor-kinetic` (business-apps), `excel-modeling` (business-apps), `optimization-and-scheduling`
  (optimization-and-scheduling), `shop-quality`, `structural-and-wear-plate`,
  `workplace-and-flow-tools` (process-improvement).
- `quoting-and-selling` **With:** `stock-and-material-planning`: what plate costs, and what's on
  hand to promise; `time-study` (process-improvement): labor hours a price is built on. **See:**
  `buying-machines`, `cad-to-cut`, `engineering-economics` (research-and-decisions),
  `epicor-kinetic` (business-apps), `shop-quality`, `structural-and-wear-plate`.
- `buying-machines` **With:** `engineering-economics` (research-and-decisions): whether the machine
  pays, and over how long; `machine-safety`: guards and lockout settled before the machine runs.
  **See:** `machine-upkeep`, `quoting-and-selling`, `shop-quality`.
- `work-methods-and-layout` **With:** `time-study` (process-improvement): a standard time from
  timings, rating and allowances. **See:** `human-factors` (human-factors), `improvement-programs`
  (process-improvement), `machine-data` (operations), `optimization-and-scheduling`
  (optimization-and-scheduling), `overrides-and-slack` (optimization-and-scheduling),
  `plant-flow-and-balance` (crushing-and-screening), `probability-and-statistics` (data),
  `simulation` (optimization-and-scheduling), `studying-work` (human-factors), `uptime-and-downtime`
  (process-improvement), `work-instructions`. **Leads to:** `value-stream-mapping`
  (process-improvement), `workplace-and-flow-tools` (process-improvement).
