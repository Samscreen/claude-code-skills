# Loudspeakers and microphones

Read this for how loudspeakers and microphones behave and connect: Thiele/Small parameters, sealed
and ported boxes, crossovers, sensitivity, impedance, amplifiers, bridging, 70 V lines, cables, hum
and ground loops, microphone data sheets and patterns, headphones, and measuring a speaker in a
room.

`acoustics` holds decibels, distance and wavelength, `room-acoustics` what the room adds,
`live-sound` arrays and feedback, `recording-and-mixing` phantom power and where to put a
microphone. It builds on `circuits-and-motors` (impedance, protective earth), `electronics` (noise,
scopes, Class D parts), `differential-equations` (the damped resonance a driver is),
`controls-and-signals` (windows, shields), `acoustics` and `digital-audio`.

**Mains and big amplifiers can kill.** Capacitors in amplifiers, valve gear and electrostatic panels
stay charged: opening one is for someone trained to prove it dead. A 70 V or 100 V line can shock.
In a building, an electrician or licensed installer runs it to the local code. Overhead speakers
need rated hardware and a qualified rigger.

## Rules

### Boxes

1. **A driver in a box is one damped resonance.** fs, Qts and Vas (the air as springy as its
   suspension) place it. Sealed: α = Vas/Vb, fc = fs√(1 + α), Qtc = Qts√(1 + α). Qtc 0.707 is
   flattest, and smaller boxes raise fc and the bump.
2. **Use parameters measured on your driver, after breaking it in.** They're small-signal values:
   makers' figures drift by 10 to 20%, and shift again when loud.
3. **Add every ohm ahead of the driver.** Cable, inductor and amplifier resistance raise Qes by (Re
   + R)/Re. That's what damping factor does, and Re itself is in the loop: past about 50, little
   changes. A crossover coil's 0.5 Ω matters far more than an amplifier's 0.01.
4. **Below its tuning, a ported box lets go of the cone.** At the tuning frequency the cone barely
   moves. Below it the air slides in and out and nothing holds it. Put a fourth-order high-pass a
   little under tuning. A power limiter won't save it.
5. **Ask how Xmax was worked out.** One maker's 12-inch woofer has a 19 mm winding in a 10 mm gap
   (fact `lou-winding`): 4.5 mm of overhang each way. It lists 7 mm (fact `lou-xmax`), which is that
   plus a quarter of the gap. Others use a distortion limit. Some give peak to peak.
6. **An octave lower takes four times the air** for the same level: 4 times the travel, or the cone
   area.

### Crossovers and radiation

7. **Expect the baffle step.** Low sound spreads all round, high sound only forward (fact
   `lou-step`): 6 dB in all, half of it near 115/width in meters, so 575 Hz for 0.2 m. Rooms give
   some bass back, so start with 3 to 4 dB of correction, and listen.
8. **Design on measured acoustic slopes, not the filter alone.** The driver's own roll-off adds to
   the filter's. For Linkwitz-Riley sums, second-order needs one driver's polarity flipped, and
   fourth-order doesn't (fact `lou-invert`). Flip it and look for a deep, even notch: that proves
   the drivers are in step.
9. **Two drivers cancel off axis.** Spaced d apart, the first null is where d·sin θ is half a
   wavelength. At 2.5 kHz and 150 mm that's 27° up or down. Cross lower or mount closer.
10. **Judge the off-axis curve too.** Most sound reaching a listener indoors left the box at other
    angles. An equalizer moves both together, so it can't fix a mismatch.

### Power and wire

11. **Compare sensitivity at the same power.** 2.83 V is 1 W in 8 Ω but 2 W in 4 Ω, so "88 dB at
    2.83 V" on a 4 Ω speaker is 85 dB for 1 W. Doubling power adds 3 dB.
12. **Match an amplifier to the lowest impedance, not the nominal.** A nominal 8 Ω often dips to 6
    or below. Bridged, each channel sees half the load, so 8 Ω looks like 4: only if its manual
    allows it, wired as it shows. Bridging can put four times the power into the same driver, so
    check that rating too. **Never run a tube amplifier without its speaker or a rated dummy load:**
    the output transformer can arc and fail. Use the tap its maker gives for the load, and switch
    off before changing speakers.
