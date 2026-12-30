# Physics: motion, energy, waves and heat

Read this for a first-year mechanics question: motion, forces, friction, orbits, energy,
collisions, spin, balance, swings and waves, still and moving fluids, temperature and heat, and
which law fits.

It builds on algebra, the sine and cosine, and the idea of a slope and an area under a curve.
`physics-electricity-light-and-atoms` is the second half of the course. The engineering modules
named at the end of each topic go further, so take a real part, hoist or pressure vessel to them.

## Rules

### The basics

1. **Name the system first, then ask what stays the same in it.** Momentum, energy and angular
   momentum answer many questions before any force is found.
2. **Carry units through every line, and use radians for spin.** A wrong unit is a wrong formula.
3. **Pick a positive direction and keep it.** A minus sign is a direction, not an error.
4. **Speeds are arrows:** add them by parts. A boat doing 3 m/s across a 4 m/s river moves at 5.

Further: `engineering-calculations` for units, digits and error.

### Which law, and where it stops

| Question | Law | Stops when |
|---|---|---|
| Speed or distance, steady push | v = v₀ + at; x = v₀t + ½at²; v² = v₀² + 2ax | Acceleration changes: split the trip or integrate |
| What a force does | ΣF = ma | You watch from a car that's turning or braking |
| Speed after a drop or slide | ½mv² + mgh kept, less friction's work | You need the time: energy has no clock |
| A crash or a burst | Σmv kept, along each axis | An outside push matters during the hit |
| Speeding up a spin | Στ = Iα | The axis itself swings |
| Pull of a planet | F = GMm/r², r from its center | You're inside it |
| Small swings | T = 2π√(m/k) or 2π√(L/g) | Wide swings, or a pull that isn't in proportion |
| Fluid at rest | p = p₀ + ρgh | Density changes with depth, as in the air |
| Fluid moving | p + ½ρv² + ρgh kept along a streamline | Friction, a pump, or a gas past about Mach 0.3 |
| Warming | Q = mcΔT, plus mL to melt or boil | A work term matters: use the first law |
| Thin gas | pV = nRT, absolute p and T | Near liquefying |

### Motion and forces

5. **A thrown thing makes two motions at once:** steady across, falling down, sharing one clock.
   The range v² sin(2θ)/g is for level ground only, where 45° goes furthest (fact `phm-range`).
   From a height, aim below 45°.
6. **Draw one body and only the forces on it.** By Newton's first law, zero total means unchanging
   motion, which includes rest but doesn't require it. Third-law pairs act on two different bodies,
   so they never cancel on one body's drawing (fact `phm-pairs`).
7. **The normal force is whatever stops the surfaces from passing through each other.** It's mg cos
   θ on a slope and m(g + a) in an elevator accelerating upward at a, whichever way it's moving.
   It's often not mg.
8. **Static friction is only as large as it needs to be, up to μₛN.** Once sliding, it's μₖN, which
   is usually lower (fact `phm-friction`). By Coulomb friction, a block slips when tan θ passes μₛ,
   whatever its weight. A tall one may tip first.
9. **Centripetal force isn't an extra force.** It's the name for the inward total, mv²/r, made by a
   rope, the road or gravity.
10. **Drag grows with speed squared for anything you can throw,** so a fall stops speeding up when
    drag equals weight: that's terminal speed. For dust, drag goes with speed alone.
11. **Gravity barely fades in low orbit:** about 250 miles up it's still nearly nine-tenths of the
    ground's (fact `phm-orbit`). Astronauts float because they and the ship fall together. A
    circular orbit needs √(GM/r), and escape √2 times that. By Kepler's third law, T² goes with r³.
    At the ground g runs from 9.780 at the equator to 9.832 at a pole (fact `phm-gravity`).

Further: `friction-and-wear`, `dynamics-and-vibration`.

### Energy and momentum

