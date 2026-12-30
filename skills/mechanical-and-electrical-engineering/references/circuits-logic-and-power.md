# Circuits, logic and power

Read this for a circuit misbehaving on a machine or bench: a sensor that reads wrong, a relay that
chatters, a supply that sags, a drive that trips, a voltage that may be a phantom, or phases that
don't match.

`circuits-and-motors` holds circuit laws, motors and starting; `electronics` holds parts, boards
and noise at chip level; `electromagnetism-and-power` holds fields, transformers, faults and
harmonics; `controls-and-signals` holds loops; `machine-safety` owns lockout. It builds on physics
and algebra with complex numbers.

## Rules

### The basics

**Safety first.** In US workplaces only a qualified person may do testing work on electric circuits
(fact `clp-test`), in the shock and arc-flash gear the plant's study calls for. Lock out, then test
dead before touching (fact `clp-verify`): try the meter on a known live source, on the circuit,
then on the live source again. The rule demands that check above 600 V; do it always. NFPA 70E,
2027 edition, covers safe work (fact `clp-70e`). It wants a trained second person where a live-work
permit calls for shock or arc-flash gear (fact `clp-second`). Fixed wiring is a licensed
electrician's.

**A drive stays charged after lockout.** Wait the time on its label, 5 minutes on one maker's (fact
`clp-wait`). Then measure its DC bus, plus to minus and each to ground, before touching the drive,
its motor or its cable. Big supplies hold it too, and capacitors must be discharged (fact
`clp-stored`). If the bus isn't near zero, stop: a qualified person discharges it the maker's way.
Never open a current transformer's secondary under load: a voltage test doesn't clear it.

**Meter category.** CAT III is for the building's distribution and fixed machines, CAT IV for the
source of the installation (fact `clp-cat`). Match the voltage and the leads too: a 480 V drive's
bus is past a 600 V meter.

### What to measure first

| Complaint | First reading | Then |
|---|---|---|
| Sensor reads wrong | Its output at the sensor, then at the input | Again with the input unplugged |
| Relay or valve chatters | Coil volts, min/max capture, as it pulls in | The supply's volts at that moment |
| Panel supply sags | Volts at the supply and at the far load, all loads on | Loop resistance, dead |
| Drive trips | Fault code and bus volts from its log, door shut | Time of day against big switching |
| Voltage on a "dead" wire | Power wiring: the same wire on low impedance. Control or safety: don't | Both ends traced |
| Phase currents differ | Line-to-line volts at the motor | Leads rolled |

### Choosing a method

| Method | Good for | Where it stops | Reading that proves it |
|---|---|---|---|
| Node voltages, mesh currents | Any network, by computer | Parts that aren't linear | Each node to common |
| Thevenin, Norton | A source seen from its load | Supplies in current limit | Open volts, then loaded volts |
| RC, RL, RLC transients | Pull-in, release, ringing | Coils whose inductance shifts | Scope, one time constant at 63% |
| Phasors, resonance | One steady frequency | Drives and rectifiers | Two scope channels, or a power meter |
| Balanced three-phase | Equal loads | Unbalance, lost neutral | All three currents |
| Diode or transistor as a switch | On or off | In between, where it heats | Volts across it when on |
| Ideal op-amp | Slow, small, inside the rails | Speed, offset, a saturated output | Both inputs equal |
| Truth table, state chart | Interlocks and sequences | Contact bounce, races | Work each sensor by hand, motion locked out |

1. **Unplug to split.** A signal that's right alone and wrong connected is being loaded: a 10 kΩ
   source into a 100 kΩ input reads 9% low. Lock out motion first, since a lost signal can start a
   machine.
2. **Averaging doesn't remove hum that's in step with the sampling.** A tone above half the rate
   reads as a lower one (fact `clp-alias`). Sample 60 Hz every 0.5 s and it reads as a steady
   offset. Move to 0.503 s, or filter ahead of the input.
