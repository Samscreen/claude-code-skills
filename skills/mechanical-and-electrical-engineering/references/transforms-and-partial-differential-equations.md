# Transforms and partial differential equations

Read this for Laplace and Fourier transforms and for things that change in place and time: a plate
cooling through, a panel's natural frequencies, a tank that empties, a sensor that lags, an answer
that rings near a jump. By hand, with a number to check each.

It builds on `calculus-and-linear-algebra`, and on `algebra-geometry-and-trigonometry` for sines and
complex numbers. Next door, `differential-equations` picks solvers and step sizes, `heat-transfer`
finds the film coefficient, `dynamics-and-vibration` treats the shaking, `controls-and-signals`
tunes the loop, and `applied-mathematics` samples real signals.

## Rules

### What to measure first

| Job | Measure or ask first | If you guess instead |
|---|---|---|
| How long to cool through? | Thickness, **how many faces lose heat**, air or water speed, the alloy. Above about 300 °C in still air, radiation carries most of the heat | One face or two: 2 times in still air, 4 in a hard quench |
| Will the panel hum? | Thickness by gauge, **how the edges are held**, what's bolted on, the forcing frequency | Welded edges raise it 1.8 to 2.3 times |
| How long to empty? | Shape, depth to the *end* of the pipe, the smallest hole | You're out by 2 times or more |
| Is the sensor hiding a swing? | Its response time: to 63% or 90%? In water or air? | The correction doubles or halves |
| Why does it ring? | A cut-off series, or a filter? | You chase a fault that isn't there |

### The basics

1. **Separable:** put each variable on its own side and integrate. **First-order linear,** y′ + ay =
   f: multiply by e^(at), or e^(∫a dt) if a varies. A first-order lag is τy′ + y = input. After a
   step it has gone 63% of the way at τ, 90% at 2.3τ, 95% at 3τ, 99% at 4.6τ.
2. **The Laplace transform** turns derivatives in time into algebra and carries the starting values:
   y′ becomes sY − y(0), and y″ becomes s²Y − s·y(0) − y′(0). Solve, split into simple fractions,
   look each up: a step is 1/s, e^(−at) is 1/(s + a), sin ωt is ω/(s² + ω²), cos ωt is s/(s² + ω²).
   Multiplying by e^(−at) moves s to s + a. A delay of T multiplies by e^(−sT). So y′ + 4y = 3 from
   rest gives y = 0.75(1 − e^(−4t)), as separating does.
3. **Check both ends without inverting.** Start: s·Y as s → ∞ (fact `tpd-start`). End: s·Y as s → 0,
   **only if it settles** (fact `tpd-end`): every root of the bottom of s·Y needs a negative real
   part. y″ + 4y = 1 from rest "ends at 0.25" by that rule, but it's (1 − cos 2t)/4 and swings
   forever. A loop past its gain limit fools it too.
4. **Convolution:** hit a linear system once, record the reply, and you can add up its reply to any
   input. Multiplying transforms does that sum (fact `tpd-conv`). It fails if properties drift or a
   valve hits its stop.
5. **Fourier series** builds a repeating shape from sines and cosines, the **Fourier transform** one
   that never repeats. By Parseval's theorem the energy is the same in time or in frequency, which
   catches a wrong scale factor.

### Three equations, three behaviors

Here u_t is the rate in time and u_xx the curving in space. Books call the three parabolic,
hyperbolic and elliptic.

| Equation | Says | Behaves like | A quick check |
|---|---|---|---|
| Heat: u_t = α·u_xx | Temperature chases the average of its neighbors | Corners smooth at once; time goes as length² | Heat in = heat stored + heat out |
| Wave: u_tt = c²·u_xx | Pull follows the curve | Two shapes travel apart at c, corners kept | First echo at 2L/c |
| Laplace: u_xx + u_yy = 0 | Steady, no time | Each point is the average of a circle around it (fact `tpd-mean`) | No hot spot inside unless heat's made there; flow in = flow out |

A square with one side at 1 and three at 0 is 0.25 at its center: turn it four ways, add, get 1.

### Which tool fits which boundary

6. **Separation of variables** tries (function of x) × (function of time). The edges allow only
   certain shapes, each with its own rate. They don't overlap (Sturm-Liouville theory), so each
   one's share of the start f is one integral: (2/L)·∫f(x)·sin(nπx/L)dx, and for the cosine row's
   constant the plain average. A bar at 100 with ends held at 0 has shares 400/(nπ), n odd, and its
   middle is soon 127·e^(−π²αt/L²).

