# Six sigma and variation

Read this for finding why parts or paperwork come out different: DMAIC, 8D, five whys, Pareto,
control charts, Cp and Cpk, gauge studies, sigma levels, yield, the cost of poor quality, short
runs, and writing a procedure on any.

`improvement-programs` holds which program to pick; `shop-quality` first pieces, holds and sampling;
`small-data-statistics` weekly numbers; `designing-experiments` trials; `reliability-and-risk` FMEA;
`work-instructions` how to write a procedure. It builds on averages, standard deviation and the
normal curve (`probability-and-statistics`).

## Rules

### The basics

- **Everything varies.** Sigma, the standard deviation, says how much.
- **Common causes are always there,** and only a changed process removes them. **Special causes come
  and go:** find one that day. A control chart tells the two apart.
- **Leave a steady process alone.** Once the job is set, correcting for each miss makes the spread
  41% bigger, by our sums.
- **Steady isn't good.** Control limits come from the process, tolerances from the customer.
- **Check the gauge, then whether it's steady, then whether it's capable.** A Cpk from an unsteady
  process predicts nothing.
- **Ask what in the work allowed it, never who.** People stop reporting what gets them blamed.

### What a procedure on this needs

Name one owner for each.

| Starts when, and why | Who | Steps, in order | Record | Limits to state | Checked by, and when | Fails when |
|---|---|---|---|---|---|---|
| **Corrective action (8D).** A bad part shipped, or a fault came back: keep it gone | Quality leads; the crew finds the cause | Same day, before any meeting: stop; hold every suspect part, in process, in stock and shipped; tell the customer if any shipped. Team; describe with numbers; find the cause and how it got out; test both; prove a fix; put it in; spread it to like jobs; close | One page: facts, parts held, cause, proof, dates | Which problems qualify; hours to hold; who calls the customer, releases and closes. If it could hurt someone, the owner decides that day whether users must stop | Someone else, over 3 ÷ the old bad share of setups (one in six: 18) | The cause is "operator error" |
| **DMAIC project.** A repeated defect costs over your set figure, cause unknown | Sponsor, leader, crew | Define: defect, cost, goal, end date. Measure: check the gauge, count it as it is. Analyze: test causes until one accounts for it. Improve: try the fix small, count the same way. Control: write who watches what, and what they do. Sponsor's yes between each | Counts before and after, proof, control plan | Smallest loss worth it | Sponsor, same count at 30 and 90 days | No count before, no owner after |
| **Control chart.** Like jobs repeat, and drift would cost | Operator plots and acts; supervisor removes causes | Pick one feature and the jobs that share it (rule 7). Check the gauge. Write what reading, who, when. Take about 20; look into any outside; set limits. Plot each as it's taken. On a signal, rule 3 | Chart with each signal's cause | Run rules; who stops work; new limits only after a known, lasting change | Supervisor, weekly: is each signal answered? | Limits come from tolerances, or nobody acts |
| **Capability study.** A customer asks, or before quoting a tight tolerance | Quality runs it; engineering decides | Gauge study. Steady chart. One or two parts from each of 25 or more setups. Plot: bell-shaped? Ppk and its low end. Decide | Data by setup, in order | Setups, parts and the low end that passes; if short, check every part | Engineering, after a new tool, steel or machine | Many parts, few setups |
| **Gauge study.** The tolerance is tight for the gauge, or two people disagree | Quality; those who measure | Check calibration. Ten parts across the real range, two or three people, twice each, mixed order, readings hidden. Split gauge from person (`shop-quality` rule 6) | Every reading; percent of tolerance | Under 10% passes, over 30% fails; who decides between | Quality, after repair or with new people | Each sees the last reading |
| **Cost of poor quality.** Yearly, or before choosing a project | Accounting owns rates; supervisors count | List scrap, rework, sorting, remakes and freight, credits, returns, warranty. Count a month from job records. Price each hour once; keep cash apart. Rank; pick one; recount the same way | One table | What counts; the rate; what's a guess | Accounting, before anyone quotes it | Estimates pile up |

