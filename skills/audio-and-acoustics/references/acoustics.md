# Acoustics

Read this for a sound level that has to mean something: decibels added, subtracted or carried to
another distance, A, C and Z weighting, averages and maximums, sound power, meters, calibration and
phone apps, sound outdoors, and why a pipe or a cavity rings.

`room-acoustics` takes sound indoors, `noise-control` cutting it, `hearing-and-perception` what a
level does to a listener, `digital-audio` levels in a file. It builds on `controls-and-signals` for
sampling, windows and spectra, `engineering-calculations` for units and combining uncertainty,
`differential-equations` for boundary conditions, and `applied-mathematics`.

## Rules

### Say which level

1. **A level needs five things: quantity, weighting, time, place and conditions.** "LAeq, 10
   minutes, 62 dB, 1.5 m high at the gate, light wind toward us." A bare "62 dB" can't be checked or
   held against a limit.
2. **Pressure level belongs to a place. Power level belongs to the machine.** On a hard floor in the
   open, a small source's sound power level is 8 dB above its pressure level at 1 m, and hung in
   free air it's 11. For a real machine use the area of the box you measured on: LW = average Lp +
   10 log(area in m²) − room correction. Compare brochures on one of the two.
3. **Pick the time measure to fit the sound.** The same 50 ms bursts at 100 dBA, 20 a minute, read
   95 on Fast maximum (LAFmax), 87 on Slow maximum and 82 as an average (LAeq). A limit in one
   can't be checked with another.
4. **A-weighting discards bass on purpose.** It follows the ear at modest levels: by ISO 226, 54 dB
   at 3 kHz sounds about as loud as 89 dB at 50 Hz (worked here; fact `aco-ear`). If the C level is
   15 dB or more above the A level (own judgment), bass dominates: get octave bands before choosing
   a cure.

   | Band, Hz | 31.5 | 63 | 125 | 250 | 500 | 1k | 2k | 4k | 8k |
   |---|---|---|---|---|---|---|---|---|---|
   | A, dB | −39.4 | −26.2 | −16.1 | −8.6 | −3.2 | 0 | 1.2 | 1.0 | −1.1 |
   | C, dB | −3.0 | −0.8 | −0.2 | 0 | 0 | 0 | −0.2 | −0.8 | −3.0 |

   Z is flat. Never weight a level twice.
5. **Octave bands aren't an FFT.** Each band is twice as wide as the one below, so white noise
   climbs 3 dB an octave in bands and is flat in a density. For a hum or a whine, use a narrow-band
   spectrum by the rules in `controls-and-signals`.

### Adding and subtracting

6. **Add energies, unless the sounds are copies of each other.** Two unrelated equal sources make 3
   dB more. The same signal from two loudspeakers makes 6 dB more in one spot and almost nothing in
   another. So do tones from two machines locked to one speed: walk around before believing a
   reading.
7. **Taking away the background multiplies your error.** With the source on only 2.5 dB above the
   background, each 0.5 dB of error in the "on" reading becomes 1.1 dB in the answer. At 10 dB
   above, it's 0.6.

   | On, minus background | Do |
   |---|---|
   | 10 dB or more | Nothing. The error is under 0.5 dB |
   | 5 to 10 | Correct by energy, and say so |
   | Under 5 | Don't report a figure (fact `aco-background`). Say "no more than the 'on' reading", then go closer or at night |

   

   Use your own standard's lines where they differ.

### Which distance rule, and where it stops

| Source | Falls by | Good when | Stops when |
|---|---|---|---|
| Small source, open air | 6 dB per doubling | Beyond several machine sizes and a wavelength | Close in, where a step can change it either way |
| Long line, evenly loud | 3 dB per doubling | Nearer than its length over π | Farther: it turns into 6 |
| Large radiating wall | Almost nothing | Nearer than its short side over π | Farther: 3, then 6 |
| Indoors | 6 dB near, then flat | Out to where the room takes over | `room-acoustics` has the distance |

