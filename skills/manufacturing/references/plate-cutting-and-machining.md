# Plate cutting and machining

Read this for choosing a cutting process for structural or abrasion-resistant (AR) plate, the hard
cut edge on quenched-and-tempered plate and when to remove it, oxyfuel preheat and delayed edge
cracking, small parts that soften, plasma hole limits, cut-quality grades, and drilling, tapping
and milling AR plate.

It covers plasma (including high-definition), oxyfuel, laser, waterjet, shearing and sawing, and
machining after the cut. The `structural-and-wear-plate` module takes grade choice, the
`plate-and-sheet-forming` module takes bending, and the `welding-procedures` module takes welding
itself. Nesting and the cutting file are `cad-to-cut`.

## Rules

1. **Pick the process by thickness, heat and hole size.** Waterjet leaves no heat-affected zone
   (HAZ); laser the narrowest, then plasma; oxyfuel puts in the most heat and cuts the thickest
   plate. Plan plasma to the machine's production pierce rating, not its severance rating.
2. **Treat a thermal-cut edge on quenched-and-tempered plate as two zones:** a re-quenched skin
   harder than the plate (fact `cut-edge-requench`), then a softer tempered band holding the
   tensile stress where cracks start. Use the mill's HAZ width, not a plasma maker's figure for
   mild steel (fact `cut-hyp-haz`).
3. **Remove the hard edge before it is bent or welded.** Grind a cut edge that will be cold
   formed, as Dillinger requires, and round it. Before welding, grind off the oxide or nitride
   layer (fact `cut-weld-oxide`); Bisalloy grinds deeper (fact `cut-weld-grind`). Mill a
   gas-cut edge below its hard layer (fact `cut-mill-gas-edge`).
4. **Preheat thick AR plate for oxyfuel by the mill's table** for that brand, grade and
   thickness, never past its maximum, which softens the plate. Heat through and measure on the
   side opposite the heat. Oxygen plasma on thick plate may need the same preheat; laser and
   nitrogen plasma never get it, since it spoils the edge (SSAB).
5. **Assume delayed edge cracking until the mill's rules are met.** Cracks appear long after the
   cut (fact `cut-crack-delay`), so inspect later. Postheat promptly (fact `cut-postheat-start`),
   cool slowly with warm parts stacked under an insulating blanket, and never quench a cut part.
   Slow cutting is the mills' fallback, not a cure.
6. **Shape the cut path to lower stress.** Round inside corners, loop around outside corners,
   keep the part joined to the plate as long as possible, and end with a clean cut before
   stopping overnight. Never return a plate to stock with a notch. Beveled edges crack more
   readily than square ones.
7. **Keep small parts and narrow strips from tempering through** (fact
   `cut-small-part-softening`). Check a part's temperature after cutting against the mill's
   maximum. Prefer waterjet, then laser or plasma; cool rather than preheat; cut a long strip on
   both sides with edge scrap left.
8. **Shear and punch AR plate only where the mill allows it** (fact `cut-shear-limit`). Bisalloy
   recommends neither for its 400-class and harder wear grades.
9. **Size plasma holes to the plate:** no smaller than the thickness (fact `cut-hole-ratio`).
   Below the small-hole limit (fact `cut-small-hole`), use the maker's hole technique or True
   Hole within its limits (fact `cut-true-hole`). No mill publishes a minimum hole or bridge for
   AR plate; drilling smaller holes is inference, so say so. Thermally cut bolt holes in
   structural work follow AISC 360 Section M2.5, which permits them within roughness and gouge
   limits.
10. **Grade cut quality by a named standard.** ISO 9013 (fact `cut-iso9013-current`) grades a
    thermal cut by perpendicularity range, roughness range and tolerance class; put the full
    designation on the drawing. AWS C4.6M adopts an older edition (fact `cut-c46m-adopts`); AWS
    C4.1 and its gauge describe oxygen cuts only. A clockwise-swirl plasma torch leaves the right
    side of the kerf squarer, so cut outside profiles clockwise and holes counterclockwise.
11. **Drill, tap and mill AR plate with carbide, a rigid setup and the mill's data.** HSS only
    within its limit (fact `cut-hss-limit`). Clamp on metal supports, keep the drill short, use
    coolant, and ease the feed off a moment before breakthrough. Use coated four-flute taps where
    the mill allows, and thread-mill the hardest grades (fact `cut-thread-mill`).
12. **Ventilate when cutting galvanized plate** (fact `zinc-indoors`).

## Mistakes

- **Bending or welding over the as-cut edge.** The hard skin cracks in the bend, and the oxide
  layer contaminates the weld. Grind first.
- **Declaring a part crack-free at the table.** Delayed cracks appear from 48 hours to weeks later.
  Inspect after the mill's delay, and keep the preheat and postheat records.
- **Preheating laser or nitrogen-plasma cuts "to be safe".** It spoils the edge. Preheat
  belongs to oxyfuel and oxygen plasma.
