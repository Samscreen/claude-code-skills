# Small-data statistics

Read this for telling a real change from luck with about 10 to 1,000 records: did faults fall, how
sure are we, how many clean tries are enough, is this week's number news, how to define a measure,
and which defaults in Excel, SciPy and statsmodels mislead.

How many clean starts prove a machine fix is `machine-upkeep`'s; accepting parts from a sample, and
charts on part dimensions, `shop-quality`'s; timing code, `benchmarking`'s; drawing the chart,
`choosing-charts`'; laying out the workbook, `excel-modeling`'s.

## Rules

1. **Say the counts, the size and the range, then the decision.** "Faulty jobs went from 8 of 50 to
   2 of 50. The real drop is somewhere between none and 25 points. Keep counting for a month." Give
   a range as numbers: people trust that nearly as much as a bare figure (fact `sds-range`).
2. **Never write a percentage without its count.** 4% is 2 of 50, likely 1.1 to 13.5%, or 40 of
   1,000, likely 3.0 to 5.4%. Don't average percentages: 1 of 10 and 50 of 1,000 is 5.0%, not 7.5%.
   Add the counts, then divide.
3. **Pick the method by what was recorded.**

   | You have | Use |
   |---|---|
   | Yes or no per item | A Wilson or exact range for each rate; an interval for the difference |
   | Counts in two periods | A binomial test on the total, with `p` the after period's share of the exposure |
   | Days or dollars | Median and 90th percentile, all points plotted, a bootstrap range |
   | One number a week or month | An XmR chart, of each value and its move from the last (rule 6) |
   | A rare event | Time or jobs between events (rule 8) |

   Twelve faults, then 4, over the same number of weeks: luck does that 8 times in 100. That's a
   hint, not proof.
4. **Zero failures isn't a zero rate.** After n clean tries the true rate could still be about 3 ÷
   n, at 95% confidence, one-sided. Thirty clean tries rule out only rates over 9.5%. To claim under
   5% takes 59 clean in a row; under 1%, 299: `=ROUNDUP(LN(0.05)/LN(1-0.01),0)`. A two-sided 95%
   range is wider, 3.7 ÷ n, and it's what most tools print. The tries must be independent: five
   faults from one bad batch are one event.
5. **Decide how long to look before you look.** Checking after each record from the 10th to the
   50th, and stopping at the first "significant" result, found a change that wasn't there 23% of the
   time in our run, not 5%; a published case gives 26% (fact `sds-peek`). Set the end date or the
   count, or use a chart, which is made to be watched.
6. **For a number that comes every week, use an XmR chart, not last month's change.** Center is the
   average; limits are the average plus and minus 2.66 times the average move between neighbors
   (fact `sds-xmr`). With values in D2:D11 and `=ABS(D3-D2)` filled down from E3:

   ```text
   upper   =AVERAGE(D2:D11)+2.66*AVERAGE(E3:E11)
   lower   =AVERAGE(D2:D11)-2.66*AVERAGE(E3:E11)
   ```

   - Inside the limits and no run: ordinary variation. Don't ask anyone to explain it.
   - Six values make a first chart, but recompute as they come until 15 to 20 (fact `sds-points`).
     In our run a steady process gave a false alarm on 4.4% of new points with limits from 6 values,
     2.2% from 10 and 1.0% from 20.
   - Limits come from the data, never from a target or a tolerance. They say what the process does,
     not what the customer wants (fact `sds-voice`).
   - Start new limits only after a known, lasting change, and write its date and cause on the chart.
     Also log what else changed that week: a chart says when, never why.
7. **Pick the run rules once, and few.** A point outside the limits, plus one rule for a drift: a
   run on one side of the center longer than log2(n) + 3, so more than 7 of 20 points (fact
   `sds-runs`). Add all the classic Western Electric rules and false alarms go from one in 371
   points to one in 92 (fact `sds-rules`). Don't add a rule after seeing the data.
8. **For faults a few times a year, chart the gaps.** A monthly count of 0, 0, 1, 0 has nothing to
   show. Plot jobs between faults (a g chart) or days between (a t chart) (facts `sds-gchart`,
   `sds-tchart`). Put the gaps through `x^(1/3.6)`, make the XmR chart, and undo it with `^3.6` for
   the limits. Raw gaps on a plain XmR chart gave a false signal in 40% of steady 20-point series in
   our run; the converted ones, 3%. **These charts show good news in one point and bad news only in
   a run:** the lower limit sits near zero, so watch for a run of short gaps.
9. **Compare like with like.** Same season, same length, same definition, closed periods only. Mark
   a month whose records still arrive as provisional. One change at a time, or you can't say which
   worked. If work is seasonal, chart this year's week against the same week last year.
10. **Define a measure before charting it.** Write down what counts, out of what, from which system
    and field, by whose clock, who fixes it when it breaks, and the date the definition last
    changed. Two reports with one name must agree on both the top and the bottom number, not only
    the percentage. A company system's owner or IT may hold the official one; ask first.
