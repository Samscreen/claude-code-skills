# Office Scripts and add-ins

Read this for automating Excel with Office Scripts and Power Automate, or extending it with an
Office JavaScript add-in: choosing between them and VBA, scripts in flows, `fetch`, scheduling,
admin settings, `context.sync()`, requirement sets, custom functions, manifests and deployment.

TypeScript and JavaScript themselves are `coding`'s `javascript-coding`; VBA and Python in Excel
are `coding`'s `vba-coding`; `.xlsx` from code is `excel-master`'s; Power Query refresh is
`power-query-and-dax`'s; formulas people type are `excel-modeling`'s; Apps Script is
`google-sheets-and-apps-script`'s. COM, VSTO and XLL add-ins aren't covered.

The examples were type-checked against stand-ins, never run in Excel; whoever runs one records
the Excel version and the date here.

## Rules

1. **Pick the tool by what starts it** (table below). A script runs when someone presses Run or
   a flow calls it, and keeps nothing between runs (fact `osa-no-events`); events, a task pane,
   sign-in or a new function need an add-in.
2. **Write scripts for the editor's TypeScript 4.0.3:** no `any`, explicit or implicit, no
   `eval`, and arrow functions only as array callbacks (fact `osa-ts`).
3. **Read once, work locally, write once:** no `getValues()`, `console.log` or `try...catch`
   inside a loop (fact `osa-batching`). In an add-in, `load` what you read and call
   `context.sync()` as seldom as you can, never in a loop (fact `osa-sync`).
4. **Write a script a flow runs as if nobody is watching:** name every sheet and table, never
   the active cell or selection; dates are UTC; refreshes do nothing (fact `osa-flow`). Keep a
   call under 120 seconds and 5 MB, and a user under 1,600 calls a day (fact `osa-limits`).
5. **No `fetch` in a script a flow runs or SharePoint stores:** it fails there (fact
   `osa-fetch`). Call from a flow action and pass the result in. No key goes in a script.
6. **Treat `main`'s signature as the interface:** parameters in, one return value out.
   Changing it means adding the Run script action again (fact `osa-flow`).
7. **Schedule a script with a Power Automate flow.** Scheduling from the editor is "temporarily
   disabled", though one Microsoft page still offers it (fact `osa-scheduling`).
8. **Find the tenant's Office Scripts switches in the Cloud Policy service:** one not moved
   there by October 2025 went back to on (fact `osa-admin`). Scripts need a business license
   and Excel on the web, Windows 2210 or later, or Mac (fact `osa-platforms`).
9. **Gate every add-in API on its requirement set:** the minimum the add-in can't work without
   in the manifest, the rest checked with `Office.context.requirements.isSetSupported`. ExcelApi
   1.21 is the newest; volume-licensed Office 2024 stops at 1.17 (fact `osa-excelapi`).
10. **Give custom functions a shared runtime and read/write permission**
    (`Document.ReadWrite.User`, or `ReadWriteDocument`), or they show `#BUSY!`; not on iPad or
    volume-licensed Office 2021 (fact `osa-functions`). Throw `CustomFunctions.Error`, or Excel
    shows `#VALUE!` (fact `osa-cf-errors`).
11. **Choose the manifest by who runs the add-in.** The unified (JSON) one needs Microsoft 365
    on Windows 2501 or later, Mac 16.103 or later, or the web; perpetual Office or mobile need
    the XML one too (fact `osa-unified`). A unified add-in deploys only through Integrated apps
    (fact `osa-deploy`), which sovereign clouds lack (fact `osa-publish`).
12. **Serve every add-in file over HTTPS** (fact `osa-https`), **raise the manifest's version
    with each change** (fact `osa-publish`), validate it with `office-addin-manifest` (fact
    `osa-tools`), and allow 24 to 72 hours for the ribbon (fact `osa-deploy`).

### Choosing the tool