3. **DC coils have no inrush.** Current climbs toward volts over resistance, unless a boost circuit
   is built in. AC coils do, so a control transformer is chosen on the root of sealed VA squared
   plus inrush VA squared.
4. **A drive's supply current isn't its motor current,** since only real power passes through. At
   half speed and full torque it's about half: 47% at a true power factor of 0.89, with a 3%
   reactor (fact `clp-drive`), and 56% at a poorer 0.75. Size the supply from the drive's rated
   input, never from a slow-speed reading.
5. **Bonding clears a fault; an earth rod doesn't.** Bond metal back to the source so a fault draws
   enough to trip.
6. **Logic: draw it as relays, then test the failure.** "Not (A and B)" is "not A, or not B". Wire
   a stop or guard so a broken wire stops the machine. Safety functions need rated devices, not
   this logic.

### Jobs

Made-up numbers, worked two ways.

**A two-wire sensor's input stays on.** It leaks when off and needs a minimum current when on. With
1.5 mA of leakage into a 10 kΩ input, the input sees **15 V**, so a new sensor changes nothing.
Below 5 V needs a bleeder under 5.0 kΩ. Fit 3.3 kΩ: **3.7 V** off, 0.17 W on, so a half-watt part.
Check the sensor can carry the extra 7 mA.

**Valves fire and an I/O block drops out.** Six 24 V, 12 W valves and a 0.3 A block sit at the end
of 60 m of 16 AWG pair, about 13.2 Ω per km for each wire. The loop is 1.58 Ω. With the valves as
48 Ω coils the block gets **19.6 V**. If it needs 20.4 V it drops, and a bigger supply won't help.
Its own pair gives 23.5 V. The valves still get only 20.0 V, 83%. If their data sheet wants 85% or
90%, run heavier wire: 12 AWG (5.2 Ω per km) gives 22.3 V.

**A contactor chatters when a motor starts.** The start pulls down the line, and the control
transformer passes the dip on. With 150 VA sealed and 620 VA of inrush, look up **638 VA**. Use the
maker's **95% column,** because this line dips; the 90% column is for a line steady within 5% (fact
`clp-column`). On a 10% dip the first leaves the coil 85.5% of its volts, the second 81%, and
contactors are commonly rated to pull in from 85%. If the line dips further, fix the feeder first.
Good volts and chatter: dirt on the magnet face or a broken shading ring.

**A drive trips on overvoltage at the same time each day.** Capacitors switching on the supply can
do it (fact `clp-trip`). A 480 V drive's bus sits between 648 V on average and 679 V at the peak;
many trip somewhere from 750 to 820 V, so read yours in its manual. Trips while slowing: the load
feeds back, so lengthen the ramp or add a braking resistor. Trips while running, with a jump on the
bus: a line reactor, often 3%. For noise next door, prove the bus dead, then bond the motor cable's
shield as the maker says.

**Is that wire a phantom?** On power wiring, a meter's low setting, often about 3 kΩ, tells a
coupled voltage from a dangerous one (fact `clp-loz`). **Keep it off control and safety circuits:**
from a live wire it can pass 8 mA at 24 V, or 40 at 120 V, enough to switch an input or relay on
and move the machine. Trace those dead. A spare wire with 3 nF to a live one and 2 nF to ground
reads **72 V** on 10 MΩ and **0.4 V** on 3 kΩ. A wet splice of 20 kΩ to the live wire reads 120 V,
then **16 V**: that's no phantom, and it can push 6 mA through a person. Near zero says "coupled".
It doesn't say "dead": lock out and test.

**Phases out of balance.** Move all three motor leads round one place, twice, locked out and proven
dead each time. Rotation stays the same. Write down which lead is on which line. A high reading
that stays with the line is supply; one that follows the lead is motor (fact `clp-roll`). Mostly
it's both, so average. L1, L2, L3 read 58, 60, 62, then 65, 64, 51, then 69, 53, 58 A, with lead T1
on L1, then L3, then L2. Averaged by line: 64, 59, 57. By lead T1, T2, T3: 54, 61, 65. The motor is
the worse half, **and the first hookup looked fine:** the two canceled. Over 1% voltage unbalance,
derate the motor (`circuits-and-motors`).

