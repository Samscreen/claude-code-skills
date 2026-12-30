# Machine design

Read this for sizing, choosing or fixing the parts that turn and hold: shafts, bearings, gears,
belts, chains, couplings, seals, brakes, springs, power screws, grease, fits and stack-ups.

It builds on `statics-and-strength` (loads, stress, bolts, welds), `dynamics-and-vibration`
(forcing, resonance, balance), `engineering-calculations` (units, safety factors, who signs) and
`probability-and-statistics`. `fatigue-and-fracture` takes cracks and life under varying load,
`engineering-materials` the grade, `machine-safety` guards and lockout, `engineering-drawings` how a
fit is written down.

## Rules

1. **Make the machine safe before you touch it.** Springs, belts, flywheels, raised loads and
   pressure still hold energy with the power off (fact `mde-stored`). In a US workplace, an
   authorized employee locks it out and proves it dead. At home, unplug and block loads.
2. **Name how each part fails before you calculate.** Bearings mostly die of dirt, bad grease, a
   wrong fit or standing idle, not the fatigue a life formula counts.
3. **The machine maker's manual beats a general catalog,** which beats a rule here.

### Shafts

4. **Check deflection and critical speed first, then fatigue.** Stronger steel doesn't bend less
   (fact `mde-stiff`). Add diameter, shorten the span, or move the load toward a bearing. Keep the
   first critical speed at least twice the running speed, and count soft supports, which lower it.
5. **A turning shaft fatigues under a load that stays put.** Its bending is fully reversed, and a
   steady torque is the mean. A load that turns with the shaft, as on an exciter, bends it steadily.
   Check yield apart.
6. **A tight collar with no keyway still costs strength.** They leave 0.3 to 0.5 of the plain
   shaft's fatigue strength, under 0.4 past 76 mm (fact `mde-collar`). Raise the seat with a large
   fillet, or roll the surface.

### Rolling bearings

7. **Press the ring that the load sweeps round, whichever ring turns.** A loose ring under a
   rotating load creeps (fact `mde-creep`). The shop rule "press the ring that turns" assumes a load
   that stays put. On an unbalanced exciter: **outer** ring tight (P6), inner loose (fact
   `mde-fit`), C4 clearance (fact `mde-c4`). A four-bearing screen's frame bearings are reversed.
8. **Bigger isn't safer.** Rollers need a minimum load, about 0.02 of the rating C as a general rule
   (fact `mde-minload`); spherical rollers have their own rule, near 0.01 of static C0. Below it
   they skid. If one smears, go to a lighter series.
9. **Life is a 10% failure point, not a promise.** The longest of 30 identical bearings may outlast
   the shortest 20 times (fact `mde-scatter`). Two early failures don't prove a bad batch.
10. **Check the revolutions behind a rating before you compare makers.** Most rate C at 1 million
    turns; at least one rates at 90 million. For rollers, multiply the second by 3.86.
11. **Idle bearings beside running machines wear out standing still.** Vibration marks the races at
    roller spacing (fact `mde-standstill`). Store spares off the frame and turn standby machines
    often. Regreasing doesn't mend a marked race.
12. **On vibrating machines, forget the chart interval.** One maker's worked example for a 22328
    screen bearing gets 1,700 h from the chart (fact `mde-chart`) and then uses 30 g every 75 h
    (fact `mde-grease`), half the formula's 61 g. Elsewhere, halve the interval for each 15 °C over
    70 °C. Too much grease overheats: on vibrating duty, fill a new bearing 50% to 60%.
13. **Judge the film at running temperature:** viscosity ratio κ = ν/ν₁ between 1 and 4, never from
    the 40 °C figure on the drum.

### Gears, belts, chains and couplings

14. **An idler tooth bends both ways.** Older AGMA practice took 70% of the bending allowable. The
    2025 metric edition, ANSI/AGMA 2101-E25 (fact `mde-agma`), adds a reverse-bending factor, so
    name the edition and don't use both. Pitting stress goes as the square root of load, bending
    stress directly.
15. **Heat halves belt life.** One maker says that above 60 °C, a rise of 10 °C (18 °F) inside the
    belt, or about 20 °C in the air, may do it (fact `mde-belt`). Tooth belts need closer alignment
    than V-belts.
16. **Align for hot, measure cold.** Work out each shaft's rise. A flexible coupling allows
    misalignment, but the bearings pay.
17. **Chain stretch is pin wear, and big sprockets allow less of it.** By the tooth count of the
    largest sprocket, change a roller drive chain at 1.5% up to 60 teeth, 1.2% to 80, 1.0% to 99
    and 0.8% from 100 (fact `mde-chain`). The 2% figure is for conveyor chain. Change worn sprockets
    with it. Lifting, leaf and sling chain have their own limits.

### Screws, brakes, springs, seals and plain bearings

18. **"Self-locking" ends where shaking starts.** A single-start screw holds only while friction
    stays above the tangent of its lead angle, and shaking may need a lock (fact `mde-screw`).
    **Nobody works under a load held by a screw or a brake: block it.** Fit the brake as well. A
    safety nut only catches a stripped thread.
