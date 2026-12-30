# Plant flow and balance

Read this for a whole crushing, screening or washing plant: tons that don't add up, circulating
load, the bottleneck, surge piles, sizes that won't sell, wash water, ponds, belt scales, rain, and
whether MSHA (the US mine safety agency) or OSHA covers a site, down to one portable screen.

`screening-and-sizing` tests the screen, `crushing` sets the crusher, `bulk-solids-handling` takes
belts, bins and piles, and `simulation` tries a plan on a computer. It builds on
`rock-and-particles` for gradation and sampling, `probability-and-statistics` for error, and
`systems-and-energy` for balances.

## Rules

**Safety first.** Never stand on or under a surge pile or in a hopper that can draw: material
bridges, then drops. A mine must keep people out in normal running (fact `pfb-surge`); going in
takes feed and discharge stopped and locked out, a harness, a lifeline and a second person. At an
OSHA site a hopper is usually a permit-required space too (`bulk-solids-handling`). A wash pond's
crust won't hold anyone.

### The basics

- **What goes in comes out or piles up.** Conservation of mass holds round any box you draw.
- **Balance dry tons.** Dry = wet × (1 − moisture), moisture being water over *wet* weight. Lab
  sheets usually divide by dry weight: turn their 10% into 0.10/1.10 = 9.1% first.
- **Closed circuit:** overs go back to the crusher until they pass. **Circulating load** is what
  goes round, over fresh feed.
- **Yield** is a product's share of feed. All yields, waste included, add to 100%.
- **Availability** is hours able to run over hours planned; **utilization**, hours used over hours
  able. People swap these, so ask.

### Balance it

1. **Draw the flow sheet first,** every stream numbered, with dry tons an hour and percent passing
   at each cut. Include pond fines, spillage, scalped waste and returns.
2. **Balance each unit, then the loop, then the plant.** Around a screen use the size balance too:
   tons × percent passing must close at every sieve.
3. **A closed circuit's load blows up as the screen slips.** With fresh feed F to the screen, a
   passing in feed, c passing in crusher product and screen recovery E: R = F × (1/E − a)/c. Falling
   from 92% to 80% raises the crusher's tons by 22% in the example.
4. **Tune whichever is full.** Crusher full: raise E first, then try a wider setting. Screen full:
   add deck, or close the setting so less comes back, but never past where the ring bounces, and
   check the crusher's lower tons at that gap (`crushing`).

### Find the bottleneck

5. **Put every machine on one basis: fresh feed.** Its rate × availability, over the tons it sees
   per ton of fresh feed. The lowest is the bottleneck. Leave utilization out: waiting for feed or
   for room is the bottleneck's doing, and counting it makes every machine look equal.
6. **Watch it before buying.** The bottleneck has a pile before it and room after it. A machine idle
   for want of feed isn't it.
7. **With no surge, stops multiply.** Five machines in line at 95% each give 77%. A live pile
   between stages lets each stop alone.
8. **Count live tons only.** By cone geometry, one feeder under the peak of a full cone draws about
   a tenth (38° repose, 60° drawdown), less as the material stands steeper. Measure your own
   drawdown angle: `bulk-solids-handling` has the formula. Hours of cover = live tons/rate.
9. **Feed steadily.** Screens and crushers waste both gaps and floods.

### Yields and the size that won't sell

10. **Feed needed = the largest of order/yield over all products.** Every other product piles up.
11. **For the size nobody wants,** in order: change the crusher setting or cut size, crush it again,
    blend it back within the specification, find a use (base, bedding, fill), then stockpile it.
12. **Change one cut and every pile moves.** Raising a product's top size takes from the one above
    and coarsens both. Work out every product's sieves first, change one thing, and sample each pile
    before it ships.

### Wash water and ponds

13. **Test the clay before buying a washer.** Leave a lump in a bucket for a day: one that breaks up
    will wash with water, one that holds needs scrubbing (fact `pfb-clay`).

