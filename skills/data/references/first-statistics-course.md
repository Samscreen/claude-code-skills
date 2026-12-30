# First statistics course

Read this for statistics from the start: describing readings, sampling, chance, ranges, and which
test fits. Did a change help, how many to check, two machines that differ, a supplier's claim, an
odd reading.

It builds on `algebra-geometry-and-trigonometry`, and a little calculus for the probability. Further
on, `small-data-statistics` has rates and ranges from few records, `probability-and-statistics`
linked readings, causes and lives, `designing-experiments` planning the trial, and `shop-quality`
lot plans.

## Rules

### What to measure first

| Job | Ask or measure before any arithmetic | Without it |
|---|---|---|
| Did the change help? | Same items before and after? How picked? What was left alone? | The worst ones improve by themselves |
| How many to check? | One lot, or a running process? How bad is too bad, how sure? | No number exists (fact `fsc-n`) |
| Do two machines differ? | Same stock, gauge and day, in mixed order? What difference would matter? | You test the stock or the day |
| Is the supplier's claim true? | Which boxes, drawn how? A claim for a lot or a year? | One bad box speaks for twenty |
| Is this reading odd? | Its place in the order; a second reading there | You delete the news |
| More rejects on nights? | Pieces made by each shift | Counts mislead |

### The basics

1. **A sample stands for a population only if every item had a fair chance of being picked.** Draw
   at random, or every tenth from a random start.
2. **Plot first.** The mean is the balance point, the median the middle. If they disagree, the data
   are lopsided. The standard deviation s is the usual distance from the mean: √(Σ(x − mean)²/(n −
   1)). The middle half lies between the quartiles.
3. **The mean of n readings wanders less than one reading:** its standard error is s/√n. Four times
   the readings halve it, if they don't affect each other.
4. **A 95% range for a mean (a confidence interval) is mean ± t·s/√n.** Of ranges made this way, 95%
   hold the true mean. t depends on n − 1, the degrees of freedom: 4.30 for 3 readings, 2.78 for 5,
   2.26 for 10, 2.05 for 30.
5. **A p-value says how often you'd see this or more if nothing had changed** (the null hypothesis).
   It isn't the chance that luck did it. Report the range first.
6. **"No difference found" isn't "the same".** You choose the risk of a false alarm (type I error).
   The risk of a miss (type II; power is 1 minus it) follows from the count and the real difference
   (fact `fsc-miss`).

### Chance

7. **The rules.** Either: P(A) + P(B) − P(both). Both: P(A) × P(B given A). Multiply plain chances
   only when neither affects the other. At least one: 1 − P(none). To turn P(A given B) around, see
   `probability-and-statistics`. Picking k of n in any order: C(n, k) = n!/(k!(n − k)!).
8. **Averages add always; variances (s², or V) add only with no correlation.** In general V(X + Y) =
   V(X) + V(Y) + 2·cov(X, Y). Two sheets with s = 0.002 in. stack to 0.0028, or 0.0038 from one
   coil, correlated 0.8. No correlation doesn't prove independence.
9. **Pick the distribution by how the number arises:**

| Distribution | Arises from | Mean, spread | Stops when |
|---|---|---|---|
| Binomial | Yes or no, n tries, fixed chance p: C(n, k)·pᵏ(1 − p)ⁿ⁻ᵏ | np, √(np(1 − p)) | Faults come in clumps |
| Hypergeometric | The same from a small lot, not put back | np, less spread | Lot over 20 times the sample: use binomial |
| Poisson | Events in a stretch of time or area: e⁻ᵐmᵏ/k! | m, √m | Events trigger each other |
| Exponential | Gap between such events, average g = 1/rate | g, g | Things wear: it says an old part is as good as new |
| Normal | Many small effects added | Any | Far tails, lifetimes, anything close to a floor of zero |

   Panels average 1 bad hole. By Poisson, 37% have none and 8% have three or more. Normal: 68%
   within 1 s, 95% within 2, 99.7% within 3; look up z = (x − mean)/s.
