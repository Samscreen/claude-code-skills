# Numerical methods

Read this for a trustworthy number out of a computer: float32 and GPU precision, comparing decimals,
linear systems, least squares, sparse solvers, eigenvalues, rank, splines, roots, optimizers that
stop at the start, derivatives, seeds, results that change between machines, and undoing a blur.

`applied-mathematics` picks the math, `differential-equations` has time steps and grid error bands,
and `benchmarking` speed. It builds on linear algebra, multivariable calculus and basic Python
(`applied-mathematics`).

## Rules

1. **Separate the problem from the method.** Conditioning says how far the answer moves when the
   input does, whoever solves it. Stability says how much error the method adds. A stable method on
   a badly conditioned problem still gives a wrong answer.
2. **No answer is better than its input.** Data good to three digits and a condition number of 1,000
   may leave no digits, in any precision.
3. **A status flag describes the last step, not the answer.** Put the answer back into the original
   equation, and compare with a case you know.

### Which method, and where it stops

| Problem | Use | Stops when |
|---|---|---|
| Square, dense | `solve`, never `inv` | Condition times input error nears 1 |
| More equations than unknowns | `lstsq` | Leftovers are large: rule 9 |
| Large, sparse | A direct sparse solver first | Memory runs out: then iterate |
| Same, positive definite | Preconditioned conjugate gradients | Else MINRES (symmetric), GMRES |
| A few eigenvalues near a value | `eigsh` with `sigma` | Values crowd together: rule 12 |
| Root in a bracket | `brentq` | The function jumps: rule 15 |
| Curve through exact points | PCHIP keeps the shape, a cubic spline is smoother | Points are noisy, or outside the range |
| Integral in five or more dimensions | Monte Carlo, or a low-discrepancy sequence | You need more than three or four digits |

### Numbers in the machine

4. **Know what's exact:** whole numbers to 2⁵³ in float64, and to 16,777,216 in float32, where
   adding 1 does nothing. Halves and quarters are exact and tenths aren't. float16 stops at 65,504,
   and bfloat16 can't hold 257.
5. **Total float32 in float64.** A running float32 total of 0.1 stops for good at 2,097,152. NumPy's
   careful sum runs only along the direction that's contiguous in memory (fact `nmm-axis`). For ten
   million rows of 0.1, two columns, `a.sum(axis=0)` gave **1,087,937** in place of 1,000,000, and
   `mean` was 9% high the same way. No warning. Pass `dtype=np.float64`.
6. **Check the type after every step.** A float32 scalar plus a Python number stays float32 since
   NumPy 2. JAX gives 32 bits when you ask for 64, with one warning (fact `nmm-jax`). A `uint8`
   array holding 200, plus 100, is 44 with none.
7. **Compare with a tolerance you chose.** NumPy's `isclose` calls 1e-9 and 5e-9 equal (fact
   `nmm-close`). `math.isclose` calls nothing close to 0 without `abs_tol`. Use the error you
   can accept. Python's own `sum` is compensated since 3.12, so `sum([0.1] * 10)` now equals 1.0
   (fact `nmm-pysum`).

### Solving

8. **`numpy.linalg.solve` doesn't warn.** On a 14 × 14 Hilbert matrix, whose true answer is all
   ones, it was off by 5.5 in one place and silent. SciPy's `solve` warned. Check
   `numpy.linalg.cond` first.
9. **A poor fit loses more digits than a poor matrix.** The error in least squares grows with the
   condition number, plus its square times the size of the leftovers (fact `nmm-ls`). At a condition
   of 10⁶ with a stable method, a perfect fit was good to 3 × 10⁻¹² and a loose one to 2 × 10⁻⁶.
10. **Set rank by your measurement error, not the computer's.** `matrix_rank` allows only for
    rounding (fact `nmm-rank`). Random error s in each entry of an m × n matrix makes singular
    values up to about s(√m + √n). Up to 1.2 times that may be noise.
11. **A small residual isn't a small error.** The relative error can be the condition number times
    as big. SciPy's `cg` stops at 10⁻⁵ by default (fact `nmm-cg`). On a system with condition 10⁶ it
    reported success with the answer 22% off. Tighten `rtol` until the figure you'll use holds
    still. A preconditioner buys speed: dividing by the diagonal cut 619 steps to 67 on a badly
    scaled grid.
12. **Nearly equal eigenvalues have no separate vectors.** They're accurate to about the error
    divided by the gap, while the space they span together is fine (fact `nmm-gap`). A change of
    10⁻⁸ turned vectors with a gap of 10⁻⁶ by 0.6°, and one of 10⁻⁶ by 32°. Compare spaces, V Vᵀ,
    and never vectors one by one: even the sign is free.
13. **A nonsymmetric matrix can hide a hair trigger.** One entry changed by 10⁻¹⁰ moved all ten
    eigenvalues of a 10 × 10 Jordan block from 0 to 0.1. Shake the matrix before trusting a
    stability margin.
14. **In SciPy's sparse arrays `*` is entry by entry;** in the older sparse matrices it's the matrix
    product. Write `@`.

