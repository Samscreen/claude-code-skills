# Friction and wear

Read this for why something sticks, slips, squeals, seizes or wears out: friction figures,
stick-slip, naming a wear mechanism, wear rates and lab tests, a fair wear trial, oil film and
viscosity, grease, coatings, and reading a worn surface.

`wear-surfacing` picks overlays, `structural-and-wear-plate` plate grades, `screen-media` media,
`machine-design` bearing viscosity and grease intervals, and `engineering-materials` the alloy. It
builds on `statics-and-strength` (normal force, contact stress), `engineering-materials` (hardness)
and `designing-experiments` (paired trials).

## Rules

**Friction doesn't hold a load over a person, and a brake or a clamp is friction.** It falls with
one drop of oil. Nobody goes under a hanging load, whatever holds it. A raised part gets a pin, a
stop or blocking that carries its whole weight, and `machine-safety` before hands go in. Stop and
lock out a hot or torn surface before touching it.

### The basics

- **Friction force** is the coefficient times the normal force, whatever the area, roughly
  (Coulomb's law). *Static* holds until it slips. *Kinetic* resists while it slides, and is usually
  lower.
- **Friction isn't wear.** A slippery pair can wear fast, a grippy one slowly.
- **Both belong to the system:** both surfaces, load, speed, temperature, moisture, what's between
  them. "Wear resistance of steel X" has no value on its own (fact `frw-system`).
- **Volume lost = K × load × distance ÷ hardness** (Archard's equation). *K* has no units. Shops
  fold the hardness in and quote *k* = K/H, in mm³ per newton-meter. Both are measured, not looked
  up. Twice as hard is half the wear only if *K* stays put, and with quartz or impact it doesn't.
- **Mechanisms:** *abrasive* (hard grit cuts), *adhesive* (surfaces weld and tear; severe is
  *galling*), *erosive* (particles strike), *fretting* (tiny rubbing), *corrosive* (film rubs off
  and regrows), *fatigue* (pits).

### Friction

1. **Treat a table's coefficient as a range.** One handbook gives hard steel on hard steel, static,
   0.78 dry, 0.23 with light mineral oil and 0.11 with a fatty oil (fact `frw-steel`). "Greasy" in a
   table may mean either, and shop oil is mineral. NASA's range for all pairs is 0.04 to 1.10 (fact
   `frw-range`). Test your own pair, dirty as it runs.
2. **Use the end of the range that hurts you:** low for what must hold, high for what must move.
3. **Stick-slip needs static above kinetic, plus springiness** (fact `frw-stick`). Each jump is
   **twice** the force difference over the stiffness: the load overshoots. Fix it by closing the gap
   between the two coefficients, stiffening the drive, or running faster. Oil that lowers only the
   kinetic makes it worse.
4. **Clean and dry can be the worst case.** Bare metals of one kind grab each other.

### Name the mechanism first

5. **Look before you choose.** Parallel scratches with the flow: abrasion. Torn, smeared, metal
   moved across: galling. Dimples, or scoops at a bend: erosion. Red-brown powder at a joint that
   isn't meant to move: fretting on steel. Smooth and thin with stain or scale: corrosion plus wear.
   Pits on a rolling track: fatigue.
6. **Abrasion: compare hardness with the abrasive's.** Grit scratches only when it's about 1.2 times
   as hard as the surface (fact `frw-ratio`). Get the surface harder than that and wear falls
   steeply. Quartz near 1070 HV (fact `emt-quartz`) is over twice a 450 HV steel, and still 1.8
   times a 600 HV one, so against quartz **500 Brinell for 400 won't give the 25% more life the
   hardness suggests.** Getting past quartz takes about 900 HV: carbides, ceramic, tungsten carbide.
7. **The hardest mineral sets the wear, not the average.** A few percent of quartz in limestone can
   do most of the damage.
8. **Grit held fast cuts far more than grit that rolls:** about ten times, by one source (fact
   `frw-three`). Trapped or packed material turns one into the other.
9. **With impact, hardness stops predicting** (fact `frw-impact`). Too hard cracks and spalls.
10. **Erosion: ask the angle.** Ductile metal wears fastest near 20° (fact `frw-ductile`), brittle
    ceramic near 90° (fact `frw-brittle`). Ceramic suits glancing flow. Rubber suits head-on hits
    and gets cut at a glance. Don't swap them.
11. **Erosion climbs with speed to the power 2 to 3** (fact `frw-speed`). Slowing or turning the
    flow usually beats a better liner.
12. **Hardness doesn't rank metals for galling, but hardening a given steel cuts it** (facts
    `frw-gall`, `frw-gallhard`). Pure metals gall less when unlike (fact `frw-mixed`). Stainless on
    stainless is the classic trap, even in two grades. Use an unlike partner, case-hardening,
    lubricant, lower pressure, and slow assembly.
