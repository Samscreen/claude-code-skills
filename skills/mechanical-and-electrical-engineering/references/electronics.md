# Electronics

Read this for circuits on a board: reading a data sheet, op-amps, sensors and 4-20 mA loops,
converter accuracy, MOSFETs and heat, regulators, capacitors that shrink, coils and surges, layout
and edges, measuring with an oscilloscope, and lithium cells.

`circuits-and-motors` holds three-phase power, drives and motors, `controls-and-signals` filters,
sampling and shields, `heat-transfer` conduction and airflow, and `digital-and-embedded-systems` the
chip and its buses. It builds on Ohm's and Kirchhoff's laws, complex impedance, resistor-capacitor
decay from `differential-equations`, and basic fields, which rule 20 recaps.

**Mains, and anything fed straight from it, can kill,** even unplugged: wait for its capacitors to
drain, then prove them dead with a meter (rule 5 of `tracing-a-machine-fault`). A shorted battery
pack can start a fire. Rules 23 to 26 say who should do what.

## Rules

### The data sheet

1. **Design to the guaranteed column, at your conditions.** Absolute maximum is where damage may
   start, not a place to run.
2. **Threshold voltage isn't "on".** It's quoted at about 250 µA (fact `elx-vth`). Use a gate
   voltage at which the sheet guarantees on-resistance. If its lowest line is 4.5 V, a 3.3 V pin
   won't do.
3. **θJA compares packages on a test board.** Your copper decides the real one. From a case-top
   reading, work out the junction with ψJT, not θJC: 85 °C on top, 2 W and 0.5 °C/W make **86 °C**,
   where a θJC of 25 would say 135.

### Which model, and where it stops

| Model | Good when | Stops when |
|---|---|---|
| Ideal op-amp | Loop gain over 100, inputs and output inside their ranges | Fast, large, near a rail, or driving a capacitor |
| Tj = Ta + θ·P with cold resistance | A few degrees of rise | A hot MOSFET: solve it with resistance rising |
| Switch, on or off | Gate driven hard | Slow edges, hot swap, linear use: check safe area |
| Capacitor at its marked value | C0G, film | X5R, X7R under voltage |
| Wire as a node | Delay under about a sixth of the edge time | Longer: a line with an impedance |
| Copper as a solid conductor | Thinner than two skin depths | Thicker: current hugs the surface |

### Op-amps and sensors

4. **Use noise gain, not signal gain, for bandwidth and offset.** An inverter summing five equal
   inputs has a gain of −1 and a noise gain of 6: a 1 MHz part gives 167 kHz, and 2 mV of offset
   becomes 12.
5. **Slew rate limits big signals.** Peak × 2πf must stay under it. 0.5 V/µs stops a 10 V peak sine
   at 8 kHz.
6. **"Unity-gain stable" isn't "drives any capacitor".** Many stop at a few hundred pF. Put a small
   resistor between the output and a cable or a converter's reference.
7. **Check the input range at your supply.** The LM358 family's stops about 2 V under the positive
   one (fact `elx-range`), so on 3.3 V it can't see a 2 V sensor.
8. **Bits aren't accuracy.** Flicker-free steps are the signal over peak-to-peak noise. Averaging
   helps noise only: nonlinearity, offset, reference and sensor errors stay.
9. **Take a bridge's reference from its excitation,** and drift cancels (fact `elx-ratio`). With a
   separate reference, 1% drift is 1% error.
10. **Add a thermocouple's cold junction in millivolts, never in degrees** (fact `elx-cold`). It
    costs type K a degree or two when hot, and types R and S 5 to 15. Plugs and wire must match the
    type.
11. **For a resistance thermometer use three or four wires,** and keep its current low enough not to
    heat it.
12. **Budget a 4-20 mA loop at the fault current.** From memory, a failed transmitter signals at 21
    mA or more, or at 3.6 or less. At the lowest supply, what's left after every resistor and the
    wire must exceed the transmitter's minimum **there**, or the alarm never arrives.