| Region and edges | Shapes or transform | Watch for |
|---|---|---|
| 0 to L, value held at 0 at both ends | sin(nπx/L) | |
| Both ends sealed (slope 0) | cos(nπx/L), n from 0 | The constant is the average, and it stays |
| One held, one sealed | sin((n − ½)πx/L), x from the held end | Slowest rate is a quarter of the first row's |
| Edge loses heat to air | cos(zx/L), roots of z·tan z = hL/k | x and L from the middle, or from a sealed back |
| Edges held at other values, or a steady flux | Take out the steady or steadily climbing part, then use a row above | It may have no steady part: job 2 |
| Known start, time runs on | Laplace in time | Must settle for the end value |
| Endless both ways | Fourier in x | |
| Half endless, value given | Sine transform, or erfc(x/(2√(αt))) if held steady | Good until 1% reaches the far side, x = 3.64√(αt) (fact `tpd-reach`) |
| Half endless, slope given | Cosine transform | |
| Rectangle, steady, one side hot | sin(nπx/a)·sinh(nπy/a), fitted to the hot side | One hot side at a time, then add |
| Solid disk, rod or drum, changing in time | Bessel J; J₀ is first zero at 2.405 | Weight by r; drop Y, infinite at the center |
| Pipe wall or ring, changing in time | Bessel J and Y together | Keep both |
| Disk or pipe, steady, even along its length | rⁿcos nθ, rⁿsin nθ; with a hole, ln r and r⁻ⁿ too | No Bessel functions |
| Ball, cooled evenly | sin(nπr/R)/r, face held at 0 | |
| Ball, steady, uneven pole to pole | rⁿ × Legendre polynomials of cos θ | |
| Odd shape, or properties change with heat | `finite-elements` | Test it on a row above |

7. **Green's function:** the reply to one unit push at one point, with the edges built in. Add up
   the pushes. For a string or a steady wall it's two straight lines meeting at the load.
8. **Bessel functions turn up when something changes in time, or along the axis, in a round shape**
   (fact `tpd-bessel`). A held drum rings at 2.405c/(2πa), and its overtones aren't whole multiples.

### Six jobs, worked

Each solved two ways, on made-up numbers. **Anything that could burst, fall, crack in the quench or
shake loose needs a licensed engineer's signature, not this page.**

- **1. A 100 mm steel plate at 850 °C, air-mist on both faces (h = 500 W/m²K) at 30 °C. When is the
  center 300?** k = 40, α = 8 × 10⁻⁶ m²/s. Half-thickness L = 0.05, so hL/k = 0.625. Over 0.1, one
  temperature won't do. First root z = 0.717, front factor 1.084. So 1.084·e^(−z²·αt/L²) = 270/820
  gives **724 s, 12 minutes**. Finite differences agree; one temperature says 555. **Cooled on one
  face it takes 1,789 s:** L is then the full 0.1. *Check:* the face is at 234 °C when the center is
  300, so a surface reading flatters. h is good to a quarter at best, and k and α are averages:
  steel gives off heat near 700. **In still air, put radiation inside h** (`heat-transfer`): a 4 in.
  plate cooling both sides from 850 °C to 600 °F at the center takes 105 minutes with it, 449 by an
  air film of 10 alone.
- **2. A 60 mm slab, back insulated, a steady 4 kW/m² on the front. What do the faces settle at?**
  If no heat leaves, they don't: it climbs q/(ρcL) = 1.08 °C a minute without end (k = 45, ρc = 3.7
  × 10⁶). **A hot face open to the room stops where it loses 4 kW/m²:** 210 to 240 °C if dark, near
  280 or more if shiny, both faces alike and hot enough to burn badly. While it climbs, the
  difference settles after about L²/α = 5 minutes: **qL/(2k) = 2.7 °C**, front hotter, the front 1.8
  above average and the back 0.9 below. Not qL/k: that's for heat passing right through. Fit a
  cutout.
