# RESEARCH RUN R52: A reporting copy of a business system's data

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on keeping a second copy of an ERP's data for reports, dashboards and small in-house tools. The skills already hold SQL Server design and indexing, SQL retries and transactions, Epicor Kinetic's BAQs and REST calls, Power Query and DAX, chart design, wall displays, and running a small web tool on Windows, so leave those out. The reader is a manufacturer of 20 to 200 people whose ERP runs in the vendor's public cloud, reached only by saved queries over REST, with one developer, SQL Server or SQLite on hand, and no data team. Use Epicor Kinetic as the worked example, and keep the method true for any cloud ERP.

## Rules

1. Primary sources first: Microsoft's documentation for SQL Server, Power BI, Fabric and Azure, Epicor's documentation and release notes, the documentation and source code of each open source tool, SQLite's and PostgreSQL's documentation, Kimball Group's own articles on dimensional design, and vendors' own price and contract pages. Epicor's user forum counts only for what a user reports seeing: label it "forum". Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R52 · FORM: research-result v1
Save as: R52-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about copying ERP data, incremental loads and data freshness, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A cloud ERP's data comes out only by its saved queries and REST calls, by a scheduled export, or by a read-only copy the vendor sells. Direct SQL access to the live database isn't offered to Epicor's public cloud customers.
- Epicor sells a read-only copy of a public cloud customer's database, and its price isn't published.
- Each Epicor REST session holds a user license while it runs, so a copy job should run one call at a time.
- Loading only rows changed since the last run misses deleted rows, and needs a full reload or a comparison of keys now and then.
- Epicor's `SysRevID` or `ChangeDate` fields can mark changed rows, but neither covers every table.
- A nightly full reload into a new table, swapped in when it's complete and checked, beats an incremental load until the data is too large to reload overnight.
- Every number shown from a copy must carry the time the data was read, not the time the page was drawn.
- SQLite or SQL Server Express is enough for this at a small manufacturer, and a warehouse product or Microsoft Fabric isn't.
- Power BI Pro is $14 a user each month in the US, and a free user can't open a shared report without paid capacity behind it.

## Questions

### Priority

1. Getting the data out: each supported way to copy data from a public cloud ERP, with limits, licenses held, prices and what the vendor forbids. For Epicor Kinetic: BAQs over REST v2 with paging, scheduled BAQ exports, Epicor's own data products, the read-only copy, Change Data Capture, and the Automation and Integration products. Say which need a sales call to price.
2. Loading it without lying: full reload and swap, incremental by a changed marker, and comparing keys. How each handles deleted rows, late changes to closed records, rows that move between pages during a read, and a half-finished run. Give the checks that must pass before new data replaces old, such as row counts, totals against the ERP's own report, and column checks.
3. Shaping it for reports: keeping raw rows, a cleaned layer and report tables; facts and dimensions at a small scale; history, so last month's backlog can be asked for later; and which measures must be defined once, such as on time delivery, backlog and job cost, with published definitions where they exist.
4. Age and trust: how old is too old for which decision, how to show it, what to do when a load fails, alerts one person will act on, and reconciling the copy to the ERP on a schedule.
5. Where to keep it and what it costs a company this size: SQLite, DuckDB, SQL Server Express and Standard, PostgreSQL, Azure SQL, and Fabric. Give limits, current prices, backup, and the point at which each is outgrown.

### Standard

6. Who may read what: accounts that can only read, row-level security in SQL Server and Power BI, and keeping pay, margins and personal data out of the copy.
7. The vendor's own dashboards and analytics for Epicor Kinetic (Data Discovery, Epicor Grow and Prism) against Power BI and a small in-house page: what each reads, how fresh it is, who can see it, and price.
8. Small tools that move the data: a scheduled script, dlt, Airbyte, Meltano, Azure Data Factory and SQL Server Integration Services, with what one developer has to keep running for each.
9. Leaving the vendor: what data comes out at the end of a cloud ERP contract, in what form, at what cost, and what a copy kept all along does for that day.
10. Letting an AI assistant ask questions of the copy: read-only access, defined measures, checking its SQL, and published accuracy figures on real business schemas, not on toy ones.