13. **Amplifiers and powered speakers go on last and off first.** Mute before plugging in, or
    switching 48 V.
14. **Assume both speaker terminals are live.** Many Class D amplifiers are bridged. One maker warns
    that both outputs are hot, sitting near half the supply (fact `lou-hot`). Never join a minus to
    earth, to another minus, or to an earthed oscilloscope's clip. Use a differential probe, or two
    channels subtracted with neither clip attached, and don't float the scope (`electronics`, rule
    23). For a subwoofer's speaker-level input, get its maker's wiring for bridged amplifiers.
15. **Speaker cable needs enough copper, and nothing exotic.** Keep the loop under 5% of the
    impedance. Inside a wall or ceiling it also needs the fire rating the local code asks for. 20 m
    of 2.5 mm² pair is 0.28 Ω.
16. **On a 70 V line, add the taps, then measure.** Load is 4,900/W ohms at W watts of taps
    (10,000/W at 100 V). Rane's rule is an amplifier of 1.5 times the total (fact `lou-seventy`).
    Before connecting the amplifier, test the line with an impedance meter, which uses AC. A
    multimeter reads only the windings' resistance. If the amplifier trips on bass though the taps
    are fine, the transformers are saturating, which can destroy it (fact `lou-saturate`): add a
    high-pass at 70 to 100 Hz.

### Hum

17. **Never lift a safety earth, on anything, for any hum** (fact `lou-earth`). No cheater plug, no
    taped pin. A fault that would have tripped a breaker then waits on the case, the microphone or
    the strings.
18. **Break the loop in the signal instead.** In order:
    - Run the laptop on battery. If the hum stops, the loop goes through its charger.
    - Feed both ends from one outlet group, within its rating.
    - Use a balanced output into a balanced input.
    - Fit an audio transformer in the line, or an isolator in the USB lead.
    - A direct box's ground-lift switch is fine: it opens the signal shield, not the mains earth.
19. **Balance is matched impedance, not mirrored voltage** (fact `lou-balance`). One leg may carry
    no signal and the pair still rejects hum. An unbalanced plug at one end undoes it.
20. **Tie a balanced audio cable's shield to the case at both ends,** as AES48 says (fact
    `lou-shield`). The one-end rule in `controls-and-signals` is for slow sensor signals. If both
    ends hum, the gear has a fault inside. Lifting it at the receiving end is a workaround.

### Microphones

21. **Turn a data sheet into one level.** Output = sensitivity × pressure, and 94 dB SPL is 1 Pa.
    Then compare with the preamp's noise and its clip point.
22. **Check the weighting on self noise.** One studio condenser is 7 dB-A and 17.5 dB by the CCIR
    method (fact `lou-ccir`). Max SPL also needs its distortion figure: 0.5% is stricter than 1%.
23. **Proximity effect belongs to directional types only.** Omnis have none, and a figure-of-eight
    has most. From a small source at 5 cm, theory gives a cardioid about 15 dB at 100 Hz. "Flat" on
    a vocal microphone means flat at some distance, which the sheet should state (fact `lou-prox`).
24. **Headphones follow their source.** An output's resistance divides with the headphone's
    impedance, which varies with frequency. One popular interface has 50 Ω (fact `lou-head`). Aim
    for a source under an eighth of the impedance. Seal and fit change bass more.

### Measuring a speaker in a room

25. **Gate out the room, then believe nothing below 1/gate.** The clean time runs to the first
    reflection, usually the floor: 1 m apart and 1.2 m up, 4.7 ms, so nothing under 214 Hz is real.
    The smooth line below that is the window's shape.
26. **Get bass up close.** Hold the microphone within a tenth of the cone's radius, scale the port
    by its diameter ratio, sum with phase, add the baffle step, and join near 250 to 400 Hz.

### Which model, and where it stops

| Model | Good for | Stops working when |
|---|---|---|
| Thiele/Small, small signal | Box size and tuning | The cone moves past about half of Xmax |
| Resistive divider | Cable, headphones | Impedance has large phase |
| Point source | Bass, distance | The driver is wider than a third of a wavelength |
| First-order pattern | Mid frequencies | High frequencies, or near a surface |

### Worked examples

