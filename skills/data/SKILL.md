---
name: data
description: "SQL and databases: schemas, migrations, indexes, transactions, row-level security, SQL Server first; a reporting copy of an ERP's data; searching a company's documents. Read it before changing or building any of these, and for a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-26"
---

# Data

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Relational databases and the SQL that runs on them, a reporting copy of a cloud ERP's data, and
searching documents: designing tables and keys, migrations,
SQL style and linting, indexes, window functions, transactions and retries, tenant filters, and
connecting safely. SQL Server's T-SQL comes first and PostgreSQL second, with SQLite and DuckDB
where they differ. Injection in each language belongs to `coding`'s security modules, secrets in
connection strings to `security`, and Epicor Kinetic's BAQs and company filters to
`business-apps`' `epicor-kinetic`. Data formats, validation libraries and ORMs are not covered
yet.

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

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`sql-craftsman`](references/sql-craftsman.md) | Designing tables, keys and constraints; writing or reviewing T-SQL or PostgreSQL; parameterized queries in each language; migrations and their tools; SQLFluff; indexes; window frames; compatibility levels; isolation and retries; row-level security; driver encryption |
| [`document-search`](references/document-search.md) | Searching a company's own documents and answering from them with sources: full-text search with SQLite's FTS5, part numbers, old revisions, PDF text and tables, embeddings and rerankers, checking citations, permissions, test questions |
| [`reporting-copy`](references/reporting-copy.md) | A second copy of a cloud ERP's data for reports, dashboards and small tools, with Epicor Kinetic as the example: ways out, licenses, paging, deletes, a bad load that never replaces a good one, the data's age, daily snapshots, where to keep it, and who may read costs and pay |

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
