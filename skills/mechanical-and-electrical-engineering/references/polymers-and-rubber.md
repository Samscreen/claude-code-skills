# Polymers and rubber

Read this for choosing, sizing and trusting plastics, rubber, cast urethane and adhesives: creep,
temperature, hardness, pad stiffness, seal and storage life, chemical charts, mixing ratios, unknown
plastics, burns and isocyanates.

It builds on `chemistry-and-corrosion` (moles, Arrhenius), `statics-and-strength` (stress, strain)
and `heat-transfer`; `friction-and-wear` has wear rates. In `manufacturing`, `plastics-forming`
bends and welds plastic, `screen-media` picks urethane screens, and `shop-safety-program` holds the
law.

## Rules

### The basics

- **Polymers are long chains.** In a **thermoplastic** (PE, PP, PVC, nylon, hot melt) the chains
  only tangle, so it melts and can be reshaped. In a **thermoset** (cured rubber, cast urethane,
  epoxy) bonds tie them together, so it never melts: it chars.
- **Glass transition, Tg:** below it a polymer is glassy, above it leathery or rubbery. Rubber works
  above its Tg, and hard clear plastics below. Crystals (PE, PP, nylon) hold stiffness above Tg
  until they melt.
- **Time counts as well as load.** Held load gives **creep**; held stretch gives **stress
  relaxation**. Heat speeds both, so a datasheet modulus is a one-minute, room-temperature number.
- **Rubber hardly changes volume.** It has to bulge, or it's stiff.
- **Hardness** is a dent depth: Shore A for rubber, D for hard grades. They overlap near 95A.

### Safety first

1. **Isocyanates (urethane, some adhesives, foams, paints) can end a career.** Lungs and skin can
   both sensitize you (fact `plr-sensitize`), and then a trace can bring on asthma, sometimes fatal.
   You can't smell it in time. Use local exhaust, gloves, and the respirator an industrial hygienist
   picks. Anyone with a tight chest stops until an occupational doctor clears them. Cured parts are
   fine to handle; hot-cutting or burning them can free isocyanates and hydrogen cyanide (fact
   `plr-hotcut`).
2. **Train people before they touch it.** US employers must, on every hazardous chemical, before the
   first job (29 CFR 1910.1200), and MDI and TDI may never pass 0.02 ppm in air (29 CFR 1910.1000).
   The EU adds its own course every five years for products at or over 0.1% (fact `plr-train`).
   Under 0.1% you can skip the course, not the gloves.
3. **Hot melt burns keep burning because the glue holds heat and sticks.** Hold it under cool
   running water for 20 minutes, never ice, and don't wipe or pull the glue off (fact `plr-burn`).
   Then get medical care. Wear heat-rated gloves, sleeves and a face shield, and bleed off pressure
   before opening a hose.
4. **Never burn an unknown plastic to name it.** PVC gives hydrogen chloride, as it does when
   overheated in forming (see `plastics-forming`), and PTFE toxic fumes. Sort by density, then ask a
   lab for an infrared scan. Density can't separate PVC from PET: both sit near 1.38 g/mL (fact
   `plr-density`). PE and PP float in water. Treat a charred FKM or PTFE seal as if it held
   hydrofluoric acid: gloves on, bag it.
5. **MOCA, a urethane curative, is a known human carcinogen that soaks in through skin** (fact
   `plr-moca`). Enclose it, glove up, wipe-test benches and urine-test users, as California does
   (Title 8, section 5215), or choose another. Never mix peroxide and accelerator neat: they can
   explode.

### Stiffness and time

6. **Hardness ranks; it doesn't measure.** Gent's formula came within about 13% of tests on
   silicone, nitrile and urethane from 45 to 83A, then read 40% low at 90A (fact `plr-gent`; I read
   the figures off its plot). The other common formula, a log-linear fit, ran 1.4 to 2 times high.
   Going 60A to 90A multiplies stiffness six to ten times, not one and a half. It doesn't rank wear.
   For a spring or pad, ask for a load-deflection curve.
7. **A pad's shape beats its hardness.** Shape factor S = loaded area ÷ area free to bulge. For
   bonded pads Lindley's formula is E·(1 + 2kS²), with k about 0.5 to 0.9, less for harder rubber.
   Halve the thickness and the compression modulus rises (fact `plr-shape`), three to four times as
   worked below; the shear modulus doesn't move. Lubricated or loose faces slip and lose it.