- **A sealed box.** fs 30 Hz, Qts 0.35 (Qes 0.376, Qms 5), Vas 80 L. For Qtc 0.707, α =
  (0.707/0.35)² − 1 = 3.08, so Vb = **26.0 L** and fc = 30 × 2.02 = **60.6 Hz**. A 0.5 Ω coil on Re
  5.6 lifts Qes to 0.410, Qts to 0.379 and Qtc to **0.765**. The code agrees on both.
- **A dynamic microphone's hiss.** 1.12 mV/Pa into a preamp with −128 dBu A-weighted noise (0.308
  µV): 94 + 20 log(0.308/1,120) = **22.8 dB SPL**. The microphone's own 150 Ω gives −133.0 dBu,
  weighted alike, so a perfect booster gains **5.0 dB** and a real one less. In decibels, 94 − (128
  − 56.8) = 22.8. A quiet room is noisier.
- **Headphones.** 32 Ω with a 100 Ω bass resonance, on 50 Ω: 100/150 is −3.5 dB and 32/82 is −8.2, a
  **4.7 dB** bass lift. From 1 Ω it's 0.2.

```python
import numpy as np

fs, qts, vas, re, bl, cms = 30.0, 0.35, 80.0, 5.6, 13.09, 4.605e-4

def travel(f, liters, tuning=None, volts=20.0, q=qts):
    """Peak cone travel in mm. Sealed if tuning is None."""
    s, a = 1j * f, vas / liters
    box = a if tuning is None else a * (s / tuning) ** 2 / ((s / tuning) ** 2 + 1 + s / tuning / 50)
    rest = 1000 * bl * volts * 2 ** 0.5 * cms / re
    return rest * abs(1 / ((s / fs) ** 2 + s / fs / q + 1 + box))

def sound(f, liters, q=qts):  # sealed, dB against far above resonance
    return 20 * np.log10(travel(f, liters, q=q) * f ** 2 / (travel(5000, liters, q=q) * 5000 ** 2))

assert abs(sound(60.6, 26.0) + 3.01) < 0.05                       # Qtc 0.707: -3 dB at fc
assert abs(10 ** (sound(60.6, 26.0, q=0.379) / 20) - 0.765) < 0.002
ported = [travel(f, 45, 40) for f in (25, 40, 50)]
assert np.allclose(ported, [12.0, 0.3, 5.2], atol=0.1)            # mm at 20 V
highpass = 1 / (1 + (35 / 25) ** 8) ** 0.5
assert abs(ported[0] * highpass - 3.0) < 0.05
```

At 20 V, "50 W into 8 Ω", that ported box moves **12 mm** at 25 Hz and 5 at 50. A 35 Hz high-pass
cuts the 12 to **3**.

### Second checks

- DC resistance: a nominal 8 Ω driver reads 5 to 7.
- Sweep impedance. A sealed box shows one peak, a ported box two. The dip between them is the
  tuning.

## Mistakes

- **"A small amplifier is safe."** Driven into clipping, it can put out up to twice its rated power,
  with more of it reaching the tweeter.
- **Joining an amplifier's two minus terminals** to feed a three-wire plug.
- **Reading 80 Hz off a gated plot.** The gate can't see it.
- **Matching microphone impedance.** Load it with at least five times its own.
- **A larger port for less noise, same length.** Tuning rises. Lengthen it.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Earth | Lifted, taped or cheated | `BLOCKER` | Take it out of use, then rule 18 |
| Overhead speakers | No rated hardware or safety line | `BLOCKER` | Qualified rigger |
| Outputs | A minus joined to anything | `BLOCKER` | Rule 14 |
| Load | A tube amplifier with no load, or a bridged one over the driver's rating | `BLOCKER` | Rule 12 |
| 70 V line | Not metered, no high-pass | `GAP` | Rule 16 |
| Ported box | No high-pass | `GAP` | Rule 4 |
| Response plot | No gate length | `GAP` | Rule 25 |
| Self noise | No weighting | `DRIFT` | Rule 22 |

## Why

**Isolate the signal, never the earth.** Lifting the earth works at once, which is why people do it.
It removes what trips the breaker when a live wire touches the case. A transformer costs little and
stops the hum. There's never a reason to choose differently.

