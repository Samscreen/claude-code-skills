# Simulating and testing a planner

Read this for trying a planner or a scheduling policy on a simulated shop before people rely on
it: choosing SimPy, Ciw or salabim, generating jobs, warm-up, repeats and confidence intervals,
comparing two policies fairly, and property-based tests with Hypothesis that can find a planner's
faults.

Checking one plan a solver returned, repeatable CP-SAT tests and benchmark instances with
published bounds are the plan-checking module's. Which rule or solver to try is
dispatching-rules', and how full to load is overrides-and-slack's. Property-based testing in
general is the testing skill's.

## Rules

1. **Simulate the policy, not the plan.** The simulator holds what really happens (actual
   durations, arrivals, breakdowns); the planner sees only what a person would know at that
   moment. A planner that reads the actual durations wins every test and no real day.
2. **Check the simulator on a case with a known answer first.** For one machine with random
   arrivals and exponential job times, the mean wait is load / (1 − load) job times: 4.0 at 80%.
   If it isn't, nothing else it says counts.
3. **Compare policies on the same jobs.** Generate each instance once from a seed, run every
   policy on it, and take the differences pair by pair. Give arrivals, durations and breakdowns
   a random stream each, so changing one leaves the others as they were.
4. **Repeat with different seeds, and report the interval.** Give the mean difference, its 95%
   confidence interval, the number of repeats and how many the better policy won. One run is an
   anecdote.
5. **Drop the start and the end.** A shop that starts empty flatters every policy. Collect only
   after a warm-up, and let late jobs finish so the worst ones aren't lost (fact `psim-warmup`).
   A shop that really does open empty each day needs neither.
6. **Write down the generator:** machines, routes, duration and arrival distributions, load, due
   dates, seeds, and the library's version. Vary load, due-date tightness and how far actual times
   stray from planned: the best policy changes with them. Add one set drawn from your records.
7. **Test the planner's properties on generated instances,** each against plain code that never
   calls the planner (table below).
8. **Plant faults and watch the tests fail.** Break the planner on purpose, one fault at a time.
   A test that passes on a broken planner is no evidence about a working one.
9. **State the size and limits beside every result,** and don't carry it to another shop. A
   simulation says what follows from its assumptions.

### Choosing a library

| Library | Fits | Notes |
|---|---|---|
| Plain Python: `heapq` and a loop | A job shop where the policy picks the next job | No dependency; our own comparison took about 120 lines, solver included |
| SimPy | Processes and shared machines in code | MIT; processes are generators that `yield` (facts `psim-simpy`, `psim-simpy-tag`) |
| Ciw | Networks of queues: arrivals, servers, routing | MIT; open queueing networks, with every visit recorded (fact `psim-ciw`) |
| salabim | Animation, for showing a shop to its people | MIT; needs `greenlet` in its default, yieldless mode (facts `psim-salabim`, `psim-salabim-yieldless`) |

The same queue (one machine, 80% load, 20,000 jobs, five seeds) gave 3.9 ± 0.4 in SimPy and
salabim and 4.3 ± 0.5 in Ciw; the exact answer is 4.0. A run took 0.2 seconds in SimPy, 0.4 in Ciw
and 5.7 in salabim, on one shared machine and one model: a hint, not a benchmark.

### A simulation checked against theory

```python
import math
import random
import statistics

import simpy

ARRIVALS, WARM_UP, LOAD = 20_000, 2_000, 0.8


def mean_wait(seed: int) -> float:
    gaps, work = random.Random(f"gaps {seed}"), random.Random(f"work {seed}")
    env = simpy.Environment()
    machine = simpy.Resource(env, capacity=1)
    waits: list[float] = []

    def job():
        arrived = env.now
        with machine.request() as turn:
            yield turn
            waits.append(env.now - arrived)
            yield env.timeout(work.expovariate(1))

    def arrivals():
        for _ in range(ARRIVALS):
            yield env.timeout(gaps.expovariate(LOAD))
            env.process(job())

    env.process(arrivals())
    env.run()
    return statistics.fmean(waits[WARM_UP:])


runs = [mean_wait(seed) for seed in range(20)]
half = 2.093 * statistics.stdev(runs) / math.sqrt(len(runs))  # Student's t, 19 degrees
print(f"{statistics.fmean(runs):.2f} +/- {half:.2f}; exact {LOAD / (1 - LOAD):.2f}")
```

