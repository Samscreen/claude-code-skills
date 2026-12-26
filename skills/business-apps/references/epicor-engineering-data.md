# Epicor engineering data

Read this for Epicor Kinetic as the engineering system of record: parts, revisions, methods,
alternates, ECO groups, drawing numbers, attachments, what a job copies, and what a CAD or nesting
program must write.

BPMs, BAQs, Functions and REST are `epicor-kinetic`'s; bulk loads, reports and job costs are
`epicor-data-and-reports`'s; drawing and flat pattern files are `solidworks-automation`'s. Epicor's
help is for customers, so most of this rests on the user forum, and each fact's Source says whether
Epicor, its staff or a user said it. A field, menu or method not named here wasn't confirmed: say
so, and give the reader the check to run.

## Rules

1. **Join method tables on the whole key.** `PartRev`, `PartMtl`, `PartOpr` and `PartOpDtl` share
   `Company`, `PartNum`, `RevisionNum` and `AltMethod`; `PartMtl.RelatedOperation` points to
   `PartOpr.OprSeq` (fact `eed-key`). Leave out `AltMethod`, blank for the main method, and each
   alternate multiplies the rows.
2. **A revision says what is made; an alternate method says how** (fact `eed-alt`). A change to
   fit, form or function is never an alternate. Each site making the part needs its own alternate,
   and MRP uses it only where the part's site record names it as the primary one.
3. **Keep one approved revision per effective date.** A job gets the approved revision with the
   latest effective date on or before the date needed, whatever its letter (fact `eed-rev-pick`).
   With the part's *Use Part Rev* box on, MRP does this even when the sales order names another
   revision (fact `eed-use-rev`). No source found says which wins when two share a date.
4. **A material line names a part, not its revision,** unless the company licenses planning by
   revision (fact `eed-rev-license`). Without it, a component that no longer interchanges takes a
   new part number.
5. **Prove how a subassembly behaves.** Users say Pull as Assembly builds it inside the parent
   job, Plan as Assembly in a linked job, and neither draws it from stock; the data dictionary
   text disagrees (fact `eed-pull`). Make one job of each kind in Pilot.
6. **A phantom vanishes into its parent.** Its materials and operations move up, and the job never
   names it; the site record's phantom box is the one that counts (fact `eed-phantom`). Don't use
   one for a part you stock, nest or inspect.
7. **Change a method only through an ECO group** in the Engineering Workbench (fact `eed-eco`):
   check out, edit, approve, check in. Approving isn't checking in. `ECORev`, `ECOOpr` and `ECOMtl`
   hold the edit in progress and keep old rows, so report from the `Part` tables (fact
   `eed-eco-rows`). The group's name isn't the ECO number, which is a field on the revision.
8. **A job is a snapshot.** Get Details copies the method as it stands that day, and later changes
   reach no existing job (fact `eed-snapshot`). At each release decide on every open job: finish
   as is, rework, or pull details again.
9. **Pulling details again replaces the job's own edits.** Un-engineer the job, delete its details,
   set the revision, get details, engineer, schedule, release. A company setting can lock engineered
   jobs (fact `eed-uplift`). Don't do it once labor or material is posted.
10. **Keep the drawing number in `DrawNum`,** on `PartRev`, `JobHead` and `JobAsmbl`. Its label
    varies by screen (fact `eed-draw`), and its length must be confirmed (fact `eed-lengths`).
11. **Attach the drawing to the revision, not the part.** The job gets it with the details, and each
    new revision needs its own (fact `eed-att-rev`). Changing the part or revision on a job replaces
    its attachments, hand-added ones too (fact `edr-att-replace`). A part's attachment is copied
    onto each method that uses the part, and isn't updated there (fact `eed-att-part`).
12. **In Epicor's cloud, don't plan on a server file share.** The listed stores are SharePoint, ECM,
    Google Drive and Dropbox (fact `eed-att-cloud`). SharePoint and ECM files open in the browser
    without Epicor's Edge Agent (fact `edr-att-native`); files on a local or network drive may need
    it (fact `eed-att-agent`). Try one on a shop floor computer.

