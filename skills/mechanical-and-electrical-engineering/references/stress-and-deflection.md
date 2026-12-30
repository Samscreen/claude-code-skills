# Stress and deflection

Read this for the stress inside a part and how far it moves: a shaft, bent bracket, frame rail with
a hole, tube that kinks, panel that pops, open channel that twists, pressure wall, or a strain
gauge that disagrees with the sum.

`statics-and-strength` has beams, torsion of round bars, columns and thin pressure walls.
`trusses-frames-and-structures` finds each member's load and beams that roll over,
`finite-elements` checks a model, `machine-design` sizes shafts and keys, `fatigue-and-fracture`
takes repeated load and cracks. It builds on `statics-and-strength`, and on calculus from
`applied-mathematics`.

**Some of this must be signed before it's used.** Pressure vessels, lifting gear, vehicle frames,
buildings and anything held over people go by a code, and a licensed engineer, the maker or a
certified inspector. The sums here find the question, not the permission.

## Rules

### The basics

- **Stress** is force over area, inside. **Strain** is stretch over length. A gauge reads strain,
  never stress.
- Every point has **principal directions**, where only pull or push acts. **Mohr's circle** finds
  them: center σ/2, radius √((σ/2)² + τ²), for one stress σ with shear τ.
- **Ductile** metal yields by von Mises stress. **Brittle** iron cracks across the biggest pull.
- Superposition (adding stresses) stops at yield, contact or buckling.

### What to measure first

| Measure or ask | Why |
|---|---|
| Wall thickness; dents and waves | Strength in bending goes with its square, stiffness its cube |
| Where the load's line passes, against the section | Off the shear center, it twists |
| Holes, notches, welds: size and distance from the edge | The flange works, the middle rests |
| How far it moves under a known weight | Checks the whole sum at once |

### Pick the method, and know where it stops

| Method | Use it for | Stops when |
|---|---|---|
| Beam formula Mc/I | Long, straight, thick walls | Within a depth of loads and holes; sharp curves; **squeezed flange free to move sideways** (`trusses-frames-and-structures`) |
| Shear flow T/(2At) | Closed thin tubes | A slit: strength and stiffness collapse |
| Curved-beam formula | Hooks, tight bends | Thin wide flanges: they fold in |
| Small-deflection plate | Movement under half the thickness | Past that it stiffens by stretching |
| Lamé's equations | Pressure walls over a tenth of the inside radius | Yield at the bore |

1. **Ask which way it fails before how strong it is:** yield, buckle, roll over, twist, crush under
   the load, or crack. Thin parts seldom reach yield first.
2. **Put holes where bending is small.** At mid-depth, not in a flange.
3. **A curved part carries more inside.** Straight-beam stress × 1.52 with an inside radius of half
   the thickness, 1.29 at one, 1.15 at two, 1.08 at four.
4. **Load an open section through its shear center, or close it.** A channel's is outside, behind
   its web. There it bends without twisting (fact `sad-center`).
5. **A hole triples stress at its edge, whatever its size** (fact `sad-hole`), and is gone within
   about three diameters. A slot across the load is worse: about 1 + 2√(a/ρ), by Inglis's solution,
   a half its length and ρ its end radius. Ten times as long as wide with round ends, that's 7. A
   square corner has no limit.
6. **Peaks matter differently.** One steady pull on ductile metal: use the net area. Repeated load,
   brittle or cold metal: use the peak, and go to `fatigue-and-fracture`.
7. **Limit movement separately.** Building codes set limits by use, such as span/360. A machine's
   limit comes from its gaps: gear mesh, seal lip, belt line.
8. **Metal holds stress with no load on it.** Uneven yielding leaves it (fact `sad-residual`):
   bending, welding, flame cutting. It helps buckling and cracking along.

### Jobs

**A hole in a frame rail.** Truck channel 10¼ × 3½ × 5/16 in: I = 77.2 in⁴, S = 15.1 in³.

