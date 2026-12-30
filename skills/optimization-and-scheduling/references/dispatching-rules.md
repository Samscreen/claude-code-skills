# Dispatching rules

Read this for choosing the next job at a machine by a simple rule (first come first served,
shortest job, earliest due date, critical ratio, apparent tardiness cost), and for deciding
between such a rule and a solver that plans ahead: when each wins, how to combine them, and how
to find out for your own shop.

Choosing the solver itself is the optimization-and-scheduling module's. How often to solve
again, and keeping a published plan steady, are rosters-and-replanning's. Running the comparison
is simulation's, and people changing the order is overrides-and-slack's.

## Rules

1. **Always try the rules first, and keep the best one as the yardstick.** They take little
   code, run instantly and can be done by hand when the computer is down. A solver earns its
   place by beating the best rule on your own jobs, not by beating first come, first served.
2. **Pick the rule for the measure you're judged on** (table below). No rule is best at
   everything (fact `disp-none-best`). Write the measure down before comparing.
3. **Expect a solver to win where planned times hold** and jobs compete for a few machines, and
   its lead to shrink as actual times stray from planned (facts `disp-global`,
   `disp-uncertain`).
4. **Never run a fixed plan against a moving shop.** Solve again as jobs arrive or finish, or use
   the rule: a plan solved once and followed to the letter fell behind quickly in 53 test shops
   once times varied (fact `disp-uncertain`).
5. **Follow a solver's plan as an order, not a clock.** When a machine falls free, start the
   waiting job the plan puts first, even if its planned start was earlier or is later. That is a
   dispatching rule whose priority the solver computed (fact `disp-index`).
6. **Give the solver the best rule's schedule as a hint, and keep whichever is better.** A run
   stopped at its limit can be worse than the rule. Score both with the plan checker.
7. **Test at your real load, with your real spread of times, over many seeded repeats.** Quiet
   shops make every method look alike.
8. **Break ties the same way every time,** by due date and then job number, so a rerun gives the
   same order.
9. **Show the reason beside the job:** "due soonest", "2 hours of slack left". A rule people can
   check in their heads is easier to correct when its data is wrong.

### The common rules

| Rule | Next job | Good for | Watch for |
|---|---|---|---|
| FCFS | Arrived first | Fairness people can see; little else | The baseline to beat, never the target |
| SPT | Shortest step here | Mean time in the shop, number of late jobs | Long jobs wait and wait: cap their age |
| EDD | Earliest due date | The worst lateness on one machine | Once overloaded, it spreads lateness over everyone |
| CR | Least (due − now) / work left | Watching jobs with work still ahead | Below 1 is late already; the ratio turns negative past due |
| ATC | Highest `exp(−slack / (k × mean time)) / time` | Total tardiness: due dates when quiet, short jobs when late | `k` and the wait allowance need tuning |

The formulas are as a published comparison of rules lists them (fact `disp-formulas`). On one
machine with every job present, SPT gives the least mean completion time and EDD the least
maximum lateness; we checked both against every order of 1,000 random six-job sets. For total
*tardiness*, where an early job counts as zero, neither is safe: EDD was best on 34% of those sets
and SPT on 5%.

ATC's `k` says how far ahead slack matters. For one machine it "usually lies between 1 and 3"
(fact `disp-atc-k`). In a job shop, subtract from the slack the work *and the waiting* still to
come at later machines. Changeovers that depend on the order have a version of ATC with a term
for the setup (ATCS), from the same paper.

```python
import math
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Waiting:
    """One job waiting at a machine, in hours."""

    job: str
    here: float  # planned time of the step waiting; above zero
    later: float  # planned time of the steps after it
    due: float


def atc(job: Waiting, now: float, mean_here: float, k: float = 3, wait: float = 2) -> float:
    """Apparent tardiness cost: higher goes first. Later steps wait `wait` times their work."""
    slack = job.due - now - job.here - (1 + wait) * job.later
    return math.exp(-max(0.0, slack) / (k * mean_here)) / job.here


def pick(queue: Sequence[Waiting], now: float) -> Waiting:
    mean_here = sum(job.here for job in queue) / len(queue)
    return min(queue, key=lambda job: (-atc(job, now, mean_here), job.due, job.job))
```

### What we measured

A simulated shop, run here on 2026-12-26: five machines, 140 jobs of three steps in random order,
planned times 1 to 20 (evenly spread), due dates 1.5 to 5 times the job's own work, 90 jobs
measured, 12 shops for each column. CP-SAT, on one worker with a short limit (0.05 units of
deterministic time a solve), solved again at each arrival, and machines followed its order.
Figures are mean lateness (early jobs count as zero), then the share of jobs late.