### What an integration writes, in order

Users report this order (fact `eed-order`). Work from the lowest parts up, and trace the screen to
confirm each call on your release.

1. **Compare:** list new parts, changed lines and values too long, and stop for a person.
2. **Part, then revision,** through `Erp.BO.PartSvc`, unapproved.
3. **ECO group, then `CheckOut`,** through `Erp.BO.EngWorkBenchSvc`, with a group for each release.
4. **Operations, their resources, then materials,** so a material can name its operation. Update by
   key, so a rerun adds nothing (fact `eed-updateext`), and delete dropped lines.
5. **The drawing,** on the revision while it's checked out.
6. **Approve every alternate, then check in.** In server code, use a new service instance for the
   check in (fact `eed-checkin`).
7. **Read back** the `Part` tables, compare them with the source, and list open jobs on the old
   revision.

A nesting program reads released jobs, not the part's method. It returns material through
`Erp.BO.IssueReturnSvc` (fact `eed-issue`). The labor calls weren't checked: trace them.

### Open jobs with a later approved revision

Build this as a BAQ. It lists each later revision, a row apiece: one not yet in effect on the date the
job is needed doesn't put it behind. The job's header alone misses subassemblies. A method edited without a new
revision won't show, nor will a revision that isn't in `PartRev`.

<!-- example: unchecked, its logic ran on made-up tables in SQLite, not on Kinetic -->
```sql
SELECT a.JobNum, a.AssemblySeq, a.PartNum, a.RevisionNum, n.RevisionNum AS LaterRev, n.EffectiveDate
FROM Erp.JobHead h
JOIN Erp.JobAsmbl a ON a.Company = h.Company AND a.JobNum = h.JobNum
JOIN Erp.PartRev u ON u.Company = a.Company AND u.PartNum = a.PartNum
  AND u.RevisionNum = a.RevisionNum AND u.AltMethod = ''
JOIN Erp.PartRev n ON n.Company = u.Company AND n.PartNum = u.PartNum AND n.AltMethod = ''
  AND n.Approved = 1 AND n.EffectiveDate > u.EffectiveDate
WHERE h.JobClosed = 0 AND h.JobComplete = 0  -- complete: production is done (fact eed-complete)
```

### Confirm in your own system

| Question | How to check |
|---|---|
| Does a field exist, and how long is it? | Data Dictionary Viewer, or a BAQ on `Ice.ZDataField` (fact `eed-dict`); then save a value one character too long in Pilot |
| What does a method take? | The REST help page on your server, and a trace of the screen |
| Is tracking by revision licensed? | Look for it on the part, then ask Epicor |
| Do attachments reach the job? | One Pilot job, and a BAQ on `Ice.XFileAttch` (fact `eed-att-table`) |

## Mistakes

- **Writing to `PartMtl` or `PartOpr`,** or reporting from `ECOMtl` and `ECOOpr`.
- **Sorting revisions by letter** to find the current one.
- **Expecting released jobs to follow a new revision.**
- **Giving `DrawNum` a length from memory:** users report both 20 and 25.
- **One file name reused for every revision,** so old jobs open the new drawing.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Write path | Method changes that skip the workbench service | `BLOCKER` | Use the ECO group sequence |
| Joins | A method BAQ without `RevisionNum` and `AltMethod` | `BLOCKER` | Join the whole key |
| Lengths | An integration that cuts a value to fit | `BLOCKER` | Reject it, and name the field |
| Approval | Two approved revisions with one effective date | `GAP` | Unapprove the old one |
| Open jobs | No list of jobs on the old revision at release | `GAP` | List them, and record each decision |
| Drawings | Drawings on parts, not revisions | `GAP` | Move them; test one job |
| Stuck changes | Revisions checked out for weeks | `DRIFT` | Check in, or undo the checkout |

## Why

### The workbench, not the tables