- *Who says yes, first:* the truck's maker, in its body-builder guide. One bars holes in the
  flanges (fact `sad-flange`), except at the end of the rail. It says none over 19 mm in one place
  (fact `sad-size`) and 16.7 (21/32 in) in another: use the smaller. A flange already drilled goes
  to the maker or an engineer, since the road's repeated load cracks it: don't weld it shut.
- A ¾ in hole in the flange takes 12% of its section modulus, and its edge sees about three times
  the highest stress in the rail. The same hole at mid-depth takes 0.01%. Its edge peaks near 0.15
  of the flange stress from bending, plus about four times the web's shear stress: so not beside a
  spring hanger or cross member.

**A bent bracket.** 10 mm plate, 50 wide, inside radius 5, 1 kN held 80 mm out.

- *Two ways:* straight formula 96 MPa, times 1.52 is 146 inside the bend. Summing layer by layer
  also gives 146. That's all a 250 MPa plate is allowed, over 1.67.
- *And* cold bending leaves **pull** on the inside surface after it springs back, up to about half
  of yield. A tested plate showed that pattern (fact `sad-bend`). So a load that opens the bend
  adds to it.
- *Build:* larger radius, a gusset or thicker plate. If the load repeats, it cracks there first:
  `fatigue-and-fracture`.

**A panel that pops.** 3 mm steel skin on a 1 m square frame bay, supported at its edges.

- It buckles at 6.5 MPa pushed one way, 3.3 pushed both ways: 1 to 3% of yield. Held by a cooler
  frame, it gets there **1 to 3 °C** warmer. Weld shrinkage does it too.
- *Check:* press it: one that snaps through and back has buckled. Shade it: does it go flat?
- *Build:* a stiffener along the push, halving the width, gives four times the stress; across it,
  1.6. It must be stiff enough to stay straight. Buckled plate still carries load along its edges
  (fact `sad-post`), so on a cover a wave may be looks. In a wall that braces the frame, or a box
  or beam that carries load, stop and have it checked.

**A channel that twists.** 200 × 65 × 8 × 6 mm, 1.2 m cantilever, 5 kN at the web.

- *Sign-off first:* an engineer, if anything hangs from it over people.
- Bending gives 47 MPa. The shear center is 22 mm from the web, so there's 112 N·m of twist too.
  The free-twist formula says 2.9°; with the wall holding its end flat, 1.4°.
- That holding costs stress (warping). 27 MPa adds at the web corner, 74 in all. At the flange's
  free edge its 48 cancels the bending. In thin open sections it can be the main stress (fact
  `sad-warp`). It governs here: a model of this arm rolls over at 51 kN·m, against 6.
- *Check:* hang a small weight and lay a level across the flanges, web side, then moved outward: at
  the shear center it stays level.
- *Build:* close it with a plate, use a tube, or pair two channels back to back.

**A gauge that disagrees.** Closed tank, 1 m diameter, 5 mm wall, 0.8 MPa. The gauge around it
reads 340 microstrain. Times 200 GPa is 68 MPa, but the hoop sum says 80.

- Nothing's wrong. The wall is pulled lengthwise at 40 too, so strain is (80 − 0.3 × 40)/200,000 =
  340 × 10⁻⁶.
- *Two ways:* with a second gauge along the tank (80 microstrain), 200,000/0.91 × (340 + 0.3 × 80)
  × 10⁻⁶ = 80 MPa, by the two-way form of Hooke's law (fact `sad-hooke`).
- *Build:* two gauges when you know the directions, three when you don't (fact `sad-rosette`). If
  its unloaded zero moved, suspect yield, glue or temperature.

**A tube that kinks.** 50 × 50 × 2 mm, 317 MPa, on a 400 mm span, with a 10 mm square lug on the
middle of its top face.

- *Method:* M/S can't see it. The face folds along **yield lines** (fact `sad-face`): F =
  Fy·t²(2η/(1 − β) + 4/√(1 − β)), with β and η the lug's width and length over the tube's width.
  Side walls have checks of their own.
- *Sign-off first:* an engineer, if it lifts or holds people.
- *Number:* bending would allow about 12 kN. The face folds at 6.3; over 1.5 that's 4.2. Bending
  also squeezes that face, and it then holds less (fact `sad-squeeze`): times 1.3 − 0.4U/β, U the
  bending stress over 0.6 of yield, leaves **3.1**. The 1.5 and the cut are from memory: check the
  code book.