| Method | 80% load, times as planned | 80%, times vary 50% | 95%, as planned | 95%, vary 50% |
|---|---|---|---|---|
| FCFS | 11.5, 36% | 15.4, 41% | 32.3, 61% | 39.1, 64% |
| SPT | 8.0, 19% | 10.7, 24% | 24.5, 29% | 27.3, 33% |
| EDD | 3.9, 21% | 8.2, 33% | 20.0, 55% | 26.4, 62% |
| CR | 3.8, 28% | 7.5, 40% | 19.8, 64% | 25.5, 68% |
| ATC | 3.6, 15% | 6.8, 22% | 15.9, 32% | 21.3, 39% |
| CP-SAT, no hint | 4.4, 19% | 8.1, 29% | 23.0, 41% | 34.3, 54% |
| CP-SAT, hinted with ATC | 3.4, 19% | 6.6, 25% | 16.8, 36% | 23.7, 46% |

- **ATC and hinted CP-SAT can't be told apart** in any column: the largest gap was 2.4 ± 3.2, in
  ATC's favor.
- **Without the hint, CP-SAT was worse** at 95% load, by 6.2 ± 2.9 and 10.6 ± 8.8. Even the
  hinted solver proved its answer optimal in only about half its solves there, against over 80% at
  80% load.
- **Among the rules, ATC had the least mean lateness** in all four settings, over 100 more shops
  each. SPT came 5.3 to 8.5 behind it, but had the fewest late jobs at 95% load: 35% and 42%,
  against 64% to 74% for EDD and CR.
- **Ten times the solver limit may help, and we can't show it does.** On eight shops at 95% load,
  times as planned, hinted CP-SAT came 1.5 ± 2.6 ahead of ATC.

**Its limits:** one made-up shop, one objective, no setups, breakdowns or crews, ATC's two settings
picked without tuning, and few jobs waiting at once. CP-SAT ran on one worker, where it's designed
for eight or more (fact `os-cpsat-8-workers`), so this may understate it. It shows how to compare,
and why a hint and a strong baseline matter. It doesn't show that a rule matches a solver in your
shop: setups and shared crews give planning ahead more to work with, and this has neither.

## Mistakes

- **Comparing the solver with first come, first served only.** Every rule beat that in our runs.
- **Judging a solver by its optimal gap.** It is optimal for the jobs known now, with planned
  times. Tomorrow's arrivals aren't in it.
- **Solving on arrival with no hint and a short limit,** then blaming the solver.
- **A due-date rule on dates nobody believes.** Every job marked urgent makes EDD first come,
  first served.
- **SPT with no age limit.** The longest job is always next week's.
- **Using ATC with a published `k`** and never trying others on your own jobs.
- **Dropping dispatching once a solver arrives.** Between solves, something still decides what
  runs next.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No rule as a baseline | A solver project with no EDD, SPT or ATC result | `GAP` | Rule 1 |
| Measure unnamed | "Better schedule" with no measure | `GAP` | Rule 2 |
| Plan solved once a week, run as written | No re-solve on arrivals or breakdowns | `DRIFT` | Rule 4 |
| Start times enforced | Machine idle, job waiting, planned start later | `DRIFT` | Rule 5, unless the wait is meant |
| Solver result used unchecked against the rule | A stopped run published as it came | `DRIFT` | Rule 6 |
| Ties at random | Two runs, two orders | `DRIFT` | Rule 8 |
| A solver for one quiet machine | Load low, no setups, one step a job | `OVER` | EDD or ATC |

## Why

### Rules first, solver when it pays (rules 1 to 3)

- **The advice:** the best simple rule is the yardstick; a solver replaces it on evidence.
- **The reason:** the studies split by uncertainty. On 53 standard job shops, as times became
  less certain, simple rules did as well as or better than more sophisticated methods (fact
  `disp-uncertain`). A review puts the other side: with heavy competition for key machines and
  fairly low uncertainty, planning the whole shop can improve much on local rules (fact
  `disp-global`), and says the crossing point depends on the system. On one machine with setups
  that depend on the order, planning a rolling window beat simple rules (fact `disp-setups`). So
  measure your own.
- **What others do:** the paper that introduced ATC found it ahead of rival rules on weighted
  lateness in simulated shops, and good on the number of late jobs too (fact `disp-atc`).
