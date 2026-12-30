# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `rock-and-particles` **See:** `engineering-materials` (mechanical-and-electrical-engineering),
  `friction-and-wear` (mechanical-and-electrical-engineering), `probability-and-statistics` (data),
  `screen-media` (manufacturing), `shop-safety-program` (manufacturing). **Leads to:**
  `bulk-solids-handling`, `crushing`, `plant-flow-and-balance`, `screening-and-sizing`.
- `crushing` **First:** `rock-and-particles`: rock hardness, abrasiveness and gradation. **With:**
  `plant-flow-and-balance`: crusher setting, recirculating load and plant tonnage. **See:**
  `bulk-solids-handling`, `friction-and-wear` (mechanical-and-electrical-engineering),
  `screening-and-sizing`, `structural-and-wear-plate` (manufacturing), `systems-and-energy`
  (mechanical-and-electrical-engineering), `wear-surfacing` (manufacturing).
- `screening-and-sizing` **First:** `rock-and-particles`: sieve curves, near-size and fair samples.
  **With:** `dynamics-and-vibration` (mechanical-and-electrical-engineering): stroke, speed and g
  that carry rock along a deck; `plant-flow-and-balance`: screen efficiency that sets oversize and
  return load; `screen-media` (manufacturing): opening, open area and wire for the cut size.
  **See:** `bulk-solids-handling`, `crushing`, `machine-design`
  (mechanical-and-electrical-engineering), `machine-safety` (manufacturing).
- `plant-flow-and-balance` **First:** `rock-and-particles`: gradation curves and fair sampling.
  **With:** `bulk-solids-handling`: tons per hour each belt and bin must carry; `crushing`: crusher
  setting, recirculating load and plant tonnage; `screening-and-sizing`: screen efficiency that sets
  oversize and return load. **See:** `probability-and-statistics` (data), `reliability-and-risk`
  (mechanical-and-electrical-engineering), `simulation` (optimization-and-scheduling),
  `systems-and-energy` (mechanical-and-electrical-engineering), `work-methods-and-layout`
  (manufacturing).
- `bulk-solids-handling` **First:** `rock-and-particles`: particle size, density, moisture and angle
  of repose; `statics-and-strength` (mechanical-and-electrical-engineering): stress and buckling in
  bins, frames and belt supports. **With:** `plant-flow-and-balance`: tons per hour each belt and
  bin must carry. **See:** `crushing`, `engineering-calculations`
  (mechanical-and-electrical-engineering), `friction-and-wear`
  (mechanical-and-electrical-engineering), `machine-safety` (manufacturing), `screening-and-sizing`.
