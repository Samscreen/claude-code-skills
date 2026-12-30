# Crushing

Read this for picking, setting and troubleshooting a crusher: jaw, gyratory, cone, impactor, roll or
hammermill; reduction ratio and stages, closed-side setting, choke feed, power by Bond's equation,
recirculating load, liners, packing and ring bounce, flaky stone, too many fines, a jammed chamber.

`rock-and-particles` holds the rock tests, sieve curves and silica limits, `screening-and-sizing`
the screen, `plant-flow-and-balance` the whole plant, `friction-and-wear` wear laws,
`structural-and-wear-plate` liner plate and `wear-surfacing` overlays. It builds on
`rock-and-particles` and `systems-and-energy`.

## Rules

### Before anyone goes near the chamber

1. **Never clear a jammed crusher by hand from inside, or by bumping the motor with someone near.**
   A miner who climbed into a cone to clear a blockage was engulfed when the rock shifted (fact
   `crh-engulf`). Break it from outside with a fixed hydraulic breaker, or have a trained, competent
   person follow the maker's procedure.
2. **Locking out the motor isn't enough.** Held rock, flywheels, the swing jaw, springs and
   accumulators store energy. In US surface stone mines, power must be off *and* the machine blocked
   against motion (fact `crh-block`), with the switch locked or secured (fact `crh-lock`). Lock out
   the feeder and belts too. A crusher on a building site or in a recycling yard off a mine falls
   under OSHA instead; in a yard, that's the lockout rule, 29 CFR 1910.147.
3. **"Flywheel down" isn't a block.** In a 2023 death the crew trusted the flywheel's safe position,
   but with the toggle out the jaw's lower end was free (fact `crh-swing`).
4. **Planned entry, such as a liner change,** starts with the chamber and the feed above it empty,
   feed and discharge locked out, moving parts blocked, and fall protection. A feed hopper or surge
   bin also needs a harness, a lifeline and a second person tending it (30 CFR 56.16002).
5. **Sound a warning before every start** (fact `crh-start`), and keep people off the platform over
   an open chamber while it crushes: it can throw rock.

### The basics

- **Compression** (jaw, gyratory, cone, roll) squeezes rock until it splits. **Impact** (impactors,
  hammermill) throws it or hits it.
- **Closed-side setting (CSS)** is the smallest gap at the bottom of the stroke; the open side adds
  the throw. Product isn't all finer than the CSS.
- **Reduction ratio** is feed size over product size, F80 over P80. Stages multiply: 4 × 3.5 × 2.5
  is 35.
- **Choke fed:** a chamber kept full. **Closed circuit:** a screen sends oversize back.

### Pick the machine

| Crusher | Breaks by | Typical ratio | Pick it for | Stops when |
|---|---|---|---|---|
| Jaw | Squeeze, one stroke in two | 3 to 5 | First stage, hard or abrasive, rebar | Sticky or slabby feed; coarse product |
| Primary gyratory | Squeeze, all round | 3 to 8 | First stage at the highest tonnage | Small or moving plants |
| Cone | Squeeze, all round | 3 to 4, fine stage 2 to 3.5 | Second stage on, hard and abrasive | Clay, damp fines, steel |
| Horizontal-shaft impactor (HSI) | Hammer blow | 5 to 10 | Limestone, recycled concrete and asphalt | Abrasive rock |
| Vertical-shaft impactor (VSI) | Thrown rock | 1 to 1.5 on a rock bed, to 2.5 on anvils | Shape and sand, last stage | Reduction is what you need |
| Roll | Squeeze in one pass | About 2 to 4 | Soft, damp, few fines wanted | Hard, abrasive or big feed |
| Hammermill | Blow and grate | High | Soft, dry stone, shredding | Abrasive or wet feed |

The first five ratios are one maker's (fact `crh-ratio`), whose handbooks disagree: 6 to 8 or 3 to 5
for a gyratory. Ask what sizes a ratio uses. The rest is practice.

6. **Abrasion index decides impact or not.** A textbook, quoted by an equipment seller, calls
   impactors without a rock bed uneconomic above 0.15 (fact `crh-impact`). Granite is near 0.55.
   It's a cost rule: price your own blow bars. Recyclers run past it, since one machine replaces
   two.
