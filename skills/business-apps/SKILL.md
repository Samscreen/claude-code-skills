---
name: business-apps
description: "Word, Excel, PDF, Google Sheets, Power Automate, Epicor Kinetic, SOLIDWORKS: templates, formulas, Apps Script, BPMs, BAQs, REST, revisions, methods, DMT loads, travelers, job costs, macros, DXF. Read it before such work or a question on it."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Business apps

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Code that produces, fills or extends what a business runs on: Word documents from templates, Excel
workbooks written and read from code or built by hand, Power Query and the data model behind Power
BI and Excel, Office Scripts and Excel add-ins, Google Sheets workbooks and the Apps Script behind
them, Epicor Kinetic directives, Functions, BAQs, REST API, engineering records, bulk loads, reports
and job costs, and SOLIDWORKS macros, add-ins and exports. The language the code is written in is
`coding`, VBA included; colors and fonts are `visual-design`; a company's own templates,
configuration and approval rules live in that company's own skills, which use these for the
mechanics.

## What applies to every module

These summarize the modules; each module holds the code, the checks and the reasons, so read
the one that fits before answering.

1. **Start from the organization's template,** and read it from the file before writing code.
2. **Check the output by opening it,** in the application people will use, before calling it done.
3. **Never invent a signature, an approval, a revision number or a date.** Leave the cell empty
   and say so.
4. **Pin each document library to an exact version,** and run the checks again on each upgrade.
5. **No company detail in shared code or skills:** names, servers and templates stay in the
   company's own repositories.
6. **Say when an example hasn't run on a named release.** Office, Google Workspace, Epicor and
   SOLIDWORKS can't run in CI, so each module says which of its examples are unproven, and
   whoever runs one records the release and the date in the module.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`word-documents`](references/word-documents.md) | Filling a Word template from code: opening a `.dotx`, replacing prompts split across runs, `DATE` and `FILENAME` fields, a table of contents or fields right in Word but stale in a PDF or preview, restarting numbered and lettered lists, change records, and checking the result |
| [`excel-master`](references/excel-master.md) | Writing or reading `.xlsx` from code: openpyxl or XlsxWriter, `#NAME?` and `_xlfn.` prefixes, formulas that don't spill, totals that read as 0 or None, formula injection, list validation, tables and names, dates and time zones, large files, and checking the output |
| [`excel-modeling`](references/excel-modeling.md) | Excel workbooks people use and keep by hand: inputs, calculations and outputs apart, named inputs, check cells and review, accessibility, `LET`, `LAMBDA`, `XLOOKUP`, `GROUPBY`, spills, `TRIMRANGE` and trim references, regex functions, whole-column references, circular references, sheet protection, Python in Excel's limits, and moving to and from Google Sheets |
| [`office-themes-and-charts`](references/office-themes-and-charts.md) | Theme colors and fonts in `.xlsx`, `.pptx` and `.docx` from code: replacing the theme or using a `.thmx`, charts from XlsxWriter, openpyxl and python-pptx that follow it, chart alt text, hex that ignores the theme, and Office's dark mode |
| [`pdf-from-code`](references/pdf-from-code.md) | Making accessible PDFs from code: tagged PDF and PDF/UA from Playwright or Chrome, LibreOffice, Word, WeasyPrint and Typst, untagged ReportLab and matplotlib files, tags lost in a merge, and checking with veraPDF in CI |
| [`solidworks-automation`](references/solidworks-automation.md) | The SOLIDWORKS API from a VBA macro, a C# add-in or a stand-alone program: opening documents and checking load errors, custom properties, configurations, drawing views, sheet-metal flat patterns to DXF, STEP and PDF export, batch runs over a folder, and releasing COM objects |
| [`epicor-kinetic`](references/epicor-kinetic.md) | Epicor Kinetic and ERP 10.2.x on the server: BPM method, data and updatable BAQ directives, what an in-transaction directive may do, C# in directives and Epicor Functions, BAQs, REST API v2 and API keys, and code that breaks when upgrading to Kinetic |
| [`epicor-engineering-data`](references/epicor-engineering-data.md) | Epicor parts, revisions, methods, alternates, ECO groups, drawing numbers, attachments, job snapshots, and CAD or nesting write-back |
| [`epicor-data-and-reports`](references/epicor-data-and-reports.md) | Epicor Kinetic data and paper: bulk loads and corrections with DMT, travelers and report styles, printing and barcodes, quoted against actual job cost, testing the monthly cloud update, and where attachments live |
| [`google-sheets-and-apps-script`](references/google-sheets-and-apps-script.md) | Google Sheets workbooks people use and Apps Script: the 20 million cell limit, whole-column slowness, named functions, `LET`, `LAMBDA`, `XLOOKUP` and `QUERY`, protected ranges, `IMPORTRANGE`, `=AI()`, triggers, quotas and the 6-minute limit, scopes, V8 and Rhino, `clasp`, the admin switch, and moving between Sheets and Excel |
| [`power-query-and-dax`](references/power-query-and-dax.md) | Power Query M and the data model in Power BI and Excel: query folding and why a step stops it, `Value.NativeQuery`, privacy levels and `Formula.Firewall` errors, scheduled and incremental refresh and gateways, measures against calculated columns, `CALCULATE`, `DIVIDE`, date tables and time intelligence |
| [`office-scripts-and-add-ins`](references/office-scripts-and-add-ins.md) | Office Scripts and Office JavaScript add-ins for Excel: choosing them over VBA or Python in Excel, scripts in Power Automate flows, `fetch` and keys, scheduling, the Cloud Policy settings, `context.sync()`, requirement sets and ExcelApi 1.21, custom functions and `#BUSY!`, the unified and XML manifests, and Integrated apps deployment |
| [`microsoft-365-automation`](references/microsoft-365-automation.md) | Power Automate, Microsoft Graph, SharePoint and Outlook automation: a flow or code, limiting an app to one mailbox or site, credentials, 429s, what ends when (EWS, SMTP passwords, SharePoint add-ins), a flow whose owner leaves, and noticing when one stops |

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
