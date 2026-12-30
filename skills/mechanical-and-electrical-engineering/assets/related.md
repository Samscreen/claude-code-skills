# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `reading-electrical-prints` **With:** `reading-fluid-schematics`: following a solenoid from its
  wire to its valve. **See:** `circuits-and-motors`, `engineering-drawings` (manufacturing),
  `machine-upkeep` (manufacturing), `technical-german` (humanities). **Leads to:**
  `plc-and-machine-networks`, `tracing-a-machine-fault`.
- `reading-fluid-schematics` **With:** `machine-safety` (manufacturing): trapped pressure and
  lockout before opening a line; `reading-electrical-prints`: following a solenoid from its wire to
  its valve. **See:** `physics-motion-and-energy` (math-and-science-basics), `shop-safety-program`
  (manufacturing), `technical-german` (humanities), `thermodynamics-and-fluids`,
  `tracing-a-machine-fault`.
- `plc-and-machine-networks` **First:** `reading-electrical-prints`: tags, contacts at rest and
  wires to an address. **With:** `tracing-a-machine-fault`: using the controller's lights and
  addresses to find a fault. **See:** `controls-and-signals`, `digital-and-embedded-systems`
  (computer-science), `shop-floor-network` (operations).
- `tracing-a-machine-fault` **First:** `reading-electrical-prints`: which contacts sit in the dead
  circuit. **With:** `circuits-and-motors`: a motor that hums, trips or won't start;
  `machine-safety` (manufacturing): lockout and safe testing on a live machine; `machine-upkeep`
  (manufacturing): logging a fault that comes and goes, proving the fix; `plc-and-machine-networks`:
  using the controller's lights and addresses to find a fault. **See:**
  `electromagnetism-and-power`, `electronics`, `reading-fluid-schematics`, `reliability-and-risk`.
- `applied-mathematics` **First:** `calculus-and-linear-algebra` (math-and-science-basics):
  derivatives, integrals and matrices it puts to use. **With:** `numerical-methods`: fits, matrices
  and optimizers whose answers need checking. **See:** `acoustics` (audio-and-acoustics),
  `algebra-geometry-and-trigonometry` (math-and-science-basics), `differential-equations`,
  `digital-audio` (audio-and-acoustics), `electromagnetism-and-power`, `engineering-calculations`,
  `fatigue-and-fracture`, `finite-elements`, `probability-and-statistics` (data), `room-acoustics`
  (audio-and-acoustics), `small-data-statistics` (data), `systems-and-energy`.
- `differential-equations` **First:** `calculus-and-linear-algebra` (math-and-science-basics):
  derivatives, integrals and eigenvalues in every solution. **With:** `heat-transfer`: solving how
  temperature changes with time and depth. **See:** `acoustics` (audio-and-acoustics),
  `applied-mathematics`, `digital-and-embedded-systems` (computer-science),
  `dynamics-and-vibration`, `electronics`, `loudspeakers-and-microphones` (audio-and-acoustics),
  `numerical-methods`, `room-acoustics` (audio-and-acoustics), `systems-and-energy`. **Leads to:**
  `controls-and-signals`.
- `equations-and-theory` **See:** `checking-and-deciding` (research-and-decisions),
  `engineering-calculations`, `property-data`.
- `engineering-calculations` **With:** `technical-reports` (house-style): numbers with units, digits
  and uncertainty others can check. **See:** `acoustics` (audio-and-acoustics),
  `algebra-geometry-and-trigonometry` (math-and-science-basics), `applied-mathematics`,
  `bulk-solids-handling` (crushing-and-screening), `chemistry-and-corrosion`,
  `designing-experiments` (research-and-decisions), `equations-and-theory`, `machine-design`,
  `physics-motion-and-energy` (math-and-science-basics), `property-data`, `systems-and-energy`,
  `time-study` (process-improvement). **Leads to:** `statics-and-strength`.
- `statics-and-strength` **First:** `engineering-calculations`: units, safety factors and when an
  engineer must sign. **With:** `dynamics-and-vibration`: whether a shaking frame or shaft cracks;
  `fasteners-and-finishes` (manufacturing): bolt preload and joint slip; `shop-safety-program`
  (manufacturing): whether a sling, hook or shop-made lifter will hold; `welding-procedures`
  (manufacturing): weld size for the load, and weld fatigue life. **See:** `friction-and-wear`,
  `physics-motion-and-energy` (math-and-science-basics), `polymers-and-rubber`. **Leads to:**
  `bulk-solids-handling` (crushing-and-screening), `engineering-materials`, `fatigue-and-fracture`,
  `finite-elements`, `machine-design`.