- **Citing one mill's preheat table for another mill's plate.** Thresholds and maximums differ by
  brand; an AI assistant often recalls one mill's table as a general rule.
- **Stating a plasma HAZ under a millimeter for AR plate.** That is a plasma maker's figure for
  mild steel; the mill's hardness-affected zone on its plate is wider.
- **Calling out AWS C4.1 for a plasma or laser edge.** It describes oxygen cuts. Use ISO 9013, or
  AWS C4.6M where a US standard is required.
- **Quoting feeds and speeds from memory.** They vary by grade, tool and setup; read the tables.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Edge prep | A bent or welded AR part with no grind step on the router | `GAP` | Add it, citing the mill |
| Oxyfuel preheat | Thick AR plate cut by oxyfuel with no preheat or slow-speed record | `GAP` | Use the mill's table for that grade and thickness |
| Delayed-crack inspection | Final inspection of thick AR parts on the day of cutting | `DRIFT` | Inspect after the mill's delay |
| Small parts | Screen plates or strips oxyfuel cut from thick AR plate | `GAP` | Move to waterjet, laser or plasma; check part temperature |
| Plasma holes | Plasma holes smaller than the plate is thick, no technique named | `GAP` | Drill, or use a named small-hole process |
| Cut-quality callout | A tolerance with no standard, or AWS C4.1 on a plasma edge | `DRIFT` | Name ISO 9013 with its full designation |
| Shearing or punching AR | Sheared AR plate thicker or harder than the mill allows | `GAP` | Cut thermally or by waterjet |
| Machining data | Feeds and speeds with no source | `DRIFT` | Cite the mill's or tool maker's table |

## Why

### Remove the hard edge before bending or welding

- **The advice:** grind a thermally cut edge on quenched-and-tempered plate before it is bent,
  welded or machined to size.
- **The reason:** the re-quenched skin is harder and less ductile than the plate, and the band
  behind it carries tensile stress, so a bend or weld starts its crack there.
- **What others do, and why:** some bend thin laser-cut plate as cut, since its zone is narrow;
  Bisalloy asks to be consulted on forming near laser-cut features.
- **What it costs:** a grinding step and some width on each edge.
- **When to choose differently:** a waterjet edge has no HAZ to remove.

### Follow the mill's preheat, postheat and cooling rules

- **The advice:** preheat by the mill's table, postheat within its limit, cool slowly.
- **The reason:** hydrogen, alloy content and edge stress crack the edge after the part has left
  the table; heat lets the hydrogen out and lowers the stress.
- **What others do, and why:** shops with no furnace cut slowly instead; SSAB accepts that only
  as a substitute and does not guarantee it.
- **What it costs:** heating time, fuel or power, and floor space for cooling.
- **When to choose differently:** below the mill's threshold thickness, or with nitrogen plasma,
  laser or waterjet. SSAB doesn't say for air plasma.

### Keep heat out of small parts

- **The advice:** cut small parts and strips by the coolest process available.
- **The reason:** a small part can't shed the cutting heat and tempers through, losing the
  hardness it was bought for.
- **What others do, and why:** some cut submerged; SSAB says a soft edge zone still forms, and
  preheat is then impossible.
- **What it costs:** waterjet is slow, and laser is limited in thickness.
- **When to choose differently:** thinner plate, below the mill's thickness for the rule.

### Holes no smaller than the thickness

- **The advice:** plasma-cut holes at least as large as the plate is thick; drill smaller ones.
- **The reason:** smaller plasma holes taper and go out of round, and in AR plate the hole wall
  is the hard, stressed cut edge.
- **What others do, and why:** shops with True Hole cut smaller holes in mild steel.
- **What it costs:** a drilling step.
- **When to choose differently:** mild steel on a True Hole system, within its limits.

### Carbide, rigid setup, the mill's data

- **The advice:** machine AR plate with carbide on a rigid machine, with coolant.
- **The reason:** hard plate wears HSS edges fast, and flex snaps drill tips at breakthrough.
- **What others do, and why:** shops on radial drills use cobalt HSS, which SSAB allows on
  unstable machines within its hardness limit.
- **What it costs:** tooling price.
- **When to choose differently:** a few holes in softer AR plate, with cobalt HSS.

## Facts

