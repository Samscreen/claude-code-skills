# Probability and statistics

Read this for statistics past a first course: what an interval means, readings that depend on each
other, a few units measured many times, regression and cause, lives with units still running, heavy
tails, many tests at once, missing values, and SciPy or statsmodels results that look fine and
aren't.

`small-data-statistics` holds rates and charts from a few records, zero failures in n tries, and
peeking. `designing-experiments` plans the test before the data, and `simulation` models a queue. It
builds on calculus, matrices (`applied-mathematics`), and a first statistics course.

## Rules

1. **Say which question it is: describe, predict or cause.** A regression answers the first two. The
   third needs a design or a causal graph (rule 9).
2. **Count what was independent, not the rows.** Fifty parts from each of two machines are two
   machines, if you mean all machines.
3. **Start a warning's meaning from the base rate.** An alarm that catches 95% of faults and cries
   wolf on 2% of good runs, where 1 run in 1,000 has a fault, is right 4.5% of the times it sounds.

### Which method, and where it stops

| Question | Use | Stops when |
|---|---|---|
| The average | t interval | Readings depend on each other, or the tail is heavy |
| The next one, or nearly all | Prediction or tolerance interval | Not normal: 93 readings for the lowest and highest to hold 95% of all, at 95% confidence |
| Counts per hour or per yard | Poisson | Variance is well over the mean: negative binomial |
| Life, some still running | Weibull or lognormal with censoring | Two causes of failure mixed: split them |
| Several readings per unit | t-test on the unit averages, or a mixed model | Under about 10 units: rule 7 |
| Readings over time | Block averages, or a time-series model | A trend or a season is left in |
| Many tests | Holm for a few that matter, false discovery rate for screening | Some tests weren't counted |
| Outside knowledge counts | Bayes, under two priors | They disagree: the data didn't decide |

### Intervals and what they mean

4. **Pick the interval by the promise.** Ten readings, average 50.00, standard deviation 0.100: the
   average is good to ±0.072, the next reading to ±0.237, and 99% of all readings, with 95%
   confidence, lie within ±0.444. A tolerance set from the first is wrong by six times. The last is
   a tolerance interval (fact `psa-tolerance`).
5. **A 95% confidence interval isn't a 95% chance that the truth is inside this one.** The 95% is
   the method's record over many samples (fact `psa-confidence`). For the chance, compute a credible
   interval and report its prior. Trust simulated chains only with four or more and R-hat under 1.01
   (fact `psa-rhat`).
6. **A significant result from a weak study is probably too big.** With 30% power it overstates the
   effect 1.8 times on average, and if one idea in ten works, only 40% of such results are real
   (fact `psa-exaggerate`). Repeat it before planning on that size.

### Dependence

7. **With few groups, test the group averages.** Three machines against three, 20 parts each, no
   real difference, machine spread half the part spread. Share of false alarms at 5% in 600 runs:

   | Analysis | False alarms |
   |---|---|
   | Every part as a separate row | 40% |
   | Clustered errors, as they come | 17% |
   | The same with `use_t=True` | 9% |
   | statsmodels `MixedLM` | 12% |
   | t-test on six averages | 5% |

   Rows 2 and 4 use a normal reference (fact `psa-robust-z`), row 3 a t on 5 degrees of
   freedom. The true t has 4.
8. **Readings in time carry less than they seem.** If correlation fades with distance as r, r², r³,
   n readings are worth n(1 − r)/(1 + r). A straight-line trend test on trendless data gave a
   false trend 25% of the time at r = 0.5 and 52% at 0.8. Two unrelated wandering series of 100
   readings "correlated" 76% of the time: compare their changes, not their levels.

### Causes

9. **Draw the arrows first, then choose what to adjust for.** Adjust for common causes. Don't adjust
   for anything the treatment changes, or for a common effect (fact `psa-collider`).
   - Suppose C drives both X and Y, A drives X and C, and B drives C and Y. X does nothing to Y.
     With one made-up set of strengths, the estimate was 0.47 with nothing adjusted, **−0.20 with
     only C**, and 0.00 with C and A or C and B.
   - Selection does it too. Two unrelated qualities, kept only if their sum was high, correlated at
     −0.62 among the ones kept.
10. **Only the coefficient you planned for has a causal reading.** The others answer other questions
    (fact `psa-table2`).
11. **A total can reverse in every group (Simpson).** Use the groups if the grouping is a common
    cause (rule 9), the total if treatment changed it.

### Regression

12. **Plot what's left over** against the fit, each input and the run order, and find the points
    with a large pull. Noise in a lone input shrinks its slope: 0.7 of its spread
    leaves 67%. Others move too.