| Machine | For | Stops when |
|---|---|---|
| Sand screw | Sand, uneven feed, low power | Too much water: good sand goes over the weir |
| Cyclone | Finer, sharper cut, small footprint | Feed pressure or density wanders |
| Log washer | Plastic clay on stone | Sand-size feed |
| Attrition cell | Clay coats on sand, under about 1/2 in. | Thin slurry: it needs about 70% solids |
| Thickener | Reusing water in little space | No flocculant control, or fines nobody can handle |

14. **A screw needs at least 50 US gal/min for each short ton an hour of minus-200 fines** (fact
    `pfb-gpm`), a maker's rule. At the 1.03 specific gravity of that maker's own overflow table it
    works out nearer 80, so size for that.
15. **Pond area catches fines; depth stores them.** By Stokes' law and overflow rate, ideal area =
    flow/settling speed. Deeper gives time to settle and farther to fall, and they cancel. A stirred
    pond catches 63% at that area, and needs 2.3 times it for 90%.
16. **Clay won't settle in time.** A 2 micrometer grain falls about 1 cm an hour at 10 °C. Use
    flocculant or a thickener, or let nothing out.
17. **Balance the water too:** in with feed and make-up; out with products, pond muck, evaporation
    and seepage. Wet sand off a screw can be the largest loss.
18. **A discharge needs a permit.** The federal guideline for gravel limits only pH, 6 to 9, and
    excuses overflow only if the works are built to hold a 10-year, 24-hour storm (fact
    `pfb-storm`). A state permit usually adds suspended solids and storm runoff (my knowledge, not a
    page read): ask first.

### Scales and numbers that don't agree

19. **A belt scale is as good as its last material test.** Run at least ten minutes of material over
    it, usually several truckloads, and weigh those on a certified truck scale. The legal-trade
    tolerance is 0.25% (fact `pfb-scale`), 0.1% if marked Class 0.1, for a tested, certified system.
    One not checked lately may be off by several percent (judgment). Zero it empty and warm.
20. **Ask if the gap is bigger than the error.** Combine errors as the root of the sum of squares.
    Under twice that, spread it by weighted least squares: each stream takes gap × its variance/sum
    of variances. Over that, find the cause first: moisture, zero, a leak, a pile's change.

### When it rains

21. **Rain takes the finest dry cut first,** as cloth blinds. Then wet tons flatter the scale, belts
    slip, haul roads go, and the pond loses its freeboard. Open or bypass the fine cut, cut feed,
    run from a drained pile, and inspect the dam.

### Mine safety basics (US)

22. **Digging and screening a mineral is mining.** MSHA's list of milling includes sizing alone
    (fact `pfb-milling`), no crusher needed. There's no floor for crew size or weeks a year. A state
    road crew screening pit gravel ran a mine (fact `pfb-road`).

| Site | Usually | Why |
|---|---|---|
| Gravel pit with one portable screen | MSHA | Sizing |
| Pit dug now and then for the digger's own fill nearby, scalped only | OSHA, if not on mine property | Borrow pit (fact `pfb-borrow`) |
| Asphalt or concrete batch plant, even in a quarry | OSHA, from the plant's own stockpile on | The agencies' agreement, B.6.b; the pit stays MSHA |
| Compost yard; demolition concrete crushed off a mine | OSHA | Not dug from the ground (my reading) |
| Topsoil screened where it's dug, for sale | Ask | Not settled in what was read |

Ask the MSHA district office in writing before starting. "We only scalp" lost before one judge,
whose ruling guides but doesn't bind others (fact `pfb-jermyn`).

23. **A small screen-only mine still owes, among other things:** notice before starting; a legal
    identity report within 30 days, and a mine number; a Part 46 plan (sand, gravel, surface stone;
    30 CFR 46.1) with 24 hours for a new miner, 4 of them before work, 8 hours a year after, and
    training for new tasks and for visitors to the hazards; a recorded workplace exam each shift
    before work starts; a first-aider on every shift; a written safety program for loaders and
    trucks (30 CFR 56.23002); and Form 7000-2 within 15 days of each quarter's end, injuries or not
    (30 CFR 50.30). Expect an inspector twice a year.
