# Bulk solids handling

Read this for moving and storing loose material: hoppers and bins that bridge, rathole or collapse,
feeders, belt conveyors, chutes and transfer points, stockpiles, segregation, bucket elevators,
screws, dust, and staying out from under it.

`rock-and-particles` takes the material itself, `crushing` and `screening-and-sizing` the machines
between the belts, `plant-flow-and-balance` tonnage through a plant, `friction-and-wear` liner life
and `machine-safety` guards and lockout. It builds on `statics-and-strength` (free bodies, stress,
buckling), basic friction from `friction-and-wear`, and `engineering-calculations` for units.

## Rules

**Nobody goes into a bin, or onto a pile over a running feeder, to make material move.** It buries
people faster than anyone can pull them out. Never stand under a bridge, or on one. Clear blockages
from outside.

**Plan the rescue before any entry. If someone is buried, stop everything, call for rescue, and
don't go in after them.** The US law depends on the site:

- **Metal, nonmetal and stone mines:** no entry until supply and discharge have stopped and are
  locked out, then a harness, a tight lifeline and a second person tending it (fact `bsh-entry`).
- **Grain elevators and mills:** nobody enters under a bridge (fact `bsh-bridge`) or walks on grain
  to make it flow, 29 CFR 1910.272.
- **Other plants:** usually a permit-required confined space, 29 CFR 1910.146. **Construction** has
  its own confined space rules, 29 CFR 1926 Subpart AA.
- **Farms:** those rules don't reach them (29 CFR 1928.21). The danger does, so work the same way.

### The basics

