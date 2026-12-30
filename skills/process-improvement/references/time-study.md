# Time study

Read this for how long work takes and how to find out: studying a job with a phone or a watch, how
many cycles, pace and allowances, times by part size, times from job records, writing a procedure
for any of it, and US law on using times for pay.

`studying-work` in `human-factors` finds what a step is for, and `work-instructions` in
`manufacturing` owns how to write a procedure. `value-stream-mapping` covers waiting,
`uptime-and-downtime` times machines, and `work-methods-and-layout` has learning curves. It builds
on `small-data-statistics` in `data`, and on arithmetic.

## Rules

**No time may need a guard open, a lockout skipped or a lift rushed.** Watch from outside the
machine's and crane's reach, in the same protective gear.

### The basics

1. **A time belongs to a method.** Change the tool, part or layout and it's wrong.
2. **Time the work, never grade the worker.** Someone who fears the number slows down, or hides the
   trick that makes it work.
3. **One time that gets used beats fifty in a binder.**

**Observed time** is the watch's. **Normal time** is that times a **rating** for pace, 100% being a
trained person's all-day pace. **Standard time** adds an **allowance** for personal needs, fatigue
and small delays. An **element** is a piece of the job with a clear start and end.

**To try it:** one repeating job, a willing operator, someone with a phone, ten pieces on each of
two days. Quote with it. It worked if that order lands within 15%. By a month, do the five biggest
jobs. By a quarter, fit times by size for one machine. Compare quoted with actual hours before and
after. Stop if three studies change nothing.

### What a procedure on this needs

| | Time study | Setting or changing a standard | Work sampling |
|---|---|---|---|
| **Purpose** | A fair time for one method | One time that quotes and schedules share | Shares of the day |
| **Who** | Operator shows and checks; trained observer times; supervisor accepts the method | Anyone asks; operator reviews; one named owner approves; one person enters it | A walker who knows the work |
| **Steps** | Pick the job and a trained operator; tell people; settle the method, first piece approved; list elements and where each ends; time ten, writing rating and interruptions as you go; time more if the spread needs it; add up mean × rating × times per piece; add the allowance; operator reviews; owner approves | Ask, with a reason; study or records; operator reviews; with a union, bargain; approve, with a start date; tell people; load it where quotes and schedules read it, and check; keep the old one, marked superseded; list open quotes and jobs that used it | List states seen at a glance; draw 20 random times over ten days; walk; mark the first thing seen at each person; share per walk; average and range, as worked below |
| **Record** | The form below | Part, operation, machine, setup, run, source, old value, reason, date, approver | One sheet a walk |
| **Limits, safety** | Where to stand; no unsafe method timed | Never changed because one person beat it. With a union, bargain to agreement or overall impasse first, and get its consent if it changes a contract term. No pay use without counsel | Same people and route; no names; never one job's time |
| **People told** | Operator, and the union if there is one, before the first study: why, who sees it, not for discipline | What changed, why, from when | Everyone on the route, and the union: why, and the dates |
| **Checked by** | A second observer now and then | Forecast against actual hours, each quarter | Two walkers on one round |
| **Fails when** | It's never used | Two systems hold two times | Walks keep fixed times; states overlap |

### The form, filled in

A bracket on the press brake, made-up numbers. Let the watch run, note it at each element's end and
subtract later.

| Element, and where it ends | Ten readings, seconds | Mean | Rating | Per piece | Normal |
|---|---|---|---|---|---|
| 1. Pick up, gauge: pedal down | 9 8 10 9 9 8 9 11 9 8 | 9.0 | 100% | 1 | 9.0 |
| 2. Four bends: last ram up | 46 44 49 45 47 43 46 48 45 47 | 46.0 | 100% | 1 | 46.0 |
| 3. Check, stack: hand off part | 12 11 14 12 13 11 12 12 13 10 | 12.0 | 100% | 1 | 12.0 |
| 4. Swap skids | 180, one reading | 180 | 100% | 1 in 20 | 9.0 |