24. **Call MSHA within 15 minutes** of a death, an injury that could kill, or any other listed
    accident (fact `pfb-call`). The list (30 CFR 50.2) includes someone trapped over 30 minutes,
    hurt or not, a fire not out in 30 minutes, and a pond bank needing emergency action. Leave the
    scene alone except to rescue someone or stop a danger. Each of these, and every other reportable
    injury or illness, goes on Form 7000-1 within ten working days. OSHA's own clocks don't apply.
25. **Noise and dust:** at 85 dBA over a shift, a hearing program; 90 is the limit, and 115 is never
    to be passed (Part 62). The 2024 silica limit is on hold at mines (fact `pfb-silica`), so the
    older dust limit is enforced; OSHA sites have their own (`rock-and-particles`). Aim for 50 µg/m³
    anyway (judgment): silica scars lungs.

### Worked examples

Each solved two ways. Numbers are made up.

- **A loop.** 250 t/h, 35% passing; crusher product 65% passing; screen 92%. R = 250 × (1/0.92 −
  0.35)/0.65 = **283 t/h**. At 80% it's 346. If the crusher stops at 300, fresh feed falls to
  **217**. Run pass by pass, it's the same.
- **Missing tons.** In: 900 t at 5%. Out: 760 t at 9%, and 120 dry t to the pond. Wet, 20 t is
  missing. Dry, 855 − 691.6 − 120 = **43 t**. With 1% scales and a pond figure good to 15%, the
  error is 21 t, so it's twice that: check the pond first.
- **Orders.** Yields 22, 38 and 40%, orders 200, 250 and 500 t. Feed is the largest of 909, 658 and
  1,250: **1,250 t**, leaving 75 and 225 t unsold.
- **A pond.** 1,000 US gal/min, 15 micrometers, 10 °C: 0.0631/0.000155 = **408 m²** ideal, 938 for
  90%.

```python
import math


def loop(feed, a, c, e):
    """Crusher tons: screen first, overs crushed and returned."""
    return feed * (1 / e - a) / c


def by_passes(feed, a, c, e, n=500):
    back = 0.0
    for _ in range(n):
        back = feed + back - e * (a * feed + c * back)
    return back


def reconcile(x, sd, sign):
    """Least squares: sum(sign * x) must be zero."""
    gap = sum(s * v for s, v in zip(sign, x))
    w = sum(d * d for d in sd)
    return [v - s * d * d * gap / w for v, d, s in zip(x, sd, sign)]


assert abs(loop(250, 0.35, 0.65, 0.92) - by_passes(250, 0.35, 0.65, 0.92)) < 1e-6
assert round(loop(250, 0.35, 0.65, 0.80)) == 346
new = reconcile([400, 150, 262], [4, 3, 5], [1, -1, -1])
assert abs(new[0] - new[1] - new[2]) < 1e-9 and new[2] < 262
speed = 1.65 * 9.81 * 15e-6**2 / (18 * 1.307e-6)
assert round(1000 * 6.309e-5 / speed) == 408
assert abs(1 - math.exp(-938 / 407.6) - 0.90) < 0.001
```

**Second checks:** do yields add to 100? Do sold plus stockpiled tons equal feed?

## Mistakes

- **A deeper pond** to catch finer silt.
- **Efficiency from the loop's product alone.** Product equals feed at steady state, however bad the
  screen.
- **OSHA cards at a gravel pit.** They don't replace Part 46.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Entry | Anyone on a live pile or in a hopper | `BLOCKER` | Safety first |
| Agency | Digging and screening with no mine number | `BLOCKER` | Rules 22 and 23 |
| Basis | Wet and dry tons mixed | `GAP` | The basics |
| Bottleneck | Machines compared on brochure rates | `GAP` | Rule 5 |
| Pond | Sized by volume alone | `GAP` | Rule 15 |
| Scale | No material test this season | `DRIFT` | Rule 19 |

## Why

### One basis for every machine

