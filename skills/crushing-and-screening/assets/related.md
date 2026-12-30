# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `rock-and-particles` **See:** mechanical-and-electrical-engineering: `engineering-materials`, `friction-and-wear`; data: `probability-and-statistics`; manufacturing: `screen-media`, `shop-safety-program`. **Leads to:** `bulk-solids-handling`, `crushing`, `plant-flow-and-balance`, `screening-and-sizing`.
- `crushing` **First:** `rock-and-particles`: rock hardness, abrasiveness and gradation. **With:** `plant-flow-and-balance`: crusher setting, recirculating load and plant tonnage. **See:** `bulk-solids-handling`, `screening-and-sizing`; mechanical-and-electrical-engineering: `friction-and-wear`, `systems-and-energy`; manufacturing: `structural-and-wear-plate`, `wear-surfacing`.
- `screening-and-sizing` **First:** `rock-and-particles`: sieve curves, near-size and fair samples. **With:** `dynamics-and-vibration` (mechanical-and-electrical-engineering): stroke, speed and g that carry rock along a deck; `plant-flow-and-balance`: screen efficiency that sets oversize and return load; `screen-media` (manufacturing): opening, open area and wire for the cut size. **See:** `bulk-solids-handling`, `crushing`; mechanical-and-electrical-engineering: `machine-design`; manufacturing: `machine-safety`.
- `plant-flow-and-balance` **First:** `rock-and-particles`: gradation curves and fair sampling. **With:** `bulk-solids-handling`: tons per hour each belt and bin must carry; `crushing`: crusher setting, recirculating load and plant tonnage; `screening-and-sizing`: screen efficiency that sets oversize and return load. **See:** data: `probability-and-statistics`; mechanical-and-electrical-engineering: `reliability-and-risk`, `systems-and-energy`; optimization-and-scheduling: `simulation`; manufacturing: `work-methods-and-layout`.
- `bulk-solids-handling` **First:** `rock-and-particles`: particle size, density, moisture and angle of repose; `statics-and-strength` (mechanical-and-electrical-engineering): stress and buckling in bins, frames and belt supports. **With:** `plant-flow-and-balance`: tons per hour each belt and bin must carry. **See:** `crushing`, `screening-and-sizing`; mechanical-and-electrical-engineering: `engineering-calculations`, `friction-and-wear`; manufacturing: `machine-safety`.