19. **Work out a brake's heat before its torque.** Friction fades hot, and a drum that grabs one way
    may slip the other.
20. **Keep a spring's own frequency 15 to 20 times the driving one,** and check it at solid height.
21. **A lip seal needs a hard, smooth shaft and an oil film.** In dust, use a labyrinth purged with
    grease.
22. **A plain bearing runs on speed as well as load.** Starts, stops and slow swinging wipe the
    film, so there choose a dry bush by pressure × speed.

### Fits, stack-ups and catalogs

23. **Do the worst case first.** The root-sum-square total is right only when parts are centered,
    independent and checked. A shared shift, such as one worn tool, adds straight.
24. **From a catalog, copy the condition with the number:** life, temperature, lubricant, duty,
    alignment, and "maximum" against "continuous". Then ask how it comes off again.

### Which method, and where it stops

| Method | Good when | Stops when |
|---|---|---|
| L10 = (C/P)^p million turns, p = 3 ball, 10/3 roller | Clean, film, over minimum | Dirt, vibration, idle time |
| Modified life (ISO 281) | κ and dirt are known | They're guessed; a revision was near (fact `mde-iso`) |
| Fatigue shaft formula (Goodman) | Steady torque, turning bend | Overloads, corrosion, press fits |
| Rayleigh critical speed | First mode, stiff supports | Soft frames, overhung wheels |
| Root-sum-square | Four or more centered parts | Any shared shift |

### Worked examples

Each was solved two ways. The numbers are made up.

- **Shaft by a gear.** Bending 1,600 N·m, turning; torque 2,400 N·m, steady; stress factors 2.2 and
  1.8; tensile 700 MPa; corrected endurance limit 172 MPa; safety factor 2. The formula gives d =
  80.7 mm. Back-check: alternating 68.2 MPa over 172, plus mean 72.5 over 700, is 0.50. Steel of
  1,000 MPa, corrected limit 223, needs 73.5 mm, but the thinner shaft bends 45% more.
- **Screw that lets go.** Tr 40 × 7 under 20 kN, pitch diameter 36.5 mm. At friction 0.15, lowering
  takes 34.1 N·m. Shaken or oiled, at 0.05, it takes −3.4 N·m: the load drives the screw down.
  Friction and lead angles give the same. The limit is 0.059.
- **Eight spacers,** each ±0.15 mm, in a gap with 0.75 mm to spare. Worst case is 1.2 mm.
  Root-sum-square says 0.42, so it "fits". Shift all eight by 0.05 mm and 0.67% of builds jam:

```python
import math
import random
from statistics import NormalDist

n, tol, room, shift = 8, 0.15, 0.75, 0.05
spread = tol / 3 * math.sqrt(n)
centered = 1 - NormalDist(0, spread).cdf(room)
shifted = 1 - NormalDist(n * shift, spread).cdf(room)
draw = random.Random(7)
jams = sum(
    sum(draw.gauss(shift, tol / 3) for _ in range(n)) > room for _ in range(60_000)
) / 60_000
assert n * tol > room > tol * math.sqrt(n)  # worst case fails, root-sum-square passes
assert centered < 1e-7
assert abs(shifted - 0.00666) < 0.0001
assert abs(jams - shifted) < 0.002
```

### Second checks

- Does each shaft have one fixed bearing and one that can slide?
- Does the measured bearing temperature match the calculation?

## Mistakes

- Pressing the inner ring on an exciter shaft because "the shaft turns".
- Blaming the bearing when the housing is oval.
- Taking κ from 40 °C viscosity: it can read two to ten times too high.
- Adding a safety factor to the load, the strength and the service factor.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Held load | A person under a screw, brake or belt with no block | `BLOCKER` | Block it, then add a brake |
| Stored energy | Spring or flywheel worked on with no release step | `BLOCKER` | Write the release step into the lockout |
| Exciter fit | Outer ring loose, or normal clearance | `GAP` | Maker's vibrating-duty fit and C4 |
| Minimum load | None worked out for a light load | `GAP` | Check it cold and at top speed |
| Grease | Chart interval used on vibrating or hot duty | `GAP` | Machine maker's interval and grams |
| Stack-up | Root-sum-square with no measured data | `GAP` | Worst case, or measure 30 parts |
| Edition | Gear or bearing rating with no edition | `DRIFT` | Name it; check for a newer one |

## Why

### Which ring to press

- **The advice:** decide by how the load moves over each ring, not by which ring turns.
- **The reason:** a loose ring walks round its seat when the load sweeps it.
- **What others do, and why:** press the turning ring, as general handbooks say, because most loads
  are weight or belt pull and stay put.
- **What it costs:** an outer ring that's harder to fit and remove, and a special clearance.
- **When to choose differently:** if the load direction is mixed, fit both tight, with more
  clearance.

### Small amounts of grease, often

