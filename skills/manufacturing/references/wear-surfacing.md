# Wear surfacing

Read this for protecting a part from abrasion and impact beyond plain AR plate: hardfacing alloys
and their AWS classes, chromium carbide overlay (CCO) plate, rubber, polyurethane and ceramic
liners, check cracks, layers and buffers, overlay hardness and G65 tests, and buying an overlay.

The `structural-and-wear-plate` module takes AR plate grades; `welding-procedures` takes joint
filler, preheat tables and written procedures; `plate-cutting-and-machining` and
`plate-and-sheet-forming` take plain plate.

## Rules

1. **Choose by wear mechanism, then alloy family, then hardness.** Sliding abrasion by fines:
   CCO plate, chromium carbide hardfacing, or ceramic where impact is slight. Wet fines:
   polyurethane (fact `wear-pu-fines`). Lumps striking square on: rubber (fact
   `wear-rubber-impact`). Gouging and heavy impact: austenitic manganese or tough AR plate.
   Metal-to-metal wear: martensitic deposits. Tungsten carbide resists abrasion best and costs
   most; chromium carbide is the usual compromise of cost and abrasion where impact is moderate.
   Hardness ranks only within one family (fact `wear-hardness-not-deciding`).
2. **Compare abrasion by ASTM G65 volume loss in mm³,** with the procedure named (fact
   `wear-g65-mm3`). Convert a maker's grams by the deposit's density first. G65 ranks
   candidates; it never promises a service life (fact `wear-g65-ranking`).
3. **Specify overlay hardness in Rockwell C, by ASTM E18, on a ground flat of the overlay.**
   Never compare it with AR plate's Brinell figure: an overlay reading averages hard carbides in
   a softer matrix, and plate is a uniform steel through its thickness.
4. **Accept transverse check cracks; reject other cracks.** Cracks across the bead relieve
   shrinkage stress and stop at the base (fact `wear-check-cracks-stop`). Cracks along the bead,
   under it or into the base lead to spalling.
5. **Hold chromium carbide to the maker's layer count,** usually two to four (fact
   `wear-crc-layers`); build lost dimension with a tough build-up alloy first. The first layer
   mixes with the base, so one layer wears faster than two (fact `wear-layer-dilution`).
6. **Buffer a hard deposit from a crack-sensitive or heat-sensitive base.** On quenched and
   tempered AR plate, a 307 or 309 stainless buffer replaces the high preheat some hardfacing
   wires ask for, which would soften the plate (fact `wear-ar-buffer`). The base's carbon
   equivalent still sets its preheat, by `welding-procedures`.
7. **Keep austenitic manganese steel cool:** preheat only to take off a chill, and keep the base
   below 500 °F (260 °C) (fact `wear-mn-500f`). Tell it from carbon steel with a magnet, since
   it is nonmagnetic, and grind off the work-hardened skin first.
8. **Keep carbide deposits off thin bases that flex or take impact.** Check cracks can run
   through a thin section (fact `wear-thin-base-cracks`). On thin screen plate, hardface the
   edges and tips that wear, or use overlay plate with a backing sized for the load.
9. **Cut CCO plate from the base side, by plasma, laser, waterjet or abrasive; never oxy-fuel**
   (fact `wear-cco-no-oxyfuel`). **Roll it across the beads, at or above the maker's minimum
   radius; never along them or in a press brake** (facts `wear-cco-roll-not-brake`,
   `wear-cco-bend-radius`). Lay beads across the flow in service.
10. **Join CCO by welding the backing with joining filler, then capping the overlay gap with
    hardfacing wire.** An uncapped seam spalls at the liner edges.
11. **Order an overlay by measurable terms:** the backing plate's specification and grade, with
    its mill certificate; overlay and overall thickness with tolerances; single or double pass;
    HRC with method, location and number of readings; G65 procedure, loss in mm³ and sample
    orientation; carbide volume or overlay chemistry where the maker states it; and the
    inspection document wanted. When a purchase order requires a melt origin, ask for the
    backing plate's own mill certificate.