Mill and maker figures, each named elsewhere by its ID. Checked 2026-12-07.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cut-edge-requench` | Hardox's outer 1 to 2 mm (0.04 to 0.08 in) of cut edge re-quenches harder than the plate | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "The outer part of the HAZ, located approximately 1-2 mm (0.039-0.079”) from the cut edge" | 2026-12-07 | 2027-12-07 |
| `cut-hyp-haz` | Hypertherm's plasma HAZ: typically under 0.25 mm (0.010 in) | [Hypertherm](https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/) | "Narrow heat-affected zone, typically less than 0.25 mm" | 2026-12-07 | 2027-06-07 |
| `cut-weld-oxide` | A thermal-cut Hardox joint carries up to about 0.2 mm (0.008 in) of oxide or nitride, removed before welding | [SSAB 103](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "an oxide or nitride layer up to approximately 0.2 mm (0.0079'') thick may be present" | 2026-12-07 | 2027-12-07 |
| `cut-weld-grind` | Bisalloy grinds 1 to 2 mm (0.04 to 0.08 in) off flame-cut surfaces before welding | [Bisalloy](https://www.bisalloy.com/app/uploads/sites/8/2025/09/20251009_bisalloy-technical-guide-update-v6.pdf) | "Remove 1 - 2mm from flame-cut or gouged surfaces by grinding" | 2026-12-07 | 2027-12-07 |
| `cut-mill-gas-edge` | SSAB mills gas-cut edges at least 2 mm (0.08 in) deep | [SSAB 104](https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf) | "The depth of cut with milling gas-cut edges should be at least 2 mm" | 2026-12-07 | 2027-12-07 |
| `cut-crack-delay` | Hardox cut-edge cracks show 48 hours to weeks after cutting | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "they will become visible between 48 hours and up to several weeks after the cutting" | 2026-12-07 | 2027-12-07 |
| `cut-postheat-start` | SSAB postheat starts within 60 minutes of the cut's start | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "should be as short as possible, and never exceed 60 minutes" | 2026-12-07 | 2027-12-07 |
| `cut-small-part-softening` | Oxyfuel cuts under 200 mm (7.9 in) apart on Hardox from 30 mm (1.18 in) can soften the whole part | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "if the distance between two cuts is less than 200 mm (7.874”)" | 2026-12-07 | 2027-12-07 |
| `cut-shear-limit` | SSAB shears and punches only Hardox 400 and 450, to 10 mm (0.39 in) | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "are limited to Hardox® 400 and Hardox® 450 up to 10 mm (0.394”) in plate thickness" | 2026-12-07 | 2027-12-07 |
| `cut-hole-ratio` | Plasma holes: diameter at least the thickness | [Hypertherm](https://www.hypertherm.com/resources/faqs/how-can-i-cut-better-holes/) | "The general rule is to use a one-to-one thickness-to-hole ratio." | 2026-12-07 | 2027-06-07 |
| `cut-small-hole` | A small plasma hole is under 1.5 times the thickness | [Hypertherm](https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/hole-quality/) | "any hole whose diameter is less than 1.5 times the material thickness" | 2026-12-07 | 2027-06-07 |
| `cut-true-hole` | True Hole: mild steel to 25 mm (1 in) at 300 A (fact `cutset-true-hole-rows` has more), holes 2 to 1 times the thickness | [Hypertherm](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/) | "diameter-to-material thickness ratio ranges from 2:1 to 1:1" | 2026-12-07 | 2027-06-07 |
| `cut-iso9013-current` | ISO 9013:2017, with Amendment 1:2024, is current | [SIS](https://www.sis.se/en/produkter/manufacturing-engineering/welding-brazing-and-soldering/welding-processes/iso-90132017amd-12024/) | "ISO 9013:2017/Amd 1:2024" and "quality tolerances — Amendment 1 Status: Valid" | 2026-12-26 | 2027-12-26 |
| `cut-c46m-adopts` | AWS C4.6M is the US adoption of ISO 9013:2002 | [AWS](https://pubs.aws.org/p/1158/c46m2006r2012iso-90132002-idt-thermal-cutting-classification-of-thermal-cuts-geometric-product-specification-and-quality-tolerances) | "This is the U.S. national adoption of ISO 9013:2002" | 2026-12-07 | 2027-12-07 |
| `cut-hss-limit` | SSAB limits HSS drills to unstable machines and 500 HBW | [SSAB 104](https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf) | "HSS drills are only suitable up to 500 Brinell" | 2026-12-07 | 2027-12-07 |
| `cut-thread-mill` | SSAB thread-mills Hardox 550 and harder | [SSAB 104](https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf) | "Requires thread milling from Hardox® 550 to Hardox® Extreme." | 2026-12-07 | 2027-12-07 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| SSAB's Hardox cutting, machining, welding and bending brochures | Edges, preheat, cracking, softening, machining | Copyright SSAB; own words, short quotes |
| Dillinger's DILLIDUR cutting module | Grinding before forming, small parts, strips | Copyright Dillinger; own words, short quotes |
| Bisalloy's technical guide | Grinding before welding, shearing, quenching | Copyright Bisalloy; own words, short quotes |
| Hypertherm's support pages | Holes, bevel, HAZ, True Hole | Copyright Hypertherm; own words, short quotes |
| SIS and AWS publication pages | Editions and scope of ISO 9013, AWS C4.1 and C4.6M | Copyright each; named, page text quoted |
| [AISC 360](https://www.aisc.org/aisc/publications/current-standards/aisc-360) | Thermally cut bolt holes | Copyright AISC; named, stated in our own words |
| OSHA 1910.252, by fact `zinc-indoors` | Zinc-coated cutting | US federal work, public domain |
