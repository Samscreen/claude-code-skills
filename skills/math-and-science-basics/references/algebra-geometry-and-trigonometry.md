# Algebra, geometry and trigonometry

Read this for first-year college math before calculus: percents, powers and logs, solving equations,
graphs, complex numbers, sums, counting, areas and volumes, triangles, identities, radians, vectors,
conics, and how many digits to keep.

It builds on arithmetic and nothing more. `calculus-and-linear-algebra` comes next. Further on,
`engineering-calculations` has units and uncertainty, `applied-mathematics` angles in three
dimensions, `numerical-methods` roots by computer, and `discrete-mathematics` harder counting.

## Rules

### The basics

1. **Name the unknown and its unit, then write the equation, then solve.** Put the answer back into
   the *first* equation, not a later line.
2. **Do the same thing to both sides, and note each step that can't be undone.** Squaring, or
   multiplying by something with x in it, can add false answers. Dividing by it can lose a true one.
3. **Check with a different method** (fact `agt-check`).

### Numbers, powers and logs

4. **Percents multiply.** Up 20% then down 20% is 1.2 × 0.8 = 0.96, a 4% loss. To undo a 25% rise,
   take off 20%. From 4% to 5% is one percentage *point*, and 25% more.
5. **Fractions:** add over a common denominator, multiply straight across, divide by flipping the
   second. Cancel only what multiplies the whole top and the whole bottom (fact `agt-cancel`), so
   factor first: (x² − 9)/(x − 3) is x + 3, and x still can't be 3.
6. **Powers, same base:** aᵐ·aⁿ = aᵐ⁺ⁿ, (aᵐ)ⁿ = aᵐⁿ, a⁻ⁿ = 1/aⁿ, a^(1/n) is the nth root. Keep a
   positive when the power is a fraction. √(x²) is |x|, not x.
7. **A log is the power:** log_b(x) = y means bʸ = x, for x > 0. Logs turn products into sums,
   powers into multiples, and change base by log_b(x) = ln x/ln b. log(x²) is 2 log|x|: without the
   bars a root is lost. Nothing splits log(x + y). `LOG(x)` is base 10 in Excel (fact `agt-log`),
   and `log(x)` is ln in most code. Growth at rate i per step is (1 + i)ⁿ, doubling in ln 2/ln(1 +
   i) steps. Steady growth or decay is A₀e^(kt), doubling or halving in ln 2/|k|.
8. **Few operations are additive.** (a + b)² isn't a² + b², √(a² + b²) isn't a + b, 1/(a + b) isn't
   1/a + 1/b, and sin(a + b) isn't sin a + sin b (fact `agt-additive`).

*Further:* `engineering-calculations` for units and uncertainty.

### Equations, graphs and complex numbers

9. **Quadratic:** x = (−b ± √(b² − 4ac))/2a. The part under the root says two real answers, one, or
   a complex pair. The roots add to −b/a and multiply to c/a, a quick check. The curve turns at x =
   −b/2a, its top if a is negative.
10. **Multiplying or dividing an inequality by a negative flips it** (fact `agt-flip`). Never
    multiply one by an unknown whose sign you don't know. Move all to one side as one fraction, mark
    where the top *or the bottom* is zero, and test each stretch. A zero of the bottom is never an
    answer: (x + 7)/(x + 2) ≥ 0 gives x ≤ −7 or x > −2. |x − a| < d means within d of a, on both
    sides.
11. **Polynomials:** degree n has n roots, counting repeats and complex ones. If (x − k) divides it,
    f(k) = 0. With whole-number coefficients, a rational root in lowest terms is a factor of the
    last over a factor of the first (fact `agt-rational`).
12. **A function gives one output for each input.** Its domain leaves out zero denominators, even
    roots of negatives and logs of zero or less. f(x − 3) moves the graph *right* 3, and f(2x)
    squeezes it by half. f⁻¹ undoes f, and isn't 1/f (fact `agt-inverse`). It exists only if no
    output repeats, so x² needs x ≥ 0 first.
13. **Complex numbers:** i² = −1. Divide by multiplying top and bottom by the conjugate. In polar
    form lengths multiply and angles add. √−4·√−9 is 2i·3i = −6, not √36.
14. **Two lines:** slope m = rise/run, parallel if equal, perpendicular if m₁m₂ = −1 (neither
    vertical). Two equations can have one answer, none, or endlessly many. Distance is √(Δx² + Δy²),
    and a midpoint is the average of the ends.

