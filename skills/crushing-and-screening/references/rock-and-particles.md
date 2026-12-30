# Rock and particles

Read this for the rock itself and how its size is measured: which rock is hard, strong or abrasive,
what Los Angeles loss, Mohs, work index and abrasion index predict, bulk density and swell, sieve
curves, P80, fineness modulus, stone sizes, sampling a belt or pile, and silica dust limits.

`crushing` uses these numbers to pick a machine, `screening-and-sizing` to size a screen,
`plant-flow-and-balance` to balance a plant, and `bulk-solids-handling` takes bins and flow.
`friction-and-wear` holds the wear laws and `screen-media` the cloth. It builds on
`probability-and-statistics`, `engineering-materials` and school chemistry.

## Rules

### The basics

- **Rock is a mix of minerals.** Igneous rock froze from melt: granite slowly, with coarse grains;
  basalt fast, with fine ones. Sedimentary rock settled or precipitated: limestone, dolomite,
  sandstone, shale. Metamorphic rock was cooked and squeezed: gneiss, quartzite, marble.
- **Two minerals to look for first.** Calcite, in limestone, is 3 on the Mohs scratch scale. Quartz
  is 7, scratches ordinary steel, and is the main silica that harms lungs. Feldspar, most of granite
  and much of basalt, is about 6.
- **Rock breaks in tension,** along grain edges, bedding and old cracks. Smaller pieces are
  stronger.
- **Percent passing** is the mass share finer than a sieve; **retained** is the rest. **P80** is the
  size 80% of the product passes, **F80** the same for the feed.

### Five numbers that aren't each other

1. **Ask what the number is for, then pick the test.**

| Number | What it measures | Good for | Stops at |
|---|---|---|---|
| Mohs | Which mineral scratches which | Spotting quartz | A rank, not a scale: 6 isn't twice 3 |
| Compressive strength | Load to break a core | Crushing force | Wear; cores skip the cracked parts |
| Los Angeles (LA) loss, % | Breakage by tumbling with steel balls | Accepting stone, dust in handling | Field life: not directly related (fact `rpt-la-field`) |
| Work index, kWh per ton | Energy to reduce size | Power | One test per size range: crushing and ball-mill values differ |
| Abrasion index (Ai) | Steel lost to the rock, grams | Liner and media wear | Impact breakage of liners, wet corrosion |

2. **A high LA loss doesn't mean soft on steel.** Typical granite loses more than limestone (fact
   `rpt-la-range`), because its coarse grains shatter, and its Ai is over ten times limestone's
   (fact `rpt-ai-range`). Ai runs with free silica (fact `rpt-ai-silica`).
3. **Don't turn an Ai ratio into a wear ratio.** Bond's own wear fit has an offset, since some steel
   is lost on any rock. Use your own liner grams per ton.
4. **Test your own quarry, by bench.** One maker's table gives granite a work index of 16 ± 6 and
   porphyry an Ai from 0.1 to 0.9.

| Rock | LA loss, % | Ai | Impact work index, kWh per short ton |
|---|---|---|---|
| Limestone | 19 to 30 | 0.001 to 0.03 | 12 ± 3 |
| Basalt | 10 to 17 | 0.2 ± 0.2 | 20 ± 4 |
| Granite | 27 to 49 | 0.55 ± 0.1 | 16 ± 6 |
| Gneiss | 33 to 57 | 0.5 ± 0.1 | 16 ± 4 |
| Quartzite | 20 to 35 | 0.75 ± 0.1 | 16 ± 3 |

Recycled concrete, compost and topsoil wear steel by their gravel and sand.

### Density, swell and moisture

5. **Name which density: solid, bank or loose.** Solid is the pieces, about 2.6 to 3.0 t/m³. Loose
   is the pile, about 1.6. Makers' tables use loose.
6. **Swell is counted from the bank,** loose volume over bank volume less one (fact `rpt-swell`).
   Going back, divide by one plus the swell. Never take the percent off.
7. **Say wet or dry, and the percent of what.** Aggregate labs divide water by dry mass. A few
   percent of damp clay blinds a screen and packs a crusher that clean wet stone runs through.

### Size

8. **Interpolate between sieves on the log of size,** and never past the ends of the curve.
9. **Fineness modulus uses nine sieves only** in the US: 1-1/2, 3/4 and 3/8 in, Nos. 4, 8, 16, 30,
   50 and 100 (fact `rpt-fm`). Half inch, 1 in and No. 200 don't count.
