# Reliability and risk

Read this for how often equipment will fail, what backup or upkeep is worth, how many spares to
hold, and how to rank what could go wrong: MTBF, redundancy, availability, planned replacement,
FMEA, fault trees, bow-ties, risk matrices, root cause and safety functions in outline.

`machine-upkeep` in `manufacturing` says what to inspect and how to prove a fix, `machine-safety`
there covers guards, and `tracing-a-machine-fault` finds today's fault. It builds on
`probability-and-statistics` in `data`, which fits lives when some parts haven't failed yet, and on
`small-data-statistics` there, which says what a test with no failures proves.

## Rules

**Where a failure can hurt someone, a qualified safety engineer sets and checks the safety
function.** Numbers here help you ask, not sign. Never defeat a guard, interlock or trip to gain
availability.

### The basics

- **Failure rate** is failures per unit of running time among parts still working. **MTBF** is
  running time divided by failures. It's a rate turned over, not a life.
- **Wear-out** means the rate rises with age, **random** that it's level, **early failure** that it
  falls. A Weibull **shape** over 1, at 1 or under 1 says which.
- **Availability** is the share of time it works: MTBF ÷ (MTBF + mean repair time).
- **Series:** every part must work. **Parallel:** one of them is enough.
- **Common cause:** one event that takes out every backup, such as bad oil, a power dip or one wrong
  setting made on all of them.

### The rules

1. **Ask for the age at failure, not only the count.** An MTBF can't tell you when to replace
   anything.
2. **Never read MTBF as a life.** With a level rate, 63% have failed by then. A 50,000-hour MTBF can
   come from thousands of parts run for a few weeks, none of them old.
3. **In series, add the failure rates** (fact `rlr-series`). Thirty parts at 99% each make 74%.
4. **For backups, count the common cause first.** In nuclear plant studies it usually set the answer
   (fact `rlr-common`). A third identical unit barely helps. A different make, power feed and person
   helps more.
5. **Count the repair crews.** Two machines each down 1/21 of the time, one crew: both down 0.45% of
   the time. Two crews: 0.23%. Multiplying the two shares assumes a crew each.
6. **Test a backup that sits idle.** Its hidden failures wait for the day you need it. If it's
   checked every T hours, it's dead for about rate × T ÷ 2 of the time.
7. **Replace on a schedule only if both are true:** the part wears out, and a failure costs more
   than a planned change (fact `rlr-age`). Otherwise each change wastes a good part, and where new
   parts fail early it adds failures (fact `rlr-overhaul`).
8. **Inspect at least three times between the first sign and the failure** (fact `rlr-three`). If
   each look catches it 70% of the time, and the misses are unrelated, three catch 97%. Some
   failures give no sign: in one large fleet, over 36% of dead drives had nothing in their own error
   counts (fact `rlr-drive`).
9. **Hold spares for the lead time, not a year.** By the Poisson model, find the count that covers
   the failures in one delivery wait. It fails when parts bought together wear out together.
10. **In an FMEA, treat severity first.** Don't rank by multiplying.
11. **After a failure, ask what let it happen, not who.** Then fix the design or the setup.
    Retraining alone is weak (fact `rlr-action`), and hospital studies couldn't show that reviews
    prevented repeats (fact `rlr-rca`).

### Does the bathtub curve hold?

Not as a general rule. NASA's guide lists three studies of how failure odds change with age, on
aircraft and navy equipment. The figures are shares of **kinds of item**, not of failures:

| Pattern | US airline, 1968 | Sweden, 1973 | US Navy, 1982 |
|---|---|---|---|
| Bathtub: early, flat, then wear-out | 4% | 3% | 3% |
| Some wear-out, all patterns together | 11% | 8% | 23% |
| Early failures, then flat or slowly rising | 68% | 66% | 29% |

So a full bathtub was rare, and most of those items had no useful change age (fact `rlr-noage`).
Most had many parts. Don't carry the percentages to a shop: a single part that rubs, erodes or
corrodes does wear out (fact `rlr-wear`), such as a liner, a belt or a die. Plot your own ages at
failure.

### Which method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| Level rate (exponential) | Random failures, many-part systems | Wear, or early failures |
| Fault tree | One bad outcome, many causes | Causes missed, or shared causes left out |
| Adding the tree's paths | Small odds, under 0.1 each (fact `rlr-rare`) | Larger odds, or a sum over about 0.1: it overstates |
| Event tree | One start, several outcomes | Barriers share a cause |
| Bow-tie | Showing causes, barriers and effects on a page | Used as a calculation |
| FMEA | Walking through a design or process part by part | Two faults together |
| Risk matrix | Sorting a long list, roughly | Ranking close ones, or adding up (fact `rlr-matrix`) |

### Action priority, in place of the old product

Severity × occurrence × detection (RPN) multiplies ranks, and ranks aren't amounts. Its 1,000
combinations give only 120 values. 10 × 2 × 5 and 4 × 5 × 5 both make 100: a possible death and an
annoyance.

