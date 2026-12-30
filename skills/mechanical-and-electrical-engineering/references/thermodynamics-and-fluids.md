# Thermodynamics and fluids

Read this for energy and flow: compressed air and what a leak costs, receivers, pressure and leak
tests, stored energy, pumps and cavitation, cylinder gases, steam and humid air, flames, and
property tables.

`heat-transfer` takes how fast heat moves, `reading-fluid-schematics` the drawings of a machine's
air and oil, and `machine-safety` in `manufacturing` the workplace rules. The rules assume you can
already apply the first law. They're about the mistakes that get past people who can.

## Rules

1. **Use absolute pressure and absolute temperature in every gas formula.** Gauge pressure in a
   ratio is the commonest wrong answer here, and it looks reasonable.
2. **Say which "standard" cubic foot you mean.** One sourcebook uses 14.5 psia and 68 °F, dry (fact
   `tfl-standard`). Others use 14.7 psia or 60 °F. The difference is a few percent, and it's billed.
3. **Ideal gas is good for shop air,** within about 1% at 125 psig. Nitrogen, oxygen and argon at a
   full cylinder's 2,640 psig are 4 to 6% off. Carbon dioxide and propane are liquid in the
   cylinder: the gauge shows the temperature, not what's left.

### Air leaks and air cost

4. **A leak chokes** once the outside absolute pressure is under 0.528 of the inside, so in any shop
   line (fact `tfl-choke`). After that, flow follows upstream absolute pressure. Quick figure for
   air at 68 °F: 14.5 × d² × P scfm, d in inches, P in psia, times 0.61 for a sharp hole (fact
   `tfl-sharp`).
5. **Time the bleed-down to find the total leak,** compressor off and nothing running. With absolute
   pressures: leak at P₁ = (V/t) × (P₁/P_atm) × ln(P₁/P₂). The version in one well-known sourcebook
   is printed so that a spreadsheet multiplies by 14.7 where it must divide (fact `tfl-bleed`).
6. **A repair saves money only if the compressor unloads or stops.** Leaks often take 20 to 30% of
   the output (fact `tfl-leaks`). Cost runs near 18 kW per 100 cfm at 100 psig (fact `tfl-power`).
7. **Water is a mass balance, not a filter problem.** Cooling saturated air by 20 °F drops about
   half its water. A dew point quoted at line pressure isn't the one at atmosphere: 3 °C at 100 psig
   is −20 °C let down.
8. **Size a receiver from the event:** volume = free air drawn × P_atm / usable pressure drop. The
   old gallons-per-cfm rule isn't good practice now (fact `tfl-receiver`).

### Pressure tests

9. **Fit a relief device before any pressure test,** water or gas: set at the lower of the test
   pressure plus 50 psi or 110% of it, and able to pass all the source can deliver (fact
   `tfl-relief`). A cylinder at 2,640 psig on a closed tank with none is a bomb. **Test with water,
   not air, unless there's a written reason.** At the same pressure, air stores about 8,000 times
   the energy at 100 psig, and still about 500 times at 2,640. NASA's baseline is water (fact
   `tfl-hydro`), and a trapped air pocket makes a water test as dangerous as an air one (fact
   `tfl-pocket`).
10. **If it must be gas, work out the energy first,** then clear the area by distance and barricade
    it. NASA's method takes the distance where the blast falls to 0.5 psi, enough to break windows
    (fact `tfl-distance`), in Appendix C of the same chapter. One national laboratory wants written
    control over 100 kJ (fact `tfl-energy`). A 5 ft³ tank of air at 150 psig holds twice that.
    Published distance rules disagree, so take the longer. Fragments go further than the blast.
11. **Never pressure-test a brittle part with gas:** glass, cast iron, most high-strength alloys,
    and steel colder than its transition temperature (fact `tfl-brittle`), PVC or CPVC (fact
    `tfl-plastic`). Don't use PVC for a compressed-air line at all.
