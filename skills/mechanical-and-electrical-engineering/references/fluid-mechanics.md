# Fluid mechanics

Read this for moving a liquid, air or dust on purpose: a pump that won't make its flow, air
pressure that sags at the tool, a slow cylinder, dust left in a duct, a wash or coolant line, water
hammer, a flow meter you doubt, and whether to pay for a flow simulation.

It builds on `thermodynamics-and-fluids`, which holds gas laws, leaks, receivers, pressure tests
and suction head, and `property-data` for densities and viscosities. `reading-fluid-schematics`
takes the drawing and stored pressure, `systems-and-energy` the speed laws, and
`bulk-solids-handling` dust made by falling material.

## Rules

### The basics

Fluid flows from high total energy to low. In a steady pipe the same mass passes every section, so
half the area means twice the speed. Turbulent friction grows with about the square of the flow. A
pump or fan runs where its curve crosses the system's. **So a pressure alone says little: get
pressure and flow together, while it's running.**

### What to measure first

| Trouble | Measure | Why |
|---|---|---|
| Pump | Suction and discharge pressure, flow, shaft direction and speed | Puts the running point on the maker's curve |
| Air tool or cabinet | Pressure at the tool, header and compressor, tool running | With no flow every gauge reads alike |
| Cylinder | Stroke time each way, pressure in both ends | Finds which end is starved or choked |
| Duct | Velocity pressure across the duct, static pressure at hood and fan, air temperature | Speed carries dust; density changes both |
| Spray | Pressure at the nozzle, bucket and stopwatch | Shows wear and line loss |

### Rules of work

1. **Make it safe before you open it.** Lock out, bleed air and oil, block what can fall, let hot
   water cool. Dust that can burn, aluminum above all, may flash if you hammer, vacuum or blow a
   duct: stop the line and get a dust hazard analysis first (`shop-safety-program`). Wear eye
   protection near air and spray. Hearing rules start at 85 decibels over a shift (fact
   `flm-noise`).
2. **Plot the running point before you buy anything.** Under the curve, the pump is at fault:
   direction, speed, wear, air or cavitation. On the curve but far left, the system is choking it.
   Far right, resistance is missing, as with an open bypass.
3. **After any electrical work, check rotation first.** A reversed centrifugal pump still pumps, at
   half to two-thirds of its pressure (fact `flm-rotation`). A reversed centrifugal fan also still
   blows. A qualified person jogs it, uncoupled if the impeller is threaded on.
4. **Find the restriction before you raise pressure or add a compressor.** Compressor to point of
   use should lose much less than 10% (fact `flm-loss`). Most of it usually goes in the hoses,
   couplings and filters near the tool.
5. **Diameter beats everything.** Pipe loss at one flow falls as about the fifth power of the bore.
   One size up on the worst short piece is usually the cheapest repair.
6. **Put a receiver on the tool's side of the restriction.** By the compressor it can't push air
   through a hose that's too small. **A tank can burst.** Use one stamped to the ASME code and
   rated above the most the compressor can make, with its own gauge, drain and safety valve, and
   nothing that can shut between tank and safety valve (fact `flm-receiver`). It stays charged when
   the header is off, so give it a lockable, venting shutoff, and drain it often.
7. **A lightly loaded air cylinder is timed by its exhaust, not its pressure.** Its steady speed
   follows the exhaust's effective area over the piston area (fact `flm-cyl`). Raising the
   regulator mostly burns air.
8. **Keep dust moving everywhere.** One federal rule recommends at least 4,500 feet a minute in
   branches and 3,500 in mains for grinding wheels (fact `flm-duct`). Slowing the fan or capping a
   branch drops the main below that. Recheck every section after any change.
9. **Move the hood closer before you buy a bigger fan.** Capture falls with the square of distance
   (fact `flm-capture`).