**Protect a ported box below tuning.** Many trust the woofer's watts. Those are thermal, and travel
kills first. The filter costs little you'd hear. A sealed box can go without one if its travel is
enough.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lou-earth` | Never lift it | [Whitlock, grounding tutorial](https://audioxpress.com/assets/upload/files/grounding_tutorial.pdf) | "NEVER, EVER defeat safety grounding to solve a noise problem!" | 2026-12-29 | 2028-12-29 |
| `lou-balance` | What balance is | [Whitlock, grounding tutorial](https://audioxpress.com/assets/upload/files/grounding_tutorial.pdf) | "Only the common-mode impedance balance of the driver, line, and receiver play a role in noise or interference rejection." | 2026-12-29 | 2028-12-29 |
| `lou-shield` | Both ends | [Rane Note 110](https://www.ranecommercial.com/legacy/note110.html) | "balanced lines and tie the cable shield to the metal chassis (right where it enters the chassis) at both ends of the cable" | 2026-12-29 | 2028-12-29 |
| `lou-hot` | Both outputs live | [ICEpower 300AS1 data sheet](https://shop.icepoweraudio.com/wp-content/uploads/2023/02/ICEpower300AS1_Datasheet_2_3.pdf) | "The balanced speaker outputs are both “hot” with a common-mode DC level equal to VD/2 (27.25V)" | 2026-12-29 | 2028-12-29 |
| `lou-seventy` | Amplifier for a 70 V line | [Rane Note 136](https://www.ranecommercial.com/legacy/note136.html) | "Use 1.5 times the value found by summing all of the loudspeaker powers" | 2026-12-29 | 2028-12-29 |
| `lou-saturate` | Saturated transformers | [Elliott Sound Products](https://www.sound-au.com/articles/line-amps.html) | "It is incredibly easy to destroy an amplifier if it's allowed to push a transformer into saturation." | 2026-12-29 | 2028-12-29 |
| `lou-invert` | Which sums need a flip | [Rane Note 160](https://www.ranecommercial.com/legacy/note160.html) | "LR-2 and LR-6 need inverting, while LR-4 and LR-8 do not." | 2026-12-29 | 2028-12-29 |
| `lou-step` | Bass goes all round a small box | [Linkwitz, diffraction](https://www.linkwitzlab.com/diffraction.htm) | "Below 1000 Hz the baffle has decreasingly less effect. The source becomes omni-directional." | 2026-12-29 | 2028-12-29 |
| `lou-winding` | One woofer's coil and gap | [B&C 12NDL76](https://www.bcspeakers.com/en/products/lf-driver/12-0/8/12ndl76) | "Winding Depth 19 mm (0.75 in) Magnetic Gap Depth 10 mm (0.4 in)" | 2026-12-29 | 2027-12-29 |
| `lou-xmax` | Its Xmax | [B&C 12NDL76](https://www.bcspeakers.com/en/products/lf-driver/12-0/8/12ndl76) | "Xmax 7 mm Xvar 6.5 mm" | 2026-12-29 | 2027-12-29 |
| `lou-ccir` | Two noise figures | [Neumann TLM 103](https://www.neumann.com/en-us/products/microphones/tlm-103/) | "Equivalent noise level, CCIR¹⁾ 17.5 dB Equivalent noise level, A-weighted¹⁾ 7 dB-A" | 2026-12-29 | 2028-12-29 |
| `lou-prox` | Flat at what distance | [DPA, proximity effect](https://www.dpamicrophones.com/mic-university/background-knowledge/proximity-effect-in-microphones-explained/) | "the distance at which the frequency response is neutral/flat should be stated" | 2026-12-29 | 2028-12-29 |
| `lou-head` | A headphone output | [Focusrite Scarlett 2i2](https://us.focusrite.com/products/scarlett-2i2) | "Maximum Output Power 32mW into 33Ω 22mW into 300Ω Impedance 50Ω" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Makers' pages and data sheets, Rane, Elliott, Linkwitz, Whitlock | The facts above | Copyrighted, short quotes |

AES48 itself, IEC 60268 and Klippel's paper on Xmax couldn't be read. AES48 is quoted through Rane.
No driver, amplifier or microphone was measured. Rules of thumb with no fact are judgment. No
licensed or academic expert in audio has reviewed this.