10. **Wash the sample for the minus No. 200.** Dry sieving leaves fines stuck to the stone, and
    reads low exactly when clay is the problem.
11. **"Maximum" and "nominal maximum" differ.** The nominal sieve may keep a little, generally up to
    10%. A stone number is a band: No. 57 has 95 to 100% passing 1 in, 25 to 60% passing 1/2 in, and
    0 to 10% passing No. 4 (fact `rpt-57`).
12. **A sieve sizes two dimensions, never the length.** A 5 mm thick slab gets through a 25 mm
    square hole at up to 30.4 mm wide, turned on the diagonal, but a 25 mm round hole at 24.5 (by
    Pythagoras, thin sheet). State the hole's shape.

### Sampling

13. **Best is a stopped belt, with a template** (fact `rpt-belt`) **and everything in it,** fines
    included. Next is the full falling stream, cut at constant speed. Worst is a pile, where coarse
    rolls down: take top, middle and bottom (fact `rpt-pile`). **Lock the belt out before anyone
    reaches in,** and don't stand under a pile's face.
14. **Many small increments beat one big scoop.**
15. **Even a perfect sample scatters.** Gy's fundamental error is set by piece mass and sample mass,
    and mixing doesn't touch it (fact `rpt-gy`). Half the error takes 4 times the sample; twice the
    top size takes 8. Agencies' minimums differ: 36 lb at 1 in *maximum* size in Missouri (fact
    `rpt-mass`), 110 lb at 1 in *nominal* in the western states (fact `rpt-mass-west`). Use your
    contract's, as a floor.
16. **Reduce with a riffle or by quartering,** never by scooping the top.

### Silica: check who regulates the site

17. **Dry crushing or cutting of quartz rock or concrete can cause silicosis, which has no cure.**
    Water at the source, enclosed cabs and extraction come first, respirators last. An industrial
    hygienist measures it. Some rock, serpentine above all, carries **asbestos**. Have a geologist
    check a new bench before anyone crushes it: the mine limit is 0.1 fiber per cubic centimeter
    (fact `rpt-asbestos`).
18. **The US limit depends on the site,** as of 2026-12-29:
    - **Quarry, pit or mine, coal aside (MSHA):** the 2024 rule's 50 µg/m³ is in the code but stayed
      by a court, so the old limit is what's enforced (fact `rpt-stay`): respirable dust at 10 mg/m³
      over the percent quartz **in the respirable dust sample, not in the rock,** plus 2 (fact
      `rpt-old-limit`). At 30% quartz that's 312 µg/m³ of dust, or 94 of silica. eCFR prints both
      versions; the one marked T isn't in force. A proposal of 2026-11-12 would change methods and
      paperwork but keep 50 (fact `rpt-proposal`).
    - **Construction, such as a crusher on a demolition job (OSHA):** 50 µg/m³ (fact `rpt-osha`), or
      the listed water spray plus a booth or remote station.
    - **A fixed yard off a mine, such as concrete recycling (OSHA general industry):** also 50
      µg/m³. A crusher that works there regularly can't use construction's list (fact
      `rpt-osha-gi`), so measure.
    - Design for 50 or less everywhere. The old limit is a legal floor, not a safe level. OSHA's
      duties to measure start at 25.

### Worked examples

Made-up numbers, each solved two ways.

- **Sand:** passing 3/8 in 100%, then No. 4 96, No. 8 82, No. 16 64, No. 30 41, No. 50 17, No. 100
  5, No. 200 2.4. Fineness modulus is **2.95**. Counting the No. 200 gives 3.93, out of concrete
  sand's usual 2.3 to 3.1.
- **A pile with 4% truly over 37.5 mm,** pieces of 130 g against 4 g for the rest. A 40 kg sample
  holds about 12 of the big ones, so the result scatters by **1.1 points**. A pass limit of 5% fails
  this good pile **18%** of the time (simulated). For 0.4 points you'd need **300 kg**.
- **2,000 m³ of loose rock** at 1.60 t/m³, from a bank at 2.60. Swell is 62.5%, so it came from
  **1,231 m³** of bank. Taking 62.5% off gives 750, 39% too low.