12. **Work is force times distance along the force,** Fd cos θ. The net work is the change in
    kinetic energy. Carrying a box across a level floor does no work on it. A spring stores ½kx².
    Power is Fv.
13. **Speed counts twice:** double it and the energy, and the skid, are four times as large.
14. **Momentum is kept when the outside forces add to zero** (fact `phm-isolated`), and along any
    one direction in which they do. Kinetic energy is kept only in an elastic hit (fact
    `phm-elastic`). **So use momentum through the crash and energy before and after it.**
15. **A longer stop is a softer one.** By impulse, force is Δp/Δt: hence airbags and bent knees.

### Rotation and balance

16. **Every straight-line law has a twin:** torque τ = rF sin θ for F, I for m, ω for v, Iω for mv,
    ½Iω² for ½mv². The moment of inertia depends on where the mass sits: about its center, ½mr² for
    a solid disk, mr² for a hoop, ⅖mr² for a solid ball and ⅔mr² for a hollow one. Rolling down a
    slope without slipping, the solid ball wins, then the disk, the hollow ball and the hoop,
    whatever their mass or size. About a parallel axis a distance d away, add md².
17. **Angular momentum is kept when the outside torques add to zero.** A skater who pulls in spins
    faster, and gains energy, from the work of pulling.
18. **At rest means two conditions: forces add to zero and torques add to zero.** Take torques
    about any point (fact `phm-torques`), and choose the one that removes an unknown.

Further: `statics-and-strength` for loads on real parts and the parallel-axis rule.

### Swings and waves

19. **A pull back in proportion to distance gives simple harmonic motion,** whose period doesn't
    depend on how far it swings. A pendulum keeps to its formula within 1% up to 22° each way (fact
    `phm-small`). Push at the natural rate and it builds: resonance.
20. **v = fλ: the source sets f, the medium sets v, and λ follows.** A string fixed at both ends
    sounds at nv/2L with v = √(T/μ). So does a pipe open at both ends; one closed at an end sounds
    at nv/4L, odd n only. Two close tones beat at the difference, f₁ − f₂.
21. **Coming closer raises the pitch.** By the Doppler effect a source coming at you is heard at
    f·v/(v − vₛ), and if you move toward a still one it's f(v + vₗ)/v. The pitch slides down as it
    passes, faster the closer it passes. At a steady speed it never climbs as it nears.

Further: `dynamics-and-vibration`, `acoustics`.

### Fluids and heat

22. **Pressure depends on depth, not on the shape of the tank** (fact `phm-depth`). By Pascal's
    principle a push on a closed fluid reaches every wall in full, so a jack trades travel for
    force. By Archimedes' principle, the lift is the weight of fluid pushed aside.
23. **Where a steady flow narrows, it speeds up and its pressure drops,** by continuity and
    Bernoulli's equation. Below a Reynolds number of about 2,000 the flow in a pipe is smooth and
    sticky, so friction rules and Bernoulli doesn't. Above that, a long pipe loses more pressure to
    friction, not less, and needs a loss term. Nor does the equation make air over a wing "catch
    up": the equal-time story is wrong (fact `phm-lift`).
24. **Temperature isn't heat.** Temperature measures average energy: ½mv² for a gas molecule
    averages 3/2 kT, straight-line motion only (fact `phm-kinetic`). Heat is energy on the move, by
    conduction, convection or radiation. Most things warmed also grow, by ΔL = αLΔT, holes
    included; water from 0 to 4 °C shrinks. If they're fully held, they push back with stress EαΔT.
25. **Gas laws need kelvin and absolute pressure:** gauge plus about 101 kPa.
26. **First law: ΔU = Q − W, with W done by the gas.** Chemistry books often write Q + W, with W
    done on it (fact `phm-signs`). Same law. Say which you use. The gas does pΔV at steady pressure
    and nRT ln(V₂/V₁) at steady temperature. With no heat flow it's −ΔU.