### Functions, curves and slopes

15. **A sign change isn't always a root.** `brentq` on 1/(x − 1.1) from 0 to 3 returned 1.1,
    "converged". It assumes the function is continuous. Check that f there is small.
16. **Know what the curve does between and beyond the points.** On a step from 0 to 1, a cubic
    spline swung from −0.13 to 1.13, and three units past the end it read 21. PCHIP was fine here. A
    polynomial through 21 equally spaced points missed by 60 on a curve of height 1. `numpy.interp`
    holds the end value flat, and gives nonsense silently if x isn't sorted.
17. **Tell a smoothing spline your noise.** `UnivariateSpline` allows a squared error of one per
    point by default (fact `nmm-spline`), so 200 points of size 0.001 came back nearly straight. Use
    s = n × noise². Its successor `make_splrep` defaults to none, and follows every wiggle.
18. **Never difference noisy data.** Noise of 0.001 at a spacing of 0.001 put ±0.72 on the slope.
    Fit first, then take the slope of the fit.
19. **For a slope from code, use automatic differentiation.** By steps, use a central difference:
    about 6 × 10⁻⁶ of the scale in float64, and 5 × 10⁻³ in float32. In JAX a branch you didn't take
    can still make the gradient `nan` (fact `nmm-where`): make the input safe inside the branch too.

### Optimizing

20. **An optimizer that returns its start may be blind.** With a float32 objective and no
    gradient given, BFGS, L-BFGS-B and SLSQP all returned the starting point as a success. Their
    step of 10⁻⁸ is below what float32 can see. Return float64 all the way through.
    Low-frequency filters fail the same way: `digital-audio` in `audio-and-acoustics`.
21. **Only convexity promises that a local best is best.** From two starts, one smooth function gave
    0.29 and −0.31, both successes. Run ten or more and report how many agree. With constraints,
    check that the answer obeys each one, and say which are tight.

### The same answer twice

22. **A seed isn't a record.** NumPy promises the same stream only on the same build and machine
    (fact `nmm-stream`). Save the drawn numbers if you'll need them. Give parallel workers streams
    from one `SeedSequence(seed).spawn(n)`: with one shared seed they repeat each other.
23. **Don't expect equal bits from other threads or machines.** One solve on 1 and 4 threads agreed
    in 1 entry of 1,200, with differences near 10⁻¹². Test with a tolerance of the condition number
    times 10⁻¹⁶, with room to spare.

### Working backward

24. **Undoing a blur needs a stated amount of smoothing.** An exact solve makes noise the answer.
    Raise the smoothing until the leftover's spread matches the noise (fact
    `nmm-discrepancy`).
25. **Verify, then validate.** Verifying shows the code solves its equations: halve the grid twice
    and see the error fall at the method's rate. Validating shows they're the right equations,
    against a measurement the model wasn't tuned on.

### Worked examples

Each was solved two ways. The numbers are made up.

- **Rank.** A 100 × 5 table has singular values 100, 40, 12, 0.026 and 0.023, and each entry is good
  to 0.0025. `matrix_rank` says 5. Noise alone reaches 0.031, so the last two can't be told from it:
  **rank 3**.
- **A deblurring** with 60 unknowns, a condition of 1.5 × 10⁹ and noise of 0.0001. Solved exactly,
  the error was **230,000 times** the answer. Smoothed until the leftover matched the noise,
  **1.3%**; the best possible was 1.2%.
- **Three grids,** each half the last: 9.500, 9.875, 9.969. The rate is 2.00, as the method
  promises, so the limit is **10.00**. If the rate is far from the method's, or the values go up and
  then down, there's no limit to quote yet.

Each trap in a few lines, to adapt:

```python
import math

import numpy as np

a = np.full((2_000_000, 2), 0.1, dtype=np.float32)
assert abs(a.sum(axis=0)[0] - 200_000) > 500  # adds down the columns, one at a time
assert abs(a.sum(axis=0, dtype=np.float64)[0] - 200_000) < 0.01


def noise_rank(matrix, noise):
    """Singular values clear of random error of this size in each entry."""
    rows, columns = matrix.shape
    floor = 1.2 * noise * (math.sqrt(rows) + math.sqrt(columns))
    return int((np.linalg.svd(matrix, compute_uv=False) > floor).sum())


rng = np.random.default_rng(0)
true = rng.normal(size=(100, 3)) @ rng.normal(size=(3, 5))
seen = true + rng.normal(0, 0.0025, true.shape)
assert (np.linalg.matrix_rank(seen), noise_rank(seen, 0.0025)) == (5, 3)


def limit(coarse, middle, fine, ratio=2.0):
    """Rate and limit."""
    drop = (middle - coarse) / (fine - middle)
    assert drop > 1
    return math.log(drop) / math.log(ratio), fine + (fine - middle) / (drop - 1)


assert [round(v, 2) for v in limit(9.500, 9.875, 9.969)] == [2.0, 10.0]
```

### Second checks

