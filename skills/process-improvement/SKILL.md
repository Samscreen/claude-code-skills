---
name: process-improvement
description: "Improving how work is done: lean, 5S, Six Sigma, kaizen, value stream maps, kanban, changeovers, control charts, Cpk, time studies, OEE, uptime and downtime. Read it before advising on any or writing a procedure for one, and for a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-30"
---

# Process improvement

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to see where work waits, fails or stops, choose a tool that fits, and measure whether it helped.
It covers what each program and acronym means, what it's good for, and what a procedure on it must
say. A single term's entry is in `manufacturing-terms`, in `manufacturing`; names that get mixed up
are set side by side here.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Start from the problem, not the program.** Name what hurts, such as late orders, scrap or a
   machine that's down, then pick the smallest tool that fits it.
2. **Go and look first.** Watch the work where it's done, and ask the people who do it.
3. **Find the one thing that limits output.** Faster anywhere else only makes a pile.
4. **Limit how much is started.** Work that waits is most of the lead time.
5. **Measure the same thing, the same way, before and after.** A number compares with its own past,
   not with another shop's.
6. **Study the job, not the person.** Tell people before you time or film them, and never use the
   numbers to punish. Pay, quotas and unions bring in the law.
7. **Safety isn't traded for speed.** Changeover, cleaning and clearing a jam are where people get
   hurt, so lockout comes first.
8. **Say what a claim rests on.** Many famous figures in this field have no study behind them.
9. **If your organization has its own skill with company data, read it too.** It may hold its
   procedure format, machines or targets.

## Writing a procedure

Each module has a table, "What a procedure on this needs". Take the row for the tool, then
`work-instructions` in `manufacturing` for how to write it, and the company's own format.

## What to know first

`improvement-programs` says which tool fits. `work-methods-and-layout` in `manufacturing` holds
takt, the bottleneck and layout, and `probability-and-statistics` in `data` the numbers behind the
charts.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`improvement-programs`](references/improvement-programs.md) | Lean, TPS, Six Sigma, theory of constraints, TPM, TQM, kaizen events, A3, hoshin, PDCA, daily meetings, ISO 9001, Shingo and Baldrige compared; the ideas under them, which fits a small shop, what the evidence says, who certifies whom, why programs die, what such a procedure needs |
| [`value-stream-mapping`](references/value-stream-mapping.md) | Value stream maps, process charts, swimlanes, SIPOC, spaghetti diagrams: which map to draw and how, value-added and the eight wastes, lead-time ladder, process cycle efficiency, percent complete and accurate, job shops and offices, and what a mapping procedure needs |
| [`workplace-and-flow-tools`](references/workplace-and-flow-tools.md) | 5S and its audit, visual controls, andon, standard work, mistake-proofing (poka-yoke), quick changeover (SMED), kanban, CONWIP, POLCA, supermarkets, cells, one-piece flow, leveling, operator care: what each solves, where it fails, how to size it, and what a procedure on it needs |
| [`six-sigma-and-variation`](references/six-sigma-and-variation.md) | DMAIC, 8D, five whys, Pareto, control charts, Cp and Cpk, gauge studies, the 1.5 sigma shift, rolled yield, the cost of poor quality, short runs, and what a company procedure on any of these must contain |
| [`time-study`](references/time-study.md) | How long work takes and finding out: a time study with a phone or a watch, how many cycles, rating and allowances, times by part size, cleaning job record times, predetermined times, writing a time study or standard-time procedure, and US law on piece rates and quotas |
| [`uptime-and-downtime`](references/uptime-and-downtime.md) | How much of the time a machine makes good parts and what stops it: OEE, TEEP, availability and utilization, downtime reason codes and log sheets, arc-on and spindle time, MTBF and MTTR in use, what an hour down costs, and writing a procedure for logging downtime or reporting OEE |
| [`time-and-uptime-terms`](references/time-and-uptime-terms.md) | Telling apart names for time and machine use: takt, cycle and lead time; OEE, OOE and TEEP; utilization, efficiency and availability; MTBF, MTTF and MTTR; kinds of downtime; arc-on and wrench time; normal, standard and ideal time; kinds of maintenance |
| [`lean-and-quality-acronyms`](references/lean-and-quality-acronyms.md) | Telling apart lean, Six Sigma and quality names: PDCA, DMAIC and 8D; kaizen and kaikaku; kanban, CONWIP, POLCA and drum-buffer-rope; waste words; Cp, Cpk, Pp, Ppk and Cmk; yield, DPMO and PPM; FMEA and root cause tools; KPIs, targets and goals |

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
