# Overrides and slack

Read this for people changing the plan a scheduler makes, and for the room a plan leaves:
whether planners may override it, how often that happens and when it helped, recording each
change and learning from it, how full to load a day or a machine, buffers, and the date to quote
a customer.

Keeping a published plan steady when it is solved again, and fairness between people, are the
rosters-and-replanning module's. The rule that picks the next job is dispatching-rules', and
trying a policy on a simulated shop is simulation's. What a habit or a workaround is for is the
human-factors skill's.

## Rules

1. **Let people change the plan, and expect them to.** In one chain of 500 grocery stores,
   managers changed 72.9% of the shifts a scheduler made (fact `ovr-kwon`). A plan nobody can
   change is worked around where you can't see it.
2. **Don't assume an override is an error, or an improvement.** Field studies find both, by who
   overrides and what they know (table below). Measure yours before you restrict or trust them.
3. **Record every override as it is made:** what the plan said, what the person chose, when, a
   reason from a short list, and an optional line of text. Record the plan that was *not*
   followed too, or nothing can be compared later.
4. **Score overrides by kind, not by person.** Compare the outcome with the replaced plan, for
   each reason, size and direction. Say what the replaced plan would have done is an estimate.
5. **Turn a reason that repeats into data or a rule.** A setup the model doesn't know, a machine
   it thinks is free, a person who does swap Fridays: fix the input, then watch that reason fall.
6. **Check the changed plan as strictly as the solver's.** Run the plan checker on it at once.
   Refuse what breaks law, safety or a qualification; warn about the rest, and let it stand.
7. **Load below what the shop can do, by an amount you worked out.** Take it from the spread of
   your own job times and arrivals, not from a rule of thumb: the wait near full load depends on
   both (*How full to load*).
8. **Put the slack where it's visible.** One buffer before the promised date, or time left free
   at the constraint, each with an owner. Padding every task hides the slack and loses it.
9. **Quote from the work in front of this order at the machines it needs,** plus its own work,
   plus an allowance from past errors. Record each promise beside the date it was met.
10. **Mind the law when the record is about people.** Override reasons, times per person and who
    swaps with whom are personal data. In the EU, a system that allocates tasks by a person's
    behavior or traits is on the AI Act's high-risk list (fact `ovr-annex3`); its dates are the
    security skill's privacy-and-compliance module's.

### What field studies found

| Setting | What people did | Result |
|---|---|---|
| Shift scheduling, 500 grocery stores (working paper) | Managers changed 72.9% of shifts | One standard deviation more overrides, 5.7% more labor productivity (fact `ovr-kwon`) |
| Stock decisions, an auto parts retailer, field experiment | Merchants overrode the tool | Profitability 5.77% lower; higher for products still growing (fact `ovr-kesavan`) |
| Packing, a large online retailer's warehouses | Workers changed 5.8% of packages | Slower on average; some knew better, others found the instruction hard to follow (fact `ovr-sun`) |
| Store ordering, 19,417 item and store pairs | Managers moved orders off peak days | They allowed for handling work the system ignored; a method that learned from them beat them (fact `ovr-donselaar`) |
| Demand forecasts, four companies, over 60,000 | Planners adjusted most forecasts by hand | More accurate on average in three; small adjustments often did harm (fact `ovr-fildes`) |

None is a job shop, and four of the five are retail. Two studies are nearer to
production: planners "systematically and largely" set aside an MRP system's advice even where its
model fitted reality, and more so for harder problems (fact `ovr-fransoo`); and nine planning
experts said plans that ignore setups, breaks or a machine's habits are overridden (fact
`ovr-ercan`). Neither measured whether the overrides helped.

### The override record

| Field | Example |
|---|---|
| Plan run and version | `run 2026-12-14T05:00Z`, rules table version 31 |
| Item, and what the plan said | Job 4412: press 2, 07:30 UTC |
| What the person chose | Press 3, 10:00 UTC |
| When, and how long before the start | 06:52 UTC, 38 minutes |
| Reason, from about eight | Material late, machine down, setup saved, person unavailable, customer asked, quality hold, wrong time in the data, other |
| Free text | Optional, never required |
| Checker's result | Passed; one soft rule warned |
| Outcome | Started 10:05 UTC, finished 11:40 UTC, due 14:00 UTC |

The eight reasons, the layout and this are our own practice, not findings: when "other" passes
about a tenth, read its text and add a reason.

### How full to load

Kingman's approximation for one machine: mean wait = (load / (1 − load)) × V × mean job time,
where V is half the sum of the squared coefficients of variation of the gaps between arrivals
and of the job times. The multiplier is steep:

| Load | 70% | 80% | 85% | 90% | 95% |
|---|---|---|---|---|---|
| load / (1 − load) | 2.3 | 4.0 | 5.7 | 9.0 | 19.0 |

So a target such as 85% isn't a law. With V at 1, 85% means waiting almost six job times; with
steady work and planned arrivals V may be 0.25, and 95% waits less than that.

For a day with a fixed list and no arrivals, the risk is running over. We simulated 100,000
eight-hour days of ten jobs on one machine (gamma times, independent, mean day equal to the
planned load):

| Planned load | Runs over, job times vary 20% | Runs over, job times vary 50% |
|---|---|---|
| 80% | under 1% of days | 6% to 7% of days, 2 minutes on average |
| 90% | 4%, 1 minute | 23%, 10 minutes |
| 100% | 49%, 12 minutes | 48%, 30 minutes |

It leaves out breakdowns, late material and work that is linked, all of which make it worse. Run
it with your own times before choosing a figure.

## Mistakes

- **Counting overrides as disobedience.** A rate says only that the plan and the people disagree.
- **Asking "why" in a free-text box.** Nobody can count the answers.
- **Learning from overrides alone.** You see what was changed, never what was looked at and left.
  Log "accepted as planned" too.
- **Judging an override by its outcome alone.** Hard cases get overridden more, so a raw
  comparison blames the override for the case.
- **Retraining on overrides unread.** Habit and favoritism are learned along with knowledge.
- **Quoting total backlog over total capacity.** An order that needs only a free machine doesn't
  wait for the busy one.
- **Quoting a mean.** A third to half of the orders miss it, since late runs long. Quote a
  percentile of past errors.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No way to override | People keep a second plan on paper or in a sheet | `GAP` | Rule 1 |
| Overrides unrecorded | The changed plan overwrites the solver's | `GAP` | Keep both, and the reason |
| A changed plan unchecked | The checker runs on solver output only | `BLOCKER` where law or safety is a rule | Rule 6 |
| The same reason every week | One reason leads the count for a month | `DRIFT` | Fix the data or the rule |
| Planned at 100% | Load per day equals the calendar's hours | `DRIFT` | Rule 7, with your own spread |
| A load target with no origin | "85%" in a setting, no source | `GAP` | Record how it was worked out |
| Buffers in every task | Padded durations beside a buffer | `DRIFT` | Measured times, one buffer |
| Promises never scored | No table of promised and actual dates | `GAP` | Rule 9 |
| Per-person override report | Ranking of planners by overrides | `OVER` | Score by reason (rule 4) |

## Why

### Overrides are allowed and recorded (rules 1 to 6)

- **The advice:** people can change the plan; each change is recorded, checked and scored.
- **The reason:** they hold facts the model lacks. In the grocery study, managers gained by
  private knowledge of demand and of which availability limits people would bend, while the
  same rise in overrides cut the match with the *forecast* by 54% (fact `ovr-kwon`). Scoring people
  on agreement with the plan would have punished the ones who helped. The auto parts study shows
  the reverse can hold (fact `ovr-kesavan`). People also accept an imperfect algorithm more when
  they can adjust it, even slightly, and did better for it in three forecasting studies (fact
  `ovr-dietvorst`).
- **What others do:** two groups fed the deviations back into the algorithm. The packing one cut
  switches to a larger box from 29.5% to 23.8% in a randomized trial (fact `ovr-sun`).
- **What it costs:** a click and a reason each time, and someone to read the counts monthly.
- **When to choose differently:** where the evidence in your own record shows a kind of override
  losing, ask for a second look on that kind, such as small nudges to a forecast. Law and safety
  limits are never open to override.

### Loading below full (rules 7 and 8)

- **The advice:** leave capacity free, by a computed amount, in one visible place.
- **The reason:** the wait rises steeply with load, and by how much depends on variability; our
  queue simulation agrees with the approximation within 2% for random arrivals, and the simulation
  module shows where it overstates. In a simulated job shop, capping the load used for setting
  dates at 0.70 to 0.80 of mean capacity kept mean lateness constant whatever the shop's
  utilization, though it was sensitive to the job mix (fact `ovr-bertrand`).
- **What others do:** one firm in a study of nine experts keeps at least two weeks between its
  internal and customer dates, sized by experience (fact `ovr-ercan`).
- **What it costs:** idle time on good days. We found no field study showing that a given load
  delivers more on time, so treat the choice as arithmetic on your data, not a proven target.
- **When to choose differently:** a machine that is never the constraint needs no planned slack,
  and one with steady work can run closer to full.

### Dates from the work ahead (rule 9)

- **The advice:** the queue at this order's own machines, plus its work, plus an allowance.
- **The reason:** a simulation of eight due-date rules found that job and shop information should
  both be used, that congestion along the job's own route told more than general shop
  conditions, and that finer detail beyond that added little (fact `ovr-ragatz`).
