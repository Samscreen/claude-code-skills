# Epicor data loads, reports and job costs

Read this for Epicor Kinetic in Epicor's public cloud: loading and correcting data in bulk, the job
traveler and other forms, quoted against actual job cost, the monthly update test, attachments and
the configurator.

BPMs, BAQs, Functions and REST are `epicor-kinetic`'s; parts, revisions, methods and what a job
copies are `epicor-engineering-data`'s; refreshing Excel from data is `power-query-and-dax`'s.
Epicor's help is for customers, so this rests on the user forum, and each fact's Source says whether
staff or a user said it. Anything not named here wasn't confirmed: say so, and give the check to
run.

## Rules

### Loading and correcting data

1. **Pick the tool by who repeats the work.** The Data Management Tool (DMT) suits one trained
   person's one-time load; an updatable BAQ, users who change the same few fields every week; a
   Function or REST, another program.
2. **Before promising DMT, check** that its module is licensed and enabled, the user's DMT box is
   on, and the Power Tools client is installed (fact `edr-dmt-license`).
3. **Load parents before children:** codes, customers and suppliers, then part, part site,
   warehouse, revision, operations, materials. A material whose part doesn't exist goes in as a
   buy-direct line, and a failed row can leave its revision checked out (fact `edr-dmt-order`).
4. **The undo is a file you make first.** DMT has none (fact `edr-dmt-undo`). Export every column of
   the rows you'll touch, because one user lost a field the file never named. A cost adjustment
   posts at once and can't be reversed (fact `edr-dmt-cost`).
5. **A shorter bill deletes nothing.** Material lines missing from the file stay on the method (fact
   `edr-dmt-dropped`), so delete them by name.
6. **Rehearse the whole file in Pilot:** ten rows, then all, then compare counts and a sample with a
   BAQ. A refresh copies Live over Pilot, never back (fact `edr-refresh`), so the file runs twice.

### The traveler and other forms

7. **A new field needs three edits:** the report data definition (RDD), the report file's dataset
   query, and its field list (fact `edr-rdl-field`).
8. **Copy the style, and give each copy its own path under `CustomReports`.** Two styles on one path
   overwrite each other, and an old version can come back (fact `edr-path`), so keep every report
   file in version control.
9. **A copied RDD goes stale.** Epicor's print program can expect a column the copy lacks, and the
   form fails (fact `edr-rdd-copy`). After each update, compare it with the base and add what's new.
10. **Printing drawings with the traveler takes Advanced Print Routing, licensed apart, and ECM.**
    It printed PDFs only for one user, so a DXF burn file needs another route. Its rules are edited
    in Power Tools, not the browser (fact `edr-apr`).
11. **A barcode font doesn't make a barcode.** The cloud's report servers have a Code 128 font, but
    the text needs start, stop and check characters made for that font (fact `edr-barcode`). Scan a
    printed copy.
12. **Edge Agent isn't required:** the printer icon uses it, print preview doesn't (fact
    `edr-agent`).

### Quoted against actual cost

13. **Estimated labor uses the resource's or resource group's rate,** or the operation's own if it
    has one (fact `edr-est-rate`). It's fixed when the job is made. To refresh an unstarted job,
    delete its details and get them again (fact `edr-est-when`).
14. **Actual labor depends on the operation's labor entry method.** *Time and Quantity* uses the
    employee's rate, and a new rate never reprices hours already posted (fact `edr-act-rate`).
    Quantity only and backflush use the resource group's, and an employee with no rate can post free
    labor (fact `edr-act-qty`).
15. **Burden hours are a setting.** The resource group's *Burden = Labor* and *Split Burden* boxes
    cover clocked labor only, and the estimate multiplies labor by crew size but not burden (fact
    `edr-burden`).
16. **A cost is final once the job is closed and COS/WIP is captured.** Before that, actual unit
    cost is cost to date over pieces finished. Shipping straight from a job never updates average
    cost (fact `edr-final`).