10. **Correct for density.** Fan curves assume 0.075 pounds per cubic foot. Hot or high-altitude
    air is thinner: velocity from a Pitot tube goes up, mass moved and fan pressure go down.
11. **Close long lines slowly.** A valve that shuts faster than a pressure wave's round trip gives
    the full surge (fact `flm-hammer`): about 54 psi per foot a second in water-filled steel pipe.
12. **Give a flow meter straight pipe,** and correct a gas orifice for real pressure. One bend
    needs from 6 to 44 diameters ahead of an orifice, more as the hole nears the pipe's size. Older
    manuals stop at 18, and later tests lengthened the table (fact `flm-straight`). Use the meter
    maker's current figure.

### Methods and where they stop

| Method | Use it for | Stops when |
|---|---|---|
| Bernoulli with a loss term | Steady flow between two points | Gas pressure falls over about 10%; surges |
| Friction factor (Swamee-Jain) and loss coefficients | Pipe and fittings, turbulent | Reynolds number under 4,000: use 64/Re below about 2,000. Fittings close together don't add up |
| Pump curve against system curve | Running point, two pumps | The curve is for water: thick liquid needs correction |
| Momentum balance | Force on a bend, nozzle or jet | You left out pressure times area, usually the larger part |
| Manning | Drains and trenches flowing by gravity | Steep, short or backed-up runs |
| Simulation (CFD) of the Navier-Stokes equations | A shape no table covers | No mesh study and no measurement |

### Jobs

**A pump that won't make its flow.** Its curve is H = 120 − 0.004Q² (feet, gallons a minute).
Gauges at one height read 0 suction and 34 psi discharge; a clamp-on meter reads 40. Head is 34 ×
2.31 = 78.5 ft, plus 0.4 for the smaller outlet, so 79. The curve gives 113.6 at 40, so the pump is
at fault, not the piping. By the speed laws it acts like one turning at 84% of its speed: check
rotation, then speed, then wear. A new impeller comes last.

**Pressure that sags at the cabinet.** It draws 90 scfm through 80 ft of 3/4 in pipe, a
filter-regulator and 25 ft of 1/2 in hose. From 105 psig the pipe takes 4.9 psi, the filter set 7
and the hose about 13.5, which leaves 80. A 3/4 in hose takes 1.7 and leaves 91. To get that with
the old hose the whole plant would run near 115 psig. It's still 13% down: 1 in pipe gets 95, and
the filter set's 7 is next. Couplings add more, so check with a gauge at each joint, cabinet
running. **A hose this size whips hard if it lets go.** Shut and bleed the line before changing it,
and fit a flow-check valve (air fuse) at the supply and restraints at the couplings. Construction
rules require a device at the supply over 1/2 in (fact `flm-whip`), and it's right in any shop.

**Dust left in a 10 in main.** Stop, assess the dust hazard, then clean. Aluminum and steel dust
shouldn't share a duct. Built for 2,100 cfm (3,850 ft/min), it carries 1,250 since a station came
off: 2,290, too slow. First choice: a screened, metered gate where the station was, so the main
gets its air back at the old fan speed. If the fan was slowed too, 1.68 times the speed takes 4.7
times the power and puts 2.8 times the stress in the wheel (fact `flm-wheel`): never pass the
maker's maximum safe speed. Or refit for the flow: 8 in gives 3,580, barely over the 3,500.

**A cylinder that's slow.** A 4 in bore with a 1 in rod must extend 12 in in 1 s, so 305 mm/s. The
rod side is 7,600 mm². Effective exhaust area = 305 × 7,600 / 200,000 = 11.6 mm² (a valve Cv of 1
is about 17) for valve, tube, fittings and muffler together, and allow a third more for starting
and cushioning. Restrictions in series add as 1/S², so a 10 mm² tube holds a 20 mm² valve to 8.9.
In a simulation run for this module, 60 to 100 psig cut a light stroke by 1%; doubling the exhaust
area cut it by 39%. Locked out and bled, change a clogged muffler first, then tube and valve, or
fit a quick-exhaust valve. Twice the speed hits the end cap with four times the energy, so reset
the cushions, and have guard and light-curtain distances rechecked (`machine-safety`). If the load
needs over half the thrust, pressure does matter.