### Node voltages by computer

`amps` is the current fed into each node.

```python
import numpy as np


def node_volts(links, amps, n):
    """Links are (node, node, ohms); node 0 is common."""
    g = np.zeros((n + 1, n + 1), complex)
    for a, b, ohms in links:
        g[a, a] += 1 / ohms
        g[b, b] += 1 / ohms
        g[a, b] -= 1 / ohms
        g[b, a] -= 1 / ohms
    return np.linalg.solve(g[1:, 1:], np.array(amps, complex))


loop, valves = 2 * 60 * 0.0132, 48 / 6
far = node_volts([(1, 0, loop), (1, 0, valves)], [24 / loop - 0.3], 1)
assert round(abs(far[0]), 1) == 19.6
w = 2 * np.pi * 60
for meter, reads in ((10e6, 71.9), (3e3, 0.4)):
    live, ground = 1 / (1j * w * 3e-9), 1 / (1j * w * 2e-9)
    v = node_volts([(1, 0, live), (1, 0, ground), (1, 0, meter)], [120 / live], 1)
    assert round(abs(v[0]), 1) == reads
```

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Steady error, new after each restart | Hum in step with sampling; ground offset | Change the sample time: hum moves, offset stays |
| Reading low, right when unplugged | Input loads it; two devices share a loop | Motion locked out, add a known load and work out the source's resistance |
| Input flickers | Contact bounce; loose terminal; ripple | Scope: milliseconds at closing, on vibration, or 120 a second |
| DC supply hums and sags under load | Tired smoothing capacitor; one diode open | Ripple at 120 Hz, or at 60 with a diode out |
| Transistor output hot | Not fully on; no diode across a coil | Volts across it when on; scope the turn-off |

### Second checks

Watts in equal watts out plus heat. US wiring follows the National Electrical Code your state has
adopted, not the newest, which is 2026. Washington takes that on December 31, 2026 (fact
`clp-nec`). Article 250 covers grounding and bonding up to 1,000 V (270 above it, from 2026), 409
control panels, 430 motors, 670 industrial machines. NFPA 79, 2024 edition, covers wiring on the
machine.

## Mistakes

- Opening a drive as soon as the disconnect is locked.
- Calling 16 V on the low setting a ghost.
- Taking a contactless tester as proof of dead.
- Lifting the equipment bond to stop hum. It can kill; isolate the signal.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Work on parts not proven dead | No live-dead-live test, no lock | `BLOCKER` | Stop, lock out, test |
| Drive opened straight after lockout | No wait, no bus reading | `BLOCKER` | Wait, then measure the bus |
| Low-impedance meter on control wires | Machine able to move | `BLOCKER` | Stop, trace dead |
| Equipment bond lifted or missing | Ground pin cut, bond wire off | `BLOCKER` | Restore it before power |
| Meter or leads below the duty | CAT II, or none, in a panel | `BLOCKER` | Use a rated set |
| Supply wire sized from a clamp at low speed | Drive's rated input not on the sheet | `GAP` | Size from the rated input |
| Code edition | 70E-2024, or a Code year not adopted | `DRIFT` | Name the edition in force |

## Why

**Measure loaded and unloaded.** Two readings give the source's voltage and resistance, which
explain most "wrong" sensors. Others swap parts: do that first when the reading is absent rather
than off.