27. **Second law: the entropy of an isolated system never falls** (fact `phm-entropy`), where a
    change is Q/T for heat added reversibly at temperature T. For a sudden change, work it along a
    gentle path between the same two states. So heat won't flow from cold to hot by itself, and by
    Carnot's limit no heat engine beats 1 − Tc/Th, in kelvin.

Further: `thermodynamics-and-fluids`, `heat-transfer`, `systems-and-energy`.

### Worked examples

Made-up numbers, each solved two ways.

- **A 4 kg block slides 3 m down a 35° slope, μₖ 0.25.** Newton: a = g(sin 35° − 0.25 cos 35°) =
  3.62 m/s², so v = 4.66 m/s. Energy: 67.5 J of drop less 24.1 J of friction leaves 43.4 J, the
  same 4.66. The mass cancels.
- **A 10 g pellet at 300 m/s sticks in a hanging 2 kg block.** Momentum gives 1.49 m/s, then energy
  gives a rise of 11.4 cm. Energy alone says 22.8 m, because 99.5% of it became heat.
- **50 g of ice at 0 °C in 250 g of water at 25 °C.** Melting takes 16.7 kJ and the water can give
  26.2, so all of it melts and the mix ends at 7.5 °C. Leave out melting and you get 20.8.

More to try: a satellite 400 km up circles in 92.4 minutes. A disk rolling from rest down a 1.2 m
drop leaves at 3.96 m/s, where a frictionless slide gives 4.85.

```python
from math import atan, cos, degrees, radians, sin, sqrt

def throw_range(v, angle, h, g=9.81):
    """Level distance covered from height h, with no air."""
    vy = v * sin(angle)
    return v * cos(angle) * (vy + sqrt(vy**2 + 2 * g * h)) / g

v, h = 12.0, 2.0
best = max(range(100, 900), key=lambda t: throw_range(v, radians(t / 10), h)) / 10
rule = degrees(atan(v / sqrt(v**2 + 2 * 9.81 * h)))
assert abs(best - rule) < 0.1 and 41 < best < 42
assert abs(throw_range(v, radians(45), 0) - v**2 / 9.81) < 1e-9
```

**Check the answer:** units; a limit you know (θ = 0, equal masses); size against common sense; and
a second route, forces against energy.

## Mistakes

- **Taking zero speed for zero acceleration.** At the top of a throw it's still 9.81 down.
- **Using g = 9.81 with feet,** or pounds as a mass. In feet it's 32.2.
- **Leaving out the air.** A formula with no air misses badly for a fast ball or a long drop.
- **Averaging the two speeds of a round trip.** Out at 30 and back at 60 averages 40, not 45.
- **Doubling 20 °C to 40 °C and calling it twice as hot.** It's 7% more in kelvin.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | A hoist, brake or vessel sized from this page | `BLOCKER` | Use the module named, and a qualified person |
| Conserved | Kinetic energy kept through a sticking hit | `BLOCKER` | Rule 14 |
| Gas | Celsius or gauge pressure in a gas law | `BLOCKER` | Rule 25 |
| Forces | A third-law pair on one drawing | `GAP` | Rule 6 |
| Limits | A formula with no word on where it stops | `GAP` | The table |

## Why

### Ask what's conserved before what pushes

- **The advice:** try momentum, energy and angular momentum first.
- **The reason:** the forces in a crash are unknown and change by the millisecond. The totals
  aren't and don't.
- **What others do, and why:** they start with F = ma, since it's taught first and always applies.
- **What it costs:** you learn the before and after, not the time or the peak force.
- **When to choose differently:** you need a time, a force or a path.

### Solve it twice

- **The advice:** get the answer by a second law.
- **The reason:** redoing the same sum repeats the same slip. In the pellet example, energy alone
  gives a height 200 times too large, and looks tidy.