13. **Choosing inputs with the same data makes noise significant.** The best 5 of 50 random columns
    on 100 rows passed the overall test 98% of the time, with R² of 0.18. Choose on one half, test
    on the other.
14. **Back from natural logs, the average needs a factor:** e^(s²/2) for normal
    leftovers, 1.38 at spread s of 0.8.

### Lives, tails and gaps

15. **A unit still running is data.** For 20 units with a true B10 (when 10% have failed) of 325 h,
    stopped at 800 h: survivors entered as failures gave 431, left out 270, and censored 338. Say
    which letter is the shape: programs differ (fact `psa-weibull-letters`).
16. **A zero-failure life test rests on an assumed shape.** Give the answer for two shapes.
17. **With a heavy tail, neither the t interval nor the bootstrap covers the average.** On 200
    claims from a Pareto law with index 1.5, the 95% intervals held the truth 73% and 74% of the
    time, and the sample average was low 69% of the time. The top 1% of claims carry 22% of the
    cost. Report the median, a high percentile and the worst case, and cap the exposure.
18. **Filling gaps with the average invents certainty.** With 30% filled, a 95% interval held the
    truth 83% of the time. Use complete rows when gaps are random, and multiple imputation when
    recorded columns explain them. When the missing value itself caused the gap, no method fixes it:
    show best and worst cases.
19. **Give a simulation's own error:** spread over √n. A 1-in-1,000 chance within 10%, at 95%,
    is 384,000.

### Defaults that bite

SciPy 1.18.1, statsmodels 0.15.0, pandas 3.1.2, run here:

| Call | What it does | Do |
|---|---|---|
| `weibull_min.fit(t)` | Also fits a start time. On 20 lives it was often 100 h or more, with none there | `floc=0` |
| `kstest` on a fitted mean and spread | Rejects 0.03% of normal samples, not 5%. With `'norm'` and `args=` this version raised `TypeError` | `goodness_of_fit`, which refits (fact `psa-gof`) |
| `anderson(x)` | A warning and no p-value. Its attributes go in 1.19 (fact `psa-anderson`) | `method='interpolate'` |
| `OLS(y, X)` | No intercept (fact `psa-ols`). R² was 0.996 where the honest figure was 0.04 | `add_constant` |
| `add_constant(X)` | Adds nothing if a column is already constant | `has_constant='raise'` |
| `anova_lm(m)` | Sequential: order matters when group sizes differ (fact `psa-sequential`) | `typ=2` |
| `OLS` with a blank | In y, all `nan`; in X, an error. The formula form drops the row | Count rows used |
| `DataFrame.corr()` | A different set of rows for each pair | `dropna()` first |
| `multipletests(p)` | Holm-Sidak, not the false discovery rate | Name the method |
| `np.std`, `zscore` | Divide by n; pandas `std` by n − 1 | `ddof=1` |

### Worked examples

Each was solved two ways. The numbers are made up.

- **Twelve bearings, 1,500 h each, none failed.** With Weibull shape 2, B10 is at least **1,112 h**
  at 90% confidence. With shape 1.2 it's **910 h**. Check: at that B10, all twelve run 1,500 h
  1 in 10.
- **Two machines of each brand,** 50 parts each, brand averages 1.2 apart, machine spread 0.5, part
  spread 1.0. Rows as independent: t = 8, "certain". By machine: **t = 2.31 on 2 degrees of freedom,
  p = 0.15**. More machines help; more parts don't.
- **A sensor,** 1,000 readings, spread 2.0, r = 0.8. The average is good to **±0.37**, not ±0.12,
  and ±0.1 takes 13,830 readings.

The life bound, and a fit with units still running, to adapt:

```python
import math

from scipy import stats


def b10_no_failures(hours, shape, confidence=0.90):
    """Lower bound on the life 10% fail by; hours has one entry per unit, none failed."""
    total = sum(h**shape for h in hours)
    scale = (total / -math.log(1 - confidence)) ** (1 / shape)
    return scale * (-math.log(0.9)) ** (1 / shape)


assert round(b10_no_failures([1500] * 12, 2)) == 1112
assert round(b10_no_failures([1500] * 12, 1.2)) == 910

failed, running = [212, 340, 415, 498, 560, 633, 701, 764], [800] * 6
data = stats.CensoredData(failed, right=running)
b10 = stats.weibull_min.ppf(0.1, *stats.weibull_min.fit(data, floc=0))
dropped = stats.weibull_min.ppf(0.1, *stats.weibull_min.fit(failed, floc=0))
assert dropped < b10 < 400
```

### Second checks

- Simulate data with no effect, in the shape of yours, and run your whole analysis 1,000 times. Over
  7% false alarms means the method is wrong.
- Shuffle the labels by unit, not row. At 3 against 3, p can't go under 0.10.

## Mistakes

