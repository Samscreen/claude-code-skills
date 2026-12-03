---
name: data
description: "SQL and databases: schemas, migrations, indexes, window functions, transactions and retries, row-level security; SQL Server first, then PostgreSQL. Read it before designing or changing a database or its SQL, and before any question about one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-03"
---

# Data

**This page is an index. Before you answer, use the Read tool on the module file below that fits the request** (`references/<module>.md`, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Relational databases and the SQL that runs on them: designing tables and keys, migrations,
SQL style and linting, indexes, window functions, transactions and retries, tenant filters, and
connecting safely. SQL Server's T-SQL comes first and PostgreSQL second, with SQLite and DuckDB
where they differ. Injection in each language belongs to `coding`'s security modules, secrets in
connection strings to `security`, and Epicor Kinetic's BAQs and company filters to
`business-apps`' `epicor-kinetic`. Data formats, validation libraries and ORMs are not covered
yet.

## What applies to every module

These summarize the module; it holds the cases, the facts and the reasons, so read it before
answering.

1. **Every value is a parameter,** never text built into the SQL.
2. **Schema changes are reviewed migrations,** run at deploy time by a login of their own.
3. **Ask for the engine, its version and the database's compatibility level** before advising
   on syntax.
4. **Take every version and support date from the module's Facts or its source,** never from
   memory.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`sql-craftsman`](references/sql-craftsman.md) | Designing tables, keys and constraints; writing or reviewing T-SQL or PostgreSQL; parameterized queries in each language; migrations and their tools; SQLFluff; indexes; window frames; compatibility levels; isolation and retries; row-level security; driver encryption |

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