- **What it costs:** a rule sees one queue. It can't hold a machine for a job about to arrive,
  group setups across a day, or see that two late jobs need the same person.
- **When to choose differently:** go to the solver first where rules can't express the problem:
  shared crews, long setups, batches, or hard limits on people.

### The plan as a priority order (rules 4 to 6)

- **The advice:** solve often, run the plan as an order, and start the solver from the rule.
- **The reason:** a published simulation used a schedule remade at intervals as the priority for
  dispatching. It beat local rules with varying times and breakdowns, until uncertainty was high
  for how often it was remade; then it fell to their level (fact `disp-index`).
- **What it costs:** starting whatever is next never leaves a machine idle on purpose. If the plan
  waits for a hot job, or to save a setup, that wait must be marked in the plan as meant.
- **When to choose differently:** where people or trucks are booked to the clock, hold the times
  and re-solve only outside the frozen window.

## Facts

Findings, each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `disp-uncertain` | 53 standard job shops, shortest overall time as the goal | [Lawrence and Sewell, 1997 (PDF)](https://leeds-faculty.colorado.edu/lawrencs/Research/PubPapers/Heuristic%20vs%20Optimal%20Schedules.pdf) | Checked by hand, 2026-12-26: “fixed optimal sequences derived from deterministic assumptions quickly deteriorate” and “simple dispatch heuristics provide performance comparable or superior” | 2026-12-26 | 2027-12-26 |
| `disp-global` | Review: planning the whole shop wins under low uncertainty; the limit depends on the system | [Aytug and others, 2005 (PDF)](https://akturk.bilkent.edu.tr/ie573/reactive.pdf) | Checked by hand, 2026-12-26: “relatively low uncertainty, global scheduling has the potential to significantly improve shop performance” and “appears to be system-dependent” | 2026-12-26 | 2027-12-26 |
| `disp-index` | A schedule remade at intervals, used as a priority index (Barua and others, 2001, as the review reports it) | [Aytug and others, 2005 (PDF)](https://akturk.bilkent.edu.tr/ie573/reactive.pdf) | Checked by hand, 2026-12-26: “serves to provide a priority index for the jobs as execution unfolds” and “to a level comparable to that of myopic dispatching rules” | 2026-12-26 | 2027-12-26 |
| `disp-setups` | One machine, order-dependent setups, worst lateness (Ovacik and Uzsoy, 1994, as the survey reports it) | [Ouelhadj and Petrovic, 2009 (PDF)](https://akturk.bilkent.edu.tr/ie573/Petrovic.pdf) | Checked by hand, 2026-12-26: “rolling horizon scheduling outperforms myopic dispatching rules” | 2026-12-26 | 2027-12-26 |
| `disp-none-best` | Survey of dynamic scheduling: no rule is best on every measure | [Ouelhadj and Petrovic, 2009 (PDF)](https://akturk.bilkent.edu.tr/ie573/Petrovic.pdf) | Checked by hand, 2026-12-26: “no rule performs well for all criteria” | 2026-12-26 | 2027-12-26 |
| `disp-formulas` | Formulas for ATC, CR, EDD and SPT | [Sels and others, appendix (PDF)](https://www.projectmanagement.ugent.be/sites/default/files/files/machinescheduling/PriorityRulesAppendix.pdf) | Checked by hand, 2026-12-26: “Apparent Tardiness Cost” and “Critical Ratio” | 2026-12-26 | 2027-12-26 |
| `disp-atc` | ATC's paper: tested in simulated job shops for weighted lateness | [Vepsalainen and Morton, 1987](https://dlnext.acm.org/doi/10.5555/3217818.3217826) | Checked by hand, 2026-12-26: “not only superior to competing rules for minimizing weighted tardiness penalties” | 2026-12-26 | 2027-12-26 |
| `disp-atc-k` | ATC's look-ahead for one machine; the ATCS rule for setups | [Lee, Bhaskaran and Pinedo, 1997 (PDF)](https://www.chapmanhall.com/ii/sample/ii290105.pdf) | Checked by hand, 2026-12-26: “usually lies between 1 and 3” | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Lawrence and Sewell; Aytug and others; Ouelhadj and Petrovic | Rules against planned schedules | All rights reserved; quoted briefly |
| Sels and others; Vepsalainen and Morton; Lee and others | The rules' formulas and tuning | All rights reserved; quoted briefly |
| Our own simulation, 2026-12-26, with OR-Tools 9.15 | The comparison table | This repository's |