12. **No valve between an air receiver and its safety valve,** ever (fact `tfl-valve`).
13. **Never weld or cut a closed drum or tank that held anything flammable,** and don't weld on a
    coded vessel before asking the state's chief boiler inspector who may. It varies by state (fact
    `tfl-state`). A test pressure comes from the vessel's code, not from this page.

### Pumps, flames and gases

14. **NPSH required is where the pump is already cavitating,** by 3% of head (fact `tfl-npsh`).
    Leave margin: one guide says 25% (fact `tfl-margin`). Hot water leaves little: an open tank has
    33 ft available at 60 °F, 7.6 ft at 200 °F.
15. **Flame temperature needs an equilibrium program.** Propane in pure oxygen comes to 2,820 °C.
    Assuming complete combustion gives over 5,000 °C. At equilibrium a fifth of the products is
    carbon monoxide, which only outside air burns off: ventilate.
16. **Never use acetylene over 15 psig,** and never in plain copper pipe (fact `tfl-acetylene`).
17. **Opening a refrigerant circuit is for a certified technician** (fact `tfl-refrigerant`). **The
    owner has a duty too, since January 1, 2026.** If the machine holds 15 pounds or more of an HFC
    refrigerant (fact `tfl-leakrule`), work out its leak rate at every top-up (fact `tfl-owner`).
    Past the yearly limit, 10, 20 or 30% by type, it must be repaired within 30 days, or 120 if a
    process has to shut down. Home and light commercial air conditioning is exempt.

### Property programs

| Tool | What bites |
|---|---|
| CoolProp | SI units and absolute pressure only. 100 psig typed as if absolute gives a steam temperature 6 °C low and no error. Compare differences in enthalpy, never one value against another table's (fact `tfl-reference`) |
| NIST WebBook | Free. Choose absolute pressure and the reference state on the form |
| Cantera | Its common natural-gas mechanism stops at 3,500 K and carries on past it without a word |

Worked, with the energy in a tank of gas, to adapt:

```python
def gas_energy_kj(volume_m3, gauge_pa, k=1.4, atm=101325.0):
    """Isentropic expansion to atmosphere: no liquid that could flash."""
    p = gauge_pa + atm
    return p * volume_m3 / (k - 1) * (1 - (atm / p) ** ((k - 1) / k)) / 1000


tank = gas_energy_kj(500 * 0.003785411784, 260 * 6894.757)
assert 5000 < tank < 5150
```

- **500 gallons at 260 psig:** air holds **5,080 kJ**, water **1.4 kJ** (fluid only). Gauge pressure
  in the formula gives 4,750. Equivalent TNT is about 2.5 lb.
- **A 150 ft³ system** that falls from 100 to 50 psig in 6 minutes leaks **112 scfm** at 100 psig.
  Averaging gives 85, gauge pressures 118.

### Second checks

- Gas energy must come out under PV × ln(P/P_atm), and for shop pressures at one to two times PV.
- Compressor power under 10 kW per 100 cfm at 100 psig beats the ideal, so it's wrong.
- Balance carbon, hydrogen and oxygen, then check that the masses match.
- Water's vapor pressure roughly doubles every 20 °F near room temperature.

## Mistakes

- **A tank drained or cooled with its vent shut.** Outside air crushes it. Most tanks hold pressure
  far better than vacuum.

- **Gauge pressure in a ratio.** 100 psig to 50 psig is 1.77, not 2.
- **Compressor cfm read as compressed volume.** The nameplate is at inlet conditions.
- **A decay test started right after filling.** Fast filling heats the air, which then cools and
  loses pressure with no leak at all.
- **A tank vented fast,** then handled. The steel can go cold enough to turn brittle.
- **Superheat on a blended refrigerant from the bubble point.** Use the dew point; subcooling takes
  the bubble.
