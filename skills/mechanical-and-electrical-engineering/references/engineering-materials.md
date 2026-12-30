# Engineering materials

Read this for picking a metal, plastic, rubber or ceramic, or finding out why one let you down: heat
treatment, hardenability, stainless and aluminum traps, wear, corrosion pairs, data sheets,
certificates, hardness numbers, coatings and printed parts.

It builds on `statics-and-strength` (stress and stiffness), `heat-transfer` (cooling rates),
`probability-and-statistics` and school chemistry. `fatigue-and-fracture` takes cracks,
`machine-design` the part. In `manufacturing`, `structural-and-wear-plate` holds plate grades,
`tool-steel-tooling` tool steels, `welding-procedures` preheat, `wear-surfacing` hard overlays and
`plastics-forming` molding. Measured data belongs to `property-data`.

## Rules

1. **Some material jobs hurt people.** Grinding stainless, silica or beryllium copper needs dust
   control and a respirator program. Heating PVC or PTFE gives off toxic gas. Quench oil burns. Read
   the safety data sheet first, and have a trained person do it.
2. **Name what the part must do, then the thing that will kill it,** then the material. Most wrong
   picks pass on strength and die of wear, corrosion, heat, creep or a weld.
3. **Structure sets strength, not stiffness.** No heat treatment moves steel's 205 GPa enough to
   matter. A phase diagram shows slow cooling only; a quench follows the transformation diagram for
   that grade.

### Data and certificates

4. **"Typical" is not a promise.** Half the stock may fall below it, and one wear-plate maker prints
   "not guaranteed" by its yield (fact `emt-typical`). Design to a specified minimum.
5. **Know the basis.** An A-basis value is the lower of the specification minimum and the value 99%
   of stock beats, with 95% confidence (fact `emt-basis`). B-basis is 90%, for structure with a
   second load path.
6. **A certificate speaks for its test piece:** that heat, thickness, direction and condition.
   Welding, bending or flame cutting ends it there. Match heat numbers to the metal, since a
   certificate with no match proves nothing.
7. **Don't convert hardness and call it a measurement.** No general conversion is exact (fact
   `emt-convert`), and the steel tables don't hold for cold-worked stainless, manganese steel or
   nickel alloys. State the scale used and say "converted".

### Steel

8. **Carbon sets how hard; alloy sets how deep** (fact `emt-carbon`). If a thick part is soft in the
   middle, more carbon only cracks it. Pick more hardenability, from the Jominy curve at the cooling
   rate of that depth.
9. **Temper what you quench (never wear plate), not by hardness alone.** Two ranges ruin toughness
   and don't show in hardness: tempering quenched alloy steel at 250 to 450 °C (fact `emt-temper`),
   and slow cooling through 350 to 550 °C after a higher temper. The first is cured by hardening
   again or tempering outside it; the second, by reheating above 600 °C and cooling fast.
10. **A carbon equivalent warns of weld cracking. It doesn't set a preheat alone:** thickness,
    hydrogen and restraint count too.

### Stainless, aluminum, iron and copper

11. **316L doesn't cure chloride stress cracking.** Low carbon stops sensitizing, which is attack
    along grain edges beside welds. Branched cracks across grains, under salt and warmth, are a
    different fault, and 316L has cracked that way at 50 °C (fact `emt-chloride`). 304 has at 26 to
    32 °C in pool-hall air, so no temperature is safe (`chemistry-and-corrosion`). Cut stress or
    heat; duplex resists better.
12. **Duplex has two forbidden ranges.** 700 to 1,000 °C forms brittle sigma phase in minutes, so
    never stress-relieve it: solution anneal and water quench (fact `emt-sigma`). From 300 to 525 °C
    it slowly embrittles (fact `emt-475`), so codes stop at 250 to 315 °C.
13. **A weld costs 6061-T6 40% tensile, 60% yield** (fact `emt-weld`), 25 mm each side. Aging
    the whole part again restores little without a new solution heat treatment. Put welds where
    stress is low.
14. **Gray iron is weak in tension and bad at impact, but damps and wears well.** Ductile iron bends
    first. White iron resists scratching and shatters. Don't weld any of them as if they were steel.
15. **Zinc-rich brass loses zinc in water** (fact `emt-brass`), **and stressed brass cracks in
    ammonia.** Use low-zinc or inhibited alloys.

### Plastics, rubber, ceramics and composites

16. **Ask at what temperature, for how long, and how wet.** Creep at a year may leave a third of the
    data-sheet modulus. Nylon 66 grows 0.6% at half humidity and 2.6% soaked (fact `emt-nylon`).
17. **Leave plastic room to grow.** Unfilled, it expands 5 to 11 times as much as steel, and UHMW
    polyethylene about 17 times. Hold it at one point and slot the rest. Carbon black or a
    stabilizer stops sunlight, not heat or ozone.
18. **Pick rubber by fluid first, then temperature.** Nitrile takes oil and hates ozone; EPDM is the
    reverse. The squeeze you design in relaxes away, so a warm seal leaks when it cools.
