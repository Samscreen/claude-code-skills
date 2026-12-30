# Systems and energy

Read this for a whole machine or process rather than one part of it: where the energy goes, whether
a savings or efficiency claim can be true, how fast a coupled system settles, and how to build,
shrink and check a model that mixes mechanical, electrical, fluid and thermal parts.

`thermodynamics-and-fluids` holds the first law for each device, `heat-transfer` the coefficients,
`circuits-and-motors` the motor, `controls-and-signals` tuning, and `engineering-calculations` units
and uncertainty. This module joins them. It builds on those five, on `differential-equations` and
`applied-mathematics`, and on `property-data` for the numbers that go in.

## Rules

1. **Draw the boundary first, and write what crosses it:** mass, heat, work, electricity. A motor
   outside the duct heats the air by shaft work only.
2. **Write the same sentence for every balance:** rate in − rate out + rate made = rate stored. Mass
   and energy are never made. Entropy is made and never destroyed, so a negative result means the
   claim is impossible.
3. **Steady means the stored term is zero, not small.**  A furnace test shorter than three time
   constants measures the brick too.
4. **Keep power and energy apart.** Amps size wire and breaker, kW a demand charge. kWh is the bill
   for use.
5. **Follow the loss to where it lands.** Friction, motor loss, throttling and light end as heat
   somewhere, helping or needing to be cooled away.
6. **Ask quality as well as quantity.** Exergy is the most work you could get as something settles
   to its surroundings (fact `sye-exergy`): of 100 kW of heat with surroundings at 20 °C, 12 kW from
   60 °C, 66 kW from 600 °C. It ranks losses, not costs.

### Checking a claim about real equipment

| Claim | Balance to write | What it usually leaves out |
|---|---|---|
| Heat pump or chiller COP | Carnot at the **refrigerant's** mean temperatures, then entropy | The approach at each coil, defrost, fans, pumps, backup heat |
| Plug-in heater "saves energy" | Watts in = heat out, for every resistance heater | It can only heat less space or for less time |
| Power-factor box for a home | Real power, not current | The bill doesn't fall (fact `sye-pf`) |
| Premium motor on a fan or pump | Load × (speed ratio)³ ÷ efficiency | It runs faster, so the load rises (facts `sye-speed`, `sye-slip`) |
| Variable-speed drive | The system curve, with its static head | The cube law holds only where friction is all of the head |
| Heat recovery from a compressor | Over 80% of the power is there as heat (fact `sye-caheat`) | Somebody has to need it, then and there |

7. **Field figures run under the plate.** In a US cold-climate study, most had a seasonal COP of 1.2
   to 2.5 before backup heat (fact `sye-field`). Ask what was metered.
8. **Nobody measures savings.** They're a gap between a meter and a guess at what would have
   happened (fact `sye-absent`). Carry the uncertainty of the guess: with a regression on monthly
   bills, uncertainty ÷ savings ≈ 1.26 · t · (CV/F) · √((1 + 2/n)/m). CV is the fit's scatter, t at
   n − 2, F the fraction saved, n and m the months before and after. The 1.26 is a fit, good to
   about 10% (fact `sye-savings`), drifts away from 6 or 7 months (fact `sye-months`), and fails on
   daily data.

### One set of equations for every domain

| Domain | Effort | Flow | Stores | Loses |
|---|---|---|---|---|
| Electrical | Voltage | Current | Capacitor, inductor | Resistor |
| Mechanical | Force, torque | Speed | Spring, mass | Damper, friction |
| Fluid | Pressure | Volume flow | Compliance, tank, moving slug | Valve, pipe |
| Thermal | Temperature | Heat rate | Heat capacity only | Thermal resistance |

9. **Know where the analogy breaks.** Effort × flow is power in the first three rows. In the thermal
   row it isn't, because heat is already power; the honest flow is entropy (fact `sye-pseudo`).
   Nothing in the thermal row acts like a mass, so a passive network of thermal resistances and
   capacities never rings by itself. A controller with a delay can make it, and so can liquid
   circulating by its own heat.
10. **Count independent stores to get the number of states** (fact `sye-states`). Two masses on a
    rigid shaft are one store. Write one first-order equation for each: ẋ = Ax + Bu. The time
    constants are −1/λ for the real eigenvalues of A.
11. **Couple both ways or say why not.** A hot winding has more resistance, so it makes more heat.
    An oil leak warms the oil, which leaks more. One-way models miss the point where these run away.
    A cylinder's oil and hose are a spring: 2,000 kg on 20 cm² with 1.8 L of oil shut in on one
    side, at an assumed 0.9 GPa, rings near 5 Hz, and near 7 with as much shut in on the other, so a
    fast valve shakes it. A tank's heating time constant moves with its level.
12. **Linearize only about a real operating point** (fact `sye-linear`), then try the full equation
    at the edge of the range. Valves (flow as √Δp), fans and radiation bend most.
13. **Shrink a model by its slowest parts.** Add half of the largest time constant you drop to the
    delay, half to the one you keep, and all of the smaller ones to the delay (fact `sye-half`). For
    lags of 100, 20, 4 and 1 s: one lag of 110 s and a delay of 15 s, never more than 4.4% from the
    full step response.