7. **Keep the largest rock under 60 to 80% of the feed opening** (fact `crh-opening`), or slabs
   bridge.
8. **Take fines out before each crusher.** Capacity suffers once 0 to 5 mm passes 10% of the
   crusher's capacity.
9. **Topsoil and compost aren't crushed.** Shred and screen them.

### The setting, and what comes out

10. **Don't assume 80% passes the CSS.** A maker's rule says a cone gives 70 to 80% under it (fact
    `crh-under`). In a full-scale trial on granite, it was 58 to 68% at 16 mm, and about 64% at 20,
    interpolated (fact `crh-trial`). Belt-cut your own.
11. **Stay wider than the setting where the ring starts to bounce,** and never tighter than the
    maker's minimum (fact `crh-bounce`). Measure the CSS with the crusher empty, locked out and
    blocked, all round, and take the smallest. The lead-slug method is done with it running empty:
    only by a trained person, by the maker's procedure, from outside the chamber. Liners wear, so it
    opens.
12. **Need finer? Close the circuit, not the gap,** which costs tons, power and liners.

### Read a maker's table like a contract

13. **Look for four assumptions:** loose density, commonly 1.6 t/m³; fines already removed; choke
    fed; and tons *through* the crusher, not tons sold. Light feed scales down, by density. Heavy
    feed often doesn't scale up: power or force runs out.
14. **Two limits, and the lower wins:** volume and power, with crushing force a third in a cone. Low
    amps with a bouncing ring is force. High amps with an unfilled chamber is power.

### Power

15. **Bond's equation gives net power.** Use a *crushing* work index, sizes in microns, and turn
    short tons to metric. Average motor input ran 20 to 35% above net on secondary, tertiary and
    pebble crushers, no primaries: the same author's papers give both for the same number of data
    sets (facts `crh-idle`, `crh-idle-low`). Peaks go higher, so the maker picks the motor.
16. **Bond is a fit for middling sizes.** Textbooks give Kick's law to coarse breaking and
    Rittinger's to fine grinding, but Morrell's crusher fit doesn't back Kick: it needs about seven
    times as much per ton at 50 to 12.5 mm as at 400 to 100, where Kick says the same. Against that
    fit, matched at 50 to 12 mm, Bond reads about 2.4 times as much at 400 to 100 mm and 1.3 times
    at 200 to 50 and at 25 to 6 (worked here). Coarse rock breaks along flaws it already has, which
    his later size term allows for (fact `crh-coarse`), so Bond overstates a primary's average
    power. That isn't a margin for peaks.

### The loop

17. **Recirculation is set by the screen as much as the crusher.** By mass balance, with new feed
    going to the screen first, crusher tons = (new feed ÷ the share of undersize the screen recovers
    − undersize in the feed) ÷ share of discharge under the cut.

### When it goes wrong

| Sign | Usual cause | First move |
|---|---|---|
| Ring bounces all round | Packing: damp fines or clay, setting too tight | Cut feed, open the CSS; then scalp or wash |
| Ring bounces on one side | Segregated or off-center feed | Fix the chute and spreader |
| Flaky product | Half-full chamber, ratio too high, CSS far from product size | Choke feed; more ratio upstream |
| Too many fines | Ratio too high, fines in feed, impactor too fast | Scalp; spread the work over stages |
| Tons fall over weeks | Worn liners, blinded screen | Measure the CSS; check the screen |
| Bang, then a stall | Tramp steel | Stop; clear by rule 1; fix the magnet |

18. **Don't raise clamping pressure to stop a bounce.** The ring lifting is the overload protection.
19. **Shape is best near the CSS,** and with the chamber full (fact `crh-shape`). Fix a surging feed
    first: a surge bin and a level-controlled feeder.
20. **Manganese liners harden only when hammered** (fact `crh-manganese`). In sliding abrasion they
    stay soft and wash away.
21. **A magnet misses manganese.** A loose bucket tooth needs a metal detector.

### Worked examples

Made-up numbers, each solved two ways.