*Further:* `numerical-methods` for roots a formula can't reach, and for quadratics where b is huge.

### Sums and counting

15. **Constant step:** the sum is n × (first + last)/2. **Constant ratio r:** a(1 − rⁿ)/(1 − r), r
    not 1, and a/(1 − r) forever, only if r is between −1 and 1. (a + b)ⁿ has terms C(n, k)·aⁿ⁻ᵏ·bᵏ,
    C(n, k) being the ways to pick k of n.
16. **Independent choices multiply.** Pick 3 of 10 in order: 10·9·8 = 720. Order ignored, divide by
    3! to get 120. Ask whether swapping two picks gives a new case.

*Further:* `discrete-mathematics` for repeats and overlaps, `probability-and-statistics` for chance
and the normal curve.

### Shapes

| Shape | Area or volume | Watch |
|---|---|---|
| Triangle | ½ base × height, or ½ab sin C | The height is square to the base |
| Three sides known | √(s(s−a)(s−b)(s−c)), s half the perimeter | Heron's formula |
| Trapezoid | average of the parallel sides × height | |
| Circle; ellipse | πr²; πab | Radius, not diameter: a slip of 4 |
| Sector of angle θ | r²θ/2, arc rθ | Radians only |
| Round tank on its side, part full | r²(θ − sin θ)/2 × length, cos(θ/2) = (r − depth)/r | Radians, flat ends: domed ones hold more. A quarter deep is 20% full |
| Prism, cylinder | base × height | Upright, its side area is perimeter × height |
| Pyramid, cone | ⅓ base × height | Upright height, not the slant. A cone's side area is πr × slant |
| Sphere | 4πr³/3, surface 4πr² | |

17. **Scale k gives lengths k, areas k², volumes k³.** Convert units the same way: 1 m³ is 10⁶ cm³.
    A polygon's inside angles add to (n − 2) × 180°. Triangles with two equal angles are similar, so
    their sides are in proportion. Three sides, two and the angle between, or two angles and a side
    fix one triangle, turned or flipped at will.



### Triangles and trigonometry

18. **Right triangle:** sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = sin/cos. Sec,
    csc and cot are 1/cos, 1/sin and 1/tan. At 30° sin is ½, at 45° √2/2, at 60° √3/2, and cos runs
    the other way. For any triangle, use this table.

| You know | Use | Where it stops |
|---|---|---|
| Two angles and a side | Law of sines: a/sin A = b/sin B | One answer |
| Two sides, angle *not* between | Law of sines | One, two or no triangles (fact `agt-ssa`) |
| Two sides, angle between | Law of cosines: c² = a² + b² − 2ab cos C | One answer |
| Three sides | Law of cosines for the largest angle first | Longest side under the sum of the others |
| Three angles | Nothing gives size | Shape only |

19. **Identities worth keeping:** sin² + cos² = 1; sin(a ± b) = sin a cos b ± cos a sin b; cos(a ±
    b) = cos a cos b ∓ sin a sin b; so sin 2a = 2 sin a cos a and cos 2a = 1 − 2 sin² a.
20. **An inverse key returns one angle of many:** arcsin and arctan from −90° to 90°, arccos from 0°
    to 180°. List the others that fit.
21. **Know which mode you're in.** The wrong mode is likely the commonest calculator slip (fact
    `agt-mode`), and code takes radians: 180° = π. sin θ ≈ θ is in radians, within 1% to 14°.
22. **A sin(Bx − C) + D** swings A about D, repeats every 2π/B, and starts at C/B. A sum of a sine
    and a cosine of the same angle is one shifted sine, of size √(a² + b²).

### Vectors and conics

23. **Add vectors by components,** x = r cos θ, y = r sin θ. Length is √(x² + y²). For direction use
    `atan2(y, x)` in code: a plain arctangent of y/x can't tell opposite quadrants. **Spreadsheets
    take x first,** `ATAN2(x, y)` (fact `agt-atan2`). Both give radians. The dot product x₁x₂ + y₁y₂
    is the lengths times the cosine between them, and 0 means square.
