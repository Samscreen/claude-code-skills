# Excel modeling

Read this for Excel workbooks people use and keep by hand: layout, named inputs, checks,
accessibility, `LET`, `LAMBDA`, `XLOOKUP`, dynamic arrays, trim references, regex, whole
columns, circular references, review, Python in Excel's limits, and moving to and from Sheets.

`.xlsx` from code is `excel-master`'s; Sheets formulas and Apps Script are
`google-sheets-and-apps-script`'s; VBA is `coding`'s `vba-coding`; choosing a chart is
`visual-design`'s, and theme colors in a file are `office-themes-and-charts`'. Power Query and DAX,
and Office Scripts and add-ins, have their own modules in this skill. None of the formulas here has
run in Excel yet; whoever runs one records the build and date here.

## Rules

1. **Keep inputs, calculations and outputs apart,** on their own sheets or marked blocks, with
   numbers flowing one way.
2. **Type each assumption once, in a named input cell:** `=Price*(1+Markup)`, never
   `=B4*1.15`. Only a constant that can't change, such as 12 months, stays in a formula.
3. **Mark inputs by more than color:** an Input cell style with a fill and border, and a label
   (fact `xm-a11y`).
4. **Give each sheet a check cell that reads `OK` or names the problem,** and show one master
   check atop every sheet. Compare with a tolerance, never exact equality (fact
   `xm-icaew-checks`).
5. **Make every sheet readable by a screen reader:** visible text in A1 saying what the sheet
   is, unique sheet names, no blank sheets, header rows, no merged cells (fact `xm-a11y`). Run
   Review > Check Accessibility.
6. **Hold growing data in tables, and spilling formulas outside them** (fact `xm-spill-tables`).
7. **Name a repeated part of a formula with `LET`,** calculated once (fact `xm-let`). A
   `LAMBDA` used in many cells goes in Name Manager with a description (fact `xm-lambda`).
8. **Give `XLOOKUP` its `if_not_found`** (fact `xm-xlookup`), not an `IFERROR` that also hides
   a broken formula.
9. **Use a function only where every reader's Excel has it,** and whole columns only where the
   product and function handle them, by the tables below.
10. **Avoid `OFFSET` and `INDIRECT`:** they recalculate every time (fact `xm-volatile`). `INDEX`
    does the job.
11. **Test each regex in the product that runs it:** Excel uses PCRE2 (fact `xm-regex`), Sheets
    RE2, with no backreferences (fact `xm-sheets-regex`).
12. **Leave iterative calculation off.** A model that needs a circular reference turns it on
    on purpose, says so on its cover sheet, and checks it converged (fact `xm-iterative`).
13. **Never treat sheet protection as security** (fact `xm-protection`): share less, or split.
14. **Have a second person review each change to a model others rely on,** checks green first.

### Which Excel has which function

| Function | Microsoft 365 | 2024 | 2021 | Fact |
|---|---|---|---|---|
| `LET`, `XLOOKUP` | Yes | Yes | Yes; `XLOOKUP` not in 2016 or 2019 | `xm-let`, `xm-xlookup` |
| `LAMBDA` | Yes | Yes | No | `xm-lambda` |
| `GROUPBY` | Yes | No | No | `xm-groupby` |
| `REGEXTEST`, `REGEXEXTRACT`, `REGEXREPLACE` | Windows, Mac from 16.93, web | No | No | `xm-regex` |
| `TRIMRANGE`, trim references | Windows; see below | No | No | `xm-trimrange` |

Trim references reached Windows' Current and Monthly Enterprise channels in March 2025, and
Semi-Annual gets Monthly Enterprise builds from 2606 (fact `xm-trimrange-rollout`). No Microsoft
statement for Mac, the web or mobile was found: try it there first.

### A check sheet and a named function

```text
Checks!B2  =IF(ABS(Calc_Revenue - Out_Revenue) < 0.005, "OK", "Revenue: model and report differ")
Checks!B3  =IF(COUNTIF(In_Rates, "<0") = 0, "OK", "A rate in Inputs is negative")
Checks!B1  =IF(COUNTIF(B2:B20, "OK") = COUNTA(B2:B20), "OK", "CHECK FAILED: see Checks")
           (B1 is named MasterCheck; =MasterCheck tops every sheet)

Name Manager  Margin  =LAMBDA(price, cost, IF(price = 0, 0, (price - cost) / price))
Calc!D5       =LET(m, Margin(In_Price, Calc_UnitCost), IF(m < In_MinMargin, "Below floor", m))
```