### Power

13. **A MOSFET's resistance rises with heat, so solve for the temperature.** Keep under the rated
    maximum; past I² = 1/(θ·R·a), a per degree, it runs away.
14. **Used partway on, a MOSFET can burn a hot spot inside its published safe area** (fact
    `elx-spot`). Take a part with a tested DC curve, and derate from a 25 °C case to yours. Charging
    a capacitor costs ½CV² in the switch at any current; with a load on, slower costs more.
15. **X5R and X7R promise a temperature range, not a value under voltage.** One 10 µF part kept 23%
    at half its rated voltage and 12% at all of it (fact `elx-bias`). Take the maker's curve, then
    tolerance and temperature.
16. **Low ESR can break an old regulator.** The LM1117 wants 0.3 to 22 Ω in its output capacitor
    (fact `elx-esr`), and a ceramic has milliohms. It can ring.
17. **Rate an inductor's saturation above the converter's highest current limit, hot,** not above
    the load.
18. **An input filter can make a switching supply oscillate.** The supply looks like −V²/P, lowest
    at low input. The filter's impedance **at its peak** must stay well under that, so damp it (fact
    `elx-filter`). Z₀ alone proves nothing: 10 µH with 10 µF is 1 Ω, yet peaks near 50 Ω with 20 mΩ
    of loss.

### Surges

19. **Plugging a live supply into ceramics can take the voltage past double** (fact `elx-hotplug`).
    Damp it with a lossy electrolytic of several times the value, or use a soft start. A TVS clamps
    far above its name: one sold as 24 V clamps at 38.9 (fact `elx-tvs`). Its standoff must clear
    the highest supply and its clamp must stay under the part's maximum. If none fits, change the
    part.
    - **Coils:** a plain diode saves the transistor and holds the relay in longer (fact
      `elx-relay`), which can wear its contacts. Put a zener in series with the diode, and rate the
      transistor for supply plus zener.
    - **Reverse polarity and shorts:** a series MOSFET or diode, and a fuse sized to protect the
      wire.
    - **Static:** clamp at the connector, with a short path to ground.

### Fields and layout

20. **Three numbers cover most of it.** Copper's skin depth is 66 mm/√f: 8.5 mm at 60 Hz, 0.093 at
    500 kHz. A loop makes L·di/dt: 20 nH at 5 A in 10 ns is **10 V**. A wave on circuit board covers
    about 15 cm in 1 ns.
21. **Edge time decides termination, not clock rate.** An 8 MHz clock with 1 ns edges needs it past
    about 2.5 cm. A resistor at the driver brings it up to the line's impedance.
22. **Current returns under its trace. Don't cut that path.** For most boards, one solid ground
    plane beats two joined at a point. Keep each decoupling capacitor's loop and the switching loop
    small. Isolation must span its gap everywhere: no trace, plane or screw across.

### Measuring, batteries and who does it

23. **A bench scope's ground clip is wired to earth.** On a mains-fed circuit it's a short.
    **Never lift the earth or float the scope on a transformer** (fact `elx-float`): its case goes
    live. Use a differential probe rated for the voltage and the category.
24. **Measure fast edges with the short spring ground.** The long clip adds ringing that isn't
    there. Use ×10: ×1 loads the circuit and slows it.
25. **Never charge an ordinary lithium-ion cell below freezing.** Metal plates out and can later
    vent or burn (fact `elx-plate`). A protection board usually watches voltage and current, not
    cold. Use the right charger, a temperature sensor and a matched pack. Don't solder to cells,
    open packs or charge a swollen one. By air: carry-on only, two power banks each, no recharging
    (fact `elx-air`).
26. **Buy what touches the mains.** US workplace rules want electrical equipment approved (fact
    `elx-listed`), a homemade box rarely is. Mains designs, medical devices, hazardous areas and
    large packs need a qualified engineer.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A MOSFET at 7 A,** 20 mΩ guaranteed at 25 °C, rising 0.6% a degree, 45 °C/W, in 45 °C air. Cold
  resistance says 89 °C. Solved, it's **112 °C**. At 8.2 A it passes 150.