24. **Conics:** a circle is (x − h)² + (y − k)² = r², and completing the square finds its center.
    x²/a² + y²/b² = 1 is an ellipse, with a minus sign a hyperbola, y = x²/4p a parabola with focus
    p from its tip. For Ax² + Bxy + Cy² + …, B² − 4AC is negative, zero or positive for ellipse,
    parabola or hyperbola (fact `agt-conic`), unless it collapses to lines or a point. A spiral or a
    loop needs r = f(θ), or x and y each from a third number t.

*Further:* `applied-mathematics` for rotations and angles between plates in space.

### Digits

25. **Keep every digit until the end** (fact `agt-round`), then round to the weakest input: fewest
    digits when multiplying, fewest decimals when adding. It's a rough habit, since 1.0 is good to
    5% and 9.9 to 0.5%, and both have two digits. If the digit matters, work out the uncertainty.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A = 35°, a = 8, b = 11.** sin B = 0.789, so B = 52.1° *or* 127.9°, and c = 13.93 *or* 4.09. The
  law of cosines gives a quadratic in c with the same two roots. Under a = 6.31 there's no triangle.
- **log₂ x + log₂(x − 6) = 4.** Then x² − 6x − 16 = 0, so x = 8 or −2. Only 8 works: −2 has no log
  (fact `agt-extraneous`).
- **Pulls of 40 N at 110° and 30 N at 200°.** The parts sum to (−41.9, 27.3): 50 N at 146.9°. A
  plain arctangent says −33.1°, the opposite way. The pulls are square, so 3-4-5 gives 50.

Every triangle that fits two sides and an angle not between them:

```python
from math import asin, degrees, isclose, radians, sin


def triangles(A, a, b):
    """A in degrees, facing side a. Returns [(B, C, c), ...]"""
    s = b * sin(radians(A)) / a
    if isclose(s, 1):
        s = 1  # a right angle at B, give or take rounding
    if s > 1 or (A >= 90 and a <= b):
        return []
    B = degrees(asin(s))
    fits = [B] if s == 1 or a >= b else [B, 180 - B]
    return [(x, 180 - A - x, a * sin(radians(A + x)) / sin(radians(A))) for x in fits]


assert [round(t[2], 2) for t in triangles(35, 8, 11)] == [13.93, 4.09]
assert triangles(35, 6, 11) == [] and len(triangles(35, 12, 11)) == 1
assert len(triangles(30, 1, 2)) == len(triangles(85, 3, 3)) == 1
```

**Try these:** 6% a year doubles in how long? *(11.9 years.)* Sides 7, 9, 12: largest angle and
area? *(96.4°, 31.3.)* A 0.75 m rise over a 9 m run: angle and slope length? *(4.76°, 9.03 m.)*

## Mistakes

- **−3² read as 9.** The power comes first: it's −9. A cell in Excel or LibreOffice gives 9 for
  `=-3^2` (fact `agt-negation`), and a VBA macro gives −9, so use brackets.
- **Dividing by x** and losing x = 0.
- **±, or the second angle, dropped,** when the problem allows both.
- **The average of two speeds** over equal distances. 30 out and 60 back averages 40.
- **A slope in percent read as degrees.** A 100% grade is 45°, and 10% is 5.7°.
- **A cone or pyramid figured with its slant height.** Use the upright one for volume.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Triangle | Law of sines from two sides, one answer given | `GAP` | Rules 18 and 20 |
| Angle | arctan(y/x) used for a direction | `BLOCKER` | Rule 23. In a spreadsheet, x first |
| Mode | Degrees passed to code that takes radians | `BLOCKER` | Rule 21 |
| Roots | Squared or logged, never put back | `GAP` | Rules 1 and 2 |
| Percent | Rises and falls added up | `GAP` | Rule 4 |
| Digits | Rounded midway, or nine digits from a tape measure | `DRIFT` | Rule 25 |

## Why

### Check in the first equation

- **The advice:** put every root back into the equation as given.
- **The reason:** a false root is right for a later line and wrong for the question.
- **What others do, and why:** they reread the working, which repeats the same slip.
- **What it costs:** a minute.
- **When to choose differently:** steps that can all be undone, as in a linear equation, add no
  roots. Check those for slips only.

### Ask for the second triangle

