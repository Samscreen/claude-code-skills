# Calculus and linear algebra

Read this for the math of the first two college years: limits, derivatives, best sizes, linked
rates, integrals and how to do them, series, functions of several variables, Green's, Stokes' and
the divergence theorems, matrices, elimination, determinants, eigenvalues and least squares.

It builds on `algebra-geometry-and-trigonometry`. Further on, `applied-mathematics` has the traps in
engineering use, `differential-equations` anything solved over time, and `numerical-methods` what a
computer does to all of it.

## Rules

### The basics

1. **A derivative is a rate or a slope, an integral a total.** Its unit is the output's over the
   input's, or the two multiplied. Check that unit first.
2. **Ask where the rule stops before using it:** a corner, a jump, a zero denominator, an endpoint,
   a hole. Many wrong answers are a right rule used outside its limits.
3. **Work angles in radians.** In degrees the slope of sin x is π/180 × cos x.
4. **Check by numbers:** a tiny step for a slope, thin strips for an area. The code below does both.

### Limits and derivatives

5. **A limit is what f(x) nears, not what it equals.** Factor, or multiply by the conjugate, to
   clear 0/0. Continuous means the limit exists and equals the value. A function with a slope at a
   point is continuous there (fact `cla-smooth`), but a continuous one can have a corner, like |x|
   at 0.
6. **L'Hôpital's rule** (differentiate top and bottom apart) needs 0/0 or ∞/∞ (fact `cla-hopital`).
   Rewrite 0·∞, ∞ − ∞, 1^∞, 0⁰ and ∞⁰ into one of those first. A new ratio that grows without limit
   counts. One that has no limit at all says nothing.
7. **The rules:** (xⁿ)′ = nxⁿ⁻¹, (eˣ)′ = eˣ, (ln x)′ = 1/x, sin′ = cos, cos′ = −sin, tan′ = 1/cos².
   Product: f′g + fg′. Quotient: (f′g − fg′)/g². Chain: f(g(x))′ = f′(g(x))·g′(x). Arctan′ = 1/(1 +
   x²), arcsin′ = 1/√(1 − x²).
8. **Implicit:** differentiate both sides, putting y′ on every y term, then solve for y′. For xˣ,
   take logs first.
9. **Between two points a smooth curve somewhere has its average slope** (the mean value theorem),
   and a continuous one takes every value between (the intermediate value theorem). Near a, f(x) ≈
   f(a) + f′(a)(x − a). Newton's method follows that line to a root, and can run away from a bad
   start.

*Further:* `numerical-methods` for step sizes and roots.

### Best sizes and linked rates

10. **The best value is at a zero slope, a missing slope or an endpoint** (fact `cla-extreme`). List
    all three kinds and compare. That's sure only if f is continuous and both ends are included. If
    not, see what f does toward the open end: there may be no best. f″ > 0 is a low point, f″ < 0 a
    high one, and f″ = 0 says nothing.
11. **Linked rates: relate, differentiate by time, then put numbers in.** Early numbers freeze
    what's moving.

### Integrals

12. **The fundamental theorem:** the integral of f from a to b is F(b) − F(a), where F′ = f, and f
    must be continuous all the way (fact `cla-ftc`). Area below the axis counts as negative. An
    indefinite integral needs + C. The other half: d/dx of ∫ₐˣ f(t) dt is f(x), and with g(x) on
    top, f(g(x))·g′(x). If dy/dx = f(x)·g(y), split it: ∫dy/g(y) = ∫f(x) dx, and check where g(y) =
    0.

| Method | Try it when | Where it stops |
|---|---|---|
| Substitution | One factor is another's derivative | Change the limits too (fact `cla-limits`) |
| By parts: ∫u dv = uv − ∫v du | A product, such as x·eˣ or ln x | A bad choice of u makes it worse: take logs and inverse trig first, then powers |
| Partial fractions | One polynomial over another | Divide first if the top's degree isn't lower |
| Trig substitution | √(a² − x²), √(a² + x²), √(x² − a²) | x = a sin t, a tan t, a/cos t |
| Limits | An infinite end, or f shooting up inside | Split there. If one part has no limit, neither has the whole |
| Simpson's rule | No formula, as for e^(−x²) | Smooth f, even number of strips |