- **3. A 0.9 × 0.6 m panel of 3 mm steel by a machine shaking at 45 Hz.** Hinged edges: f =
  (π/2)·√(D/m)·(1/a² + 1/b²), with D = Et³/(12(1 − ν²)) = 507 N·m and m = 23.6 kg/m², gives **29
  Hz**, then 56. Only this case is that easy (fact `tpd-hinged`). Welded all round it's about
  **55**. Real edges fall between, so 45 isn't safe. *Test:* tap it, stopped and locked out, with an
  accelerometer on it; a phone hears this low poorly. Add a stiffener: a stiffer frame alone moves
  it toward 55.
- **4. A 1.2 m round tank standing up, 1.5 m deep, 25 mm hole.** Flow goes as √depth, so √h falls in
  a straight line: t = (A/(C·a))·√(2h/g). With C = 0.6, **35 minutes**. The starting flow kept up
  says 17.7, always half. The last tenth of the depth takes a third of the time. A pipe down from
  the floor adds its drop to h, all the way, and its friction. *Check:* full to half should be 29%
  of the total. **Straight sides only:** if the first half takes 10 minutes, the rest takes 24 here,
  18 in a round tank on its side, 2 in a cone. Never enter to look. Vent it: a sealed tank can
  buckle.
- **5. A sensor shows ± 2.0 °C over a 60 s period, "response time 30 s".** A lag passes 1/√(1 +
  (2πτ/P)²) of a swing (fact `tpd-swing`). If 30 s is to 63%, the truth is ± 6.6. If it's to 90% and
  one lag, τ = 13 s and it's ± 3.4. A figure needs its percent (fact `tpd-percent`) and its fluid:
  air is many times slower than water. *Test:* chill it dry, in a sealed bag in ice water, then put
  it in the duct at full flow and time the 63%. On a steady ramp it runs τ × the rate behind,
  forever.
- **6. A square pulse rebuilt from a series overshoots by 9% of the jump.** More terms make it
  narrower, never shorter, which is the Gibbs phenomenon (fact `tpd-gibbs`). A sharp digital filter
  does the same. Tapering the last terms cuts it to about 1%, for a softer edge. Ringing that keeps
  its frequency when you move the cutoff is real.

```python
from math import log, sin, tan

L, k, h, alpha = 0.05, 40.0, 500.0, 8e-6  # half-thickness, both faces cooled
lo, hi = 1e-6, 1.57  # first root of z tan z = hL/k
while hi - lo > 1e-12:
    z = (lo + hi) / 2
    lo, hi = (z, hi) if z * tan(z) < h * L / k else (lo, z)
front = 4 * sin(z) / (2 * z + sin(2 * z))
t_series = L**2 / (alpha * z**2) * log(front * (850 - 30) / (300 - 30))

n = 50  # the same plate in 50 slices, stepped through time
dx, T, t = L / n, [850.0] * (n + 1), 0.0
dt = 0.4 * dx**2 / alpha  # under 0.5, or it blows up
while T[0] > 300:
    r = alpha * dt / dx**2
    edge = T[n] + 2 * r * (T[n - 1] - T[n] - h * dx / k * (T[n] - 30))
    mid = [T[i] + r * (T[i - 1] - 2 * T[i] + T[i + 1]) for i in range(1, n)]
    T = [T[0] + 2 * r * (T[1] - T[0]), *mid, edge]
    t += dt
assert abs(t_series - 724) < 1 and abs(t - t_series) < 2
```

### When it fails in the field

| What you see | Likely causes | What tells them apart |
|---|---|---|
| Cools far slower than worked out | One face blocked; h guessed high | Thermocouples on both faces: equal means both cool |
| Panel hums at one speed only | Resonance | Locked out: tap it, or bolt on a kilogram, clear, restart, and see the speed drop |
| Hums at every speed | Loose edge, air noise | Locked out: look for a loose edge, tighten, clear, restart |
| Tank slows more than √depth | Clogging, a vortex, no vent | Check the vent is clear; time an inch twice |
| Series answer wrong everywhere | Wrong edge shape; missing constant | Set t = 0: does it rebuild the start? |

**Try these:** Y = (2s + 5)/(s(s + 5))? *(Starts at 2, ends at 1.)* A yearly swing in ground, α = 7
× 10⁻⁷? *(Down to 37% at √(αP/π) = 2.65 m.)*

## Mistakes

- **Half the thickness for one cooled face,** or the whole for two.
- **The end value taken from a loop nobody showed stable.**
- **"Time doubles with thickness."** Near two if the air film is the limit, four if the face is
  held.