14. **In dimensional analysis, one missing variable ruins the answer** and an extra one only adds a
    group (fact `sye-dims`). A scale model holds only if every group that matters matches. When two
    can't, such as Reynolds and Froude for a ship, say which you let go.

### Validating a model

15. **Tune on one set of data, test on another.** State the range tested, and don't use the model
    outside it.
16. **Rank inputs by effect × doubt.** Move each by its own uncertainty, not a flat 10%. Measure the
    top two better.
17. **Close the balance on the measurements first.** If heat in and out disagree by 15%, no model
    can be checked to 5%. For monthly building models, US federal practice accepts ±5% bias and 15%
    scatter (fact `sye-calib`).

A runaway heater, a pressurized cylinder or stored charge can kill in the state the model calls
"steady". A model never replaces a relief valve, a limit switch or a lockout. Size those by code;
ask who must sign.

### Worked examples, with made-up numbers

**A heat pump sold as COP 5.2, air at −10 °C, water heated from 45 to 50 °C.** Carnot from the air
to the leaving water is 323.15 ÷ 60 = 5.39, so it looks possible. But refrigerant must be colder
than the air and hotter than the water. With 6 K and 4 K, and the water at its mean of 47.5 °C:
324.65 ÷ 67.5 = 4.81. *Second way, entropy for each kW of work:* out, 5,200 ÷ 324.65 = 16.02 W/K;
in, 4,200 ÷ 257.15 = 16.33 W/K. Entropy would be destroyed, so the claim is false for those coils.
Heating cold water from 20 °C, the limit is 5.70 and it could be true. Ask for the test point.

**A savings claim.** Twelve months before, three after, 12% scatter, 8% saved. At 90% confidence t =
1.812, and the uncertainty is 214% of the savings: nothing is shown. A full year after brings it to
107%, still nothing. For ±50% with a year after, the savings must reach 17%. *Second way:* 20,000
simulated years gave a half-width of 8.1% of use for twelve months, against the formula's 8.5%, and
for three months 11% in winter but 20% in summer, against 17%.

**Oven off overnight?** Held 180 K above the room with UA = 22.2 W/K, it loses 4.0 kW: 48 kWh in 12
h. Off, its 0.20 MJ/K cools with a time constant of 2.5 h and stores 9.9 kWh to come back, plus
losses. Off saves up to 38 kWh, before labor, demand or cracking. With one heater, off always wins
on energy, because a cooler oven loses less. A heat pump that falls back on resistance heat to
recover can break that.

**A winding that heats itself,** solved by formula and by stepping through time:

```python
import math
P0, Ta, R, C, a = 300, 40, 0.25, 1200, 0.00393  # W at 20 °C, °C, K/W, J/K, 1/K for copper
g = R * P0 * a; assert g < 1                    # feedback; 1 runs away
T_end = Ta + R * P0 * (1 + a * (Ta - 20)) / (1 - g)
tau = R * C / (1 - g)
T, dt, t63 = Ta, 0.1, None
for i in range(60_000):
    T += dt * (P0 * (1 + a * (T - 20)) - (T - Ta) / R) / C
    if t63 is None and T - Ta >= (1 - math.exp(-1)) * (T_end - Ta):
        t63 = (i + 1) * dt
assert abs(T - T_end) < 0.01 and round(T_end) == 155  # 115 °C without feedback
assert abs(t63 - tau) < 1 and round(tau) == 425       # 300 s without feedback
assert round(1 / math.sqrt(g), 2) == 1.84             # current ratio that runs away
```

### Second checks

- Add the outputs and losses. They must equal the input, to within the meters' error.
- Run each claim to its limit: no load, no flow, equal temperatures.
- Compare it with a nameplate, a fuel bill or a surface temperature.

## Mistakes

- **Taking Carnot between air and water,** which lets an impossible COP pass.
- **Counting a loss twice,** in the motor's efficiency and again as heat to the room.
- **Using time constants of separate parts.** Coupling shifts them all.
- **Calling a machine 95% efficient** without saying from what to what.
- **Reporting percent saved** uncorrected for weather, output or hours.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Second law | An efficiency or COP above the limit at the real coil temperatures | `BLOCKER` | Entropy balance |
| Runaway | Loss that grows with temperature, modeled as fixed | `BLOCKER` | Couple it, find the limit |
| Boundary | None drawn, or two in one sum | `GAP` | Draw it, list crossings |
| Savings | A percentage with no baseline or uncertainty | `GAP` | Rule 8 |
| Motor swap | Savings from efficiency alone on a fan or pump | `GAP` | Correct for speed |
| Validation | Tuned and tested on the same data | `GAP` | Hold data back |
| Range | Model used outside what was tested | `DRIFT` | State it, retest |

## Why

### A balance before a brand

**The advice:** write the balance and the limit before you read the brochure. **The reason:** a
balance needs few numbers and rejects a false claim outright. **What others do, and why:** they
compare catalog efficiencies, which is quick. **What it costs:** an hour. **When to choose
differently:** when both carry a rating from the same test procedure.