13. **Slices build shapes.** About the x axis, disks give ∫πf² dx, and with a hole ∫π(R² − r²) dx,
    never (R − r)². About the y axis, shells give ∫2πx·f dx. Length is ∫√(1 + f′²) dx, the average
    of f is its integral over b − a, and a polar curve holds ½∫r² dθ.

### Series

14. **Terms going to zero don't make a sum finite** (fact `cla-terms`): 1 + ½ + ⅓ + … passes any
    number, and 1/nᵖ sums only for p > 1. 1 + x + x² + … is 1/(1 − x), if |x| < 1.
15. **Ratio test:** if the *size* of the ratio of neighbors, |aₙ₊₁/aₙ|, nears L, then under 1 sums,
    over 1 doesn't, and 1 says nothing. Without the bars, 1 − 2 + 4 − … would pass (fact
    `cla-ratio`). A power series works inside a radius. Test each end of it separately.
16. **Learn three:** eˣ = 1 + x + x²/2! + …, sin x = x − x³/3! + …, cos x = 1 − x²/2! + …. When
    signs alternate and terms shrink steadily to zero, the error is under the first term left out. A
    sum that settles only through its signs changes if you reorder it.

*Further:* `applied-mathematics` for how far a Taylor series can be trusted.

### Several variables

17. **A partial derivative holds the others still.** If the mixed ones are continuous, order doesn't
    matter. By the chain rule, dz/dt = z_x·x′ + z_y·y′.
18. **The gradient points straight uphill** (fact `cla-gradient`), at right angles to the contours.
    The slope along a direction is its dot product with a vector of *length one*.
19. **Tops, bottoms and saddles:** where both partials are zero, D = f_xx·f_yy − f_xy². D > 0 is a
    top (f_xx < 0) or a bottom, D < 0 a saddle, D = 0 undecided (fact `cla-saddle`). With a
    constraint g = c, solve ∇f = λ∇g (Lagrange), and check the region's edge.
20. **Changing coordinates changes the area element:** polar r dr dθ, cylindrical r dz dr dθ,
    spherical ρ² sin φ dρ dφ dθ (φ from the pole), or the Jacobian's absolute value. Sketch before
    swapping order.
21. **Three theorems trade an inside for its edge.** Each fails if the field blows up anywhere
    inside.

| Theorem | Edge | Inside | Needs |
|---|---|---|---|
| Green's | Flow around a flat loop | ∬(Q_x − P_y) dA | Counterclockwise |
| Stokes' | Flow around a loop in space | Curl through any surface on it | Right-hand rule |
| Divergence | Flow out of a closed surface | ∭ div F dV | Every face, normals out |

22. **Work along a path is ∫F(r(t))·r′(t) dt. A field with no curl has a potential,** and the path
    doesn't matter, but that's sure only if every loop in its region can shrink to a point without
    leaving it (fact `cla-hole`).
23. **a × b** is square to both, of length ab sin θ, the area of their parallelogram. b × a is its
    opposite.

*Further:* `applied-mathematics` for flux and edges in engineering, `differential-equations` for
fields.

### Matrices

24. **AB takes rows times columns, and isn't BA** (fact `cla-order`). (AB)⁻¹ = B⁻¹A⁻¹, the same for
    transposes, and AB = AC doesn't mean B = C.
25. **Eliminate to solve Ax = b.** A row 0 = 5 means no answer. A column with no pivot means a free
    unknown, and endless answers if there are any. Rank (the number of pivots) plus free unknowns is
    the number of columns. Vectors are independent if none is a mix of the others, and a basis is an
    independent set that reaches the whole space.
26. **A square matrix has an inverse if its determinant isn't 0,** if its columns are independent,
    and if 0 isn't an eigenvalue: all one fact. A determinant is the volume scale. Swapping rows
    flips its sign (fact `cla-swap`), scaling a row scales it, det(kA) = kⁿ det A, and det(AB) = det
    A · det B.