8. **Expect hand formulas for pads to miss.** In a bridge-pad test at 61A, on pads a quarter as
   thick as they were wide, after five loadings, estimating from hardness came out a third under the
   measured stiffness. Theory from measured shear stiffness ran 3 to 21% high (my arithmetic).
9. **Time-temperature shift works above Tg, in one phase.** The WLF equation holds from Tg to about
   100 °C over (fact `plr-wlf`). Don't use it across a melting point, and use your material's
   constants: 17.4 and 51.6 are averages.
10. **Cyclic load cooks thick parts from inside.** Heat made goes as strain squared × frequency ×
    loss; core rise also goes as thickness squared. Go thinner or wider, choose a low-hysteresis
    grade and measure the core.

### Choosing

11. **Start from what kills it, then stiffness, then wear.** The limits are two seal makers' figures
    for dry air (fact `plr-heat`); long life needs less.

    | Family | Good with | Killed by | Up to, °C |
    |---|---|---|---|
    | Natural rubber | Tearing, impact, wet abrasion | Oil, ozone | 70 to 110 |
    | Nitrile | Oil, fuel | Ozone, sun, ketones | 120 |
    | Neoprene | Weather, some oil | Fuels, ketones | 110 |
    | EPDM | Steam, weather, glycol brake fluid (DOT 3, 4) | Any petroleum oil | 120 to 150 |
    | Silicone | Heat, cold | Tearing, steam, abrasion | 200 to 230 |
    | FKM | Hot oil, many chemicals | Amines, ketones, some steam | 205 to 230 |
    | Urethane, polyester | Oil, cutting, sliding wear | Hot water, humidity, acid, alkali | 80 |
    | Urethane, polyether | Water, impact, low heat build-up | Hot oil, strong acids, solvents | 80 |

12. **Warm and wet means polyether urethane** (fact `plr-ether`). Polyester hydrolyzes: it goes
    soft, then cheesy. Neither lasts in steam.
13. **A chart rating is a screen for "no," never proof of "yes."** Many are for 70 °F (fact
    `plr-chart`), with no stress, no mixture and no time. Soak the real compound in the real fluid
    at the hottest temperature, then weigh and measure. Stressed plastic can crack in a fluid rated
    A.
14. **Black, thick and shaded lasts outdoors.** Sun attacks PP and PE, and carbon black is the
    cheapest cure. It doesn't stop ozone, which cracks stretched rubber: use EPDM, or keep the part
    unstretched and away from motors.
15. **Recycled content varies by lot.** Keep it out of guards, lifting and pressure parts.

### Making and joining

16. **Weigh urethane on equivalents, and count the water.** Water eats isocyanate and makes gas, so
    parts foam and cure soft. Dry the polyol, molds and fillers; MDI systems suffer most. Start at
    the prepolymer maker's curative figure, often about 95% of theory (shop practice), and change it
    only on test results. Full strength takes days: don't load early.
17. **Most bonds to steel fail from preparation** (shop practice). Degrease, blast with clean sharp
    grit, degrease again, let it dry, prime at once by the adhesive maker's sheet, and keep bare
    hands off. Then read the break: bare metal means preparation; a split in the layers means dirt,
    poor drying, mismatch or cure; torn rubber means the bond was fine. Never trust a bond alone to
    hold a load over people.
18. **Hot melts creep and soften well under their melt point.** Moisture-cured ones don't remelt,
    but hold isocyanate. Load any glue in shear, not peel.

### How long it lasts

19. **Don't quote a life from one hot test.** Arrhenius lines often bend at low temperature (fact
    `plr-bend`). A butyl seal forecast at 150 years became about 16 with better tests, and field
    parts agreed (fact `plr-butyl`). Hot ovens starve thick samples of oxygen, so only the skin
    ages. Use three temperatures, thin samples and a cool check.
20. **Compression set measures lost springback, not leakage.** Compare it only at one time,
    temperature and squeeze.
21. **Shelf life is a policy, not a property.** One seller lists nitrile at 15 years (fact
    `plr-shelf`), an older chart 5. Store cool, dark, dry, unstretched, away from motors. First in,
    first out, by cure date.