10. **Why averages look normal:** as n grows, the mean settles on the true one (the law of large
    numbers), and its scatter turns bell shaped (the central limit theorem), slowly if lopsided. The
    95% t range held the truth 88% of the time on five skewed exponential readings, 93% on 30, and
    88% on 30 from a long-tailed lognormal (log spread 1).
11. **For proofs,** the moment generating function is the mean of e^(tX): its slopes at t = 0 give
    the mean and mean square. Sum a joint table over one variable to get the other's own.

### Choose the test by how the data were collected

| Collected as | Test | By hand | Stops when |
|---|---|---|---|
| One set against a stated mean | One-sample t | (mean − claim)/(s/√n) | Lopsided and few |
| The same items twice, or pairs side by side | **Paired t:** one-sample t on the differences | n is the number of pairs | Pairs scrambled |
| Two separate groups | Welch's t | Difference/√(s₁²/n₁ + s₂²/n₂); degrees, to be safe, the smaller n − 1 | One setup's parts counted as many |
| Three or more groups | One-way ANOVA, then Tukey | F = spread between ÷ spread within | Spreads differ: Welch's ANOVA, then Games-Howell |
| Good or bad, against a claim | Exact binomial | Sum the terms | One box |
| Good or bad, the same items twice | McNemar's (fact `fsc-twice`): exact binomial at one half on the items that changed | 9 one way, 1 the other: p = 0.02 | Under 6 changed: can't reach 5% |
| Good or bad, two or more **separate** groups; or counts in a table | Chi-square, (rows − 1)(columns − 1) degrees | Σ(seen − expected)²/expected, with expected = row × column ÷ total | Any expected under 5 (fact `fsc-five`): use Fisher's |
| Events, with different output or hours | Exact binomial on the total, at each one's share of the output | Night shift, below | Share unknown |
| Two measurements on each item | Straight line and correlation r | Slope b = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)², start ȳ − b·x̄; r² is the share of the scatter explained | A curve, a far-off point, beyond the data |
| Few and lopsided | Shuffle the labels (pairs: flip signs), and count results as big | The code | Under 4 a side or 6 pairs; unequal spreads with unequal counts |

12. **Pair whenever you can,** one to one (fact `fsc-pair`). It takes the item's own size out of the
    noise.
13. **Don't run t tests on every pair.** With equal machines, at least one pair "differs" 12% of the
    time with three machines and 29% with five. ANOVA asks once, then Tukey's method covers the
    pairs together.
14. **For two groups use Welch's, not "equal spreads".** With 5 readings from a machine three times
    as erratic as one with 25, the equal-spread test cried wolf 30% of the time. Welch's: 5%.
15. **A line's range isn't the next reading's.** Near the middle of seven points scattered 0.29
    about theirs, the line was good to ± 0.29, the next reading to ± 0.79. A strong r doesn't prove
    a cause.
16. **Shuffling and ranks can't reach 5% on tiny sets.** Four against four can. Three against three
    stops at 10%, five pairs at 6%.

### Five jobs, worked

Each solved two ways, on made-up numbers.

- **Did resharpening on a new wheel help?** Eight dies, parts per grind before and after, in the
  code. Differences average **18.8 parts**, s = 9.6, so t = 18.75/(9.59/√8) = 5.53, p = 0.0009,
  range 11 to 27. Flipping the signs all 256 ways gives 0.008. As two groups, p = 0.67: the dies
  differ more than the wheel does. **If those dies were picked for being worst, stop.** Say machines
  average 8.0 hours down a month, the five worst 14.2, and months correlate 0.5. With nothing done,
  expect 8.0 + 0.5 × 6.2 = 11.1, so 11.0 is no gain. Picking the worst makes such a rebound likely
  (fact `fsc-rebound`). Treat half, chosen by coin.
