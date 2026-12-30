---
name: optimization-and-scheduling
description: "Schedulers, rosters and shift plans by solver or rule: OR-Tools CP-SAT, HiGHS, Timefold, Gurobi; constraints, fatigue, re-planning, overrides, slack, simulation, lead times. Read it before a program plans work, and before any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Optimization and scheduling

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

For plans a solver makes: production schedules, staff rosters, shift plans and lead-time quotes
(routing only in passing), written with OR-Tools CP-SAT, HiGHS, SCIP, Timefold, Gurobi, CPLEX, Pyomo
or PuLP. It covers choosing the solver, writing rules as constraints, checking what the solver
returns, and the people in the plan: fatigue, learning and utilization. Whether to change what
people do at all belongs to `human-factors`; checking results against independent references in
general to `testing`; language idioms to `coding`. Pinning and updating a solver follows the
standard's section 8, Dependencies.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one
that fits before answering.

1. **A solver's status is a claim, not proof.** Check every plan with plain code that never
   imports the solver, and replay an infeasibility core with presolve off.
2. **A run stopped at a limit reports what it found:** status, incumbent, bound, gap, wall time,
   workers, seed and version.
3. **Rules are data,** each marked hard or soft with its source, read by the model and the
   checker alike.
4. **People are not machines in the model:** fatigue limits with sources, durations that depend
   on who and how recently, and utilization kept below full.
5. **A lead time is backlog over measured throughput,** plus a variability allowance; backlog
   over nameplate capacity is only a floor.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`optimization-and-scheduling`](references/optimization-and-scheduling.md) | Building a solver's plan: choosing CP-SAT, HiGHS, SCIP, Timefold, Gurobi or CPLEX; hard and soft constraints, weights and strict priorities; CP-SAT settings; solver licenses in containers; fatigue, learning and utilization; lead-time quotes from backlog |
| [`plan-checking`](references/plan-checking.md) | Checking what a solver returns and testing a planner: an unconfirmed OPTIMAL or INFEASIBLE, an infeasibility core, a run stopped at its time limit, CP-SAT tests that repeat, and benchmark instances with published bounds |
| [`rosters-and-replanning`](references/rosters-and-replanning.md) | Rosters and plans people work to: fairness across people, objective weights and acceptance thresholds, skills and cross-training chains, people who aren't independent servers, re-planning from the published plan without churn, and official examples to start from |
| [`dispatching-rules`](references/dispatching-rules.md) | Choosing the next job at a machine by a rule (FCFS, SPT, EDD, critical ratio, ATC), when a rule beats a solver and when not, and using the two together |
| [`overrides-and-slack`](references/overrides-and-slack.md) | People changing the plan: whether to allow it, how to record it, score it and learn from it; how full to load a machine or a day, buffers, and the date to quote |
| [`simulation`](references/simulation.md) | Trying a planner or a policy on a simulated shop: SimPy, Ciw or salabim, job generators, warm-up, repeats, paired comparison, and Hypothesis tests proven by planted faults |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