Ford's own 8D protects the customer before it forms the team (fact `sgm-8d`).

**Reading a Pareto chart:** rank by cost as well as count, check that the order lasts, then split
the top bar. **A cause-and-effect diagram is a list of guesses.** Test one by taking it away. Put it
back only on scrap, where it can't hurt anyone.

**A filled-in corrective action,** made up:

> **Problem:** holes 2 mm off on 14 of 200 frames, in 2 of 12 setups, all brake 2. **Held:** 36
> in stock. **Shipped:** 164: customer told that day, all checked. **Owner:** quality lead.
> **Cause:** a loose back-gauge finger. Loosened, on scrap, the error came back; tightened, it went.
> **Why it got out:** only first pieces were checked. **Fix:** locking screw; check last pieces too.
> **Proof:** 20 clean setups; at one bad in six, luck does that 3% of the time. **Closed by:** a
> second supervisor.

### Rules that go wrong most

1. **DMAIC mends a process; DMADV** (define, measure, analyze, design, verify) **makes a new one.**
2. **Five whys follows one chain, so branch it:** why it happened, and why it got out. Show evidence
   at each step.
3. **Write the reaction plan before the first point.** Stop. Measure again, with the gauge checked.
   - **Outside the tolerance:** hold the job back to its last good piece, or all of it if there's
     none (`shop-quality`).
   - **Outside the limits only:** that piece is good, and it clears no other. Hold the job, set it
     right, and measure every piece made at the old setting.
   - **Either way,** ask what changed (material, tool, program, person, setup), fix it or call the
     named person, and write the cause on the chart. None found? Write that, and check all
     through the job. If earlier jobs could have it, hold those too. If any shipped, tell the
     customer.
4. **Pick the chart by the data:**

   | Data | Chart | Stops when |
   |---|---|---|
   | One reading a setup or day | Individuals (XmR) | Neighbors are linked |
   | 2 to 9 pieces each time, one long run | Average and range | Setups vary as much as parts: then it flags 22% of good jobs |
   | Share bad of n | p | n times the share is under about 5 |
   | Defects per frame or drawing | c, or u if size varies | Defects cluster |
   | Like jobs, many part numbers | Deviation from nominal (XmR) | Centers or spreads differ: rule 7 |
   | Families with different spreads | Standardized: (deviation − family average) ÷ its sigma | That sigma is a guess |
   | A small, lasting drift | EWMA | You need one-off faults |

   **XmR limits:** average ± 2.66 × the average move between neighbors. **Average and range, 5
   pieces:** ± 0.577 × the average range. **p:** ± 3√(p(1 − p)/n). **c:** ± 3√c.
5. **Use two run rules at most.** False alarm rates nearly add. A steady process puts a point past 3
   sigma every 370 points. Add 8 in a row on one side: every 153. All four Western Electric: 92
   (fact `sgm-weco`). All eight Nelson: 73.
6. **On short runs, chart the machine, not the part number,** and leave out Cpk for one small order.
   Plot one as-found reading a setup, less its nominal: the first bend, on a trial piece, before
   anyone corrects it. Corrected readings hide the shift.
   - **Only if** like jobs come most days, the tolerance is at least 4 sigma each way, and someone
     will act. Tighter than that, the first-piece check sees a shift about as soon.
   - **It's optional, and it releases nothing.** First and last pieces do that.
   - Six points make a rough start, 20 a fair one. Shewhart's 25 samples of four are for claiming
     control (fact `sgm-25`). This rests on simulation: we found no measured case from a job shop.
7. **Chart together only jobs with the same center and spread.** For bends: one machine, one tooling
   set, one kind of steel, like thickness. With families centered 2 sigma apart, a 3-sigma shift
   showed 11% of the time, not 50%. With one family three times wider, 6% of its good points
   signaled, and the narrow one's 3-sigma faults showed 3% of the time. Limits came from 20 setups.