- **The advice:** rate each machine in fresh-feed tons.
- **The reason:** returns load some machines twice and others not at all.
- **What others do, and why:** they compare brochure rates, the figures to hand.
- **What it costs:** one efficiency test.
- **When to choose differently:** an open circuit with no splits.

### Reconcile only after a look

- **The advice:** test the gap against the error, then spread it.
- **The reason:** spreading hides a dead scale by bending the good ones.
- **What others do, and why:** they force the total, since the month must close.
- **What it costs:** knowing each scale's error.
- **When to choose differently:** never adjust sales tons.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pfb-surge` | Keep people out | [30 CFR 56.16002](https://www.ecfr.gov/current/title-30/section-56.16002) | "persons are not required to enter or work where they are exposed to entrapment" | 2026-12-29 | 2027-12-29 |
| `pfb-clay` | Bucket test | [Superior](https://superior-ind.com/knowledge-base/185-identifying-removing-clay-from-aggregates) | "Soluble clay will break apart and disperse" | 2026-12-29 | 2028-12-29 |
| `pfb-gpm` | Water for fines | [McLanahan](https://www.mclanahan.com/blog/how-to-size-a-sand-screw-for-optimum-fines-retention) | "requires 50 US gallons per minute of water to remove 1 stph of minus 200 mesh" | 2026-12-29 | 2028-12-29 |
| `pfb-storm` | Storm overflow | [40 CFR 436.32](https://www.ecfr.gov/current/title-40/section-436.32) | "contain or treat the volume of waste water which would result from a 10-year 24-hour precipitation event" | 2026-12-29 | 2027-12-29 |
| `pfb-scale` | Legal-trade tolerance | [NIST Handbook 44, 2026](https://www.nist.gov/document/2026-nist-handbook-44-section-221) | "± 0.25 % of the test load for systems not marked with an accuracy class" | 2026-12-29 | 2027-12-29 |
| `pfb-milling` | Sizing is milling | [MSHA and OSHA agreement](https://www.msha.gov/msha-and-osha-memorandum) | "Milling consists of one or more of the following processes: crushing, grinding, pulverizing, sizing" | 2026-12-29 | 2027-12-29 |
| `pfb-borrow` | Borrow pit | [Agreement](https://www.msha.gov/msha-and-osha-memorandum) | "No milling is involved, except for the use of a scalping screen to remove large rocks, wood and trash." | 2026-12-29 | 2027-12-29 |
| `pfb-road` | A road crew's screen | [Mine review commission, 2014](https://fmshrc.gov/sites/default/files/decisions/commission/COMMd_10162014-WEST%202008-1490-M%20State%20of%20Alaska%2C%20Dept%27%20of%20Transp..htm) | "Screener to size the material it was extracting, AKDOT was clearly engaging in" | 2026-12-29 | 2028-12-29 |
| `pfb-jermyn` | Scalping or sizing | [Judge's decision, Jermyn, 2017](https://fmshrc.gov/sites/default/files/decisions/alj/ALJd_7312017-PENN%202016-107-M%2C%20et%20al.htm) | "sizing alone is sufficient to establish MSHA jurisdiction" | 2026-12-29 | 2028-12-29 |
| `pfb-call` | 15-minute call | [30 CFR 50.10](https://www.ecfr.gov/current/title-30/section-50.10) | "at once without delay and within 15 minutes at the toll-free number" | 2026-12-29 | 2027-12-29 |
| `pfb-silica` | Silica rule on hold | [30 CFR 56.5001](https://www.ecfr.gov/current/title-30/section-56.5001) | "This amendment was delayed indefinitely at 91 FR 17143, Apr. 6, 2026." | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal code, MSHA, NIST, mine review commission | Rules, rulings, scales | US government |
| Course notes of the University of Alaska Fairbanks and MIT | Balances and settling | CC BY-SA; CC BY-NC-SA |
| Makers' and other pages, in the table | Washing, stockpiles | Copyright; short quotes |

State mining and water law wasn't read, nor the silica case after April 2026. This isn't legal
advice. No licensed or academic expert in mineral processing or mine law has reviewed this.