11. **Watch a few, and watch what each could hurt.** A number that becomes a target gets bent (fact
    `sds-goodhart`). Put on-time beside rework, and speed beside scrap. That pairing is our advice,
    not a finding.
12. **There's no magic 30.** Lopsided data can need far more, and even data far fewer (fact
    `sds-thirty`). Plot the points and give the range.
13. **Not significant doesn't mean no difference,** and a small p-value doesn't mean a big one (fact
    `sds-asa`). Halving a fault rate from 10% to 5% takes about 430 records on each side to detect
    four times in five, so a small shop that waits for significance will miss most true gains.
14. **Set the method yourself; these defaults mislead.**

    | Tool | Default | Set instead |
    |---|---|---|
    | statsmodels `proportion_confint` | `normal`: 0 of 30 prints 0% to 0% (fact `sds-sm`) | `method="wilson"` or `"beta"` |
    | SciPy `binomtest` | `p=0.5` (fact `sds-binomtest`) | Your old rate, or the share of exposure |
    | SciPy `ttest_ind` | Equal spread assumed (fact `sds-ttest`) | `equal_var=False` |
    | SciPy `bootstrap` | `BCa` (fact `sds-boot`); all zeros give `nan` | `method="percentile"` for a median, and rule 4 for zeros |
    | Excel `T.TEST` | No default: `type` 1 pairs the rows, 2 assumes equal spread (fact `sds-xl-ttest`) | `=T.TEST(A1:A10,B1:B4,2,3)` |
    | Excel `CONFIDENCE.T` | Wants 0.05, not 0.95, and returns half the range (fact `sds-xl-conf`) | Average plus and minus it |
    | Excel `BINOM.DIST` | FALSE gives exactly k, not k or fewer (fact `sds-xl-binom`) | `TRUE` |

    With spreads far apart, one pair of lists gave 0.41 under equal spread and 0.64 without. On 7
    lead times with one of 30 days, `BCa` ran the median up to 30, and `percentile` to 5.
15. **Have an assistant write the code, then run it yourself.** Ask which method, one-sided or two,
    and what it assumes. Check one number by hand. Never take a p-value it typed from its head.

### Check it in Python or Excel

Works the same on Windows and Linux, with SciPy 1.18.1 and statsmodels 0.15.0:

```python
from itertools import pairwise
from statistics import mean

from scipy.stats import binomtest, fisher_exact
from statsmodels.stats.proportion import confint_proportions_2indep, proportion_confint


def rate(bad: int, total: int) -> str:
    low, high = proportion_confint(bad, total, method="wilson")
    return f"{bad} of {total}: {bad / total:.1%}, likely {low:.1%} to {high:.1%}"


def xmr(values: list[float]) -> tuple[float, float, float]:
    center = mean(values)
    reach = 2.66 * mean(abs(b - a) for a, b in pairwise(values))
    return center - reach, center, center + reach


print(rate(8, 50), "|", rate(2, 50), "|", rate(0, 30))
print(confint_proportions_2indep(8, 50, 2, 50))  # the drop: -0.002 to 0.248
print(fisher_exact([[8, 42], [2, 48]]).pvalue)  # 0.092
print(binomtest(4, 16, p=0.5).pvalue)  # 12 faults, then 4, equal weeks: 0.077
```

In Excel or LibreOffice, the exact 95% range for k in A2 out of n in B2:

```text
low    =IF(A2=0,0,BETA.INV(0.025,A2,B2-A2+1))
high   =IF(A2=B2,1,BETA.INV(0.975,A2+1,B2-A2))
```

## Mistakes

- **The textbook interval on small counts.** For 8 of 50 against 2 of 50 it gives 0.5 to 23.5 points
  and looks like proof; the better one includes zero.
- **"Down 40% from last month."** Without the counts and the usual swing, it's noise read aloud.
- **Limits from the standard deviation of all the data.** A shift widens them and hides itself.
- **Reading a wide range as "no effect".** It means "can't tell yet".
- **A bigger sample of a biased log.** More records don't cure faults nobody wrote down.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Zero called safe | "No failures" with no count, on a safety matter | `BLOCKER` | Rule 4 |
| Unsafe default | `proportion_confint` with no `method` | `BLOCKER` | `wilson` or `beta` |
| Bare percentage | No count beside it | `GAP` | Rule 2 |
| Peeking | Stopped the day it looked good | `GAP` | Rule 5 |
| Undefined measure | No written top, bottom and source | `GAP` | Rule 10 |
| Limits from targets | Chart limits equal the goal | `DRIFT` | Rule 6 |

## Why

- **The reason:** with few records luck is large, and people see patterns in it. A range and a chart
  show how large.
- **What others do:** NIST teaches the individuals chart, hospitals chart days between events, and
  the statisticians' association warns against a bare p-value.
