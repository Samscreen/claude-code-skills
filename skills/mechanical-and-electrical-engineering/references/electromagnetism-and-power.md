# Electromagnetism and power

Read this for fields in real equipment, then power: transformers, generators, power factor, voltage
drop, breakers in series, arc flash, grounding, bonding, lightning, surge, noise, and magnets that
lift.

`circuits-and-motors` has motors, wire size, breaker ratings, capacitors and drives.
`controls-and-signals` has shields by frequency and plasma-table grounds. `electronics` has boards.
It builds on `circuits-and-motors`, and on complex numbers from `applied-mathematics`.

**Work inside energized gear is for a qualified person,** and dead first: see
`tracing-a-machine-fault`. A protection, arc-flash or grounding study for a real site is a licensed
engineer's, to the local electrical code.

## Rules

### The basics

- **Charge** makes an electric field. By Gauss's law, the field out of a closed surface counts the
  charge inside.
- **Current** makes a magnetic field round itself. By Ampere's law, B = μ₀I/(2πr) beside a long
  wire: 100 A at 10 cm is 0.2 mT.
- **A changing magnetic field makes a voltage** (Faraday's law): turns × area × rate of change. It
  runs transformers and puts noise in loops.
- **A field pushes a current** (Lorentz force): force = B × current × length.
- **Inductance** is flux per amp. It stores ½LI² and fights change, so opening a coil makes a spike.
- **Current always returns to its source.** Earth isn't where it's going.

### Fields that matter

1. **Alternating current crowds to the surface.** Copper's skin depth is 8.5 mm at 60 Hz and 0.066
   at 1 MHz. In steel at 60 Hz it's about a millimeter, so steel carries it badly.
2. **Treat iron as a circuit, until it's full.** Flux is ampere-turns over reluctance, and any air
   gap is most of the reluctance. The model ends where steel saturates, about 1.5 to 2 T.
3. **A wire radiates when current goes out and doesn't come back beside it.** Field at distance r is
   60π × I × L / (wavelength × r), for a wire short beside the wavelength, in open space. The common
   form, 1.26 × 10⁻⁶ × fIL/r, is twice that: it counts a test floor's reflection already.

### Transformers

4. **Put everything on one power base before adding impedances** (per unit). New value = old × new
   kVA / old kVA. A 1,000 kVA, 5.75% unit feeding a 75 kVA, 5% one adds 0.43%, not 5.75.
5. **A ground fault looks smaller from a delta primary.** At the wye terminals it can equal a
   three-phase fault, but two primary lines see 58% of it and the third nothing (fact `emp-delta`).
   Shift the curve before saying the primary fuse protects it.
6. **Switch-on current isn't a fault.** It's 8 to 12 times full load, taken at 0.1 second (fact
   `emp-inrush`), and up to 25 times at 0.01, in peak amps, by the same guide. Set the primary's
   instantaneous trip above that and below the fault.
7. **Harmonics raise a transformer's eddy loss by their order squared,** on top of its resistance
   loss. Work out the loss factor (fact `emp-harmonic`), then the safe current (see the table). **A
   K-13 transformer** is built for loads whose K-factor, the sum of (harmonic amps / rated amps)² ×
   order², is up to 13.
8. **Taps shift the voltage, not the drop.** Most are changed dead only.

### Generators

9. **A generator isn't a stiff source.** Its fault current starts near rated current / X″d and
   decays (fact `emp-decay`). What's left depends on its excitation: about three times rated with
   support, less than rated without. **So a breaker sized for the utility may never trip on the
   generator.** Plot both.
10. **Never backfeed.** A generator needs a transfer switch or interlock that can't join it to the
    utility: a line worker can die at the other end of your transformer. An electrician fits it, and
    settles where the neutral is bonded. `staying-up` has running one and its carbon monoxide.

### Protection, voltage and power factor

11. **Voltage drop is I(R cos φ + X sin φ)** per phase, times √3 line to line. In big cable X
    matters as much as R, so a bigger wire helps less. Check it at motor start.
12. **The nearest breaker upstream should trip first.** Compare curves at the highest and lowest
    fault current. Delay buys order, and costs arc energy. Across a delta-wye transformer leave 15%
    more room between the curves: in a line-to-line fault one primary line sees full current and the
    secondary 87%.
13. **Arc-flash energy goes with time as much as current,** so a weak source that trips the breaker
    late, or never, can burn worse. Federal rules make utilities estimate the heat (fact `emp-arc`).
    A plant's estimate comes from NFPA 70E, reviewed at least every five years (fact `emp-five`),
    and at once after a new transformer, breaker, setting, generator or utility supply. **No label,
    or an old one, means nobody knows: don't open it live.**
14. **Correct power factor at the utility bill's figure, not to 1.** Kvar = kW × (tan φ₁ − tan φ₂).

### Grounding: one word, several jobs

15. **Name which job you mean.**

| Job | What it does | What it doesn't |
|---|---|---|
| Equipment bonding | Metal path back to the source, so a fault trips the breaker (fact `emp-path`) | Stop a shock |
| System ground | Ties one supply wire to earth | Trip breakers |
| Ground rod | Lightning, utility faults | Carry enough to trip a breaker (fact `emp-rod`) |
| Signal reference | Same zero for all the electronics | Safety. It never replaces bonding |
| Ground-fault interrupter (GFCI) | Trips on the few thousandths of an amp through a person | Bonding, or a shock from line to line |

16. **A rod never replaces the bonding wire.** 120 V through 25 Ω is under 5 A. The breaker holds
    and the metal stays live. A machine rarely needs its own rod (fact `emp-auxiliary`). If its
    maker asks for one, as plasma tables do, fit it **as well as** the bonding wire and joined to
    it.
17. **Neutral and ground join once,** at the service or the separate source (fact `emp-bond`). Join
    them again and normal current runs on cabinets and pipes.
18. **Bring every ground to one common point,** and power, phone and data in beside each other. A
    second rod for "clean" ground, not bonded to the first, is dangerous: a strike puts thousands of
    volts between them.

### Lightning, surge and noise

19. **A plug-in protector isn't lightning protection** (fact `emp-strike`). Fit one at the service,
    then at the equipment, with short leads: every meter adds about 1,000 V per kA/µs. In a storm,
    unplug nothing.
20. **Find the path before the cure:**

| Path | Sign | Cure |
|---|---|---|
| Shared wire | Moves with load current | Separate returns, one point |
| Electric field | High voltage nearby, high-impedance input | Shield, grounded |
| Magnetic field | High current nearby, a loop | Twist, shrink the loop, distance |
| Radiation, cable current | Megahertz, moves when you grab the cable | Bond both ends all round, ferrite, short leads |

21. **Cross power and signal cables at right angles,** and keep them 12 inches apart. A slow analog
    shield is grounded at one end (ABB's note, in Sources), a drive's motor cable at both.

### Magnets

22. **A lifting magnet's rating is for thick, clean, flat steel.** Thin plate fills with flux (fact
    `emp-thin`): one maker's 2,500 lb magnet is rated 220 on 1/4 inch plate. Paint, scale, heat and
    alloy cut it more, and thin sheet sags and peels off. Use the maker's table for that thickness,
    one sheet at a time. **Ask what safety factor it holds.** The same maker wants three to one on
    the pull that breaks it free (fact `emp-three`), yet says its ratings hold about two, so take a
    third off. **Nobody under or beside the load,** and test it an inch up. A power failure drops an
    electromagnet's load, unless it has a battery.
23. **Opening a big magnet's circuit is dangerous.** The rule for cranes wants a switch that locks
    open and a way to discharge it (fact `emp-discharge`).
24. **Keep implants away.** The US regulator says 6 inches for phones and watches (fact
    `emp-implant`). For a lifting magnet or welder, ask the implant's maker and the doctor first.

### Which formula, and where it stops

| Method | Good when | Stops when |
|---|---|---|
| Ordinary circuit laws | Wires under about a tenth of a wavelength | Fast edges, long cable: use waves |
| Fault = full load / impedance | Big utility, transformer terminals | Generator, long cable, ratings (add motors) |
| Safe current √((1 + P)/(1 + F·P)) | Dry type; P is rated eddy loss over I²R, F the loss factor | Oil-filled: add other stray loss |

### Worked examples

Solved two ways; numbers made up.

- **A 250 kVA, 480 V generator,** X″d 0.12, X_d 2.8, no excitation support, behind a 400 A breaker
  set to trip at once at 4,000 A. The steady part of a three-phase fault starts at **2,506 A** and
  falls to **107 A** within seconds. The first cycle's offset might trip it, and so might a ground
  fault, which starts higher. After that nothing does, so don't count on it.
- **A magnet with two 50 × 50 mm faces at 0.9 T** lets go at 1,611 N on a thick block, by B²A/(2μ₀),
  so it's good for a third of that. On a 6 mm strip as wide as the poles, full at 1.8 T, it lets go
  near **93 N**.
- **A 1 m cable carrying 5 µA at 50 MHz** makes 52 µV/m at 3 m in open space, and 105 over a test
  floor. The US home limit there is 100 (47 CFR 15.109), so it fails.

A 480 V ground fault from the delta side:

```python
import cmath
import math

kva, z, v_pri, v_sec = 1500, 0.0575, 13_800, 480
a = cmath.rect(1, 2 * math.pi / 3)
seq = 1 / (3 * z)  # positive = negative = zero; bolted, equal impedances, stiff supply
pos, neg = seq * cmath.rect(1, math.pi / 6), seq * cmath.rect(1, -math.pi / 6)
base = kva * 1000 / (math.sqrt(3) * v_pri)
lines = [abs(a ** (2 * n) * pos + a**n * neg) * base for n in range(3)]
three_phase = base / z
fault = 3 * seq * kva * 1000 / (math.sqrt(3) * v_sec)
turns = fault * (v_sec / math.sqrt(3)) / v_pri  # second way: ampere-turns
assert [round(x) for x in lines] == [630, 0, 630]
assert abs(turns - max(lines)) < 0.01
assert abs(max(lines) / three_phase - 1 / math.sqrt(3)) < 1e-9
```

## Mistakes

- **The first fault on an ungrounded system left alone.** It trips nothing. Find it before the
  second.
- **A dead wire beside a live one.** It can pick up voltage: test, then ground.
- **Steel conduit round one phase only.** It heats. Keep a circuit's wires together.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Fault path | A rod in place of a bonding wire | `BLOCKER` | Rule 16 |
| Generator | No interlock, or trips never checked on it | `BLOCKER` | Rules 9 and 10 |
| Lift | Magnet's headline rating used on thin plate | `BLOCKER` | Rule 22 |
| Neutral | Joined to ground more than once | `BLOCKER` | Rule 17 |
| Primary device | Three-phase fault only | `GAP` | Rules 5, 12 |
| Arc label | Older than the last change | `BLOCKER` | Rule 13 |

## Why

### The wire, not the rod

- **The advice:** prove the metal path back to the source.
- **The reason:** a breaker trips on current, and earth lets too little through.
- **What others do, and why:** they add a rod: "ground" sounds like where current goes.
- **What it costs:** a wire.
- **When to choose differently:** never for safety.

### Check protection on the generator too

- **The advice:** plot trips against its falling curve.
- **The reason:** a fault nothing clears keeps burning.
- **What others do, and why:** they use the utility's figure.
- **What it costs:** an hour.
- **When to choose differently:** a small set with its own breaker.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `emp-path` | The fault path | [29 CFR 1910.304](https://www.ecfr.gov/current/title-29/section-1910.304) | "The path to ground from circuits, equipment, and enclosures shall be permanent, continuous, and effective." | 2026-12-29 | 2027-12-29 |
| `emp-bond` | Where they join | [29 CFR 1910.304](https://www.ecfr.gov/current/title-29/section-1910.304) | "connected to the grounded circuit conductor on the supply side of the service disconnecting means" | 2026-12-29 | 2027-12-29 |
| `emp-rod` | A rod trips nothing | [EC&M](https://www.ecmweb.com/content/article/20886840/the-path-of-least-resistance) | "A ground rod with a resistance of 25 ohms does not provide an effective fault current path." | 2026-12-29 | 2028-12-29 |
| `emp-auxiliary` | A machine's own rod | [Mike Holt, on the 2014 code](https://www.mikeholt.com/newsletters.php?action=display&letterID=1472) | "An auxiliary electrode typically serves no useful purpose" | 2026-12-29 | 2028-12-29 |
| `emp-arc` | Estimate the heat | [29 CFR 1910.269](https://www.ecfr.gov/current/title-29/section-1910.269) | "make a reasonable estimate of the incident heat energy" | 2026-12-29 | 2027-12-29 |
| `emp-five` | Reviewing the study | [EC&M](https://www.ecmweb.com/safety/article/20901351/electrical-risk-assessments-reap-big-rewards) | "at least one review every five years" | 2026-12-29 | 2027-12-29 |
| `emp-discharge` | Magnet circuits on cranes | [29 CFR 1910.179](https://www.ecfr.gov/current/title-29/section-1910.179) | "Means for discharging the inductive load of the magnet shall be provided." | 2026-12-29 | 2027-12-29 |
| `emp-delta` | Seen from the primary | [SKM guide 23](https://skm.com/applicationguides23.html) | "The primary-side phase A and C relays would see 0.58" | 2026-12-29 | 2028-12-29 |
| `emp-inrush` | Switch-on current | [SKM guide 11](https://www.skm.com/applicationguides11.html) | "The most common point is 8-12 times rated FLA at 0.1 seconds." | 2026-12-29 | 2028-12-29 |
| `emp-harmonic` | The loss factor | [CHK Power Quality, 2024](https://powerquality.blog/2024/09/13/an-introduction-to-transformer-harmonic-current-derating-metrics/) | "the ratio of the total winding eddy current losses due to the harmonics" | 2026-12-29 | 2028-12-29 |
| `emp-decay` | A falling fault | [Cummins, 2020](https://www.cummins.com/sites/default/files/2021-02/PowerHour%20-%20Generator%20Set%20Overcurrent%20Protection%202020-11-12.pdf) | "Alternator fault current decays, not constant" | 2026-12-29 | 2028-12-29 |
| `emp-strike` | Plug-in protectors | [National Weather Service](https://www.weather.gov/safety/lightning-indoors) | "Typical surge protectors will not protect equipment from a lightning strike." | 2026-12-29 | 2028-12-29 |
| `emp-thin` | Thin plate saturates | [Goudsmit Magnetics](https://www.goudsmitmagnetics.com/en-us/knowledge-base-lifting-capacity-influencing-factors) | "If the load is too thin, the material becomes saturated with field lines" | 2026-12-29 | 2028-12-29 |
| `emp-three` | Safety factor, page 6; the table is on 4 | [Eriez, MB-2311](https://www.eriez.com/Documents/Literature/Brochures/Products/MB-2311-Eriez-SafeHold-Lift-Magnet.pdf) | "A minimum three-to-one safety factor must be applied" | 2026-12-29 | 2028-12-29 |
| `emp-implant` | Phones and watches | [FDA](https://www.fda.gov/radiation-emitting-products/cell-phones/magnets-cell-phones-and-smart-watches-may-affect-pacemakers-and-other-implanted-medical-devices) | "at least six inches away from implanted medical devices" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| US rules, NWS, FDA | Grounding, work rules, lightning, implants | US government |
| Cummins, SKM, Goudsmit, Eriez, CHK (a reprint), ABB technical note 138 | Generators, faults, magnets, harmonics, shields | Copyrighted, short quotes |
| EC&M, Mike Holt | Rods, arc-flash reviews (both report sold standards) | Copyrighted, short quotes |

The electrical code, NFPA 70E and the IEEE books are sold and weren't read. Rules 8, 10, 14, 18 and
20, the K-13 and GFCI lines, the 1.5 to 2 T range and the mistakes are from memory. No licensed or
academic expert has reviewed this.