**A wash or coolant line.** Twice the pressure gives 1.41 times the flow, twice the jet force and
2.8 times the power. If flow rose and pressure fell with nothing changed, a nozzle is worn or
missing, or something leaks: bucket-test one against a new one at the same pressure. Heating an
open tank from 70 to 180 °F takes 16 ft from the suction head, so a pump that was fine cold can
cavitate hot. Opening the discharge makes that worse.

### Second checks

- Work the flow back from a second reading: motor power, a bucket, or a tank's level.
- Two pumps side by side on one pipe never give double: the system curve doesn't change.

```python
from math import pi, log10, sqrt
def factor(re, rr):                      # Swamee-Jain, turbulent only
    return 0.25 / log10(rr/3.7 + 5.74/re**0.9)**2
def air_drop(scfm, bore_in, length_ft, psia, rough_ft=0.00015, R=53.35, T=528, g=32.174):
    d = bore_in/12; area = pi*d*d/4
    m = scfm*0.0752/60                   # lb/s
    f = factor(4*m/(pi*d*1.22e-5), rough_ft/d)
    a = f*length_ft/d*(m/area)**2*R*T/g
    p, n = psia*144, 5000
    for _ in range(n): p -= a/(2*p)/n    # second way: step along the pipe
    out = sqrt((psia*144)**2 - a)        # first way: closed form
    assert abs(out - p) < 1
    return psia - out/144
assert abs(air_drop(90, 0.824, 80, 119.7) - 4.85) < 0.15
assert abs(air_drop(90, 0.5, 25, 107.8, 5e-6) - 13.5) < 0.2
assert abs(air_drop(90, 0.75, 25, 107.8, 5e-6) - 1.7) < 0.1
```

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Pump flow and head both low | Reversed, slow, worn, air | Direction; strobe; then shutoff head against the curve, briefly, centrifugal only |
| Pump rattles, worse hot or wide open | Cavitation; air drawn in | Throttle the discharge: cavitation quiets. Air shows as bubbles in a clear line |
| Air fine idle, low when running | Small hose, clogged filter | Gauge walk with the tool on |
| Air low everywhere | Leaks, demand, compressor | Everything off for an hour: still loading means leaks. If not, flow at the nameplate figure means demand, under it the compressor |
| Dust near one elbow | Low speed, leak upstream, dent | Traverse both sides of it |
| Fan loud, flow low | Elbow at the inlet, reversed, belt slip | Static pressure and speed against its curve |
| Bang when a valve shuts | Surge; loose pipe | Slow the closing |

## Mistakes

- Reading a gauge with nothing flowing, then blaming the tool.
- Believing one Pitot reading at the center, close to an elbow. Traverse in straight duct.
- Deadheading a gear or piston pump to test it. It can burst something; so can a boiling
  centrifugal.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Burnable dust in a duct | No hazard analysis, mixed metals | `BLOCKER` | Stop; qualified review |
| Pump or compressor bought | No running point or gauge walk | `GAP` | Measure under load |
| Duct changed | Section speeds not redone | `GAP` | Recalculate and traverse |
| Quick valve on a long line | No surge figure | `GAP` | Slow it or fit an arrester |
| Added receiver or big hose | No safety valve, no whip protection | `BLOCKER` | Take it out of service |
| Air pressure setting | Crept up over the years | `DRIFT` | Fix the restriction, turn it down |

## Why

**Measure before buying (rules 2 to 4).** A wrong diagnosis costs a pump and leaves the fault. Many
shops turn up the pressure because it's quick and often works, but it feeds leaks every hour after.
Do it as a dated stopgap.