- `dynamics-and-vibration` **First:** `physics-motion-and-energy` (math-and-science-basics): forces,
  energy, spin and springs behind every shaking machine. **With:** `controls-and-signals`: taking a
  vibration spectrum and knowing what it means; `noise-control` (audio-and-acoustics): choosing
  mounts that keep a machine from shaking the floor; `screening-and-sizing`
  (crushing-and-screening): stroke, speed and g that carry rock along a deck;
  `statics-and-strength`: whether a shaking frame or shaft cracks. **See:**
  `differential-equations`, `fatigue-and-fracture`, `finite-elements`, `machine-design`.
- `circuits-and-motors` **First:** `physics-electricity-light-and-atoms` (math-and-science-basics):
  voltage, current, power and magnetism behind motors. **With:** `tracing-a-machine-fault`: a motor
  that hums, trips or won't start. **See:** `controls-and-signals`, `electronics`, `live-sound`
  (audio-and-acoustics), `loudspeakers-and-microphones` (audio-and-acoustics),
  `reading-electrical-prints`, `recording-and-mixing` (audio-and-acoustics), `systems-and-energy`.
  **Leads to:** `electromagnetism-and-power`.
- `heat-transfer` **With:** `differential-equations`: solving how temperature changes with time and
  depth; `property-data`: conductivity, specific heat and emissivity of the real material;
  `thermodynamics-and-fluids`: how much heat there is and how fast it moves. **See:** `electronics`,
  `engineering-materials`, `physics-electricity-light-and-atoms` (math-and-science-basics),
  `physics-motion-and-energy` (math-and-science-basics), `polymers-and-rubber`, `welding-procedures`
  (manufacturing). **Leads to:** `systems-and-energy`.
- `thermodynamics-and-fluids` **First:** `physics-motion-and-energy` (math-and-science-basics):
  pressure, gas laws, energy and flow basics. **With:** `heat-transfer`: how much heat there is and
  how fast it moves; `property-data`: density, viscosity and vapor pressure of the real fluid.
  **See:** `chemistry-and-corrosion`, `general-chemistry` (math-and-science-basics),
  `machine-safety` (manufacturing), `reading-fluid-schematics`. **Leads to:** `systems-and-energy`.
- `controls-and-signals` **First:** `differential-equations`: time constants, damping and stability
  of a loop. **With:** `digital-audio` (audio-and-acoustics): sampling, aliasing and reading a
  spectrum; `dynamics-and-vibration`: taking a vibration spectrum and knowing what it means.
  **See:** `acoustics` (audio-and-acoustics), `circuits-and-motors`, `electromagnetism-and-power`,
  `electronics`, `loudspeakers-and-microphones` (audio-and-acoustics), `machine-upkeep`
  (manufacturing), `plc-and-machine-networks`, `room-acoustics` (audio-and-acoustics),
  `systems-and-energy`.
- `electronics` **First:** `physics-electricity-light-and-atoms` (math-and-science-basics): voltage,
  current, capacitors and Kirchhoff's laws. **With:** `digital-and-embedded-systems`
  (computer-science): pins, power and levels between chip and circuit. **See:**
  `circuits-and-motors`, `computer-hardware` (computer-science), `controls-and-signals`,
  `differential-equations`, `electromagnetism-and-power`, `heat-transfer`,
  `loudspeakers-and-microphones` (audio-and-acoustics), `tracing-a-machine-fault`.
- `numerical-methods` **First:** `calculus-and-linear-algebra` (math-and-science-basics): matrices,
  derivatives and series being approximated. **With:** `applied-mathematics`: fits, matrices and
  optimizers whose answers need checking. **See:** `algebra-geometry-and-trigonometry`
  (math-and-science-basics), `benchmarking` (performance), `differential-equations`, `digital-audio`
  (audio-and-acoustics), `finite-elements`.
- `systems-and-energy` **First:** `heat-transfer`: coefficients for heat gained and lost;
  `thermodynamics-and-fluids`: energy balance and efficiency limits for each device. **See:**
  `applied-mathematics`, `circuits-and-motors`, `controls-and-signals`, `crushing`
  (crushing-and-screening), `differential-equations`, `engineering-calculations`,
  `physics-motion-and-energy` (math-and-science-basics), `plant-flow-and-balance`
  (crushing-and-screening), `property-data`.
- `property-data` **With:** `heat-transfer`: conductivity, specific heat and emissivity of the real
  material; `thermodynamics-and-fluids`: density, viscosity and vapor pressure of the real fluid.
  **See:** `engineering-calculations`, `engineering-materials`, `equations-and-theory`,
  `friction-and-wear`, `machine-design`, `probability-and-statistics` (data), `systems-and-energy`.