- *Build:* put the load into the side walls or right round the tube, never the middle of one face:
  a saddle, plug or full-width pad.

### Shaft, and a script

A 40 mm shaft with 250 N·m bending and 300 of torque: σ = 39.8, τ = 23.9 MPa. Mohr's circle and a
matrix agree: 51 MPa of pull, 57 by von Mises. **That's yield only.** Turning reverses the bending
every turn, and shafts crack at a keyway or shoulder: `machine-design` sizes them.

```python
from math import pi, hypot, sqrt
import numpy as np
d, M, T = 40, 250e3, 300e3                     # mm, N mm
s, t = 32*M/(pi*d**3), 16*T/(pi*d**3)
top = s/2 + hypot(s/2, t)                      # Mohr's circle
assert abs(top - np.linalg.eigvalsh([[s, t], [t, 0]])[1]) < 1e-9
assert abs(top - 51.0) < 0.1 and abs(sqrt(s*s + 3*t*t) - 57.4) < 0.1  # von Mises
Fy, w, beta, eta = 317, 2, 0.2, 0.2              # lug on the middle of a tube's face
folds = Fy*w*w*(2*eta/(1 - beta) + 4/sqrt(1 - beta))/1e3
assert abs(folds - 6.3) < 0.05 and folds/1.5 < 4.3
```

### Pressure walls

9. **Thick walls peak at the bore.** 20 mm bore, 40 outside, 100 MPa: thin formula 100, Lamé 167
   (fact `sad-bore`). The bore is also pushed at 100, so by von Mises it's working at 230: check
   that against yield. Pressure that cycles cracks it from there. A small hole at a spinning disc's
   center doubles its peak too.

### When it goes wrong

| Symptom | Likely causes | The test that tells them apart |
|---|---|---|
| Bends more than the sum | Loose ends; shear; thin wall | Dial gauges at the supports too |
| Wavy flange or skin | Buckling; weld shrinkage | Unload: a wave that stays is weld or yield |
| Crack at a bend | Tight bend; grain; repeated load | Start at the inside, or outside? Beach marks? |
| Twists under straight load | Off the shear center; a slit tube | Move the load sideways and watch the level |
| Gauge off by 10 to 30% | Two-way stress; angle; drift | Second gauge at 90°, then a known load |

**Second checks:** units; reactions; deflection by a second method; does twice the wall do what it
should; would it buckle, crush or crack before it yields?

## Mistakes

- Mc/I at a corner, a hole or a weld, or on a beam whose flange is free.
- Raising the steel grade to cure sag: stiffness is the same.
- Slitting a tube to pass a cable.
- Heating or hammering a bent frame straight.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Holes in flanges | Any not on the maker's drawing | BLOCKER | Stop use; maker or engineer |
| Pressure part | Dent, patch, thinning, no code | BLOCKER | Certified inspector |
| Thin parts | Yield checked, buckling not | BLOCKER if it holds a load | Check panel, flange, tube wall |
| Tube face | Load on it with no saddle, plate or wall check | GAP; BLOCKER if it lifts | Saddle or plate; engineer |
| Open sections | Load off the shear center | DRIFT if stiff enough, else GAP | Close it, or move the load |

## Why

### Failure mode first

- **The advice:** choose how it fails, then the formula.
- **The reason:** the panel above buckles at a few hundredths of yield.
- **What others do, and why:** compare stress with yield, since programs print it in color.
- **What it costs:** three or four sums for one.
- **When to choose differently:** thick, short, steady-loaded parts.

### Measure movement