- **Normal:** 76.0 s. **Standard,** 15% of normal added, or 7.8 minutes an hour: 87.4 s. As 15% of
  the shift it'd be 89.4 s. **Setup,** its own line: 25 minutes, one reading.
- **Beside it:** part and revision, machine, tools, operator, observer, date, method, and "forklift
  in the way, 66 s, piece 7": a delay, kept out of element 2.
- **Check:** the ten whole cycles average 67.0 s, as 9 + 46 + 12 does.
- 40 pieces take 25 min + 40 × 87.4 s = 1.39 hours, 125 s each. Five take 387 s each, 300 s of it
  setup. So **setups and one-in-20 elements need three or more readings,** on different days.

### The rules

1. **Rate only what a person paces,** never a cut the control runs. State its allowance separately.
2. **Time a trained operator at a normal pace, and rate only if you're trained to.** One federal pay
   rule asks for both (fact `tst-rater`). Otherwise leave it at 100%, and skip new hires and your
   fastest: whoever you pick sets the standard.
3. **Work done while the machine cuts adds nothing** to the time per piece, unless it's longer.
4. **Say what the allowance is a share of.** 15% added to normal time is 13% of the shift. The one
   federal figure we found, in a pay rule for workers with disabilities, is generally at least 15%,
   "9-10 minutes per hour" (fact `tst-pfd`). That's a share of the clock: multiply by 1/0.85 =
   1.176, or 1.20 for 10 minutes. Work sampling measures yours.
5. **Keep odd readings, with the reason.** Leave a dropped wrench out, but count it.
6. **Video suits short elements** and lets the operator help. Never hide it. With a union, ask it
   first, then get a yes from everyone in the picture. Sound off: recording talk has its own laws.
   Set a delete date, but keep it while a grievance, claim or union request is open.

### How many cycles

Time ten. Divide their standard deviation by their mean to get the spread. For 95% confidence you
need (2.26 × spread ÷ range)² in total, never under ten. The usual 1.96 needs a spread you know
(fact `tst-known`), and ten readings only guess it. Then work the range out again from all of them.

A 10% spread needs 21 for ±5%, or ten for ±10%. For 20% it's 82 or 21, and for 30%, 185 or 47.

The bracket's spread is 5.0%, so ten will do for its cycle (67 of the 76 seconds), for that person
on that day. **More people beat more cycles.** If people differ by 8% and cycles by 10%, 20 cycles
of one person are ±16%, and so are 1,000. Four people, five cycles each: ±9% if you know the 8%,
nearer ±15% if these four are all you have.

### Work sampling, worked

- **Draw the times.** Number the shift's minutes 1 to 480 and draw two for each of ten days, with
  `=RANDBETWEEN(1,480)`. Redraw one that lands in a break.
- **One share a walk.** Ten people, number waiting (made up): 3 2 4 1 3 5 2 3 1 4 2 3 6 2 3 1 4 2 3
  3. So 30%, 20%, 40% and on.
- **Average and range:** 28.5%, ± 2.09 × 13.1 ÷ √20 = ±6.1 points, at 95%. 13.1 is the 20 shares'
  standard deviation, and 2.09 is for 20 walks. Half the range takes four times the walks.
- **Check:** 57 in 200 looks is 28.5%.

### Which way to get a time

| Way | Good for | Stops when |
|---|---|---|
| Watch or video | Repeated work | Jobs seen once |
| Work sampling | Shares of a crew's day | You need one job's time |
| Predetermined times (MTM, methods-time measurement; MOST): published motions, added up | Hand assembly not yet running | Long jobs: the finest kind takes hundreds of hours for one of work |

### A time from the part's size