- **Darcy's friction factor in Fanning's formula.** One is four times the other.
- **Blowing off parts at line pressure.** Under 30 psi, with chip guarding and protection (fact
  `tfl-blow`).

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Pressure test | Gas, with no energy figure or distance | `BLOCKER` | Rules 9 and 10 |
| Relief | A valve that could isolate the safety valve | `BLOCKER` | Rule 12 |
| Units | Gauge pressure or °F in a gas formula | `BLOCKER` | Rule 1 |
| Flow figures | "scfm" with no standard stated | `GAP` | Rule 2 |
| Leak savings | Counted with a compressor that never unloads | `DRIFT` | Rule 6 |
| Property values | No program, version or reference state | `GAP` | Property programs |

## Why

### Water, not air

- **The advice:** fill it with water, vent it at the top, then raise the pressure.
- **The reason:** a split tank of water drips. A split tank of air throws steel.
- **What others do, and why:** some test with air because water would freeze, rust or ruin what goes
  inside. Codes allow it, with controls.
- **What it costs:** filling, drying, and checking the supports can hold the weight.
- **When to choose differently:** a low-pressure leak check with soap and a regulator, on something
  already proved.

### Absolute, written down

- **The advice:** put "a" or "g" on every pressure, and the standard beside every flow.
- **The reason:** both kinds of mistake give believable numbers, so nobody looks again.
- **What others do, and why:** trades talk in gauge because gauges read that way. Convert once, at
  the start.