- **The advice:** with two sides and an angle not between them, try both angles.
- **The reason:** the calculator shows the acute one, and the part may be the other.
- **What others do, and why:** they trust the sketch, which was drawn with one shape in mind.
- **What it costs:** one subtraction from 180°.
- **When to choose differently:** if the known angle faces the longer side, there's only one.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `agt-check` | A different method finds slips | [Vanderbilt, Common Errors](https://math.vanderbilt.edu/schectex/commerrs/) | "checked your work by some method that is different from your original computation" | 2026-12-29 | 2028-12-29 |
| `agt-additive` | Most operations don't split over a sum | [Vanderbilt](https://math.vanderbilt.edu/schectex/commerrs/) | "they think that sin(x+y)=sin(x)+sin(y) is correct" | 2026-12-29 | 2028-12-29 |
| `agt-mode` | Degrees and radians mixed | [Vanderbilt](https://math.vanderbilt.edu/schectex/commerrs/) | "Probably the most common error with calculators is simply forgetting to switch between degrees and radians" | 2026-12-29 | 2028-12-29 |
| `agt-cancel` | What may cancel | [Lamar University, Paul's Notes](https://tutorial.math.lamar.edu/Extras/CommonErrors/AlgebraErrors.aspx) | "You can only cancel something if it is multiplied by the WHOLE numerator and denominator" | 2026-12-29 | 2028-12-29 |
| `agt-flip` | Negatives flip an inequality | [Lamar University, inequalities](https://tutorial.math.lamar.edu/Classes/Alg/SolveLinearInequalities.aspx) | "divide both sides of an inequality by a negative number we need to switch the direction of the inequality" | 2026-12-29 | 2028-12-29 |
| `agt-extraneous` | False roots | [Lamar University, logarithm equations](https://tutorial.math.lamar.edu/Classes/Alg/SolveLogEqns.aspx) | "We exclude a potential solution if it produces negative numbers or zeroes in the logarithms" | 2026-12-29 | 2028-12-29 |
| `agt-rational` | Candidates for roots | [Lamar University, finding zeroes](https://tutorial.math.lamar.edu/Classes/Alg/FindingZeroesOfPolynomials.aspx) | "where all the coefficients are integers then b will be a factor of t and c will be a factor of s" | 2026-12-29 | 2028-12-29 |
| `agt-inverse` | f⁻¹ isn't 1/f | [Lamar University, inverse functions](https://tutorial.math.lamar.edu/Classes/Alg/InverseFunctions.aspx) | "is NOT an exponent despite the fact that it sure does look like one!" | 2026-12-29 | 2028-12-29 |
| `agt-ssa` | The case with two answers | [Clark University, oblique triangles](https://mathcs.clarku.edu/~djoyce/trig/oblique.html) | "Knowing two sides and the angle opposite one of them is not always enough to determine the triangle." | 2026-12-29 | 2028-12-29 |
| `agt-conic` | Naming a conic | [Andrews University, rotated conics](https://www.andrews.edu/~rwright/Precalculus-RLW/Text/07-05.html) | "If B2 – 4AC < 0, then ellipse or circle" | 2026-12-29 | 2028-12-29 |
| `agt-atan2` | Excel wants x first | [Microsoft, ATAN2](https://support.microsoft.com/en-us/office/atan2-function-c04592ab-b9e3-4908-b428-c96b3a565033) | "ATAN2(x_num, y_num)" | 2026-12-30 | 2028-12-30 |
| `agt-negation` | Excel negates before powers | [Microsoft, order of operators](https://support.microsoft.com/en-us/office/calculation-operators-and-precedence-in-excel-48be406d-4975-4d31-b2b8-7af9e0e2878a) | "Negation (as in –1) % Percent ^ Exponentiation" | 2026-12-30 | 2028-12-30 |
| `agt-log` | Excel LOG is base 10 | [Microsoft, LOG](https://support.microsoft.com/en-us/office/log-function-4e82f196-1ca9-4747-8fb0-6c4a3abb3280) | "If base is omitted, it is assumed to be 10." | 2026-12-30 | 2028-12-30 |
| `agt-round` | Don't round midway | [NIST GLP 9](https://www.nist.gov/document/glp-9-rounding-20190506pdf) | "do not round intermediate calculations" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| University course pages, in the table | Algebra, trigonometry and common errors | Short quotes |
| NIST, in the table | Angles and rounding | US government |
| Microsoft support pages, in the table | Excel | Short quotes |

Formulas without a fact are standard, and each was tried on numbers by script. No mathematician or
teacher has reviewed this.