It printed `3.97 +/- 0.14; exact 4.00`. High load needs far more: at 95%, 200,000 jobs and 20
repeats still left about 5% either way.

### Properties worth testing

| Property | What it catches |
|---|---|
| No overlap on a machine, none before its release, precedence kept, qualified people only | A constraint left out |
| The objective recomputed from the plan equals the one reported | A wrong objective |
| On instances of five jobs or fewer, equal to trying every order | A valid plan that isn't the best |
| Every instance the generator makes feasible gets a plan | A horizon or limit set too tight |
| Listing the jobs in another order leaves the best value the same | Dependence on input order |
| Doubling every time and date doubles the best value | A constant hidden in the units |
| Adding a job, or removing a machine, never improves the best value | A constraint that drops out |

All held on our planner over 166 instances for order, scale and an added job. The last three
compare two runs, so they need no known answer, but hold only for proven optima. A heuristic,
or a run stopped at its limit, can break them without a fault.

## Mistakes

- **Testing the planner on the durations it planned with.** Draw actual times apart from planned.
- **Comparing two policies on different random jobs,** then calling the gap a result.
- **Reading "no significant difference" as "the same".** Say how large a gap the test could see.
- **Judging a policy by mean lateness alone.** Report the share late and a high percentile too.
- **Adding repeats until the answer looks right.** Fix the number of repeats before you look.
- **Naming a file `queue.py` beside the simulation.** It hides Python's own `queue` module, and
  process pools fail to start. It happened to us while testing this module.
- **Trusting 100 examples to find a rare fault,** Hypothesis' default (fact `psim-hyp-default`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Planner sees the future | The simulator passes actual durations to the planner | `BLOCKER` | Rule 1 |
| No known-answer check | No test compares the simulator with theory | `GAP` | Rule 2 |
| One run per policy | A result with no seeds, repeats or interval | `GAP` | Rules 3 and 4 |
| Empty start counted | No warm-up in a shop that never empties | `DRIFT` | Rule 5 |
| Unrepeatable | Unseeded `random`, or no library versions | `DRIFT` | Rule 6 |
| Properties never seen to fail | No planted fault in the tests' history | `GAP` | Rule 8 |
| A result carried to another shop | A percentage quoted with no instance size | `DRIFT` | Rule 9 |

## Why

### Paired, repeated and checked (rules 1 to 5)

- **The advice:** a checked simulator, the same jobs for each policy, many seeds, an interval.
- **The reason:** luck in the jobs swamps the gap between policies. We ran five dispatching rules
  on 100 simulated shops at each of four settings (five machines, three steps a job, 90 jobs
  measured). Paired, the gap between two rules was known 2.3 to 5.4 times more closely than from
  separate jobs; at the busiest setting, one gap was 6.9 ± 1.3 paired and 6.9 ± 7.0 unpaired, so
  without pairing it would have looked like nothing. Ciw's own tutorial has ten seeded runs of
  one small bank whose mean waits range from 2.9 to 18.0 (fact `psim-spread`).
- **What others do:** Ciw's documentation teaches warm-up, cool-down and trials as standard steps
  (fact `psim-warmup`).
- **What it costs:** pairing needs the randomness drawn before the policy runs, or in streams of
  its own. Repeats cost machine time when the policy is a solver.
- **When to choose differently:** a formula answers a single queue's mean wait. Kingman's
  approximation matched our simulated queue within 2% for random arrivals, but overstated the wait
  by 34% at 70% load and 19% at 80% when both arrivals and job times were steady (a squared
  coefficient of variation of 0.25).

### Property tests with planted faults (rules 7 and 8)

- **The advice:** generated instances, plain-code checks, and faults planted to prove them.
- **The reason:** we planted three faults in a one-machine CP-SAT planner (a horizon too short, a
  release date ignored for one value, a due date ignored for one value), then ran Hypothesis with
  20 seeds each and up to 200 instances a run. The first fault always showed on the second
  instance; the second took 6 to 76; the third took 6 to 185, and one run in 20 missed it. So
  the default of 100 would have missed the third in about a third of our runs. Hypothesis then
  shrank it to two jobs one unit long, small enough to read.