- **Power:** 300 metric tons an hour, crushing work index 16 kWh per short ton, F80 350 mm to P80 90
  mm. Bond gives 0.263 kWh per short ton, 0.290 per metric ton, so **87 kW net**, or **104 to 117
  kW** at the motor by rule 15. It's a primary, where Bond reads high: Morrell's fit gives about
  half. Don't take the energy bill from Bond, or buy a 90 kW motor on the lower figure: peaks size a
  jaw's motor.
- **A loop:** 300 t/h new feed, 30% already undersize, 55% of the discharge undersize. At 90% screen
  efficiency the crusher takes **442 t/h**. At 70%, from blinded cloth, it takes **616**.
- **A table's 320 t/h** at 1.6 t/m³ is 200 m³/h. With recycled concrete at 1.35 it's **270 t/h**
  through, and with 60% undersize and a 90% screen, **146 t/h** to sell.

```python
import math


def bond_kw(wi_short_ton, f80_mm, p80_mm, tonnes_per_hour):
    """Net power. wi in kWh per short ton, from a crushing test."""
    per_short = 10 * wi_short_ton * (1 / math.sqrt(p80_mm * 1e3) - 1 / math.sqrt(f80_mm * 1e3))
    return per_short * 1.10231 * tonnes_per_hour


def crusher_tph(new_feed, feed_undersize, product_undersize, screen_efficiency):
    """New feed goes to the screen first; all oversize goes to the crusher."""
    return (new_feed / screen_efficiency - feed_undersize * new_feed) / product_undersize


assert abs(bond_kw(16, 350, 90, 300) - 86.9) < 0.1
for e in (0.9, 0.7):
    c = crusher_tph(300, 0.3, 0.55, e)
    assert abs(e * (0.3 * 300 + 0.55 * c) - 300) < 1e-9  # undersize out equals new feed
```

**Second checks:** what leaves the plant equals new feed; for a secondary or tertiary, kWh per ton
at the meter sits above Bond's net; for a primary it can be well below.

## Mistakes

- **Judging choke feed by amps.** Look at the level.
- **A bigger crusher** when the screen was the limit.
- **Blow-bar life from limestone** used on river gravel.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Clearing | No written procedure, or people entering to pry rock | `BLOCKER` | Rules 1 and 2 |
| Blocking | Lockout with nothing holding the jaw, head or flywheel | `BLOCKER` | Rules 2 and 3 |
| Bounce | Ring moving in normal running, or clamping raised | `BLOCKER` | Rules 11 and 18 |
| Motor | Sized at Bond's net power | `GAP` | Rule 15 |
| Capacity | Table tons used as sold tons | `GAP` | Rules 13 and 17 |
| Setting | CSS not measured since a liner change | `DRIFT` | Rule 11 |

## Why

### Open the setting when the ring bounces

- **The advice:** give up a little fineness; the screen loop gets it back.
- **The reason:** packed rock has no voids left, so force climbs without breaking anything.
- **What others do, and why:** they tighten, since the table promises finer.
- **What it costs:** recirculation.
- **When to choose differently:** a bounce on one side: fix the chute.

### Trust a belt cut over a table

