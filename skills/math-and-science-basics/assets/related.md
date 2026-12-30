# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `algebra-geometry-and-trigonometry` **See:** `applied-mathematics`
  (mechanical-and-electrical-engineering), `cad-to-cut` (manufacturing), `discrete-mathematics`
  (computer-science), `engineering-calculations` (mechanical-and-electrical-engineering),
  `numerical-methods` (mechanical-and-electrical-engineering), `probability-and-statistics` (data).
  **Leads to:** `calculus-and-linear-algebra`, `general-chemistry`, `physics-motion-and-energy`.
- `calculus-and-linear-algebra` **First:** `algebra-geometry-and-trigonometry`: functions, logs and
  trigonometry that calculus works on. **See:** `physics-motion-and-energy`. **Leads to:**
  `applied-mathematics` (mechanical-and-electrical-engineering), `differential-equations`
  (mechanical-and-electrical-engineering), `numerical-methods`
  (mechanical-and-electrical-engineering).
- `physics-motion-and-energy` **First:** `algebra-geometry-and-trigonometry`: triangles, powers and
  rearranging a formula. **See:** `acoustics` (audio-and-acoustics), `calculus-and-linear-algebra`,
  `engineering-calculations` (mechanical-and-electrical-engineering), `general-chemistry`,
  `heat-transfer` (mechanical-and-electrical-engineering), `reading-fluid-schematics`
  (mechanical-and-electrical-engineering), `statics-and-strength`
  (mechanical-and-electrical-engineering), `systems-and-energy`
  (mechanical-and-electrical-engineering). **Leads to:** `dynamics-and-vibration`
  (mechanical-and-electrical-engineering), `friction-and-wear`
  (mechanical-and-electrical-engineering), `physics-electricity-light-and-atoms`,
  `thermodynamics-and-fluids` (mechanical-and-electrical-engineering).
- `physics-electricity-light-and-atoms` **First:** `physics-motion-and-energy`: force, work and
  energy behind voltage and fields. **See:** `general-chemistry`, `heat-transfer`
  (mechanical-and-electrical-engineering). **Leads to:** `circuits-and-motors`
  (mechanical-and-electrical-engineering), `electromagnetism-and-power`
  (mechanical-and-electrical-engineering), `electronics` (mechanical-and-electrical-engineering).
- `general-chemistry` **First:** `algebra-geometry-and-trigonometry`: logs, powers and ratios for pH
  and moles. **See:** `physics-electricity-light-and-atoms`, `physics-motion-and-energy`,
  `thermodynamics-and-fluids` (mechanical-and-electrical-engineering). **Leads to:**
  `chemistry-and-corrosion` (mechanical-and-electrical-engineering), `polymers-and-rubber`
  (mechanical-and-electrical-engineering).
