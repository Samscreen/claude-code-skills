# Dynamics and vibration

Read this for things that move: linkages, cams and gears, inertia and energy, a machine that shakes,
vibrating screens and feeders, springs and mounts, balancing a fan, and measuring vibration.

`controls-and-signals` takes the spectrum's arithmetic, `statics-and-strength` whether the frame
cracks, and `differential-equations` the solving. The rules assume you can already write an equation
of motion.

## Rules

### Say what you mean

1. **State stroke or amplitude, g or m/s², peak or RMS, every time.** Half the mistakes in this
   subject are factors of 2, √2 or 2π. Screen makers quote full stroke, and formulas take half.
2. **Fix the frame and the point before the first equation.** The 2Ω × v term takes velocity
   relative to the rotating frame (fact `dyv-coriolis`).
3. **Work out the frequency ratio first,** running speed over natural frequency. Every choice about
   mounts hangs on it.

### Mounts and resonance

4. **Under a ratio of 1.41 a mount makes things worse.** Isolation starts there whatever the
   damping, and beyond it more damping hurts (fact `dyv-damping`). Aim for 3 or more. Some damping
   is still needed for starts and stops.
5. **Static sag gives the natural frequency:** in hertz, 15.8 over the square root of the sag in
   millimeters. 25 mm is 3.2 Hz, 10 mm is 5.0. Not for rubber or air springs, which are stiffer
   moving than still.
6. **The floor is part of the system.** The chart in the book assumes it's rigid. On a platform with
   a mode near running speed, the force into the building can be nine times what the chart says (see
   the example).
7. **A machine running above resonance crosses it at every start and stop.** The peak can be ten to
   a hundred times the running motion (fact `dyv-coast`). It sets spring travel, clearance to
   chutes, and often the frame's life. Never stand by or reach into a screen as it coasts down.

### Vibrating screens and feeders

8. **G from full stroke S in inches: S × N² / 70,418,** N in rpm. In millimeters, divide by
   1,788,617.
9. **Throw depends on the motion square to the deck.** Coefficient = amplitude × ω² × sin(angle to
   the deck) / (g × cos(deck slope)). Under 1 the material never leaves the deck (fact `dyv-throw`).
   At about 3.3 a particle flies for a whole turn (fact `dyv-double`), so beyond it, it misses
   strokes.
10. **Force and G rise with speed squared.** Stroke hardly changes above resonance. Before a faster
    drive setting, read the maker's limits for speed, G and exciter bearing life, then check the
    frame modes. From 900 to 1,000 rpm G rises 23%.
11. **Measure loaded as well as empty,** at all four corners. Uneven strokes show a broken spring,
    feed off to one side or a cracked cross-member before an average does.
12. **900 rpm is 1.3 million cycles a day.** Design welds to a threshold, not to a number of cycles.

### Balancing

13. **Lock it out for every weight change.** A loose trial weight is a bullet: fix it as the maker
    says, and keep people out of its plane.
14. **Measure size and phase, add a trial weight, measure again.** Same speed each time. A falling
    reading doesn't mean the weight is in the right place.
15. **One plane suits a thin rotor.** A long one needs two. Fix looseness, dirt and a bent shaft
    first.
16. **Keep the trial weight small, and mark which way angles run.** Common practice holds its force
    to about a tenth of the rotor weight on that bearing. An instrument's phase often runs opposite
    to the angle painted on the rotor: in the example below, going the wrong way takes 7.2 mm/s up
    to 9.7. Turn the trial weight a known way first and see which way the reading goes. Count the
    starts too, since each one heats the motor.

### Measuring

17. **The mounting sets what you can see:** about 500 Hz by hand, 2,000 on a magnet, over 6,000 on a
    stud (fact `dyv-mount`).
18. **A false peak looks real.** High frequencies fold down when there's no filter before the
    converter (fact `dyv-alias`). Repeat at another sampling rate: a true peak stays.
19. **Compare against the machine's own past,** then against the severity standard for its class.
    That standard is sold.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A screen** with 10 mm stroke at 45° and 900 rpm on springs that sag 30 mm: **4.53 G**, throw
  coefficient **3.20**. Coasting down, it peaks at about **36 mm** amplitude, seven times its
  running value. The steady resonance formula says 80.
- **A 2,000 kg screen on a flexible platform.** The rigid-floor chart gives 3.2 kN into the
  building. With the platform's own mode at 14.4 Hz against a 15 Hz drive, it's **29.4 kN**. Softer
  springs only bring it to 12.5.
- **A fan** at 7.2 mm/s, 63°. With 20 g at 0° it reads 5.1 mm/s at 128°. "It fell, so add more
  there" ends at 18.8 mm/s. The answer is **21.1 g at 42.5°**.

One-plane balance, to adapt (angles in the direction the phase is measured, trial weight removed
after):