### Which life method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| WLF shift | Creep near and above Tg | Below Tg, crystals melting, aging |
| Arrhenius aging | Heat aging in air | Curved plot, thick samples, new failure mode |
| Doubling per 10 °C | Quick sense only | Activation energy isn't near 53 kJ/mol |

### Worked examples

Each is solved two ways, with made-up numbers.

- **A bonded 60A pad, 200 × 200 mm, goes from 20 to 10 mm thick.** S goes 2.5 to 5. At k = 0.57
  Lindley's bracket goes 8.1 to 29.5, so the modulus rises **3.6 times** and the spring 7.3. Gent
  and Meinecke's theory gives 3.8 for the ratio but nearly twice the stiffness for each pad, so
  trust the ratio, not the level. Rubber's own squeeze trims it to about 3.4.
- **A seal fails at 1,000 hours at 100 °C.** At 90 kJ/mol, 23 °C looks like **215 years**. If it's
  really 65, it's 26. So publish neither.
- **100 kg of polyol, hydroxyl number 56, with 0.1% water,** isocyanate equivalent weight 143, index
  103: 99.8 + 11.1 equivalents × 1.03 × 0.143 = **16.3 kg**. Ignore the water and you'd weigh 14.7,
  10% short. The water also makes 136 L of gas.

```python
from math import exp

R = 8.314  # J/(mol K)


def life(hours, hot_c, cool_c, kj):
    return hours * exp(kj * 1e3 / R * (1 / (cool_c + 273.15) - 1 / (hot_c + 273.15)))


def pad(shape, k=0.57):
    return 1 + 2 * k * shape**2


thin, thick = pad(5.0), pad(2.5)
assert abs(thin / thick - 3.63) < 0.01
theory = [1 + 0.141 * (200 / t) ** 2 for t in (10, 20)]  # Gent-Meinecke
assert 3.7 < theory[0] / theory[1] < 3.9 and theory[0] / thin > 1.9
bulk = [1 / (1 / (4.45 * f) + 1 / 1500) for f in (thin, thick)]  # MPa
assert 3.3 < bulk[0] / bulk[1] < 3.5
years = [life(1000, 100, 23, kj) / 8766 for kj in (90, 65)]
assert 214 < years[0] < 217 and 26 < years[1] < 27
hydroxyl, water = 100e3 * 56 / 56100, 2 * 100 / 18.015
assert abs((hydroxyl + water) * 1.03 * 0.143 - 16.34) < 0.01
assert abs(water / 2 * 24.465 - 135.8) < 0.1  # liters of CO2 at 25 C
```

### Second checks

- Are service and test on the same side of Tg?
- Does the part have room to bulge?

## Mistakes

- "Urethane" on a print with no ester or ether named.
- EPDM O-rings greased with petroleum jelly.
- A thicker pad to carry more load: it's softer.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Isocyanate | Mixing or spraying with no exhaust or health checks | `BLOCKER` | Rule 1 |
| Bond | Glue alone holding a load over people | `BLOCKER` | Mechanical retention |
| Unknown plastic | Burn test | `BLOCKER` | Rule 4 |
| Life | One hot test, one slope, a long number | `GAP` | Rule 19 |
| Fluid | A chart rating and no soak test | `GAP` | Rule 13 |
| Stock | No cure date on the bag | `DRIFT` | Date it |

## Why

### Ask for a curve, not a hardness

- **The advice:** buy pads and springs on load against deflection.
- **The reason:** the best formula is 40% out at 90A, and shape can outweigh hardness.
- **What others do, and why:** specify durometer, since anyone can check it.
- **What it costs:** a press test.
- **When to choose differently:** bumpers and covers.

### Distrust the long forecast