### The smallest model that answers

**The advice:** start with one store and add a second only when the check fails. **The reason:**
each part adds numbers to guess, and a model with many can fit anything. **What others do, and
why:** they start with full detail, since software makes it easy. **What it costs:** you rebuild at
times. **When to choose differently:** when local peaks matter, such as a hot spot, which a lumped
model can't see.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sye-exergy` | What exergy is | [MIT 2.813 slides, 2012](https://web.mit.edu/2.813/www/Class%20Slides%202012/Exergy.pdf) | "Exergy is the amount of work obtainable when some matter is brought to a state of thermodynamic equilibrium" | 2026-12-29 | 2028-12-29 |
| `sye-pf` | Power-factor boxes | [NIST TN 1654](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote1654.pdf) | "homeowner’s electric bill will not decrease" | 2026-12-29 | 2028-12-29 |
| `sye-speed` | 0.8 points, from a 70% load | [US DOE motor guide, 2014](https://www.energy.gov/sites/prod/files/2014/04/f15/amo_motors_handbook_web.pdf) | "from 1,750 to 1,760 RPM, results in a 0.8% increase in the load" | 2026-12-29 | 2028-12-29 |
| `sye-slip` | How much faster | [US DOE motor guide, 2014](https://www.energy.gov/sites/prod/files/2014/04/f15/amo_motors_handbook_web.pdf) | "motors rotate only 5 to 10 RPM faster than standard efficiency models" | 2026-12-29 | 2028-12-29 |
| `sye-caheat` | Heat from a compressor | [US DOE sourcebook, v3](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "More than 80 percent of the electrical energy going to a compressor becomes available heat" | 2026-12-29 | 2028-12-29 |
| `sye-field` | Heat pumps in the field | [BNL field study](https://www.osti.gov/servlets/purl/2000471) | "most units had a seasonal COP between 1.2 and 2.5" | 2026-12-29 | 2027-12-29 |
| `sye-absent` | Savings aren't measured | [FEMP M&V Guidelines 4.0](https://www.energy.gov/sites/prod/files/2016/01/f28/mv_guide_4_0.pdf) | "cannot be measured because they represent the absence of energy or water use" | 2026-12-29 | 2027-12-29 |
| `sye-savings` | The 1.26 formula | [BPA uncertainty study, 2017](https://www.bpa.gov/-/media/Aep/energy-efficiency/evaluation-projects-studies/uncertainty-methods-comparisons-final.pdf) | "arriving at the equation with the 1.26 factor which they said “holds to within about 10% accuracy.”" | 2026-12-29 | 2028-12-29 |
| `sye-months` | Where it drifts | [BPA uncertainty study, 2017](https://www.bpa.gov/-/media/Aep/energy-efficiency/evaluation-projects-studies/uncertainty-methods-comparisons-final.pdf) | "deviates for reporting periods less than or greater than about 6 to 7 months" | 2026-12-29 | 2028-12-29 |
| `sye-pseudo` | Heat isn't a true flow | [arXiv 2004.13971](https://arxiv.org/pdf/2004.13971) | "product of the effort variable and the flow variable is no longer a power" | 2026-12-29 | 2028-12-29 |
| `sye-states` | How many states | [MIT 2.14 handout](https://web.mit.edu/2.14/www/Handouts/StateSpace.pdf) | "independent energy storage elements in the system" | 2026-12-29 | 2028-12-29 |
| `sye-linear` | Linearize near a solution | [Åström and Murray, 2020 text](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf) | "the linearization of a system only near a solution" | 2026-12-29 | 2028-12-29 |
| `sye-half` | The half rule | [Skogestad and Grimholt, 2012](https://skoge.folk.ntnu.no/publications/2012/skogestad-improved-simc-pid/PIDbook-chapter5.pdf) | "time constant (lag) is distributed evenly to the effective delay" | 2026-12-29 | 2028-12-29 |
| `sye-dims` | One missing variable | [Sonin, MIT 2.25 notes](https://web.mit.edu/2.25/www/pdf/DA_unified.pdf) | "a set which omits even one independent quantity that affects the value of" | 2026-12-29 | 2028-12-29 |
| `sye-calib` | Monthly model tolerance | [FEMP M&V Guidelines 4.0](https://www.energy.gov/sites/prod/files/2016/01/f28/mv_guide_4_0.pdf) | "Monthly MBEmonth ± 5% Cv(RMSEmonth) 15%" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, US DOE, FEMP, Brookhaven | Claims, motors, field data | US government works; read, quoted |
| BPA study by a contractor | Savings uncertainty | Read, quoted briefly |
| MIT handouts, Åström and Murray, Skogestad, arXiv 2004.13971 | States, exergy, scaling, linearizing | Authors' copyright; free to read, quoted briefly |

The examples were computed for this module in Python 3.14 with SciPy 1.18. Not read: ASHRAE
Guideline 14, which the savings formula and tolerances come from, and IPMVP. The tables and rule
order are this module's judgment. No licensed or academic expert in the field has reviewed it.
