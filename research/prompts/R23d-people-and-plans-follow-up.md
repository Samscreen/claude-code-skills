# RESEARCH RUN R23d: People and plans, what R23c and R28c didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and planners will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: human-factors, studying-work, cognitive-task-analysis, optimization-and-scheduling, rosters-and-replanning, plan-checking. They already hold the Critical Decision Method and ACTA, watching and interviewing people at work, defaults and status quo bias in Western samples, OR-Tools, HiGHS, Timefold and Gurobi, frozen horizons and re-planning costs, fairness in rosters, and published benchmark instances, so leave those out. The programs in mind schedule a small job shop, one day at a time, and people on the floor build from the result.

## Rules

1. Primary sources first: the papers themselves or their abstract pages, NIST, ISO and the EU's official texts, and each solver's and library's own documentation. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R23d · FORM: research-result v1
Save as: R23d-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- NIST AI 600-1 says nothing about a user's leading question steering a model's answer.
- Published studies show large language models change factual answers when a user states an opinion first.
- Simple dispatching rules (EDD, SPT, critical ratio, ATC) stay close to optimal on dynamic shops where a solver's plan goes stale quickly.
- A plan loaded to 100% of capacity makes queues grow without limit, by Kingman's formula, and shops that plan below it deliver more on time.
- Hypothesis has been used to test optimization models by generating instances and checking invariants.
- salabim and Ciw are maintained Python discrete-event simulation libraries.
- Many shops override the schedule their software gives them, and few studies count how often or whether the override was better.

## Questions

### Priority

1. Dispatching rules against solvers: published comparisons on dynamic job shops and rolling horizons, when a rule matches or beats a model solved again, how much a look-ahead gains, and each rule's definition from a primary source.
2. People who override the plan: studies of planners and operators changing a computed schedule or forecast, how often, when it helped, and what made them trust or ignore it. Give samples and effects.
3. Slack and variability: how much capacity to leave unplanned, setup and run times that vary, and quoting due dates, from primary sources (Kingman, Hopp and Spearman, Keskinocak and Tayur), with worked numbers.
4. Testing a planner: property-based and metamorphic testing of optimization models and schedulers in published practice, the invariants they check, and faults they found.
5. An AI that agrees with you: measured effects of a user's framing on a model's factual answers, by model and date, and each mitigation that was measured. Then what NIST AI 600-1, ISO/IEC 42001 and the EU AI Act's guidance say, quoted.

### Standard

6. What shortens the dip after a new system: field studies of training, phased rollout, parallel running and super-users, with the depth and length of the drop.
7. A documented failure from a plan that treated people as machines, on a shop floor or in a warehouse, in the authors' words.
8. Simulation beyond SimPy: salabim, Ciw and others, with versions, licenses and upkeep, and published use to test a schedule against variability.
9. Commercial solvers in CI: Gurobi's and CPLEX's terms and mechanisms for containers and CI runners.
10. ISO 6385's and ISO 10075-3's current status, from iso.org.
