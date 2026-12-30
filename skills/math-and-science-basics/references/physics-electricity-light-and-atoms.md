# Physics: electricity, magnetism, light and atoms

Read this for a first or second year question on charge, fields, circuits, magnets, induction,
light, lenses, fringes, relativity, photons, atoms, half-life or radiation units, and which law
fits.

It builds on `physics-motion-and-energy`, plus the slope and the area under a curve. Real wiring,
motors and power belong to the engineering modules named at the end of each topic, which go
further. Nothing here goes deeper yet on light, relativity or nuclei.

## Rules

### The basics

1. **Four things here can hurt you.** Current through the chest: from about 10 mA your hand can
   lock on (fact `phe-grip`), 20 mA can stop your breathing (fact `phe-shock`) and 100 mA your
   heart. All of that is far too little to trip a breaker, so mains and work inside live gear are
   for a qualified person. A capacitor, which can stay charged long after the plug is out. The Sun
   or a laser in the eye: never look at the Sun without a filter made for it, and with a telescope,
   binoculars or camera that filter goes over the front, never at the eyepiece (fact `phe-sun`).
   Eclipse glasses don't make those safe. Never look into a laser beam or its reflection off
   something shiny (fact `phe-laser`). A radioactive source: the person responsible for radiation
   safety says how it's handled.
2. **Ask field or force, and add fields as arrows.** Voltage adds as a plain number, so it's often
   the easier route when you don't need a direction.
3. **Change the units first:** cm to m, nm to m, µF to F, degrees to radians, grams to kg.

### Which law, and where it stops

| Question | Law | Stops when |
|---|---|---|
| Force between charges | F = kq₁q₂/r², k = 8.99 × 10⁹ | Charges move fast, or are spread out close up |
| Field from charge | Gauss: flux out = q/ε₀ | No symmetry: it's true, but gives no answer by hand |
| Volts, amps, ohms | V = IR | Diodes, lamps warming up, arcs |
| A network | Kirchhoff: currents in = out; volts round a loop add to zero | A changing magnetic field runs through the loop |
| Charging | RC, or L/R: 63% in one, 99.3% in five | R changes on the way |
| Field of a long wire | B = μ₀I/2πr | The return wire is near, or iron |
| Generated volts | Faraday: turns × rate of change of flux | The conductor slides through the circuit, as in a spinning disk: use qv × B |
| Bending light | Snell: n₁ sin θ₁ = n₂ sin θ₂ | Past the critical angle |
| Lens or mirror | 1/dₒ + 1/dᵢ = 1/f | Thick lenses, rays far off the axis |
| Bright fringes | d sin θ = mλ | Slits too wide or light out of step |
| Fast clocks | t = γt₀, γ = 1/√(1 − v²/c²) | Strong gravity: general relativity |
| Photon energy | E = hf = 1240 eV·nm/λ | No known limit |
| Decay | N = N₀ × ½^(t/T) | Few atoms: it's an average |

### Charge, field and voltage

4. **Charge is never made or lost, only moved or paired**.
5. **The field is force per charge, E = F/q, and points away from plus.** Inside a conductor with
   its charges at rest it's zero, so a metal box shields.
6. **A voltage is always between two points**. It's energy per charge. Between flat plates E = V/d.
7. **A capacitor stores Q = CV and ½CV².** C = Kε₀A/d. In parallel they add. In series their
   reciprocals do, the opposite of resistors. Pull the plates apart with the battery off and Q
   stays; with it on, V stays.

### Circuits

8. **Current isn't used up.** The same current enters and leaves a lamp; the energy is what's
   spent, at P = VI = I²R. Resistance is ρL/A, and in most metals it rises with temperature.
9. **Electrons creep, signals fly.** 20 A in a 3.3 mm² copper wire drifts at 0.45 mm/s.
10. **A capacitor resists a jump in voltage, and a coil a jump in current.** On AC their reactances
    are 1/(2πfC) and 2πfL. They pull opposite ways and cancel at f = 1/(2π√(LC)): resonance.
    Voltages in a series RLC circuit add as arrows, so a meter's three readings don't sum.

Further: `circuits-and-motors`, `electronics`.