8. **A Cpk or Ppk without its count is a guess.** Cpk is the distance from the average to the nearer
   limit ÷ 3 sigma; Cp is the whole tolerance ÷ 6 sigma. For a true 1.33 near one limit:

   | Parts, each its own setup | 95% of studies read | Reading that shows 1.33 |
   |---|---|---|
   | 10 | 0.88 to 2.47 | 2.22 |
   | 30 | 1.04 to 1.81 | 1.72 |
   | 50 | 1.10 to 1.67 | 1.61 |

   The last column is at 95% confidence, one-sided. From 25 setups up, a reading C has a low end
   near C − 1.645√(1/(9n) + C²/(2(n − 1))). NIST names 50 independent values, then 100 (fact
   `sgm-50`). Fifty parts from five setups, varying as much as parts do, read 0.97 to 2.06. Measure
   every part of a small order.
   - **It assumes a bell shape.** 1.33 is then 33 bad per million; for hole position, about 565.
     Flatness, runout and burr height are lopsided too: count the bad, or get the curve fitted.
9. **Ask for Ppk.** It uses all the spread. Cpk uses only what's inside samples: with setups varying
   as much as parts, it reads 1.41 times Ppk.
10. **Judge pass or fail calls by kappa:** 0 is chance, 1 is perfect. Agreeing on 94 of 100 welds
    can be 0.22 when few are bad. Test on about half bad, with borderline ones. On the floor, hold
    any piece either one fails.
11. **Rolled yield shows hidden rework.** Multiply each step's share right first time: 98%, 95%, 90%
    and 97% make 81%.
12. **A sigma level depends on what's counted.** Forty defects in 1,000 frames is 1.8 sigma a frame,
    or 4.9 with the 1.5 added and 100 chances claimed for each. Report defects per unit.

### The 1.5 shift

"Six sigma is 3.4 per million" (fact `sgm-34`) holds only after moving the average 1.5 sigma: one
tail past 4.5. Centered, both tails past 6 are **2 per billion**. Bender, 1962, had multiplied
tolerance stacks by 1.5, because operators state two-thirds of the true spread (fact `sgm-bender`).
A trade page says Motorola saw 1.4 to 1.6, with no data (fact `sgm-motorola`).
Mikel Harry, its promoter, later wrote that it isn't a literal shift (fact `sgm-harry`). We found no
published measurements, and couldn't read Bill Smith's 1993 paper.

### Worked examples

Made up, each worked two ways.

- **Short runs.** As-found bend error over 12 setups, in the code: limits −0.92° to 1.11°. The 13th
  reads 1.4°. Inside ±2°, that piece is good; the job isn't cleared. If its parts spread 0.35°
  around 1.4°, 4% are out, and three more pieces miss that 88% of the time.
- **Sorting.** Centered, Cp 1.00, gauge at 30% of tolerance: 24% of the bad parts pass. Sandia's
  guard band, √(1 − 1/R²) of the limit, with R the tolerance each way over the uncertainty (fact
  `sgm-guard`), says accept to 98%, and **still passes 19%**. Taking off the whole uncertainty, to
  80%, passes 0.6% of the bad and rejects 1.9% of the good. Do that where a bad part matters, and
  get a better gauge where it could hurt someone.

```python
from statistics import mean


def xmr(x):
    reach = 2.66 * mean(abs(b - a) for a, b in zip(x, x[1:]))
    return mean(x) - reach, mean(x) + reach


low, high = xmr([0.3, -0.2, 0.1, 0.4, -0.1, 0.2, 0.0, 0.5, -0.3, 0.1, 0.2, -0.1])
assert round(low, 2) == -0.92 and round(high, 2) == 1.11 < 1.4
```

