# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `word-documents` **With:** `pdf-from-code`: turning a filled Word template into a good PDF.
  **See:** `accessibility` (visual-design), `office-themes-and-charts`, `python-coding` (coding),
  `vba-coding` (coding).
- `excel-master` **With:** `office-themes-and-charts`: charts and theme colors in generated
  workbooks. **See:** `data-intake` (data), `excel-modeling`, `office-scripts-and-add-ins`,
  `pdf-from-code`, `power-query-and-dax`, `python-coding` (coding), `vba-coding` (coding).
- `excel-modeling` **With:** `google-sheets-and-apps-script`: formulas that change when a workbook
  moves. **See:** `data-intake` (data), `excel-master`, `from-request-to-tool` (architecture),
  `office-scripts-and-add-ins`, `office-themes-and-charts`, `power-query-and-dax`,
  `small-data-statistics` (data), `stock-and-material-planning` (manufacturing), `vba-coding`
  (coding).
- `office-themes-and-charts` **With:** `excel-master`: charts and theme colors in generated
  workbooks; `visual-theme` (visual-design): theme colors in Office files, and their contrast.
  **See:** `accessible-charts` (visual-design), `choosing-charts` (visual-design), `dark-mode`
  (visual-design), `data-visualization` (visual-design), `excel-modeling`, `pdf-from-code`,
  `word-documents`.
- `pdf-from-code` **With:** `accessibility` (visual-design): tagged PDFs and the standard they have
  to meet; `word-documents`: turning a filled Word template into a good PDF. **See:**
  `accessible-charts` (visual-design), `excel-master`, `office-themes-and-charts`,
  `technical-reports` (house-style).
- `solidworks-automation` **With:** `epicor-engineering-data`: part numbers and revisions passed
  between CAD and ERP; `vba-coding` (coding): SOLIDWORKS macros and the VBA they're written in.
  **See:** `cad-to-cut` (manufacturing), `csharp-coding` (coding), `engineering-drawings`
  (manufacturing).
- `epicor-kinetic` **With:** `csharp-coding` (coding): C# in BPM directives and Epicor Functions;
  `epicor-engineering-data`: parts and methods read or changed through BAQs and REST;
  `reporting-copy` (data): reading Epicor by REST without missing or repeated rows. **See:**
  `power-query-and-dax`, `quoting-and-selling` (manufacturing), `sql-craftsman` (data),
  `stock-and-material-planning` (manufacturing). **Leads to:** `epicor-data-and-reports`.
- `epicor-engineering-data` **With:** `epicor-kinetic`: parts and methods read or changed through
  BAQs and REST; `solidworks-automation`: part numbers and revisions passed between CAD and ERP.
  **See:** `data-intake` (data), `epicor-data-and-reports`, `stock-and-material-planning`
  (manufacturing).
- `epicor-data-and-reports` **First:** `epicor-kinetic`: BAQs, REST and directives behind loads and
  reports. **See:** `epicor-engineering-data`, `power-query-and-dax`, `reporting-copy` (data).
- `google-sheets-and-apps-script` **With:** `excel-modeling`: formulas that change when a workbook
  moves. **See:** `javascript-coding` (coding), `office-scripts-and-add-ins`, `vba-coding` (coding).
- `power-query-and-dax` **See:** `epicor-data-and-reports`, `epicor-kinetic`, `excel-master`,
  `excel-modeling`, `office-scripts-and-add-ins`, `reporting-copy` (data), `sql-craftsman` (data).
- `office-scripts-and-add-ins` **First:** `javascript-coding` (coding): TypeScript, promises and
  modules the scripts are written in. **With:** `vba-coding` (coding): keeping a macro or moving it
  to a script. **See:** `excel-master`, `excel-modeling`, `google-sheets-and-apps-script`,
  `microsoft-365-automation`, `power-query-and-dax`.
- `microsoft-365-automation` **With:** `people-leaving` (operations): flows that stop when their
  owner's account does. **See:** `email-authentication` (operations), `microsoft-365-admin`
  (operations), `office-scripts-and-add-ins`, `powershell-scripts` (coding), `python-http-clients`
  (coding).