### Magnetism and induction

11. **A magnetic field pushes a moving charge sideways, qvB sin θ.** It turns the charge and does
    no work on it. Moving square to an even field it circles with r = mv/qB; at a slant it spirals.
    A wire square to the field feels BIL, a coil a torque of up to NIAB, and that's a motor. A long
    coil makes B = μ₀nI inside.
12. **Lenz's law gives the direction:** the induced current opposes the change that made it. If it
    helped, you'd have free energy.
13. **Maxwell's equations in words.** Charge makes electric field that spreads out. No magnetic
    charge has been found, so magnetic lines close on themselves. A changing magnetic field makes a
    curling electric one. Current, or a changing electric field, makes a curling magnetic one. The
    last two feed each other, and that's light.

Further: `electromagnetism-and-power`.

### Light

14. **All of it is one wave, c = fλ:** radio, microwave, infrared, visible, ultraviolet, x-ray,
    gamma, from long waves to short. The eye sees 380 to 700 nm (fact `phe-visible`). In glass the
    speed and the wavelength drop by n, and the frequency doesn't change.
15. **Measure every angle from the perpendicular,** not from the surface. Light going out of glass
    (n = 1.5) past 41.8° all reflects.
16. **Lens signs:** f is plus for a converging lens and minus for a diverging one. A plus dᵢ is a
    real image, which lands on a screen, and a minus is virtual. Size is −dᵢ/dₒ. Mirrors match,
    with f = R/2.
17. **Fringes need light in step**. With two slits d sin θ = mλ is bright. With one slit a sin θ =
    mλ is dark, for m = 1, 2, 3. In a thin film, first count the flips: light flips off a higher
    index (fact `phe-flip`).
18. **A lens blurs detail closer than about 1.22λ/D, an angle in radians,** by the Rayleigh
    criterion. It's a convention for the eye, not a hard wall. More magnification only enlarges the
    blur.
19. **Light can be polarized.** A second sheet passes cos² θ of it, by Malus's law. Light reflected
    off water is fully polarized at Brewster's angle, tan θ = n₂/n₁.

### Relativity

20. **Light's speed is the same for everyone, so times and lengths aren't.** A moving clock runs
    slow by γ and a moving length shrinks by γ. **The proper time t₀ belongs to the clock that's at
    both events.** Below a tenth of c, γ is within 0.51% of 1.
21. **Mass is energy: E = γmc².** Momentum is γmv, and nothing with mass reaches c: two speeds of
    0.5c add to 0.8c. Higher clocks run faster too (fact `phe-clocks`).

### Photons, atoms and nuclei

22. **Light arrives in lumps set by color**. By the photoelectric effect an electron leaves with hf
    − W at most, W being the metal's hold on it, and none leaves if hf is under W. So dim blue
    light can free electrons that bright red light from any lamp won't.
23. **Matter is a wave too, λ = h/p,** and Δx·Δp is at least ħ/2. That's not a clumsy meter.
24. **Hydrogen's levels are −13.6 eV/n², and light carries off the difference.** Bohr's energies
    were right and his orbits weren't (fact `phe-bohr`): |ψ|² gives the chance of finding the
    electron. No two electrons in one atom share all four quantum numbers, which builds the
    periodic table.
25. **Half-life is a chance per atom, not a timer.** Heat and pressure don't change it (fact
    `phe-half`). Ten half-lives leave about a thousandth. To balance a decay: alpha takes 4 from A
    and 2 from Z, beta minus adds 1 to Z, positron decay takes 1 from Z, and gamma changes neither.
26. **Becquerels count decays, grays count energy, sieverts weigh harm:** grays times a quality
    factor, 1 for x-rays, gamma and beta and 20 for alpha in the federal rule (fact `phe-quality`).
    1 Sv is 100 rem. Sieverts are for the long-term risk of small doses; a big dose at once is
    judged in grays and is an emergency. The EPA gives the US average as 6.2 mSv a year (fact
    `phe-dose`), from 2006 data; medical doses have fallen since.
