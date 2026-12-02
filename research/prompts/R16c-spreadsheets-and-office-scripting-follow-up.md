# RESEARCH RUN R16c: Spreadsheets and office scripting, what R16 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 2 December 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 2 December 2026.

This run informs these categories: google-sheets-and-apps-script, excel-modeling,
power-query-and-dax, office-scripts-and-add-ins.

## What this run is for

A follow-up to R16 (filed 24 November 2026). R16 said "not covered" for Power Query M, Office
Scripts, the Power Platform and workbook design, and didn't ask about Google Sheets at all. This
run covers spreadsheets people build and use by hand, in Google Sheets first and Excel second,
and the scripting around each. Don't repeat what R16 settled from primary sources: GROUPBY,
PIVOTBY and PERCENTOF's release, COPILOT's withdrawal on 14 September 2026, the unified
manifest's minimum clients, and DAX user-defined functions reaching general availability.

## Rules

1. **Primary sources first:** official documentation, specifications and standards bodies, and
   each project's own release notes, changelogs and security advisories. Use secondary sources
   (respected books, well-known engineering blogs, surveys) only where no primary source covers
   the point, and label them "secondary".
2. **Cite every fact:** the URL, the exact sentence you relied on in quotation marks, and a date
   (the source's own date, otherwise the date you read it).
3. **Never guess.** Write "not found" when you can't source something. Write "contested" when good
   sources disagree, and give each side with its source.
4. **Versions:** for every product, give
   - the current stable version and its release date;
   - its end-of-support date;
   - any release due within 6 months, with the expected date and its source.

   Flag anything that reaches end of support within 12 months.
5. **"What we believe" is my current understanding and may be wrong or out of date.** Confirm or
   correct every item, each with a source. The corrections are the most valuable part of this run.
6. **Licences:** for each source, name its licence and say what an Apache-2.0 repository may do
   with it: quote briefly, paraphrase, or adapt its code examples, and with what attribution.
7. **Depth over breadth.** Finish the Priority questions fully. If you run out of room, list the
   rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

```text
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R16c · FORM: research-result v1
Save as: R16c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.
```

Then these sections, in this order:

1. **Summary:** at most 15 bullets a professional must know today.
2. **Corrections:** every "What we believe" item that was wrong or out of date, with the right
   fact and its source.
3. **Facts table:** `| # | Fact | Value | Source URL | Exact quote | Date |`
4. **Findings:** one section per question below, numbered to match.
5. **Tools:** `| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |`
6. **Changing in the next 12 months:** deprecations, end-of-support dates, announced breaking
   changes.
7. **Common mistakes,** including those AI coding assistants make in this area, with sources.
8. **Sources and licences:** `| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |`
9. **Not found, contested, not covered.**

## What we believe (confirm or correct each)

- Apps Script's V8 runtime is the only one; the Rhino runtime was turned off in 2025.
- An Apps Script execution stops after 6 minutes; simple triggers after 30 seconds.
- Google Sheets has `LET`, `LAMBDA`, named functions, `XLOOKUP` and `QUERY`, and since 2025 Gemini
  can write formulas in a cell with `=AI()`.
- A Google Sheet holds at most 10 million cells.
- Excel's `TRIMRANGE` and trim references are in every Microsoft 365 channel.
- Office Scripts run in Excel on the web and on Windows, and Power Automate can run them on a
  schedule; they can't call external services without `fetch`, which a flow can't use.
- Power Query folds a query back to SQL sources only until a step that can't fold.

## Questions

### Priority

1. **Google Sheets for workbooks people use:** From Google's own documentation: the current
   limits (cells, columns, formula length, `IMPORTRANGE` and `QUERY` limits), named ranges and
   named functions, `LET`, `LAMBDA` and its helper functions, `XLOOKUP`, data validation,
   protected ranges and sheets, version history, connected sheets, tables, and Gemini in Sheets
   (`=AI()` or its current name, what data it sends, and which editions have it). Measured or
   documented performance problems, such as volatile functions and whole-column references.
2. **Apps Script:** Current runtime, quotas and execution limits per account type, triggers
   (simple and installable) and their limits, the advanced services, `UrlFetchApp` and
   authorization scopes, how an administrator controls which scripts can run, libraries and
   their versioning, `clasp` (current version) for source control, and testing. Security
   advisories and published incidents of malicious Apps Script since 2024.
3. **Designing a workbook people use, either product:** Published guidance with evidence on
   keeping inputs, calculations and outputs apart, check cells, avoiding hard-coded numbers in
   formulas, documenting assumptions, and accessibility of spreadsheets (sheet names, headers,
   color alone). Measured error rates in real spreadsheets (for example Panko's work, the
   European Spreadsheet Risks Interest Group) with dates, and what reduces them.
4. **Excel where it's still used:** `LET`, `LAMBDA`, `XLOOKUP`, dynamic arrays and spilled
   ranges, `TRIMRANGE`, the regular-expression functions, and Python in Excel: current status,
   limits and data handling, from Microsoft's own pages.

### Standard

5. **Power Query and DAX:** Power Query M from Microsoft's documentation: query folding and how
   to see where it stops, privacy levels, refresh in Excel and the Power BI service, parameters.
   DAX: measures against calculated columns, `CALCULATE` and filter context, time intelligence
   and the date table it needs, and calculation groups. Current Power BI Desktop version.
6. **Office Scripts and add-ins:** Office Scripts' platforms, limits, Power Automate
   integration and what an administrator controls. Office JavaScript add-ins: requirement sets,
   custom functions, the unified manifest's state, and deployment through the Microsoft 365
   admin center.
7. **Moving between the two:** What breaks moving a workbook between Excel and Google Sheets
   (functions with no equivalent, macros and Apps Script, pivot tables, data validation,
   protected ranges), from each vendor's own pages.