- **A 28 V supply plugged into 10 µF of film,** 1.5 µH, 50 mΩ: **51 V**. X7R: more. With 100 µF and
  0.3 Ω beside it, **29 V**.
- **A loop at 21.6 V** with 450 Ω and a transmitter that needs 12: 20 mA leaves 12.6 V, a 22 mA
  alarm 11.7. **It reads well and can't signal a fault.** The most it can stand is 436 Ω.
- **A 24 V relay,** 240 Ω and 0.9 H, letting go at 20 mA: **5.6 ms** with a diode, **1.4 ms** with a
  36 V zener added. The transistor then sees 61 V, so a 60 V part is wrong.

```python
def junction(amps, ohms, theta, ambient, rise):
    """ohms is the guaranteed value at 25 C; rise is its change per degree."""
    gain = theta * amps**2 * ohms
    if gain * rise >= 1:
        return float("inf")  # each degree makes more than a degree
    return (ambient + gain * (1 - 25 * rise)) / (1 - gain * rise)


hot = junction(7, 0.020, 45, 45, 0.006)
assert round(hot) == 112
assert junction(9, 0.020, 45, 45, 0.006) > 175  # too hot
```

### Second checks

- Add up the power on every line. It must equal the input less the output.
- Repeat at lowest and highest supply, no load, full load, a short, hot and cold.

## Mistakes

- **Ripple figured from marked capacitance.** Two 22 µF parts can be 10 µF in place, for four times
  the ripple.
- **A second scope channel's clip on another node.** All the clips are one wire.
- **Parallel lithium cells joined at different voltages.** The rush of current can start a fire.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Mains | Homemade mains circuit, or a floated scope | `BLOCKER` | Rules 23 and 26 |
| Lithium | Charging with no temperature cutoff | `BLOCKER` | Rule 25 |
| Gate drive | On-resistance assumed under its lowest guaranteed gate voltage | `BLOCKER` | Rule 2 |
| Clamp | TVS clamps above the part's maximum | `BLOCKER` | Rule 19 |
| Capacitors | X5R or X7R counted at marked value | `GAP` | Rule 15 |
| Loop | Checked at 20 mA only | `GAP` | Rule 12 |

## Why

### Worst case, not typical

- **The advice:** use guaranteed limits at the hottest, coldest, highest and lowest.
- **The reason:** a bench unit is one sample, near typical, at room temperature.
- **What others do, and why:** they use typical, since it's on the front page and the prototype
  agrees.
- **What it costs:** a bigger part, often cents.
- **When to choose differently:** one unit for yourself, measured, that can fail safely.

### Damp before clamping