For parts that never repeat, time the **rate**: seconds an inch, a pierce, a bend. Fit one line per
machine, thickness and process. In one study, a fit with 11 inputs (turns, arcs, fast moves), on 338
sheets from one low-power laser, missed 27 single parts by 13% on average (fact `tst-laser`). Don't
expect that from two inputs. Made-up data for 12 parts gives seconds = 11.8 + 0.321 × inches + 1.52
× pierces. A part with 120 inches and 20 pierces takes 11.8 + 38.5 + 30.4 = 81 s, before setup and
allowance.

```python
import numpy as np

inches = np.array([22, 35, 48, 60, 75, 90, 110, 140, 160, 185, 220, 260.0])
pierces = np.array([6, 2, 14, 4, 30, 8, 3, 42, 10, 24, 5, 36.0])
laser = np.array([28, 26, 49, 38, 81, 51, 53, 123, 77, 102, 91, 158.0])    # seconds, timed
sizes = np.column_stack([np.ones(12), inches, pierces])

def fit(rows, seconds):             # least squares on percent error
    return np.linalg.lstsq(rows / seconds[:, None], np.ones(len(seconds)))[0]

rates = fit(sizes, laser)
assert np.allclose(rates, [11.81, 0.3213, 1.521], atol=0.01)
for i in range(12):                                   # forecast each part from the other 11
    k = np.arange(12) != i
    assert abs(sizes[i] @ fit(sizes[k], laser[k]) / laser[i] - 1) < 0.07
```

**Before trusting a fit,** see that each rate makes sense (0.321 s an inch is 187 inches a minute)
and pierces don't rise in step with inches. A 200-pierce plate is outside these sizes: time it.

### Times from job records

**Cleaned records usually hold the delays already, so don't add the full allowance.** If the system
takes breaks out of the ticket, add back paid breaks alone. In order:

1. **Drop time the system posted itself** (backflushed): the standard agreeing with itself.
2. **Split setup from run.** Booked together, fit minutes = setup + rate × quantity.
3. **Set aside** missed clock-outs, late scans, merged batches, and one person on several jobs.
4. **Look at the rounding.** Clocks often round to 5, 6 or 15 minutes. At 15, a third of 10-minute
   jobs show as zero.
5. **Flag odd ones by distance from the median,** not from the average.
6. **Time three jobs by hand.** Over 20% apart, fix the clocking.

### Pay, and US law

Ask a labor lawyer before a time touches pay or discipline.