- **Do three machines differ?** Five parts each: 10.03, 10.05 and 10.07 mm. Between: 5 × 0.0008 ÷ 2
  = 0.0020. Within: 0.003 ÷ 12 = 0.00025. **F = 8.0, p = 0.006**, and shuffling agrees. Welch's
  version, which doesn't assume equal spreads, says 0.015. Tukey's gap is 0.027, so only the first
  and third differ, by 0.013 to 0.067.
- **"No more than 1% cracked."** Three of 60 were. At 1%, that or worse has a 2.2% chance, and the
  95% range on 3 of 60 is 1.0% to 13.9% (exact). But all 60 came from the top box. If cracks run in
  boxes (correlation 0.1), one box does this 7% of the time. Hold the lot, draw 3 from every box,
  and use the contract's sampling plan.
- **How many to check?** *For a mean* good to ± E: (1.96·s/E)², so s = 0.004 and E = 0.001 take 62,
  or 64 with t. *For bad ones in one lot,* find none, and 31 of 40 rules out 2, 51 of 200 rules out
  10, 258 of 1,000 rules out 10. The usual 59 for "under 5%" is for an endless stream. Where a
  failure could hurt someone, the code and a certified inspector set the checks.
- **An odd reading.** 5.01, 5.02, 5.00, 5.01, **5.31, 5.32**, 5.02, 5.00, 5.01, 5.01. Grubbs' test
  passes the largest, G = 1.93 against 2.29: it looks for one (fact `fsc-grubbs`), and two hide each
  other. The median is 5.01. Measure there again, and find out why before removing one (fact
  `fsc-why`). "Beyond 3 s" can't flag anything when s comes from the same 10 readings: the most
  possible is 2.85. "Beyond 2 s" flags 23% of clean sets of 10.

**More rejects on nights?** Days had 40, nights 30, and against an even split p = 0.28. But days
made 8,000 pieces and nights 3,000. So expect 51 and 19: **p = 0.005**.

```python
from itertools import product
from math import comb, sqrt
from statistics import mean, stdev

before = [412, 365, 498, 287, 540, 330, 455, 389]
after = [436, 371, 531, 300, 552, 361, 470, 405]
d = [a - b for a, b in zip(after, before)]
t = mean(d) / (stdev(d) / sqrt(len(d)))
flips = [abs(sum(s * x for s, x in zip(signs, d))) for signs in product((1, -1), repeat=len(d))]
p_flip = sum(f >= abs(sum(d)) for f in flips) / len(flips)
assert round(t, 2) == 5.53 and p_flip == 2 / 256


def at_least(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


assert round(at_least(3, 60, 0.01), 3) == 0.022
assert round(at_least(30, 70, 3 / 11), 3) == 0.004  # one side only
assert comb(38, 31) / comb(40, 31) < 0.05 < comb(38, 30) / comb(40, 30)  # 31 of 40
```

### When it goes wrong in use

| What you see | Likely cause | What tells them apart |
|---|---|---|
| The gain fades in a month | Rebound from picking the worst; best of many tries | An untreated twin group; run it again |
| p tiny, no visible difference | Many rows, or linked ones | Its range; count setups, not parts |
| Walk-by average over the records | Long items get caught more: mean 600 ft, s 420 shows 894 | Total length ÷ items |
| r near 0.9 on monthly averages | Something shared by the month moves both, and averaging hides the rest: 0.20 per item became 0.88 on averages of 30 | Plot the items |

**Defaults that bite** (SciPy 1.18.1): `chi2_contingency` corrects two-by-two tables (fact
`fsc-yates`), so 8 of 50 against 2 of 50 gives 0.096, not 0.046. `f_oneway` assumes equal spreads
unless `equal_var=False` (fact `fsc-equal`). `wilcoxon` drops ties at zero, so say how many. Rank
tests don't compare medians: two sets of 40 with equal medians, one lopsided up and one down,
"differed" 32% of the time.

**Try these:** five 1-in-50 leaks, at least one? *(9.6%.)* Mean 50.2, s = 0.6, n = 9, against 50?
*(t = 1.0.)*