**When a simulation earns its cost.** Use one when the shape is odd, the flow separates and a wrong
build costs more than the study. Ask for three meshes: if the answer moves by 7, then 7 again, it
isn't converged. For pipe, duct and fans, tables and a gauge win. Hire a specialist for surge in a
plant, two-phase flow, or anything that relieves a hazard.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `flm-noise` | Hearing program starts at 85 dB over 8 hours | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/section-1910.95) | "equal or exceed an 8-hour time-weighted average sound level (TWA) of 85 decibels" | 2026-12-29 | 2027-12-29 |
| `flm-rotation` | A reversed pump makes half to two-thirds pressure | [Hydraulic Institute](https://pumps.org/2021/09/23/why-pump-pressure-lower-than-expected) | "reaches about half to two-thirds of the pressure you expect, and has a very low flow rate" | 2026-12-29 | 2028-12-29 |
| `flm-loss` | Air system loss target | [DOE sourcebook](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "should have a pressure loss of much less than 10 percent of the compressor’s discharge pressure" | 2026-12-29 | 2028-12-29 |
| `flm-cyl` | Choked flow has a ceiling, so exhaust area sets the speed; the 200,000 is derived here | [NASA](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html) | "There is a maximum airflow limit that occurs when the Mach number is equal to one" | 2026-12-30 | 2028-12-30 |
| `flm-duct` | Grinding dust duct speeds | [29 CFR 1910.94](https://www.ecfr.gov/current/title-29/section-1910.94) | "recommended minimum duct velocity of 4,500 feet per minute in the branch and 3,500 feet per minute in the main" | 2026-12-29 | 2027-12-29 |
| `flm-receiver` | Gauge and safety valve on every receiver | [29 CFR 1910.169](https://www.ecfr.gov/current/title-29/section-1910.169) | "No valve of any type shall be placed between the air receiver and its safety valve or valves." | 2026-12-30 | 2027-12-30 |
| `flm-whip` | Hose failure device, construction | [29 CFR 1926.302](https://www.ecfr.gov/current/title-29/section-1926.302) | "shall have a safety device at the source of supply or branch line to reduce pressure in case of hose failure" | 2026-12-30 | 2027-12-30 |
| `flm-wheel` | Fan wheel forces | [DOE fan sourcebook](https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf) | "the forces on shafts, blades, and bearings are proportional to the square of the rotational speed" | 2026-12-30 | 2028-12-30 |
| `flm-capture` | Capture falls with distance squared | [NIOSH, MSHA docket copy](https://arlweb.msha.gov/regs/comments/2019-18478/AB36-COMM-50-7.pdf) | "The capture velocity of the hood decreases inversely with the square of the distance from the" | 2026-12-29 | 2028-12-29 |
| `flm-hammer` | A fast close makes a shock wave | [DOE handbook 1012, vol. 3](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf) | "A shock wave results because of this rapid loss of kinetic energy" | 2026-12-29 | 2028-12-29 |
| `flm-straight` | Orifice straight lengths were revised; 6 to 44 is its table 1 | [Reader-Harris, NEL, 1998](https://nfogm.no/wp-content/uploads/2019/02/1998-22-The-Revision-of-ISO-5167-an-Update-Reader-Harris-NEL.pdf) | "Revised straight lengths based on an analysis of these data" | 2026-12-30 | 2027-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| DOE, NASA, NIOSH, federal rules | Air, fans, dust, cylinders, meshes | US government works |
| Hydraulic Institute; NEL | Rotation; meters | Copyright; quoted briefly |

Not read: the Hydraulic Institute's paid standards (ANSI/HI 9.6.1 covers suction margin), NFPA 660,
the orifice standard ISO 5167-2 and the industrial ventilation manual. The jobs are made up, worked
two ways here; the cylinder model isn't checked against a real one. No licensed or academic expert
in the field has reviewed it.
