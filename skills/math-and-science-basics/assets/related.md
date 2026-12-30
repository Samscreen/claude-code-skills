# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `algebra-geometry-and-trigonometry` **See:** mechanical-and-electrical-engineering: `applied-mathematics`, `engineering-calculations`, `numerical-methods`; manufacturing: `cad-to-cut`; computer-science: `discrete-mathematics`; data: `first-statistics-course`, `probability-and-statistics`; hands-on-trades: `measuring-and-layout-by-hand`, `rigging-and-moving-loads`. **Leads to:** `calculus-and-linear-algebra`, `general-chemistry`, `physics-motion-and-energy`.
- `calculus-and-linear-algebra` **First:** `algebra-geometry-and-trigonometry`: functions, logs and trigonometry that calculus works on. **See:** `physics-motion-and-energy`. **Leads to:** mechanical-and-electrical-engineering: `applied-mathematics`, `differential-equations`, `numerical-methods`, `transforms-and-partial-differential-equations`.
- `physics-motion-and-energy` **First:** `algebra-geometry-and-trigonometry`: triangles, powers and rearranging a formula. **See:** `calculus-and-linear-algebra`, `general-chemistry`; audio-and-acoustics: `acoustics`; mechanical-and-electrical-engineering: `engineering-calculations`, `heat-transfer`, `reading-fluid-schematics`, `statics-and-strength`, `systems-and-energy`. **Leads to:** `physics-electricity-light-and-atoms`; mechanical-and-electrical-engineering: `dynamics-and-vibration`, `fluid-mechanics`, `friction-and-wear`, `thermodynamics-and-fluids`.
- `physics-electricity-light-and-atoms` **First:** `physics-motion-and-energy`: force, work and energy behind voltage and fields. **See:** `general-chemistry`; mechanical-and-electrical-engineering: `heat-transfer`. **Leads to:** mechanical-and-electrical-engineering: `circuits-and-motors`, `circuits-logic-and-power`, `electromagnetism-and-power`, `electronics`.
- `general-chemistry` **First:** `algebra-geometry-and-trigonometry`: logs, powers and ratios for pH and moles. **See:** `physics-electricity-light-and-atoms`, `physics-motion-and-energy`; mechanical-and-electrical-engineering: `thermodynamics-and-fluids`. **Leads to:** mechanical-and-electrical-engineering: `chemistry-and-corrosion`, `polymers-and-rubber`.