8. **Never scale a reading taken against a machine out to a property line.** Close in, one panel can
   dominate. Go through sound power.

### Outdoors

9. **Wind and temperature move more sound than most walls do.** Levels near a road have shifted by
   up to 7 dB within 100 m from wind alone (fact `aco-refraction`). Sound carries downwind and on
   clear, still nights when the ground is colder than the air. Measure when people complain.
10. **Damp air usually absorbs less, not more.** Each frequency has a humidity where absorption
    peaks (fact `aco-humid`), and at 20 °C it's low. In dB per 100 m, worked out here:

    | Humidity at 20 °C | 10% | 20% | 50% | 70% |
    |---|---|---|---|---|
    | 4 kHz | 11.0 | 7.5 | 3.0 | 2.3 |
    | 8 kHz | 17.6 | 21.7 | 10.5 | 7.8 |

    Below 500 Hz it hardly matters within a few hundred meters.
11. **A barrier has a ceiling of about 20 dB** (fact `aco-barrier`), and 10 is a good one. Breaking
    the line of sight gives about 5. For a path over the top longer by d meters: 10 log(3 + 40 d
    f/c). It must be solid, near the source or the listener, run
    well past the line of sight at both ends, and block 10 dB more than it's asked
    for (fact `aco-solid`). A hedge or a row of trees gives almost none.
12. **The usual outdoor method changed.** ISO 9613-2:2024 replaced the 1996 edition (fact
    `aco-9613`), and an amendment was in draft when checked (BSI lists it as ISO 9613-2:2024/DAmd
    1). Ask which one a report used.

### Meters, calibration and phones

13. **Check with an acoustic calibrator before and after, every session.** A US highway handbook's
    rule: under 0.4 dB of change, leave the data; 0.4 to 0.5, adjust it; over 0.5, throw it away and
    repeat (fact `aco-drift`). Adding 0.8 dB back assumes you know when it moved. Send both to a
    laboratory on schedule.
14. **Class 1 or class 2 is a tolerance,** wider for class 2, mostly at the top and bottom of the
    range. Ask which the rule or contract needs.
15. **A phone tells you whether to look closer.** NIOSH gives ±2 dBA for its own free app (fact
    `aco-app`), which runs on Apple devices only. For Android it says accuracy can't be verified now
    (fact `aco-android`). A phone may also compress loud sound and drop bass, with no warning.
16. **Keep your body, walls and wind out of it.** Use a tripod, 1.2 to 1.5 m up, a foam windscreen,
    and 3 m or more from walls unless the rule says otherwise. Over 11 mph (5 m/s) of wind, stop
    (fact `aco-wind`). Point it as its maker says: some face the source, some the ceiling.
17. **For a machine's sound power, use the current ISO 3744,** published in 2025 (2026 in Europe).
    It leaves out short impulsive events (fact `aco-power`), and its scope warns that long sources
    such as conveyors may not suit it.
18. **Give an uncertainty.** One careful outdoor visit with a class 1 meter may still be 3 dB or
    more from the yearly average (own judgment), because of weather.

### Pipes, cavities and circuits

19. **While everything is small beside the wavelength, draw a circuit.** Pressure is voltage, volume
    flow is current. A slug of air of density ρ, length L and area S is an inductor ρL/S; a cavity
    of volume V is a capacitor V/(ρc²). Past about a tenth of a wavelength, use waves.
20. **Add the end corrections.** Air beyond an opening moves too: 0.85 of the radius at an end flush
    with a wall (fact `aco-end`), about 0.6 at a free end. Leaving them out put the example 22%
    high.
21. **Boundary conditions set the notes.** A rigid wall stops the air, and an open end holds the
    pressure near zero. Open at both ends or closed at both: all multiples of c/2L. Closed at one:
    odd multiples of c/4L. c is 343 m/s at 20 °C and 331 at 0 °C.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A fan reads 78.0 dBA on, 75.5 off.** Energy subtraction says 74.4. With 0.5 dB of random error
  in each reading, 95% of answers fall between **70.8 and 76.5**. Report "under 78".
