# Differential equations

Read this to solve something that changes with time or through space: motion, heating, flow, a
deflected beam, a wave. Ordinary and partial, by hand or by code, and a solver that returns the
wrong answer without a complaint.

`applied-mathematics` takes the algebra and calculus around it, `heat-transfer` and
`dynamics-and-vibration` the physics. The rules assume you've taken both courses. They say which
solver, and what makes one lie.

## Rules

1. **Classify it before choosing a method:** starting values or conditions at both ends; stiff or
   not; smooth, or with hits and switches; one answer or several.
2. **Try for a closed form of a simpler case first.** Separate, use an integrating factor, or look
   up the series. It's the best check you'll have.
3. **Never accept one tolerance or one grid.** Tighten, refine, and compare the number you'll use,
   not the picture.

### In time

| Situation | Use | Watch |
|---|---|---|
| Smooth, not stiff | `solve_ivp` with RK45 or DOP853 | Set the tolerances |
| Stiff: fast and slow together | BDF or Radau | Too much damping at loose tolerance |
| Many cycles, little damping | DOP853 at 1e-8, or a matrix solution | Defaults lose or gain energy |
| Hits, valves, stick and slip | Stop at the switch, start again | Rule 5 |
| Linear, constant coefficients | Eigenvalues or a matrix exponential | None of the above errors |

4. **Set the tolerances.** SciPy's default is three digits (fact `dfe-default`). An undamped
   oscillator that should still be at 1.000 after 100 cycles came out at 0.994, 0.956, 0.880 and
   **1.452** by four methods, all marked successful. At `rtol=1e-8, atol=1e-10` all gave 1.0000.
   Give each variable its own `atol` when their sizes differ (fact `dfe-atol`).
5. **Split the run at every known jump.** A solver stepped straight over a 0.01-second hit and
   reported that nothing moved, even at a tight tolerance. It can't measure an error in what it
   never sampled.
6. **An event can be missed** if it crosses twice in one step (fact `dfe-event`). Set `max_step`,
   and a direction, or a ball thrown from the floor lands at time zero.
7. **Read `success` and the last time reached.** A failed run returns quietly with a short array.
8. **Slow for no reason means stiff** (fact `dfe-stiff`). One standard problem took 729,668
   evaluations with the wrong method and 710 with the right one, which also went 100 times further.
9. **Dry friction isn't sign(v) in a solver.** It chatters forever at rest. Stop on zero speed.

### Conditions at both ends

10. **There may be several answers, or none** (fact `dfe-several`). A column past its buckling load
    came back perfectly straight, and successful. Start from the shape you expect, then from
    another.

### In space

11. **Know the number where a method stops:**

    | Method | Needs |
    |---|---|
    | Explicit heat equation, one dimension | αΔt/Δx² ≤ 1/2. At 0.51 it reached 10¹⁹ in 2,000 steps. Two dimensions 1/4, three 1/6. A surface losing heat to a fluid needs less: about 1/2 over (1 + hΔx/k) |
    | Explicit wave or flow | Courant number ≤ 1 in one dimension, 0.707 in two on a square grid, and that isn't enough by itself (fact `dfe-courant`) |
    | Central differences with flow | Flow over diffusion per cell under 2, or it wiggles |
    | Crank-Nicolson after a sudden change | A few backward Euler steps first. Stable, yet it gave impossible temperatures |

12. **Get the boundary right:** insulated is zero gradient, a symmetry plane is insulated, and
    convection's sign depends on which way is out. With only gradients given, a steady problem has
    no answer unless heat in equals heat out.
13. **Running heat backward in time** ("how hot was it an hour ago?") blows small errors up without
    limit. It needs a method made for it, and a wide answer.

### Proving it

14. **Test your own code on an invented exact answer:** pick a solution, work out the source term it
    needs, feed that in, and check the error falls at the right rate. In blind tests it caught every
    mistake that stopped the equations being solved (fact `dfe-invented`). Two codes that agree may
    share a mistake.
15. **Use three grids and report the error band.** The ratio is of cell size, not count (fact
    `dfe-cells`), and at least 1.1. Peak stress at a sharp corner never converges, though deflection
    does (fact `dfe-corner`).

### Worked examples

Each was solved two ways. The numbers are made up.

- **A 4 in. plate from 1,600 °F into 120 °F oil,** h = 800 W/m²K, k = 30 W/mK, c = 650 J/kgK: its
  center passes 900 °F at **372 s**. The one-temperature model says 208. That shows the size of the
  modeling error, not a pull time: with k = 40 and c = 600 it's 306, and a real quench doesn't hold
  one h. Measure with a thermocouple.
- **A flywheel,** 2,400 lb·ft² at 900 rpm with drag 4 + 0.05ω + 0.0009ω² lbf·ft: **15.5 minutes** to
  stop, 5,317 turns. Using weight-based inertia as mass gives 499 minutes. It bears on how long to
  wait after a stop, so time the real machine too.
- **Peak stress on three grids** of 21,000, 68,000 and 182,000 elements: 16.87, 18.31, 18.92 ksi.
  It's heading for **19.6**, and the finest is still 4.7% uncertain.

