# Heat transfer

Read this for how hot, how fast or how much heat: a plate or casting cooling, preheat and weld
cooling time, a quench, insulation, a hot surface someone may touch, an infrared thermometer that
reads wrong, and which formula fits.

`thermodynamics-and-fluids` takes energy balances, flames and compressed air,
`differential-equations` the solving, and `welding-procedures` in `manufacturing` what a weld is
allowed. The rules assume you can already do a textbook problem. They say which model fits, where it
stops, and how to catch a wrong answer.

## Rules

1. **Work out the Biot number first,** Bi = hL/k, with radiation inside h, the solid's k, and L as
   volume over cooled area. Under 0.1 the part is one temperature all through (fact `ht-biot`). Over
   it, the middle lags and one temperature is the wrong model.
2. **Include radiation.** Near room temperature in still air it carries about as much as the air
   does (fact `ht-rad`). For a painted or scaled steel plate standing in a 25 °C room, worked out
   here: 57% of the loss at 60 °C, 66% at 300 °C and 89% at 900 °C.
3. **Emissivity belongs to the surface, not the metal** (fact `ht-emit`). Polished steel is near
   0.1, rusty or scaled steel 0.6 to 0.9. Give the answer as a range across what the surface could
   be.
4. **Give two figures, not four.** Emissivity, contact and film coefficients are guesses to 20% or
   worse.
5. **Use steel's properties at temperature.** Specific heat isn't constant: Eurocode 3's curve (fact
   `ht-steel`) peaks at 5,000 J/kgK near 735 °C, against 440 at room temperature. Heating from 20 to
   900 °C takes 632 kJ/kg by that curve. A constant 435 J/kgK gives 383.
6. **Pick the correlation by its range, and take properties at the temperature it asks for.** Flow
   over a surface usually takes the film temperature (fact `ht-film`), flow in a pipe the bulk.
7. **A quench doesn't obey one h.** A vapor film insulates the part at first (fact `ht-vapor`), then
   cooling jumps, and the jump depends on the surface. Measure with a thermocouple in a test piece.
8. **"Safe to touch" isn't one temperature.** It depends on the material, the time and the skin
   (fact `ht-touch`). Bare aluminum hurts at 45 °C (fact `ht-pain`); wood or plastic at the same
   temperature doesn't. No general US limit was found, so guard or insulate bare metal over about 45
   °C (113 °F) that someone may touch, and say it's a judgment.

### Which method, and where it stops

| Method | Good when | Stops when |
|---|---|---|
| One temperature (lumped) | Bi under 0.1 | Water quench, thick plate |
| One-term series or chart | Fourier number αt/L² over 0.2 (fact `ht-fourier`), L half the thickness | Early in a quench: use the semi-infinite solid |
| Constant radiation coefficient | Small temperature difference | A cool-down from red heat: recompute it each step |
| Small part in a large room | Room much larger than the part | Facing plates, a furnace, shiny enclosures |
| Pipe flow by Gnielinski | Re 2,300 to 5 million, Pr 0.6 to 100,000 | Short entrance lengths |
| Moving point source (Rosenthal) | Heat-affected zone, cooling rate | The pool or cut face itself: it's infinite at the source (fact `ht-rosenthal`) |

### Weld and cut cooling

9. **Thick or thin plate is decided by heat input, not by the ruler.** With H as net heat per
   length, work out τ = h√(ρc(T − T₀)/H), where T is 550 °C or so and T₀ the preheat. Under 0.6 use
   the thin formula (fact `ht-thin`), over 0.9 the thick one.
10. **Compute both.** The longer time is the right regime for a bead on a plate. A fillet or a tee
    loses heat down more paths and cools faster, and most shop welds are those, so for hardness and
    hydrogen cracking judge by the shorter time, or measure one.

### Worked examples

Each was solved two ways that agree. The numbers are made up.

- **Weld cooling.** 1.5 kJ/mm net on 12 mm plate, preheated to 100 °C. Time from 800 to 500 °C is
  **25.5 s**. The thick-plate formula says 6.4 s, four times too fast, because 12 mm sounds thick.
  Here τ is 0.47: thin.
- **A 25 mm plate standing on edge** cools from 900 to 60 °C in still 25 °C air, emissivity 0.8, in
  **150 minutes**. With constant c at 435 it's 124; with emissivity 0.3, 246. Most of the time goes
  at the cool end, so a fan late helps more than a fan early.
- **An infrared thermometer** left at emissivity 1.00, on 900 °C steel whose emissivity is 0.70,
  reads **698 °C** if it works at 8 to 14 µm, and **866 °C** at 1 µm. For hot metal use a short-wave
  one.

Lumped cooling with radiation, to adapt:

```python
from scipy.integrate import solve_ivp

T_AIR, EPS, RHO, HALF = 298.15, 0.8, 7850.0, 0.0125  # K, -, kg/m3, m (25 mm plate, both faces)
SIGMA = 5.670374e-8


def rate(_, temp):
    # 1.31 reads about 50% high at 900 °C. Harmless here: radiation is 90% of the loss.
    rise = temp[0] - T_AIR
    flux = 1.31 * max(rise, 0.0) ** (4 / 3) + EPS * SIGMA * (temp[0] ** 4 - T_AIR**4)
    return [-flux / (RHO * 600.0 * HALF)]  # constant c: replace with c(T) for steel


def cool(_, temp):
    return temp[0] - 333.15


cool.terminal = True
run = solve_ivp(rate, (0, 1e5), [1173.15], events=cool, rtol=1e-8, atol=1e-6)
minutes = run.t_events[0][0] / 60
assert 169 < minutes < 173
```

### Second checks

