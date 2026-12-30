# Controls and signals

Read this for a loop that hunts, overshoots or crawls, tuning a PID, sample and scan times, filters,
vibration spectra, and electrical noise on a signal or network.

`plc-and-machine-networks` takes the controller's program, `dynamics-and-vibration` what a machine's
vibration means, and `circuits-and-motors` drives and power. The rules assume you know what a
transfer function is. They're about what breaks between the theory and the machine.

## Rules

### Before changing a tune

1. **Fix the hardware first.** A sticking valve with integral action cycles at any gain. A loose
   coupling or a slow sensor can't be tuned away.
2. **Find the controller's form, units and action before typing a number.** The same three numbers
   mean different controllers: series or ideal; gain or proportional band; integral in seconds,
   minutes or repeats per minute; time constants or separate gains. The maker's manual for that
   block says which. Series and ideal differ by the factor f = 1 + τD/τI.
3. **Write down the old numbers,** and test the direction in manual. A wrong sign runs away.
4. **Mind what moves.** Tuning steps a real machine: keep people clear, set limits, have a hand on
   the stop.

### Tuning

5. **Start smooth.** For a process with gain k (in the controller's own scaling, usually percent per
   percent), lag τ and delay θ: Kc = τ/(k(τc + θ)) and τI = the smaller of τ and 4(τc + θ), with τc
   = θ (fact `csg-tauc`). It's gentler than Ziegler-Nichols.
6. **Count the sampling in the delay.** Add half the sample time (fact `csg-sample`), and a whole
   one more if the output waits for the next scan.
7. **Leave derivative out** unless the process has two real lags (fact `csg-derivative`). If used,
   act on the measurement, not the error (fact `csg-kick`), and filter it.
8. **Integral winds up whenever the output can't follow** (fact `csg-windup`): a valve wide open, a
   drive at its current limit, a loop in manual. The controller has to know the real limit.
9. **Judge by the closest approach to −1, not only by margins.** Phase margin 30 to 60°, gain margin
   2 to 5 (fact `csg-margins`) and stability margin of at least 0.5. One textbook loop has 70° of
   phase margin and a stability margin of 0.27 (fact `csg-hidden`): it rings.
10. **Tune at the worst operating point,** then check the others. Valve gain and cylinder stiffness
    change with position.

### Sampling and spectra

11. **Filter before sampling.** A frequency over half the sampling rate folds down into the data
    (fact `csg-nyquist`), and no software afterward can tell.
12. **Resolution is one over the record length.** Sampling faster doesn't separate two close tones.
    A longer record does.
13. **A peak's height needs its window corrected.** A tone between two bins reads up to 15% low with
    the usual Hann window (fact `csg-hann`). Use a flat-top window for height, Hann for frequency.
14. **Spectrum for tones, density for noise.** They have different units, and a tone's density grows
    with the record. Say which, and whether the amplitude is peak, peak to peak or RMS.
15. **Never judge a live filter with one that runs both ways.** `filtfilt` uses future samples and
    doubles the order (fact `csg-filtfilt`).

### Noise and grounds

16. **Frequency decides how to ground a shield.** One end suits slow signals, under about 1 MHz,
    against electric-field pickup: thermocouples, 60 Hz hum (fact `csg-oneend`). It does little
    against a magnetic field: twist the pair and move it away. Drive and starter noise needs both
    ends, clamped all round, with the cabinets bonded first. Follow the maker of the equipment.
    At a drive, lock out, wait the time on its label and have the DC bus tested before touching it
    (fact `tf-wait`).
    Balanced audio lines are an exception: `loudspeakers-and-microphones` in `audio-and-acoustics`.
17. **Length and shape beat thickness.** At radio frequency a ground wire is an inductor. Shorten
    it, or use a wide braid. An ohmmeter says nothing about it.
18. **On a plasma table,** each cabinet has its own ground cable to one point on the table (fact
    `csg-star`), and torch leads stay 6 inches from other cables (fact `csg-separate`).