### Whole columns, Excel against Sheets

| Formula | Excel | Google Sheets |
|---|---|---|
| `SUM(A:A)`, `SUMIF(A:A, ...)` | Fine (fact `gs-excel-whole-column`) | Reads every row (fact `gs-open-ranges`) |
| `SUMPRODUCT`, array formulas, UDFs | Every cell (fact `xm-whole-column-udf`) | Every row |
| The fix | A table column, or `A2:.A10000` or `A:.A` in Microsoft 365 | A closed range, `A2:A5000` |

### Python in Excel's limits

- **It runs in Microsoft's cloud** with no network access, and keeps no data there (fact
  `xm-python-data`). It reads cells through `xl()`.
- **It doesn't run everywhere:** not on iPad, iPhone or Android, nor on device-based or
  shared-computer licenses; there a Python cell errors when it recalculates (fact
  `xm-python-where`).
- **So** keep totals out of Python cells unless every reader has it.

### Moving to and from Google Sheets

| Direction | What breaks | What to do |
|---|---|---|
| Excel to Sheets | Python cells, PCRE2-only patterns, functions Sheets lacks, whole columns | Look up each function in Sheets' list; close ranges; rerun checks |
| Sheets to Excel | `QUERY`, `IMPORTRANGE`, `GOOGLEFINANCE` (fact `gs-to-excel`) | `google-sheets-and-apps-script`'s table; rerun checks |

## Mistakes

