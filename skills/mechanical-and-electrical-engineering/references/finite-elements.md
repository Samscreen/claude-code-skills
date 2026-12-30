# Finite elements

Read this for setting up, checking or reading a finite-element (FE) simulation: elements,
restraints, contact, bolts, welds, mesh checks, buckling, vibration, heat, someone's report, and
free programs for Windows and Linux.

`statics-and-strength` says whether a stress can be believed. `fatigue-and-fracture` takes life,
`dynamics-and-vibration` shaking machines, and `numerical-methods` solvers. It builds on
`statics-and-strength`, and on matrices from `applied-mathematics`.

**A clean result isn't approval.** A lift, a pressure vessel, a building or anything that can fall
on someone needs its code and a licensed engineer.

## Rules

### The basics

- The part is cut into **elements** joined at **nodes**. The program solves stiffness × displacement
  = force for the node movements.
- **It finds displacement. Stress comes after,** from how displacement changes, so it's less
  accurate and settles later.
- By the principle of minimum potential energy, a coarse mesh is too stiff, if its elements are
  fully integrated and fit together.
- **Linear** elements have corner nodes only. **Quadratic** ones add mid-side nodes and can curve.
- **Integration points** are where an element works out stress.
- **Linear analysis** assumes small movement, elastic metal and contact that never changes.

### Choosing elements

1. **Match the element to the part, then use quadratic ones.** Four-node tetrahedra are far too
   stiff.

| Element | Good for | Stops when |
|---|---|---|
| Beam | Whole frames, length over 10 × depth if it counts shear | You need the stress in a joint |
| Shell | Plate and tube, thin beside its span | Thick parts, weld roots |
| Quadratic solid | Castings, machined blocks | Thin sheet: huge models |
| Linear solid, all integration points | Direct load, contact | Bending: it locks |
| Linear solid, one point | Crushing, impact | Few layers in bending: it hourglasses |

2. **Locking makes it too stiff, hourglassing too soft.** A locked element can't curve. An
   hourglassing one bends freely. Tip deflection over beam theory, measured here on a cantilever ten
   times as long as deep, square elements. Stretched to 3.3:1, one linear layer drops from 0.67 to
   0.19, eight from 0.99 to 0.93, and one quadratic layer only from 0.99 to 0.97.

| Element | 1 layer | 2 | 4 | 8 |
|---|---|---|---|---|
| Linear, all points | 0.67 | 0.89 | 0.97 | 0.99 |
| Linear, one point, no control | no resistance | 1.33 | 1.07 | 1.02 |
| Quadratic, reduced points | 0.99 | 1.00 | | |

3. **Ask where the stress was read.** A one-point element reports at its middle. With four layers in
   bending, the top one is read at three quarters of the way out, so 150 MPa on the plot means 190
   to 200 at the surface.

### Holding and loading

4. **Hold it as the real thing is held, and no more.** A fully fixed face stops the metal from
   shrinking sideways and makes a false peak at its edge. A part under balanced loads needs six
   restraints with no reaction.
5. **Spread loads the way the element wants them.** Pressure on a quadratic brick's face pulls
   *backward* at the corners: −1/12 of the total each, and +1/3 at each mid-side node (fact
   `fel-lump`). Apply a pressure and let the program divide it.
6. **Mirror planes hide failures.** Half a model can't buckle or shake in a shape that isn't
   mirrored (fact `fel-half`). Cut it only for static runs with a mirrored load, or run the half
   twice, once with a mirror and once with an antisymmetric plane, and take the lower factor.
7. **Use one unit set and prove it with weight.** With mm, N and MPa, steel's density is 7.85 × 10⁻⁹
   tonne/mm³. Entered in kg, every frequency comes out 31.6 times too low.

### Contact, bolts and welds

8. **"Bonded" is glue.** It carries tension and never slips or opens, and two big CAD programs
   assume it, even at bolts (facts `fel-bonded` and `fel-bolted`). List every contact and what it
   can do that the real joint can't.
9. **Contact is a stiff spring.** Too soft and parts sink, too stiff and it fails. Check the
   penetration in millimeters.