```python
import cmath
import math


def reading(size, degrees):
    return cmath.rect(size, math.radians(degrees))


before, trial = reading(7.2, 63), reading(20, 0)
effect = (reading(5.1, 128) - before) / trial  # what one gram does
weight = -before / effect
grams, angle = abs(weight), math.degrees(cmath.phase(weight))
assert abs(grams - 21.05) < 0.01 and abs(angle - 42.5) < 0.1
```

### Second checks

- Far above resonance, moving mass × amplitude is close to unbalance mass × its radius.
- List all six modes of the body on its springs and every frame mode, with running speed ±20%
  marked.
- For a mechanism, compare energy at two positions with the integrated acceleration.

## Mistakes

- **The deck angle measured from the floor.** It's from the deck.
- **Inertia through a gear without squaring the ratio.** So does a rolling part with no spin energy.
- **Energy conserved through an impact.** Momentum is; energy isn't.
- **A linkage solver that jumps** to the other solution near a dead point. Track the sign at each
  step.
- **A cam judged by its lift curve.** A step in acceleration shakes the follower.
- **Acceleration turned into velocity by dividing by 2πf** for a broad signal. That's for one
  frequency.
- **`eigh(K, M)` read as frequency.** It returns ω squared.
- **More damping to improve isolation.** The reverse, above 1.41.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Units of motion | A number with no stroke, peak or RMS stated | `BLOCKER` | Rule 1 |
| Start and stop | Clearance and springs set from running motion | `BLOCKER` | Rule 7 |
| Floor | A mount chosen from a chart, on steelwork | `GAP` | Rule 6 |
| Balancing | No lockout or no phase reading | `BLOCKER` | Rules 13 and 14 |
| Data | No mounting, sampling rate or filter recorded | `GAP` | Rules 17 and 18 |

## Why

### Treat the floor as moving

- **The advice:** add the platform as a second mass, or tap it and measure.
- **The reason:** steelwork often has a mode right where machines run.
- **What others do, and why:** the one-mass chart is quick, and right on a thick slab on the ground.
- **What it costs:** one more mass in the sum.
- **When to choose differently:** a concrete floor on soil.

### Phase, not only size

- **The advice:** balance with a phase reading.
- **The reason:** size alone can't say which side the heavy spot is on.
- **What others do, and why:** the four-run method needs only size. It works, with more starts.
- **What it costs:** a tachometer and a reflective mark.
- **When to choose differently:** no phase tool at hand: use four runs, not guesses.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dyv-coriolis` | Relative velocity | [MIT 16.07, lecture 8](https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/1b1825352e94d42461eb576b540b2f23_MIT16_07F09_Lec08.pdf) | "is called Coriolis’ acceleration" | 2026-12-29 | 2028-12-29 |
| `dyv-damping` | Damping hurts isolation | [Purdue, vibration isolation](https://www.purdue.edu/freeform/ervibrations/chapter-v-animations/vibration-isolation) | "Increasing the damping in this frequency range actually increases the system displacement." | 2026-12-29 | 2028-12-29 |
| `dyv-coast` | The stopping peak | [Michalczyk and Cieplok, 2016](https://journals.pan.pl//Content/105529/PDF/10267-Volume61_Issue3-07_paper.pdf) | "Resonance amplitudes, exceeding often steady states amplitudes by one to two orders, can cause failures of elastic support systems" | 2026-12-29 | 2028-12-29 |
| `dyv-throw` | Leaving the deck | [PLOS ONE screening study, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586613/) | "the material is thrown up with a throwing motion, and when it is less than 1, the material cannot be thrown up" | 2026-12-29 | 2028-12-29 |
| `dyv-double` | A whole period in the air | [Screen feed study, 2017](https://journals.pan.pl//Content/105560/PDF/10267-Volume62_Issue1-11_paper.pdf) | "single-stroke motion for the coefficient of throw values lower than 3.3 and double-stroke motion for its higher values" | 2026-12-29 | 2028-12-29 |
| `dyv-mount` | Stud is best (the frequencies are in its Table 1) | [NI, measuring vibration](https://www.ni.com/en/shop/data-acquisition/sensor-fundamentals/measuring-vibration-with-accelerometers.html) | "Stud mounting is by far the best mounting technique" | 2026-12-29 | 2028-12-29 |
| `dyv-alias` | False low frequencies | [Siemens, anti-aliasing filters](https://community.sw.siemens.com/articles/en_US/Knowledge/data-acquisition-anti-aliasing-filters) | "Aliasing causes high frequency data to appear at a lower frequency than it actually is" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Journal papers, in the table | Screens | Short quotes; the PLOS ONE paper is CC BY |
| University notes, in the table | Frames and mounts | Short quotes; MIT's are CC BY-NC-SA |
| NI and Siemens, in the table | Measuring | Copyrighted, short quotes |
| [Texas A&M, one-plane balancing](https://rotorlab.tamu.edu/me459/NOTES%207%20Rig%20Rotor%20imbalance%20response.pdf) | The balancing steps | Link only |

No maker's screen manual with limits on G, springs or frame stress was free to quote, and the
vibration severity standards weren't read. Cam and linkage notes, the balancing safety rule and the
target ratio of 3 are from memory or own judgment.