### Worked examples

Each was solved two ways. The numbers are made up.

- **A loop with lag 30 s and delay 3 s,** tuned by rule 5 without counting the scan, has a gain
  margin of 3.1. The controller runs every 1.5 s and writes one scan late, so the real margin is
  **about 1.7**. Retune with the delay as 5.25 s.
- **A 14.90 Hz vibration of 5.000 g,** 2,048 points at 1,000 Hz: the tallest Hann bin says 15.14 Hz
  and 4.29 g. Interpolating between two bins gives **14.90 Hz and 5.000 g**.
- **A 6 m ground wire** carrying a 2 A burst at 1.5 MHz has **168 V** along it. Its resistance alone
  predicts 10 mV.

A spectrum that gives a tone's true height, to adapt:

```python
import numpy as np
from scipy import signal

fs, n = 1000.0, 4096
t = np.arange(n) / fs
x = 2.0 + 5.0 * np.sin(2 * np.pi * 14.9 * t)
# scaling="spectrum" for a tone; "density" for noise
f, p = signal.welch(x, fs, window="flattop", nperseg=n, scaling="spectrum")
peak = np.sqrt(2 * p.max())  # mean square to peak
assert abs(peak - 5.0) < 0.05
```

### Second checks

- Fastest useful loop: about 1/θ radians per second. A tune that promises more is wrong.
- Delay margin in seconds is phase margin in radians over crossover in radians per second. Compare
  it with the scan.
- Put a sine of known size through the same code before trusting it.
- Change the sampling rate. A real peak stays put, an alias moves.
- The density summed over frequency equals the signal's mean square.

## Mistakes

- **Radians per second read as hertz.** A factor of 6.28.
- **Decibels:** 20 log for amplitude, 10 log for power.
- **A program's margin taken on trust.** One prints a gain margin of 266 for a loop that never
  crosses −180°. Plot it.
- **A delay approximated by its first-order form** in a fast loop. Use a higher order, or simulate
  the delay.
- **Tuning on a filtered trend.** The filter's lag is part of the loop.
- **A model fitted from closed-loop data** with no deliberate step. The noise goes round the loop
  and biases it.
- **Zero padding "for resolution".** It draws a smoother curve through the same information.
- **A ground rod to cure noise.** The rod is for lightning and for holding the system near earth. It
  won't trip a breaker on a fault: the ground wire back to the source does. A plasma table is the
  exception where its maker asks for a rod (`machine-upkeep`).

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Tuning record | No old numbers, form or units written down | `BLOCKER` | Rules 2 and 3 |
| Delay | Scan time left out of the design | `GAP` | Rule 6 |
| Windup | No limit handling on a loop that saturates | `GAP` | Rule 8 |
| Aliasing | Samples taken with no filter ahead of them | `BLOCKER` | Rule 11 |
| Spectrum | A height with no window, scaling or RMS stated | `GAP` | Rules 13 and 14 |
| Shields | One rule used for every cable | `DRIFT` | Rule 16 |

## Why

### Form and units first

- **The advice:** read the controller's manual before copying a tune.
- **The reason:** nothing else in tuning can be wrong by 60 times and still be accepted by the
  keypad.
- **What others do, and why:** they nudge from what's there. That works, slowly, and it's safe.
- **What it costs:** ten minutes.
- **When to choose differently:** never, for numbers from another make of controller.

### Count the scan

- **The advice:** treat the controller's own timing as delay.
- **The reason:** delay is what limits a loop, and this part is invisible on the drawing.
- **What others do, and why:** they scan so fast that it doesn't matter. That's best where it's
  possible.