- **What others do, and why:** they check the arithmetic, which is quick.
- **What it costs:** a few lines.
- **When to choose differently:** a rough size is all you need.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `phm-range` | Best angle on level ground | [HyperPhysics, trajectories](https://hyperphysics.gsu.edu/hbase/traj.html) | "The launch at 45 degrees gives the maximum range." | 2026-12-29 | 2028-12-29 |
| `phm-pairs` | Third-law pairs act on two bodies | [NASA Glenn, laws of motion](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/) | "Whenever one object exerts a force on another object, the second object exerts an equal and opposite force on the first." | 2026-12-29 | 2028-12-29 |
| `phm-friction` | Sliding friction is usually the lower | [HyperPhysics, friction](https://hyperphysics.gsu.edu/hbase/frict2.html) | "The coefficient of static friction is typically larger than the coefficient of kinetic friction." | 2026-12-29 | 2028-12-29 |
| `phm-gravity` | Earth's pull, equator and pole | [NASA Earth fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) | "Surface acceleration (eq) (m/s2) 9.780 Surface acceleration (pole) (m/s2) 9.832" | 2026-12-29 | 2028-12-29 |
| `phm-orbit` | Gravity at 250 miles up | [NASA, microgravity](https://www.nasa.gov/centers-and-facilities/glenn/what-is-microgravity/) | "88.8 percent of its strength at the surface" | 2026-12-29 | 2028-12-29 |
| `phm-isolated` | When momentum is kept | [MIT 8.01, ch. 10](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter10.pdf) | "For an isolated system, the change in the momentum of the system is zero" | 2026-12-29 | 2028-12-29 |
| `phm-elastic` | What elastic means | [MIT 8.01, ch. 15](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter15.pdf) | "Collisions in which there is no change in kinetic energy are called elastic collisions" | 2026-12-29 | 2028-12-29 |
| `phm-torques` | Any pivot will do | [MIT 8.01, ch. 18](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter18.pdf) | "In order for the beam not to rotate the sum of the torques about any point must be zero." | 2026-12-29 | 2028-12-29 |
| `phm-small` | Small angles for a pendulum | [HyperPhysics, large amplitude](https://hyperphysics.gsu.edu/hbase/pendl.html) | "the error in pendulum period is less than one percent for angular amplitudes less than 22 degrees" | 2026-12-29 | 2028-12-29 |
| `phm-depth` | What still-fluid pressure depends on | [HyperPhysics, pressure](https://hyperphysics.gsu.edu/hbase/pflu.html) | "The fluid pressure at a given depth does not depend upon the total mass or total volume of the liquid." | 2026-12-29 | 2028-12-29 |
| `phm-lift` | How a wing is misexplained | [NASA Glenn](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/bernoulli-and-newton/) | "The most popular incorrect theory of lift arises from a mis-application of Bernoulli’s equation." | 2026-12-29 | 2028-12-29 |
| `phm-signs` | Two signs for work | [HyperPhysics, first law](https://hyperphysics.gsu.edu/hbase/thermo/firlaw.html) | "It is typical for chemistry texts to write the first law as ΔU=Q+W." | 2026-12-29 | 2028-12-29 |
| `phm-entropy` | The second law | [HyperPhysics, entropy](https://hyperphysics.gsu.edu/hbase/Therm/entrop.html) | "For an isolated system, entropy always increases or remains the same" | 2026-12-29 | 2028-12-29 |
| `phm-kinetic` | What gas temperature counts | [HyperPhysics, kinetic temperature](https://hyperphysics.gsu.edu/hbase/Kinetic/kintem.html) | "the average kinetic energy used here is limited to the translational kinetic energy of the molecules" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA, in the table | Force pairs, gravity, orbit, lift | US government |
| MIT 8.01 notes | Momentum, collisions, balance, depth | CC BY-NC-SA 4.0, short quotes |
| HyperPhysics, Georgia State | Throws, friction, pendulum, heat, entropy | Copyright, short quotes |

The mistakes, the airbag line and the choice of topics are from general knowledge. Viscosity and
elasticity are left to the modules named. No physicist or engineer has reviewed this.