- **A 40 m conveyor, 80 dBA at 2 m** from its middle. At 10 m it's **71.8**, not the 73.0 of the
  line rule or the 66.0 of the point rule. At 200 m it's **48.3**.
- **A 1.0 L cavity** with a neck 20 mm across and 30 mm long, flush inside and free outside, rings
  at **145 Hz**. Without end corrections, the sum says 177.

Background, weighting and a finite line, to adapt:

```python
import math


def minus(on, off):
    """Source alone, and how much an error in 'on' is multiplied."""
    left = 10 ** (on / 10) - 10 ** (off / 10)
    return 10 * math.log10(left), 10 ** (on / 10) / left


def a_weight(f):
    top = 12194**2 * f**4
    mid = math.sqrt((f**2 + 107.7**2) * (f**2 + 737.9**2))
    return 20 * math.log10(top / ((f**2 + 20.6**2) * mid * (f**2 + 12194**2))) + 2.0


def line(level, near, far, length):
    def heard(r):
        return math.atan(length / (2 * r)) / r

    return level + 10 * math.log10(heard(far) / heard(near))


alone, factor = minus(78.0, 75.5)
assert abs(alone - 74.4) < 0.05 and abs(factor - 2.28) < 0.01
assert abs(a_weight(1000)) < 0.05 and abs(a_weight(63) + 26.2) < 0.1
assert abs(line(80, 2, 10, 40) - 71.8) < 0.05
```

### Second checks

- The bands, weighted and added, should come back to the meter's own dBA within about 1 dB.
- Move the microphone half a meter. A change over 3 dB means a standing wave or the near field.
- Switch the source off. If the reading hardly moves, you measured the background.


## Mistakes

- **Averaging decibels as plain numbers.** For 60 and 80 dB, half the time each, the average is 77.
- **"Twice as loud" for 3 dB.** That's twice the energy.

- **A dose meter's average taken as Leq.** One set to a 5 dB exchange rate isn't an energy average.
- **"0 dB is silence."** It's a reference, 20 µPa in air. Water uses 1 µPa, so the two don't
  compare.
- **A sound level read off a recording** whose gain was automatic or not written down.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Quantity | A level with no weighting, time or place | `BLOCKER` | Rule 1 |
| Power or pressure | Two machines compared on different quantities | `BLOCKER` | Rule 2 |
| Background | No "off" reading, or a gap under 5 dB reported as a figure | `BLOCKER` | Rule 7 |
| Calibration | No before and after check in the record | `GAP` | Rule 13 |
| Weather | An outdoor level with no wind recorded | `GAP` | Rules 9 and 16 |
| Edition | A model or test citing a replaced standard | `DRIFT` | Rules 12 and 17 |

## Why

### Report a bound when the background is close

- **The advice:** under 5 dB of gap, say "no more than", not a figure.
- **The reason:** the sum always gives a neat answer, and at that gap it's mostly error.
- **What others do, and why:** they correct down to 3 dB, since some methods do.
- **What it costs:** a second visit, closer or at night.
- **When to choose differently:** the method you must follow allows 3 dB. Then say so.

### Throw out a day that drifted