- **The advice:** give a tested life and a replacement date, not a century.
- **The reason:** a careful lab's forecast fell nearly ten times once it tested cooler.
- **What others do, and why:** one oven, because a cool test takes years.
- **What it costs:** months of oven time.
- **When to choose differently:** ranking.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `plr-sensitize` | Lungs and skin both sensitize | [NIOSH](https://archive.cdc.gov/www_cdc_gov/niosh/topics/isocyanates/default.html) | "There is evidence that both respiratory and dermal exposures can lead to sensitization." | 2026-12-29 | 2027-12-29 |
| `plr-train` | EU training; this is the UK's copy | [Regulation 2020/1149](https://www.legislation.gov.uk/eur/2020/1149/annex?view=plain) | "have successfully completed training on the safe use of diisocyanates prior to the use" | 2026-12-29 | 2027-12-29 |
| `plr-burn` | Burns, glue included | [NHS](https://www.nhs.uk/conditions/burns-and-scalds/treatment/) | "Hold the burn or scald under cool running water for 20 minutes" | 2026-12-29 | 2027-12-29 |
| `plr-hotcut` | Fumes from hot urethane | [American Chemistry Council](https://americanchemistry.com/content/download/4821/file/Polyurethane-and-Thermal-Degradation-Guidance.pdf) | "These chemicals may include carbon dioxide, carbon monoxide, nitrogen oxides, hydrogen cyanide, isocyanates" | 2026-12-29 | 2027-12-29 |
| `plr-moca` | MOCA's route in | [CAREX Canada](https://www.carexcanada.ca/?p=9626) | "The most important route of occupational exposure to MOCA is dermal absorption" | 2026-12-29 | 2027-12-29 |
| `plr-density` | PVC's density | [University of Akron](https://uakron.edu/polymer/agpa-k12outreach/lesson-plans/pdf/IdentifyingUnknownPolymersUsingDensityMeasurements-Worksheet.pdf) | "PVC (polyvinyl chloride): 1.38 g/ml" | 2026-12-29 | 2028-12-29 |
| `plr-gent` | Hardness formulas against tests | [Hoster and others, *Polymers* 2026, 18, 620](https://doi.org/10.3390/polym18050620) | "simplified analytical relations lose accuracy at low hardness values and in regimes dominated by large deformations" | 2026-12-29 | 2028-12-29 |
| `plr-shape` | Shape sets stiffness | [University of Texas 1304-2, 1995](https://library.ctr.utexas.edu/digitized/TexasArchive/phase1/1304-2-ctr.pdf) | "increased by raising the shape factor" | 2026-12-29 | 2028-12-29 |
| `plr-wlf` | Where WLF applies | [Roylance, MIT](https://web.mit.edu/course/3/3.11/www/modules/visco.pdf) | "equation at temperatures near or above the glass temperature" | 2026-12-29 | 2028-12-29 |
| `plr-ether` | MDI-ether systems in wet, warm places | [Covestro](https://solutions.covestro.com/-/media/covestro/solution-center/brochures/elastomers/elastomers-cast-pu-brochure.pdf) | "are necessary to prevent hydrolysis damage" | 2026-12-29 | 2027-12-29 |
| `plr-heat` | Urethane's range | [ERIKS handbook](https://o-ring.info/en/o-ring/technical%20handbook/06%20-%20eriks%20nv%20-%20o-ring%20technical%20handbook%20-%20basic%20elastomers.pdf) | "Over a temperature range of -40°C to +82°C (-40°F to +180°F)" | 2026-12-29 | 2027-12-29 |
| `plr-chart` | A chart's temperature | [Apple Rubber](https://www.applerubber.com/chemical-compatibility-guide/) | "All recommendations for 70°F temperature" | 2026-12-29 | 2027-12-29 |
| `plr-bend` | Hot-test lines bend | [Celina and Gillen, Sandia, 2017](https://www.osti.gov/servlets/purl/1361646) | "Arrhenius extrapolations bend to lower activation energies as aging temperatures are lowered" | 2026-12-29 | 2028-12-29 |
| `plr-butyl` | Forecast against field | [Celina and Gillen, Sandia, 2017](https://www.osti.gov/servlets/purl/1361646) | "quantitatively confirmed from actual field-aged results out to 22 years" | 2026-12-29 | 2028-12-29 |
| `plr-shelf` | Nitrile storage, one seller | [Marco Rubber](https://www.marcorubber.com/o-ring-shelf-life.htm) | "15 Years NBR Buna-N, HNBR, Chloroprene" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIOSH, Sandia | As cited | US government |
| Hoster and others | Hardness tests | CC BY |
| The rest | As cited; Apple Rubber's section 6 for heat limits | Short quotes |

Not read: ASTM and ISO test methods, and Gent's and Lindley's papers. Rules with no fact, and the
table's good and bad columns, are shop practice or my judgment. No licensed or academic expert has
reviewed this.