27. **Eigenvectors only stretch: Av = λv, v not 0.** Solve det(A − λI) = 0. The λ add to the trace
    (the diagonal's sum) and multiply to the determinant, a quick check. n different λ always give A
    = PDP⁻¹ (fact `cla-distinct`). Repeats may not. A real symmetric matrix always can, with real λ
    and square vectors.
28. **Least squares:** when Ax = b has no answer, by hand solve AᵀAx = Aᵀb. In code call a
    least-squares routine, since AᵀA squares the condition number (how far the matrix magnifies
    errors). The miss is square to every column, so Ax is the projection of b. It's one answer only
    if the columns are independent (fact `cla-unique`).

*Further:* `numerical-methods` for rank, eigenvalues and least squares on real data.

### Worked examples

Each was solved two ways. The numbers are made up.

- **An open round tank for 1 m³, least sheet.** Area is πr² + 2/r. Zero slope gives r = h = 0.683 m
  and 4.39 m². A search by computer agrees.
- **A cone 2 m in radius and 4 m deep, filled at 0.5 m³/min.** At 3 m deep, V = πh³/12 gives dh/dt =
  **0.071 m/min**. Freezing r at 1.5 m first says 0.212, three times too fast.
- **Volume under z = 4 − x² − y².** With r dr dθ it's 8π = 25.1. Without the r, 33.5.
- **The field (−y, x)/(x² + y²)** has no curl, yet once around the origin gives 2π, not 0. The hole
  is at the origin.
- **[[2, 1], [1, 3]]:** λ = 1.38 and 3.62, which add to 5 and multiply to 5. Doubled, its
  determinant is 20, not 10.

A check on any slope or area, and an area the formula gets wrong:

```python
from math import cos, exp, sin


def slope(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def area(f, a, b, n=200):  # Simpson's rule
    if n % 2:
        raise ValueError("n must be even")
    h = (b - a) / n
    mid = sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return h / 3 * (f(a) + mid + f(b))


assert abs(slope(lambda x: x * sin(x), 2) - (sin(2) + 2 * cos(2))) < 1e-8
assert abs(area(lambda x: x * exp(-x), 0, 2) - (1 - 3 * exp(-2))) < 1e-8
# -1/x says the area under 1/x**2 from -1 to 2 is -1.5. It has no finite value, and strips show it:
assert area(lambda x: 1 / x**2, -1, 2, 1000) > 5 * area(lambda x: 1 / x**2, -1, 2, 100)
```

**Try these:** ∫2x/(x² + 1) from 0 to 3? *(ln 10.)* Slope of x²y + 3y at (1, 2) toward (3, 4)?
*(5.6.)* Largest xy with 2x + 3y = 12? *(6.)* Best line through (0,1), (1,3), (2,4), (3,4)? *(y =
1.5 + x.)* Flow of (x, y, z) out of a unit cube? *(3.)*

## Mistakes

- **(fg)′ = f′g′,** or the chain rule's inside factor left off.
- **∫1/x² across 0** done by formula. A negative area under a positive curve is the clue.
- **∫xⁿ rule used on 1/x.** That one is ln|x|.
- **Minimum claimed from f′ = 0,** without the ends or the second look.
- **Dividing by a matrix,** or multiplying on the wrong side.
- **Row steps used to find eigenvalues.** They keep the solutions of Ax = 0, not the λ.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Integral | A formula across a point where f blows up | `BLOCKER` | Rule 12 |
| Angles | Trig slopes or series in degrees | `BLOCKER` | Rule 3 |
| Best value | Endpoints or edge not compared | `GAP` | Rules 10 and 19 |
| Coordinates | Polar integral with no r | `BLOCKER` | Rule 20 |
| Theorem | An open surface, or a hole inside | `GAP` | Rules 21 and 22 |
| Matrix | An inverse or solve with no look at the condition number (by hand, the rank) | `GAP` | Rules 25 to 28 |

## Why

### A numeric check on every formula

- **The advice:** test each derivative and integral at one point or range.
- **The reason:** the slip is nearly always a sign, a factor or a missing piece, and numbers show
  all three.
- **What others do, and why:** they trust the algebra or a symbolic program, which is right until
  the function has a break it wasn't told about.
- **What it costs:** two lines of code.
- **When to choose differently:** near a jump or a needle-thin peak the strips mislead. Split there.

### Eliminate instead of inverting

- **The advice:** solve Ax = b by elimination.
- **The reason:** it's less work, and by hand it shows when there's no answer or many. In code a
  nearly singular matrix still returns numbers, so ask for its condition number.
- **What others do, and why:** they write A⁻¹b, because the symbol is short.
- **What it costs:** nothing. Every library has a solver.
- **When to choose differently:** a 2 by 2 by hand, or when the inverse itself is wanted.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cla-smooth` | Smooth means continuous | [Lamar University, the derivative](https://tutorial.math.lamar.edu/Classes/CalcI/DefnOfDerivative.aspx) | "Differentiable Functions Are Continuous" | 2026-12-29 | 2028-12-29 |
| `cla-hopital` | What the rule does | [Lamar University, L’Hospital’s rule](https://tutorial.math.lamar.edu/Classes/CalcI/LHospitalsRule.aspx) | "all we need to do is differentiate the numerator and differentiate the denominator and then take the limit" | 2026-12-29 | 2028-12-29 |
| `cla-extreme` | Where a best value sits | [Lamar University, absolute extrema](https://tutorial.math.lamar.edu/Classes/CalcI/AbsExtrema.aspx) | "absolute extrema can occur at endpoints or at relative extrema" | 2026-12-29 | 2028-12-29 |
| `cla-ftc` | The theorem's condition | [Lamar University, definite integrals](https://tutorial.math.lamar.edu/Classes/CalcI/ComputingDefiniteIntegrals.aspx) | "to do an integral the integrand must be continuous in the range of the limits" | 2026-12-29 | 2028-12-29 |
| `cla-limits` | Limits move too | [Lamar University, substitution](https://tutorial.math.lamar.edu/Classes/CalcI/SubstitutionRuleDefinite.aspx) | "remember that the limits on the integral are also values of" | 2026-12-29 | 2028-12-29 |
| `cla-terms` | Shrinking terms prove nothing | [Lamar University, series](https://tutorial.math.lamar.edu/Classes/CalcII/ConvergenceOfSeries.aspx) | "This theorem gives us a requirement for convergence but not a guarantee of convergence." | 2026-12-29 | 2028-12-29 |
| `cla-ratio` | The bars matter | [Lamar University, ratio test](https://tutorial.math.lamar.edu/Classes/CalcII/RatioTest.aspx) | "are absolutely required. If they are not there it will be impossible for us to get the correct answer." | 2026-12-30 | 2028-12-30 |
| `cla-gradient` | Steepest way up | [Lamar University, directional derivatives](https://tutorial.math.lamar.edu/Classes/CalcIII/DirectionalDeriv.aspx) | "The maximum rate of change of the elevation will then occur in the direction of" | 2026-12-29 | 2028-12-29 |
| `cla-saddle` | D = 0 | [Lamar University, relative extrema](https://tutorial.math.lamar.edu/Classes/CalcIII/RelativeExtrema.aspx) | "may be a relative minimum, relative maximum or a saddle point" | 2026-12-29 | 2028-12-29 |
| `cla-hole` | No hole allowed | [Lamar University, conservative fields](https://tutorial.math.lamar.edu/Classes/CalcIII/ConservativeVectorField.aspx) | "be a vector field on an open and simply-connected region" | 2026-12-29 | 2028-12-29 |
| `cla-order` | AB isn't BA | [Georgia Tech, 3.4](https://textbooks.math.gatech.edu/ila/matrix-multiplication.html) | "Matrix multiplication is not commutative" | 2026-12-29 | 2028-12-29 |
| `cla-swap` | A swap flips the sign | [Georgia Tech, 4.1](https://textbooks.math.gatech.edu/ila/determinants-definitions-properties.html) | "Swapping two rows of a matrix multiplies the determinant by − 1." | 2026-12-29 | 2028-12-29 |
| `cla-distinct` | Different eigenvalues are enough | [Georgia Tech, 5.4](https://textbooks.math.gatech.edu/ila/diagonalization.html) | "matrix with n distinct eigenvalues is diagonalizable" | 2026-12-29 | 2028-12-29 |
| `cla-unique` | More than one best fit | [Georgia Tech, 6.5](https://textbooks.math.gatech.edu/ila/least-squares.html) | "a least-squares solution need not be unique" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Lamar University, Paul's Online Notes | Calculus | Short quotes |
| Georgia Tech, Interactive Linear Algebra | Matrices | GNU FDL; short quotes |

Formulas without a fact are standard, and the ones here were tried on numbers by script. Proofs
weren't checked. No mathematician or teacher has reviewed this.
