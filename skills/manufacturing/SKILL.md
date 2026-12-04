---
name: manufacturing
description: "Metal fabrication and manufacturing: standard terms for drawings, GD&T, welding, cutting, forming, materials, coatings, hardware, quality, safety, screening media and ERP, with metric and foreign equivalents. Read it before using or translating one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-04"
  status: "draft"
---

# Manufacturing

**This page is an index. Before you answer, use the Read tool on the module file below that fits the request** (`references/<module>.md`, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Load this for the engineering side of making metal parts: what a shop, a drawing, a weld
procedure, a mill certificate, a nesting program or an ERP screen calls a thing, what that
means, and what it's called in a metric or foreign file. It starts with one module, the
glossary, and grows a module per field as the work needs one. `business-apps` takes the code
that automates SOLIDWORKS, Excel and Epicor; `data` takes the databases behind them. A company's
own words for these terms belong in its own repository, as a map onto this glossary's IDs.

## What applies to every module

- **Name things by the standard term,** and say which standard: an ASME, AWS or ASTM word and
  its ISO or EN counterpart often name different quantities.
- **Look a term up rather than recall it,** by the way `manufacturing-terms` gives: a
  remembered definition misses the trap the glossary records.
- **Keep units with every number,** and an inch value and its metric source side by side when a
  file came in metric.
- **Write definitions in your own words:** the standards' own definitions are copyrighted;
  cite the standard and link a free source.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`manufacturing-terms`](references/manufacturing-terms.md) | What a fabrication term means, its standard and international names, its translations and traps; looking one up; adding terms; mapping a company's words onto the glossary |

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