| The job | Use | Covered by |
|---|---|---|
| Steps repeated in a workbook on the web, Windows or Mac, or a step in a flow | Office Script | This module |
| A function typed in cells, a task pane, ribbon buttons, events, sign-in | Office add-in | This module |
| Desktop work with events, files, COM or other Office apps; no license needed (fact `vba-office-scripts`) | VBA | `vba-coding` |
| Analysis in cells with Python, in Microsoft's cloud (fact `vba-python-excel`) | Python in Excel | `vba-coding` |
| A workbook a program writes or reads, with no Excel running | openpyxl, XlsxWriter | `excel-master` |
| Data imported, shaped and refreshed | Power Query | `power-query-and-dax` |

### A script a flow can run

A flow's HTTP action gets orders, passes them in as JSON, and reads back how many were new.

```typescript
interface Order {
  id: string;
  amount: number;
}

function main(workbook: ExcelScript.Workbook, ordersJson: string): number {
  const table = workbook.getTable("Orders"); // by name: a flow has no active sheet
  const idColumn = table ? table.getColumnByName("Id") : undefined;
  if (!table || !idColumn) {
    throw new Error("The workbook has no Orders table with an Id column");
  }
  const orders: Order[] = JSON.parse(ordersJson);
  const ids = idColumn.getRangeBetweenHeaderAndTotal().getValues(); // one read
  const known = new Set<string>(ids.map((row) => String(row[0])));
  const fresh = orders.filter((order) => !known.has(order.id));
  if (fresh.length > 0) {
    table.addRows(-1, fresh.map((order) => [order.id, order.amount])); // one write
  }
  return fresh.length; // the flow reads this as "result"
}
```

### A custom function that says what's wrong

Only `#VALUE!` and `#N/A` carry a message (fact `osa-cf-errors`).

```typescript
/**
 * The price for a cost and a markup in percent.
 * @customfunction
 */
function price(cost: number, markup: number): number {
  if (markup < 0 || markup > 500) {
    throw new CustomFunctions.Error(
      CustomFunctions.ErrorCode.invalidValue,
      "Markup must be from 0 to 500 percent.",
    );
  }
  return cost * (1 + markup / 100);
}
```

## Mistakes

- **`fetch` in a script built into a flow.** It fails with "fetch is not defined".
- **`getActiveWorksheet()` or `getSelectedRange()` in a flow's script.** One picks the first
  sheet, the other throws.
- **An API key in a script.** Everyone it's shared with can read it.
- **Scheduling a script from the editor,** on the word of an older page or answer.
- **TypeScript newer than 4.0 in a script,** such as `satisfies`, or a `function` callback.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Secrets | A key or password in a script or add-in | `BLOCKER` | A flow connection; rotate it |
| `fetch` in flows | `fetch` in a script a flow runs, or stored on SharePoint | `GAP` | The flow's HTTP action; pass data in |
| Relative references | Active sheet, cell or selection in a flow's script | `GAP` | Names |
| Round trips | `getValues()`, `console.log`, `try` or `context.sync()` in a loop | `GAP` | Read before the loop, write after |
| Requirement sets | An API above the manifest's minimum, unchecked | `GAP` | Declare it, or `isSetSupported` |
| Custom functions | Read-only permission, or no shared runtime | `GAP` | Read/write; a shared runtime |
| Manifest | Unified only for perpetual users; `http://` URLs; version unchanged | `GAP` | Both manifests; HTTPS; raise it |
| Admin settings | Scripts restricted before 2025, nothing in Cloud Policy | `DRIFT` | Set the policies |

## Why

### Scripts for flows, add-ins for people

- **The advice:** a script for a job that runs to the end; an add-in for anything that waits on
  the user, reacts to events or adds functions.
- **The reason:** scripts have no events, state or task pane (fact `osa-no-events`).
- **What others do, and why:** many keep VBA, which reaches the desktop with no license (fact
  `vba-office-scripts`), but it runs neither on the web nor in a flow.
- **What it costs:** two codebases when a job needs a flow and a function.
- **When to choose differently:** a desktop-only team with working macros.

### Fewer round trips

