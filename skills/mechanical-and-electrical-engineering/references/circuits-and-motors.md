# Circuits and motors

Read this for three-phase power, a motor that won't start, trips or runs hot, sizing a motor's
circuit, a variable-speed drive and its cable, voltage unbalance, an open neutral, harmonics and
capacitors, and fault current.

`tracing-a-machine-fault` takes finding a fault on a machine, `reading-electrical-prints` its
drawings, and `controls-and-signals` tuning and noise. The rules assume you can already work a
balanced three-phase circuit.

**Work inside energized gear is for a qualified person.** A drive stays charged after lockout: wait
the time on its label, then test its DC bus, plus to minus and each to ground, before touching the
drive, its motor or its cable (facts `tf-wait` and `tf-capacitor`, rule 5 of
`tracing-a-machine-fault`). Installations follow the electrical code
the place has adopted, and its inspector. Nothing here replaces either.

## Rules

### The code

1. **Name the edition the place has adopted.** A new edition isn't law until someone adopts it (fact
   `cam-adopted`).
2. **Size the wire and the short-circuit device from the code's current table, and the overload from
   the nameplate** (facts `cam-table` and `cam-overload`). Wire is 125% of the table current for one
   continuous motor. The reason: the next motor of that size may draw more. Drives and torque motors
   differ (fact `cam-except`), so read the edition.
3. **A breaker or panel must be able to interrupt the fault current at its own terminals** (fact
   `cam-interrupt`). Start from transformer full-load current over its impedance, then **add the
   motors,** about four times their full-load current, and allow for an impedance 7.5% under the
   nameplate on a transformer not yet tested. The short formula leaves both out (fact
   `cam-contribution`): a 1,500 kVA, 5.75% bank at 480 V gives 31.4 kA alone and up to about 41 with
   both, so a 35 kA panel that looks right isn't. A high figure is safe for ratings, never for arc
   flash: a lower current can trip slower and burn more (fact `cam-arc`).

### Voltage

4. **Measure all three line voltages at the motor, loaded,** before blaming the motor. Keep
   unbalance under 1% (fact `cam-unbalance`): largest difference from the average, over the average.
   At 2.5% the motor is good for about 92% of its rating (fact `cam-derate`). Current unbalance runs
   6 to 10 times higher.
5. **Torque goes with voltage squared** (fact `cam-torque`). 80% voltage leaves 64%. Check starting
   torque at the voltage left during the start.
6. **An open neutral overvolts the lightly loaded side** (fact `cam-neutral`). Suspect it when
   line-to-neutral voltages move apart as one load changes, while line-to-line voltages hold.
   **Treat it as urgent:** it burns equipment and can put voltage on metal. Shut the panel off, then
   call the utility or an electrician.
7. **Third harmonics add in the neutral.** 100 A *of third harmonic* in each phase makes 300 A there
   (fact `cam-third`). By total current, the worst they can do is 1.73 times: 173 A from 100 A
   phases.

### Drives

8. **Above base speed a motor loses peak torque fast,** about as one over speed squared, because the
   voltage is capped (fact `cam-weak`). "Constant power" ends where that falling peak meets the
   load. A fan at 1.5 times the speed needs 3.4 times the power, and its wheel carries 2.25 times
   the stress. **Never pass the maker's top speed for the wheel or the motor:** a burst wheel kills.
9. **At low speed the motor's own fan stops cooling it.** Check the motor's speed range on the
   nameplate.
10. **Long leads raise the voltage at the motor.** Reflections can nearly double each pulse, up to
    about 1,300 V on a 480 V system. Past 50 feet, look at an inverter-duty motor, a reactor or a
    filter (fact `cam-leads`).
11. **Bearing currents move, they don't vanish.** Insulating the motor's bearings can send them to
    the gearbox or encoder (fact `cam-bearing`). A shaft ground is the usual partner.
12. **No power-factor capacitors on a drive's output,** and trouble with them on the same bus (fact
    `cam-capacitor`).
13. **Any capacitor bank resonates somewhere** (fact `cam-resonance`): harmonic number ≈ √(fault MVA
    / bank MVAR). Check every step of a switched bank, not only the full one.

### Buying

14. **US efficiency rules change for motors made from June 1, 2027** (fact `cam-2027`). A 2026
    notice delays enforcement for some other types to October 2029. It doesn't move that date.

### Worked examples

Each was solved two ways. The numbers are made up.

- **Open neutral on 208Y/120** with 2,400 W, 600 W and 1,500 W on the three legs: they get **86.5 V,
  157.4 V and 127.0 V**. The smallest load gets the overvoltage, not the largest.