The 2019 AIAG and VDA handbook drops the product. You look up High, Medium or Low from the three
ranks, with most weight on severity, then occurrence, and least on detection (fact `rlr-ap`). The
word says how soon to act, not how big the risk is (fact `rlr-apmeans`). High needs an action, or a
written reason why today's controls are enough. Medium should have one or the other. Low can be
left.

- **Open your own copy.** The table is in the handbook, which is sold and copyrighted, so it isn't
  printed here. Use a bought copy, or your FMEA software's.
- **Don't take a rating from memory, a paper or an AI tool.** Two published papers disagree about
  the same case.
- **A 9 or 10 can come out Low** when it's rare and easily caught. Work it anyway, by rule 10.
- **With no handbook and no customer rule,** sort by severity, then by occurrence within it, and use
  detection to choose the fix. That's our own rule, not a standard's.

### Safety functions, in outline

A **performance level** (PL a to e) or a **safety integrity level** (SIL 1 to 4) is a band for how
rarely a safety function may fail dangerously. It covers sensor, logic and output together, so a
rated relay alone gives you none. The usual assumption is a 20-year life (fact `rlr-mission`), but a
contactor wears by cycles. Its B10D is when 10% have failed dangerously (fact `rlr-bten`). At
1,300,000 cycles, the 2015 standard's figure for a contactor at its nominal load, and 240,000 a
year, replace it at 5.4 years, though its rated mean time is 54.

### Worked examples

**What an MTBF promises.** Twenty drives run all year, MTBF 50,000 hours. Expected failures: 20 ×
8,760/50,000 = 3.5. By survival: each lasts the year with chance e^(−0.1752) = 83.9%, so 3.2 of the
20 fail at least once. The rest are repeats.

**When planned replacement loses.** Mean life 1,500 hours, planned change $400, failure $2,600.
Running to failure costs $1.73 an hour. At shape 2.5, changing at 730 hours costs $0.93. At shape
0.8, changing every 300 hours costs $3.85, over twice as much as doing nothing. Same MTBF, opposite
answers.

**A second pump.** Each fails to start 2% of the time. Multiplied: 0.04%. If a tenth of failures hit
both, it's (0.9 × 2%)² + 0.1 × 2% = 0.23%, six times worse. A third pump leaves 0.20%.

```python
import math

def cost_rate(T, shape, mean, planned, failed, n=4000):
    """Cost per hour when a part is changed at age T or at failure, whichever is first."""
    scale = mean / math.gamma(1 + 1 / shape)
    alive = lambda t: math.exp(-((t / scale) ** shape))
    h = T / n                                   # average running time, by the midpoint rule
    hours = h * sum(alive((k + 0.5) * h) for k in range(n))
    return (planned * alive(T) + failed * (1 - alive(T))) / hours

def covered(stock, mean):
    """Chance that no more than `stock` fail in one lead time."""
    return sum(math.exp(-mean) * mean**k / math.factorial(k) for k in range(stock + 1))

run_out = 2600 / 1500
best = min(range(50, 4000, 10), key=lambda T: cost_rate(T, 2.5, 1500, 400, 2600))
assert best == 730 and abs(cost_rate(best, 2.5, 1500, 400, 2600) - 0.93) < 0.01
assert cost_rate(300, 0.8, 1500, 400, 2600) > 2.2 * run_out      # planned change loses
assert min(cost_rate(T, 1.0, 1500, 400, 2600) for T in range(50, 4000, 50)) > run_out
lead = 6 / 24 * 3                       # 6 failures in 24 months, 3-month delivery
assert covered(1, lead) < 0.90 < 0.95 < covered(2, lead)
```

### Second checks

- Do the expected failures match last year's count?
- Set the shape to 1. The best plan must become "run to failure".
- Could one event, person or part defeat every barrier?

## Mistakes

- **Quoting availability without its downtime.** The textbook figure leaves out waiting for parts
  and people.
- **Fitting one life to mixed failures.** Split seals from bearings first.
- **Shortening the interval after each failure.** If the rate isn't rising, that adds cost, and
  maybe failures.
- **Moving a matrix score** by changing the box edges. If the choice matters, use odds and dollars.


## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety function | A level claimed for one part, or no named engineer | BLOCKER | Qualified review of the whole chain |
| Backups | Multiplied odds, no common cause | GAP | Add a shared share, 5–10% to start |
| Planned change | No evidence of wear-out | GAP | Look at ages at failure |
| High severity | A 9 or 10 passed on a low product | BLOCKER | Act, or record who accepts it and why |
| Standby unit | No test date | GAP | Test under load on a schedule |
| Cycle-worn safety parts | Past their replacement date | BLOCKER | Replace now |
| Failure rates | From before the duty changed | DRIFT | Recount |

## Why

### Replace on condition or at failure unless wear is shown

**The advice.** Make scheduled replacement earn its place.

**The reason.** A new part can be a worse part: made wrong, fitted wrong, or not run in.

**What others do and why.** Makers print fixed intervals: they can't see your duty.

**What it costs.** Someone has to record ages.

**When to choose differently.** Keep the interval if a law, a warranty or a safety case sets it.

### Severity before arithmetic

**The advice.** Work every high-severity line, whatever its product.