19. **Ceramics have no one strength.** They break from the worst flaw, so big parts are weaker. Keep
    them in compression. Composites are weak across the fibers, and damage inside may not show.

### Wear, corrosion and coatings

20. **Look at the surface before choosing something harder.** Scratches: hardness. Craters at steep
    angles: toughness or rubber. Torn metal between two parts: a different pair, or grease. Pits:
    corrosion.
21. **Against quartz, 500 HBW isn't a new regime.** Quartz is about 1,070 HV (fact `emt-quartz`),
    2.5 times 400 HBW plate and 2.0 times 500. Both get cut. Rock with little quartz, such as clean
    limestone, gains more. Granite holds quartz, so treat it as quartz. Run a trial.
22. **In a galvanic pair, fear the small anode.** The baser metal loses, and a small one beside a
    big noble one goes fast (fact `emt-galvanic`). Coat the noble one, or both, never the anode
    alone.
23. **A printed metal part isn't its bar-stock grade.** As-built skin on nickel alloy 718 gave the
    same life at only two thirds of the ground stress (fact `emt-printed`). Machine what's loaded,
    and test pieces built the same way.

### Which test, and what it shows

| Test | Shows | Doesn't show |
|---|---|---|
| Tensile | Yield, strength, ductility | Toughness, life, weld zone |
| Hardness | Heat treatment, evenness | Embrittlement, toughness |
| Charpy | Brittle or tough at a temperature | A design stress |
| Handheld X-ray | Alloy family | Carbon, so not 304 from 304L |
| Etched section | Grain, case depth, weld, sigma | Strength |
| Magnetic particle, dye | Surface cracks | Anything deep; dye needs it open |
| Hole drilling, X-ray diffraction | Residual stress near the surface | Stress deep inside |

### Worked examples

Each was solved two ways. The numbers are made up.

- **0.30% carbon steel, slowly cooled.** By the lever rule, pearlite is (0.30 − 0.022) ÷ (0.76 −
  0.022) = 37.7% and ferrite 62.3%. Put the carbon back together: 0.30%. Quenched fully, it can
  reach about 50 HRC, and no alloy raises that.
- **A lighter panel, equally stiff.** Mass goes as density ÷ E^(1/3). Against steel, 6061 needs 1.44
  times the thickness at 0.49 of the mass; a glass laminate of 20 GPa, 2.17 times at 0.51. E ÷
  density is the index for a tie rod, and it calls steel and aluminum equal.
- **A 200 mm nylon pad between steel stops.** Half humidity adds 1.2 mm, a 30 °C rise 0.48 mm,
  soaking 5.2 mm. A 1 mm gap jams on damp alone.

```python
def panel(e_gpa: float, rho: float) -> tuple[float, float]:
    """Thickness and mass against a steel panel of equal bending stiffness."""
    thick = (205 / e_gpa) ** (1 / 3)
    return thick, thick * rho / 7850

def index(e_gpa: float, rho: float) -> float:
    return e_gpa ** (1 / 3) / rho

for e_gpa, rho, t_want, m_want in ((69, 2700, 1.44, 0.49), (20, 1850, 2.17, 0.51)):
    thick, mass = panel(e_gpa, rho)
    assert abs(e_gpa * thick**3 - 205) < 1e-9  # equal stiffness
    assert abs(mass - index(205, 7850) / index(e_gpa, rho)) < 1e-12
    assert abs(thick - t_want) < 0.005 and abs(mass - m_want) < 0.005

pearlite = (0.30 - 0.022) / (0.76 - 0.022)
assert abs(pearlite - 0.377) < 0.001
assert abs(pearlite * 0.76 + (1 - pearlite) * 0.022 - 0.30) < 1e-12
```

### Second checks

- What did the last one die of? A stronger grade that dies the same way isn't an answer.
- Can you buy it, cut it, join it and get it again in this thickness?

## Mistakes

- Calling any crack in stainless "sensitization".
- Stress-relieving duplex at a carbon-steel temperature.
- Ordering by trade name with no standard, grade and condition.
- Reading a magnet as an alloy test: cold-worked 304 sticks a little.
- Using short-term plastic strength for a load that stays on.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety part | Chloride, hydrogen or cold risk with no named check | `BLOCKER` | Qualified materials engineer |
| Weld strength | Parent strength used at an aluminum weld | `BLOCKER` | Use the as-welded minimum |
| Values | "Typical" used in a strength check | `GAP` | Specified minimum, or test |
| Temper | Alloy steel tempered at 250 to 450 °C | `GAP` | Charpy test, or change the temper |
| Plastics | No time, temperature or humidity given | `GAP` | Long-term data at service conditions |
| Hardness | Converted number shown as measured | `DRIFT` | Give the scale; say converted |

## Why

### Ask what killed it before asking for stronger

- **The advice:** find the failure mode, then rank materials by that property.
- **The reason:** strength rarely helps against corrosion, wear, stiffness or heat, and it often
  costs toughness and welding.
- **What others do, and why:** go up a grade, since it's quick and easy to defend.
- **What it costs:** a lab look, often less than the second failed part.
- **When to choose differently:** a plain overload with a clean, stretched break does want strength.