13. **Fretting starves itself of oil,** because the motion is too small to drag any in (fact
    `frw-fret`). Stop the motion (more clamp, better fit).
14. **Corrosion plus wear is more than the sum.** Rubbing strips the film that protects. Try a
    softer alloy that doesn't rust first.

### Wear figures, tests and trials

15. **Don't stretch Archard past what was measured.** For bare metal sliding on metal, *k* jumps
    above about a third of the hardness, and seizure follows (fact `frw-limit`). Under grit, watch
    instead for a new mechanism, mineral, temperature or film.
16. **A lab test ranks; it doesn't predict.** A rubber wheel on dry sand is low-stress, rolling
    grit, no impact, no water. A pin on a disk is steady sliding. Use one that copies your
    mechanism, and trust its order, not its ratio.
17. **Run a fair trial.** Put both materials in the same machine at the same time. **Swap sides for
    half the pairs,** because the sides rarely wear alike (`screen-media` has the field method).
    Gauge thickness at marked points. Record tons, feed and moisture. Decide on the ratio with its
    95% range, and on cost per ton.
18. **Stop at the same tons, not when one looks bad.** Life ends at the thinnest point, not the
    average.

### Oil, grease and coatings

19. **Slow needs thicker oil.** The film grows with speed times viscosity (Hamrock and Dowson's
    equation). Friction first falls, then rises, with the same product (Stribeck's curve). *Lambda*
    is film over combined roughness: under 1 the surfaces touch, 3 or more keeps them apart (fact
    `frw-lambda`). At a quarter of the speed you need about four times the viscosity. Bearing makers
    check the same thing by κ, a viscosity ratio: see `machine-design`.
20. **Judge viscosity at running temperature.** A 100-grade oil is near 340 mm²/s at 20 °C, 40 at 60
    °C and 20 at 80 °C (typical, by Walther's equation: `property-data` runs it for your oil).
21. **When the film can't form, change chemistry, not thickness.** Start-stop, slow and shock loads
    need anti-wear or extreme-pressure additives, or a solid like molybdenum disulfide. Check them
    against brass.
22. **Clean beats fancy.** Grit about the size of the film does the harm. NASA advised halving
    catalog bearing life with no filter (fact `frw-filter`).
23. **Don't mix greases** unless both makers agree: some thickeners go soft and run out. Grease by
    the maker's amount: a packed bearing overheats.
24. **A thin hard coating needs a hard base.** On soft steel it cracks like ice on mud. Thin film
    for sliding, nitride or carburize for contact stress, thick overlay for grit.

### Which model, and where it stops

| Model | Use it for | Stops when |
|---|---|---|
| Coulomb | First sizing of hold and drag | Films, rubber, plastics |
| Archard | Scaling a measured rate a little | New mechanism or mineral; bare metal over a third of hardness |
| Hardness ratio | Whether harder will pay | Impact, corrosion, carbides in a soft matrix |
| Speed to the 2 to 3 | Erosion at a new speed | New angle or particle size |
| Lambda | Film or no film | Dirt, starvation, stop-start |

### Worked examples

The numbers are made up. Each was solved two ways.

- **A slide of 80 kg on a drive of 20 N/mm,** 0.45 static and 0.30 kinetic, jumps 2 × 0.15 × 785 N ÷
  20 = **11.8 mm.** Three times the stiffness, or a kinetic within 0.05, gives 3.9. An additive that
  drops only kinetic to 0.20 gives 19.6.
- **A film of 0.30 µm on two surfaces of 0.12 µm roughness:** combined 0.17, lambda **1.8.** At a
  quarter speed the film falls to 0.39 of that, lambda **0.7**: contact.
- **Six pairs of liners, sides swapped in three.** Loss, old: 4.8, 5.6, 4.1, 6.2, 5.0, 5.9 mm. New:
  4.1, 5.2, 3.3, 5.3, 4.6, 5.0. The old wears **1.15 times as fast, 95% range 1.09 to 1.22.** The
  gain is real, and at 30% more money it doesn't pay on liner cost alone.

```python
import numpy as np
from scipy import stats


def jump_mm(mass, stiffness, static, kinetic):  # kg, N/mm
    return 2 * (static - kinetic) * mass * 9.81 / stiffness


def film_ratio(film, rough_a, rough_b, speed_ratio=1.0):
    return film * speed_ratio**0.67 / np.hypot(rough_a, rough_b)


def wear_ratio(old, new):
    d = np.log(np.array(old) / np.array(new))
    half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / len(d) ** 0.5
    return np.exp([d.mean(), d.mean() - half, d.mean() + half])


assert abs(jump_mm(80, 20, 0.45, 0.30) - 11.8) < 0.1
assert film_ratio(0.30, 0.12, 0.12) > 1.7
assert film_ratio(0.30, 0.12, 0.12, 0.25) < 1
r = wear_ratio([4.8, 5.6, 4.1, 6.2, 5.0, 5.9], [4.1, 5.2, 3.3, 5.3, 4.6, 5.0])
assert np.allclose(r, [1.15, 1.09, 1.22], atol=0.01)
```

**Second checks:** which mechanism, seen where? Is the pressure like the test's? Sides swapped?

## Mistakes

- **Buying hardness for every wear problem.** It helps soft-grit abrasion, and can hurt impact.
- **New steel on one side, old on the other, once.** The side and the steel can't be told apart.
- **Grinding off the evidence.** Photograph and keep the worn part first.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Holding | Friction, a clamp or a brake alone over a person | `BLOCKER` | First rule |
| Mechanism | A material change with none named | `GAP` | Rule 5 |
| Angle | Ceramic head-on, or rubber at a glance | `GAP` | Rule 10 |
| Trial | One pair, or sides not swapped | `GAP` | Rule 17 |
| Lab rate | A service life from a lab test | `GAP` | Rule 16 |
| Oil | Same oil after a large speed cut | `GAP` | Rule 19 |
| Friction | One table figure, no range | `DRIFT` | Rule 1 |

## Why

### Name the mechanism before the material

- **The advice:** read the surface and write the mechanism down before asking for quotes.
- **The reason:** the cures oppose each other. What stops scratching cracks under impact.
- **What others do, and why:** they go one grade harder, since every data sheet lists hardness.
- **What it costs:** an hour with a lens.
- **When to choose differently:** a cheap part with a known answer.

### Try it in your own machine

- **The advice:** side-by-side pairs, swapped, before a full change.
- **The reason:** feed, moisture and side can move wear more than the material does.
- **What others do, and why:** last year's set is free to compare with.
- **What it costs:** weeks.
- **When to choose differently:** a cheap, reversible change.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `frw-system` | Wear belongs to the system | [Chintha, Cambridge, 2020](https://www.phase-trans.msm.cam.ac.uk/2020/Apparao_Chintha_thesis.pdf) | "Wear resistance is a system property that depends on the conditions of the tribosystem." | 2026-12-29 | 2028-12-29 |
| `frw-ratio` | The 1.2 rule | [Chintha, Cambridge, 2020](https://www.phase-trans.msm.cam.ac.uk/2020/Apparao_Chintha_thesis.pdf) | "surface is scratched by an abrasive only when Ha ≥ 1.2 × Hs" | 2026-12-29 | 2028-12-29 |
| `frw-three` | Rolling grit wears less | [Chintha, Cambridge, 2020](https://www.phase-trans.msm.cam.ac.uk/2020/Apparao_Chintha_thesis.pdf) | "the wear rates are an order of magnitude less in three-body as opposed to two-body abrasion" | 2026-12-29 | 2028-12-29 |
| `frw-impact` | Impact breaks the hardness link | [Chintha, Cambridge, 2020](https://www.phase-trans.msm.cam.ac.uk/2020/Apparao_Chintha_thesis.pdf) | "which involves impact or gouging, correlates badly with hardness" | 2026-12-29 | 2028-12-29 |
| `frw-steel` | Dry; oleic acid (a). Light mineral oil (b) is 0.23, below it | [Marks' handbook, in NASA RP-1228, page 16](https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf) | "Hard steel on hard steel 0.78(1) 0.11(1,a)" | 2026-12-29 | 2028-12-29 |
| `frw-range` | All pairs, all lubricants | [NASA RP-1228, 1990, page 17](https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf) | "The coefficient of friction can vary from 0.04 to 1.10" | 2026-12-29 | 2028-12-29 |
| `frw-stick` | What stick-slip needs | [Elmer, 1997](https://arxiv.org/pdf/chao-dyn/9707004) | "Stick-slip motion requires a kinetic friction FK which is strictly less than the static one." | 2026-12-29 | 2028-12-29 |
| `frw-ductile` | Metal erodes at a glance | [NBSIR 78-1575, 1978](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir78-1575.pdf) | "exhibit a maximum in the erosion rate at an angle of impingement of approximately 20°" | 2026-12-29 | 2028-12-29 |
| `frw-brittle` | Ceramic erodes head-on | [NBSIR 78-1575, 1978](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir78-1575.pdf) | "the peak erosion loss occurs at around 90°" | 2026-12-29 | 2028-12-29 |
| `frw-speed` | Speed exponent | [NBSIR 78-1575, 1978](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir78-1575.pdf) | "variously measured as proportional to v 2 to v 3" | 2026-12-29 | 2028-12-29 |
| `frw-gall` | Hardness and galling | [NISTIR 89-4064, 1989](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir89-4064.pdf) | "Hardness and strength do not in general correlate with galling severity" | 2026-12-29 | 2028-12-29 |
| `frw-gallhard` | Hardening helps one steel | [NISTIR 89-4064, 1989](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir89-4064.pdf) | "hardening steels by heat treatment is an effective means of reducing the damage due to galling" | 2026-12-29 | 2028-12-29 |
| `frw-mixed` | Unlike pure metals | [NISTIR 89-4064, 1989](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir89-4064.pdf) | "mixed combinations gave less galling than self-mated ones" | 2026-12-29 | 2028-12-29 |
| `frw-fret` | Why oil doesn't stay | [Machinery Lubrication](https://machinerylubrication.com/Articles/Print/693?id=693) | "does not permit the contact area to be relubricated, serious localized wear can occur" | 2026-12-29 | 2028-12-29 |
| `frw-limit` | One bare steel at two hardnesses | [NASA, 1968](https://ntrs.nasa.gov/api/citations/19680011763/downloads/19680011763.pdf) | "the wear coefficient is constant up to a value of approximately one-third the indentation hardness" | 2026-12-29 | 2028-12-29 |
| `frw-lambda` | Full film, rolling contacts | [Hamrock and Dowson, NASA](https://ntrs.nasa.gov/api/citations/19830011888/downloads/19830011888.pdf) | "in the range 3 < A< 10" (A is lambda) | 2026-12-29 | 2028-12-29 |
| `frw-filter` | No filter, half life | [NASA TM-104350, 1991](https://ntrs.nasa.gov/api/citations/19910014199/downloads/19910014199.pdf) | "where no oil filtration is used catalog life be reduced 50 percent" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA and NIST reports | Archard, erosion, galling, films | US government |
| Chintha, Cambridge thesis, 2020 | Abrasion and hardness | Copyright; short quotes |
| The rest | Friction, fretting | Copyright; short quotes |

ASTM G65, G99 and G98 and the bearing makers' catalogs weren't read. The friction table was read
from the page picture. Rubber's behavior, grease, coatings, corrosion and reading surfaces are from
practice. No licensed or academic expert in the field has reviewed this.