- **The advice:** on vibrating, dusty duty, give small amounts at short intervals.
- **The reason:** fresh grease pushes dirt out, and a small amount doesn't churn.
- **What others do, and why:** follow the catalog chart, which suits clean, steady machines.
- **What it costs:** more grease and labor, or a feeder that someone must check.
- **When to choose differently:** sealed or oiled bearings, where a maker offers them for the duty.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mde-stored` | The US lockout rule covers stored energy | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "release of stored energy could cause injury to employees" | 2026-12-29 | 2027-12-29 |
| `mde-stiff` | Stronger steel is no stiffer | [NASA RP-1123](https://ntrs.nasa.gov/api/citations/19840018973/downloads/19840018973.pdf) | "pointless to specify a more expensive, higher strength steel for applications where shaft rigidity is the deciding factor" | 2026-12-29 | 2028-12-29 |
| `mde-collar` | Press-fitted collars cut fatigue strength 50% to 70% | [NASA RP-1123](https://ntrs.nasa.gov/api/citations/19840018973/downloads/19840018973.pdf) | "is responsible for many shaft failures in service" | 2026-12-29 | 2028-12-29 |
| `mde-creep` | A loose ring under rotating load creeps | [SKF catalog 17000, 2018](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf) | "will creep on its seat when subjected to a rotating load" | 2026-12-29 | 2027-12-29 |
| `mde-fit` | Vibrating duty: housing P6, shaft g6 or f6 | [Schaeffler TPI 197](https://www.at.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/tpi/downloads_8/tpi_197_de_en.pdf) | "interference fit required for the outer ring is reliably achieved with the housing tolerance P6" | 2026-12-29 | 2027-12-29 |
| `mde-c4` | Screen bearings come with C4 clearance | [Schaeffler TPI 197](https://www.at.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/tpi/downloads_8/tpi_197_de_en.pdf) | "Group 4 as the standard internal clearance group" | 2026-12-29 | 2027-12-29 |
| `mde-minload` | General minimum loads, ball and roller | [SKF catalog 17000, 2018](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf) | "minimum loads of 0,01 C should be imposed on ball bearings and 0,02 C on roller bearings" | 2026-12-29 | 2027-12-29 |
| `mde-scatter` | Bearing lives scatter 20 to 1 | [NASA, Zaretsky](https://ntrs.nasa.gov/api/citations/20160013905/downloads/20160013905.pdf) | "For a group of 30 or more bearings, the ratio of the longest to the shortest life may be 20 or more" | 2026-12-29 | 2028-12-29 |
| `mde-standstill` | Vibration spoils a spare standing nearby | [Grebe and others, 2013](https://www.mtf.stuba.sk/buxus/docs/internetovy_casopis/2013/1/1_Grebe.pdf) | "may fail completely within a few days or weeks" | 2026-12-29 | 2028-12-29 |
| `mde-chart` | The chart interval for that screen bearing | [SKF catalog 17000, 2018](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf) | "The relubrication interval is 1 700 h. This needs to be reduced" | 2026-12-29 | 2027-12-29 |
| `mde-grease` | What the maker uses instead | [SKF catalog 17000, 2018](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf) | "relubricating the bearings in the vibrating screen every 75 h with 30 g of grease" | 2026-12-29 | 2027-12-29 |
| `mde-agma` | A 2025 metric gear-rating edition | [Gear Technology, July 2025](https://www.geartechnology.com/decades-in-the-making-ansi-agma-2101-e25) | "New factors added to the standard were Y I reverse bending factor" | 2026-12-29 | 2027-12-29 |
| `mde-iso` | ISO 281's revision passed to final draft in May 2026 | [Genorma](https://genorma.com/en/standards/iso-dis-281) | "DIS approved for registration as FDIS" | 2026-12-29 | 2027-12-29 |
| `mde-belt` | Heat may halve V-belt life | [Gates maintenance manual](https://help.bdsbearing.com/hubfs/Knowledge%20Base/Gates/Gates%20Industrial%20Belt%20and%20Drive%20Preventative%20Maintenance.pdf) | "rise in ambient temperature – may cut V-belt life in half" | 2026-12-29 | 2027-12-29 |
| `mde-chain` | Big sprockets allow less chain stretch | [Tsubaki](https://www.ustsubaki.com/pdf/the-complete-guide.pdf) | "sprockets with large numbers of teeth are very limited in stretch percentage" | 2026-12-30 | 2028-12-30 |
| `mde-screw` | Shaking may call for a lock on a power screw | [Roton](https://www.roton.com/screw-university/types-of-screws/power-screws/) | "In vibrating environments, some locking means may be needed" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA RP-1123 and Zaretsky's bearing-life report | Shafts, collars, scatter | US government work |
| SKF, Schaeffler, Gates and Roton | Fits, grease, belts, screws | Makers' own; short quotes |
| Gear Technology, Genorma, Grebe, eCFR | Editions, standing wear, lockout | Short quotes |
| NPTEL, Gear Solutions, Maintenance World | Springs, idlers, ratings | Read free |

Not read: the ISO and AGMA standards. Rules with no fact are common practice or my judgment. No
licensed engineer has reviewed this.