**Roll the leads all the way round.** Two hookups can mislead when supply and motor both
contribute; three let each average out, at the cost of two more lockouts. One move is enough when
one side plainly dominates. Skip it on a shorted or grounded winding.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `clp-test` | US rule: testing work is for qualified persons | [29 CFR 1910.334](https://www.ecfr.gov/current/title-29/section-1910.334) | "Only qualified persons may perform testing work on electric circuits or equipment." | 2026-12-29 | 2027-12-29 |
| `clp-verify` | US rule: test before treating parts as dead | [29 CFR 1910.333](https://www.ecfr.gov/current/title-29/section-1910.333) | "shall verify that the circuit elements and equipment parts are deenergized" | 2026-12-29 | 2027-12-29 |
| `clp-stored` | US rule: discharge capacitors | [29 CFR 1910.333](https://www.ecfr.gov/current/title-29/section-1910.333) | "Capacitors shall be discharged" | 2026-12-30 | 2027-12-30 |
| `clp-wait` | One drive's wait | [ABB ACS800-02](https://library.e.abb.com/public/d6e833f6d93bbe43c1257b90003650c2/ACS800_02_hw_G_A4_screen.pdf) | "always wait for 5 min to let the intermediate circuit capacitors discharge" | 2026-12-30 | 2028-12-30 |
| `clp-70e` | NFPA 70E is in its 2027 edition | [NFPA](https://www.nfpa.org/codes-and-standards/nfpa-70e-standard-development/70e) | "Standard for Electrical Safety in the Workplace®, 2027 edition" | 2026-12-30 | 2027-12-30 |
| `clp-second` | Its second person | [Grace](https://www.graceport.com/blog/nfpa-70e-2027-what-changed-and-what-it-means-for-your-electrical-safety-program) | "at least one additional person who meets the emergency response training requirements" | 2026-12-30 | 2027-12-30 |
| `clp-nec` | Washington adopts the 2026 Code at year's end | [Washington L&I](https://lni.wa.gov/licensing-permits/_docs/Elc2612.pdf) | "Starting December 31, 2026, electrical installations must conform to the 2026 NEC." | 2026-12-29 | 2027-12-29 |
| `clp-cat` | Category III is the building's distribution | [Hioki](https://manual.hioki.com/en/CM4001/manual/introduction/about_measurement_category.html) | "connected to the distribution part of the building’s low-voltage mains installation" | 2026-12-30 | 2028-12-30 |
| `clp-loz` | When to use a low-impedance tester | [DOE handbook 1092](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1092-2013.pdf) | "Use of low-impedance test instruments should be considered when there is the possibility of small induced voltages" | 2026-12-30 | 2028-12-30 |
| `clp-alias` | Too fast a signal reads as a slower one | [Penn State](https://www.me.psu.edu/cimbala/me345web_Fall_2014/Lectures/Frequency_Content_of_Signal.pdf) | "not real, but are falsely perceived due to aliasing" | 2026-12-30 | 2028-12-30 |
| `clp-column` | A dipping line needs the 95% column | [Elliott Electric](https://elliottelectric.com/StaticPages/ElectricalReferences/Guides/control-transformer-selection-guide.aspx) | "If the line supply voltage varies up to 10%, use the 95% voltage regulation column." | 2026-12-30 | 2028-12-30 |
| `clp-drive` | Slow and loaded, a drive draws less than it gives | [Plant Services](https://www.plantservices.com/articles/2010/06VFDsSaveEnergy/) | "the input current is less than half of the output current" | 2026-12-29 | 2028-12-29 |
| `clp-trip` | Capacitor switching trips drives | [Plant Engineering](https://www.plantengineering.com/articles/preventing-overvoltage-tripping-of-adjustable-speed-drives) | "tripping due to transient overvoltages resulting from capacitor switching" | 2026-12-29 | 2028-12-29 |
| `clp-roll` | What stays with the line is the supply | [EC&M](https://www.ecmweb.com/maintenance-repair-operations/motors/article/20899778/unbalanced-current) | "If the high and low readings follow the motor leads, the motor is the source of the problem." | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules; Department of Energy | Qualified people, stored charge, meters | Public domain |
| Washington State; NFPA's own pages | Editions and adoption | Cited only |
| Penn State, makers, trade press | Field practice | Cited only |

No NFPA, UL, IEC or NEMA standard was read: what 70E asks comes from a maker's summary, and article
numbers and the 85% pull-in figure from general knowledge. The jobs, solver and tables are this
module's own. No licensed electrician, engineer or academic expert has reviewed it.