- **The advice:** over 0.5 dB between checks, repeat.
- **The reason:** a jump could have come at any reading, or mean a damaged microphone.
- **What others do, and why:** they add the difference back, because the day is paid for.
- **What it costs:** the day.
- **When to choose differently:** a survey only looking for the loud areas.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `aco-ear` | The 2003 and 2023 contours agree; older books, with 79 dB, don't | [Suzuki and others, 2024](https://www.jstage.jst.go.jp/article/ast/45/1/45_e23.66/_pdf) | "ISO 226:2023 may be regarded as having the same characteristics as ISO 226:2003" | 2026-12-29 | 2028-12-29 |
| `aco-background` | Too close to subtract | [FHWA-HEP-18-065, 2018](https://www.fhwa.dot.gov/Environment/noise/measurement/fhwahep18065.pdf) | "does not exceed the background level by 5 dB or more, then the source-only level cannot be accurately determined" | 2026-12-29 | 2028-12-29 |
| `aco-refraction` | Wind bends sound | [FHWA, barrier design](https://www.fhwa.dot.gov/environment/noise/noise_barriers/design_construction/design/design03.cfm) | "affected by up to 7 dB(A) as a result of wind refraction within just 100 m" | 2026-12-29 | 2028-12-29 |
| `aco-humid` | Absorption peaks at one humidity | [NASA TN D-8406, 1977](https://ntrs.nasa.gov/api/citations/19770018971/downloads/19770018971.pdf) | "is the humidity at which absorption is a maximum for a given frequency and temperature" | 2026-12-29 | 2028-12-29 |
| `aco-barrier` | The most a barrier does | [FHWA, barrier design](https://www.fhwa.dot.gov/environment/noise/noise_barriers/design_construction/design/design03.cfm) | "the maximum noise reduction that can be achieved by a barrier is 20 dB(A) for thin walls and 23 dB(A) for berms" | 2026-12-29 | 2028-12-29 |
| `aco-solid` | How solid | [UFC 3-450-01, 2022](https://www.wbdg.org/FFC/DOD/UFC/ufc_3_450_01_2022.pdf) | "at least 10 dB greater than the calculated insertion loss of the barrier in all octave bands" | 2026-12-29 | 2028-12-29 |
| `aco-9613` | A new edition | [BSI, BS ISO 9613-2:2024](https://knowledge.bsigroup.com/products/acoustics-attenuation-of-sound-during-propagation-outdoors-engineering-method-for-the-prediction-of-sound-pressure-levels-outdoors) | "This second edition cancels and replaces the first edition" | 2026-12-29 | 2027-12-29 |
| `aco-drift` | When to discard | [FHWA-HEP-18-065, 2018](https://www.fhwa.dot.gov/Environment/noise/measurement/fhwahep18065.pdf) | "calibration by greater than 0.5 dB, then discard all data measured with that system" | 2026-12-29 | 2028-12-29 |
| `aco-app` | NIOSH's app | [NIOSH, Sound Level Meter app](https://www.cdc.gov/niosh/noise/about/app.html) | "Accurate within ± 2 dBA." | 2026-12-29 | 2027-12-29 |
| `aco-android` | Android | [NIOSH, Sound Level Meter app](https://www.cdc.gov/niosh/noise/about/app.html) | "Verifying the accuracy of an Android-based app is not currently possible." | 2026-12-29 | 2027-12-29 |
| `aco-wind` | Too windy | [FHWA-HEP-18-065, 2018](https://www.fhwa.dot.gov/Environment/noise/measurement/fhwahep18065.pdf) | "Do not make sound level measurements when winds exceed 11 mph" | 2026-12-29 | 2028-12-29 |
| `aco-power` | Not for impacts | [BSI, BS EN ISO 3744:2026](https://knowledge.bsigroup.com/products/acoustics-determination-of-sound-power-levels-of-noise-sources-using-sound-pressure-engineering-methods-for-an-essentially-free-field-over-a-reflecting-plane-2) | "except for short duration, impulsive events" | 2026-12-29 | 2027-12-29 |
| `aco-end` | The flush end | [UNSW, Helmholtz resonance](https://newt.phys.unsw.edu.au/jw/Helmholtz.html) | "is 0.85 times the radius of the pipe" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| FHWA, NIOSH, NASA and UFC pages, in the table | Outdoors, meters, phones | US government |
| NRC Canada, UNSW, IEC and BSI | The ear, resonators, editions | Copyrighted, short quotes |

The standards for meters, sound power and outdoor sound are sold and weren't read. The weighting and
air formulas are the published ones, from memory, checked against known values. No acoustics
engineer has reviewed this.