```python
import math


def fineness_modulus(passing):
    """passing: {sieve in mm: % passing}; US series only, all nine sieves needed"""
    series = (37.5, 19, 9.5, 4.75, 2.36, 1.18, 0.6, 0.3, 0.15)
    return sum(100 - passing[s] for s in series) / 100


def size_at(passing, percent):
    pts = sorted(passing.items())
    for (a, pa), (b, pb) in zip(pts, pts[1:]):
        if pa <= percent <= pb and pb > pa:
            return a * (b / a) ** ((percent - pa) / (pb - pa))
    raise ValueError("outside the sieves used")


def scatter(share, piece_kg, rest_kg, sample_kg):
    """Standard deviation of the measured share, random sampling only"""
    mass = (1 - share) * piece_kg + share * rest_kg
    return math.sqrt(share * (1 - share) * mass / sample_kg)


sand = {37.5: 100, 19: 100, 9.5: 100, 4.75: 96, 2.36: 82, 1.18: 64, 0.6: 41, 0.3: 17, 0.15: 5}
assert abs(fineness_modulus(sand) - 2.95) < 1e-9
assert 2.0 < size_at(sand, 80) < 2.36
assert abs(scatter(0.04, 0.13, 0.004, 40) - 0.01095) < 1e-4
```

**Second checks:** masses on the sieves add to the sample within 0.3%; the curve never falls as size
grows; loose density is 50 to 65% of solid.

## Mistakes

- **A ball-mill work index used on a jaw crusher.**
- **Fitting one Rosin-Rammler or Gates-Gaudin-Schuhmann line** through a scalped or blended feed.
  Use the sieve points.
- **Calling limestone silica-free.** Chert and sand in it can carry a lot.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Silica | Dry crushing with no air samples, or the wrong agency's limit | `BLOCKER` | Rules 17 and 18 |
| Belt cut | Anyone reaching onto a belt that isn't locked out | `BLOCKER` | Rule 13 |
| Hardness | Liner life predicted from LA loss | `GAP` | Rules 1 to 3 |
| Sample | A pass or fail with no sample mass or place | `GAP` | Rules 13 to 15 |
| Fines | Minus No. 200 from a dry sieve | `GAP` | Rule 10 |
| Density | Tons from volume with no wet or dry, bank or loose | `DRIFT` | Rules 5 to 7 |

## Why

### Work out the scatter before the argument

- **The advice:** put a plus or minus on every gradation.
- **The reason:** a dozen big stones decide the top sieve, and a dozen of anything is noisy.
- **What others do, and why:** they take the agency's minimum, since it's the rule.
- **What it costs:** one line of math.
- **When to choose differently:** fine sand, with millions of grains in a kilogram.

### Ask for abrasion index, not only LA loss

