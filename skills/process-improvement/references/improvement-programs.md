# Improvement programs

Read this for lean, the Toyota Production System, Six Sigma, theory of constraints, TPM, TQM,
kaizen, ISO 9001, Shingo and Baldrige: the ideas under them, how they compare, what the evidence
says, who certifies whom, why programs die, and what a procedure on kaizen events, problem solving
or daily meetings needs.

`value-stream-mapping` maps the work, `workplace-and-flow-tools` holds 5S, changeover and kanban,
`six-sigma-and-variation` the statistics and five whys, and `uptime-and-downtime` equipment
losses. `work-instructions` says how to write a procedure, `shop-quality` whether ISO 9001 pays. It
builds on `work-methods-and-layout` for takt, the bottleneck and Little's law.

## Rules

### The basics: the ideas under every program

- **Value** is what the customer would pay for. The rest is cost, though some of it you must do.
- **Flow.** Work should keep moving. Most of a job's life is spent waiting.
- **Pull.** Start work when the next step has room, not when this one is free.
- **Cause, not symptom.** Fix a problem where it starts, and check that it stayed fixed.
- **Visible problems.** Anyone walking by can tell normal from not normal.
- **Standard, then better.** Agree on one best way today, then change it on purpose.
- **The bottleneck** sets the output. An hour saved elsewhere ships nothing.
- **Less variation.** Uneven work, times and quality need stock, spare capacity or late orders.
- **Respect.** The people who do the work find and test the change.

A program is a way to do these on purpose. A shop can use all nine and name none.

### The programs side by side

| Program | Attacks | Its loop | Built for | Takes | Same idea elsewhere | In a small shop with many products |
|---|---|---|---|---|---|---|
| Lean, or the Toyota Production System (TPS) | Waiting and waste | Plan-do-check-act (PDCA) | Cars, repeated | Managers on the floor daily, for years | JIT, "make only what's needed now" | Keep flow and visible problems. Drop takt lines and part-number cards for one-offs |
| Six Sigma; Lean Six Sigma adds lean tools | Defects and spread | DMAIC: define, measure, analyze, improve, control | Electronics, high counts | Data, trained people, months a project | TQM's statistics, with projects, roles and savings targets | Good on one costly, repeated defect. Skip the ranks |
| Theory of constraints (TOC) | The one limit on output | Five focusing steps: identify, exploit, subordinate, elevate, repeat | Plants with a clear bottleneck | One decision-maker who will let machines idle | Lean's pull; drum-buffer-rope | Often the best fit, in the author's judgment. The limit can move with the mix |
| TPM, total productive maintenance | Breakdowns, short stops, speed loss | Autonomous care, planned care, focused fixes | Automatic lines | Operator time every shift | 5S on machines | Use operator care on the busiest machines only |
| TQM, total quality management | Quality everywhere | PDCA | Large firms, 1980s | Top managers, all staff | ISO 9001, Baldrige | Sound, and tested on large firms. You'll meet it as ISO 9001 |
| Quick response manufacturing (QRM) | Lead time | Measure lead time, form cells, cap work between them | Low volume, custom | Spare capacity on purpose | Lean for job shops | Designed for it, by its own authors. Spare capacity costs money |
| ISO 9001 | Customers' doubts | PDCA, audited | Any supplier | Records and a yearly audit | Baldrige, wider | Buy it when a customer needs it |
| Shingo, Baldrige | How the whole firm is run | Self-assessment and an award | Firms already good | Months of writing | Each other | Use the questions. Skip the award |

Plan-do-study-act (PDSA) is Deming's own version; he disowned PDCA. *Study* is the point: write
your prediction first, then compare.

### Names you'll hear

| Name | What it's for | Not when |
|---|---|---|
| A3 | One page that carries a problem from facts to check | It's filled in after the decision |
| Hoshin kanri, or policy deployment | Tie a few yearly goals to each team's work | Goals change monthly |
| Daily management, tiered meetings, huddle | Catch today's misses today | Nobody can act on them |
| Gemba walk | Managers look where the work is | It becomes an inspection |
| Kaizen; kaizen event, blitz | Small steps by all; one problem in days | The fix needs a design or a purchase |
| Kata | Practice of small tests toward a target | There's no coach |

### Rules for running one

1. **Choose by the problem, not by the program.** Late: map it and find the limit. Bad parts:
   variation. Stops: machine time. Lost things: 5S. One problem at a time.
2. **Take the measure before anyone changes anything,** and keep the definition fixed.
3. **Don't pick the worst month as the "before."** It would have improved alone (example 2).
4. **Count cash only where money moves:** more sold through the bottleneck, less bought, less
   overtime. Saved minutes elsewhere are room, not dollars.
5. **Promise nobody loses a job or pay to an improvement,** or ideas stop.
6. **Name who keeps each change, by role.** In India's trial, the reasons given most for dropping
   practices were managers leaving and directors short of time (fact `imp-why`).
7. **Protect the time.** Overtime for every miss leaves no hours for the cause.