- **The advice:** write methods through `EngWorkBenchSvc`, with a group for each release.
- **The reason:** check in is what turns the edit into the method (fact `eed-eco-rows`).
- **What others do, and why:** some reuse one group for years, to save a step. Others buy CADLink,
  which Epicor sells for pushing CAD bills into Kinetic (fact `eed-cadlink`).
- **What it costs:** more calls, and a failure can leave a part checked out.
- **When to choose differently:** a one-off can have its method typed on the job.

### Jobs as snapshots

- **The advice:** decide on each open job when a revision is released.
- **The reason:** the floor builds from the job, and its record should show what was built.
- **What others do, and why:** some rebuild open jobs with a Function, so none is missed.
- **What it costs:** someone reviews a list at each release.
- **When to choose differently:** before anything is posted, a rebuild loses little.

## Facts

*Staff* is a poster whose forum profile says Epicor; *Forum* is a user.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eed-key` | The method tables' shared key | [Staff](https://www.epiusers.help/t/65558) | "Company, Part, Revision, AltMethod, Related operation" | 2026-12-26 | 2027-12-26 |
| `eed-alt` | Alternates: for sites and routings, each its own `PartRev` row | [Staff](https://www.epiusers.help/t/128515/32), forum: [site](https://www.epiusers.help/t/74059), [row](https://www.epiusers.help/t/136633) | "they are REQUIRED if you make the part in more than one site", "set the Primary Alternate Method on the Part Site record" and "each alt method is a separate entry" | 2026-12-26 | 2027-12-26 |
| `eed-rev-pick` | Approval and effective date pick the revision | [Epicor's error text](https://www.epiusers.help/t/85091), [forum](https://www.epiusers.help/t/113354) | "With an effective date less than or equal to" and "does not play any part in the default process" | 2026-12-26 | 2027-12-26 |
| `eed-use-rev` | *Use Part Rev* overrides the order's revision | [Forum](https://www.epiusers.help/t/76449) | "REGARDLESS of the revision selected in Sales Order Entry" | 2026-12-26 | 2027-12-26 |
| `eed-rev-license` | Planning by revision is licensed | [Forum](https://www.epiusers.help/t/129148/24) | "Planning by Revision is a licenced module" | 2026-12-26 | 2027-06-26 |
| `eed-pull` | Pull and Plan, by a user and by the dictionary | [Forum](https://www.epiusers.help/t/123320), [dictionary text](https://www.epiusers.help/t/65513) | "assembly made in separate, make direct job" and "Can be true only if PullAsAsm = true." | 2026-12-26 | 2027-12-26 |
| `eed-phantom` | A phantom isn't on the job | [Staff](https://www.epiusers.help/t/65558), [forum](https://www.epiusers.help/t/73336) | "nor will it have a sub-assembly" and "the sites tab one that controls it" | 2026-12-26 | 2027-12-26 |
| `eed-eco` | A method changes only when checked out | [Epicor video](https://erpvideo.epicor.com/detail/videos/production-management/video/6099729469001/understanding-eco-groups) | "you must check out a part to an ECO Group in the Engineering Workbench" | 2026-12-26 | 2027-12-26 |
| `eed-eco-rows` | ECO rows are dead after check in; a group isn't an ECO | [Forum](https://www.epiusers.help/t/136633), [staff](https://www.epiusers.help/t/128515/34) | "the data in those tables is NO LONGER USED" and "is the unfortunate name for a group of parts" | 2026-12-26 | 2027-12-26 |
| `eed-order` | The order of calls | [Forum](https://www.epiusers.help/t/50338) | "Check Out Revision - EngWorkBenchSvc" | 2026-12-26 | 2027-06-26 |
| `eed-updateext` | `UpdateExt` adds or updates by key | [Forum](https://www.epiusers.help/t/128049) | "it will look up the row by matching primary keys" | 2026-12-26 | 2027-06-26 |
| `eed-checkin` | What check in needs | [Error text and forum](https://www.epiusers.help/t/63274) | "until all Alternate Methods have been approved" and "I defined a different service to execute the CheckIn method" | 2026-12-26 | 2027-06-26 |
| `eed-snapshot` | A job's method is fixed when pulled | [Forum](https://www.epiusers.help/t/130709), [staff](https://www.epiusers.help/t/65558/21) | "Once a job is CREATED, no revisions" and "Each job stands on its own." | 2026-12-26 | 2027-12-26 |
| `eed-complete` | A complete job can wait to be closed | [Field list](https://www.epiusers.help/t/90729) | "Indicates if production is complete for the job." | 2026-12-26 | 2027-12-26 |
| `eed-uplift` | Raising a job's revision, and the lock | [Forum code](https://www.epiusers.help/t/111368), [staff](https://www.epiusers.help/t/67158) | "uplifts the revision on a job" and "Prevent Changes" | 2026-12-26 | 2027-06-26 |
| `eed-draw` | `DrawNum` on three tables; three labels | [Forum BAQ](https://www.epiusers.help/t/128515/21), [field list](https://www.epiusers.help/t/90729), [SQL](https://www.epiusers.help/t/110179), [staff](https://www.epiusers.help/t/107511) | "[PartRev].[DrawNum]", "Engineering Drawing Number.", "T2.DrawNum" and "Draw, Eng Draw, Draw Num" | 2026-12-26 | 2027-06-26 |
| `eed-lengths` | `RevisionNum` 12, `PartNum` 50, `JobNum` 14; `DrawNum` disputed | [Error text](https://www.epiusers.help/t/109524), forum: [part](https://www.epiusers.help/t/65956), [job](https://www.epiusers.help/t/69199), drawing [one](https://www.epiusers.help/t/37165), [two](https://www.epiusers.help/t/107511) | "wider than schema width of 12", "past x(50)", "Job Number field is 14", "length of 25 characters" and "from 20 to 100 characters" | 2026-12-26 | 2027-12-26 |
| `eed-dict` | Where field definitions are | Forum: [menu](https://www.epiusers.help/t/125585), [tables](https://www.epiusers.help/t/124538) | "System Setup → System Maintenance" and "Ice.ZDataField" | 2026-12-26 | 2027-06-26 |
| `eed-att-rev` | A revision's attachment reaches the job | Forum: [one](https://www.epiusers.help/t/115525), [two](https://www.epiusers.help/t/48181) | "attach the specs to the part rev which automatically pulls them into the JobHead" and "For every new revision it will then need to be re-attached" | 2026-12-26 | 2027-06-26 |
| `eed-att-part` | A part's attachment is copied once | [Forum](https://www.epiusers.help/t/101465) | "it does NOT update the attachment on the BOM" | 2026-12-26 | 2027-06-26 |
| `eed-att-table` | `RelatedToFile` names the parent table, `Key1` on its key | [Forum](https://www.epiusers.help/t/72540) | "Attachments are stored in ice.XFileAttch" | 2026-12-26 | 2027-12-26 |
| `eed-att-cloud` | Stores, and the cloud's limit | Forum: [list](https://www.epiusers.help/t/101732), [limit](https://www.epiusers.help/t/87305) | "Filesystem (not for cloud version)" and "do not support Server managed File System attachments" | 2026-12-26 | 2027-06-26 |
| `eed-att-agent` | The browser may need the Edge Agent | [Forum](https://www.epiusers.help/t/122624) | "always had to have the Edge Agent Installed to view documents" | 2026-12-26 | 2027-03-26 |
| `eed-issue` | Issuing material by REST | [Forum](https://www.epiusers.help/t/56814) | "Erp.BO.IssueReturnSvc" | 2026-12-26 | 2027-06-26 |
| `eed-cadlink` | CADLink, by QBuild, writes to Kinetic | [Epicor](https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/product-data-management/) | Checked by hand, 2026-12-26: “push forward BOM revisions to Kinetic” | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Epicor's product page and video](https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/product-data-management/) | ECO groups, CADLink | Epicor copyright: our own words, short quotes |
| [Epicor User Help Forum](https://www.epiusers.help/) | Everything else | Each poster's, no open license found: our own words, short quotes |
| Epicor's help, EpicCare and EpicWeb | Not used | Customers only |
