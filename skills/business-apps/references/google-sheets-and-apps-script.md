# Google Sheets and Apps Script

Read this for Google Sheets workbooks people use and the Apps Script behind them: limits,
named functions, `LET`, `LAMBDA`, `XLOOKUP`, `QUERY`, protection, Gemini's `AI()`, triggers,
quotas, scopes, the admin switch, `clasp`, and moving between Sheets and Excel.

`.xlsx` from code is `excel-master`'s; VBA and JavaScript are `coding`'s `vba-coding` and
`javascript-coding`; charts are `visual-design`'s. Excel layout is the planned `excel-modeling`,
Office Scripts the planned `office-scripts-and-add-ins`. The Sheets API isn't covered.

The script has run only under Node.js with stand-ins; whoever runs it in Apps Script records the
date here.

## Rules

1. **Quote today's limits:** 20 million cells or 100 MB a spreadsheet, and an Excel cell over
   50,000 characters is removed on conversion (fact `gs-cell-limit`). Past that, use Excel or a
   database.
2. **Keep inputs, calculations and outputs on separate sheets,** name input ranges, and give
   each sheet a check cell that reads `OK` or says what's wrong.
3. **Use closed ranges, not whole columns.** Sheets reads every row of `A:A` (fact
   `gs-open-ranges`), unlike Excel's `SUM` (fact `gs-excel-whole-column`). Point every `TODAY()`
   or `NOW()` at one cell.
4. **Reach for a named function, `LET` or `LAMBDA` before a custom function,** as Google advises
   (fact `gs-named-before-custom`). `LAMBDA` runs only when called: `LAMBDA(x, x*2)(A1)`, or
   inside `MAP` or `BYROW`.
5. **Give `XLOOKUP` its `missing_value` and `match_mode` every time.** Google's page says no
   match returns the closest one, and also `#N/A` (fact `gs-xlookup`); its syntax section, exact
   match and `#N/A`, is the one to rely on.
6. **Keep one type per column that `QUERY` reads.** The majority type wins and the rest become
   empty (fact `gs-query-types`), so a number stored as text drops out of sums and filters.
7. **Treat `IMPORTRANGE` as a slow, shared dependency:** 10 MB per request, and each grant
   counts toward the source's 600-user sharing limit (fact `gs-importrange`). Aggregate in the
   source and import the result.
8. **Never treat protection or a hidden sheet as security** (fact `gs-protection`). Share less,
   or split the file.
9. **Use `AI()` for text, never for formulas or numbers a total depends on.** It writes text,
   runs when someone clicks Generate, never refreshes by itself, can't be nested, and does 350
   cells a run (fact `gs-ai-function`). Review its output and paste it as values.
10. **Write Apps Script for V8.** Never set `DEPRECATED_ES5` or write `for each`: Google's pages
    disagree on whether Rhino still runs (fact `gas-rhino`), and strict data regions refuse it
    (fact `gas-core-service`).
11. **Design for the limits:** 6 minutes an execution and 30 seconds a custom function, on every
    account; daily quotas differ (fact `gas-limits`). Read and write in batches (fact
    `gas-batch`), save progress in `PropertiesService`, and carry on in the next run.
12. **Pick the trigger by what it must do.** A simple `onEdit` can't use authorized services, and
    a script's writes don't fire it (fact `gas-simple-triggers`); an installable one runs as its
    creator (fact `gas-installable`). Lock anything two runs could do at once.
13. **Declare the narrowest `oauthScopes` in `appsscript.json`,** and call
    `ScriptApp.requireScopes` where a trigger needs one: a user may grant only some (fact
    `gas-scopes`). Keep keys in script properties, never in code.
14. **Use `clasp` 3.x with Node.js 20 or later, and bundle TypeScript yourself:** `clasp` no
    longer transpiles it (fact `gas-clasp`). Keep the project in git.
15. **Know what the admin switch stops:** scripts, triggers, custom functions and recorded
    macros, not Marketplace add-ons (fact `gas-admin-switch`).