- **What it costs:** two extra columns, and saying "not sure yet" out loud.
- **When to choose differently:** if being wrong is cheap, act on the hint and keep counting. For a
  safety, legal or medical decision, ask a statistician.

## Facts

"Our run" is our own simulation and sums, 2026-12-28: 4,000 or more made-up series each.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sds-xmr` | 3 ÷ 1.128 is 2.66; the worked example gives 45.82 and 55.80 | [NIST](https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm) | "use the moving range of two successive observations" | 2026-12-28 | 2027-12-28 |
| `sds-rules` | What more rules cost | [NIST](https://itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm) | "every 371 points on the average" and "about once in every 91.75 points" | 2026-12-28 | 2027-12-28 |
| `sds-points` | Six to start | [Wheeler, 2012](https://spcpress.com/pdf/DJW240.pdf) | Checked by hand, 2026-12-28: “this argues against extending the limits from a short baseline to future values” | 2026-12-28 | 2027-12-28 |
| `sds-voice` | Limits aren't tolerances | [Wheeler, 1996](https://www.spcpress.com/pdf/DJW090.pdf) | Checked by hand, 2026-12-28: “The Natural Process Limits are the voice of the process.” | 2026-12-28 | 2027-12-28 |
| `sds-runs` | Works from 10 points | [qicharts2](https://cran.r-project.org/web/packages/qicharts2/vignettes/qicharts2.html) | "a run of more than round(log2(24) + 3) = 8 would suggest a shift in the process" | 2026-12-28 | 2027-12-28 |
| `sds-gchart` | Counts between rare events | [Minitab](https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/rare-event-charts/g-chart/before-you-start/overview/) | "monitor the number of opportunities or, in many cases, the number of days between rare events" | 2026-12-28 | 2027-12-28 |
| `sds-tchart` | The power that evens out gaps | [qicharts2's code](https://raw.githubusercontent.com/anhoej/qicharts2/master/R/helper.functions.R) | "x$y^(1 / 3.6)" | 2026-12-28 | 2027-12-28 |
| `sds-peek` | Checked after every visitor | [Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) | "Try 26.1%" | 2026-12-28 | 2027-12-28 |
| `sds-range` | Five experiments, 5,780 people | [PNAS, 2020](https://pure.rug.nl/ws/files/131063442/7672.full.pdf) | Checked by hand, 2026-12-28: “only a small decrease in trust in numbers” | 2026-12-28 | 2027-12-28 |
| `sds-goodhart` | Ways a target goes wrong | [arXiv 1803.04585](https://arxiv.org/abs/1803.04585) | "several distinct failure modes" | 2026-12-28 | 2027-12-28 |
| `sds-thirty` | 22 billion simulated regressions | [arXiv 2409.06413](https://arxiv.org/abs/2409.06413) | "overly conservative in some cases and insufficient in others" | 2026-12-28 | 2027-12-28 |
| `sds-asa` | The statement on p-values, 2016 | [ASA](https://events.gwdg.de/event/482/attachments/391/581/ASA_statement.pdf) | Checked by hand, 2026-12-28: “larger p-values do not imply a lack of importance or even lack of effect” | 2026-12-28 | 2027-12-28 |
| `sds-sm` | statsmodels 0.15.0 | [statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html) | "alpha=0.05, method='normal'" | 2026-12-28 | 2027-06-28 |
| `sds-binomtest` | SciPy's exact test | [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html) | "p=0.5, alternative='two-sided'" | 2026-12-28 | 2027-06-28 |
| `sds-ttest` | Student's, not Welch's | [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html) | "equal_var=True" | 2026-12-28 | 2027-06-28 |
| `sds-boot` | 9,999 resamples | [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) | "method='BCa'" and "n_resamples=9999" | 2026-12-28 | 2027-06-28 |
| `sds-xl-ttest` | Type 3 is unequal spread | [Microsoft](https://support.microsoft.com/en-us/excel/functions/t-test-function) | "T.TEST(array1,array2,tails,type)" | 2026-12-28 | 2027-12-28 |
| `sds-xl-conf` | Alpha, not confidence | [Microsoft](https://support.microsoft.com/en-us/excel/functions/confidence-t-function) | "an alpha of 0.05 indicates a 95 percent confidence level" | 2026-12-28 | 2027-12-28 |
| `sds-xl-binom` | What TRUE returns | [Microsoft](https://support.microsoft.com/en-us/excel/functions/binom-dist-function) | "the probability that there are at most number_s successes" | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST/SEMATECH e-Handbook | XmR, rules | US government work |
| Wheeler; ASA; PNAS; Minitab; Microsoft; Evan Miller | Limits, wording, tools | All rights reserved: short quotes |
| SciPy, statsmodels | Defaults, sums | BSD-3-Clause |
| qicharts2; the two arXiv papers | Runs, gaps; targets, 30 | GPL-3.0, formula only; authors' own terms, short quotes |