- **What it doesn't show:** plain random instances of the same sizes usually reached the two rarer
  faults in *fewer* tries than Hypothesis did. Its gain here was the shrunken example, not the
  search. Raise `max_examples` for a nightly run.
- **What others do:** the authors of the Minion constraint solver compare two versions of the same
  problem, and most planted code changes showed in under 25 tests. Three wrong-answer bugs still
  reached releases, one in a constraint nobody had added to the tester (fact `psim-minion`). Such
  testing also found 71 confirmed bugs in two widely used logic solvers (fact `psim-smt`).
- **What it costs:** an independent checker, and seconds per test: each instance is a solve.
- **When to choose differently:** a stopped or heuristic planner gets bounds, not equality.

## Facts

Versions and findings, each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `psim-simpy` | SimPy's processes are generator functions; MIT | [SimPy](https://simpy.readthedocs.io/en/latest/) | "Processes in SimPy are defined by Python generator functions" and "SimPy is released under the MIT License." | 2026-12-26 | 2027-12-26 |
| `psim-simpy-tag` | SimPy 4.1.2 | `git ls-remote --tags https://gitlab.com/team-simpy/simpy` | `refs/tags/4.1.2` | 2026-12-26 | 2027-06-26 |
| `psim-ciw` | Ciw 3.2.7, for open queueing networks | [PyPI](https://pypi.org/pypi/ciw/json), [docs](https://ciw.readthedocs.io/en/latest/) | "3.2.7" and "Ciw is a discrete event simulation library for open queueing networks." | 2026-12-26 | 2027-06-26 |
| `psim-salabim` | salabim 26.0.9 | [PyPI](https://pypi.org/pypi/salabim/json) | "26.0.9" | 2026-12-26 | 2027-06-26 |
| `psim-salabim-yieldless` | Yieldless mode, the default, needs greenlet | [salabim manual](https://www.salabim.org/manual/Overview.html) | "has a dependency (greenlet)" | 2026-12-26 | 2027-06-26 |
| `psim-warmup` | Warm-up, cool-down and trials | [Ciw tutorial](https://ciw.readthedocs.io/en/latest/Tutorial/GettingStarted/part_4.html) | "Only collect results from the beginning of the observation period." and "Simulate the system many times with different random number streams (different seeds)." | 2026-12-26 | 2027-12-26 |
| `psim-spread` | Ten seeded runs of one bank | [Ciw tutorial](https://ciw.readthedocs.io/en/latest/Tutorial/GettingStarted/part_4.html) | "2.90274..., 4.93209..., 17.95093..." | 2026-12-26 | 2027-12-26 |
| `psim-hyp-default` | Hypothesis tries 100 test cases by default, and may miss uncommon bugs | [Hypothesis](https://hypothesis.readthedocs.io/en/latest/reference/api.html) | "The default max examples is 100." and "Hypothesis may miss uncommon bugs with default settings" | 2026-12-26 | 2027-06-26 |
| `psim-minion` | Metamorphic tests of a constraint solver, and what they missed | [Akgün and others, 2018 (PDF)](https://www-users.york.ac.uk/~pwn503/CP2018-Testing.pdf) | Checked by hand, 2026-12-26: “In many cases bugs are detected with less than 25 test instances.” and “There have been three wrong-answer bugs found in released versions of Minion” | 2026-12-26 | 2027-12-26 |
| `psim-smt` | Generated tests found 71 confirmed bugs in Z3 and CVC4 | [Yao and others, 2021 (PDF)](https://5hadowblad3.github.io/files/FSE21.pdf) | Checked by hand, 2026-12-26: “71 confirmed bugs in Z3 and CVC4” | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| SimPy, Ciw and salabim documentation | What each fits, warm-up and trials | MIT |
| Hypothesis documentation | Its default number of tests | MPL-2.0 |
| Akgün and others; Yao and others | Testing solvers with generated instances | All rights reserved; quoted briefly |
| Our own runs, 2026-12-26 | The queue, pairing and planted-fault figures | This repository's |