- **A 30 kW motor at 90 Hz** has **154 N·m** of peak torque, against 332 at 60 Hz. Its margin over a
  constant-power load falls from 2.05 to 1.43. A constant-torque load stalls it.
- **Capacitors in 100 kvar steps** on a 1,500 kVA, 5.75% transformer feeding drives: the **500
  kvar** step sits on the 7th harmonic and carries nearly six times its rated current. The 300 and
  600 steps look almost fine.

The open neutral, to adapt:

```python
import cmath
import math

watts = [2400, 600, 1500]  # at 120 V, on legs A, B and C
source = [cmath.rect(120, math.radians(a)) for a in (0, -120, 120)]
admittance = [w / 120**2 for w in watts]
star = sum(v * y for v, y in zip(source, admittance)) / sum(admittance)
volts = [abs(v - star) for v in source]
assert [round(v, 1) for v in volts] == [86.5, 157.4, 127.0]
```

### Second checks

- About 1.25 A per horsepower at 460 V, 2.5 A at 230 V. Far off means a line, phase or √3 slip.
- Add watts and vars over the loads and compare with the source. Never add kVA.
- Typical sizes: full-load slip 1 to 5%, transformer impedance 2 to 6%, magnetizing current 25 to
  40%.

## Mistakes

- **Line for phase.** In a delta, line current is √3 times phase current; in a wye, line voltage is
  √3 times phase.
- **A delta heater rewired as wye,** expected to give the same heat. It gives a third.
- **Percent impedances added on different bases.** Convert them to one first.
- **Capacitors to fix a drive's power factor.** Most of that shortfall is harmonic.
- **Capacitors at a motor's terminals with the overload left alone.** It now sees less current.
- **One lost phase blamed on the load.** The motor hums and overheats. Some overloads act late on
  it.
- **Trusting a circuit because the switch is off.** Drives and capacitors hold a charge: wait the
  time on the label, then measure. Capacitors on a coasting motor can keep it generating.
- **Gear ratio not squared** when carrying inertia across.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Edition | No adopted code named | `GAP` | Rule 1 |
| Interrupting rating | No fault current at the panel | `BLOCKER` | Rule 3 |
| Wire | Sized from a motor's nameplate, across the line | `BLOCKER` | Rule 2 |
| Drive opened after lockout | No wait, no DC bus test | `BLOCKER` | Wait, then test it |
| Drive cable | Long leads to an ordinary motor | `GAP` | Rule 10 |
| Capacitors | A bank beside drives with no resonance check | `BLOCKER` | Rules 12 and 13 |
| Overspeed | "Constant power" with no torque margin | `GAP` | Rule 8 |

## Why

### Table for the wire, nameplate for the overload

- **The advice:** two different currents, for two different jobs.
- **The reason:** the wire outlives the motor. The overload protects this one.
- **What others do, and why:** the nameplate for both, because it's in front of them. It works until
  the motor is replaced.
- **What it costs:** looking up a table.
- **When to choose differently:** motors on drives and torque motors, by the adopted edition.

### Measure at the motor

