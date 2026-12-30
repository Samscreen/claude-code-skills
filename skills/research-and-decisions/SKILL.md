---
name: research-and-decisions
description: "Checking a report, study, vendor claim or AI answer at its source; sources that disagree; experiments and trials; starting on a new subject; choosing between options. Read it before research, a test or a decision, or a question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Research and decisions

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Load this for finding out what's true and deciding what to do about it, on any subject: planning
research, judging a source, checking a report an AI or a person wrote, starting on a field nobody
in the room knows, and choosing between options. A search tool or a research mode gathers; this
says what to check and when to stop. Code and tests belong to `coding` and `testing`, a decision
about software structure to `architecture`, and finding out what people do at work to
`human-factors`.

## What applies to every module

1. **Start from the decision,** and stop when more reading wouldn't change it.
2. **A claim counts once its source has been opened** and says what it's cited for.
3. **Say what was checked, what wasn't, and what you concluded yourself,** each marked.
4. **Spend care where a mistake can't be undone,** and move fast where it can.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`checking-and-deciding`](references/checking-and-deciding.md) | Framing research by its decision, who is placed to know, checking quotes and AI reports, vendor claims, conflicting sources, weak studies, when to stop, reversible choices, premortems, a first week on a new subject |
| [`designing-experiments`](references/designing-experiments.md) | Finding out whether something is true by trying it, in a shop, a lab, an office or software: what to change and hold, how many runs and in what order, several factors at once, checking the gauge first, writing a test procedure, records, accepting a machine, A/B tests, and what a test can prove |
| [`engineering-economics`](references/engineering-economics.md) | Whether spending pays: present and annual worth, rate of return, payback, real and nominal rates, US equipment write-offs for 2026 and 2027, sunk and overhead costs, break-even, make or buy, repair or replace, lease or buy, the cost of downtime, and what a test is worth |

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