- **Waiting around for a repair is work** (fact `tst-wait`), and a deal that piece workers go unpaid
  for it isn't allowed (fact `tst-down`). Time fully released, until an hour they're told in
  advance, [may not be](https://www.ecfr.gov/current/title-29/section-785.16): ask counsel.
- **Breaks of 5 to about 20 minutes are paid** (fact `wml-break`). A meal of 30 minutes or more
  isn't, unless they must stay at the machine or do any work (fact `tst-meal`).
- **Federal piece-rate law still owes overtime,** on all pay over all hours (fact `tst-piece`). Say
  $880 for 44 hours of welding, then 4 hours waiting, unpaid. With no agreement, waiting is owed at
  $20 too: $960 + 8 × $10 = $1,040. Under federal law alone, if both sides agreed beforehand that
  piece pay covers every hour: $880 + 8 × $9.17 = $953.33. **That deal is unlawful in California,**
  where waiting is paid apart from piece pay (fact `tst-california`). Other states may too.
- **With a union, notice isn't enough.** Bargain to agreement or overall impasse before changing
  standards or the pay tied to them (fact `wml-bargain`). A contract term changes only with its
  consent (fact `wml-consent`). Hand over study sheets it asks for (fact `wml-data`).
- **Quota laws can reach you.** New York's covers durable-goods wholesalers as well as warehouses,
  from 100 people at one site or 1,000 statewide (fact `tst-quota`).
- **Keep piece-rate sheets** [two years or
  more](https://www.ecfr.gov/current/title-29/section-516.6).

### Second checks

- Standard hours for last month's output, over hours paid. Over 100% or under 60%: find out why.

## Mistakes

- **Adding an allowance twice.**
- **Dividing a nest's time by its part count.** Share it by inches and pierces.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | A time that needs a guard open or a bad lift | BLOCKER | Withdraw it, fix the job |
| Pay | Waiting or short breaks unpaid, or piece pay said to cover them in California | BLOCKER | Stop, ask counsel |
| Union shop | A standard changed on notice alone, or against the contract | BLOCKER | Stop, ask counsel |
| Record | No method, date, person or allowance base | GAP | Restudy with the operator |
| Fit by size | No test on parts left out | GAP | Time three parts |

| Age | Tool, machine or part changed | DRIFT | Time five, restudy if 10% off |

## Why

### Use times to plan, not to judge

**The advice.** Say in public that times are for quotes and plans.

**The reason.** Only the operator can tell you the truth about delays.

**What others do and why.** Piece rates: output rises.

**What it costs.** Pay won't push output.

**When to choose differently.** A contract sets piece rates.

### Rough times for all, exact times for few

**The advice.** Rates by size for most parts, a watch for the big ones.

**The reason.** A quote holds bigger doubts than 10% on one step.

**What others do and why.** Large plants time it all.

**What it costs.** Some wrong quotes.

**When to choose differently.** Long runs.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tst-pfd` | Special wages for disabled workers | [29 CFR 525.12](https://www.ecfr.gov/current/title-29/section-525.12) | "Generally, not less than 15% allowances (9-10 minutes per hour) shall be used in conducting time studies" | 2026-12-29 | 2027-12-29 |
| `tst-rater` | Who rates, in that pay rule | [29 CFR 525.12](https://www.ecfr.gov/current/title-29/section-525.12) | "shall be made only by a person knowledgeable in this technique" | 2026-12-29 | 2027-12-29 |
| `tst-known` | 1.96 needs a known spread | [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm) | "A restriction is that the standard deviation must be known." | 2026-12-29 | 2028-12-29 |
| `tst-laser` | Laser time by geometry | [Hwang, 2023](https://ieomsociety.org/proceedings/2023manila/410.pdf) | "The average difference is 13% for the 27 parts." | 2026-12-29 | 2028-12-29 |
| `tst-wait` | Waiting for a repair | [29 CFR 785.15](https://www.ecfr.gov/current/title-29/section-785.15) | "while waiting for machinery to be repaired are all working during their periods of inactivity" | 2026-12-29 | 2027-12-29 |
| `tst-meal` | Meals | [29 CFR 785.19](https://www.ecfr.gov/current/title-29/section-785.19) | "Ordinarily 30 minutes or more is long enough for a bona fide meal period" | 2026-12-29 | 2027-12-29 |
| `tst-california` | Waiting, in California | [California DIR](https://www.dir.ca.gov/pieceratebackpayelection/AB_1513_FAQs.htm) | "separate from any piece-rate compensation" | 2026-12-29 | 2027-12-29 |
| `tst-down` | Down time is paid | [29 CFR 778.318](https://www.ecfr.gov/current/title-29/section-778.318) | "such nonproductive working hours must be counted and paid for" | 2026-12-29 | 2027-12-29 |
| `tst-piece` | A piece worker's regular rate | [29 CFR 778.111](https://www.ecfr.gov/current/title-29/section-778.111) | "divided by the number of hours worked in the week" | 2026-12-29 | 2027-12-29 |
| `tst-quota` | New York, by size | [New York DOL](https://dol.ny.gov/warehouse-worker-protection-act) | "either 100 or more employees at a single warehouse distribution center" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| eCFR, NIST | Pay, statistics | US government work |
| New York, California | Quotas, piece pay | Public record |
| Hwang | Laser times | Cited |

**Not read or verified:** paid textbooks, MTM's and MOST's manuals, tests of how well raters agree.
States' rules rest on their labor departments' pages. No study of ERP record errors was found, so
those steps are judgment, as are the 15%, 20% and 60% limits. Code run on Python 3.14. No licensed
or academic expert, or lawyer, has reviewed this.
