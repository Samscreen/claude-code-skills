# Work methods and layout

Read this for how long work should take and how to arrange it: process charts, time studies, work
sampling, standard times, learning curves, takt and line balance, bottlenecks, one worker on several
machines, changeovers, cells, plant layout, OEE, and planning a project.

`studying-work` in `human-factors` finds what a step is for before you cut it, `work-instructions`
writes the method down, `simulation` in `optimization-and-scheduling` tests a layout, and
`overrides-and-slack` there says how full to load. It builds on `probability-and-statistics` in
`data` for samples and intervals, and on arithmetic.

## Rules

**Keep aisles, exits, electrical clearances and guards out of every trade.** Moving a machine, a
rack or a crane path can need an engineer for the floor, anchors and power. No time target may need
a guard open or a lockout skipped.

### The basics

- **Observed time** is what the watch says. **Normal time** is that times a **rating** for pace.
  **Standard time** adds **allowances** for rest, personal needs and small delays.
- **Cycle time** is the gap between finished pieces. **Takt time** is the gap customers need:
  working time over demand. **Lead time** is how long one piece takes from start to end, waiting
  included.
- **The bottleneck** is the step with the least capacity for the work it's given.
- **Little's law:** work in process = output rate × lead time (fact `wml-little`).
- **OEE** is the share of planned time turned into good parts at full speed.

### The rules

1. **Do it with the people who do the work, and tell them first what it's for,** and the steward if
   there's one. Stand in plain sight, never time in secret, and show the sheet to the person timed.
   Never use a study to discipline anyone. People hide the real method from a study that can hurt
   them.
2. **Fix the method before you time it.** Chart every operation, move, check, wait and store. Most
   of the lead time is waiting, so drop or join steps before speeding one up.
3. **Treat the rating as a judgment.** It's the most subjective step. Record it before working out
   the time, and have two people rate the same jobs.
4. **Say what the allowance is a share of.** Books differ. 15% added to normal time isn't 15% of the
   shift: for the shift, divide by 0.85.
5. **Sample rounds, not glances.** Machines seen on one walk share a cause, so 400 looks on ten
   walks aren't 400 samples. Walk at random times, on many days.
6. **Name the learning curve.** "85%" means each doubling cuts the average (Wright) or the unit
   (Crawford) to 85% (fact `wml-wright`). The totals differ widely. A break in the work loses some
   of it, which the formula leaves out (fact `wml-forget`).
7. **Balance to a bit under takt.** The work divided by takt gives the fewest stations. The order of
   tasks often needs one more. Loaded to exactly takt, any hiccup is a late piece.
8. **Improve the bottleneck, and pace the rest to it.** Running others faster builds stock, and by
   Little's law it lengthens the lead time.
9. **For one worker on several machines, count the waiting.** Machines stop at random, so two can
   need the worker at once. The average load hides it.
10. **In a changeover, move work outside the stop first:** tools, prints and preheating done while
    the last job runs. Freed time becomes more, smaller runs. It's cash only if it's sold.
11. **Lay out by flow times distance, then check what flow can't see:** noise, fumes, crane reach,
    drains, power and fire separation. Draw the path one part really takes (a spaghetti diagram).
12. **Compare OEE only with the same machine's past.** People define it differently (fact
    `wml-oee`), and in one count most machines sat at the system's default for speed (`machine-data`
    in `operations`). 85% as "world class" had no study behind it that we could find. It's about 90%
    × 95% × 99%, three targets multiplied.

### Which method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| Stopwatch study | Short, repeated work with a settled method | Long, varied or thinking work |
| Work sampling | Shares of time across a crew or shop | You need one job's time |
| Predetermined times | A method not running yet | Machine-paced work, an untrained analyst |
| Past job records | Long jobs, rough quotes | The records hold padding or missed clock-outs |
| Takt and balance | Steady, similar pieces | A mix that changes daily: use Little's law |
| From-to chart | Placing departments | Loads differ in size: weight them |
| Critical path | One-off projects | Shared people: they aren't in the path |
| Earned value | Cost against plan on a big job | The end: its schedule index returns to 1.0 even if late (fact `wml-spi`) |

A predetermined time unit (TMU) is 1/100,000 hour, 0.036 seconds (fact `wml-tmu`). So 850 TMU is
30.6 seconds, before allowances. A slip is off by 60 and still looks right.

### Clearances and the law, US federal rules

- Where trucks or other handling equipment run, aisles need "sufficient safe clearances", and
  permanent ones get marked (fact `wml-aisle`). There's **no width in that rule**. Any figure you're
  quoted comes from a truck maker, a consensus standard or habit.
- The walk to an exit is at least 28 inches wide everywhere, more if the crowd needs it (fact
  `wml-exit`). That's the federal floor. Local building and fire codes may ask for more: ask the
  code official before moving anything near one.
- Keep the space in front of electrical panels clear, 30 inches or the panel's width if that's more
  (fact `wml-panel`). It's 3 feet deep at least. Over 150 volts to ground, as on 480-volt panels,
  it's 3.5 feet facing grounded metal, concrete, brick or tile, and 4 facing live parts (the
  section's Table S-1). Store nothing there, and have an electrician check it before a machine is
  set.