- **The advice:** hang a known weight and read a dial gauge.
- **The reason:** one reading tests supports, wall and stiffness together.
- **What others do, and why:** refine the model, which stops no machine.
- **What it costs:** an hour. Stay below the rated load, nobody under it.
- **When to choose differently:** brittle or cracked parts: don't load them.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sad-center` | Load line for no twist | [NASA manual, vol. 1](https://ntrs.nasa.gov/api/citations/19760071125/downloads/19760071125.pdf) | "force must pass if the member is to bend without twisting" | 2026-12-30 | 2028-12-30 |
| `sad-hole` | Any round hole: 3 | [MIT notes](https://web.mit.edu/course/3/3.11/www/modules/airy.pdf) | "any hole, no matter how small, increases the local stresses near the hole by a factor of three" | 2026-12-30 | 2028-12-30 |
| `sad-residual` | Yielding leaves stress | [MIT notes](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) | "internal stresses that remain even after the external loads are removed" | 2026-12-30 | 2028-12-30 |
| `sad-flange` | No flange holes | [Volvo Trucks, section 7](https://www.volvotrucks.us/media/vtna/files/shared/body-builder/manuals/2025/section-7.pdf) | "Do not drill holes in the frame rail flanges." | 2026-12-30 | 2027-12-30 |
| `sad-size` | Largest hole allowed | [Volvo Trucks, section 7](https://www.volvotrucks.us/media/vtna/files/shared/body-builder/manuals/2025/section-7.pdf) | "No holes are allowed with a diameter greater than 19 mm (0.75 in.)." | 2026-12-30 | 2027-12-30 |
| `sad-bend` | Stress left in bent plate | [Materials Science journal, Japan](https://www.jstage.jst.go.jp/article/jsms/70/5/70_353/_article/-char/en) | "A typical compressive-tensile-compressive-tensile residual stress pattern in the tangential direction in the bent plate was confirmed." | 2026-12-30 | 2028-12-30 |
| `sad-post` | Buckled plate still works | [MIT 2.080J](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/2_080j_f13_coursetextbook.pdf) | "the plate continues to carry additional load with a reduced stiffness" | 2026-12-30 | 2028-12-30 |
| `sad-face` | Tube walls fold along yield lines | [Steel Tube Institute](https://steeltubeinstitute.org/wp-content/uploads/2020/09/HSS_Article_SquareRectangular_HSSMomentConnections_0916_060120.pdf) | "can be derived from yield line theory" | 2026-12-30 | 2028-12-30 |
| `sad-squeeze` | Squeezed face holds less | [Steel Tube Institute notes](https://steeltubeinstitute.org/wp-content/uploads/2025/06/HSS_Connex_User_Notes_v2.1.pdf) | "less than or equal to unity if the chord connecting surface is in compression" | 2026-12-30 | 2028-12-30 |
| `sad-bore` | Lamé at the bore | [University of Washington](https://courses.washington.edu/me354a/Thick%20Walled%20Cylinders.pdf) | "The maximum magnitude of shear stress also occurs at the inside surface" | 2026-12-30 | 2028-12-30 |
| `sad-warp` | Warping can lead | [NASA manual, vol. 2](https://ntrs.nasa.gov/api/citations/19760071126/downloads/19760071126.pdf) | "diminish very slowly from their points of application and may constitute the primary stress system" | 2026-12-30 | 2028-12-30 |
| `sad-hooke` | Strain to stress, two ways | [Micro-Measurements TN-515](https://intertechnology.com/Vishay/pdfs/TechNotes_TechTips/TN-515.pdf) | "the biaxial form of Hooke’s law can be used to convert" | 2026-12-30 | 2028-12-30 |
| `sad-rosette` | Three gauges, unknown directions | [Micro-Measurements TN-515](https://intertechnology.com/Vishay/pdfs/TechNotes_TechTips/TN-515.pdf) | "three independent strain measurements (in different directions) are required" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| MIT course notes | Holes, residual stress, buckled plates | Creative Commons, noncommercial |
| NASA's structures manual | Shear center, warping, plates | US government work |
| A truck maker's body guide | Frame holes | All rights reserved, quoted briefly |
| A gauge maker's note (a distributor's copy), a Japanese journal, a tube makers' institute, the University of Washington | Rosettes, bent plate, tube face, thick walls | Quoted briefly |

The building, steel and pressure codes weren't read. The spring-back figure is a hand derivation
for metal that doesn't harden. No licensed or academic expert has reviewed this.