- **"p = 0.03, so a 3% chance it's luck."** That needs the base rate.
- **"Significant here, not there, so they differ."** Test that.
- **Regression to the average called a cure:** the worst machine was due to look better.
- **Testing for normality first.** Small samples often pass; big ones often fail. Plot.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Unit | Rows counted where machines, people or batches were the sample | `BLOCKER` | Rules 2 and 7 |
| Life | Running units dropped or counted as failed | `BLOCKER` | Rule 15 |
| Cause | "Because" from data nobody randomized, with no graph | `BLOCKER` | Rule 9 |
| Interval | A tolerance set from an average's interval | `BLOCKER` | Rule 4 |
| Time | Trend or t-test on readings in sequence, no r given | `GAP` | Rule 8 |
| Defaults | No intercept, no `floc`, row count not reported | `GAP` | The defaults table |

## Why

### Test the whole method on nothing

- **The advice:** run the full analysis on made-up data with no effect.
- **The reason:** it finds dependence, bad defaults and selection together, and each prints
  normally.
- **What others do, and why:** they check assumptions one at a time, as courses teach.
- **What it costs:** twenty lines.
- **When to choose differently:** a standard test on a randomized design, one reading per unit.

### Averages by unit

- **The advice:** reduce each unit to one number before testing.
- **The reason:** it's exact when the design is balanced, and anyone can check it.
- **What others do, and why:** a mixed model handles unequal counts better. With 30 groups it wins.
- **What it costs:** detail within units.
- **When to choose differently:** the question is about change within a unit.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `psa-tolerance` | An interval for most of the items | [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc263.htm) | "There is also a way to cover a fixed proportion of the population with a stated confidence." | 2026-12-29 | 2028-12-29 |
| `psa-confidence` | What 95% doesn't mean | [Morey and others, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4742505/) | "These interpretations of confidence intervals are not correct." | 2026-12-29 | 2028-12-29 |
| `psa-rhat` | When chains agree well enough | [Stan](https://mc-stan.org/learn-stan/diagnostics-warnings.html) | "only fully trust the sample if R-hat is less than 1.01" | 2026-12-29 | 2027-12-29 |
| `psa-exaggerate` | Weak studies overstate | [Gelman and Carlin, 2014](https://sites.stat.columbia.edu/gelman/research/published/retropower_final.pdf) | "when power gets much below 0.5, the exaggeration ratio becomes high" | 2026-12-29 | 2028-12-29 |
| `psa-robust-z` | Normal reference unless told | [statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.get_robustcov_results.html) | "True if the cov_type is nonrobust, and False in all other cases" | 2026-12-29 | 2027-12-29 |
| `psa-collider` | Adjusting for a common effect | [Catalog of Bias](https://catalogofbias.org/biases/collider-bias/) | "Controlling for a collider can induce a distorted association between the exposure and outcome, when in fact none exists." | 2026-12-29 | 2028-12-29 |
| `psa-table2` | Other coefficients mislead | [Westreich and Greenland, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626058/) | "readers can be misled by effect estimates for secondary risk factors from the model" | 2026-12-29 | 2028-12-29 |
| `psa-weibull-letters` | β isn't always the shape | [NIST](https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm) | "To add to the confusion, some software uses" | 2026-12-29 | 2028-12-29 |
| `psa-gof` | Refits each simulated sample | [SciPy, `goodness_of_fit`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.goodness_of_fit.html) | "are always fit to the sample, whether that is the observed data or a Monte Carlo sample" | 2026-12-29 | 2027-12-29 |
| `psa-anderson` | Changed in 1.17 and again in 1.19 | [SciPy, `anderson`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.anderson.html) | "Beginning in 1.19.0, these other attributes will no longer be available" | 2026-12-29 | 2027-06-29 |
| `psa-ols` | You add the intercept | [statsmodels, `OLS`](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html) | "An intercept is not included by default and should be added by the user." | 2026-12-29 | 2027-12-29 |
| `psa-sequential` | The default type | [statsmodels, `anova_lm`](https://www.statsmodels.org/stable/generated/statsmodels.stats.anova.anova_lm.html) | "the results depend on the order of the terms when the design is unbalanced" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST/SEMATECH handbook | Intervals, Weibull | US government work |
| SciPy and statsmodels manuals | Defaults | BSD-3-Clause |
| Morey and others | Intervals | CC BY 4.0 |
| Westreich and Greenland; Gelman and Carlin; Catalog of Bias; Stan | Causes, exaggeration, chains | Copyrighted or their own terms: short quotes |

Percentages without a source are this module's own simulations, 600 to 400,000 made-up samples each,
on 2026-12-29. No text on causal inference, survival or extremes was read for it. No statistician
has reviewed this.