**Can a shop that uses none of this start?** Yes, if one manager can look daily and one measure
exists. If times aren't recorded or people fear the numbers, fix that first. Trial one area and one
problem for about six weeks, half of it measuring. Stop if the measure hasn't moved or nobody keeps
it up. That's enough for one problem, not a program. Don't start with belts, software, shop-wide 5S
or an award.

### What the evidence says

- **The best trial:** large Indian weaving plants given free consultants gained 17% in productivity
  in a year (fact `imp-india`). Eight years on about half the practices were gone (fact
  `imp-dropped`), yet the plants stayed ahead.
- **America's wartime Training Within Industry (TWI):** trained firms gained 6% in a year and 27%
  after ten (fact `imp-twi`) on firms that applied and weren't trained. Most were large.
- **TQM and Six Sigma against similar firms:** 108 firms that took up TQM beat their benchmarks
  (fact `imp-tqm`), and 200 that took up Six Sigma beat matched firms, mostly on indirect costs
  (fact `imp-sixsigma`). The firms chose to start, so it isn't proof.
- **Lean and TPM:** plants using more of them ran better in a US survey (fact `imp-lean`).
- **QRM:** a short search found no test against similar firms.
- **Small firms:** in Tanzania, kaizen training showed results only after three years, for those
  taught in class and on site (fact `imp-tanzania`).
- **Theory of constraints:** the main review pooled over 80 published *successes* and found no
  reports of failure (fact `imp-toc`).
- **"70% fail" has no study behind it.** It began as an "unscientific estimate" of 50% to 70%, on
  reengineering alone (fact `imp-seventy`). **"Only 2% of lean programs work"** is a 2007 trade
  survey, as a consultant reported it: 2% had *fully* met their objectives, and 24% reported
  significant results (fact `imp-two`).

### Who certifies what

- **People:** a green belt runs projects part of the time, a black belt leads them, and a yellow
  belt helps. No one body owns belts or "lean" titles. A certificate proves study, not results: ask
  for one project's before and after.
- **Companies:** a registrar certifies ISO 9001. It proves a system exists and was audited.
- **Awards:** from the 2026 cycle the Alliance for Performance Excellence runs Baldrige's process
  under NIST's oversight (fact `imp-baldrige`).

### What a procedure on this needs

`work-instructions` covers how to write one.

| Procedure | Purpose and roles | Steps in order | Record | Limits and safety | Checked by | Fails when |
|---|---|---|---|---|---|---|
| Kaizen event | One bounded problem in 1 to 7 days. A sponsor decides, a leader runs it, the area's people test it | Pick; measure long enough to see it about 20 times; list the hazards; brief the crew; watch; list causes; get each guard, code or drawing owner's yes; try; keep or undo; write the new standard; train every shift; hand over | Charter, before and after, open actions with owner and date | No guard, lockout, code or drawing changed without its owner. Nothing wired, piped, anchored or lifted by the team itself. Who can stop it | Same measure at 30, 60 and 90 days | The action list outlives the team |
| One-page problem solving (A3). `six-sigma-and-variation` has 8D for quality and customer problems | Stop a repeat. The area's lead owns it, a manager coaches | Make people safe; hold every suspect part, at the machine, in stock, on the truck and at the customer, and tell the customer; state the gap in numbers; find where it starts; test the cause; fix; check; share | One page, dated, with the prediction | Test by taking the cause away. Put it back only if that can't hurt anyone or ship a bad part; otherwise test on scrap or on paper | No repeat in a period set beforehand | The cause is "operator error" |
| Daily meeting | See yesterday's misses. Lead runs it, each area speaks, a manager comes | Safety; quality; late jobs; machines; people; who does what by when; what can't be fixed here goes up today, for an answer tomorrow. 10 minutes, standing | Board, list of actions with dates | No blame by name. Unsafe conditions don't wait for the meeting | Share of actions closed on time | It becomes reading numbers aloud |
| Yearly goals (hoshin kanri) | Three goals at most, one measure per area. The owner sets them, managers answer for them | Draft; ask each area what it takes; name what stops to make room; settle; post; review monthly; change or drop | One page per level | A goal never outranks safety, and no goal rewards hiding injuries or scrap | Monthly review held | Handed down with no talk |

**A filled-in problem page (made up).** *Gap:* 18 of 40 brake jobs stopped for something missing.
*Where:* 11 of the 18 lacked the tool list. *Test:* print it with the traveler for two weeks.
*Predict:* under 10 of 40. *Result:* 8 of 40. *Keep:* the scheduler prints it. *Check:* May 1.

### Worked examples

**1. Did it work?** Stops fell from 18 of 40 jobs to 8 of 40. If nothing had changed, a drop this
big would come by luck about 1.5% of the time (3% counting a rise too), and more often if you
picked these jobs for being bad. From 18 to 13 it's 18%: keep measuring.

**2. The worst month.** A cell scraps 9%, the shop averages 5%, and one month predicts the next
with correlation 0.4. With no event, expect 5 + 0.4 × 4 = 6.6%. A drop to 6.5% is nothing.