- **The advice:** read a range once, work on the array, write it once.
- **The reason:** talking to the workbook is the commonest cause of a slow script (fact
  `osa-batching`), `sync()` is slow on the web (fact `osa-sync`), and a flow stops a script at
  120 seconds (fact `osa-limits`).
- **What others do, and why:** Apps Script and VBA advice is the same.
- **What it costs:** memory for the array.
- **When to choose differently:** a few cells, once.

### No secret in a script, no `fetch` in a flow

- **The advice:** the flow's HTTP action calls the service; the script reads and writes.
- **The reason:** `fetch` fails in flows and from SharePoint, and a script can't sign in or
  store a key (fact `osa-fetch`), so a key in one is in plain text.
- **What others do, and why:** some `fetch` from scripts run by hand, until one joins a flow.
- **What it costs:** a flow step and its connection.
- **When to choose differently:** a public API with no key, from a script run by hand.

### Requirement sets and two manifests

- **The advice:** check each API's set; ship both manifests until every user can take the
  unified one.
- **The reason:** a set the client lacks hides the add-in or breaks a call (fact
  `osa-excelapi`), and perpetual Office can't install a unified add-in (fact `osa-unified`).
- **What others do, and why:** some support current Microsoft 365 alone, which is simpler.
- **What it costs:** two manifests to keep in step.
- **When to choose differently:** a tenant where everyone runs it.

## Facts