27. **Protection is time, distance and shielding.** Twice as far from a small gamma source is a
    quarter of the dose rate. Paper stops alpha, but it does harm once inside you. Stop beta with
    plastic first, not bare lead, which turns some of it into x-rays (fact `phe-shield`). Gamma
    needs thick lead or concrete.
28. **Nuclear energy is lost mass times c².** Binding per nucleon peaks near iron, so heavy nuclei
    give energy by splitting and light ones by joining. One uranium-235 fission gives about 200 MeV
    (fact `phe-fission`); burning one carbon atom gives about 4 eV.

Further: `heat-transfer` for the glow of hot bodies.

### Worked examples

Made-up numbers, each solved two ways.

- **A 1000 µF capacitor at 400 V bleeds through 10 kΩ.** It holds 80 J, and RC is 10 s. Falling to
  50 V takes 10 × ln 8 = 20.8 s. By energy: 1/64 left is six halvings of 3.47 s, the same. Measure
  before touching: 1.25 J is left, and a bleed resistor can fail.
- **An object 15 cm from a 10 cm lens.** dᵢ = 30 cm, m = −2: real, upside down, twice the size. At
  6 cm, dᵢ = −15 and m = +2.5: a magnifier. Tracing two rays agrees.
- **Muons made 10 km up at 0.98c,** half-life 1.52 µs at rest (mean life 2.197 µs × ln 2, fact
  `phe-muon`). With no relativity, 34 µs is 22 half-lives and 2 in ten million arrive. With γ =
  5.03 it's 4.4, and 4.6% do. The muon sees 1.99 km of air, not a slow clock, and gets the same
  4.6%.

More to try: hydrogen dropping from level 3 to 2 gives 1.89 eV, so 656 nm, red. Slits 0.2 mm apart
and 2 m from a screen space 633 nm light 6.33 mm apart.

```python
from math import asin, degrees, radians, sin

def refract(n1, n2, angle):
    """Outgoing angle in degrees from the perpendicular, or None if all of it reflects."""
    s = n1 * sin(radians(angle)) / n2
    return None if s > 1 else degrees(asin(s))

into = refract(1.0, 1.5, 40)
assert abs(into - 25.37) < 0.01
assert abs(refract(1.5, 1.0, into) - 40) < 1e-9  # light runs backward along its path
assert refract(1.5, 1.0, 45) is None and refract(1.5, 1.0, 41) is not None
```

**Check the answer:** energy in against energy out; a limit (v small, slit wide, t = 0); and the
size, since atoms are eV and 0.1 nm, nuclei MeV and femtometers.

## Mistakes

- **Leaving the calculator in degrees for sin(ωt).** ωt is in radians.
- **Comparing bulbs by resistance alone.** In series the larger R is brighter, in parallel the
  smaller.
- **Using peak volts for power.** A 120 V outlet peaks at 170 V. Use rms.
- **Thinking radiation makes you radioactive.** X-rays, beta and gamma from ordinary sources don't;
  neutrons can. Radioactive dust on skin or clothes is different: it goes on dosing you and
  spreads. Take off the outer clothes, wash, and tell the radiation safety person.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Shock | Advice to touch or probe live or charged gear | `BLOCKER` | Rule 1 |
| Eyes | Sun viewing with no proper filter over the front, or any look into a laser | `BLOCKER` | Rule 1 |
| Dose | Becquerels read as harm | `BLOCKER` | Rule 26 |
| Angle | Snell's law fed an angle from the surface | `GAP` | Rule 15 |
| Signs | A lens answer with no sign convention | `GAP` | Rule 16 |

## Why

### Say where each law stops

- **The advice:** give the limit with the formula.
- **The reason:** most of these laws are special cases. Ohm's law, thin lenses and Bohr's atom all
  fail quietly.