10. **A bolt needs its preload,** at both ends of the scatter in `statics-and-strength`. Take its
    force and moment from the model and check the bolt by hand.
11. **For a weld, read stress a set distance away.** The usual hot-spot method reads the surface at
    0.4 and 1.0 plate thicknesses from the toe and extends the line to it (fact `fel-hotspot`), on a
    fine mesh. A coarse one uses 0.5 and 1.5, and a weld on a plate's edge has its own points. Use
    that method's fatigue curve. It misses root cracks.

### Mesh and stress plots

12. **Refine until the number you'll use stops moving:** three meshes, each half the last, in the
    area that matters. At a sharp corner it never stops: see `statics-and-strength`.
13. **Look at stress with averaging off.** Raw values jump between elements, and a big jump means
    the mesh is too coarse there. Never average across a change of thickness or material.

### Beyond a linear static run

14. **Check the assumption after the run.** A flat plate whose edges can't pull in starts to act as
    a membrane (fact `fel-membrane`). Bent by half its thickness, the linear run already says 36%
    too much, by my own solution.
15. **A buckling factor multiplies every load in that step** (fact `fel-scaled`), the dead weight
    too. At 1.6 on 40 kN dead and 10 live, the live load alone can grow 4 times. It ignores yield,
    so check stress too. Real parts are bent, and shells fail far below it: use a knockdown factor,
    or a nonlinear run with a bent start.
16. **For shaking at the base, count the mass your modes carry.** NASA's goal for typical spacecraft
    is over 90% in each direction (fact `fel-mass`). **For a force on the part, that count proves
    nothing** (fact `fel-force`): keep modes well past the highest forcing frequency, and check that
    a near-steady load gives the static answer. Either way add the static correction for modes left
    out, and measure damping, which sets the peak.
17. **Heat makes stress in three ways:** a restraint, an uneven temperature, and two metals joined.
    Only an even rise in one free metal makes none. Steel warmed 50 °C and held: 120 MPa as a bar,
    171 as a sheet, 300 as a block held all round. A free slab 50 °C hotter in the middle than at
    its faces: 114 of tension at the faces.

### Proving it

18. **Balanced reactions prove little.** They balance on a mesh that's 33% wrong (the code below).
    Also check weight, a hand sum of deflection, and that an even temperature rise or a rigid move
    makes no stress in it, unheld and all one material.
19. **Keep two questions apart.** Verification: are the equations solved right? Validation: is it
    the real world, for this use (fact `fel-valid`)? Only a measurement answers that.

**Reading someone's report,** ask for units, material, loads and their source, a picture of
restraints and contacts, element type and layers, three meshes for the reported number, reactions,
one hand check, and what was left out. **A simulation built into a CAD program** makes choices for
you, so write each one down: rule 8's bonding, averaged stress plots (fact `fel-jump`), and a draft
mesh with no mid-side nodes. Its factor of safety compares stress with a limit somebody picked, so
ask which. It doesn't cover buckling or fatigue.

### Free programs

| Program | Current, checked 2026-12-29 | Where it runs |
|---|---|---|
| CalculiX, solver | 2.24 (fact `fel-ccx`) | Linux; Windows build linked from its page |
| PrePoMax, front end for CalculiX | 3.0.0 (fact `fel-prepomax`) | Windows |
| FreeCAD, CAD with an FE workbench | 26.3 (fact `fel-freecad`) | Both |
| code_aster, solver | 18.2.2 (fact `fel-aster`) | Linux; Windows by its own guide |

At work, ask who approves software. Run a known answer first.

### Worked examples

Solved two ways, with made-up numbers.

- **A plate twice as long as wide,** all edges hinged, squeezed along its length. The buckling
  factor is 4.00, in two half waves. A half model gives **4.69, 17% too strong.**
- **A 1 m square, 3 mm steel cover** at 5 kPa, edges held in. The linear run says 41 mm. With
  stretching counted it's **5.7 mm**.

A working element code that reaches the known answer:

```python
import numpy as np


def tip_ratio(nx, ny, quadratic):
    """Tip deflection over beam theory: steel, 1000 x 100 x 1 mm, plane stress."""
    e, nu, length, depth, load = 200e3, 0.3, 1000.0, 100.0, 100.0  # N, mm, MPa
    a, b = length / nx, depth / ny
    corner = square = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    power = [(0, 0), (1, 0), (0, 1), (1, 1)]
    if quadratic:
        corner = square + [(0, -1), (1, 0), (0, 1), (-1, 0)]
        power += [(2, 0), (0, 2), (2, 1), (1, 2)]
    shape = np.linalg.inv([[x**p * y**q for p, q in power] for x, y in corner])
    d = e / (1 - nu**2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]])
    n = len(corner)
    ke = np.zeros((2 * n, 2 * n))
    for x, y in np.array(square) / 3**0.5:  # integration points
        dx = [p * x ** max(p - 1, 0) * y**q for p, q in power] @ shape * 2 / a
        dy = [q * x**p * y ** max(q - 1, 0) for p, q in power] @ shape * 2 / b
        s = np.zeros((3, 2 * n))
        s[0, ::2], s[1, 1::2], s[2, ::2], s[2, 1::2] = dx, dy, dy, dx
        ke += s.T @ d @ s * a * b / 4
    ids, cells = {}, []
    for i in range(nx):
        for j in range(ny):
            at = [(2 * i + 1 + x, 2 * j + 1 + y) for x, y in corner]
            cells.append([ids.setdefault(p, len(ids)) for p in at])
    k = np.zeros((2 * len(ids), 2 * len(ids)))
    for cell in cells:
        dof = [2 * m + c for m in cell for c in (0, 1)]
        k[np.ix_(dof, dof)] += ke
    free = [2 * m + c for (x, _), m in ids.items() if x > 0 for c in (0, 1)]
    f, u = np.zeros(len(k)), np.zeros(len(k))
    f[[2 * ids[2 * nx, 0] + 1, 2 * ids[2 * nx, 2 * ny] + 1]] = load / 2
    u[free] = np.linalg.solve(k[np.ix_(free, free)], f[free])
    held = [2 * m + 1 for (x, _), m in ids.items() if x == 0]
    assert abs((k @ u)[held].sum() + load) < 1e-6 * load  # balances on every mesh
    bend = load * length**3 / (3 * e * depth**3 / 12)
    shear = 1.2 * load * length / (e / 2 / (1 + nu) * depth)
    return f @ u / load / (bend + shear)


assert round(tip_ratio(10, 1, False), 2) == 0.67  # balanced, and 33% wrong
assert round(tip_ratio(40, 4, False), 2) == 0.97
assert tip_ratio(20, 2, True) > 0.995
```

## Mistakes

- **Shells drawn on the outside face.** Use the middle.
- **A shell joined to a solid at one line of nodes.** It's a hinge.
- **A maximum on a restraint or point load.** Read elsewhere.
- **Frequencies near zero ignored.** An unheld model has six. Any more, or any on a held one, mean
  something isn't attached.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Element | Linear tetrahedra, or one linear layer in bending | `BLOCKER` | Rules 1 and 2 |
| Mesh | One mesh behind a reported number | `BLOCKER` | Rule 12 |
| Contact | Bonded by default, not listed | `BLOCKER` | Rule 8 |
| Stability | Thin part squeezed, no buckling run | `BLOCKER` | Rule 15 |
| Proof | No hand check or test | `GAP` | Rules 18 and 19 |
| Record | No version, element or units | `DRIFT` | The report list |

## Why

### Check by hand before believing it

- **The advice:** one sum on paper for deflection, before opening the stress plot.
- **The reason:** a wrong unit, restraint or contact gives a smooth picture and balanced reactions.
- **What others do, and why:** they refine the mesh: that's a button.
- **What it costs:** ten minutes.
- **When to choose differently:** no simple case is close. Measure instead.

### Quadratic elements first