12. **Control hexavalent chromium before welding or cutting chromium carbide or stainless.**
    Exhaust the fume at the arc and determine each job's exposure. OSHA's limit is 5 µg/m³ over
    eight hours (fact `wear-cr6-pel`) and its action level 2.5 (fact `wear-cr6-action`). A
    respirator adds to exhaust that can't reach the limit; it doesn't replace it.

## Mistakes

- **Ranking "60 HRC overlay" against "500 HBW plate" by a conversion chart.** The scales measure
  different structures. Compare G65 loss.
- **Rejecting check cracks.** Reject only cracks along the bead or into the base.
- **The hardest alloy for impact.** Carbide chips under gouging; work-hardening manganese or
  energy-absorbing rubber lasts longer there.
- **Preheating AR plate to a hardfacing wire's figure.** It tempers the plate.
- **G65 in grams across makers.** Deposits differ in density; the standard reports volume.
- **Assuming a hardfacing wire has an AWS class.** Many open-arc wires carry none (fact
  `wear-open-arc-unclassified`); buy on the data sheet and a written procedure.
- **Cutting CCO from the overlay side.** Overlay carbon washes into the base and raises the risk
  of cold cracking when it's welded.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Wear mechanism | A liner or overlay chosen with no mechanism, particle size or impact recorded | `GAP` | Record them; choose by rule 1 |
| Hardness comparison | Overlay HRC ranked against plate HBW | `DRIFT` | Compare G65 loss in mm³ |
| G65 figures | Grams, or no procedure or sample orientation | `DRIFT` | Ask for the procedure, mm³ and orientation |
| Overlay purchase order | No backing plate specification, thicknesses, hardness method or G65 | `GAP` | Add rule 11's terms |
| Hardfacing on AR plate | Preheat past the plate maker's maximum, no buffer | `GAP` | Buffer with 307 or 309 |
| Carbide layers | More layers than the wire's data sheet allows | `GAP` | Build up with a tough alloy first |
| Manganese parts | Base or interpass above 500 °F (260 °C) | `GAP` | Weld cool, in short runs |
| Crack inspection | Check cracks rejected, or longitudinal cracks accepted | `DRIFT` | Judge by rule 4 |
| CCO cutting and forming | Oxy-fuel, overlay-side cuts, press brake, bends along the beads | `GAP` | Follow rule 9 |
| Liner seams | Gaps between CCO liners left uncapped | `GAP` | Cap with hardfacing wire |

## Why

### By mechanism, not hardness

- **The advice:** name the wear mechanism, then the family, then compare within it.
- **The reason:** carbide type, size and volume decide abrasion, so deposits of one hardness
  can differ several times in life.
- **What others do:** buyers order "the hardest".
- **What it costs:** a look at the failed part.
- **When to choose differently:** within one family, higher hardness does track abrasion.

### G65 in mm³, and Rockwell on the overlay

- **The advice:** compare G65 volume loss; check overlay hardness in HRC by E18.
- **The reason:** G65 is the common ranking for scratching abrasion and reports volume, so
  materials of different density compare. A Brinell ball spans carbides, matrix and cracks at
  once, while plate's Brinell range describes a uniform steel.
- **What others do:** many makers print grams and HBW.
- **What it costs:** a density conversion.
- **When to choose differently:** for wet, impact or coarse-rock service, a field trial
  outranks any laboratory test.

### Check cracks, layers and buffers

- **The advice:** accept transverse cracks, keep to the layer limit, buffer hard deposits.
- **The reason:** a high-carbon chromium deposit shrinks more than the steel under it. Cracks
  across the bead release that stress; each extra layer adds more, and past the limit the
  deposit lifts off. A tough austenitic buffer stops cracks reaching the base and avoids a
  preheat that would temper AR plate.
- **What others do, and why:** inspectors trained on structural welds reject every crack.
- **What it costs:** a pass of buffer or build-up alloy.
- **When to choose differently:** where a crack-free surface is required, use a martensitic or
  cobalt alloy under that maker's procedure.

### CCO plate's own fabrication limits