## Mistakes

- **Paired data tested as two groups,** pass or fail data too.
- **Percentages put in a chi-square.** It takes counts.
- **One-sided chosen after seeing which way it went.** Double it.
- **"The ranges overlap, so no difference."** Test the difference.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Draw | One box, coil or setup standing for all | `BLOCKER` | Rule 1 |
| Test | Doesn't match how data were collected | `BLOCKER` | The test table |
| Exposure | Counts with no pieces made or hours | `BLOCKER` | The reject example |
| Picked | Worst ones treated, none left alone | `GAP` | The first job |
| Size | A p-value alone | `DRIFT` | Rule 5 |

## Why

### Choose by the collecting, before the numbers

- **The advice:** name the test from how the data will be collected, and write it down.
- **The reason:** pairing, shared setups and unequal output don't show in the columns.
- **What others do, and why:** paste two columns into a t test, which asks nothing.
- **What it costs:** a talk.
- **When to choose differently:** a first look.

### Shuffle as the second check

- **The advice:** swap labels at random and count results as extreme as yours.
- **The reason:** it needs no bell curve, and it shows what a p-value is. It does need equal spreads
  or equal counts: in rule 14's case it cried wolf 28% of the time.
- **What others do, and why:** formulas also give ranges.
- **What it costs:** ten lines.
- **When to choose differently:** spreads differ: trust Welch's. Rows linked: shuffle whole setups.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fsc-n` | What a count needs first | [NIST, sample sizes](https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm) | "there is no correct answer without additional information" | 2026-12-29 | 2028-12-29 |
| `fsc-miss` | Who sets the risk of a miss | [NIST, statistical tests](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm) | "is not chosen by the user but is determined, as one might expect, by the magnitude of the real discrepancy" | 2026-12-29 | 2028-12-29 |
| `fsc-five` | When chi-square holds | [SciPy, `chi2_contingency`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html) | "the test should be used only if the observed and expected frequencies in each cell are at least 5" | 2026-12-29 | 2027-12-29 |
| `fsc-yates` | A default on 2 × 2 tables | [SciPy, `chi2_contingency`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html) | "If True, and the degrees of freedom is 1, apply Yates’ correction for continuity." | 2026-12-29 | 2027-12-29 |
| `fsc-pair` | What paired means | [NIST, two-sample t](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm) | "there is a one-to-one correspondence between the values in the two samples" | 2026-12-29 | 2028-12-29 |
| `fsc-rebound` | Regression to the mean | [FHWA-HRT-17-082](https://www.fhwa.dot.gov/publications/research/safety/17082/005.cfm) | "regression to the mean is likely to result in a natural decrease in the number of crashes in the after period" | 2026-12-29 | 2028-12-29 |
| `fsc-grubbs` | One at a time | [NIST, Grubbs' test](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h1.htm) | "is used to detect a single outlier in a univariate data set" | 2026-12-29 | 2028-12-29 |
| `fsc-why` | Before removing one | [NIST, outliers](https://www.itl.nist.gov/div898/handbook/prc/section1/prc16.htm) | "one should try to understand why they appeared" | 2026-12-29 | 2028-12-29 |
| `fsc-equal` | ANOVA's default | [SciPy, `f_oneway`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html) | "perform a standard one-way ANOVA test that assumes equal population variances" | 2026-12-29 | 2027-12-29 |
| `fsc-twice` | Same items, yes or no | [NIST Dataplot, McNemar](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm) | "difference between the probability of a (0,1) pair and the probability of a (1,0) pair" | 2026-12-30 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST handbook, Dataplot | Tests, outliers, counts | US government work |
| SciPy manual | Defaults | BSD-3-Clause |
| FHWA | Rebound | US government work |
| Grinstead and Snell; MIT OpenCourseWare | Quotes in the equation file | GNU FDL; CC BY-NC-SA 4.0 |

Percentages with no source were simulated here on thousands of made-up sets. No statistician has
reviewed this.