- **What it costs:** current queue lengths by machine, which a shop may not record.
- **When to choose differently:** a stock item, or a steady product mix where the throughput
  method in the optimization-and-scheduling module is enough.

## Facts

Findings and law, each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ovr-kwon` | Working paper, revised 2026-02: 500 grocery stores, 46 million shifts; managers' overrides raised productivity | [Kwon, Raman and Tamayo](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4773773) | Checked by hand, 2026-12-26: “managers override 72.9% of algorithm-generated shifts” and “raises labor productivity by 5.7%, despite reducing the alignment between scheduled labor and forecasted demand by 54%” | 2026-12-26 | 2027-12-26 |
| `ovr-kesavan` | Field experiment at an auto parts retailer: overrides cost profit, except for growing products | [Kesavan and Kushwaha, 2020](https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3743) | Checked by hand, 2026-12-26: “overrides of the DDD tool reduce profitability by 5.77%” and “increase (decrease) profitability for growth- (mature- & decline-) stage products” | 2026-12-26 | 2027-12-26 |
| `ovr-sun` | Packing: 5.8% of packages deviate; an algorithm that expects it did better in a randomized trial | [Sun and others, 2022](https://pubsonline.informs.org/doi/10.1287/mnsc.2021.3990) | Checked by hand, 2026-12-26: “from 29.5% to 23.8% for targeted packages” | 2026-12-26 | 2027-12-26 |
| `ovr-donselaar` | Five supermarkets, 19,417 item and store pairs: managers allowed for handling cost | [van Donselaar and others, 2010](https://pubsonline.informs.org/doi/10.1287/mnsc.1090.1141) | Checked by hand, 2026-12-26: “incorporating two ignored factors: in-store handling costs” | 2026-12-26 | 2027-12-26 |
| `ovr-fildes` | Over 60,000 forecasts, four companies | [Fildes and others, 2009](https://econpapers.repec.org/RePEc:eee:intfor:v:25:y:2009:i:1:p:3-23) | "In three of the companies, on average, judgmental adjustments increased accuracy" and "the smaller adjustments often damaged accuracy" | 2026-12-26 | 2027-12-26 |
| `ovr-fransoo` | Planners neglect MRP advice, more on complex problems; the abstract gives no sample size | [Fransoo and Wiers, 2008](https://www.tandfonline.com/doi/abs/10.1080/09537280802568163) | Checked by hand, 2026-12-26: “planners systematically and largely neglect the system's recommendations” | 2026-12-26 | 2027-12-26 |
| `ovr-ercan` | Interviews with nine planning experts, 2026 | [Ercan and others](https://link.springer.com/article/10.1007/s11740-026-01485-9) | Checked by hand, 2026-12-26: “Plans that ignore setups, breaks, or machine-specific behavior are overridden by the planners” | 2026-12-26 | 2027-12-26 |
| `ovr-dietvorst` | Three studies of forecasting tasks | [Dietvorst and others, 2018](https://pubsonline.informs.org/doi/10.1287/mnsc.2016.2643) | Checked by hand, 2026-12-26: “considerably more likely to choose to use an imperfect algorithm when they could modify its forecasts” | 2026-12-26 | 2027-12-26 |
| `ovr-bertrand` | Simulated job shop: cap on the load used for setting dates | [Bertrand, 1983](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.29.7.799) | Checked by hand, 2026-12-26: “CLL is set between 0.70 and 0.80 times of the mean available capacity” | 2026-12-26 | 2027-12-26 |
| `ovr-ragatz` | Simulation of eight due-date rules | [Ragatz and Mabert, 1984](https://onlinelibrary.wiley.com/doi/10.1016/0272-6963%2884%2990005-6) | Checked by hand, 2026-12-26: “more useful information than general shop conditions” | 2026-12-26 | 2027-12-26 |
| `ovr-annex3` | AI Act, Annex III point 4(b): allocating tasks by behavior or traits is high-risk | [Regulation 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689) | "to allocate tasks based on individual behaviour or personal traits or characteristics" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Kwon and others; Kesavan and Kushwaha; Sun and others; van Donselaar and others; Fildes and others; Fransoo and Wiers; Dietvorst and others | What overrides did, read at the abstract | All rights reserved; quoted briefly |
| Ercan and others | What planners say about automatic plans | Open access; quoted briefly |
| Bertrand; Ragatz and Mabert | Load limits and due dates, read at the abstract | All rights reserved; quoted briefly |
| Regulation (EU) 2024/1689 | High-risk uses at work | Reuse allowed with the source named |
| Our own simulation, 2026-12-26 | The overrun table | This repository's |
