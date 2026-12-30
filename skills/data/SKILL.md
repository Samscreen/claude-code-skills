---
name: data
description: "SQL and databases: schemas, migrations, indexes, transactions, SQL Server first; messy Excel, CSV and PDF files; statistics and probability; reporting copies; document search. Read it before any of these, and for any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-30"
---

# Data

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Relational databases and the SQL that runs on them, files other people made, probability and
statistics, a reporting copy of a cloud ERP's data, and searching documents. SQL Server's T-SQL
comes first and PostgreSQL second, with SQLite and DuckDB where they differ. Injection in each
language belongs to `coding`'s security modules, secrets in connection strings to `security`, and
Epicor Kinetic's BAQs and company filters to `business-apps`' `epicor-kinetic`. ORMs get a few lines
in `coding`'s `python-web-apps`, and no module of their own yet.

## What applies to every module

These summarize the modules, which hold the cases, the facts and the reasons, so read the one that
fits before answering. The first three are about databases.

1. **Every value is a parameter,** never text built into the SQL.
2. **Schema changes are reviewed migrations,** run at deploy time by a login of their own.
3. **Ask for the engine, its version and the database's compatibility level** before advising
   on syntax.
4. **Take every version and support date from the module's Facts or its source,** never from
   memory.
5. **An answer from a document shows where it came from:** the document, its revision and the page.
6. **A wrong row is held and reported,** never dropped, fixed or guessed at.
7. **A percentage comes with its count:** 2 of 50, not only 4%.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`sql-craftsman`](references/sql-craftsman.md) | Designing tables, keys and constraints; writing or reviewing T-SQL or PostgreSQL; parameterized queries in each language; migrations and their tools; SQLFluff; indexes; window frames; compatibility levels; isolation and retries; row-level security; driver encryption |
| [`data-intake`](references/data-intake.md) | Taking in files other people made: CSV and Excel files checked against a contract, bad rows held with a reason, loading twice safely and undoing, dates, money, leading zeros and encodings, numbers from PDFs and AI models, web pages and robots.txt, matching names and part numbers |
| [`document-search`](references/document-search.md) | Searching a company's own documents and answering from them with sources: full-text search with SQLite's FTS5, part numbers, old revisions, PDF text and tables, embeddings and rerankers, checking citations, permissions, test questions |
| [`small-data-statistics`](references/small-data-statistics.md) | Telling a real change from luck with 10 to 1,000 records: ranges, zero failures, XmR charts and run rules, rare faults, when to stop looking, defining a measure, and defaults in Excel, SciPy and statsmodels that mislead |
| [`reporting-copy`](references/reporting-copy.md) | A second copy of a cloud ERP's data for reports, dashboards and small tools, with Epicor Kinetic as the example: ways out, licenses, paging, deletes, a bad load that never replaces a good one, the data's age, daily snapshots, where to keep it, and who may read costs and pay |
| [`probability-and-statistics`](references/probability-and-statistics.md) | Statistics past a first course: what an interval means, readings that depend on each other, a few machines measured many times, regression and cause, lives with units still running, Weibull and B10, heavy tails, many tests at once, missing values, simulation error, and SciPy or statsmodels defaults that mislead |
| [`first-statistics-course`](references/first-statistics-course.md) | Statistics from the start: averages and spread, who to sample, chance, binomial, Poisson, normal, confidence ranges, and which test fits: t, chi-square, ANOVA. Did a change help, how many to check, two machines that differ, a supplier's claim, an odd reading |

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