- **What it costs:** a letter.
- **When to choose differently:** pure liquid flow, where only differences matter, cavitation aside.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tfl-standard` | One definition of standard air | [DOE, *Compressed Air Sourcebook*, 3rd ed.](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "(14.5 psia, 68°F, and 0 percent relative humidity)" | 2026-12-29 | 2028-12-29 |
| `tfl-choke` | Flow has a ceiling | [NASA Glenn, mass flow choking](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html) | "There is a maximum airflow limit that occurs when the Mach number is equal to one" | 2026-12-29 | 2028-12-29 |
| `tfl-sharp` | Rounded and sharp holes | [DOE, Compressed Air Tip Sheet 3](https://www.energy.gov/sites/default/files/2014/05/f16/compressed_air3.pdf) | "values should be multiplied by 0.97 and by 0.61 for sharp ones" | 2026-12-29 | 2028-12-29 |
| `tfl-bleed` | The formula as printed | [DOE, sourcebook](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "Leakage (cfm) = (V x (P1-P2)/T x 14.7) x 1.25" | 2026-12-29 | 2028-12-29 |
| `tfl-leaks` | A poorly kept system | [DOE, sourcebook](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "have losses as high as 20 to 30 percent of air capacity" | 2026-12-29 | 2028-12-29 |
| `tfl-power` | Power for air | [DOE, Tip Sheet 3](https://www.energy.gov/sites/default/files/2014/05/f16/compressed_air3.pdf) | "requirement of approximately 18 kilowatts (kW)/100 cfm" | 2026-12-29 | 2028-12-29 |
| `tfl-receiver` | The old rule of thumb | [DOE, sourcebook](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf) | "This is no longer regarded as good" | 2026-12-29 | 2028-12-29 |
| `tfl-hydro` | Water is the baseline | [NASA Glenn Safety Manual, ch. 7, Rev. C](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) | "A hydrostatic pressure test is the baseline requirement for pressure testing of a PVS" | 2026-12-29 | 2027-12-29 |
| `tfl-pocket` | Air above the water | [NASA Glenn, ch. 7](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) | "Combination hydrostatic/pneumatic pressure tests are as hazardous as pneumatic" | 2026-12-29 | 2027-12-29 |
| `tfl-brittle` | Never with gas | [NASA Glenn, ch. 7](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) | "Brittle materials shall not be subjected to pneumatic pressure tests" | 2026-12-29 | 2027-12-29 |
| `tfl-relief` | Relief for every test | [NASA Glenn, ch. 7](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) | "A safety relief device having a set pressure of the test pressure plus 50 psi or 110 percent of" | 2026-12-29 | 2027-12-29 |
| `tfl-distance` | How far | [NASA Glenn, ch. 7](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) | "The restricted distance is based on the distance where blast overpressure will equal 0.5 psi" | 2026-12-29 | 2027-12-29 |
| `tfl-plastic` | Plastic pipe | [Jefferson Lab, pressure and leak testing](https://www.jlab.org/ehs/ehsmanual/Pressure%20and%20Vacuum%20Systems%20Supplement/PSS%20Part%206%20Pressure%20and%20Leak%20Testing.htm) | "such as glass, PVC, CPVC, cast iron, etc." | 2026-12-29 | 2027-12-29 |
| `tfl-energy` | When written control starts | [Jefferson Lab, pressure and leak testing](https://www.jlab.org/ehs/ehsmanual/Pressure%20and%20Vacuum%20Systems%20Supplement/PSS%20Part%206%20Pressure%20and%20Leak%20Testing.htm) | "greater than 73756 ft-lb (100 kJ)" | 2026-12-29 | 2027-12-29 |
| `tfl-valve` | Safety valve stays connected | [29 CFR 1910.169](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.169) | "No valve of any type shall be placed between the air receiver and its safety valve or valves" | 2026-12-29 | 2027-12-29 |
| `tfl-state` | Vessel law differs by state | [National Board synopsis, 2024](https://www.nationalboard.org/SiteDocuments/Synopsis/asme_requirements.pdf) | "Idaho            None                    None" | 2026-12-29 | 2027-12-29 |
| `tfl-blow` | Cleaning with air | [29 CFR 1910.242](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.242) | "reduced to less than 30 p.s.i. and then only with effective chip guarding and personal protective equipment" | 2026-12-29 | 2027-12-29 |
| `tfl-npsh` | Required means 3% lost | [DOE, *Improving Pumping System Performance*](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf) | "pump) is reduced by 3% as a result of cavitation" | 2026-12-29 | 2028-12-29 |
| `tfl-margin` | A margin | [DOE, pumping](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf) | "that NPSHA is 25% higher than NPSHR for all" | 2026-12-29 | 2028-12-29 |
| `tfl-acetylene` | The pressure limit | [29 CFR 1910.253](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.253) | "in excess of 15 psig (103 kPa gauge pressure) or 30 psia" | 2026-12-29 | 2027-12-29 |
| `tfl-refrigerant` | Certified technicians | [40 CFR 82.161](https://www.ecfr.gov/current/title-40/section-82.161) | "during the maintenance, service, repair, or disposal of appliances" | 2026-12-29 | 2027-12-29 |
| `tfl-leakrule` | Leak rule size | [40 CFR 84.106](https://www.ecfr.gov/current/title-40/section-84.106) | "with a full charge of 15 or more pounds of refrigerant" | 2026-12-30 | 2027-12-30 |
| `tfl-owner` | Owner works out the rate | [40 CFR 84.106](https://www.ecfr.gov/current/title-40/section-84.106) | "must calculate the leak rate every time refrigerant is added to an appliance" | 2026-12-30 | 2027-12-30 |
| `tfl-reference` | Reference states differ | [CoolProp, high-level interface](https://coolprop.org/coolprop/HighLevelAPI.html) | "You should always be comparing differences in enthalpy rather than absolute values" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| US Department of Energy guides | Compressed air and pumps | Published free by the department |
| [NASA Glenn Safety Manual](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-07.pdf) and Jefferson Lab | Pressure tests | US government; laboratory page, short quotes |
| OSHA and EPA rules, in the table | What the law says | US government work |
| CoolProp 8.2.0 and Cantera 3.2.0, run on 2026-12-29 | Property and flame values | MIT; BSD |

ASME's vessel, piping and repair standards are sold and weren't read, so no test pressure is given.
The PVC row and the friction factor are partly from memory. Flame
temperatures are ideal: a real torch is cooler.