- **The advice:** order both, and quartz percent.
- **The reason:** the customer's test rates the stone, not your steel.
- **What others do, and why:** they use LA, since the road agency asks for it.
- **What it costs:** one lab test per bench.
- **When to choose differently:** clean limestone whose wear you already know.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rpt-la-field` | LA loss and road life | [Pavement Interactive](https://pavementinteractive.org/reference-desk/testing/aggregate-tests/los-angeles-abrasion/) | "it is not directly related to field performance of aggregates" | 2026-12-29 | 2028-12-29 |
| `rpt-la-range` | Typical LA losses, second-hand from a teaching site | [Pavement Interactive](https://pavementinteractive.org/reference-desk/testing/aggregate-tests/los-angeles-abrasion/) | "Granite 27 – 49 Limestone 19 – 30" | 2026-12-29 | 2028-12-29 |
| `rpt-ai-range` | Granite's abrasion index; the table gives limestone 0.001 to 0.03 | [Metso, Basics in Minerals Processing](https://www.metso.com/globalassets/insights/ebooks/mo-basics-in-mineral-processing-handbook_lowres.pdf) | "Granite 0,550 ± 0,10" | 2026-12-29 | 2028-12-29 |
| `rpt-ai-silica` | What drives Ai | [Metso handbook, 7th ed.](https://metso.com/globalassets/insights/ebooks/metso-crushing-and-screening-handbook-edition7-en-web.pdf) | "normally proportional to the percentage of free silica content" | 2026-12-29 | 2028-12-29 |
| `rpt-swell` | Swell starts at the bank | [Caterpillar](https://www.cat.com/en_US/articles/ci-articles/swell-and-void-percentage-load-factors.html) | "The percentage of original volume that a material increases when it is removed from its bank state" | 2026-12-29 | 2028-12-29 |
| `rpt-fm` | The nine sieves | [FHWA-HRT-15-034](https://www.fhwa.dot.gov/publications/research/infrastructure/structures/bridge/15034/003.cfm) | "the standard sieve sizes are No. 100, No. 50, No. 30, No. 16, No.8, No.4, 0.375 inches, 0.75 inches, and 1.5 inches" | 2026-12-29 | 2028-12-29 |
| `rpt-57` | No. 57 at 1/2 in, the third column | [FHWA-HRT-15-034, table 4](https://www.fhwa.dot.gov/publications/research/infrastructure/structures/bridge/15034/003.cfm) | "0.50 inches 0-10 10-40 25-60" | 2026-12-29 | 2028-12-29 |
| `rpt-belt` | The belt cut | [Oklahoma DOT, R 90 checklist](https://www.odot.org/materials/pdfs-iaprog/IACL009.pdf) | "Stop the conveyer belt and insert two templates" | 2026-12-29 | 2028-12-29 |
| `rpt-pile` | The pile sample | [Oklahoma DOT, R 90 checklist](https://www.odot.org/materials/pdfs-iaprog/IACL009.pdf) | "Obtain at least one increment of equal size from the top" | 2026-12-29 | 2028-12-29 |
| `rpt-mass` | One state's minimum | [Missouri DOT course](https://www.modot.org/media/45152) | "1” (25.0 mm) 36 lb. (16kg)" | 2026-12-29 | 2027-12-29 |
| `rpt-mass-west` | The western states' minimum, by nominal size | [WSDOT manual M 46-01, R 90, January 2026](https://www.wsdot.wa.gov/publications/manuals/fulltext/M46-01/R90.pdf) | "25.0 (1) 50,000 (110)" | 2026-12-29 | 2027-12-29 |
| `rpt-gy` | Mixing can't fix it | [MARLAP appendix F, 2004](https://www.epa.gov/sites/default/files/2015-05/documents/402-b-04-001b-f-final.pdf) | "is not affected by homogenizing, or mixing, and exists even when the sampling procedure is correct" | 2026-12-29 | 2028-12-29 |
| `rpt-stay` | The new mine limit is on hold | [91 FR 17143, 2026-04-06](https://www.govinfo.gov/content/pkg/FR-2026-04-06/html/2026-06584.htm) | "Until the Court's stay is terminated, MNM mine operators must continue to follow the existing standards" | 2026-12-29 | 2027-06-29 |
| `rpt-old-limit` | The limit enforced | [84 FR, 2019-08-29](https://www.govinfo.gov/content/pkg/FR-2019-08-29/html/2019-18478.htm) | "(percent respirable quartz + 2) expressed as the concentration of respirable dust" | 2026-12-29 | 2027-06-29 |
| `rpt-proposal` | The proposal keeps the limit | [91 FR 73062, 2026-11-12](https://www.govinfo.gov/content/pkg/FR-2026-11-12/html/2026-23048.htm) | "MSHA is not proposing any changes to the respirable crystalline silica PEL" | 2026-12-29 | 2027-03-29 |
| `rpt-asbestos` | The mine asbestos limit | [30 CFR 56.5001](https://www.ecfr.gov/current/title-30/section-56.5001) | "average full-shift airborne concentration of 0.1 fiber per cubic centimeter of air" | 2026-12-29 | 2027-12-29 |
| `rpt-osha-gi` | When a yard may use construction's list | [29 CFR 1910.1053](https://www.ecfr.gov/current/title-29/section-1910.1053) | "The task will not be performed regularly in the same environment and conditions" | 2026-12-29 | 2027-12-29 |
| `rpt-osha` | Construction's limit | [29 CFR 1926.1153](https://www.ecfr.gov/current/title-29/section-1926.1153) | "an airborne concentration of respirable crystalline silica in excess of 50" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| MARLAP, FHWA, the Federal Register, eCFR | Sampling, sizes, silica | US government |
| Metso's two handbooks | Rock table, abrasion index | Copyrighted; short quotes and facts |
| Pavement Interactive, Caterpillar, two state DOTs | LA loss, swell, sampling | Short quotes |

ASTM, AASHTO and ISO methods are sold and weren't read; the 10% nominal rule is second-hand. NIOSH's
site refused automated reading. The clay, washing and riffle advice, the ranking of sampling
methods, asbestos in serpentine, Bond's wear offset and the second checks' limits are from memory.
No licensed or academic expert in the field has reviewed this.