### A batch that locks and resumes

A time-driven trigger runs it every ten minutes; each run carries on from the saved row.

```javascript
const BATCH = 500;
const BUDGET_MS = 4 * 60 * 1000; // under the 6-minute limit

function stampStatus() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(30 * 1000)) return; // another run holds it
  try {
    const props = PropertiesService.getScriptProperties();
    const sheet = SpreadsheetApp.getActive().getSheetByName("Orders");
    const last = sheet.getLastRow();
    const began = Date.now();
    let row = Number(props.getProperty("nextRow") || 2);
    while (row <= last && Date.now() - began < BUDGET_MS) {
      const count = Math.min(BATCH, last - row + 1);
      const owed = sheet.getRange(row, 3, count, 1).getValues(); // one read
      const status = owed.map(([amount]) => [amount > 0 ? "Open" : "Closed"]);
      sheet.getRange(row, 4, count, 1).setValues(status); // one write, column D only
      row += count;
    }
    if (row <= last) props.setProperty("nextRow", String(row));
    else props.deleteProperty("nextRow");
  } finally {
    lock.releaseLock();
  }
}
```

### Moving between Sheets and Excel

| Direction | What happens | What to do |
|---|---|---|
| Sheets to Excel | Excel fixes some Sheets functions, and lists others (fact `gs-to-excel`) | Rebuild `QUERY` with `FILTER`, `GOOGLEFINANCE` with the Stocks data type, `IMPORTRANGE` with a workbook link |
| Excel to Sheets | VBA doesn't run; the Macro Converter needs Enterprise Plus or Education Plus (fact `gas-macro-converter`) | Rewrite macros in Apps Script; convert the file before protecting ranges (fact `gs-protection`) |

## Mistakes

- **Quoting 10 million cells** from an old page or answer.
- **`=IF(A2="", "", AI("..."))`.** `AI()` can't be nested, and doesn't follow its inputs.
- **Writing back the whole range a script read.** `setValues()` turns its formulas into values;
  write only the output column.
- **An `onEdit` that sends mail or opens another file,** or expects `setValue()` to fire it.
- **`clasp push` of `.ts` files,** expecting them compiled.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Secrets | A key or password in code or a cell | `BLOCKER` | Script properties; rotate the key |
| Protection as security | Sensitive data behind a protected range or hidden sheet | `BLOCKER` | Share less, or split the file |
| Scopes | No `oauthScopes`, or wider than the code needs | `GAP` | Declare the narrowest set |
| Runtime | `runtimeVersion` other than `V8`, or `for each` in code | `GAP` | Migrate to V8 |
| Batching | `getValue()` or `setValue()` inside a loop over rows | `GAP` | One `getValues()`, one `setValues()` |
| Long jobs | A job near 6 minutes with no saved progress | `GAP` | Save progress; resume next run |
| `AI()` in a chain | A total or lookup depending on `AI()` output | `GAP` | Paste reviewed values |
| Checks | A sheet people edit with no check cell, or `A:A` ranges | `DRIFT` | Add one; close the ranges |

## Why

### Closed ranges and named functions

- **The advice:** closed ranges, one volatile cell, and formulas before custom functions.
- **The reason:** open ranges and volatile references slow a sheet (fact `gs-open-ranges`); a
  custom function has 30 seconds a call (fact `gas-limits`).
- **What others do, and why:** Excel's `SUM` stops at the last used row (fact
  `gs-excel-whole-column`), so advice for one doesn't carry to the other.
- **What it costs:** a range to widen as data grows.
- **When to choose differently:** logic that needs a service no formula has.

### Batches, locks and checkpoints

- **The advice:** read once, write once, lock shared work, and save progress.
- **The reason:** alternating reads and writes is slow (fact `gas-batch`), and a run stops at 6
  minutes wherever it is (fact `gas-limits`).