**Second checks:** plot in time order. Would another result change the choice?

## Mistakes

- **Adjusting after every part, once the job is set.** Wait for a signal. Bringing first pieces to
  print is setup, and right: go by the average of two.
- **"Poor quality costs 20% of sales."** Passed on from Juran (fact `sgm-copq`); we found no data
  behind it.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | A sample, chart or Cpk releases a part that could hurt someone | `BLOCKER` | Check every one |
| Shipped parts | A corrective action silent on them | `BLOCKER` | Hold, and tell the customer |
| Cpk | No count of setups, no chart | `GAP` | Rule 8 |
| Sigma level | Chances per unit unstated | `DRIFT` | Defects per unit |

## Why

### Chart the machine, not the part number

- **The advice:** one deviation chart a machine and feature, across like jobs, if rule 6 is met.
- **The reason:** on like jobs, the machine's error repeats from part to part.
- **What others do, and why:** drop charts on short runs. They're right for one part number, or
  where nobody would answer a signal.
- **What it costs:** a reading a setup, and time at each signal.
- **When to choose differently:** few like jobs, or a tight tolerance.

### Give the range with the index

- **The advice:** pass on the low end.
- **The reason:** near one limit, a true 1.00 reads 1.33 or better in 19% of ten-part studies.
- **What others do, and why:** quote one number: the form has one box.
- **What it costs:** more setups.
- **When to choose differently:** the customer's rule sets it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sgm-8d` | Before D1, the team | [Ford to NHTSA, 2024](https://static.nhtsa.gov/odi/inv/2023/INRL-EA23002-13507.pdf) | "If necessary, perform Emergency Response Actions (ERAs) to protect the customer" | 2026-12-29 | 2028-12-29 |
| `sgm-34` | The claim | [EPA](https://www.epa.gov/sustainability/lean-thinking-and-methods-six-sigma) | "equates to approximately 3.4 defects per million opportunities" | 2026-12-29 | 2027-12-29 |
| `sgm-bender` | Where 1.5 began | [Scholz, 1995](https://faculty.washington.edu/fscholz/DATAFILES498B2008/TOLSTACK.pdf) | "operators will usually give you 2/3 of the true spread" | 2026-12-29 | 2028-12-29 |
| `sgm-motorola` | No data shown | [iSixSigma](https://www.isixsigma.com/dmaic-methodology/15-sigma-process-shift/) | "This variation typically falls between 1.4 and 1.6." | 2026-12-29 | 2028-12-29 |
| `sgm-harry` | Harry's words | [iSixSigma](https://isixsigma.com/ask-dr-mikel-harry/why-process-shift-15-sigma-taken-standard-calculations/) | "does not constitute a literal shift in the mean" | 2026-12-29 | 2028-12-29 |
| `sgm-25` | Shewhart's count | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm) | "not less than twenty five samples of size four that are in control" | 2026-12-29 | 2028-12-29 |
| `sgm-50` | Then "n ≥ 100", lower down | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) | "Large enough is generally thought to be about 50 independent data values." | 2026-12-29 | 2028-12-29 |
| `sgm-weco` | All four rules | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm) | "about once in every 91.75 points" | 2026-12-29 | 2028-12-29 |
| `sgm-guard` | Guard band | [Sandia, 2021](https://www.osti.gov/servlets/purl/1855029) | "The root-sum-square guardbanding method is recommended by PSL" | 2026-12-29 | 2028-12-29 |
| `sgm-copq` | Second-hand | [ASEE](https://peer.asee.org/34051.pdf) | "unplanned quality-related costs could be as high as 20% of sales" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, EPA, Sandia | Charts, Cpk, 3.4, guard band | US government work |
| All others above | Origins, 8D | All rights reserved: short quotes |

Not read: Bender, Smith, Ford's and AIAG's manuals, ISO 13053. Rates with no source are our sums and
simulations. No licensed or academic expert has reviewed this.