- `machine-design` **First:** `statics-and-strength`: loads, stress, deflection and stress
  concentration. **With:** `engineering-materials`: grade and heat treatment for shafts, gears and
  springs; `fatigue-and-fracture`: life of shafts, gears and springs under repeated load. **See:**
  `dynamics-and-vibration`, `engineering-calculations`, `engineering-drawings` (manufacturing),
  `friction-and-wear`, `machine-safety` (manufacturing), `probability-and-statistics` (data),
  `property-data`, `reliability-and-risk`, `screening-and-sizing` (crushing-and-screening).
- `fatigue-and-fracture` **First:** `statics-and-strength`: stress range and weld categories a life
  starts from. **With:** `engineering-materials`: toughness, strength and heat treatment behind a
  crack; `machine-design`: life of shafts, gears and springs under repeated load. **See:**
  `applied-mathematics`, `chemistry-and-corrosion`, `designing-experiments`
  (research-and-decisions), `dynamics-and-vibration`, `finite-elements`,
  `probability-and-statistics` (data), `shop-safety-program` (manufacturing).
- `engineering-materials` **First:** `statics-and-strength`: stress, stiffness and yield that a
  choice must satisfy. **With:** `chemistry-and-corrosion`: which alloy survives the salt, acid or
  heat; `fatigue-and-fracture`: toughness, strength and heat treatment behind a crack;
  `friction-and-wear`: hardness and metal pairs that gall or last; `machine-design`: grade and heat
  treatment for shafts, gears and springs. **See:** `heat-transfer`, `noise-control`
  (audio-and-acoustics), `plastics-forming` (manufacturing), `polymers-and-rubber`,
  `probability-and-statistics` (data), `property-data`, `rock-and-particles`
  (crushing-and-screening), `structural-and-wear-plate` (manufacturing), `tool-steel-tooling`
  (manufacturing), `wear-surfacing` (manufacturing), `welding-procedures` (manufacturing).
- `friction-and-wear` **First:** `physics-motion-and-energy` (math-and-science-basics): normal
  force, friction force and energy. **With:** `designing-experiments` (research-and-decisions):
  paired wear trials that can settle a winner; `engineering-materials`: hardness and metal pairs
  that gall or last; `wear-surfacing` (manufacturing): naming the wear mechanism before picking a
  surface. **See:** `bulk-solids-handling` (crushing-and-screening), `crushing`
  (crushing-and-screening), `fasteners-and-finishes` (manufacturing), `machine-design`,
  `machine-safety` (manufacturing), `polymers-and-rubber`, `property-data`, `rock-and-particles`
  (crushing-and-screening), `screen-media` (manufacturing), `statics-and-strength`,
  `structural-and-wear-plate` (manufacturing).
- `chemistry-and-corrosion` **First:** `general-chemistry` (math-and-science-basics): moles, pH and
  how metals give up electrons. **With:** `engineering-materials`: which alloy survives the salt,
  acid or heat; `fasteners-and-finishes` (manufacturing): zinc and paint life, pickling, mixed-metal
  bolts. **See:** `engineering-calculations`, `fatigue-and-fracture`, `polymers-and-rubber`,
  `shop-safety-program` (manufacturing), `thermodynamics-and-fluids`.
- `polymers-and-rubber` **First:** `general-chemistry` (math-and-science-basics): moles and
  reactions behind mix ratios and curing. **See:** `chemistry-and-corrosion`,
  `engineering-materials`, `friction-and-wear`, `heat-transfer`, `screen-media` (manufacturing),
  `shop-safety-program` (manufacturing), `statics-and-strength`. **Leads to:** `plastics-forming`
  (manufacturing).
- `finite-elements` **First:** `statics-and-strength`: hand checks and whether a stress can be
  believed. **See:** `applied-mathematics`, `dynamics-and-vibration`, `fatigue-and-fracture`,
  `numerical-methods`.
- `electromagnetism-and-power` **First:** `circuits-and-motors`: three-phase power, wire size and
  motor load; `physics-electricity-light-and-atoms` (math-and-science-basics): charge, fields,
  induction and capacitors. **See:** `applied-mathematics`, `controls-and-signals`, `electronics`,
  `staying-up` (operations), `tracing-a-machine-fault`.
- `reliability-and-risk` **First:** `probability-and-statistics` (data): failure odds, life
  distributions and unfinished lives. **With:** `machine-upkeep` (manufacturing): failure records
  and what to inspect or replace when. **See:** `machine-design`, `machine-safety` (manufacturing),
  `plant-flow-and-balance` (crushing-and-screening), `six-sigma-and-variation`
  (process-improvement), `small-data-statistics` (data), `tracing-a-machine-fault`,
  `uptime-and-downtime` (process-improvement).
