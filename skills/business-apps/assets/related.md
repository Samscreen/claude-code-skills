# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `word-documents` **With:** `pdf-from-code`: turning a filled Word template into a good PDF. **See:** `office-themes-and-charts`; visual-design: `accessibility`; coding: `python-coding`, `vba-coding`.
- `excel-master` **With:** `office-themes-and-charts`: charts and theme colors in generated workbooks. **See:** `excel-modeling`, `office-scripts-and-add-ins`, `pdf-from-code`, `power-query-and-dax`; data: `data-intake`; coding: `python-coding`, `vba-coding`.
- `excel-modeling` **With:** `google-sheets-and-apps-script`: formulas that change when a workbook moves. **See:** `excel-master`, `office-scripts-and-add-ins`, `office-themes-and-charts`, `power-query-and-dax`; data: `data-intake`, `small-data-statistics`; architecture: `from-request-to-tool`; manufacturing: `stock-and-material-planning`; coding: `vba-coding`.
- `office-themes-and-charts` **With:** `excel-master`: charts and theme colors in generated workbooks; `visual-theme` (visual-design): theme colors in Office files, and their contrast. **See:** `excel-modeling`, `pdf-from-code`, `word-documents`; visual-design: `accessible-charts`, `choosing-charts`, `dark-mode`, `data-visualization`.
- `pdf-from-code` **With:** `accessibility` (visual-design): tagged PDFs and the standard they have to meet; `word-documents`: turning a filled Word template into a good PDF. **See:** `excel-master`, `office-themes-and-charts`; visual-design: `accessible-charts`; house-style: `technical-reports`.
- `solidworks-automation` **With:** `epicor-engineering-data`: part numbers and revisions passed between CAD and ERP; `vba-coding` (coding): SOLIDWORKS macros and the VBA they're written in. **See:** manufacturing: `cad-to-cut`, `engineering-drawings`; coding: `csharp-coding`.
- `epicor-kinetic` **With:** `csharp-coding` (coding): C# in BPM directives and Epicor Functions; `epicor-engineering-data`: parts and methods read or changed through BAQs and REST; `reporting-copy` (data): reading Epicor by REST without missing or repeated rows. **See:** `power-query-and-dax`; manufacturing: `quoting-and-selling`, `stock-and-material-planning`; data: `sql-craftsman`. **Leads to:** `epicor-data-and-reports`.
- `epicor-engineering-data` **With:** `epicor-kinetic`: parts and methods read or changed through BAQs and REST; `solidworks-automation`: part numbers and revisions passed between CAD and ERP. **See:** `epicor-data-and-reports`; data: `data-intake`; manufacturing: `stock-and-material-planning`.
- `epicor-data-and-reports` **First:** `epicor-kinetic`: BAQs, REST and directives behind loads and reports. **See:** `epicor-engineering-data`, `power-query-and-dax`; data: `reporting-copy`.
- `google-sheets-and-apps-script` **With:** `excel-modeling`: formulas that change when a workbook moves. **See:** `office-scripts-and-add-ins`; coding: `javascript-coding`, `vba-coding`.
- `power-query-and-dax` **See:** `epicor-data-and-reports`, `epicor-kinetic`, `excel-master`, `excel-modeling`, `office-scripts-and-add-ins`; data: `reporting-copy`, `sql-craftsman`.
- `office-scripts-and-add-ins` **First:** `javascript-coding` (coding): TypeScript, promises and modules the scripts are written in. **With:** `vba-coding` (coding): keeping a macro or moving it to a script. **See:** `excel-master`, `excel-modeling`, `google-sheets-and-apps-script`, `microsoft-365-automation`, `power-query-and-dax`.
- `microsoft-365-automation` **With:** `people-leaving` (operations): flows that stop when their owner's account does. **See:** `office-scripts-and-add-ins`; operations: `email-authentication`, `microsoft-365-admin`; coding: `powershell-scripts`, `python-http-clients`.