**3. The savings claim.** Twelve people each save 15 minutes a day for 250 days: 750 hours, at $60,
"$45,000." No overtime is cut. Two of them run the only bottleneck together, so it gains 62.5
hours. At $220 an hour after material, that's $13,750, if it's sold.

```python
from math import comb

def luck(before, after, n):
    """Chance of `after` or fewer stops in n jobs if both periods were alike (Fisher's exact test)."""
    total = before + after
    return sum(comb(total, k) * comb(2 * n - total, n - k) for k in range(after + 1)) / comb(2 * n, n)

assert round(luck(18, 8, 40), 3) == 0.015 and round(luck(18, 13, 40), 2) == 0.18
```

### Second checks

- Look for the gain in shipments or purchases. If it isn't there, it isn't cash.


## Mistakes

- **Starting with the vocabulary.** Say "waiting," not *muda*.
- **Taking a case study as an average.** Winners get written up.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A change to a guard or lockout | Made in an event with no safety owner | BLOCKER | Stop the machine, put it back, then review |
| Owner | A person who has left | DRIFT | Assign the role |
| Daily board | Yesterday's date missing | DRIFT | Restart it or take it down |

## Why

### Few problems, measured, then kept

**The advice.** One problem at a time, with a measure and an owner. **The reason.** Practices fade
when attention moves (fact `imp-why`). **What others do and why.** Launch shop-wide, for energy and
a common language. **What it costs.** Other areas wait. **When to choose differently.** A customer
or a danger sets the deadline.

### Borrow the ideas, skip the brand

**The advice.** Mix tools across programs. **The reason.** They share a loop and differ in where
they look first. **What others do and why.** Adopt one whole, since its parts support each other.
**What it costs.** You explain your own version. **When to choose differently.** A customer
requires one.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `imp-india` | First-year gain in the trial | [World Bank](https://documents1.worldbank.org/curated/en/346001518549616744/pdf/WPS8339.pdf) | "the 1-year impact of 17% reported in Bloom et al. (2013)" | 2026-12-29 | 2028-12-29 |
| `imp-dropped` | Practices dropped, eight years on | [World Bank](https://documents1.worldbank.org/curated/en/346001518549616744/pdf/WPS8339.pdf) | "about half of the management practices adopted in the original experimental plants had been dropped" | 2026-12-29 | 2028-12-29 |
| `imp-why` | Why they were dropped | [World Bank](https://documents1.worldbank.org/curated/en/346001518549616744/pdf/WPS8339.pdf) | "managerial turnover and the lack of director time were two of the most cited reasons" | 2026-12-29 | 2028-12-29 |
| `imp-twi` | TWI's effect on productivity | [Bianchi and Giorcelli](https://www.ipr.northwestern.edu/documents/working-papers/2021/wp-21-29.pdf) | "a 6-percent increase within one year of the training to a 27-percent increase after ten years" | 2026-12-29 | 2028-12-29 |
| `imp-tanzania` | Kaizen training's delay | [REPOA](https://repoa.or.tz/wp-content/uploads/2020/07/KM1_paper.pdf) | "the training impact on business performance was not significant shortly after the training" | 2026-12-29 | 2028-12-29 |
| `imp-tqm` | TQM firms against benchmarks | [Easton and Jarrell](https://openalex.org/W2162713867) | "is improved for the sample of firms that adopted TQM" | 2026-12-29 | 2028-12-29 |
| `imp-sixsigma` | Six Sigma firms against matched ones | [Swink and Jacobs](https://openalex.org/W2062209379) | "strong evidence of a positive impact on ROA" | 2026-12-29 | 2028-12-29 |
| `imp-lean` | Lean bundles, TPM among them | [Shah and Ward](https://openalex.org/W1984103729) | "lean bundles contribute substantially to the operating performance of plants" | 2026-12-29 | 2028-12-29 |
| `imp-toc` | The review's sample | [Mabin and Balderstone](https://openalex.org/W1584746503) | "Despite extensive searches, the research found no reports of failures." | 2026-12-29 | 2028-12-29 |
| `imp-seventy` | Hammer and Champy, 1993, as quoted | [StrategyU](https://strategyu.co/do-70-percent-of-change-initiatives-really-fail) | "Our unscientific estimate is that as many as 50 per cent to 70 per cent" | 2026-12-29 | 2028-12-29 |
| `imp-two` | The 2007 lean survey | [IndustryWeek](https://www.industryweek.com/leadership/companies-executives/article/21946187/everybodys-jumping-on-the-lean-bandwagon-but-many-are-being-taken-for-a-ride) | "Only 2% of companies who responded to the survey have fully achieved their objectives" | 2026-12-29 | 2028-12-29 |
| `imp-baldrige` | Who runs the award | [Baldrige Foundation](https://www.baldrigefoundation.org/baldrige-transition-faqs) | "Malcolm Baldrige National Quality Award process beginning with the 2026 award cycle" | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| The pages in the table | Evidence, and what each body says of itself | Short quotes |

**Not read or verified:** Hammer and Champy's book, and the TQM, Six Sigma, lean and constraints
studies past their abstracts. The fit judgments and the six weeks are the author's own. No licensed
or academic expert in this field has reviewed this.