17. **Quote costs pass to the job, not the order,** and a resource can carry a different rate for
    quoting (fact `edr-quote`). Compare quote with estimate first, then estimate with actual.

### Attachments and the configurator

18. **Store cloud attachments in SharePoint or ECM,** which open without Edge Agent. To move, keep
    the folders and change the paths with DMT (fact `edr-att-native`). Changing a job's part or
    revision replaces its attachments, hand-added ones too (fact `edr-att-replace`).
19. **Kinetic's configurator isn't being withdrawn,** staff said in 2023 (fact `edr-config`). Export
    it before each change. Epicor CPQ is a separate product.

### The monthly update

Tenants on the continuous track have two months to take each release; Flex, Life Sciences, Enterprise
and Government Cloud tenants aren't on it (fact `edr-window`). They, and anyone who stayed on 2026.100,
are on the maintenance track, which still gets fixes monthly (fact `edr-maintenance`): test those too. New features began with 2026.103, and
2026.104 was to be the first required one (fact `edr-first`). Production updates to 104 and 105 were
then postponed, and 2027.100 has no date (fact `edr-postponed`), so read both versions in the Cloud
Management Portal. Test in Pilot:

1. **Money and paper:** quote, order, job, traveler, pack slip, invoice, purchase order, check.
2. **Every copied form,** its barcode scanned and its routed copies printed.
3. **MRP and scheduling** on three known jobs.
4. **Labor** on one job of each entry method, with the cost read back.
5. **BPMs, Functions and integrations,** file paths included.
6. **One attachment of each type,** on a shop floor computer.
7. **The menu:** new items arrive unsecured (fact `edr-menu`).

### Confirm in your own system

| Question | How to check |
|---|---|
| Which rate does actual labor take? | In Pilot, post an hour by each entry method and read the rate on its `LaborDtl` row; repeat at a zero rate |
| Does the quote's method reach the job? | Make one job from a quote line; read `QuoteNum` and `QuoteLine` on `JobHead` |
| Is there a read-only database? | Ask Epicor: it's sold separately (fact `edr-readonly`) |
| Will Epicor restore after a bad load? | No source found says so: ask before the load |

## Mistakes

- **Saying the resource group sets actual labor cost,** or that the employee always does.
- **Calling Edge Agent required.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Bulk loads | A Live load with no export of the old rows, or no Pilot run | `BLOCKER` | Do both first |
| Report paths | Styles sharing a path, or outside `CustomReports` | `GAP` | One path each |
| Employee rates | Active employees with a zero labor rate | `GAP` | Set them, adjust open jobs |
| Update test | No written list | `DRIFT` | Use the list above |

## Why

### The export before the load

- **The advice:** save whole rows first, and prove the file in Pilot.
- **The reason:** a cloud customer can't restore a backup at will.
- **What it costs:** a Pilot refresh, and running the file twice.
- **When to choose differently:** type a handful of rows.

### Rates before variances

- **The advice:** learn which rate and hours each side used before discussing a variance.
- **The reason:** estimate and actual draw on different records.
- **What it costs:** one Pilot job for each entry method.
- **When to choose differently:** no one acts on job variances.

## Facts