The flywheel, with a proper stop, to adapt:

```python
import math

from scipy.integrate import solve_ivp

inertia = 2400 / 32.174  # catalog lb.ft2 to slug.ft2


def coast(_, y):
    speed = y[0]
    return [-(4 + 0.05 * speed + 0.0009 * speed**2) / inertia, speed]


def stopped(_, y):
    return y[0]


stopped.terminal, stopped.direction = True, -1
run = solve_ivp(coast, (0, 1e5), [900 * math.pi / 30, 0], events=stopped, rtol=1e-9, atol=1e-9)
assert run.status == 1 and abs(run.t[-1] - 930.1) < 0.2
```

### Second checks

- Balance energy or mass over the whole run from the output, not from the solver's own residual.
- Characteristic time by hand: L²/α for conduction, L/c for a wave, m/c for damping.
- Limits: long time gives the steady answer, and no damping keeps the energy.
- A method from another family: a series against a grid.

## Mistakes

- **More output points for more accuracy.** They're only samples (fact `dfe-teval`).
- **Tightening until it stops changing,** for a problem with a missed hit. It settles on the wrong
  answer.
- **"Implicit, so it's safe."** Stable isn't accurate.
- **LSODA as the choice for everything.** At default tolerance it was the worst on the oscillator.
- **Full thickness where the formula wants half.** Two times in one number, four in the other.
- **A finished iteration taken for a fine enough grid.** They're different errors.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Tolerance | Defaults, on more than a few cycles | `BLOCKER` | Rule 4 |
| Jumps | A pulse or switch inside one run | `BLOCKER` | Rule 5 |
| Status | Output used with no check of success or last time | `BLOCKER` | Rule 7 |
| Grid | One mesh | `GAP` | Rules 3 and 15 |
| Own code | No exact case tested | `GAP` | Rule 14 |

## Why

### Tolerances by hand

- **The advice:** set both every time, and halve the doubt by tightening once.
- **The reason:** the default is a guess about your problem, and its failure looks like physics:
  damping that isn't there.
- **What others do, and why:** the defaults draw a good picture fast. For a sketch that's fine.
- **What it costs:** seconds.
- **When to choose differently:** a first look.

### An invented answer

- **The advice:** make up a solution and check the code against it.
- **The reason:** real problems have no exact answer to compare with, so a wrong boundary can hide
  for years.
- **What others do, and why:** comparing with another program or a test is needed too. It says the
  model is right, not the code.
- **What it costs:** an hour of algebra, or a symbolic program.
- **When to choose differently:** a proven package used as it was meant to be.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dfe-default` | Three digits | [SciPy, `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | "Default values are 1e-3 for rtol and 1e-6 for atol." | 2026-12-29 | 2027-12-29 |
| `dfe-atol` | One per variable | [SciPy, `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | "If components of y have different scales, it might be beneficial to set different atol values" | 2026-12-29 | 2027-12-29 |
| `dfe-event` | Missed events | [SciPy, `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | "The solver looks for a sign change over each step, so if multiple zero crossings occur within one step, events may be missed." | 2026-12-29 | 2027-12-29 |
| `dfe-stiff` | Signs of stiffness | [SciPy, `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | "If it makes unusually many iterations, diverges, or fails, your problem is likely to be stiff" | 2026-12-29 | 2027-12-29 |
| `dfe-teval` | Output times only | [SciPy, `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | "Times at which to store the computed solution" | 2026-12-29 | 2027-12-29 |
| `dfe-several` | More than one answer | [Trefethen and others, *Exploring ODEs*, 2018](https://people.maths.ox.ac.uk/trefethen/Exploring.pdf) | "Nonlinear BVPs may have multiple solutions." | 2026-12-29 | 2028-12-29 |
| `dfe-courant` | Needed, not enough | [Trefethen, finite differences, ch. 4](https://people.maths.ox.ac.uk/trefethen/pdetext.html) | "Its weakness is that it is necessary but not" | 2026-12-29 | 2028-12-29 |
| `dfe-invented` | What it catches | [Sandia, SAND2000-1444](https://www.osti.gov/servlets/purl/759450) | "any coding mistake which prevented the governing equations from being solved correctly was detected" | 2026-12-29 | 2028-12-29 |
| `dfe-corner` | No order at a sharp corner | [Sandia, SAND2000-1444](https://www.osti.gov/servlets/purl/759450) | "cannot apply the order-of-accuracy criterion to solutions containing singularities" | 2026-12-29 | 2028-12-29 |
| `dfe-cells` | Ratio of size, by dimension | [NASA Glenn, grid convergence](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) | "D is the dimension of the flow domain" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [SciPy manual](https://docs.scipy.org/doc/scipy/reference/integrate.html), and runs on 1.18.1 on 2026-12-29 | Solver behavior | BSD-3-Clause |
| Trefethen's free texts, in the table | Stability, several answers | Author's copies, short quotes |
| Sandia and NASA Glenn, in the table | Proving code and grids | US government |

The 1/4 and 1/6 limits are standard results from memory. Figures without a source are this module's
own runs. Finite-element packages weren't run.