- **One term of the series used at the start.** It needs t over 0.2L²/α.
- **Units of frequency mixed:** rad/s is 2π times Hz.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Edges | No statement of how each edge is held or cooled | `BLOCKER` | The boundary table |
| Steady state | Assumed, with no way out for the heat | `BLOCKER` | Job 2 |
| End value | No check that it settles | `BLOCKER` | Rule 3 |
| Response time | Used without its percent and fluid | `GAP` | Job 5 |
| Ringing | Read as real | `DRIFT` | Job 6 |

## Why

### Settle the edges before the formula

- **The advice:** write down what each edge does before you open a table.
- **The reason:** the same steel gives 29 or 55 Hz, and 12 or 30 minutes, on edges alone.
- **What others do, and why:** take the first formula of the right shape. Books put easy edges
  first.
- **What it costs:** a walk.
- **When to choose differently:** both extremes give the same decision.

### Work it by series and by steps

- **The advice:** solve the simple case both ways, then trust the steps on the real shape.
- **The reason:** a series can have the wrong edge, and steps can blow up. They rarely fail alike.
- **What others do, and why:** software alone, since it takes any shape.
- **What it costs:** twenty lines.
- **When to choose differently:** a rough answer with a wide margin.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tpd-start` | Start value's limit | [Swarthmore, Laplace properties](https://lpsa.swarthmore.edu/LaplaceXform/FwdLaplace/LaplaceProps.html) | "This theorem only works if F(s) is a strictly proper fraction" | 2026-12-29 | 2028-12-29 |
| `tpd-end` | End value's limit | [Swarthmore, Laplace properties](https://lpsa.swarthmore.edu/LaplaceXform/FwdLaplace/LaplaceProps.html) | "we can only use the final value if the value exists" | 2026-12-29 | 2028-12-29 |
| `tpd-conv` | Any input from one hit | [Lebl, Notes on Diffy Qs](https://www.jirka.org/diffyqs/diffyqs.pdf), 6.4 | "you also know how to obtain the output" | 2026-12-29 | 2028-12-29 |
| `tpd-mean` | Average of a circle | Same, [4.10](https://www.jirka.org/diffyqs/diffyqs.pdf) | "equal to the average of the values on a circle centered at" | 2026-12-29 | 2028-12-29 |
| `tpd-gibbs` | Overshoot stays | Same, [4.2](https://www.jirka.org/diffyqs/diffyqs.pdf) | "does not seem to be getting any smaller as we take more and more harmonics" | 2026-12-29 | 2028-12-29 |
| `tpd-reach` | How far heat has gone | [Lienhard, A Heat Transfer Textbook](https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf), 5.6 | "for positions in the slab farther from the surface than" | 2026-12-29 | 2028-12-29 |
| `tpd-bessel` | Where round things lead | [NIST DLMF 10.73](https://dlmf.nist.gov/10.73) | "arise naturally in applications having cylindrical symmetry" | 2026-12-29 | 2028-12-29 |
| `tpd-hinged` | The easy plate | [NASA SP-160](https://ntrs.nasa.gov/api/citations/19700009156/downloads/19700009156.pdf), 4.1 | "is the most simple to solve for the rectangular plate" | 2026-12-29 | 2028-12-29 |
| `tpd-percent` | One probe, two response times | [Oak Ridge National Laboratory](https://www.osti.gov/servlets/purl/7221079), 4 | "the time required to achieve 20 and 63.2% of the total response" | 2026-12-30 | 2028-12-29 |
| `tpd-swing` | What a lag passes | [Yilmaz and others, 2008](https://www.osti.gov/servlets/purl/1628567), 2 | "The ratio of amplitude of the response to the amplitude of the stimulus is given by the reciprocal square root of" | 2026-12-30 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Lebl | Series, waves, transforms | CC BY-SA 4.0 or CC BY-NC-SA 4.0 |
| Lienhard | Slabs | Copyright, free to read: short quotes |
| NASA, Oak Ridge; NIST DLMF | Plates, probes; special functions | US government work; NIST's terms |
| Yilmaz and others | Swings | CC BY 3.0 |
| Swarthmore | Start and end values | Copyright: short quotes |

Numbers with no source were computed here. ASME and API codes weren't read. No engineer or
mathematician has reviewed this.