- Run it in float32 and float64.
- Shake each input by its own error, 20 times, and give the spread as the uncertainty.

## Mistakes

- **More precision for bad conditioning.** It helps rounding, not measured input.
- **`inv(A) @ b`.** Slower and usually less accurate than `solve`.
- **A determinant used to judge singularity.** It scales with units. Use the condition number.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Totals | float32 sums or means along an axis | `BLOCKER` | Rule 5 |
| Solver | Iterative result with default `rtol`, and only `info` checked | `BLOCKER` | Rule 11 |
| Optimizer | Zero iterations, or one start | `BLOCKER` | Rules 20 and 21 |
| Inverse | Blurred or indirect data solved with no smoothing stated | `BLOCKER` | Rule 24 |
| Rank | Default threshold on measured data | `GAP` | Rule 10 |
| Repeat | A seed but no versions or saved draws | `GAP` | Rule 22 |

## Why

### Shake the input

- **The advice:** run it 20 times with the inputs moved by their own errors.
- **The reason:** it measures conditioning, method and code together, with no theory.
- **What others do, and why:** they compute a condition number. It's quicker, and overstates the
  loss when only scaling is bad.
- **What it costs:** 20 runs.
- **When to choose differently:** a run takes hours. Then move the two inputs that matter most.

### Sum in float64

- **The advice:** keep data in float32 if it must be, and add in float64.
- **The reason:** the total carries all the error, and one argument fixes it.
- **What others do, and why:** GPU work stays in 32 bits or fewer for speed, and training a model
  tolerates it.
- **What it costs:** little on a processor, and much more on most graphics cards.
- **When to choose differently:** a card with no float64. Use compensated sums.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `nmm-axis` | Where the careful sum applies | [NumPy, `sum`](https://numpy.org/doc/stable/reference/generated/numpy.sum.html) | "the improved precision is only used when the summation is along the fast axis in memory" | 2026-12-29 | 2027-12-29 |
| `nmm-jax` | 64-bit is off by default | [JAX](https://docs.jax.dev/en/latest/101/default_dtypes.html) | "Asking for one produces a 32-bit array instead, with a warning" | 2026-12-29 | 2027-12-29 |
| `nmm-close` | The default is for sizes near 1 | [NumPy, `isclose`](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html) | "The default atol is not appropriate for comparing numbers with magnitudes much smaller than one" | 2026-12-29 | 2027-12-29 |
| `nmm-pysum` | Compensated | [Python 3.12](https://docs.python.org/3/whatsnew/3.12.html) | "now uses Neumaier summation to improve accuracy" | 2026-12-29 | 2028-12-29 |
| `nmm-ls` | The square multiplies the misfit | [LAPACK guide](https://www.netlib.org/lapack/lug/node82.html) | "ERRBD = EPSMCH*( 2.0E0/(RCOND*COST) + TANT / RCOND**2 )" | 2026-12-29 | 2028-12-29 |
| `nmm-rank` | Rounding only | [NumPy, `matrix_rank`](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html) | "designed to detect rank deficiency accounting for the numerical errors of the SVD computation" | 2026-12-29 | 2027-12-29 |
| `nmm-cg` | Tests the residual | [SciPy, `cg`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.cg.html) | "The default is atol=0. and rtol=1e-5." | 2026-12-29 | 2027-12-29 |
| `nmm-gap` | The shared space survives | [LAPACK guide](https://www.netlib.org/lapack/lug/node90.html) | "may have a well determined invariant subspace even if its individual eigenvectors are ill-conditioned" | 2026-12-29 | 2028-12-29 |
| `nmm-spline` | The default allowance | [SciPy, `UnivariateSpline`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.UnivariateSpline.html) | "If s is None, s will be set as len(w) for a smoothing spline" | 2026-12-29 | 2027-12-29 |
| `nmm-where` | The branch not taken | [JAX FAQ](https://docs.jax.dev/en/latest/faq.html) | "if you are not careful you may obtain a NaN for reverse differentiation" | 2026-12-29 | 2027-12-29 |
| `nmm-stream` | Strict conditions | [NumPy, random](https://numpy.org/doc/stable/reference/random/compatibility.html) | "on the same build of numpy, in the same environment, on the same machine" | 2026-12-29 | 2027-12-29 |
| `nmm-discrepancy` | Match the noise | [Hansen, Regularization Tools](https://www.imm.dtu.dk/~pcha/Regutools/RTv4manual.pdf) | "choosing the regularization parameter such that the residual norm for the regularized solution satisfies" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NumPy, SciPy and LAPACK manuals | Defaults, error bounds | BSD |
| JAX and Python manuals | Precision, gradients, sums | Apache-2.0; PSF |
| Hansen's manual | Choosing the smoothing | Copyrighted: short quote |

Results without a source are this module's own runs on 2026-12-29: NumPy 2.6.0, SciPy 1.18.1, one
Linux processor with OpenBLAS. JAX and graphics cards weren't run. No numerical analysis text was
read, and no numerical analyst has reviewed this.