- **The advice:** measure size and tons on your rock.
- **The reason:** the trial above fell 2 to 12 points short of the rule's low end.
- **What others do, and why:** they use tables; a new plant has no rock yet.
- **What it costs:** an afternoon.
- **When to choose differently:** at first sizing, with a margin.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `crh-engulf` | A death in a cone, 2020 | [MSHA alert](https://www.msha.gov/data-reports/fatality-reports/2020/august-18-2020-fatality/fatality-alert) | "The miner entered the cone crusher to begin work when the material shifted and engulfed him." | 2026-12-29 | 2028-12-29 |
| `crh-block` | Off and blocked | [30 CFR 56.14105](https://www.ecfr.gov/current/title-30/section-56.14105) | "only after the power is off, and the machinery or equipment blocked against hazardous motion" | 2026-12-29 | 2027-12-29 |
| `crh-lock` | Locked switches | [30 CFR 56.12016](https://www.ecfr.gov/current/title-30/section-56.12016) | "Power switches shall be locked out or other measures taken" | 2026-12-29 | 2027-12-29 |
| `crh-start` | Warn first | [30 CFR 56.14200](https://www.ecfr.gov/current/title-30/section-56.14200) | "Before starting crushers" | 2026-12-29 | 2027-12-29 |
| `crh-swing` | A jaw freed by its toggle | [MSHA report, 2023](https://www.msha.gov/sites/default/files/Data_Reports/Fatals/Enforcement/2023/January%204%2C%202023%20-%20Final%20Report.pdf) | "the lower end of the swing jaw is no longer constrained" | 2026-12-29 | 2028-12-29 |
| `crh-ratio` | A gyratory's ratio, from the table | [Metso handbook, 7th ed.](https://metso.com/globalassets/insights/ebooks/metso-crushing-and-screening-handbook-edition7-en-web.pdf) | "Primary gyratory 6-8" | 2026-12-29 | 2028-12-29 |
| `crh-impact` | Where impactors stop paying | [A textbook, quoted by 911Metallurgist](https://www.911metallurgist.com/equipment/abrasion-index-tester/) | "non-autogenous impact crushers are considered uneconomic" | 2026-12-29 | 2028-12-29 |
| `crh-opening` | Top size | [Metso handbook](https://metso.com/globalassets/insights/ebooks/metso-crushing-and-screening-handbook-edition7-en-web.pdf) | "be in the range of 60 to 80% of the crusher intake opening’s size" | 2026-12-29 | 2028-12-29 |
| `crh-under` | A rule for cone product | [Metso, Basics](https://www.metso.com/globalassets/insights/ebooks/mo-basics-in-mineral-processing-handbook_lowres.pdf) | "From Cone 70-80%<CSS" | 2026-12-29 | 2028-12-29 |
| `crh-trial` | Percent over 22 mm and 16 to 22, at 16 mm CSS | [Bhadani and others, 2024, table 2](https://research.chalmers.se/publication/540091/file/540091_Fulltext.pdf) | "X01 16 46 21.0 21.0" | 2026-12-29 | 2028-12-29 |
| `crh-bounce` | The real minimum | [Metso](https://www.metso.com/insights/blog/aggregates/selecting-cone-crusher-chamber) | "The actual minimum setting is at which the crusher will operate without causing ring bounce." | 2026-12-29 | 2028-12-29 |
| `crh-idle` | Motor input over net, high | [Morrell method guideline, page 11](https://www.smctesting.com/documents/Morrell_method_for_determining_comminution_circuit_specific_energy_and_assessing_energy_utilization_efficiency_of_existing_circuits.pdf) | "the motor input power was on average 35% higher than the" | 2026-12-29 | 2028-12-29 |
| `crh-idle-low` | The same comparison, low | [Using the SMC Test](https://www.smctesting.com/documents/Using_the_SMC_Test.pdf) | "the motor input power was found to be on average 20% higher than the net" | 2026-12-29 | 2028-12-29 |
| `crh-coarse` | Coarse rock is weaker | [Morrell, technical note](https://www.smctesting.com/about/publications?task=download&file=publication_file&id=208) | "accommodates the decrease in average strength of the rocks being treated" | 2026-12-29 | 2028-12-29 |
| `crh-shape` | Least flaky at the setting | [Bhadani and others, 2024](https://research.chalmers.se/publication/540091/file/540091_Fulltext.pdf) | "The flakiness of the coarse product is lower at the CSS operation point" | 2026-12-29 | 2028-12-29 |
| `crh-manganese` | Work hardening | [Metso handbook](https://metso.com/globalassets/insights/ebooks/metso-crushing-and-screening-handbook-edition7-en-web.pdf) | "When the surface of Mn steel is under heavy impact or a compressive load, it hardens from the surface" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| MSHA, eCFR | Accidents and the law | US government |
| Bhadani and others, 2024 | The granite trial | CC BY |
| Metso, SMC Test, 911Metallurgist | Ratios, settings, power | Copyrighted; short quotes and facts |

Bond's own papers weren't opened. A maker's handbook gave the 1.6 t/m³ and the 10% fines limit. The
roll and hammermill rows, the lead-slug method, the sign table, choke feed's effect on shape and
rules 9 and 21 are practice, not read in a trial. No licensed or academic expert in the field has
reviewed this.