- **It isn't a liquid.** At rest it holds a slope. In a tall bin the walls carry much of the weight,
  so pressure levels off with depth (Janssen's equation).
- **Three different angles.** *Angle of repose*: the slope of a loose heap. *Internal friction*:
  grain on grain under pressure. *Wall friction*: grain on liner.
- **Cohesion** is strength with no load on it, from moisture, fines or clay. Squeezing, rest and
  vibration raise it (*consolidation*).
- **Mass flow:** everything moves when anything does, first in, first out. **Funnel flow:** a
  channel moves and the rest sits.
- **A bridge (arch)** spans the outlet. **A rathole** is an empty pipe above it. **Flooding** is
  aerated powder running like water.
- **Size volume with loose density,** loads with settled.

### Hoppers, bins and feeders

1. **Never set a hopper angle from the angle of repose.** Use wall friction on the real liner, at
   the real moisture. A 60° cone usually isn't steep enough for mass flow (fact `bsh-cone60`): it
   needs wall friction under about 12° to 14°, margin included, by Jenike's chart, and most plate
   isn't that slick (judgment). A wedge-shaped hopper can be flatter.
2. **Size the outlet for the worst rest, not the running week.** By the arching equation, width is
   strength over weight, and strength grows with hours at rest. A hopper that hangs up only on
   Mondays has a time problem.
3. **Never vibrate against a shut gate.** It packs the material. Use short bursts, outlet open and
   feeder moving.
4. **The feeder can spoil a good hopper.** Under a slot, a constant-pitch screw draws from the back
   end only (fact `bsh-screw`). So does a flat belt with parallel skirts: it fills there and has no
   room later. Make capacity grow toward the discharge: taper the skirts and gap, or step up the
   screw pitch.
5. **Control rate by feeder speed.** A half-shut gate makes a dead zone.
6. **A slicker wall raises pressure on the cone, the floor and the hoop.** It takes only the
   downward drag off the shell. Bins designed on too much wall friction have split (fact
   `bsh-slick`). Have an engineer check before relining.
7. **Draw from the center.** Off-center flow bends a round wall built only to stretch, a common
   cause of damage. A new side outlet is a structural change.
8. **If a bin dents, leans or cracks, clear people away and call a structural engineer.** Don't draw
   it down first: that can bring it down sooner (fact `bsh-instinct`).

### Belt conveyors

9. **Capacity = area × speed × loose density.** Area comes from trough and *surcharge angle*,
   usually 5° to 15° less than the angle of repose, and sometimes 20° (fact `bsh-surcharge`). Plan
   on about 80% of it (judgment).
10. **Slope limits are for the material, not the belt:** 12° for washed gravel, 20° for loose earth,
    by a US Navy manual. Friction of 0.5 alone would allow 27°.
11. **Pull = rolling resistance + lift.** Power at the pulley is pull times speed. Divide by the
    drive's efficiency for the motor, then leave room for starting.
12. **Slack tension keeps the pulley from slipping** (Euler's belt equation). At half a wrap with a
    weight or automatic take-up, a maker's factor is 0.84 of the pull on a bare pulley and 0.50
    lagged. With a screw take-up it's 1.2 and 0.8 (fact `bsh-slack`). Cure slip with lagging, wrap
    or a dry clean pulley before more take-up weight.
13. **Fit every inclined belt with a holdback or a brake.** US stone, metal and nonmetal mines must,
    wherever running back could hurt someone (fact `bsh-backstop`), whatever a sum says. To see how
    hard it pulls, compare lift with friction at half the design figure or less (judgment). If lift
    wins, a loaded belt runs backward when power fails. Don't count the belt's own weight: it
    balances.
14. **A belt climbs toward the end of the roll it touches first.** Square the structure, center the
    load, clean the rolls, and only then nudge an idler, from outside the guards if it's running. If
    the same part of the belt always wanders, suspect the belt or splice.
15. **Work on a belt only when it's stopped, locked out and blocked** (fact `bsh-block`), pulley
    cleaning included. **A lock doesn't hold a loaded incline or a take-up weight:** block both
    before anyone reaches in. Sound a warning before starting a belt you can't see all of. Guard
    head, tail, drive and take-up pulleys and every reachable pinch point. A stop cord isn't a guard
    or lockout.

### Transfers, piles and dust

16. **Land the load in the center, along the belt, at belt speed.** Keep drops short. For abrasive
    feed, let material land on material. For sticky feed, use steep slick walls with no ledges.
17. **To cut dust, close the openings, then shorten the drop.** Induced air goes with open area and
    the two-thirds power of drop height (fact `bsh-air`).
18. **For stone, start water near 0.5% by weight** and test from there. Sand needs more. Too much
    brings carryback, plugged chutes and blinded screens.
19. **A pile sorts itself.** Fines stay under the drop point and coarse rolls to the toe. Stack in
    thin layers, move the drop point, and reclaim across the layers.
20. **Plan on one feeder getting back about a tenth of a cone.** That's geometry, for one small
    outlet under the peak of a full cone. At **38° repose,** it's 19% if the crater stands at 45°,
    17% at 48°, 10% at 60° and 5% at 70°. It can never pass 25%, since a crater can't be flatter
    than the repose. Measure yours, and count live tons, not total.
21. **Weak dust still explodes.** Class St 1 is any KSt above zero up to 200 (fact `bsh-st1`). Coal,
    grain, wood, plastic, sulfur and many metal dusts need a hazard analysis by a qualified person.
    Limestone, sand and cement don't burn.
22. **Bucket elevator:** watch boot level, slip and alignment; combustible dust needs explosion
    protection. Never jog a choked leg: stop, lock out and dig out the boot. **Screw:** keep covers
    on, and run abrasive feed part full.

### Which method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| Janssen | Pressure at rest in a tall straight bin | Discharge, off-center flow, cone, squat bins |
| Arching equation | Outlet for cohesive fines | Lumps: they lock by size. Use 6 to 8 lumps wide (judgment) |
| Jenike's flow charts | Cones, and wedges 3 or more widths long | Pyramids: valleys are flatter than the walls |
| Friction plus lift | Belts to a few hundred meters | Long, curved or fast belts |
| Induced air | Material over 1/8 in | Powder, wind, open transfers |

### Worked examples

The numbers are made up. Each was solved two ways.

- **A bin 5 m across, 15 m deep,** 1500 kg/m³, wall friction 0.45, pressure ratio 0.4. A liquid
  would give 221 kPa. Janssen gives **90 kPa down and 36 kPa sideways.** Line it with something
  slick, 0.25, and they're **129 and 51.** The liner raised the hoop load by 42%.
- **A 150 m belt lifting 24 m** at 400 t/h and 1.75 m/s, belt 14 kg/m each way, idlers 22 kg/m,
  friction 0.025, extra-resistance factor 1.5. Friction 6.3 kN, lift 14.9, pull **21.2 kN, 37 kW at
  the belt.** With 210° of wrap, slack tension is 8.1 kN lagged (0.35) or 14.1 bare (0.25). Friction
  at half the design figure, with no extra factor, is 2.0 kN. Lift is seven times that, so **it runs
  back hard with no holdback.**
- **An 8,000 t cone** at 1.6 t/m³ and 36° repose: 13.6 m high, 18.7 m radius. One center feeder with
  a 65° drawdown gets **6.4%, 510 t.** Half the drop at its feed belt cuts induced air 37%; half the
  opening as well, 60% to 69%, by which power of area you trust.

```python
import math


def janssen(d, depth, rho, wall, k):
    z0 = d / (4 * wall * k)
    down = rho * 9.81 * z0 * (1 - math.exp(-depth / z0)) / 1000
    return down, k * down  # kPa


def live_fraction(repose, drawdown):
    a, b = (math.tan(math.radians(x)) for x in (repose, drawdown))
    return (a / (a + b)) ** 2


assert round(janssen(5, 15, 1500, 0.45, 0.4)[0]) == 90
assert round(janssen(5, 15, 1500, 0.25, 0.4)[1]) == 51
assert abs(live_fraction(36, 65) - 0.064) < 0.001
lift, friction = 63.5 * 24, 0.012 * 150 * (63.5 + 28 + 22)  # kg-force, half of 0.025
assert lift > friction  # it runs back; a low answer doesn't excuse a mine
```

**Second checks:** does pressure level off with depth? Which density?

## Mistakes

- **Beating or air-lancing from inside.** The hang-up lets go on you.
- **Silica law from memory.** A court stayed the 2024 US mine rule's dates (fact `bsh-silica`).
  Metal, nonmetal and stone mines are held to the older limit: respirable dust, in mg/m³, of 10 ÷
  (percent quartz in it + 2). `rock-and-particles` has it, and OSHA's. Control silica to 50 µg/m³ or
  less everywhere.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Entry | A person sent in, or no rescue plan | `BLOCKER` | Stop; first rule |
| Belt work | Belt moving, or locked but not blocked | `BLOCKER` | Rule 15 |
| Runback | An incline with no holdback or brake | `BLOCKER` | Rule 13 |
| Relining | A slicker liner, no structural check | `BLOCKER` | Rule 6 |
| Angle | A hopper set from angle of repose | `GAP` | Rule 1 |
| Feeder | A long slot over a constant-section feeder | `GAP` | Rule 4 |
| Dust | Combustible material, no hazard analysis | `BLOCKER` | Rule 21 |
| Capacity | Repose used as surcharge | `DRIFT` | Rule 9 |

## Why

### Test the material before drawing the hopper

- **The advice:** have wall friction and strength measured, at worst moisture and longest rest.
- **The reason:** a few percent of water can turn a free-flowing sand into one that holds a cliff.
- **What others do, and why:** they use 60°, because it cuts well from plate.
- **What it costs:** a lab test, against years of hammering.
- **When to choose differently:** coarse, dry, washed stone.

### Fix the feeder before the hopper

- **The advice:** look at which end of the slot moves before cutting steel.
- **The reason:** a new cone over the same feeder ratholes again.
- **What others do, and why:** they blame the material, since the feeder still makes rate.
- **What it costs:** a tapered interface or a new screw.
- **When to choose differently:** a round outlet, or one no longer than it's wide.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `bsh-entry` | US surface metal and nonmetal mines | [30 CFR 56.16002](https://www.ecfr.gov/current/title-30/section-56.16002) | "until the supply and discharge of materials have ceased and the supply and discharge equipment is locked out" | 2026-12-29 | 2027-12-29 |
| `bsh-bridge` | US grain elevators and mills | [29 CFR 1910.272](https://www.ecfr.gov/current/title-29/section-1910.272) | "Employees shall not enter bins, silos, or tanks underneath a bridging condition" | 2026-12-29 | 2027-12-29 |
| `bsh-cone60` | 60° isn't mass flow | [AIChE, Maynard, 2013](https://www.aiche.org/sites/default/files/cep/20131125_1.pdf) | "is usually not sufficient to provide mass flow for most bulk solids" | 2026-12-29 | 2028-12-29 |
| `bsh-screw` | Constant pitch draws at the back | [Chemical Engineering, Mehos and Morgan](https://www.chemengonline.com/hopper-design-principles) | "the formation of a flow channel at the back of the hopper over the first flight" | 2026-12-29 | 2028-12-29 |
| `bsh-slick` | Low wall friction split bins | [Carson, Silo Failures, 2000](https://www.chemengonline.com/wp-content/uploads/2017/05/jenikejohanson_white-paper.pdf) | "resulting in much higher wall pressures in the hopper than was assumed by the designer" | 2026-12-29 | 2028-12-29 |
| `bsh-instinct` | Drawing down can make it worse | [Carson, Silo Failures, 2000](https://www.chemengonline.com/wp-content/uploads/2017/05/jenikejohanson_white-paper.pdf) | "the common instinct to lower the silo fill level, can cause a failure to occur with greater speed" | 2026-12-29 | 2028-12-29 |
| `bsh-surcharge` | Surcharge is under repose | [Olsen and Rahal, Paste 2023](https://papers.acg.uwa.edu.au/d/2355_56_Olsen/56_Olsen.pdf) | "This angle usually is 5 degrees to 15 degrees less than" | 2026-12-29 | 2028-12-29 |
| `bsh-slack` | Wrap, bare, lagged; then screw take-ups | [Martin, pulley selection](https://martinsprocket.com/docs//partinterchange/cp-77.pdf) | "180 0.84 0.5 1.2 0.8" | 2026-12-29 | 2028-12-29 |
| `bsh-block` | US surface metal, nonmetal and stone mines | [30 CFR 56.14105](https://www.ecfr.gov/current/title-30/section-56.14105) | "only after the power is off, and the machinery or equipment blocked against hazardous motion" | 2026-12-29 | 2027-12-29 |
| `bsh-backstop` | The same mines, inclined belts | [30 CFR 56.14113](https://www.ecfr.gov/current/title-30/section-56.14113) | "Backstops or brakes shall be installed on drive units of inclined conveyors to prevent the conveyors from running in reverse" | 2026-12-29 | 2027-12-29 |
| `bsh-air` | Openings matter most | [NIOSH RI 9701, 2019](https://arlweb.msha.gov/regs/comments/2019-18478/AB36-COMM-50-7.pdf) | "The most important parameter in the air induction equation is AU, the opening through which the air induction occurs" | 2026-12-29 | 2028-12-29 |
| `bsh-silica` | Mine silica dates are stayed | [Federal Register, 2026-04-06](https://www.federalregister.gov/d/2026-06584) | "following a judicial stay of the compliance deadlines established in the 2024 final rule" | 2026-12-29 | 2027-03-29 |
| `bsh-st1` | Weak dusts are explosible | [HSE, HSG103](https://www.hse.gov.uk/pubns/priced/hsg103.pdf) | "St 0 0 St 1 > 0 ≤ 200" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| eCFR and Federal Register | Entry, belts, silica | US government |
| NIOSH RI 9701, read from MSHA's docket | Belts, transfers, dust | US government |
| HSE HSG103 | Dust classes | Open Government Licence |
| The rest, in the table | Bins, feeders, belts | Copyright; short quotes |

The Conveyor Equipment Manufacturers Association handbook, ISO 5048, DIN 22101, the silo load codes
and NFPA's dust standards are sold and weren't read. Tracking, sand's water and lump rules are from
practice. No licensed or academic expert in the field has reviewed this.