- **Typing a number over a formula to fix a total.** The next change doesn't flow.
- **`IFERROR(VLOOKUP(...), 0)`.** A missing key becomes a zero in the total.
- **`LAMBDA`, `GROUPBY` or `TRIMRANGE` for readers on Excel 2021.**
- **An assistant's model taken without review.** ICAEW warns AI tools change formulas partway
  across a forecast (fact `xm-icaew-review`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Master check | A check not `OK`, or no checks | `BLOCKER` | Fix the model, or add checks |
| Hard-coded numbers | A changeable value inside a formula | `BLOCKER` | A named input |
| Version fit | A function some reader's Excel lacks | `BLOCKER` | Rewrite, or state the minimum Excel |
| Protection as security | Sensitive data behind sheet protection | `BLOCKER` | Share less, or split the file |
| Layout | Inputs mixed into calculations | `GAP` | Move them to the inputs sheet |
| Accessibility | Checker issues; A1 empty; blank sheets | `GAP` | Fix what the checker lists |
| Lookups | `IFERROR` around a lookup | `GAP` | `XLOOKUP` with `if_not_found` |
| Whole columns | `A:A` in arrays, UDFs or Sheets | `GAP` | Table, trim reference or closed range |
| Iteration | Iteration on, undocumented | `GAP` | Off, or documented and checked |
| Volatile functions | `OFFSET` or `INDIRECT` in a big model | `DRIFT` | `INDEX` |
| Review | A change nobody else reviewed | `DRIFT` | Review before release |

## Why

### Inputs apart, and named

- **The advice:** one named place for each assumption; outputs only read.
- **The reason:** a reviewer sees every assumption at once. ICAEW's checklist hunts inputs and
  outputs that can't be told apart, and numbers inside formulas (fact `xm-icaew-review`).
- **What others do, and why:** ICAEW's code for financial models asks for this split; quick
  sheets skip it, for speed.
- **What it costs:** more sheets, and names to keep tidy.
- **When to choose differently:** a one-screen sheet one person uses once.

### Check cells and a second reviewer

- **The advice:** checks with a tolerance, a master check everywhere, and a review.
- **The reason:** Panko's summaries found important errors in most audited spreadsheets, and
  one inspector caught a third to two thirds of them (fact `gs-panko`): studies to 2010, a site
  from 2014, so a direction, not a rate. No trial was found showing layout or checks cut errors.
- **What others do, and why:** ICAEW asks for checks that say OK or alert, and another
  reviewer (fact `xm-icaew-checks`).
- **What it costs:** checks to maintain, and a reviewer's time.
- **When to choose differently:** a throwaway sheet nobody else relies on.

### Newer functions and whole columns

- **The advice:** write for the oldest Excel a reader runs, and close ranges where needed.
- **The reason:** `XLOOKUP` workbooks reach Excel 2016 and 2019 (fact `xm-xlookup`), `LAMBDA`
  isn't in 2021 (fact `xm-lambda`), and Excel's array formulas and Sheets read whole columns
  cell by cell (facts `xm-whole-column-udf`, `gs-open-ranges`).
- **What others do, and why:** teams all on Microsoft 365 use everything, and trim references
  (fact `xm-trimrange`).
- **What it costs:** longer formulas, and ranges to widen.
- **When to choose differently:** every reader on Microsoft 365, checked, not assumed.

### Visible text in A1, not hidden text

- **The advice:** a visible title and purpose in A1, nothing hidden by font color.
- **The reason:** screen readers start at A1, and Microsoft says the text there can match the
  background (fact `xm-a11y`). ICAEW's code advises against hiding items with white text, and
  its checklist hunts hidden sheets, rows and columns (fact `xm-icaew-review`). Visible text
  serves both.
- **What others do, and why:** some follow Microsoft, to keep the sheet clean.
- **What it costs:** a row of text atop each sheet.
- **When to choose differently:** a printed report that can't spare A1.

## Facts

Each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `xm-trimrange` | Listed for Microsoft 365 only; works on whole columns | [TRIMRANGE](https://support.microsoft.com/en-us/office/trimrange-function-d7812248-3bc5-4c6b-901c-1afa9564f999) | "Applies To Excel for Microsoft 365" and "full-column or -row references (eg. A:.A)" | 2026-12-03 | 2027-03-03 |
| `xm-trimrange-rollout` | Windows CC and MEC, March 2025; SAEC gets MEC builds from 2606 | [Excel blog](https://techcommunity.microsoft.com/blog/excelblog/whats-new-in-excel-march-2025/4387484), [Channels](https://learn.microsoft.com/en-us/microsoft-365-apps/updates/unified-update-channels) | "rolled out to all Windows CC (Current Channel) and MEC (Monthly Enterprise Channel) users" and "beginning with the Version 2606 update release" | 2026-12-03 | 2027-03-03 |
| `xm-whole-column-udf` | UDFs read whole columns inefficiently | [Performance](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-tips-for-optimizing-performance-obstructions) | "frequently calculate whole column references inefficiently" | 2026-12-03 | 2027-06-03 |
| `xm-volatile` | Two volatile functions | [Calculation](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-improving-calculation-performance) | "less obviously volatile: OFFSET(), CELL(), INDIRECT(), INFO()" | 2026-12-03 | 2027-06-03 |
| `xm-let` | Calculates once; Excel 2021 and later | [LET](https://support.microsoft.com/en-us/office/let-function-34842dd8-b92b-4d3f-b325-b8b8f9908999) | "for Excel to calculate it once" and "Excel 2021 for Mac" | 2026-12-03 | 2027-06-03 |
| `xm-lambda` | Listed from 2024, not 2021; uncalled, `#CALC!` | [LAMBDA](https://support.microsoft.com/en-us/office/lambda-function-bd212d27-1cd1-4321-a34a-ccbf254b8b67) | "Excel 2024 Excel 2024 for Mac" and "Excel returns a #CALC! error" | 2026-12-03 | 2027-06-03 |
| `xm-xlookup` | Not in 2016 or 2019 | [XLOOKUP](https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929) | "XLOOKUP is not available in Excel 2016 and Excel 2019." | 2026-12-03 | 2027-06-03 |
| `xm-groupby` | Listed for Microsoft 365 only | [GROUPBY](https://support.microsoft.com/en-us/office/groupby-function-5e08ae8c-6800-4b72-b623-c41773611505) | "Applies To Excel for Microsoft 365 Microsoft Office" | 2026-12-03 | 2027-06-03 |
| `xm-spill-tables` | No spilled arrays in tables | [Dynamic arrays](https://support.microsoft.com/en-us/office/dynamic-array-formulas-and-spilled-array-behavior-205c6b06-03ba-4151-89a1-87a7eb36e531) | "Spilled array formulas are not supported in Excel tables themselves" | 2026-12-03 | 2027-06-03 |
| `xm-regex` | PCRE2; Windows, Mac and web; Mac from 16.93 (2025-01-14) | [REGEXTEST](https://support.microsoft.com/en-us/office/regextest-function-7d38200b-5e5c-4196-b4e6-9bff73afbd31), [Mac notes](https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac) | "use the PCRE2 'flavor' of regex" and "New regular expression worksheet functions" | 2026-12-24 | 2027-06-24 |
| `xm-sheets-regex` | Sheets uses RE2, which lacks backreferences | [REGEXMATCH](https://support.google.com/docs/answer/3098292?hl=en), [RE2](https://raw.githubusercontent.com/google/re2/main/doc/syntax.txt) | "Google products use RE2 for regular expressions." and "backreference NOT SUPPORTED" | 2026-12-03 | 2027-06-03 |
| `xm-python-data` | No network; no data kept | [Data security](https://support.microsoft.com/en-us/office/data-security-and-python-in-excel-33cc88a4-4a87-485e-9ff9-f35958278327) | "The Python code doesn't have network access." and "Data isn't persisted in the Microsoft Cloud." | 2026-12-03 | 2027-03-03 |
| `xm-python-where` | Not on shared-computer licenses; errors where unsupported | [Availability](https://support.microsoft.com/en-us/office/python-in-excel-availability-781383e6-86b9-4156-84fb-93e786f7cab0) | "licenses using shared computer activation don't support Python in Excel" and "display an error when recalculated" | 2026-12-03 | 2027-03-03 |
| `xm-a11y` | Readers start at A1, whose text may match the background; color alone fails | [Accessible Excel](https://support.microsoft.com/en-us/office/make-your-excel-documents-accessible-to-people-with-disabilities-6cc05fc5-1314-48b5-8eb3-683e49b3e593) | "starts reading any worksheet from cell A1" and "can match the background color" and "meaning conveyed by particular colors" | 2026-12-03 | 2027-06-03 |
| `xm-icaew-checks` | A check says OK or alert; someone else reviews | [ICAEW](https://www.icaew.com/technical/technology/excel-community/excel-community-articles/2021/intro-to-financial-modelling-part-12) | "An error check should return two possible values" and "Get someone else to review." | 2026-12-03 | 2027-12-03 |
| `xm-icaew-review` | ICAEW's review checklist for AI-built models | [ICAEW](https://www.icaew.com/insights/viewpoints-on-the-news/2026/jun-2026/how-to-identify-ai-errors-in-financial-models) | "Check for hidden sheets, hidden rows and hidden columns." and "Check for hard-coded numbers inside formulas" and "AI is notorious for changing formulas" | 2026-12-03 | 2027-12-03 |
| `xm-protection` | Sheet protection isn't security | [Protection](https://support.microsoft.com/en-us/excel/protection-and-security-in-excel) | "Worksheet level protection is not intended as a security feature." | 2026-12-03 | 2027-06-03 |
| `xm-iterative` | Keep it off; it stops at 100 iterations by default | [Circular references](https://support.microsoft.com/en-us/office/remove-or-allow-a-circular-reference-in-excel-8540bd0f-6e97-4483-bcf7-1b49cd50d123) | "keep iterative calculation turned off" and "stops after 100 iterations" | 2026-12-03 | 2027-06-03 |

## Sources

Every source, with its license and how this module uses it.

| Source | Used for | License |
|---|---|---|
| [Microsoft Support](https://support.microsoft.com/), [Learn](https://learn.microsoft.com/), [Excel blog](https://techcommunity.microsoft.com/) | Functions, accessibility, Python, channels | Microsoft terms: own words, short quotes |
| [ICAEW](https://www.icaew.com/technical/technology/excel-community) | Checks, review; its Code paraphrased only | All rights reserved: brief quotes |
| [Google Help](https://support.google.com/docs), [RE2](https://github.com/google/re2) | Sheets' regex engine | Google terms; RE2 BSD-3-Clause: short quotes |
| [Panko](https://panko.com/ssr/), as fact `gs-panko` | Error rates, as a direction | All rights reserved: figures only |