- Average flux × area × time equals mass × change in heat content.
- h in W/m²K: still air 4 to 10, blown air 30 to 100, water forced in the thousands.
- List the resistances in series. Changing anything but the largest does little.

## Mistakes

- **Celsius in T⁴.** It needs kelvin, and (T₁ − T₂)⁴ isn't T₁⁴ − T₂⁴.
- **The wrong L or area.** A standing plate cools on two faces, one on the floor on one.
- **The fluid's k in Biot, or the solid's in Nusselt.** They look alike.
- **ε₁σ(T₁⁴ − T₂⁴) between facing plates.** Divide by 1/ε₁ + 1/ε₂ − 1 instead.
- **Dittus-Boelter by habit.** Its family can be off by +25% to −40% (fact `ht-dittus`).
- **"White paint reflects heat."** It reflects sunlight. In the infrared it radiates at about 0.9.
- **Insulation that's supposed to raise the loss.** True of thin wires and tubes, seldom of a pipe.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Model | A one-temperature answer with no Biot number | `BLOCKER` | Rule 1 |
| Radiation | Left out of a cooling time or surface temperature | `BLOCKER` | Rule 2 |
| Inputs | One emissivity, no range | `GAP` | Rules 3 and 4 |
| Steel | Room-temperature c used through red heat | `DRIFT` | Rule 5 |
| Touch limit | One number for every material | `GAP` | Rule 8 |

## Why

### Biot before anything

- **The advice:** one ratio, before choosing a formula.
- **The reason:** it's the difference between an answer that's right and one that's off by minutes,
  and the wrong model gives no warning.
- **What others do, and why:** simulation solves the inside of the part anyway. It still needs h.
- **What it costs:** a line.
- **When to choose differently:** a steady problem has no time in it, so skip to resistances.

### A range for the surface

- **The advice:** solve at the lowest and highest likely emissivity.
- **The reason:** it can move the answer by more than half, and nobody knows it to 10%.
- **What others do, and why:** standards fix a value so designs compare. Use theirs for a code
  check.
- **What it costs:** a second run.
- **When to choose differently:** when a test piece has been measured.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ht-biot` | One temperature, within about 3% | [Lienhard, *A Heat Transfer Textbook*, v6.00](https://ahtt.mit.edu/) | "The lumped capacity solution will normally be accurate within about 3% if Bi" | 2026-12-29 | 2028-12-29 |
| `ht-fourier` | One term is enough when Fo is over 0.2 | [Lienhard, v6.00](https://ahtt.mit.edu/) | "to a single term for Fo" | 2026-12-29 | 2028-12-29 |
| `ht-rad` | Radiation matters in room air | [Lienhard, v6.00](https://ahtt.mit.edu/) | "This value is about the same size as h for natural convection in a gas" | 2026-12-29 | 2028-12-29 |
| `ht-emit` | Oxide decides | [Lienhard, v6.00](https://ahtt.mit.edu/) | "Notice that most metals have quite low emittances, unless they are oxidized" | 2026-12-29 | 2028-12-29 |
| `ht-steel` | Steel against temperature | [NIST TN 1681, 2010](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1681.pdf) | "The specific heat of steel, cs, valid for all structural grades, may be determined from the" | 2026-12-29 | 2028-12-29 |
| `ht-film` | Film temperature outside | [Lienhard, v6.00](https://ahtt.mit.edu/) | "properties should be evaluated at the film temperature" | 2026-12-29 | 2028-12-29 |
| `ht-dittus` | The old pipe formulas | [Lienhard, v6.00](https://ahtt.mit.edu/) | "maximum errors of +25% and −40% in the range" | 2026-12-29 | 2028-12-29 |
| `ht-vapor` | The film stage of a quench | [Lienhard, v6.00](https://ahtt.mit.edu/) | "heat transfer coefficients are much lower because heat must be conducted through a vapor film" | 2026-12-29 | 2028-12-29 |
| `ht-rosenthal` | A point source | [Thermo 5(2):16, 2025](https://www.mdpi.com/2673-7264/5/2/16/html) | "The Rosenthal model assumes a point source of heat" | 2026-12-29 | 2028-12-29 |
| `ht-thin` | Thin-plate test, under 0.6 | [NPTEL, heat flow in welding II](https://archive.nptel.ac.in/content/storage2/courses/112107090/module5/lecture2/lecture2.pdf) | "Thin plate cooling rate equation is used when relative plate thickness" | 2026-12-29 | 2028-12-29 |
| `ht-touch` | Not one temperature | [NASA, touch temperature, 2010](https://ntrs.nasa.gov/api/citations/20100020960/downloads/20100020960.pdf) | "incorrectly defined touch temperature limits in terms of a single object" | 2026-12-29 | 2028-12-29 |
| `ht-pain` | Bare aluminum | [NASA, touch temperature, 2010](https://ntrs.nasa.gov/api/citations/20100020960/downloads/20100020960.pdf) | "pain onset occurred at an aluminum plate temperature of 45°C (113°F)" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Lienhard and Lienhard, *A Heat Transfer Textbook*](https://ahtt.mit.edu/), 6th ed., free to download | Methods, ranges and properties | Copyrighted, short quotes |
| [NIST TN 1681](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1681.pdf) (fact `ht-steel`) | Eurocode 3's steel properties | US government work |
| [NASA on touch temperature](https://ntrs.nasa.gov/api/citations/20100020960/downloads/20100020960.pdf) | Burn limits | US government work |
| NPTEL and MDPI, in the table | Weld cooling | Short quotes; the MDPI paper is CC BY |

No general US workplace limit for surface temperature was found, and ISO's burn standard is sold and
wasn't read. The still-air coefficient, the usual sizes of h and the weld codes' own formulas are
from memory. The worked examples are this module's own.