- **What it costs:** one more term.
- **When to choose differently:** when the scan is under a tenth of the process delay.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `csg-tauc` | A smooth start | [Skogestad and Grimholt, SIMC, 2012](https://skoge.folk.ntnu.no/vgprosessregulering/papers-pensum/PIDbook-chapter5.pdf) | "good robustness, then the recommendation is to choose τc equal to the effective" | 2026-12-29 | 2028-12-29 |
| `csg-sample` | Half the sample time | [SIMC, 2012](https://skoge.folk.ntnu.no/vgprosessregulering/papers-pensum/PIDbook-chapter5.pdf) | "where h is the sampling period (for cases with digital implementation)" | 2026-12-29 | 2028-12-29 |
| `csg-derivative` | When derivative helps | [SIMC, 2012](https://skoge.folk.ntnu.no/vgprosessregulering/papers-pensum/PIDbook-chapter5.pdf) | "PID-control (with derivative action) is primarily recommended for processes" | 2026-12-29 | 2028-12-29 |
| `csg-kick` | Not on the setpoint | [SIMC, 2012](https://skoge.folk.ntnu.no/vgprosessregulering/papers-pensum/PIDbook-chapter5.pdf) | "in order to avoid “derivative kick,” do not differentiate" | 2026-12-29 | 2028-12-29 |
| `csg-windup` | Any integral action | [Åström and Murray, *Feedback Systems*, 2020](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf) | "Windup can occur in any controller with integral action" | 2026-12-29 | 2028-12-29 |
| `csg-margins` | The usual targets | [*Feedback Systems*](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf) | "gain margin gm = 2–5, and stability margin sm = 0.5–0.8" | 2026-12-29 | 2028-12-29 |
| `csg-hidden` | Good margins, poor loop | [*Feedback Systems*](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf) | "sm = 0.27, which is very low" | 2026-12-29 | 2028-12-29 |
| `csg-nyquist` | Half the sampling rate | [*Feedback Systems*](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf) | "signal has little frequency content above fs /2 (the Nyquist frequency)" | 2026-12-29 | 2028-12-29 |
| `csg-hann` | Worst reading between bins | [Heinzel and others, 2002](https://pure.mpg.de/rest/items/item_152164/component/file_152163/content) | "For the Hanning window we find emax = −1.42 dB" | 2026-12-29 | 2028-12-29 |
| `csg-filtfilt` | Double the order | [SciPy, `filtfilt`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.filtfilt.html) | "twice that of the original" | 2026-12-29 | 2027-12-29 |
| `csg-oneend` | One end, slow signals | [Analog Devices, MT-095, 2009](https://www.analog.com/media/en/training-seminars/tutorials/MT-095.pdf) | "grounding the shield at one end is acceptable" | 2026-12-29 | 2028-12-29 |
| `csg-star` | One point on the table | [Hypertherm, XPR170 grounding](https://xnet.hypertherm.com/docs/en/XPR170_IM/iap1699399529180.html) | "have a separate ground cable to the common (star) ground on the table" | 2026-12-29 | 2027-12-29 |
| `csg-separate` | Torch leads apart | [Hypertherm, XPR170 grounding](https://xnet.hypertherm.com/docs/en/XPR170_IM/iap1699399529180.html) | "are separated by at least 150 mm (6 inches)" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Åström and Murray, *Feedback Systems*](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf), 2nd ed., free to read | Margins, windup, sampling | Copyrighted, short quotes |
| [Skogestad and Grimholt](https://skoge.folk.ntnu.no/vgprosessregulering/papers-pensum/PIDbook-chapter5.pdf) | Tuning | Authors' copy, short quotes |
| [Heinzel and others](https://pure.mpg.de/rest/items/item_152164/component/file_152163/content) | Windows and scaling | Authors' copy, short quotes |
| Analog Devices and Hypertherm, in the table | Shields and grounds | Copyrighted, short quotes |

Makers' own PID pages refused automated reading, so rule 2 is general knowledge: trust the manual.
In the tuning chapter, one conversion example prints a gain of 1.69 where its own formula gives
2.08. The 2 A burst is invented, and a real one depends on the return path.
