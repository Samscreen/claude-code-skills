# RESEARCH RUN R74: Taking in data from people's files, PDFs and web pages without letting errors through

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `data-intake`, on reading spreadsheets, CSV files, PDFs and web pages into a program or a database. The skills already hold SQL design, a reporting copy of an ERP, searching documents with their text, checking input in web forms, calling HTTP APIs, and Epicor's own load tool. Reading files people made, and matching their rows to records, isn't covered.

The readers are one person who builds and looks after software for a small company, usually with an AI coding agent, where data arrives as workbooks from customers, CSV exports, supplier PDFs and pages with no API. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Python's `csv`, pandas', Polars', DuckDB's, openpyxl's and python-calamine's documentation, Microsoft's pages on Excel formats and limits, RFC 4180 and RFC 9309, pdfplumber's, pypdf's, PyMuPDF's, Camelot's, Docling's and Tesseract's documentation and licenses, Pandera's and Great Expectations' documentation, court decisions and official texts on scraping, and peer-reviewed or preprint benchmarks of table extraction and record matching. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eight runs, of 218 checked claims 30 were wrong in whole or part and 28 more couldn't be used, mostly versions, dates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R74 · FORM: research-result v1
Save as: R74-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about pandas defaults, Excel dates, encodings, PDF libraries' licenses, scraping law and asking a model to read tables, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Excel turns part numbers into dates and drops leading zeros when a CSV is opened by double-click.
- pandas guesses types and turns "NA" and empty cells into missing values, so read everything as text first.
- A row that fails should be set aside and reported, never dropped or guessed.
- Loading the same file twice must change nothing.
- Tables in a PDF made by software can be read reliably by rules, and scanned ones can't without a person checking.
- Vision models read tables well and invent a value now and then, with no sign of which.
- PyMuPDF is AGPL or paid, and pdfplumber and pypdf are free for work use.
- Public pages may often be read by a program, but a site's terms, personal data and copyright can still forbid the use.

## Questions

1. Spreadsheets and CSV: encodings, separators, dates, numbers with units, leading zeros, merged cells, hidden rows, formulas without saved values, very large files, and files still open in Excel; safe reading in pandas, Polars, DuckDB and openpyxl; and how to give a file back that Excel won't damage.
2. Checking and loading: a written contract for each file, checks by row and by whole file (counts, totals, changes from last time), quarantine with a message its sender can act on, loading twice safely, keeping the original, undoing a bad load, and a small, complete, tested example with SQLite or SQL Server.
3. PDFs, scans and models: libraries compared by license, accuracy on tables with published benchmarks, and both systems; OCR; hosted and local vision models with measured error rates; checks that catch an invented number, such as sums and known part lists; and what company documents may be sent where.
4. Web pages and matching: when there's an API or export instead, robots.txt, terms and the law in the US and EU as it stands, polite rates, pages that change, and browser automation as a last resort; then matching names, addresses and part numbers to existing records, with thresholds, a person's review, and tools compared.