**The reason.** A matrix or product can rank a smaller risk higher.

**What others do and why.** One number sorts a spreadsheet.

**What it costs.** More written decisions.

**When to choose differently.** If a customer's contract names the RPN, report it beside this.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rlr-series` | Series rates add | [NIST e-Handbook](https://www.itl.nist.gov/div898/handbook/apr/section1/apr182.htm) | "Add failure rates and multiply reliabilities in the Series Model" | 2026-12-29 | 2028-12-29 |
| `rlr-common` | Shared causes dominate, in reactor studies | [NUREG/CR-5485](https://nrcoe.inl.gov/publicdocs/CCF/NUREGCR-5485_Guidelines%20on%20Modeling%20Common-Cause%20Failures%20in%20PRA.pdf) | "a finding that various types of dependent events dominate plant risk and system unavailability" | 2026-12-29 | 2028-12-29 |
| `rlr-age` | When planned replacement pays | [NASA NTRS](https://ntrs.nasa.gov/api/citations/19660029424/downloads/19660029424.pdf) | "a failure replacement costs more than a planned replacement and the failure rate is strictly increasing" | 2026-12-29 | 2028-12-29 |
| `rlr-overhaul` | Overhauls can add failures | [NASA RCM guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "In many cases scheduled overhaul increases the overall failure rate by introducing a high infant mortality rate" | 2026-12-29 | 2028-12-29 |
| `rlr-three` | Three looks at least | [NASA RCM guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "at least three monitoring intervals before the anticipated onset of failures" | 2026-12-29 | 2028-12-29 |
| `rlr-noage` | An age limit often does nothing | [NASA RCM guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "no matter what the age limit, have little or no effect on the failure rate" | 2026-12-29 | 2028-12-29 |
| `rlr-wear` | Wear is the exception | [NASA RCM guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "appropriate for those instances where an abrasive, erosive, or corrosive wear takes place" | 2026-12-29 | 2028-12-29 |
| `rlr-drive` | Many failures give no warning | [Google, 2007](https://research.google.com/archive/disk_failures.pdf) | "we still find that over 36% of all failed drives had zero" | 2026-12-29 | 2028-12-29 |
| `rlr-action` | Training alone is weak | [Minnesota Dept. of Health](https://www.health.mn.gov/facilities/patientsafety/adverseevents/toolkit/docs/safetytoolkit_actionhierarchy.pdf) | "when used alone are unlikely to be sufficient for sustained improvement" | 2026-12-29 | 2028-12-29 |
| `rlr-rca` | Reviews often don't prevent repeats | [AHRQ PSNet](https://psnet.ahrq.gov/perspective/rethinking-root-cause-analysis) | "failed to demonstrate that the corrective actions drawn from RCAs have prevented future harm" | 2026-12-29 | 2028-12-29 |
| `rlr-rare` | Adding small odds is close enough | [NASA fault tree handbook](https://extapps.ksc.nasa.gov/reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf) | "This is typically an accurate approximation for basic event probabilities below 0.1." | 2026-12-29 | 2028-12-29 |
| `rlr-matrix` | A matrix can invert risks | [Cox, 2008](https://ideas.repec.org/a/wly/riskan/v28y2008i2p497-512.html) | "Risk matrices can mistakenly assign higher qualitative ratings to quantitatively smaller risks." | 2026-12-29 | 2028-12-29 |
| `rlr-ap` | Severity weighs most, detection least | [Barsalou, 2022](https://doi.org/10.24425/mper.2022.142395) | "give the most weight to severity, some weight to occurrence, and the least amount of weight to detection" | 2026-12-29 | 2028-12-29 |
| `rlr-apmeans` | It ranks actions, not risks | [Barsalou, 2022](https://doi.org/10.24425/mper.2022.142395) | "AP identifies the prioritization of actions and not the actual level of risk" | 2026-12-29 | 2028-12-29 |
| `rlr-mission` | 20 years is assumed | [IFA Report 2/2017e](https://publikationen.dguv.de/widgets/pdf/download/article/4150) | "A mission time of 20 years is assumed" | 2026-12-29 | 2027-12-29 |
| `rlr-bten` | B10D's meaning | [IFA Report 2/2017e](https://publikationen.dguv.de/widgets/pdf/download/article/4150) | "until 10% of the considered components fail dangerously" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA, NIST, NUREG | Models, evidence, shared causes | US government work |
| Barsalou, 2022, and [Processes, 2026](https://doi.org/10.3390/pr14121976) | Action priority, and where papers disagree | CC BY; the handbook's table isn't here |
| IFA, Google, AHRQ, Minnesota, Cox's abstract | Safety parts, drives, reviews, matrices | Cited |

**Not read or verified:** the AIAG and VDA handbook, ISO 13849 and IEC 61508 are paid, so their
rules come from the sources above. IFA's 2/2017e explains ISO 13849-1's 2015 edition, not the 2023
one: the safety engineer works from the current text. The 5–10% starting share for common cause and
the 70% inspection figure are the author's. IFA's 2025 report, in German, wasn't read. The code was
run here on Python 3.14. No licensed or academic expert in this field has reviewed this.