- **The advice:** pay for mid-side nodes.
- **The reason:** one layer was within 1% here. Linear took eight.
- **What others do, and why:** linear runs fast, and suits impact and rough contact.
- **What it costs:** a slower run.
- **When to choose differently:** those cases, in several layers.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fel-lump` | Corners pull back | [CalculiX manual 2.24](https://www.dhondt.de/ccx_2.24.pdf) | "tensile forces in the vertex nodes" | 2026-12-29 | 2028-12-29 |
| `fel-half` | The two-wave shape | [MIT 2.080J text, 2013](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/2_080j_f13_coursetextbook.pdf) | "kc = 4 occurs when there are two half waves along the length" | 2026-12-29 | 2028-12-29 |
| `fel-hotspot` | Two reading points | [Fatigue study, 2020](https://arxiv.org/pdf/2006.10151) | "at 0.4 and 1.0 times the plate thickness" | 2026-12-29 | 2028-12-29 |
| `fel-jump` | Averaged by default at nodes | [SOLIDWORKS help, 2018](https://help.solidworks.com/2018/english/solidworks/cworks/c_node_values_versus_element_values.htm) | "the program averages the stress values from all adjacent elements" | 2026-12-29 | 2028-12-29 |
| `fel-bonded` | Bonded by default | [SOLIDWORKS help, 2027](https://help.solidworks.com/2027/english/simtutorialonline/c_Global_Contact.htm) | "The global contact condition is set to bonded by default." | 2026-12-29 | 2027-12-29 |
| `fel-bolted` | Bolted parts | [Fusion help](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/SIM-ADD-BOLT-CONNECTOR.htm) | "automatically applied contact is Bonded, in most cases the contact between bodies held together by bolts should be Separation" | 2026-12-29 | 2027-12-29 |
| `fel-membrane` | Only when edges are held | [MIT 2.080J text, 2013](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/2_080j_f13_coursetextbook.pdf) | "bending to membrane action is only present for axially restrained beams" | 2026-12-29 | 2028-12-29 |
| `fel-scaled` | What the factor scales | [CalculiX manual 2.24](https://www.dhondt.de/ccx_2.24.pdf) | "only the load specified within the buckling step is scaled" | 2026-12-29 | 2028-12-29 |
| `fel-mass` | Mass in the modes | [NASA-STD-5002B, 2026](https://standards.nasa.gov/system/files/tmp/Final%20Approved%20NASA-STD-5002_REV%20B%20-%2003-10-2026.pdf) | "often above 80 percent, with a goal of being greater than 90 percent" | 2026-12-29 | 2028-12-29 |
| `fel-force` | A force on the part | [Irvine, Effective modal mass, 2026](https://blog.vibrationdata.com/wp-content/uploads/2026/02/ModalMass_revK.pdf) | "strong spatial correlation with the applied force distribution" | 2026-12-29 | 2028-12-29 |
| `fel-valid` | Validation | [NASA-STD-7009B, 2024](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) | "accurate representation of the real world from the perspective of the intended uses of the M&S" | 2026-12-29 | 2028-12-29 |
| `fel-ccx` | CalculiX | [Project page](https://www.dhondt.de/) | "Version 2.24 of CalculiX is available!" | 2026-12-29 | 2027-12-29 |
| `fel-prepomax` | PrePoMax | [Downloads](https://prepomax.fs.um.si/downloads/) | "PrePoMax version v3.0.0 – 2nd November 2026" | 2026-12-29 | 2027-12-29 |
| `fel-freecad` | FreeCAD | [Downloads](https://www.freecad.org/downloads.php) | "Download 26.3" | 2026-12-29 | 2027-12-29 |
| `fel-aster` | code_aster | [Its tags](https://gitlab.com/codeaster/src/-/tags) | "18.2.2" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| CalculiX manual and page | Elements, buckling, version | GPL program; short quotes |
| NASA standards | Checks and modes | US government |
| MIT's course text | Plates | CC BY-NC-SA |
| SOLIDWORKS and Fusion help | CAD defaults, averaging | Copyrighted, short quotes |

The element table, tetrahedra, rules 4, 9 and 12, the yield limit in rule 15, and most mistakes are
from memory. ASME's V&V standards and the IIW weld guide are sold and weren't read. No licensed or
academic expert has reviewed this.