- Short breaks of 5 to 20 minutes are paid time (fact `wml-break`).
- **With a union, read the contract first.** A rate or standard written in it can't change without
  the union's consent (fact `wml-consent`). Bargain over any other change to standards, or the pay
  tied to them, before you make it (fact `wml-bargain`). Exceptions are narrow. Hand over the study
  sheets when the union asks (fact `wml-data`). Its own time study in your plant is a balance: a
  union [won one in 1969](https://static.case.law/f2d/419/cases/1275-01.json), and in 1994 the same
  court refused one, since nothing showed the union needed it to argue its case (fact `wml-union`).
  Ask a labor lawyer before you change it or say no.
- **Without a union,** workers who object together to a study or a rate are still protected (fact
  `wml-concerted`). Some states limit warehouse quotas.

### Projects

Break the job into deliverables until each has one owner and one end. The longest chain is the
**critical path**, and **float** is how late a task can be without moving the end. Tasks on one
chain share it, so it's spent once. Where chains meet, the finish is later than either says (fact
`wml-merge`): three separate chains, each 80% likely to be on time, all make it 51% of the time.

### Worked examples

**A standard time.** Observed 1.80 minutes, rating 105%: normal is 1.89. With 15% added: 2.17
minutes, 221 pieces in 480 minutes. With 15% of the shift: 1.89/0.85 = 2.22 minutes, 216 pieces.
Check: 480 × 0.85 ÷ 1.89 = 216. How many cycles to time? Ten trial readings spread 12%. For ±5% at
95% confidence, (1.96 × 0.12/0.05)² = 22.1 if the spread were known. From ten readings it's (2.26 ×
0.12/0.05)² = 29.5, so time 30.

**A sampling study.** Forty machines on ten walks, 25% idle. As 400 separate looks it's ±4.2 points.
If machines on a walk agree a little (correlation 0.1), each look is worth 1/(1 + 39 × 0.1) = 1/4.9.
That's 82 looks and ±9.4 points. Ten more walks help. More machines per walk don't.

**Three machines, one worker.** Each runs 11 minutes, then needs 4. By averages, one worker covers
15/4 = 3.75 machines. If stops and service come at random, three machines make 10.3 pieces an hour,
not 12, and a fourth adds 2.1, not 4. If both times are steady and the worker's round is fixed,
three do make 12. Yours is in between, so time it.

```python
from math import factorial, log2

def pieces_per_hour(machines, run, service):
    """One worker, random run and service times in minutes (the finite-source queue)."""
    r = service / run
    idle = 1 / sum(factorial(machines) / factorial(machines - k) * r**k for k in range(machines + 1))
    return (1 - idle) * 60 / service

assert abs(pieces_per_hour(3, 11, 4) - 10.27) < 0.01
assert abs(pieces_per_hour(4, 11, 4) - 12.33) < 0.01

first, units, slope = 20.0, 40, log2(0.85)          # 20 hours for the first, "85% curve"
crawford = sum(first * k**slope for k in range(1, units + 1))
wright = units * first * units**slope
assert round(crawford) == 429 and round(wright) == 337      # one name, 27% apart
```

### Second checks

- Multiply standard times by last month's output. Compare with the hours paid.
- Work in process over output rate should match the lead time you see. If not, a count is wrong.
- Work out OEE as good parts × ideal cycle ÷ planned time. It must equal the three factors
  multiplied.

## Mistakes