- **The advice:** three voltages, loaded, at the terminals.
- **The reason:** a bad connection shows there and not at the panel.
- **What others do, and why:** the panel is easier and safer to reach. Start there, then go on.
- **What it costs:** live work, so a qualified person and gear.
- **When to choose differently:** when the drive's own display shows all three outputs.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cam-adopted` | Adoption makes it law | [IAEI Magazine, Dec 2026](https://iaeimagazine.org/standards/one-code-fifty-states-how-the-national-electrical-code-becomes-law/) | "Even after a new edition of the NEC is issued, it has no legal authority on its own." | 2026-12-29 | 2027-12-29 |
| `cam-table` | Wire by the table | [Washington State L&I, May 2021](https://lni.wa.gov/licensing-permits/_docs/Elc2105.pdf) | "Do not use motor nameplate rating to determine conductor ampacity in this application." | 2026-12-29 | 2027-12-29 |
| `cam-overload` | Overload by the nameplate | [Minnesota DLI, 2011](https://www.dli.mn.gov/sites/default/files/pdf/elev_guide.pdf) | "The motor nameplate current rating is to be used only to size the overload protection." | 2026-12-29 | 2027-12-29 |
| `cam-except` | Exceptions | [IAEI Magazine, motors](https://iaeimagazine.org/magazine/features/installations-and-inspections-of-motors-and-motor-circuit-protection/) | "The rules for torque motors and alternating-current adjustable voltage motors are different." | 2026-12-29 | 2027-12-29 |
| `cam-interrupt` | Rating for the fault | [29 CFR 1910.303](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.303) | "shall have an interrupting rating sufficient for the nominal circuit voltage and the current that is available at the line terminals" | 2026-12-29 | 2027-12-29 |
| `cam-contribution` | What the short formula leaves out | [IAEI Magazine, 2018](https://iaeimagazine.org/2018/july-august-2018/short-circuit-calculations-using-transformer-and-source-impedance/) | "The above calculation does not include motor contribution" | 2026-12-29 | 2028-12-29 |
| `cam-arc` | Arc flash is another sum | [IAEI Magazine, 2018](https://iaeimagazine.org/2018/july-august-2018/short-circuit-calculations-using-transformer-and-source-impedance/) | "Another concern about using the infinite bus approach is if the short-circuit calculations are to be used for an arc flash study." | 2026-12-29 | 2028-12-29 |
| `cam-unbalance` | The limit | [DOE, Motor Tip Sheet 7](https://www.energy.gov/sites/default/files/2014/04/f15/eliminate_voltage_unbalanced_motor_systemts7.pdf) | "It is recommended that voltage unbalances at the motor terminals do not exceed 1%." | 2026-12-29 | 2028-12-29 |
| `cam-derate` | What it costs | [DOE, motor guide, 2014](https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_handbook_web.pdf) | "a voltage unbalance of 2.5% would require a derating of 0.925" | 2026-12-29 | 2028-12-29 |
| `cam-torque` | Voltage squared | [DOE, motor guide, 2014](https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_handbook_web.pdf) | "The locked-rotor and breakdown torque vary in proportion with the square of the applied voltage." | 2026-12-29 | 2028-12-29 |
| `cam-neutral` | An incident at 120/240 V | [Technical Safety BC, 2021](https://files.technicalsafetybc.ca/v3/assets/bltdec2ded849740f4d/bltc9bd82e6b2f0cc07/63a344daee6c09698324e001/20659-1140811-2021.pdf) | "the respective voltages may vary between 0 to 240 Volts" | 2026-12-29 | 2028-12-29 |
| `cam-third` | They add | [IAEI Magazine, 3rd harmonic](https://iaeimagazine.org/magazine/features/the-3rd-harmonic-blocking-filter-a-well-established-approach-to-harmonic-current-mitigation) | "the 3rd harmonic current returning to the XO transformer connection along the neutral wire would be 300 amps" | 2026-12-29 | 2028-12-29 |
| `cam-weak` | Flux falls | [MIT 6.061 notes](https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf) | "above the base speed, flux is inversely proportional to speed" | 2026-12-29 | 2028-12-29 |
| `cam-leads` | Lead length | [DOE, Motor Tip Sheet 15, 2012](https://www.energy.gov/sites/default/files/2014/04/f15/motor_tip_sheet15.pdf) | "cable lengths of 50 feet or more almost always need mitigation" | 2026-12-29 | 2028-12-29 |
| `cam-bearing` | Current goes elsewhere | [DOE, motor guide, 2014](https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_handbook_web.pdf) | "insulating of the motor bearings will not prevent the damage of other shaft-connected equipment" | 2026-12-29 | 2028-12-29 |
| `cam-capacitor` | One maker's advice | [Schneider Electric FA234559](https://www.se.com/us/en/faqs/FA234559) | "Schneider Electric does not recommend using power factor correction capacitors with variable frequency drives." | 2026-12-29 | 2027-12-29 |
| `cam-resonance` | Every bank | [EC&M, 2003](https://www.ecmweb.com/archive/power-factor-correction-and-harmonic-resonance-volatile-mix) | "Every system with a capacitor has a parallel resonant point." | 2026-12-29 | 2028-12-29 |
| `cam-2027` | The new standards | [10 CFR 431.25](https://www.ecfr.gov/current/title-10/section-431.25) | "Starting on June 1, 2027, each NEMA Design A motor, NEMA Design B motor" | 2026-12-29 | 2027-06-01 |

## Sources

| Source | Used for | License |
|---|---|---|
| US Department of Energy guides and rules | Motors, unbalance, drives, efficiency | US government |
| Two state labor departments and OSHA | Circuits and ratings | Government |
| IAEI Magazine, EC&M, Schneider Electric | Code practice, harmonics | Copyrighted, short quotes |

**The electrical code's own text wasn't read:** rules 2 and 3 rest on state offices, OSHA and the
inspectors' magazine. Rule 9, the usual sizes and the capacitor and lost-phase mistakes are from
memory. The 2029 notice is this module's reading of a [DOE policy](https://www.energy.gov/documents/electric-motors-enforcement-policy-6-10-26). No electrician or engineer has
reviewed it.