- **The advice:** take the ringing out with resistance, then add a TVS for what's left.
- **The reason:** a clamp's voltage rises with current, and the gap to the part's limit is small.
- **What others do, and why:** they fit a TVS alone, since it's one part and stops static.
- **What it costs:** one electrolytic capacitor.
- **When to choose differently:** a part rated above the peak measured at plug-in, hot and cold.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `elx-vth` | What threshold means | [TI SLUA618A](https://www.ti.com/lit/ml/slua618a/slua618a.pdf) | "the data sheet VTH value is defined at 25°C and at a very low current, typically at 250 μA" | 2026-12-29 | 2028-12-29 |
| `elx-range` | Input range, full temperature | [TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf) | "VCM Common-mode voltage V– V+ – 2 V" | 2026-12-29 | 2028-12-29 |
| `elx-ratio` | Excitation drift cancels | [TI SBAA532A](https://www.ti.com/lit/an/sbaa532a/sbaa532a.pdf) | "Ratiometric measurement such that excitation source noise and drift are canceled" | 2026-12-29 | 2028-12-29 |
| `elx-cold` | Degrees don't add | [TI SBAA274A](https://www.ti.com/lit/an/sbaa274a/sbaa274a.pdf) | "This would have produced a 1.5°C error because of the thermocouple non-linearity over temperature." | 2026-12-29 | 2028-12-29 |
| `elx-spot` | Failures inside the safe area | [NASA/TM-2010-216684](https://ntrs.nasa.gov/api/citations/20100014777/downloads/20100014777.pdf) | "thermal runaway condition when the gate voltage was low yet well within the SOA for the MOSFETs" | 2026-12-29 | 2028-12-29 |
| `elx-bias` | One X7R part under voltage | [Würth ANP123b, 2026](https://www.we-online.com/components/media/o800653v410%20ANP123b_EN.pdf) | "start already between 23% (50% of VR) and 12% (100% of VR)" | 2026-12-29 | 2028-12-29 |
| `elx-esr` | ESR a regulator needs | [TI LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf) | "The ESR of the output capacitor should range between 0.3 Ω to 22 Ω" | 2026-12-29 | 2028-12-29 |
| `elx-filter` | Filters and stability | [TI SNVA489C](https://www.ti.com/lit/an/snva489c/snva489c.pdf) | "The output impedance of the filter must be sufficiently small" | 2026-12-29 | 2028-12-29 |
| `elx-hotplug` | Ringing at plug-in | [TI SSZTDA5, 2025](https://www.ti.com/document-viewer/lit/html/SSZTDA5/GUID-A708FC6E-38D2-4FCF-BEB3-0E9E75E1FCEC) | "ringing of the input voltage to almost twice its DC value when first plugged into the system" | 2026-12-29 | 2028-12-29 |
| `elx-tvs` | SMBJ24A: standoff 24 V, clamp 38.9 V | [Vishay SMBJ](https://www.vishay.com/docs/88392/smbj.pdf) | "SMBJ24A LZ BZ 26.7 29.5 1.0 24 1.0 15.4 38.9" | 2026-12-29 | 2028-12-29 |
| `elx-relay` | A diode delays release | [ST AN319](https://www.st.com/resource/en/application_note/an319-relay-drive-protection-stmicroelectronics.pdf) | "The relay contacts will remain closed for some time after the switch is opened" | 2026-12-29 | 2028-12-29 |
| `elx-float` | Floating a scope | [Tektronix, at UW-Madison](https://physics.wisc.edu/courses/home/fall2022/321/lab_equipment/MSO2014_scope_manuals/advanced_scope_info/Making_floating_measurements_on_a_scope.pdf) | "This is an unsafe and dangerous practice and should never be done!" | 2026-12-29 | 2028-12-29 |
| `elx-plate` | Charging in the cold | [NASA JSC-20793 Rev D](https://ntrs.nasa.gov/api/citations/20170009182/downloads/20170009182.pdf) | "Charging lithium-ion type batteries at very low temperatures causing lithium metal deposition that could subsequently lead to failures" | 2026-12-29 | 2028-12-29 |
| `elx-air` | Power banks aboard | [IATA guidance, 2026](https://www.iata.org/contentassets/90f8038b0eea42069554b2f4530f49ea/guidance-to-operators---power-banks.pdf) | "no more than two power banks may be carried per person" | 2026-12-29 | 2027-06-29 |
| `elx-listed` | Approved equipment only | [29 CFR 1910.303](https://www.ecfr.gov/current/title-29/section-1910.303) | "shall be acceptable only if approved, as defined in § 1910.399" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Makers' notes and data sheets, in the table | Parts, limits, methods | Short quotes |
| NASA and 29 CFR 1910 | Batteries, MOSFETs, approval | US government |
| IATA and university pages | Air travel, oscilloscope | Short quotes |

From memory: the loop's fault currents, board wave speed, types R and S, and the last two mistakes.
NIST's thermocouple tables were offline. Product safety and explosive-area standards are sold and
weren't read. Nothing here was measured on a bench. No licensed electrical engineer has reviewed
this.