Limits, versions and dates, each named elsewhere in this module by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `osa-platforms` | Web, Windows 2210+, Mac; business licenses | [Platform limits](https://learn.microsoft.com/en-us/office/dev/scripts/testing/platform-limits) | "Excel on the web, Excel for Windows (Version 2210 or higher), or Excel for Mac." | 2026-12-03 | 2027-06-03 |
| `osa-limits` | 1,600 calls a day; 120 seconds; 5 MB | [Platform limits](https://learn.microsoft.com/en-us/office/dev/scripts/testing/platform-limits) | "1,600 calls to the Run script action per day" and "120-second timeout" and "limited to 5MB" | 2026-12-03 | 2027-06-03 |
| `osa-fetch` | No `fetch` in flows or from SharePoint; no sign-in | [External calls](https://learn.microsoft.com/en-us/office/dev/scripts/develop/external-calls) | "not through Power Automate" and "scripts stored on a SharePoint site" and "no way to sign in" | 2026-12-03 | 2027-06-03 |
| `osa-scheduling` | Editor scheduling paused; another page offers it | [Overview](https://learn.microsoft.com/en-us/office/dev/scripts/overview/excel), [Flows](https://learn.microsoft.com/en-us/office/dev/scripts/develop/power-automate-integration) | "Script scheduling is temporarily disabled" and "Use the Script scheduling feature." | 2026-12-03 | 2027-03-03 |
| `osa-admin` | Cloud Policy; two deadlines; unmoved settings reset to on | [Settings](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-office-scripts-settings) | "After October 27, 2025" and "before October 20, 2025" and "set to the default value of enabled" | 2026-12-03 | 2027-06-03 |
| `osa-ts` | TypeScript 4.0.3; no `any` or `eval`; arrow callbacks | [Restrictions](https://learn.microsoft.com/en-us/office/dev/scripts/develop/typescript-restrictions) | "TypeScript version 4.0.3" and "implicit any are not allowed" and "eval function is not supported" and "can only use arrow functions" | 2026-12-03 | 2027-06-03 |
| `osa-flow` | Absolute references, UTC, no refresh, new action for a new signature | [Flow troubleshooting](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting) | "use absolute references" and "always uses UTC" and "do nothing when called in a flow" and "Remove the old connector" | 2026-12-03 | 2027-06-03 |
| `osa-no-events` | No events, state or task pane | [Scripts and add-ins](https://learn.microsoft.com/en-us/office/dev/scripts/resources/add-ins-differences) | "do not support workbook-level events" and "don't maintain an internal state" and "not the task pane" | 2026-12-03 | 2027-06-03 |
| `osa-batching` | Round trips slow scripts | [Performance](https://learn.microsoft.com/en-us/office/dev/scripts/develop/web-client-performance) | "excessive communication with the workbook" and "try...catch blocks in or surrounding loops" | 2026-12-03 | 2027-06-03 |
| `osa-sync` | Load before reading; few `sync()` calls | [API model](https://learn.microsoft.com/en-us/office/dev/add-ins/develop/application-specific-api-model) | "explicitly load the properties" and "minimize the number of calls to sync()" | 2026-12-03 | 2027-06-03 |
| `osa-excelapi` | ExcelApi 1.21 from Windows 2606; volume-licensed 2024 to 1.17 | [Requirement sets](https://learn.microsoft.com/en-us/javascript/api/requirement-sets/excel/excel-api-requirement-sets) | "ExcelApi 1.21 Supported Version 2606" and "Office 2024: Version 2302" | 2026-12-03 | 2027-03-03 |
| `osa-functions` | Not iPad or volume-licensed 2021; read-only gives `#BUSY!`; shared runtime | [Custom functions](https://learn.microsoft.com/en-us/office/dev/add-ins/excel/custom-functions-overview) | "Office on iPad or volume-licensed perpetual versions of Office 2021" and "returning the #BUSY! error" and "always use a shared runtime" | 2026-12-03 | 2027-06-03 |
| `osa-cf-errors` | Unhandled is `#VALUE!`; two codes take a message | [Errors](https://learn.microsoft.com/en-us/office/dev/add-ins/excel/custom-functions-errors) | "returns #VALUE! for unhandled errors" and "with the #VALUE! and #N/A errors" | 2026-12-03 | 2027-06-03 |
| `osa-unified` | Windows 2501+, Mac 16.103+; no perpetual Office | [Unified manifest](https://learn.microsoft.com/en-us/office/dev/add-ins/develop/unified-manifest-overview) | "Version 2501 (18407.20002) or later" and "Version 16.103 (25101427) or later" and "Office on Windows (perpetual versions) No" | 2026-12-03 | 2027-03-03 |
| `osa-deploy` | Integrated apps only; 24 to 72 hours | [Deployment](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-deployment-of-add-ins) | "you must use the integrated apps portal" and "24-72 hours to appear on the ribbon" | 2026-12-03 | 2027-06-03 |
| `osa-publish` | Raise the version; no Integrated apps in sovereign clouds | [Publish](https://learn.microsoft.com/en-us/office/dev/add-ins/publish/publish) | "raise the version number of the manifest" and "sovereign or government clouds don't have access" | 2026-12-03 | 2027-06-03 |
| `osa-https` | HTTPS on the web and in the Marketplace | [Manifests](https://learn.microsoft.com/en-us/office/dev/add-ins/develop/add-in-manifests) | "it must be SSL-secured" | 2026-12-03 | 2027-06-03 |
| `osa-tools` | generator-office 3.0.4, Node.js 20.12+; office-addin-manifest 3.0.1 | [generator-office](https://registry.npmjs.org/generator-office), [office-addin-manifest](https://registry.npmjs.org/office-addin-manifest) | "\"latest\":\"3.0.4\"" and "\"node\":\">=20.12.0\"" and "\"latest\":\"3.0.1\"" | 2026-12-03 | 2027-03-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Office Scripts](https://learn.microsoft.com/en-us/office/dev/scripts/) and [Office Add-ins](https://learn.microsoft.com/en-us/office/dev/add-ins/) docs | Scripts, flows, add-ins, manifests | CC BY 4.0, code MIT (Microsoft): short quotes; examples our own |
| [Requirement sets](https://learn.microsoft.com/en-us/javascript/api/requirement-sets/excel/excel-api-requirement-sets), [admin docs](https://learn.microsoft.com/en-us/microsoft-365/admin/) | ExcelApi, settings, deployment | Microsoft terms: own words, short quotes |
| [npm registry](https://registry.npmjs.org/) | Tool versions | Facts |