*Staff* is a poster whose forum profile says Epicor; *Forum* is a user.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `edr-dmt-license` | DMT is a licensed module since 2023.1 | Forum: [license](https://www.epiusers.help/t/103999), [module](https://www.epiusers.help/t/103999/13), [client](https://www.epiusers.help/t/103947) | "the standalone DMT license is fully depreciated", "enable DMT on the User Account", "module is both licensed and enabled" and "included in the Power Tools Client" | 2026-12-26 | 2027-06-26 |
| `edr-dmt-order` | Load order and its two traps | Forum: [one](https://www.epiusers.help/t/41666), [two](https://www.epiusers.help/t/117820/6) | "Part master first, part plant details, part warehouse, part revision", "they get left in your eco group" and "Epicor will mark it as a Buy Direct part" | 2026-12-26 | 2027-12-26 |
| `edr-dmt-undo` | No undo; a field not named was overwritten | [Forum](https://www.epiusers.help/t/77783) | "undo button" and "it overwrote data in a field" | 2026-12-26 | 2027-12-26 |
| `edr-dmt-cost` | Cost adjustments can't be reversed | [Staff](https://www.epiusers.help/t/113573) | "I am fairly sure that there is no way to reverse this" | 2026-12-26 | 2027-12-26 |
| `edr-dmt-dropped` | Dropped material lines stay | [Forum](https://www.epiusers.help/t/53493) | "only the Material Sequences remaining get updated" | 2026-12-26 | 2027-12-26 |
| `edr-refresh` | Refresh goes one way | [Forum](https://www.epiusers.help/t/132534) | "You cannot copy Pilot to Live from CMP" | 2026-12-26 | 2027-06-26 |
| `edr-rdl-field` | A field is added in three places | [Forum](https://www.epiusers.help/t/134405) | "add them to your dataset query AND add them as query fields" | 2026-12-26 | 2027-06-26 |
| `edr-path` | One path for each style, under `CustomReports` | Forum: [one](https://www.epiusers.help/t/102783), [two](https://www.epiusers.help/t/131163) | "you are just overwriting the files", "it will get overwritten or deleted" and "it reverts back to the old version" | 2026-12-26 | 2027-06-26 |
| `edr-rdd-copy` | A copied RDD isn't updated | [Forum](https://www.epiusers.help/t/136154) | "since the C# program expects these new columns to exist it blows up" | 2026-12-26 | 2027-06-26 |
| `edr-apr` | Print routing: 2017 license, 2026-04 designer | Forum: [license](https://www.epiusers.help/t/38452), [ECM](https://www.epiusers.help/t/90087), [PDFs](https://www.epiusers.help/t/122793), [designer](https://www.epiusers.help/t/134122) | "There is a license needed for Print Routing", "gets the drawing from ECM", "it will only print the job traveler and PDFs" and "SSRS Breaking/Routing is in Power Tools." | 2026-12-26 | 2027-04-26 |
| `edr-barcode` | Code 128 in the cloud, 2024-08 | Forum: [font](https://www.epiusers.help/t/117725), [encoding](https://www.epiusers.help/t/117725/36) | "Code 128 is installed on the Cloud SSRS Servers" and "the characters used for start, end, switch" | 2026-12-26 | 2027-06-26 |
| `edr-agent` | What Edge Agent is for, 2026-01 | [Staff](https://www.epiusers.help/t/131097), [forum](https://www.epiusers.help/t/131097/20) | "the edge agent is NOT required at all once you are in the browser" and "Printer icon - Requires local EA installed" | 2026-12-26 | 2027-04-26 |
| `edr-est-rate` | An operation's own rate wins | [Epicor's guide, on the forum](https://www.epiusers.help/t/124199) | "this value is used instead of the resource or resource group rate" | 2026-12-26 | 2027-12-26 |
| `edr-est-when` | Estimates are fixed at job creation, and refreshed by hand | Forum: [one](https://www.epiusers.help/t/137322), [two](https://www.epiusers.help/t/87892/16) | "Estimated unit costs are captured when the job is created" and "Delete all in the ASM 0 tree then get details will work" | 2026-12-26 | 2027-12-26 |
| `edr-act-rate` | Actual labor is at the employee's rate on the day | Forum: [rate](https://www.epiusers.help/t/135440), [day](https://www.epiusers.help/t/110817) | "the actual job costing comes from the employee labor rates" and "before the rate changes will use the old rates" | 2026-12-26 | 2027-12-26 |
| `edr-act-qty` | But not for quantity only or backflush; labor posted at zero | Forum: [quantity](https://www.epiusers.help/t/135440), [backflush](https://www.epiusers.help/t/117815/25), [zero](https://www.epiusers.help/t/117815) | "it is the resource group Setup and Production rates that are used", "Labor is backflushed at the cost on the resource group" and "the labor rate and cost is zero" | 2026-12-26 | 2027-12-26 |
| `edr-burden` | Burden boxes cover clocked labor; estimates skip crew size | [Epicor's help, on the forum](https://www.epiusers.help/t/136874), [forum](https://www.epiusers.help/t/67207) | "this option applies only to entered in the Data Collection module" and "but not when estimating the burden" | 2026-12-26 | 2027-12-26 |
| `edr-final` | Closing and capture; unit cost before then | Forum: [closing](https://www.epiusers.help/t/72827/11), [capture](https://www.epiusers.help/t/137322), [open job](https://www.epiusers.help/t/84025), [average](https://www.epiusers.help/t/74699) | "forces any remaining costs in WIP to go to a variance account", "when you close a job and capture COS/WIP", "divided by the quantity completed" and "Average cost is only calculated when material goes to stock" | 2026-12-26 | 2027-12-26 |
| `edr-quote` | Quote costs go to the job; quoting rates differ | [Forum](https://www.epiusers.help/t/120027) | "Costs are not brought from the quote to the sales order" and "you can have different rates for quoting" | 2026-12-26 | 2027-12-26 |
| `edr-att-native` | SharePoint and ECM need no agent; how one user moved | Forum: [one](https://www.epiusers.help/t/129462), [two](https://www.epiusers.help/t/131408) | "will not require the Edge Client" and "DMT to replace the file server path" | 2026-12-26 | 2027-06-26 |
| `edr-att-replace` | A changed job loses its attachments | [Forum](https://www.epiusers.help/t/113876) | "the entire set of attachments get replaced" | 2026-12-26 | 2027-12-26 |
| `edr-config` | No plan to retire the configurator, 2023-07 | [Staff](https://www.epiusers.help/t/104896) | "no plans, written or otherwise to deprecate" | 2026-12-26 | 2027-04-26 |
| `edr-window` | Two months for each release, on the monthly track | Staff: [window](https://www.epiusers.help/t/134486/67), [track](https://www.epiusers.help/t/134486/369) | "you have 2 months to upgrade pilot/production on your own cadence" and "unless they have a flex subscription or are Life Sciences, Enterprise Cloud, or Gov Cloud" | 2026-12-26 | 2027-03-26 |
| `edr-maintenance` | The maintenance track is patched monthly | [Staff](https://www.epiusers.help/t/134486/359) | "You receive monthly patches with bug fixes. This includes Flex customers." | 2026-12-26 | 2027-03-26 |
| `edr-first` | First release with new features; first required one | [Staff](https://www.epiusers.help/t/134486/161), [forum, relaying Epicor](https://www.epiusers.help/t/137560) | "ship new features until 2026.103" and "104 will be the first" | 2026-12-26 | 2027-06-26 |
| `edr-postponed` | 104 postponed 2026-11-05, 105 on 2026-12-11; 2027.100 has no date | Forum, quoting Epicor: [104](https://www.epiusers.help/t/138335), [2027.100](https://www.epiusers.help/t/139216); [staff](https://www.epiusers.help/t/134486/359) | "Production update window: TBD", "There are not yet any official date" and "We are postponing that automatic update." | 2026-12-26 | 2027-02-26 |
| `edr-menu` | New menu items are open | [Forum](https://www.epiusers.help/t/115535) | "they are not secured by default" | 2026-12-26 | 2027-06-26 |
| `edr-readonly` | A read-only database, sold separately | [Forum](https://www.epiusers.help/t/132534) | "you can buy a read only copy of your production database" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Epicor User Help Forum](https://www.epiusers.help/) | Everything | Each poster's, no open license found: our own words, short quotes |
| Epicor's customer help | Not used. Ask for its Job Costing Technical Reference Guide | Customers only |