- **Taking takt for capacity.** [A government
  page](https://www.epa.gov/sustainability/lean-thinking-and-methods-cellular-manufacturing) defines
  it as what an operation can produce. It's what demand needs.
- **Pushing OEE on a machine that isn't the bottleneck.** It rises by making stock nobody ordered.


- **Planning a move with no room to pull a shaft, a mold or a motor.**


## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Exits and panels | Stock or a machine in the clear space | BLOCKER | Move it now |
| Standard | No method, date, rating or allowance base | GAP | Restudy with the crew |
| Union shop | Standard changed without bargaining, or against the contract | BLOCKER | Stop, and ask counsel |
| Sampling | Fewer than 20 rounds, or fixed times | GAP | More rounds, random times |
| Learning curve | Slope with no system named | GAP | Name it, redo the total |
| OEE | Breaks or changeovers left out unsaid | GAP | Write the definition beside it |
| Standard's age | Tool, part or machine changed since | DRIFT | Restudy |

## Why

### The standard describes the work, not the worker

**The advice.** Use times to plan, quote and find trouble.

**The reason.** The rating and allowance are opinions. They can't carry a warning letter.

**What others do and why.** Some shops pay by the piece, since output does rise.

**What it costs.** You lose a lever, and have to manage by talking.

**When to choose differently.** Where a contract sets piece rates, follow it exactly.

### Look at the bottleneck first

**The advice.** Spend improvement time where the queue is.

**The reason.** An hour saved elsewhere ships nothing more.

**What others do and why.** Everyone gets a target, because it seems fair.

**What it costs.** Some machines stand idle, and it looks bad.

**When to choose differently.** For safety, quality or a worker's strain, fix any step.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wml-little` | Little's law, for any order of work | [Lazowska and others](https://homes.cs.washington.edu/~lazowska/qsp/Images/Chap_03.pdf) | "must equal the product of the throughput of that system and the average time spent in that system" | 2026-12-29 | 2028-12-29 |
| `wml-wright` | Wright's curve is the running average | [Naval Postgraduate School](https://www.dair.nps.edu/bitstream/123456789/4419/1/SYM-AM-21-112.pdf) | "the cumulative average labor cost would decrease at a constant rate" | 2026-12-29 | 2028-12-29 |
| `wml-forget` | Curves leave out forgetting | [Naval Postgraduate School](https://www.dair.nps.edu/bitstream/123456789/4419/1/SYM-AM-21-112.pdf) | "An implicit assumption in the traditional learning curve theories is that knowledge obtained through learning does not depreciate" | 2026-12-29 | 2028-12-29 |
| `wml-oee` | OEE has many definitions | [Groningen thesis](https://fse.studenttheses.ub.rug.nl/22111/1/MAhmed_IPFinal.pdf) | "the abundance of definitions and suggested uses of OEE has resulted in significant confusion" | 2026-12-29 | 2028-12-29 |
| `wml-spi` | The schedule index ends at 1.0 | [DOE](https://www.energy.gov/sites/default/files/2015/12/f27/Snippet_6.1_with_notes.pdf) | "SPI returns to 1.0 at the completion of every project whether it was completed on time or late" | 2026-12-29 | 2028-12-29 |
| `wml-tmu` | The predetermined time unit | [MTM](https://ticonhelp.mtm.org/en/_zeiteinheit.htm) | "100,000 TMU = 1 hour" | 2026-12-29 | 2028-12-29 |
| `wml-aisle` | Aisles where handling equipment runs, no figure | [29 CFR 1910.176](https://www.ecfr.gov/current/title-29/section-1910.176) | "Where mechanical handling equipment is used, sufficient safe clearances shall be allowed for aisles" | 2026-12-29 | 2027-12-29 |
| `wml-exit` | Exit width | [29 CFR 1910.36](https://www.ecfr.gov/current/title-29/section-1910.36) | "An exit access must be at least 28 inches (71.1 cm) wide at all points." | 2026-12-29 | 2027-12-29 |
| `wml-panel` | Electrical working space | [29 CFR 1910.303](https://www.ecfr.gov/current/title-29/section-1910.303) | "shall be the width of the equipment or 762 mm (30 in.), whichever is greater" | 2026-12-29 | 2027-12-29 |
| `wml-break` | Short breaks are paid | [29 CFR 785.18](https://www.ecfr.gov/current/title-29/section-785.18) | "They must be counted as hours worked." | 2026-12-29 | 2027-12-29 |
| `wml-bargain` | Bargain before the change | [NLRB](https://www.nlrb.gov/about-nlrb/rights-we-protect/the-law/bargaining-in-good-faith-with-employees-union-representative) | "before negotiating with the union to agreement or overall impasse" | 2026-12-29 | 2027-12-29 |
| `wml-consent` | Contract terms need consent | [NLRB](https://www.nlrb.gov/about-nlrb/rights-we-protect/the-law/bargaining-in-good-faith-with-employees-union-representative) | "Modify any term of a collective-bargaining agreement without the union's consent." | 2026-12-29 | 2027-12-29 |
| `wml-data` | Relevant data goes to the union | [NLRB](https://www.nlrb.gov/about-nlrb/rights-we-protect/the-law/bargaining-in-good-faith-with-employees-union-representative) | "Refuse to furnish information the union requests that is relevant to the bargaining process" | 2026-12-29 | 2027-12-29 |
| `wml-union` | A union's own study is a balance | [8th Circuit, 1994](https://static.case.law/f3d/33/cases/1019-01.json) | "a union have alternate means of effectively representing the employees on the particular bargaining issue" | 2026-12-29 | 2027-12-29 |
| `wml-concerted` | Rights without a union | [NLRB](https://www.nlrb.gov/about-nlrb/rights-we-protect/your-rights/employee-rights) | "Employees who are not represented by a union also have rights under the NLRA." | 2026-12-29 | 2027-12-29 |
| `wml-merge` | Merging chains slip | [NASA schedule handbook](https://www.nasa.gov/wp-content/uploads/2020/11/nasa_schedule_management_hand_book.pdf) | "merge bias is the impact of having two or more parallel paths of activities" | 2026-12-29 | 2028-12-29 |


## Sources

| Source | Used for | License |
|---|---|---|
| eCFR, NLRB, NASA, DOE, EPA | Clearances, labor, projects, takt | US government work |
| Lazowska, NPS, MTM, Groningen, the court | Methods and their limits | Cited |

**Not read or verified:** the paid layout and work-study textbooks, truck-aisle standards, state
fire and labor codes, and Labor Board cases after 1994. No source was found for "85% is world
class". The 0.1 correlation, 20 rounds and "a bit under takt" are the author's. The code was run
here on Python 3.14. No licensed or academic expert in this field has reviewed this.
