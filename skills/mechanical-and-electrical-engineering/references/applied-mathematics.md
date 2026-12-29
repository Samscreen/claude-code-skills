# Applied mathematics

Read this for the math under an engineering problem: angles and shapes in three dimensions,
rotations, vector and multivariable calculus, matrices, fitting a curve or circle, optimizing,
integrating, and answers a library got wrong.

`differential-equations` takes anything that changes over time or through a solid,
`engineering-calculations` units and uncertainty, and `small-data-statistics` in `data` samples and
tests. The rules assume you've done the coursework. They say which tool fits, and how correct math
gives a wrong number.

## Rules

1. **State the problem in symbols and units before any code:** what's known, what's wanted, what's
   assumed.
2. **`success=True` means a stopping test was met, not that the answer is right.** Start again from
   a second guess, and try a case you can do by hand.
3. **Compute it a second way** from another branch of math. The same formula in two programs is one
   check.

### Which math

| Problem | Reach for | Watch |
|---|---|---|
| Angles between plates, a part turned in space | Vectors: dot for angle, cross for normal | Rules 4 to 6 |
| Flow out of a volume, circulation | Divergence and Stokes' theorems | In cylinders the volume element is r dr dθ dz |
| Best size under limits | Lagrange multipliers by hand, a constrained solver by code | Rule 11 |
| Shape or path that's best over its whole length | Calculus of variations | It gives a differential equation |
| Repeating signals and loads | Fourier series | Ringing beside a jump |
| Linear systems switched on | Laplace transform | Linear only |
| Natural frequencies, principal stress | Eigenvalues | Rule 9 |
| Near a known point | Taylor series, with the next term as the error | Its range |

### Shapes and rotations

4. **Name the frame, the order and the kind of rotation.** The same three angles about fixed axes
   and about moving ones point a tool more than 40° apart in the example. In SciPy only the letters'
   case tells them apart (fact `apm-case`). SciPy's quaternions put the scalar last (fact
   `apm-scalar`).
5. **Take an angle from `atan2`,** of the cross product's length and the dot product. Arccosine
   loses small angles; arcsine can't tell 80° from 100°.
6. **At a middle angle of 90° the three angles stop being unique** (fact `apm-lock`), or at 0° and
   180° for the Z-Y-Z sets some robots use. The pose is right and the numbers look wrong. Compare
   matrices.
7. **A corner between two sloped plates isn't 90°.** For walls sloped A and B from horizontal and
   square in plan: cos(inside angle) = −cos A cos B, and cot²(valley) = cot² A + cot² B. The valley
   is always flatter than either wall, and material sticks there first.
8. **Know which surfaces unroll.** Cylinders, cones and a standard square-to-round (four flat
   triangles and four quarter cones) have an exact flat pattern. A warped one doesn't. The shop's
   triangles come close to either (fact `apm-warp`), from true lengths and not lengths read off a
   view. **Lay out on the neutral axis:** a rolled shell's blank is π times the mean diameter. On
   the inside diameter a ¼ in. shell comes out 0.79 in. short.

### Fitting and matrices

9. **Look at the condition number first.** Digits left are about 16 minus its power of ten. Subtract
   the mean from x and scale it: raw years in a fourth-degree fit went from 10²³ to 17, and NumPy
   gave no warning. Symmetric solvers don't check symmetry (fact `apm-symmetric`).
10. **Least squares: use `lstsq`, never the normal equations,** which square the condition number.
    **Give `curve_fit` a starting guess:** it starts every value at 1 (fact `apm-ones`). Set
    `absolute_sigma=True` when your errors have units (fact `apm-sigma`). Plot what's left over, and
    never trust a fit outside its data.
11. **Scale the variables before optimizing.** With inches near 0.25 beside pounds near 40,000, one
    solver stopped at its starting value and reported success. Restart from three places.
12. **A short arc can't tell you its radius.** The bow is the only information, and a simple fit is
    biased small (fact `apm-arc`). Measure a longer arc.
13. **Integrate a spike by itself.** An adaptive integrator returned zero, with zero error, for a
    narrow pulse. Split the range on both sides of it (fact `apm-quad`).
14. **Don't subtract nearly equal rounded numbers** (fact `apm-cancel`). Rearrange. For a slope from
    a function, step about 10⁻⁵ of the scale each way.

### Worked examples

Each was solved two ways. The numbers are made up.

- **An offset hopper,** 60 × 48 in. down to 12 × 12 in 40 in., outlet moved 9 in. toward a short
  side. Walls slope 65.8°, 69.4° and 50.5°. The worst corner's plates meet at 105.1°, so bend
  **74.9°** from flat, and its valley is **46.8°**. A liner that needs 50° passes on every wall and
  fails in the valley.
- **Angles 12°, −35°, 70°** read about fixed axes by one controller and moving ones by the next: the
  tool axis is **42.1°** off, and the end of an 8 in. tool **5.7 in.** away. Both poses look legal.
- **Seven probe points on a 24 in. chord** of a rolled shell, each good to 0.010 in.: radius **59.7
  in., give or take 1**. Printing 59.73 claims what the arc can't tell.

The corner of two sloped walls, to adapt:

```python
import math


def corner(slope_a, slope_b):
    """Slopes in degrees from horizontal, walls square to each other in plan."""
    a, b = math.radians(slope_a), math.radians(slope_b)
    inside = math.degrees(math.acos(-math.cos(a) * math.cos(b)))
    valley = math.degrees(math.atan(1 / math.hypot(1 / math.tan(a), 1 / math.tan(b))))
    return 180 - inside, valley  # brake bend from flat, valley slope


assert [round(v, 1) for v in corner(90, 90)] == [90.0, 90.0]
assert [round(v, 1) for v in corner(65.77, 50.48)] == [74.9, 46.8]
```

### Second checks

- A rotation matrix times its transpose is the identity, and its determinant is +1. −1 is a mirror
  image.
- Turn one axis and see where it lands before using all three angles.
- A flat pattern's area equals the surface's; its long edge equals π times the mean diameter.
- Drop one point and fit again. If the answer moves more than its error, the error is wrong.

## Mistakes

- **Rotations added, or done in the other order.** They don't commute.
- **A table of points turned by `P @ M`.** For points in rows it's `P @ M.T`; the other turns
  backward.
- **Quaternions averaged as numbers.** q and −q are the same turn, and cancel.
- **Shear strain put in a tensor at full size.** Halve it.
- **Products of inertia from two programs** with opposite signs. Test on a shape you know.
- **A miter setting read as the bend.** Say which angle, from what, on the drawing.
- **R² near 1 taken as proof.** It says nothing about outside the data.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Rotation | Angles with no frame, order or kind | `BLOCKER` | Rule 4 |
| Solver | Success accepted from one start | `BLOCKER` | Rules 2 and 11 |
| Conditioning | A fit on raw years or absolute temperature | `GAP` | Rule 9 |
| Radius | More digits than the arc can give | `GAP` | Rule 12 |
| Valley | A chute checked on its walls only | `BLOCKER` | Rule 7 |

## Why

### A second method, not a second run

- **The advice:** geometry against algebra, a series against numbers.
- **The reason:** a wrong setup gives the same wrong answer every time, to fifteen digits.
- **What others do, and why:** they rerun it in another program, which does catch typing slips.
- **What it costs:** often as long as the first.
- **When to choose differently:** a shape or formula that's been built and measured before.

### Name the convention

- **The advice:** write "moving Z, Y, X, degrees" beside the numbers.
- **The reason:** both readings give a legal pose, so nothing fails until metal meets metal.
- **What others do, and why:** each maker documents its own and assumes it.
- **What it costs:** a line.
- **When to choose differently:** send the matrix instead, which has only one reading once rows and
  columns are agreed.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `apm-case` | Capitals turn with the part | [SciPy, `Rotation.from_euler`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_euler.html) | "belonging to the set {‘X’, ‘Y’, ‘Z’} for intrinsic rotations, or {‘x’, ‘y’, ‘z’} for extrinsic rotations" | 2026-12-29 | 2027-12-29 |
| `apm-scalar` | Scalar last | [SciPy, `Rotation.from_quat`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_quat.html) | "By default, it is False and the scalar-last order is assumed." | 2026-12-29 | 2027-12-29 |
| `apm-lock` | What it does at 90° | [SciPy, `Rotation.as_euler`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.as_euler.html) | "and the third angle is set to zero." | 2026-12-29 | 2027-12-29 |
| `apm-warp` | Triangles estimate a warped surface | [Navy, *Steelworker*, vol. 2](https://everyspec.com/USN/NAVEDTRA/NAVEDTRA_14251_VOLUME-2_NOV1996_18386/) | "it is the only method by which the developments of warped surfaces may be estimated" | 2026-12-29 | 2028-12-29 |
| `apm-symmetric` | It won't tell you | [SciPy, `eigh`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.eigh.html) | "no error will be reported but results will be wrong" | 2026-12-29 | 2027-12-29 |
| `apm-ones` | The default start | [SciPy, `curve_fit`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html) | "If None, then the initial values will all be 1" | 2026-12-29 | 2027-12-29 |
| `apm-sigma` | Your errors, rescaled | [SciPy, `curve_fit`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html) | "If False (default), only the relative magnitudes of the sigma values matter." | 2026-12-29 | 2027-12-29 |
| `apm-arc` | Short arcs come out small | [Chernov and Lesort, 2003](https://arxiv.org/pdf/cs/0301001) | "when the data are sampled along a small circular arc, the AF1 is very biased and tends to return absurdly small circles" | 2026-12-29 | 2028-12-29 |
| `apm-quad` | Narrow features | [SciPy, `quad`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html) | "pulse shapes and other sharp features as compared to the size of the integration interval may not be integrated correctly" | 2026-12-29 | 2027-12-29 |
| `apm-cancel` | Digits lost | [Goldberg, floating-point arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) | "Catastrophic cancellation occurs when the operands are subject to rounding errors." | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| SciPy and NumPy manuals, and runs on SciPy 1.18.1 on 2026-12-29 | Defaults and failures | BSD-3-Clause |
| [Navy, *Steelworker*](https://everyspec.com/USN/NAVEDTRA/NAVEDTRA_14251_VOLUME-2_NOV1996_18386/) | Flat patterns | US government work |
| Goldberg; Chernov and Lesort, in the table | Rounding, circle fits | Copyrighted, short quotes |

The corner formulas were derived for this module and checked against vectors, since no free source
gives them. The "Which math" table is general knowledge. The numbers without a source are this
module's own runs.