- **What others do, and why:** some move the work to a server job, with no 6-minute cut-off.
- **What it costs:** state to keep and clear.
- **When to choose differently:** a job that always finishes in a minute.

### Check cells, and people checking

- **The advice:** check cells on every sheet people edit, and a second person reviewing changes.
- **The reason:** Panko's audits found important errors in 91% of 55 real spreadsheets, and one
  inspector caught 34% to 69% of errors (fact `gs-panko`). The site dates from 2014: read these
  as a direction, not a rate.
- **What others do, and why:** many rely on review alone, which misses a third or more.
- **What it costs:** a few cells and a review step.
- **When to choose differently:** a throwaway sheet nobody else relies on.

## Facts

Limits, dates and behaviors, each named elsewhere in this module by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `gs-cell-limit` | 20 million cells or 100 MB, from 2026-09-10; a converted cell over 50,000 characters is removed | [Updates](https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html), [Drive](https://support.google.com/drive/answer/37603?hl=en) | "20 million cells or 100MB" and "more than 50,000 characters will be removed" | 2026-12-03 | 2027-06-03 |
| `gs-open-ranges` | Sheets reads every row of an open range | [Performance](https://support.google.com/docs/answer/12159115?hl=en) | "SUM(A:A), your computer reads all 10,000 rows" | 2026-12-03 | 2027-06-03 |
| `gs-excel-whole-column` | Excel's `SUM` and `SUMIF` handle whole columns; `SUMPRODUCT` doesn't | [Excel performance](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-tips-for-optimizing-performance-obstructions) | "calculate whole column references efficiently" | 2026-12-03 | 2027-06-03 |
| `gs-named-before-custom` | Google prefers named functions to custom functions | [Custom functions](https://developers.google.com/apps-script/guides/sheets/functions) | "check if your logic can be built using named functions" | 2026-12-03 | 2027-06-03 |
| `gs-xlookup` | The summary says closest match; the syntax says `#N/A` and exact | [XLOOKUP](https://support.google.com/docs/answer/12405947?hl=en) | "If no match is found, it returns the closest match" and "[optional - #N/A by default]" | 2026-12-03 | 2027-03-03 |
| `gs-query-types` | `QUERY` treats a column's minority types as empty | [QUERY](https://support.google.com/docs/answer/3093343?hl=en) | "Minority data types are considered null values." | 2026-12-03 | 2027-06-03 |
| `gs-importrange` | 10 MB per request; grants count toward 600 shares; hourly checks | [IMPORTRANGE](https://support.google.com/docs/answer/3093340?hl=en) | "capped at 10MB of received data per request" and "600-user share limit" | 2026-12-03 | 2027-06-03 |
| `gs-protection` | Protection isn't security; editors unhide sheets; Office editing has none | [Protect](https://support.google.com/docs/answer/1218656?hl=en) | "shouldn't be used as a security measure" and "editors can unhide" and "convert your file to Google Sheets" | 2026-12-03 | 2027-06-03 |
| `gs-ai-function` | `AI()` writes text, can't nest, does 350 cells a run, refreshes by hand | [AI](https://support.google.com/docs/answer/15877199?hl=en) | "limited to text" and "Embedded AI functions aren't supported" and "first 350 selected cells" and "manually determine when to refresh" | 2026-12-03 | 2027-03-03 |
| `gs-to-excel` | Excel fixes some Sheets functions; its list isn't complete | [Migrated files](https://support.microsoft.com/en-us/excel/fixing-broken-formulas-in-the-migrated-files) | "replace a set of incompatible Google Sheets functions" and "not comprehensive" | 2026-12-03 | 2027-06-03 |
| `gs-panko` | Audits: errors in 91% of 55 spreadsheets; inspectors catch 34% to 69% | [Panko](https://panko.com/ssr/Audits.html) | "important errors in 91% of them" and "caught 34% to 69% of the errors" | 2026-12-03 | 2027-12-03 |
| `gas-limits` | 6 minutes a run and 30 seconds a custom function, for both account types; daily quotas differ | [Quotas](https://developers.google.com/apps-script/guides/services/quotas) | "6 min / execution 6 min / execution" and "30 sec / execution 30 sec / execution" and "20,000 / day 100,000 / day" | 2026-12-03 | 2027-06-03 |
| `gas-batch` | Google: batch reads and writes | [Best practices](https://developers.google.com/apps-script/guides/support/best-practices) | "Alternating read and write commands is slow." | 2026-12-03 | 2027-06-03 |
| `gas-simple-triggers` | Simple triggers: 30 seconds, no authorized services, not fired by scripts | [Triggers](https://developers.google.com/apps-script/guides/triggers) | "can't run for longer than 30 seconds" and "can't access services that require authorization" and "does not cause the spreadsheet's onEdit trigger to run" | 2026-12-03 | 2027-06-03 |
| `gas-installable` | Installable triggers run as their creator | [Installable](https://developers.google.com/apps-script/guides/triggers/installable) | "always run under the account of the person who created them" | 2026-12-03 | 2027-06-03 |
| `gas-rhino` | Rhino was to stop running after 2026-01-31; the migration guide calls that its deprecation; the V8 page still shows switching back | [Notes](https://developers.google.com/apps-script/release-notes), [Migration](https://developers.google.com/apps-script/guides/v8-runtime/migration), [V8](https://developers.google.com/apps-script/guides/v8-runtime) | "will no longer execute" and "deprecated on January 31, 2026" and "use the original Rhino runtime" | 2026-12-03 | 2027-03-03 |
| `gas-core-service` | A Workspace core service from 2026-06-22; data regions from 2026-09-14, without Rhino | [Notes](https://developers.google.com/apps-script/release-notes) | "generally available as a core service in Google Workspace" and "not supported under strict data region policies" | 2026-12-03 | 2027-06-03 |
| `gas-scopes` | With granular consent, a trigger missing a scope fails | [Scopes](https://developers.google.com/apps-script/concepts/scopes) | "Authorization is required to perform that action." | 2026-12-03 | 2027-06-03 |
| `gas-admin-switch` | Off blocks scripts and triggers; Marketplace add-ons still run | [Admin help](https://knowledge.workspace.google.com/admin/users/access/turn-apps-script-on-or-off-for-users) | "macros recorded in Sheets" and "can still install and run Google Workspace Marketplace apps" | 2026-12-03 | 2027-06-03 |
| `gas-clasp` | `clasp` 3.4.1 (2026-08-28), Node.js 20 or later, no TypeScript transpiling | [npm](https://registry.npmjs.org/@google/clasp), [README](https://raw.githubusercontent.com/google/clasp/master/README.md) | "\"latest\":\"3.4.1\"" and "\"node\":\" >=20.0.0\"" and "no longer transpiles typescript" | 2026-12-03 | 2027-03-03 |
| `gas-macro-converter` | The Macro Converter needs Enterprise Plus or Education Plus | [Converter](https://developers.google.com/apps-script/guides/macro-converter/overview) | "Enterprise Plus account or a Google Workspace for Education Plus account" | 2026-12-03 | 2027-06-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Apps Script docs](https://developers.google.com/apps-script) and [admin help](https://knowledge.workspace.google.com/) | Limits, triggers, scopes, runtimes, the admin switch | CC BY 4.0, code Apache-2.0: short quotes; example our own |
| [Google Help](https://support.google.com/docs) and [Workspace Updates](https://workspaceupdates.googleblog.com/) | Functions, protection, `AI()`, limits | Google terms: own words, short quotes |
| [clasp](https://github.com/google/clasp) | Version, Node.js, TypeScript | Apache-2.0: short quotes |
| [Microsoft Learn](https://learn.microsoft.com/) and [Microsoft Support](https://support.microsoft.com/) | Excel's whole columns, migrated files | Microsoft terms: own words, short quotes |
| [Panko](https://panko.com/ssr/) | Spreadsheet error rates | All rights reserved: short quotes |
