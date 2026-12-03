# Verification: R16c (2026-12-03)

Checked by the receiving session on 2026-12-03. R16c changes no shipped file: it is the research
for the planned `google-sheets-and-apps-script`, `excel-modeling`, `power-query-and-dax` and
`office-scripts-and-add-ins`, whose facts are checked again when each is built. Its primary
claims were spot-checked now. Quotes from support.google.com and knowledge.workspace.google.com
came through a fetch tool, since those sites refused direct reads, and are marked "(fetch)";
they're checked character for character before a module uses them. Google's own pages
disagree on whether the Rhino runtime still runs, so a module states both.

| Claim | Status | Checked against |
|---|---|---|
| Google Sheets' cell limit rose from 10 million to 20 million | verified | [Workspace Updates, 2026-09-10](https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html) |
| clasp 3.4.1, published 2026-08-28, needs Node 20 or later | verified | [npm registry](https://registry.npmjs.org/@google/clasp) |
| Apps Script's migration guide says Rhino "was deprecated on January 31, 2026" | verified | [Migrating to V8](https://developers.google.com/apps-script/guides/v8-runtime/migration) |
| ExcelApi 1.21 is the newest Excel requirement set | verified | [Excel requirement sets](https://learn.microsoft.com/en-us/javascript/api/requirement-sets/excel/excel-api-requirement-sets) |
| Power Query's folding "diagnostic state isn't sequential" | verified | [Query folding basics](https://learn.microsoft.com/en-us/power-query/query-folding-basics) |
| Everything else | not yet checked | checked when each module is built (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R16c · FORM: research-result v1
Save as: R16c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R16c: Spreadsheets and office scripting, what R16 didn't reach

**State as of 3 December 2026 (UTC).** The prompt was written on 2 December 2026; this run was carried out on 3 December 2026 and reports what the sources said that day. Every page was read on 2026-12-03 unless a different date is given.

**How quotes were taken.** Quotes from developers.google.com, workspaceupdates.googleblog.com, learn.microsoft.com, support.microsoft.com, the npm and PyPI registries, panko.com, eusprig.org and the ICAEW PDF were copied from the raw page (fetched with curl and converted to text with pandoc). support.google.com and knowledge.workspace.google.com pages rate-limited curl (HTTP 429), so their quotes came through the Exa fetch tool, which returns page text but not the raw HTML; those quotes are marked **(fetch)** so the receiving session can re-check them. One value came through a summarizing fetch tool (WebFetch) and is also marked **(fetch)**. Anything from a vendor blog or a third party is marked **(secondary)**.

Categories informed: google-sheets-and-apps-script, excel-modeling, power-query-and-dax, office-scripts-and-add-ins.

## 1. Summary

1. **Google Sheets now holds 20 million cells, not 10 million.** The higher limit reached general availability on 10 September 2026 (Rapid Release) and 28 September 2026 (Scheduled Release). It covers new, existing and imported files, and the Drive help page now says "20 million cells or 100MB". [F1, F2]
2. **`=AI()` writes text into cells; it doesn't write formulas.** It has shipped since June 2025 and has an alias, `=Gemini()`. Output appears only after someone clicks **Generate and insert**, and it doesn't refresh when its inputs change. It can't be nested inside another formula, and only the first 350 selected cells generate in one run. It needs an eligible Workspace or Google AI plan. [F5–F8]
3. **Google Sheets is slow with whole-column references; Excel is not.** Google's own guidance says `SUM(A:A)` reads every row. Microsoft says Excel's SUM and SUMIF "calculate whole column references efficiently", although SUMPRODUCT and user-defined functions don't. Advice for one product doesn't carry over to the other. [F11, F31]
4. **Apps Script's execution limits are unchanged:** 6 minutes for each execution, 30 seconds for custom functions and simple triggers, and 20 triggers per user per script, the same for consumer and Workspace accounts. Daily quotas differ by account type; for example, URL Fetch allows 20,000 calls a day on a consumer account and 100,000 on Workspace. [F13–F15]
5. **The Rhino runtime was deprecated on 20 February 2025, and Google said Rhino scripts would stop executing after 31 January 2026.** It was not turned off in 2025. Google's V8 runtime page, updated 3 September 2026, still describes how to enable Rhino, so the documentation contradicts itself. [F16–F18]
6. **Apps Script has been a Workspace core service since 22 June 2026.** It has also supported data regions since 14 September 2026, and Rhino scripts are not supported under strict data-region policies. Admins can turn Apps Script off by organizational unit or group; that blocks scripts, triggers, custom functions and recorded macros, but not Marketplace add-ons. [F19–F21]
7. **clasp is at 3.4.1 (28 August 2026) and needs Node 20 or later.** Version 3 stopped transpiling TypeScript, so a TypeScript project now needs its own bundler. The README also documents a Claude Code plugin and an MCP server mode. [F25–F27]
8. **Since 2024, Apps Script abuse has mostly meant phishing pages hosted on script.google.com** (Check Point, September 2024; Cofense, May 2025, both secondary). Google's own release notes record a logging bug: time-driven triggers' Sheets edits were attributed to the wrong OAuth app in Admin console logs from about September 2024 to March 2025. [F28–F30]
9. **TRIMRANGE and trim references rolled out to all Current Channel and Monthly Enterprise Channel users on Windows in March 2025.** Semi-Annual Enterprise Channel devices have received Monthly Enterprise Channel builds since Version 2606 (July 2026). No primary source was found for Mac or the web, and the function page lists only "Excel for Microsoft 365". [F32–F35]
10. **Excel's REGEXTEST, REGEXEXTRACT and REGEXREPLACE use PCRE2** and are documented for Windows, Mac and the web. Mac got them in Version 16.93 (14 January 2025). Python in Excel runs in Microsoft's cloud with no network access and stores no data at rest. It isn't available on iPad, iPhone or Android, and it isn't supported on device-based or shared-computer-activation licenses. [F36–F40]
11. **Power Query folding is not strictly "until the first step that can't fold".** Microsoft says the indicator state "isn't sequential"; the engine can reorder steps, and a later step can fold again. Folding indicators and the query plan exist only in Power Query Online, so Excel and Power BI Desktop show neither. [F41–F43]
12. **Microsoft now recommends calendar-based time intelligence (preview) over classic time intelligence.** Classic needs a marked date table with no missing dates; calendar-based doesn't. Power BI Desktop's November 2026 release is 2.160.1151.0, published 23 November 2026 **(fetch)**. Standalone and app-scoped Power BI Copilot are set to retire in January 2027. [F45–F48]
13. **Office Scripts run on Excel for the web, Windows (Version 2210 or later) and Mac.** `fetch` works only from the Excel app: it fails under Power Automate, and also for scripts stored on SharePoint. Scheduling scripts from the script editor is "temporarily disabled", so schedule them with a Power Automate flow. Admin controls moved to the Cloud Policy service, with a deadline of 27 October 2025. [F49–F53]
14. **ExcelApi 1.21 is the newest Excel JavaScript requirement set** (Windows Version 2606, Mac 16.110.1). Custom functions aren't supported on iPad or on volume-licensed Office 2021 and earlier. An add-in that uses the unified manifest can be deployed only through the **Integrated apps** portal, not the add-in portal. [F54–F56]
15. **Moving between the two products:** Microsoft runs a compatibility workflow on Sheets files migrated into Excel that replaces "a set of" Sheets-only functions. QUERY, GOOGLEFINANCE and IMPORTRANGE still need rebuilding by hand. In the other direction, VBA must be rewritten as Apps Script; Google's Macro Converter helps but needs Enterprise Plus or Education Plus. [F57–F60]

## 2. Corrections

| # | What we believed | What is true on 2026-12-03 | Source |
|---|---|---|---|
| C1 | "Apps Script's V8 runtime is the only one; the Rhino runtime was turned off in 2025." | **Wrong date, and the documentation is inconsistent.** Rhino was *deprecated* on 20 February 2025, and Google said Rhino scripts "will continue to function until January 31, 2026, after which they will no longer execute". The migration guide says "The Rhino runtime was deprecated on January 31, 2026." The V8 page, last updated 2026-09-03, still has an "Enable the Rhino runtime" section (`runtimeVersion: DEPRECATED_ES5`). Whether Rhino scripts still run on 2026-12-03 could not be tested here. | [F16–F18] |
| C2 | "An Apps Script execution stops after 6 minutes; simple triggers after 30 seconds." | **Confirmed**, for both consumer and Workspace accounts. Custom functions and Workspace add-ons also stop after 30 seconds. Total trigger runtime is limited to 90 minutes a day on consumer accounts and 6 hours a day on Workspace. | [F13, F14] |
| C3 | "Google Sheets has LET, LAMBDA, named functions, XLOOKUP and QUERY, and since 2025 Gemini can write formulas in a cell with =AI()." | **Functions confirmed; the `=AI()` part is wrong.** `=AI()` (or `=Gemini()`) puts generated **text** in a cell, not a formula: "Responses are limited to text." Nothing appears until a person clicks Generate and insert. Results don't update when inputs change, and the function can't be nested. It rolled out from 25 June 2025. | [F5–F8] |
| C4 | "A Google Sheet holds at most 10 million cells." | **Out of date.** The limit is 20 million cells, generally available from 10 September 2026; Drive help says "Up to 20 million cells or 100MB". The column cap of 18,278 (column ZZZ) no longer appears on Google's limits page; it survives only in community answers (secondary). | [F1–F3] |
| C5 | "Excel's TRIMRANGE and trim references are in every Microsoft 365 channel." | **Partly right.** Microsoft: "This feature has rolled out to all Windows CC (Current Channel) and MEC (Monthly Enterprise Channel) users" (March 2025). Semi-Annual Enterprise Channel devices have received Monthly Enterprise Channel builds since Version 2606 (July 2026), so channels on Windows now have it. **Not found:** a primary statement for Mac, the web or mobile. The support page's "Applies To" lists only "Excel for Microsoft 365", not Excel 2024, so perpetual versions don't have it. | [F32–F35] |
| C6 | "Office Scripts run in Excel on the web and on Windows, and Power Automate can run them on a schedule; they can't call external services without fetch, which a flow can't use." | **Mostly right, with three gaps.** (1) Office Scripts also run in **Excel for Mac**; Windows needs Version 2210 or later. (2) Scheduling from the script editor is "temporarily disabled"; existing schedules continue to run, and new ones need a Power Automate flow. (3) `fetch` fails under Power Automate ("fetch is not defined"), and external calls also fail for scripts stored on SharePoint. Office Scripts can't use OAuth sign-in, so any key must be hard-coded or read from somewhere else. | [F49–F52] |
| C7 | "Power Query folds a query back to SQL sources only until a step that can't fold." | **Oversimplified.** Microsoft: "The diagnostic state isn't sequential", and "During optimization, the Power Query engine might reorder query steps." A later step can fold even though an earlier step didn't, for example after the problem column is removed. As a rule of thumb, "everything up to the last folding indicator folds". Folding indicators exist "only for Power Query Online". | [F41–F43] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Google Sheets cell limit | 20 million cells | https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html | "we've increased the cell limit in Google Sheets from up to 10 million cells to up to 20 million cells. This limit applies to new, existing, and imported files." | 2026-09-10 |
| F2 | Rollout of the 20M limit | Rapid Release from 10 Sep 2026; Scheduled Release from 28 Sep 2026; no admin control | same as F1 | "Scheduled Release domains: Gradual rollout (up to 15 days for feature visibility) starting on September 28, 2026" and "Admins: There is no admin control for this feature." | 2026-09-10 |
| F3 | Drive limit for Sheets files | 20M cells or 100 MB; cells over 50,000 characters removed when an Excel file is converted | https://support.google.com/drive/answer/37603?hl=en | (fetch) "Up to 20 million cells or 100MB for spreadsheets that are created in or converted to Google Sheets." and "any cell with more than 50,000 characters will be removed in Sheets." | read 2026-12-03 |
| F4 | Sheets large-file performance | Opening is up to 30% faster and filtering up to 60% faster for sheets of 1M+ cells | https://workspaceupdates.googleblog.com/2026/04/faster-performance-and-doubled-cell-limits-in-Google-Sheets.html | "You can now filter large spreadsheets (1M+ cells) up to 60% faster." | 2026-04-22 (date from search listing; page date not in raw text) |
| F5 | `=AI()` syntax and alias | `AI("prompt",[range])`; `=Gemini()` also accepted | https://support.google.com/docs/answer/15877199?hl=en | (fetch) "You can use either "=AI()" or "=Gemini()"." | read 2026-12-03 |
| F6 | `=AI()` output type and scope | Text only; sees only the range given | same as F5 | (fetch) "Responses are limited to text." and "The AI function doesn't have access to your entire spreadsheet or other files in your Google Drive." | read 2026-12-03 |
| F7 | `=AI()` limits | No nesting; at most 350 cells per generation; short-term and long-term generation limits | same as F5 | (fetch) "Embedded AI functions aren't supported." and "only the first 350 selected cells with AI functions will be generated." | read 2026-12-03 |
| F8 | `=AI()` launch and editions | Rollout from 25 Jun 2025 (Rapid) and 22 Jul 2025 (Scheduled); Business Standard/Plus, Enterprise Standard/Plus, Gemini Education add-ons, Google AI Pro/Ultra; launched with a 200-cell batch, now 350 | https://workspaceupdates.googleblog.com/2025/06/generate-data-with-gemini-in-google-sheets.html | "Scheduled Release domains: Gradual rollout (up to 15 days for feature visibility) starting on July 22, 2025" | 2025-06-25 |
| F9 | Gemini in Workspace data use | Prompts and content aren't used to train models outside the customer's domain without permission | https://knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub | (fetch) "Workspace does not use customer data for training models without customer's prior permission or instruction." | page "Last updated: October 6, 2026" |
| F10 | IMPORTRANGE transfer cap and sharing | 10 MB received per request; access granted counts toward the source file's 600-user share limit; refreshes hourly while open | https://support.google.com/docs/answer/3093340?hl=en | (fetch) "is capped at 10MB of received data per request" and "the access granted to the destination sheet counts against the 600-user share limit for the source sheet." | read 2026-12-03 |
| F11 | Sheets: open ranges and volatile functions | Use closed ranges; point volatile functions at one absolute cell | https://support.google.com/docs/answer/12159115?hl=en | (fetch) "If you use an open range reference in a SUM function, SUM(A:A), your computer reads all 10,000 rows, even though there are empty cells in the open range reference." | read 2026-12-03 |
| F12 | Sheets protection is not security | Protected ranges are not a security measure; hidden sheets are visible to editors and to viewers who make a copy | https://support.google.com/docs/answer/1218656?hl=en | (fetch) "This shouldn't be used as a security measure. People can print, copy, paste, and import and export copies of a protected spreadsheet." | read 2026-12-03 |
| F13 | Apps Script runtime limits | 6 min per execution; 30 s for custom functions; 30 simultaneous executions per user; 20 triggers per user per script; same for consumer and Workspace | https://developers.google.com/apps-script/guides/services/quotas | "Script runtime 6 min / execution 6 min / execution" and "Custom function runtime 30 sec / execution 30 sec / execution" | page last updated 2026-09-03 |
| F14 | Simple trigger limit | 30 s; can't use services that need authorization; doesn't fire in read-only mode or from script edits | https://developers.google.com/apps-script/guides/triggers | "They can't run for longer than 30 seconds." | page last updated 2026-09-03 |
| F15 | Daily quotas by account type | Trigger runtime 90 min/day (consumer) vs 6 h/day (Workspace); URL Fetch 20,000 vs 100,000 calls/day | same as F13 | "Triggers total runtime 90 min / day 6 hr / day" and "URL Fetch calls 20,000 / day 100,000 / day" | page last updated 2026-09-03 |
| F16 | Rhino deprecation announcement | Deprecated 20 Feb 2025; stop date 31 Jan 2026 | https://developers.google.com/apps-script/release-notes | "As of February 20, 2025, the Rhino runtime is deprecated. Scripts running on Rhino will continue to function until January 31, 2026, after which they will no longer execute." | entry 2025-02-20 |
| F17 | Rhino in the migration guide | "deprecated on January 31, 2026" | https://developers.google.com/apps-script/guides/v8-runtime/migration | "The Rhino runtime was deprecated on January 31, 2026. If you have an existing script using the Rhino runtime, you must migrate the script to V8." | page last updated 2026-09-15 |
| F18 | Rhino still documented as switchable | V8 page still describes enabling Rhino | https://developers.google.com/apps-script/guides/v8-runtime | "If your script is using V8 and you need to switch it to use the original Rhino runtime, do the following:" | page last updated 2026-09-03 |
| F19 | Apps Script is a Workspace core service | Generally available 22 Jun 2026 | https://developers.google.com/apps-script/release-notes | "Generally Available: Apps Script is generally available as a core service in Google Workspace, giving it the enterprise-grade data protection, robust administrative controls, and standard technical support that safeguard other core services." | entry 2026-06-22 |
| F20 | Data regions for Apps Script | Generally available 14 Sep 2026; Enterprise Plus and Frontline Plus (storage and processing), Education Standard and Plus (storage only); Rhino not supported | same as F19 | "Scripts running on the legacy Rhino runtime are not supported under strict data region policies; projects must use the V8 runtime." | entry 2026-09-14 |
| F21 | Admin off switch | Blocks scripts, all triggers, custom functions and recorded macros; Marketplace add-ons can still run; on by default | https://knowledge.workspace.google.com/admin/users/access/turn-apps-script-on-or-off-for-users | "Script and trigger executions are blocked. Blocked scripts include web apps, custom functions, and macros recorded in Sheets. Blocked trigger executions include simple triggers and installable triggers." | page last updated 2026-12-02 |
| F22 | Admin control of external domains | Business Plus, Enterprise and Education tiers; URL Fetch can reach any URL by default | https://developers.google.com/apps-script/guides/admin/monitor-use | "By default, scripts can send or fetch data using any URL with URL Fetch Service. As an administrator, you can control which external domains your users can access through Apps Script." | page last updated 2026-11-06 |
| F23 | Granular OAuth consent | Users may grant only some scopes; triggers fail when a scope is missing | https://developers.google.com/apps-script/concepts/scopes | "the trigger execution fails immediately with an "Authorization is required to perform that action." error." | page last updated 2026-09-03 |
| F24 | Libraries | Slow scripts down; versioned deployments; HEAD is for testing | https://developers.google.com/apps-script/guides/libraries | "A script that uses a library doesn't run as quickly as it would if all the code were contained within a single script project." | page last updated 2026-12-01 |
| F25 | clasp current version | 3.4.1, published 2026-08-28; Apache-2.0; `engines.node >=20.0.0` | https://registry.npmjs.org/@google/clasp | registry JSON: `"latest": "3.4.1"`, time `2026-08-28T23:00:58.946Z`, `"node": " >=20.0.0"` | 2026-08-28 |
| F26 | clasp 3 dropped TypeScript | Use a bundler such as Rollup | https://raw.githubusercontent.com/google/clasp/master/README.md | "Clasp no longer transpiles typescript code. For typescript projects, use typescript with a bundler like [Rollup](https://rollupjs.org/) to transform code prior to pushing with clasp." | read 2026-12-03 |
| F27 | clasp's own status | "not an officially supported Google product"; installable as a Claude Code plugin or MCP server | same as F26 | "Note: This is not an officially supported Google product." and "claude mcp add clasp -- npx -y @google/clasp mcp" | read 2026-12-03 |
| F28 | Apps Script phishing (2024) | About 360 emails linking to script.google.com pages | https://blog.checkpoint.com/harmony-email/new-phishing-campaign-exploiting-google-app-scripts-what-organizations-need-to-know/ | (secondary, fetch) "The campaign involves approximately 360 emails written in multiple languages" | 2024-09-19 |
| F29 | Apps Script phishing (2025) | Fake invoice page hosted on script.google.com that harvests credentials | https://cofense.com/blog/behind-the-script-unmasking-phishing-attacks-using-google-apps-script | (secondary, fetch) "they will be redirected to an invoice page hosted on script[.]google[.]com" | 2025-05-29 |
| F30 | Logging incident | Wrong OAuth app IDs logged for time-trigger Sheets edits, Sep 2024 to Mar 2025; fixed 27 Mar 2025; history not corrected | https://developers.google.com/apps-script/release-notes | "a bug caused incorrect OAuth App IDs and App Names to be logged in the Google Admin console." | entry 2025-04-23 |
| F31 | Excel whole-column references | SUM and SUMIF handle them efficiently; SUMPRODUCT and UDFs don't | https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-tips-for-optimizing-performance-obstructions | "Many Excel built-in functions (SUM, SUMIF) calculate whole column references efficiently because they automatically recognize the last used row in the column. However, array calculation functions like SUMPRODUCT either cannot handle whole column references or calculate all the cells in the column." | ms.date 2025-11-11 |
| F32 | TRIMRANGE rollout | All Windows Current Channel and Monthly Enterprise Channel users | https://techcommunity.microsoft.com/blog/excelblog/whats-new-in-excel-march-2025/4387484 | "This feature has rolled out to all Windows CC (Current Channel) and MEC (Monthly Enterprise Channel) users." | 2025-03-25 |
| F33 | TRIMRANGE platform listing | Applies to "Excel for Microsoft 365" only | https://support.microsoft.com/en-us/office/trimrange-function-d7812248-3bc5-4c6b-901c-1afa9564f999 | "Applies To Excel for Microsoft 365" | read 2026-12-03 |
| F34 | Trim reference syntax | `.:.` trims both ends, `:.` trailing, `.:` leading; works on full columns (`A:.A`) | same as F33 | "This pattern can also be applied to full-column or -row references (eg. A:.A)" | read 2026-12-03 |
| F35 | SAEC folded into MEC | From Version 2606 (July 2026); SAEC 2508 supported to 8 Sep 2026 | https://learn.microsoft.com/en-us/microsoft-365-apps/updates/unified-update-channels | "Beginning with the Version 2606 update release in July 2026, Microsoft will unify Semi-Annual Enterprise Channel and Monthly Enterprise Channel into a single enterprise-focused channel for Microsoft 365 Apps." | read 2026-12-03 |
| F36 | Excel regex flavor and platforms | PCRE2; Microsoft 365 on Windows, Mac and web | https://support.microsoft.com/en-us/office/regextest-function-7d38200b-5e5c-4196-b4e6-9bff73afbd31 | "All regular expressions for this function, as well as REGEXEXTRACT and REGEXREPLACE use the PCRE2 'flavor' of regex." | read 2026-12-03 |
| F37 | Regex on Mac | Version 16.93, 14 Jan 2025; XLOOKUP/XMATCH also gained a regex match mode | https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac | "New regular expression worksheet functions: RegexExtract, RegexTest, RegexReplace; Added Regex match mode for XMatch and XLookup." | entry 2025-01-14 |
| F38 | Python in Excel availability | Enterprise/Business: Windows CC 2408+, MEC 2408+, SAEC 2502+; web; Mac CC 16.96+. Not iPad/iPhone/Android | https://support.microsoft.com/en-us/office/python-in-excel-availability-781383e6-86b9-4156-84fb-93e786f7cab0 | "Python in Excel isn't supported for Microsoft 365 subscriptions that are device-based (assigned to a device instead of to a user) or use shared computer activation" | read 2026-12-03 |
| F39 | Python in Excel data handling | Cloud container; no network; no data at rest; reads only referenced cells via `xl()` | https://support.microsoft.com/en-us/office/data-security-and-python-in-excel-33cc88a4-4a87-485e-9ff9-f35958278327 | "The Python code doesn't have network access." and "Data isn't persisted in the Microsoft Cloud." | read 2026-12-03 |
| F40 | Python in Excel admin control | The registry value `PythonFunctionWarnings` = 2 blocks Python (`#BLOCKED!`) | same as F39 | "Use this command to disable all Python functions from running in the opened workbook. Python functions will return the error #BLOCKED!." | read 2026-12-03 |
| F41 | Folding state isn't sequential | A later step can fold after a non-folding step | https://learn.microsoft.com/en-us/power-query/step-folding-indicators | "The diagnostic state isn't sequential. If an indicator shows that the query doesn't fold followed by an indicator that shows it does fold, the query up to that point does fold." | ms.date 2026-08-10 |
| F42 | Folding indicators: Online only | Not in Power BI Desktop or Excel | same as F41 | "The query folding indicators feature is available only for Power Query Online." | ms.date 2026-08-10 |
| F43 | Steps may be reordered; files don't fold | CSV and Excel sources don't fold | https://learn.microsoft.com/en-us/power-query/query-folding-basics | "Sources without a query engine, such as CSV and Excel files, don't support query folding." and "During optimization, the Power Query engine might reorder query steps." | read 2026-12-03 |
| F44 | Privacy levels / Fast Combine | Off by default; ignoring privacy levels doesn't carry over to the Power BI service | https://learn.microsoft.com/en-us/power-query/privacy-levels | "Enabling Fast Combine by selecting Ignore the Privacy levels and potentially improve performance could expose sensitive or confidential data to an unauthorized person." | ms.date 2026-08-10 |
| F45 | Time intelligence recommendation | Calendar-based (preview) recommended over classic | https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-time-intelligence | "We recommend using calendar-based time intelligence (preview) because it provides the best performance and highest range of flexibility to meet any calendar." | read 2026-12-03 |
| F46 | Classic needs a complete, marked date table | Missing dates throw an error | same as F45 | "the date columns used should have no missing dates between the first and last dates. If there are any missing dates between the first and last dates, an error is thrown." | read 2026-12-03 |
| F47 | Power BI Desktop current version | 2.160.1151.0, published 23 Nov 2026 (November 2026 release) | https://www.microsoft.com/en-us/download/details.aspx?id=58494 | (fetch) "Version: 2.160.1151.0" and "Date Published: 11/23/2026" | 2026-11-23 |
| F48 | Power BI Copilot retirements | Standalone Copilot ends by end of Jan 2027; app-scoped Copilot removed Jan 2027 | https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update | "Support for standalone Power BI Copilot on the web, in Teams, and in Power BI mobile is planned to end by the end of January 2027." | ms.date 2026-11-17 |
| F49 | Office Scripts platforms (business) | Excel on the web, Windows 2210+, Mac; OneDrive for Business; connected experiences on | https://learn.microsoft.com/en-us/office/dev/scripts/testing/platform-limits | "Excel on the web, Excel for Windows (Version 2210 or higher), or Excel for Mac." | ms.date 2024-10-24 |
| F50 | Office Scripts Power Automate limits | 1,600 Run script calls per user per day; 120 s synchronous timeout; 5 MB request/response; 5M cells per range | same as F49 | "Each user is limited to 1,600 calls to the Run script action per day." and "There's a 120-second timeout for synchronous Power Automate operations." | ms.date 2024-10-24 |
| F51 | `fetch` fails in flows and from SharePoint | Excel app only | https://learn.microsoft.com/en-us/office/dev/scripts/develop/external-calls | "Calls to external APIs can only be made through the Excel application, not through Power Automate under normal circumstances. External calls are also not supported for scripts stored on a SharePoint site." | ms.date 2026-01-08 |
| F52 | In-editor script scheduling paused | Use a Power Automate flow instead | https://learn.microsoft.com/en-us/office/dev/scripts/overview/excel | "Script scheduling is temporarily disabled within Office Scripts. Existing scheduled scripts will continue to run." | ms.date 2026-02-26 |
| F53 | Office Scripts admin controls moved | To the Cloud Policy service; old admin center settings frozen after 27 Oct 2025 | https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-office-scripts-settings | "After October 27, 2025, admins will no longer be able to make changes to their old settings in the Microsoft 365 admin center." | ms.date 2025-10-10 |
| F54 | Newest Excel requirement set | ExcelApi 1.21: Windows Version 2606 (Build 20131.20090), Mac 16.110.1, web; not on volume-licensed perpetual | https://learn.microsoft.com/en-us/javascript/api/requirement-sets/excel/excel-api-requirement-sets | table row "ExcelApi 1.21 \| Supported \| Version 2606 (Build 20131.20090) \| Not supported \| Version 16.110.1 (26062112)" | ms.date 2026-09-10 |
| F55 | Custom functions support | Not on iPad or volume-licensed Office 2021 and earlier on Windows; shared runtime recommended | https://learn.microsoft.com/en-us/office/dev/add-ins/excel/custom-functions-overview | "Excel custom functions aren't currently supported in Office on iPad or volume-licensed perpetual versions of Office 2021 or earlier on Windows." | ms.date 2026-09-30 |
| F56 | Unified-manifest add-ins: deployment route | Integrated apps portal only | https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-deployment-of-add-ins | "To deploy an add-in that uses the Microsoft 365 unified manifest, you must use the integrated apps portal." | ms.date 2026-03-16 |
| F57 | Excel's fixer for migrated Sheets files | Automatic replacement of some Sheets functions; the rest flagged | https://support.microsoft.com/en-us/excel/fixing-broken-formulas-in-the-migrated-files | "If you proceed with Excel compatibility, Excel will automatically replace a set of incompatible Google Sheets functions with their Excel equivalents." | read 2026-12-03 |
| F58 | Google Macro Converter | VBA to Apps Script; needs Enterprise Plus or Education Plus | https://developers.google.com/apps-script/guides/macro-converter/overview | "You must have a Google Workspace Enterprise Plus account or a Google Workspace for Education Plus account." | page last updated 2026-11-07 |
| F59 | Excel tables and pivots now import into Sheets | Imported as Sheets tables and pivot tables | https://support.google.com/docs/answer/9331167?hl=en | (fetch) "Excel tables will now be imported to Sheets as Sheets tables, which keep your data structures intact. Excel pivot tables can also be imported to Sheets." | read 2026-12-03 |
| F60 | Sheets protection unavailable in Office editing | Must convert to Sheets format first | https://support.google.com/docs/answer/1218656?hl=en | (fetch) "If "Protected sheets and ranges" isn't visible, you're likely in Microsoft Office editing. To use sheets and ranges protection, convert your file to Google Sheets." | read 2026-12-03 |
| F61 | Excel formula length | 8,192 characters; 64 nesting levels; 1,048,576 × 16,384 grid | https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3 | "Length of formula contents 8,192 characters" | read 2026-12-03 |
| F62 | Real spreadsheets audited | 91% of 55 spreadsheets had serious errors ("Core 5" audits); 84% of 163 ("Known 9") | https://panko.com/ssr/Audits.html | "These studies collectively examined 55 spreadsheets. They found important errors in 91% of them." | site © 2014 |
| F63 | Cell error rate in development experiments | 1.1% to 5.6%; 3.2% overall across 547 participants | https://panko.com/ssr/DevelopmentExperiments.html | "For the nine studies that collected data on errors when developers worked alone, the CERs averaged 1.1% to 5.6%." | site © 2014 |
| F64 | How much inspection catches | Single inspectors caught 34% to 69% of errors | https://panko.com/ssr/Audits.html | "in spreadsheet inspection experiments, single inspectors have only caught 34% to 69% of the errors in the spreadsheets they inspected." | site © 2014 |
| F65 | ICAEW structure rule | Separate inputs, calculations and outputs | https://www.icaew.com/-/media/corporate/files/technical/technology/excel-community/financial-modelling-code.ashx | "Segregate inputs (assumptions), calculations and outputs (results), either by using separate worksheets, or demarcated sections on the same worksheet." | © ICAEW 2024 (08/24) |
| F66 | ICAEW hard-coding rule | Avoid fixed values in formulas; low-risk constants allowed | same as F65 | "hardcoding should never be used for values that could foreseeably change during the life of the model" | © ICAEW 2024 |
| F67 | ICAEW checks | Equality checks with a tolerance, plus a master check shown on every sheet | same as F65 | "Display the result of the master check in the frozen pane on all worksheets so that it is clearly visible in all areas of the model." | © ICAEW 2024 |
| F68 | Excel accessibility: sheet names and A1 | Unique sheet names; no blank sheets; text in A1 | https://support.microsoft.com/en-us/office/make-your-excel-documents-accessible-to-people-with-disabilities-6cc05fc5-1314-48b5-8eb3-683e49b3e593 | "Screen readers read sheet names, which provide information about what is found on the worksheet" and "A screen reader starts reading any worksheet from cell A1." | read 2026-12-03 |

## 4. Findings

### 4.1 Google Sheets for workbooks people use (Priority 1)

**Limits.**
- 20 million cells or 100 MB per spreadsheet [F1–F3].
- No column cap appears on Google's current pages. The 18,278 figure (column ZZZ) appears only in older copies of the Drive page quoted on community forums (secondary).
- A cell converted from Excel is removed if it holds more than 50,000 characters [F3].
- **Formula length: not found** in any Google primary source.
- **QUERY:** no size limit was found. The documented pitfall is its type rule: "In case of mixed data types in a single column, the majority data type determines the data type of the column for query purposes. Minority data types are considered null values." (fetch; https://support.google.com/docs/answer/3093343?hl=en). The language is the Google Visualization API Query Language, not SQL.
- **IMPORTRANGE** [F10]:
  - Receives at most 10 MB per request.
  - Each source access counts toward the source's 600-user share limit.
  - A source update makes every open receiving file refresh. It reloads on open and checks hourly.
  - Import-function quotas "are enforced on the creator of the document".
  - Chains and cycles slow everything down; Google recommends aggregating in the source.
  - If a source has "Disable options to download, print, and copy" turned on, new IMPORTRANGE formulas can't read it.

**Named ranges, named functions, LET, LAMBDA, XLOOKUP.**
- All present.
- **Named functions** (Data > Named functions) can be imported from another file. A named function can't share a built-in function's name, must be shorter than 255 characters, and makes every range in its definition absolute (fetch; https://support.google.com/docs/answer/12504534?hl=en).
- **LAMBDA** must be called, as in `LAMBDA(x, x*0.3)(A1)`. Uncalled, it errors. Its helper functions are MAP, REDUCE, BYCOL, BYROW, SCAN and MAKEARRAY (fetch; https://support.google.com/docs/answer/12508718?hl=en).
- **LET** names are case-insensitive, each value is evaluated once, and names scope left to right (fetch; https://support.google.com/docs/answer/13190535?hl=en).
- **XLOOKUP** has `match_mode` 2 (wildcard) and `search_mode` ±2 (binary search). The page's first sentence says "If no match is found, it returns the closest match", which contradicts its own syntax section: the default `missing_value` is `#N/A` and the default `match_mode` is 0 (exact) (fetch; https://support.google.com/docs/answer/12405947?hl=en). A skill should follow the syntax section.
- Detail on named ranges was not gathered.

**Data validation, tables, protection, version history.**
- **Data validation:** dropdowns can come from a list or a range. "Allow multiple selections" works only with the chip display style. Invalid entries are rejected unless the rule is set to "Show a warning" (fetch; https://support.google.com/docs/answer/186103?hl=en).
- **Tables:** typed columns (number, date, dropdown, checkbox, smart chips) with warnings for wrong types, plus table references. Table names follow the same rules as named functions, and spaces become underscores in formulas (fetch; https://support.google.com/docs/answer/14239833?hl=en).
- **Protection** is a guard against mistakes, not a security control [F12]. It can't lock formatting while leaving values editable, and it can't use a password. Hidden sheets are visible to editors, and to viewers who make a copy.
- **Version history:**
  - Browsing earlier versions needs edit access.
  - A spreadsheet takes at most 15 named versions; a document takes 40. The help page's text reads "15 names versions" (sic).
  - Restoring a version clears cell-by-cell edit history for edits made before the restore.
  - Personal accounts can delete version history. (fetch; https://support.google.com/docs/answer/190843?hl=en)

**Connected Sheets.**
- Runs BigQuery queries on the user's behalf, on demand or on a schedule. It needs a Google Cloud project with billing, and BigQuery data can't be changed from Sheets.
- Each access is recorded in Cloud Audit Logs (fetch; https://support.google.com/docs/answer/9702507?hl=en).
- Pivot tables take up to 200,000 rows, and extracts up to 500,000 rows or 5 million cells [F3].

**Gemini in Sheets.**
- Covered in [F5–F9]. The function is `AI()`, with the alias `Gemini()`.
- **What data it sends:** the prompt plus the optional range. It can also use Google Search for real-time answers, and it shows sources.
- **Generation is manual.** An edit to an input marks the cell out of sync rather than recomputing it. Generated content is attributed to the person who clicked Generate in version history.
- **Editions:** at launch, Business Standard and Plus, Enterprise Standard and Plus, the Gemini Education add-ons, and Google AI Pro and Ultra [F8]. The help page now says only "an eligible Google Workspace or Google AI plan" [F5].
- **Data protection:** Workspace commits not to train on customer prompts or content without permission [F9].

**Performance, as documented.**
- Google's own guidance [F11]:
  - Reference data in the same file rather than through IMPORT functions.
  - Prefer closed ranges (`A1:A10`) to open ones (`A:A`).
  - Point volatile functions (TODAY, NOW, RAND, RANDBETWEEN) at one absolute cell.
  - Avoid long chains of references to the previous cell.
- Google's April 2026 release claims large sheets (1M+ cells) open up to 30% faster and filter up to 60% faster [F4].
- **No independent measurement was found.**

### 4.2 Apps Script (Priority 2)

**Runtime.**
- V8 is current. The state of Rhino is contested [C1, F16–F18].
- V8 differences to watch on migration: no `for each`, `getYear` behavior, locale date formatting, and `instanceof` across libraries (https://developers.google.com/apps-script/guides/v8-runtime/migration).
- Apps Script has been a Workspace core service since 22 June 2026 [F19], with data regions since 14 September 2026 [F20].
- The Gemini side panel in the editor became generally available on 16 November 2026 (release notes).
- The Vertex AI advanced service became generally available on 12 January 2026 (release notes).

**Quotas and limits.**
- Execution limits are the same for consumer and Workspace accounts; daily quotas differ [F13, F15].
- Other limits from the same page:
  - Properties: 9 KB per value and 500 KB per store.
  - URL Fetch: 50 MB per response and per POST, 2 KB per URL, 100 headers.
  - 50 new projects a day.
  - 200 versions per script.
- **Trial Workspace accounts** have lower limits until the domain has paid USD 100 cumulatively and 60 days have passed.
- A Gemini Alpha note says add-ons that extend Workspace Studio time out after 2 minutes.

**Triggers.**
- **Simple triggers** [F14]:
  - Only for bound scripts or add-ons.
  - Don't run in read-only mode.
  - Aren't fired by script edits or API calls; `Range.setValue()` doesn't fire `onEdit`.
  - Can't use services that need authorization, can't open other files, and stop after 30 seconds.
- **Installable triggers** (https://developers.google.com/apps-script/guides/triggers/installable):
  - "always run under the account of the person who created them".
  - One account can't see triggers another account installed.
  - Time-driven triggers can fire every minute, but "An add-on can use a time-driven trigger once per hour at most".
  - Time-driven firing times may be randomized within the hour.
  - To change a trigger, delete it and create a new one.
- With granular consent, a trigger fails if the user withheld a scope. Google recommends calling `ScriptApp.requireScopes` when the trigger is installed [F23].

**Advanced services, UrlFetchApp and scopes.**
- **Advanced services** are "thin wrappers" around Google APIs. Each must be enabled in the editor or in `appsscript.json` (`dependencies.enabledAdvancedServices`), and its API enabled in the Cloud project (https://developers.google.com/apps-script/guides/services/advanced).
- **UrlFetchApp** needs the scope `https://www.googleapis.com/auth/script.external_request`. Requests come from Google's IP ranges. `muteHttpExceptions` defaults to false (https://developers.google.com/apps-script/reference/url-fetch/url-fetch-app).
- **URL allowlist** (`urlFetchWhitelist` in the manifest): "optional when you install a test deployment, but is required when you create a versioned deployment" of an add-on. Prefixes must be HTTPS with a non-empty path (https://developers.google.com/apps-script/manifest/allowlist-url).
- **Scopes:** set `oauthScopes` explicitly for published scripts, because "Apps Script sometimes automatically assigns permissive scopes". Granular consent applies to "all Apps Script execution surfaces, including the editor IDE, macros, triggers, web apps, and add-ons" [F23].

**Admin controls.**
- **On/off switch** [F21]: by organizational unit or access group. Changes take up to 24 hours. It is on by default "for all users and guests".
- **What turning it off does:**
  - Blocks executions, including custom functions and recorded macros.
  - Doesn't block Marketplace add-ons. Those are governed by Marketplace install settings.
  - When it is off for some users only, scripts those users own can still be run by others who have it on.
- **Monitoring:** audit logs (Drive log events, document type "Google Script"), and an Apps Script usage report covering 6 months.
- **Other controls:**
  - External-domain allowlists (Business Plus and above) [F22].
  - Monitoring, alerting on and revoking OAuth grants by scope. Needs Enterprise or Education Standard/Plus (https://developers.google.com/apps-script/guides/admin/monitor-restrict-oauth-scopes).
  - Restricting high-risk Gmail and Drive scopes.
  - Killing a single project by deleting its Cloud project.

**Libraries and versioning.**
- A consumer needs view access and the library's script ID.
- Consumers pin a version or use HEAD (development mode).
- Libraries slow execution, and Google says to limit them in Workspace add-ons [F24].
- A method whose name ends in `_` is private.
- Only enumerable globals are visible to consumers.
- Some resources are shared (DriveApp, active spreadsheet); others aren't (script properties).

**clasp.**
- Version, Node requirement and TypeScript change: [F25–F27].
- Commands are now verb-noun (`create-script`, `clone-script`, `list-deployments`, `run-function`).
- `clasp run-function` runs a function remotely.
- Google's guide recommends your own OAuth client in locked-down organizations, and says service accounts are "EXPERIMENTAL/NOT WORKING" in the README.
- Google's guide page contradicts itself on Node: its summary says "Node.js version 4.7.4 or later" but its body says "Node.js version 20.0.0 or later". The registry's `engines` field (`>=20.0.0`) settles it.

**Testing.**
- **Not found:** an official unit-test framework or testing guide from Google for Apps Script.
- What Google documents is test deployments (add-ons, web apps), HEAD deployments for libraries, and `clasp run-function`.
- Third-party options such as QUnitGS2 or bundling with Jest were not researched.

**Security and incidents since 2024.**
- **Phishing:** the incidents found are phishing pages hosted on `script.google.com` (Check Point, September 2024; Cofense, May 2025; both secondary) [F28, F29].
- **Google's own record:** one logging bug [F30].
- **CVE: not found.** No Google security bulletin or CVE for Apps Script itself was found for 2024–2026.
- **Non-Apps Script abuse (secondary):** Google Application Integration (December 2025, TechRepublic) and AppSheet (KnowBe4).

### 4.3 Designing a workbook people use (Priority 3)

**Published guidance.**
- **The ICAEW Financial Modelling Code (2024 edition)** is the clearest primary guidance:
  - Separate inputs, calculations and outputs [F65].
  - Mark input cells with a fill color and/or border, "not just a defined font colour".
  - Avoid hard-coded values except for low-risk constants such as 24 hours or 12 months [F66].
  - Build equality checks with a tolerance, plus a master check shown in the frozen pane of every sheet [F67].
  - Include a user-guide sheet that records key assumptions (Principle 7).
  - Don't hide rows, sheets or white-on-white text.
  - "Use VBA and macros sparingly".
- **The FAST Standard** was not fetched. **Not covered.**

**Measured error rates.**
- **Audits of real spreadsheets (Panko):**
  - The "Core 5" audits found serious errors in 91% of 55 spreadsheets.
  - The wider "Known 9" found errors in 84% of 163 [F62].
- **Development experiments:** cell error rates averaged 1.1% to 5.6%, 3.2% overall across 547 participants [F63].
- **What reduces errors** (Panko's data):
  - Inspection helps but misses a lot: single inspectors caught 34% to 69% of errors, and about 60% in experiments [F64].
  - Group development helped only above pairs. Working alone, the cell error rate was 5.6%; in pairs, 3.8%; in groups of four, 1.9% (Galumpke task) (https://panko.com/ssr/DevelopmentExperiments.html).
  - Static-analysis tools were "extremely disappointing" in one test (Panko and Aurigemma 2010, as summarized on the Audits page).
- **The data are old.** The underlying studies date from 1987 to 2010, and the site is © 2014.
- **Not found:** a controlled study showing that separating inputs, calculations and outputs, or using check cells, reduces error rates. The guidance rests on practice, not on trials.
- **EuSpRIG** (eusprig.org) keeps a horror-story list (newest entry 12 January 2024: a reported $92 million benchmark error at the Norwegian wealth fund, secondary). It held its 2026 conference on 9–10 July 2026 in London. Its paper archive was not mined. **Not covered.**

**Accessibility.**
- Microsoft's Excel guidance [F68]:
  - Give every sheet a unique, descriptive name and delete blank sheets.
  - Put text in A1.
  - Use real header rows.
  - Avoid merged or split cells and blank rows or columns.
  - Use sufficient contrast, and Automatic font color so text survives high-contrast mode.
  - Add alt text.
- On color alone, the page says "A person with a vision disability might miss out on the meaning conveyed by particular colors."
- The same page suggests hiding instruction text in A1 by matching the background color. ICAEW says "Don't hide items using white text colour" (see section 9, contested).
- **Not covered:** Google Sheets' own accessibility guidance.

### 4.4 Excel where it's still used (Priority 4)

- **Where the newer functions exist:**
  - LET: Microsoft 365, web, Excel 2021 and 2024 (Windows and Mac).
  - LAMBDA: Microsoft 365, web, Excel 2024 (Windows and Mac). **Not Excel 2021.**
  - XLOOKUP: Microsoft 365, web, 2021 and 2024. The page states "XLOOKUP is not available in Excel 2016 and Excel 2019", even though its "Applies To" line lists them.
  - Sources: https://support.microsoft.com/en-us/office/let-function-34842dd8-b92b-4d3f-b325-b8b8f9908999, …/lambda-function-bd212d27-1cd1-4321-a34a-ccbf254b8b67, …/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929.
- **Dynamic arrays:** "Spilled array formulas are not supported in Excel tables themselves". A blocked output range gives `#SPILL!`, and older files show the implicit-intersection `@` (https://support.microsoft.com/en-us/office/dynamic-array-formulas-and-spilled-array-behavior-205c6b06-03ba-4151-89a1-87a7eb36e531).
- **TRIMRANGE and trim references:** [F32–F34]. Microsoft gives whole-column references as an alternative with trade-offs [F31]. Trim references are the newer fix for whole-column references in array formulas.
- **Regex:** [F36, F37]. No primary GA date was found for Windows; the Microsoft 365 Insider preview announcement is dated May 2024.
- **Python in Excel** [F38–F40]:
  - Standard compute is included. Premium compute, and manual or partial recalculation, need the paid add-on.
  - Workbooks from the internet don't run Python in Protected View.
  - Each workbook gets its own hypervisor-isolated container.
  - Data isn't used to train Copilot.
  - EU tenants run in the EU.
- **Limits:** 8,192 characters per formula, 64 nesting levels, and a grid of 1,048,576 rows by 16,384 columns [F61].
- **Current builds:** Current Channel Version 2611 (Build 20625.20174), 1 December 2026; Mac 16.115 (Build 26110837), 10 November 2026 (https://learn.microsoft.com/en-us/officeupdates/current-channel, …/release-notes-office-for-mac).

### 4.5 Power Query and DAX (Standard 5)

- **Folding:** [C7, F41–F43]. Where available, use **View Native Query** or **View data source query** to see what is sent; it depends on the connector.
- **Privacy levels:**
  - The levels are None, Private, Organizational and Public.
  - The Data Privacy Firewall's rule: "A partition might either access compatible data sources, or reference other partitions, but not both". Microsoft says this restriction is "now relaxed in certain products" (https://learn.microsoft.com/en-us/power-query/data-privacy-firewall, ms.date 2025-11-07).
  - Fast Combine (ignoring privacy levels) is off by default and is not honored in the Power BI service [F44].
- **Refresh in the Power BI service** (https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data, ms.date 2026-09-18):
  - Shared capacity: 8 scheduled refreshes a day, each finishing within 2 hours.
  - Premium, PPU or Fabric: 48 a day, up to 5 hours each.
  - Scheduled refresh pauses after two months with no visits.
- **Not covered:** refresh behavior in Excel desktop and Excel for the web, and Power Query parameters.
- **DAX:**
  - **Calculated columns** are evaluated row by row at refresh, stored, and grow the model.
  - **Measures** are computed at query time and respond to filters (https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculations-options).
  - **CALCULATE** "Evaluates an expression in a modified filter context". With no filters, it "transitions row context to filter context", and a model measure used in row context does this automatically (https://learn.microsoft.com/en-us/dax/calculate-function-dax, ms.date 2026-06-29).
  - **Time intelligence:** [F45, F46].
  - **Calculation groups** are created in Model view or TMDL view. They need **Discourage implicit measures** turned on, because "calculation items don't apply to implicit measures" (https://learn.microsoft.com/en-us/power-bi/transform-model/calculation-groups).
- **Power BI Desktop:** 2.160.1151.0 (November 2026) [F47].

### 4.6 Office Scripts and add-ins (Standard 6)

- **Office Scripts:**
  - Platforms, limits, `fetch` and scheduling: [F49–F52].
  - Licenses: the business Microsoft 365 plans listed. E1 and F3 can run scripts from Power Automate but have no Power Automate integration inside Excel.
  - Personal and Family plans: preview, through Microsoft 365 Insider.
  - Not on GCC High or above.
  - In Teams, only Teams on the web.
  - ISO strict Open XML workbooks fail with "BadGateway" in flows.
  - Excel on the web needs third-party cookies for the Automate tab.
- **Admin controls** [F53]: three switches, each with a one-group allowlist:
  - who can use Office Scripts;
  - who can share scripts (only inside the organization);
  - who can run scripts in Power Automate.
- **Add-ins:**
  - Requirement sets: [F54]. Office on Windows means Office 2021 or later; R16 recorded that Office 2021 left support on 13 October 2026.
  - Custom functions: [F55]. Custom functions need read/write document permission: `Document.ReadWrite.User` in the unified manifest, or `ReadWriteDocument` in the add-in-only manifest. Read-only causes `#BUSY!`.
  - Deployment: [F56]. The admin center calls the add-in-only manifest "add-in only manifest".

### 4.7 Moving between the two (Standard 7)

- **Sheets to Excel:**
  - Microsoft's compatibility workflow fixes a set of functions automatically and lists the rest. Its own list "is not comprehensive" [F57].
  - Microsoft's suggested rebuilds:
    - QUERY: FILTER, SORT, SUMIFS or a PivotTable.
    - GOOGLEFINANCE: the Stocks data type or Power Query.
    - IMPORTRANGE: no direct equivalent.
  - **AppSheet's help page is stale.** It lists Sheets functions "with no Microsoft Excel equivalents" (https://support.google.com/appsheet/answer/10104397), and that list still includes FILTER, SORT and CONCAT, which Excel now has. Don't treat it as current.
  - **(secondary)** A third-party test from October 2026 reports that Google-only functions arrive as frozen values wrapped in `__xludf.DUMMYFUNCTION` (https://uplifeway.com/productivity/google-sheets-to-excel/).
- **Excel to Sheets:**
  - VBA doesn't run. Recreate it in Apps Script; Google's Macro Converter needs Enterprise Plus or Education Plus [F58].
  - Excel tables and pivot tables now import as Sheets tables and pivots [F59].
  - Protection is unavailable until the file is converted from Office-editing mode [F60].
  - Google advises keeping a file in Excel if it exceeds 20 million cells, uses the Hyperion add-on, or uses rare chart types such as 3D pyramid or pie-of-pie (fetch; https://support.google.com/docs/answer/9331167?hl=en).
- **Not found:** a vendor page on how data-validation rules survive conversion in either direction.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| clasp | Apps Script projects from the terminal | 3.4.1 | 2026-08-28 | `npm install -g @google/clasp` (Node ≥ 20) | `.clasp.json`, `appsscript.json` | https://registry.npmjs.org/@google/clasp |
| @types/google-apps-script | TypeScript types for Apps Script | 2.0.18 | 2026-11-27 | `npm i -D @types/google-apps-script` | `tsconfig.json` | https://registry.npmjs.org/@types/google-apps-script |
| google-api-python-client | Sheets and Drive APIs from Python | 2.202.0 (Apache-2.0, Python ≥ 3.10) | 2026-11-10 | `pip install google-api-python-client` | none | https://pypi.org/pypi/google-api-python-client/json |
| gspread | Sheets from Python (third party, MIT) | 6.2.1 | 2025-05-14 | `pip install gspread` | service-account JSON | https://pypi.org/pypi/gspread/json |
| Yeoman generator for Office Add-ins | Scaffold add-ins, custom functions | generator-office 3.0.4 | 2026-09-23 | `npx --package yo --package generator-office -- yo office` | `manifest.json` or `manifest.xml` | https://registry.npmjs.org/generator-office |
| office-addin-manifest | Validate a manifest | 3.0.1 | 2026-09-24 | `npx office-addin-manifest validate manifest.json` | manifest | https://registry.npmjs.org/office-addin-manifest |
| office-addin-debugging | Sideload and debug | 7.0.1 | 2026-09-24 | `npx office-addin-debugging start manifest.json` | manifest | https://registry.npmjs.org/office-addin-debugging |
| @types/office-js | Office.js types | 1.0.618 | 2026-11-21 | `npm i -D @types/office-js` | `tsconfig.json` | https://registry.npmjs.org/@types/office-js |
| Microsoft 365 Agents Toolkit CLI | Unified-manifest projects | @microsoft/m365agentstoolkit-cli 1.1.19 | 2026-11-05 | `npm i -g @microsoft/m365agentstoolkit-cli` | `m365agents.yml` (not verified) | https://registry.npmjs.org/@microsoft/m365agentstoolkit-cli |
| Power BI Desktop | Model, DAX, Power Query | 2.160.1151.0 | 2026-11-23 (fetch) | Microsoft Store or Download Center | `.pbix`, `.pbip` (TMDL) | https://www.microsoft.com/en-us/download/details.aspx?id=58494 |
| Excel (Microsoft 365) | Current Channel | Version 2611 (Build 20625.20174) | 2026-12-01 | via Microsoft 365 Apps | none | https://learn.microsoft.com/en-us/officeupdates/current-channel |
| Excel for Mac | Current Channel | 16.115 (Build 26110837) | 2026-11-10 | via Microsoft AutoUpdate | none | https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac |

Google Sheets and Apps Script are evergreen services with no version numbers or end-of-support dates. `@microsoft/teamsapp-cli` was last published on 2026-03-27 (3.1.1); the Agents Toolkit CLI above appears to be its successor (inferred from the registry, not confirmed).

## 6. Changing in the next 12 months

- **January 2027: Power BI.** Standalone Copilot (web, Teams, mobile) support ends by the end of January 2027, and app-scoped Copilot is removed in January 2027 [F48].
- **Open: Office Scripts scheduling.** In-editor scheduling is "temporarily disabled", with no end date given [F52].
- **Still preview: calendar-based time intelligence.** It is recommended but still in preview, and no GA date was found [F45].
- **Already happened, but stale material still circulates:**
  - Rhino's stop date (31 January 2026) [F16].
  - The SAEC-to-MEC unification (July 2026; SAEC 2508 supported until 8 September 2026) [F35].
  - The Office Scripts admin move (27 October 2025) [F53].
  - The `Maps.setAuthentication(clientId, signingKey)` sunset in June 2026 (Apps Script release notes, 5 March 2026).
  - The Sheets 20M-cell limit (September 2026) [F1].
- **End of support within 12 months:** none found for these products beyond what R16 recorded. Google services are evergreen, and Microsoft 365 Apps are serviced monthly.

## 7. Common mistakes, including AI coding assistants'

1. **Quoting the 10M-cell or 5M-cell Sheets limit,** or the 18,278-column cap, as current [F1–F3].
2. **Treating `=AI()` as a formula generator,** nesting it in `IF()`, or expecting it to recalculate [F5–F7].
3. **Using `A:A` in Sheets because it is fine in Excel.** Google measures it as slower [F11]. In Excel, `A:A` inside SUMPRODUCT or a UDF is slow [F31]. Use trim references (`A:.A`) in Microsoft 365.
4. **Generating Rhino-only syntax in Apps Script,** such as `for each (… in …)` or `getYear()`, or telling users to switch to `DEPRECATED_ES5` [F16, F17].
5. **Writing an `onEdit` simple trigger that sends email or opens another file.** Simple triggers can't use authorized services. **Expecting `setValue()` to fire `onEdit`** [F14].
6. **Assuming an installable trigger runs as the person who edits.** It runs as its creator [4.2].
7. **Leaving scopes to auto-detection in a published add-on,** or ignoring partial consent in trigger code [F23].
8. **Treating protected ranges or hidden sheets as security** [F12].
9. **Telling users to `clasp push` a `.ts` file.** clasp 3 doesn't transpile TypeScript [F26]. The current README lists verb-noun commands (`create-script`, `clone-script`) while Google's guide still shows `clasp create`; whether the old forms remain as aliases wasn't checked.
10. **Calling `fetch` from an Office Script run by Power Automate,** or hard-coding keys without saying so [F51].
11. **Telling users to schedule an Office Script from the script editor** [F52].
12. **Claiming TRIMRANGE, LAMBDA or regex functions work in Excel 2021 or LTSC.** LAMBDA is 2024+, and TRIMRANGE is Microsoft 365 only [4.4, F33].
13. **Assuming a fold is lost for good after one non-folding step,** or pointing Excel or Power BI Desktop users at folding indicators [F41, F42].
14. **Using classic time-intelligence functions over a date table with gaps,** or not marking the date table [F46].
15. **Using the AppSheet list of "no Excel equivalent" functions as current.** FILTER, SORT and CONCAT exist in Excel now [4.7].
16. **Trusting Google's XLOOKUP summary sentence** ("returns the closest match") over its syntax section [4.1].

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| developers.google.com (Apps Script guides, reference, release notes, Macro Converter) | Text CC BY 4.0; code samples Apache-2.0 (page footer: "licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License") | Yes | Yes | Yes, under Apache-2.0 (compatible) | "Google, Apps Script documentation, CC BY 4.0", with URL and note of changes; keep Apache-2.0 notices on adapted code |
| knowledge.workspace.google.com (Admin help: Apps Script on/off, Gemini privacy hub) | The Apps Script on/off page footer carries the same CC BY 4.0 / Apache-2.0 notice; the privacy hub's footer wasn't read | Yes (on/off page); brief quotes only for the privacy hub | Yes | No code | As above; confirm each page's footer before quoting at length |
| support.google.com (Docs Editors and Drive help) | No open licence seen (pages rate-limited; footer not read); treat as Google Terms of Service, all rights reserved | Brief quotes only | Yes | Formula examples are short facts; rewrite rather than copy | Cite URL and access date |
| workspaceupdates.googleblog.com | No open licence stated; Google copyright | Brief quotes | Yes | No | Cite post URL and date |
| learn.microsoft.com, Office Add-ins and Office Scripts docs | Docs CC BY 4.0; code MIT (`OfficeDev/office-js-docs-pr` and `OfficeDev/office-scripts-docs` LICENSE and LICENSE-CODE) | Yes | Yes | Yes, under MIT (compatible; keep notice) | "Microsoft, Office Add-ins / Office Scripts documentation, CC BY 4.0" with URL |
| learn.microsoft.com, Power Query, Power BI, DAX, Microsoft 365 admin and update docs | Not confirmed: the source repositories weren't publicly readable here; Microsoft Terms of Use apply | Brief quotes | Yes | Short DAX and M snippets only, rewritten | Cite URL and ms.date |
| support.microsoft.com (Excel function, accessibility and Python pages) | Microsoft Terms of Use, all rights reserved | Brief quotes | Yes | Rewrite examples | Cite URL |
| techcommunity.microsoft.com (Excel blog) | Microsoft Terms of Use | Brief quotes | Yes | No | Cite URL and date |
| google/clasp README | Apache-2.0 | Yes | Yes | Yes | Keep Apache-2.0 notice |
| npm and PyPI registry metadata | Facts (versions, dates); not copyrightable expression | Yes | Yes | n/a | Cite registry URL |
| panko.com spreadsheet research | © 2014 Raymond R. Panko, all rights reserved | Brief quotes of figures | Yes | n/a | "Panko, Spreadsheet Research website" with URL |
| ICAEW Financial Modelling Code (2024) | © ICAEW 2024, "All rights reserved. If you want to reproduce or redistribute any of the material in this publication, you should first get ICAEW's permission in writing." | Very brief quotes only | Yes | n/a | Cite ICAEW and the PDF URL; don't reproduce principle text at length |
| eusprig.org | © 2026 EuSpRIG, all rights reserved | Brief | Yes | n/a | Cite URL |
| Check Point, Cofense blogs (secondary) | Vendor copyright | Brief | Yes | n/a | Cite as secondary |
| uplifeway.com conversion test (secondary) | Third-party copyright | Brief | Yes | n/a | Cite as secondary, dated Oct 2026 |

## 9. Not found, contested, not covered

**Contested**
- **Is Rhino actually off?** Release notes (20 February 2025) say Rhino scripts stop executing after 31 January 2026, and the migration guide says it was "deprecated on January 31, 2026". The V8 runtime page (updated 3 September 2026) still tells readers how to enable Rhino. Untested here [F16–F18].
- **Hiding helper text.** Microsoft's Excel accessibility page suggests instruction text in A1 "can match the background color" so only screen readers see it. The ICAEW Code says "Don't hide items using white text colour" and "Don't use hidden worksheets". Google's help, by contrast, suggests hiding "placeholders for calculations used by other sheets" [4.3, F12].
- **Whole-column references.** Google says avoid them. Microsoft says SUM and SUMIF handle them efficiently but array functions don't. These aren't contradictory, because they describe different products, but a cross-product skill must not merge them [F11, F31].
- **Google's XLOOKUP page** contradicts itself on the no-match default [4.1].
- **clasp's Node requirement** is "4.7.4" in Google's page summary and "20.0.0" in the same page's body and in the registry [4.2].

**Not found**
- Google Sheets formula-length limit.
- A current column cap on any Google primary page.
- QUERY size limits.
- TRIMRANGE availability on Mac, web or mobile, from a primary source.
- Windows GA date for Excel regex functions, from a primary source.
- An official Apps Script unit-testing framework or guide.
- Any CVE or Google security bulletin for Apps Script, 2024–2026.
- Controlled evidence that input/calculation/output separation or check cells reduce spreadsheet error rates.
- A vendor page on data-validation behavior when converting between Excel and Sheets.
- A GA date for calendar-based time intelligence.
- Power BI Desktop's version number on a Microsoft Learn page; it came only through a summarizing fetch of the Download Center.

**Not covered (out of room or time)**
- Sheets named ranges in detail, and Sheets accessibility guidance.
- FAST Standard; the EuSpRIG paper archive and any post-2014 error-rate studies.
- Power Query parameters, and Excel-side refresh behavior (desktop and web).
- Excel's LAMBDA helper set and Name Manager details.
- Office JavaScript requirement-set history beyond ExcelApi 1.21.
- Third-party Apps Script testing tools.
- Gemini side-panel formula generation in Sheets, and Copilot or Agent Mode in Excel.