### Use minimums, not typical values

- **The advice:** take the specified minimum, and test when nothing guarantees one.
- **The reason:** the weakest piece in the stack fails, not the average one.
- **What others do, and why:** use the bold number on the data sheet, because it's there.
- **What it costs:** a heavier part, or a test charge.
- **When to choose differently:** for comparing grades, or predicting a real part's behavior,
  typical is right.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `emt-typical` | A maker marks yield as typical only | [SSAB, Hardox 400](https://www.ssab.com/en-us/products/brands/hardox/products/hardox-400) | "Typical yield strength ( ksi MPa ), not guaranteed" | 2026-12-29 | 2027-12-29 |
| `emt-basis` | How an A-basis value is set | [MMPDS overview](https://www.mmpds.org/wp-content/uploads/2025/05/Slick-Sheet_884_Metallic-Materials-Properties-Development-and-Standardization-MMPDS.pdf) | "A-Basis = the lower of the specification minimum or T99 value" | 2026-12-29 | 2027-12-29 |
| `emt-convert` | Hardness scales don't convert exactly | [NIST SP 960-5](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication960-5.pdf) | "Converted data is never as accurate as the original measurement" | 2026-12-29 | 2028-12-29 |
| `emt-carbon` | Carbon alone sets top hardness | [NBS Monograph 88](https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph88.pdf) | "the maximum hardness is a function of carbon content only" | 2026-12-29 | 2028-12-29 |
| `emt-temper` | The one-step embrittling range | [Horn and Ritchie, 1978](https://www2.lbl.gov/ritchie/Library/PDF/1978_Horn_MetTransA_MechanismsOfTemperedMartensite.pdf) | "tempering as-quenched alloy steels in the range 250 to 450" | 2026-12-29 | 2028-12-29 |
| `emt-chloride` | 316L cracked under salt droplets at 50 °C | [Sandia review](https://www.osti.gov/pages/servlets/purl/1882883) | "droplets at 50 °C and 30 % RH, Ornek33 observed SCC" | 2026-12-29 | 2028-12-29 |
| `emt-sigma` | Quench past the sigma range | [IMOA duplex guide](https://www.imoa.info/download_files/stainless-steel/Duplex_Stainless_Steel_3rd_Edition.pdf) | "be avoided by water quenching the steel as rapidly as possible from the solution annealing temperature" | 2026-12-29 | 2028-12-29 |
| `emt-475` | Duplex isn't for long hot service | [IMOA duplex guide](https://www.imoa.info/download_files/stainless-steel/Duplex_Stainless_Steel_3rd_Edition.pdf) | "Because of the danger of 475°C (885°F) embrittlement of the ferritic phase" | 2026-12-29 | 2028-12-29 |
| `emt-weld` | Welded 6061-T6 minimums: 24 ksi tensile, 15 yield; 11 over 0.375 in with 4043 | [Aluminum Association, 2015 errata](https://www.aluminum.org/sites/default/files/2021-10/ADM2015Errata%239.pdf) | "F tyw = 15 k/in" | 2026-12-29 | 2028-12-29 |
| `emt-brass` | A Muntz metal bolt lost zinc where stress was highest | [Bureau of Standards T103](https://nvlpubs.nist.gov/nistpubs/nbstechnologic/nbstechnologicpaperT103.pdf) | "appears to have become dezincified in the region of greatest stress" | 2026-12-29 | 2028-12-29 |
| `emt-nylon` | How much nylon 66 grows | [DuPont design guide](https://formerra.com/sites/default/files/2021-07/minlon-and-zytel-design-info.pdf) | "increases dimensions of 66 nylons by 0,6% at 50% RH and about 2,6% at 100% RH" | 2026-12-29 | 2028-12-29 |
| `emt-quartz` | Quartz is harder than wear plate | [SSAB, abrasives](https://www.ssab.com/en/support/how-to-design/wear-design/wear-design/introduction-to-wear/properties-of-abrasives) | "Quartz 7.0 1070" | 2026-12-29 | 2028-12-29 |
| `emt-galvanic` | Small anode, large cathode is worst | [NIH technical bulletin](https://orf.od.nih.gov/TechnicalResources/Documents/Technical%20Bulletins/26TB/Galvanic%20Corrosion%20in%20Design%20and%20Construction%20-%20June%202026%20TB_508.pdf) | "a small anode coupled to a large cathode significantly increases corrosion current density" | 2026-12-29 | 2028-12-29 |
| `emt-printed` | As-built skin costs a third of the stress | [NASA, alloy 718](https://ntrs.nasa.gov/api/citations/20160006998/downloads/20160006998.pdf) | "a maximum stress of 2/3 of the stress for LSG can be expected to produce a similar life" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, NBS, NASA, NIH and Sandia documents | Hardness, steel, printing, corrosion | US government work |
| SSAB, DuPont, IMOA, MMPDS, Aluminum Association, Horn and Ritchie | Grades, plastics, duplex, tempering | Read free; short quotes |

Not read: ASTM or ISO standards. Rules with no fact are common practice or my judgment. No materials
engineer has reviewed this.