- **What others do, and why:** they give the formula alone, since the homework fits it.
- **What it costs:** a line.
- **When to choose differently:** never for conservation of charge, which has no known exception.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `phe-shock` | Current that stops breathing | [NIOSH 98-131, archived](https://webarchive.library.unt.edu/eot2008/20090116090514id_/http:/www.cdc.gov/niosh/docs/98-131/overview.html) | "If current exceeding 20 mA continues to pass through the chest for an extended time, death could occur from respiratory paralysis." | 2026-12-29 | 2028-12-29 |
| `phe-grip` | Current that locks a hand on | [HyperPhysics, shock](https://hyperphysics.gsu.edu/hbase/electric/shock.html) | "Beginning of sustained muscular contraction" | 2026-12-29 | 2028-12-29 |
| `phe-sun` | Looking at the Sun | [NASA, eclipse safety](https://science.nasa.gov/eclipses/safety/) | "without a special-purpose solar filter secured over the front of the optics will instantly cause severe eye injury" | 2026-12-29 | 2028-12-29 |
| `phe-laser` | Laser light at work, direct or reflected | [29 CFR 1926.54(c)](https://www.ecfr.gov/current/title-29/section-1926.54) | "direct or reflected laser light greater than 0.005 watts (5 milliwatts) exists" | 2026-12-29 | 2027-12-29 |
| `phe-flip` | Which reflections flip | [HyperPhysics, thin films](https://hyperphysics.gsu.edu/hbase/phyopt/interf.html) | "Reflected light will experience a 180 degree phase change when it reflects from a medium of higher index of refraction" | 2026-12-29 | 2028-12-29 |
| `phe-visible` | What the eye sees | [NASA, visible light](https://science.nasa.gov/ems/09_visiblelight/) | "the human eye can detect wavelengths from 380 to 700 nanometers" | 2026-12-29 | 2028-12-29 |
| `phe-clocks` | Height changes a clock | [NIST, 2010](https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal-scale) | "Clocks tick a little faster if you're a foot higher" | 2026-12-29 | 2028-12-29 |
| `phe-muon` | A muon's mean life at rest, µs | [PDG 2025, muon](https://pdg.lbl.gov/2025/listings/rpp2025-list-muon.pdf) | "2.1969811± 0.0000022 OUR AVERAGE" | 2026-12-29 | 2027-12-29 |
| `phe-bohr` | Bohr was half right | [HyperPhysics, Bohr model](https://hyperphysics.gsu.edu/hbase/bohr.html) | "had significant failures that were corrected by solving the Schrodinger equation for the hydrogen atom" | 2026-12-29 | 2028-12-29 |
| `phe-half` | Nothing ordinary changes a half-life | [HyperPhysics, half-life](https://hyperphysics.gsu.edu/hbase/Nuclear/halfli2.html) | "The half-life is independent of the physical state (solid, liquid, gas), temperature, pressure" | 2026-12-29 | 2028-12-29 |
| `phe-quality` | Quality factors for dose | [10 CFR 20.1004](https://www.ecfr.gov/current/title-10/section-20.1004) | "The dose equivalent in sieverts is equal to the absorbed dose in grays multiplied by the quality factor" | 2026-12-29 | 2027-12-29 |
| `phe-shield` | What stops beta | [NRC, protection principles](https://www.nrc.gov/about-nrc/radiation/protects-you/protection-principles.html) | "special plastic shields stop beta particles, and air stops alpha particles" | 2026-12-29 | 2028-12-29 |
| `phe-dose` | Average US dose a year | [EPA](https://www.epa.gov/radiation/radiation-sources-and-doses) | "the average annual radiation dose per person in the U.S. is 6.2 millisieverts" | 2026-12-29 | 2027-12-29 |
| `phe-fission` | Energy of one fission | [DOE-HDBK-1019/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf) | "the average total energy released per fission of uranium-235 with a thermal neutron is 200 MeV" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA, NIST, NIOSH, EPA, NRC, DOE, 10 and 29 CFR, in the table | Shock, Sun, lasers, light, clocks, dose, shielding, fission | US government |
| Particle Data Group 2025 | Muon mean life | Short quote |
| MIT 8.02 and 8.04 notes | Quotes in the equations file | CC BY-NC-SA 4.0, short quotes |
| HyperPhysics, Georgia State | Grip, film flips, Bohr, half-life | Copyright, short quotes |

Any line with no fact beside it, the dust advice included, is from general knowledge. NIOSH's page
is a 2009 federal archive copy; the live one is gone. No physicist, electrician or radiation safety
officer has reviewed this.