- **The advice:** cut from the base side, roll across the beads to the radius, cap the seams.
- **The reason:** oxy-fuel can't cut the high-chromium layer; an overlay-side cut puts carbon
  in the base. Bending along the beads opens cracks into the base, a press brake's point load
  spalls the overlay, and uncapped seams wear first.
- **What others do:** shops treat CCO like AR plate.
- **What it costs:** slower plasma cuts, roll forming, and a capping pass.
- **When to choose differently:** for tight radii, order formed parts or overlay pipe.

### Buy an overlay by what can be measured

- **The advice:** name the backing plate, thicknesses, hardness method, G65 and documents.
- **The reason:** "CCO plate" and one hardness describe neither the backing steel nor the wear
  layer. A maker reports surface hardness, overlay chemistry and thicknesses when asked; the
  backing plate's own mill certificate records its grade and melt.
- **What others do, and why:** many buyers order by a maker's name and its data sheet.
- **What it costs:** a longer purchase order, and certificates to file.
- **When to choose differently:** a repeat order can cite the earlier specification.

## Facts

Standards, makers' limits and regulations this module relies on, each named elsewhere by its ID.
Checked 2026-12-07.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wear-g65-mm3` | ASTM G65-16(2021) reports abrasion as volume loss in mm³ | [ASTM](https://store.astm.org/g0065-16r21.html) | "Abrasion test results are reported as volume loss in cubic millimetres" | 2026-12-07 | 2027-12-07 |
| `wear-g65-ranking` | G65 ranks materials; it doesn't predict life in service | [ASTM](https://store.astm.org/g0065-16r21.html) | "it should not be used to predict the exact resistance" | 2026-12-07 | 2027-12-07 |
| `wear-a513-a521` | AWS A5.13/A5.13M:2024 classes stick surfacing electrodes by deposit chemistry; A5.21/A5.21M:2024 takes wire and rods | [AWS](https://pubs.aws.org/p/2243/a513a513m2024-specification-for-surfacing-electrodes-for-shielded-metal-arc-welding) | "Classification is based upon the chemical composition of the deposited weld metal" | 2026-12-07 | 2027-12-07 |
| `wear-open-arc-unclassified` | A major maker's open-arc chromium carbide wire has no AWS class | [Lincoln Electric](https://www.lincolnelectric.com/en/Products/lincore60o_fcaws) | "CLASSIFICATIONS: N/A" | 2026-12-07 | 2027-12-07 |
| `wear-layer-dilution` | That wire loses 0.67 g in G65 as one layer and 0.20 g as two, and is limited to two layers | [Lincoln Electric](https://www.lincolnelectric.com/en/Products/lincore60o_fcaws) | "Deposit thickness limit is two layers" | 2026-12-07 | 2027-12-07 |
| `wear-hardness-not-deciding` | Deposit hardness doesn't decide wear resistance; the carbides do | [AWS](https://www.aws.org/magazines-and-media/welding-digest/2024/october/wd-oct-24-25-hardfacing-tips-a-best-weld-overlay-practice/) | "The hardness of a hardfacing deposit is not the deciding wear-resistance factor" | 2026-12-07 | 2027-12-07 |
| `wear-crc-layers` | Carbide deposits are usually limited to two to four layers | [Hobart](https://www.hobartbrothers.com/wp-content/uploads/2021/10/HOBART-Hardfacing-Tech-Guide.pdf) | "is usually limited to a 2-4 layers to prevent spalling" | 2026-12-07 | 2027-12-07 |
| `wear-thin-base-cracks` | Carbide relief cracks can run through thin base metal | [Hobart](https://www.hobartbrothers.com/wp-content/uploads/2021/10/HOBART-Hardfacing-Tech-Guide.pdf) | "relief cracks can propagate through thin sections" | 2026-12-07 | 2027-12-07 |
| `wear-mn-500f` | Austenitic manganese steel stays below 500 °F (260 °C) while welded | [Hobart](https://www.hobartbrothers.com/wp-content/uploads/2021/10/HOBART-Hardfacing-Tech-Guide.pdf) | "overall temperature of the base material should not rise above 500°F" | 2026-12-07 | 2027-12-07 |
| `wear-ar-buffer` | SSAB advises a 307 or 309 buffer under hardfacing on its Q&T wear plate | [SSAB](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "AWS 307 and AWS 309 should preferably be used for the buffer layer" | 2026-12-07 | 2027-12-07 |
| `wear-check-cracks-stop` | Transverse cracks in SSAB's CCO plate stop at the base metal | [SSAB](https://www.ssab.com/-/media/files/en/duroxite/800en-duroxite-brochure-2024.pdf) | "The transverse cracks stop at the base metal and will not propagate further" | 2026-12-07 | 2027-12-07 |
| `wear-cco-no-oxyfuel` | CCO plate is cut by plasma, laser, waterjet, arc gouge or abrasive saw, from the base side | [SSAB](https://www.ssab.com/-/media/files/en/duroxite/809enduroxite-workshopv22025.pdf) | "it cannot be cut by oxy-fuel" | 2026-12-07 | 2027-12-07 |
| `wear-cco-roll-not-brake` | CCO plate is roll formed, never parallel to the beads or in a press brake | [SSAB](https://www.ssab.com/-/media/files/en/duroxite/811enduroxite-guaranteesv12025.pdf) | "CANNOT be formed parallel to the welding bead direction" | 2026-12-07 | 2027-12-07 |
| `wear-cco-bend-radius` | SSAB's minimum inside radius for 3/8 in on 3/8 in (10 mm on 10 mm) CCO, overlay in, is 16 in (400 mm) | [SSAB](https://www.ssab.com/-/media/files/en/duroxite/811enduroxite-guaranteesv12025.pdf) | "3/8” on 3/8” 400 mm (16”)" | 2026-12-07 | 2027-12-07 |
| `wear-pu-fines` | Polyurethane liners suit sliding wear by fine, wet material under 2 in (50 mm) | [Metso](https://www.metso.com/globalassets/saleshub/documents---episerver/brochure-trellex-sq300-modular-system-2842-en-low.pdf) | "particle size is smaller than 50 mm" | 2026-12-07 | 2027-12-07 |
| `wear-rubber-impact` | Rubber liners absorb impact, best when it strikes square on | [Metso](https://www.metso.com/globalassets/saleshub/documents---episerver/brochure-trellex-sq300-modular-system-2842-en-low.pdf) | "Best available material when impact is 90° to the surface" | 2026-12-07 | 2027-12-07 |
| `wear-cr6-pel` | OSHA limits chromium (VI) to 5 µg/m³ as an 8-hour TWA | [OSHA](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026) | "in excess of 5 micrograms per cubic meter of air" | 2026-12-07 | 2027-12-07 |
| `wear-cr6-action` | OSHA's chromium (VI) action level is 2.5 µg/m³ | [OSHA](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026) | Checked by hand, 2026-12-26: “2.5 micrograms per cubic meter of air” | 2026-12-26 | 2027-12-26 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [ASTM International](https://store.astm.org/g0065-16r21.html) G65 page | The test's units and limits | Copyright ASTM; short quotes only |
| [AWS](https://www.aws.org/) A5.13 and A5.21 pages, and the *Welding Digest* hardfacing tips | Classes; wear types, dilution, cracks, manganese steel | Copyright AWS; short quotes, the rest in our own words |
| [Hobart Filler Metals](https://www.hobartbrothers.com/) and [Lincoln Electric](https://www.lincolnelectric.com/) hardfacing guides and pages | Alloy families, layers, buffers, manganese steel | Each maker's copyright; short quotes, the rest in our own words |
| [SSAB](https://www.ssab.com/) overlay plate documents and wear plate welding guide | Cracks, cutting, forming, joining, testing, buffers | Copyright SSAB; short quotes, the rest in our own words |
| [Metso](https://www.metso.com/) liner brochure and lining handbook | Rubber, polyurethane and ceramic liners | Copyright Metso; short quotes only |
| [OSHA 1910.1026](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026) | Chromium (VI) limit | US federal work, public domain |
