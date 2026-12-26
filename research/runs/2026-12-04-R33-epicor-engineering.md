# Verification: R33 epicor engineering (2026-12-04)

Research for a small US fabricator's engineering team on Epicor Kinetic engineering data: parts, revisions, methods, jobs, attachments, REST. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| From 10.2.600, attachments can be stored on Google Drive and Dropbox, as well as SharePoint and DocStar (ECM), for cloud users too, set in Attachment Type Maintenance | verified | Epicor ERP 10.2.600 Release Guide, Epicor's document in a partner's copy |
| MRP uses alternate methods | contradicted in part, 2026-12-26: only the one a site record names as primary | Epicor staff on the user forum |
| A material line can call for a revision | contradicted in part, 2026-12-26: planning by revision is a licensed module | The user forum |
| Pull as Assembly against Plan as Assembly | disputed, 2026-12-26: users and the data dictionary's text disagree | The user forum |
| A revision needs a scheduling resource before approval | not supported by any source found, 2026-12-26 | The user forum |
| Fields and calls on a live system | not checked: no session has a Kinetic system | |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Epicor Kinetic as the engineering system of record

Research for a small US make-to-order fabricator running Epicor Kinetic (2025.x to 2026.x) in
Epicor's public cloud, with SOLIDWORKS, AutoCAD LT and Hypertherm ProNest on the engineering side.
It covers Kinetic's engineering data model, how a method reaches a job and the shop floor,
attachments, integration routes and products, and the documentation a customer can pull to fill
the gaps. Research only: nothing was changed in any system. Written 2026-12-04; every source was
read that day.

This file extends two earlier ones in this folder and doesn't repeat them:
`workflow-best-practices.md` section 4 (data management options, the CAD-to-Kinetic route table,
the ProNest-to-Kinetic route table) and `pronest.md` section 28 (ProNest Data Sync, Work Order
Processing, Plate Inventory and NESTLink).

Source tags: **[P]** is primary: Epicor's, QBuild's or Hypertherm's own page, guide or help
article. Where an Epicor guide was only found as a copy on a third party's site, the tag says
so. **[S]** is secondary: a partner, a reseller or a blog. **[S-forum]** marks a fact seen only on
the Epicor User Help Forum (EpiUsers.help). Most forum posters are users and consultants, not
Epicor staff; where a poster is identified as Epicor staff, the text says so. Epicor's product
help, EpicCare and EpicWeb need a customer login and weren't read; section 5 says how the owner
can read them.

---

## One-page summary

1. **The engineering record is the part revision, and it changes only through an ECO group.**
   A part (`Part`, `PartPlant`) carries one or more revisions (`PartRev`, keyed by part,
   revision and alternate method); each holds a bill of materials (`PartMtl`) and a routing
   (`PartOpr`, with resource detail in `PartOpDtl`). To edit a method, a revision is checked out
   to an Engineering Change Order (ECO) group in Engineering Workbench, edited in the `ECO*`
   copies of those tables, approved, and checked in. Only approved revisions reach jobs and
   quotes; among approved revisions, the effective date decides which one is used
   [P-UG10][S-forum].
2. **A revision can't be approved until every operation has a scheduling resource**, and a job
   asks for an approved revision for every pulled subassembly too [P-UG10][S-forum].
3. **Key field lengths are shorter than a vendor file name.** Part Number is 50 characters and
   can't be widened; Revision is 12; Job Number is 14; the Drawing Number field was reported as
   20 characters in Kinetic (25 in Epicor 9). These come from the forum, not from Epicor's data
   dictionary, so the owner should confirm them in the tenant (section 1.7) [S-forum].
4. **Get Details copies the method into the job once.** Jobs get `JobAsmbl`, `JobMtl`,
   `JobOper` and `JobOpDtl` rows from the revision at that moment; a later revision does not
   change an existing job unless someone re-runs Get Details [S-forum]. The same call is
   `Erp.BO.JobEntrySvc` `GetDetails` over REST.
5. **Attachments live in two tables, `XFileRef` (the file) and `XFileAttch` (which record it
   belongs to).** Epicor says attachments on end products and components "automatically flow
   to production planning and ... the production floor" [P-PDM]; users report revision
   attachments arriving on the job header and part attachments being copied (not linked) onto
   BOM lines [S-forum].
6. **In the public cloud, files are stored in SharePoint, Epicor ECM, Google Drive or Dropbox,
   or merely linked.** Google Drive and Dropbox storage arrived in 10.2.600 "for both
   on-premises and cloud users" [P-RG600]. Server file-system storage isn't offered in the
   cloud [S-forum]. A **link** to a UNC path on the office file share can be opened from the
   browser only through the Epicor Edge Agent on that PC, and only from inside the office
   network [S-forum].
7. **REST v2 with an API key is the integration surface,** documented live on each tenant at
   `/api/help/v2/` and `/apps/resthelp/` [P-REST][S-forum]. A BOM goes in through
   `Erp.BO.EngWorkBenchSvc` (check out, edit `ECOMtl` and `ECOOpr`, approve, check in), not
   through `PartSvc` [S-forum]. Each REST session takes a license: a Default User license
   unless the call claims another type [P-RESTG][S-forum].
8. **Epicor lists its CAD connector, CADLink by QBuild, as "Cloud Enabled"** in its partner
   directory [P-ISV]. QBuild describes a web-based architecture and recommends named licenses
   "for highly automated SaaS environments" [P-QB]. Prices weren't found.
9. **Epicor CPQ's CAD automation runs on a Windows PC the customer owns,** with SOLIDWORKS,
   Inventor or AutoCAD installed, and its July 2026 support table lists SOLIDWORKS up to
   2024 SP5 only [P-CPQCAD]. No CAD hook in Kinetic's built-in Product Configurator was found.
10. **Hypertherm partners with QBuild** for ERP links; QBuild's NESTLink names ProNest and
    writes material and labor back to Kinetic jobs through Epicor's API [P-HT][P-NL][S].
11. **The documentation that answers the open questions is behind the customer's own logins:**
    in-product application help and Field Help, the Data Dictionary Viewer, the tenant's REST
    help, the EpicCare knowledge base, EpicWeb's user guides and technical references, and the
    Epicor Learning Center (section 5).

---

## 1. The engineering data model

### 1.1 Tables and keys

Table and field names below are as they appear in BAQs and REST. Kinetic keeps the Epicor 10
table names in the `Erp` schema; system tables such as attachments are in the `Ice` schema
[S-NET][S-forum].

| Table | Holds | Key fields | Fields that matter here | Source |
|---|---|---|---|---|
| `Part` | The part master, one row per part per company | `Company`, `PartNum` | `PartDescription`, `TypeCode` (manufactured, purchased, sales kit), `IUM`, `ClassID`, `ProdCode`, `UsePartRev`, `NonStock`, `InActive`, `TrackInventoryByRevision` (name not confirmed; the option is "Track Inventory by Revision") | [S-NET][S-forum] |
| `PartPlant` | Site-level settings | `Company`, `Plant`, `PartNum` | Source type (make or buy) per site, planning fields | [S-NET][S-WCI] |
| `PartRev` | A revision or an alternate method of a revision | `Company`, `PartNum`, `RevisionNum`, `AltMethod` | `RevShortDesc`, `RevDescription`, `Approved`, `ApprovedDate`, `ApprovedBy`, `EffectiveDate`, `DrawNum`, `Plant`, `ProcessMode`, ECO and ECO group | [P-UG10][S-GIST][S-forum] |
| `PartMtl` | BOM lines of a revision | part, revision, alt method, `MtlSeq` | `MtlPartNum`, `QtyPer`, `RelatedOperation`, `PullAsAsm`, `ViewAsAsm`, `PlanAsAsm`, `FindNum` | [S-NET][S-forum] |
| `PartOpr` | Routing operations of a revision | part, revision, alt method, `OprSeq` | `OpCode`, production standard and format, setup hours, comment text | [S-NET][S-forum] |
| `PartOpDtl` | Resource requirements of an operation | as `PartOpr` plus `OpDtlSeq` | `ResourceGrpID`, `ResourceID`, `CapabilityID`, crew sizes | [S-forum] (same shape as `JobOpDtl` in the traveler query) |
| `OpMaster` | The operations master (Operation Maintenance) | `Company`, `OpCode` | `OpDesc` | [P-UG10][S-forum] |
| Resource groups and resources | Resource Group Maintenance and Resource Maintenance | `ResourceGrpID`, `ResourceID` | Department (`JCDept`), input warehouse | [P-UG10][S-forum] |
| `ECOGroup`, `ECORev`, `ECOMtl`, `ECOOpr` | The working copies Engineering Workbench edits | `GroupID` plus the part keys | As the `Part*` tables; check-in writes them back | [S-forum] |

Epicor's own guide sets the order of setup: Resource Group Maintenance, Operation Maintenance and
Part Maintenance first, then methods in Engineering Workbench [P-UG10]. That guide is the Epicor
ERP 10.0.700 user guide (2014), found as a copy on a third party's site; the workflow it
describes matches 2025 forum posts, but menu paths differ in the Kinetic browser.

### 1.2 Alternate methods

An alternate method is a second method for the same revision, "for example, when it is
assembled through a slightly different method at another Site" [P-UG10]. It is a `PartRev` row
with a non-blank `AltMethod`, so a BAQ for "the current method" filters `AltMethod = ''`
[S-forum]. Engineering Workbench checks out a revision and its alternate methods together, and
New Alternate Method sits beside New Revision on the Actions menu [P-UG10]. A job's Get Details
takes `sourceAltMethod` (section 2.2).

### 1.3 Phantom, pull, plan and view as assembly

Each BOM line for a manufactured component carries three options. The forum's reading, which
corrects the older help text quoted in the same threads [S-forum]:

| Setting on the BOM line | What a job does with the component |
|---|---|
| **Pull As Assembly** | Builds it as a subassembly inside the parent job (a `JobAsmbl` row) |
| **Plan As Assembly** | Plans a separate job for it, linked to the parent's demand |
| Neither | Treats it as a material issued from stock; MRP makes a stock job if short |
| **View As Assembly** | Display only: lets screens drill into its method |

Pull and Plan are exclusive. A non-stock manufactured part defaults to Pull As Assembly when it
is added to a method; changing the part later doesn't change existing methods [S-forum]. A
phantom part (manufactured, non-stock, not quantity-bearing, Phantom BOM checked, pulled as
assembly) disappears on the job and its children move up a level [S-WCI]. One forum user
reports pulling work-instruction documents onto jobs by making them phantom, pulled-as-assembly
parts with the document attached to the revision [S-forum]. Epicor's MRP technical reference on
EpicWeb is named as the authority [S-forum].

### 1.4 Revisions: approval, effective dates and which revision is used

- **Creating one.** In Part Maintenance: New Part Revision; enter Rev, Effective date,
  Description and the Draw (drawing number) field; the ECO and ECO Group fields fill in after
  checkout [P-UG10].
- **Approval.** "Only revisions approved for use are available on jobs and quotes." "A revision
  cannot be approved if any of its operations are not assigned to a scheduling resource." Once
  approved, "After the system clock passes this revision's Effective Date, this revision becomes
  the default version" [P-UG10].
- **Which revision a quote, order or job picks.** The approved revision effective at the need-by
  date, not the highest letter: "The 'lettering' of the Revision Number does not play any part"
  [S-forum, 2024]. Unapproved revisions "are treated as if they don't exist" when subassemblies
  are pulled; a job fails with "Approved Part Revision for subassembly was not found" when one is
  missing [S-forum, 2021].
- **Use Part Rev.** Selected by default; tells MRP to use the most current revision. Help text
  quoted on the forum: "If the check box is selected, an entry of the part number automatically
  specifies the most current revision." It applies to the top-level part of make-to-order jobs
  [S-forum, 2021].
- **Track Inventory by Revision.** Users report it is what lets a method name a component's
  revision and lets MRP tell revisions apart [S-forum, 2025]. Not confirmed in Epicor's help.
- **Revision letters sort as text** (`RevisionNum` is a string), so revision 10 sorts before 2
  [S-forum].

### 1.5 ECO groups and Engineering Workbench

The workflow, from Epicor's guide [P-UG10] and matched by 2023 to 2025 forum posts:

1. **Create an ECO group:** Group ID, Description, Due Date, Effective Date and Single User
   (only one user may have the group active; "only one user can access a part revision at a
   time" either way).
2. **Check out** a part revision (and any alternate methods) to the group. Express Part
   Checkout does checkout, group creation and launch in one step, naming the group after the
   user ID.
3. **Build the method:** Actions > Revision > Get Details > Get from Methods/Jobs/Quotes copies a
   previous revision's, a quote's or a job's method in as a start. This is also how a method
   built ad hoc on a job is made the standard [S-forum, 2024].
4. **Approve** on the Revision > Detail sheet.
5. **Check in** with a Description of Change, one revision at a time or with Group > Check In
   All. "You can only check in approved part revisions." Forum users use **Approve All and
   Check In** to do both for the whole group [S-forum].

Practice notes from the forum: engineers often keep one group open for years, so methods that
load "everything in the eco group" get slow [S-forum, 2023]; groups can stay locked after a
failed load and need the lock cleared [S-forum]; Epicor leaves `ECO*` rows in place after
check-in, by design [S-forum, 2023].

### 1.6 Where a drawing number lives

`PartRev.DrawNum` (the guide's "Draw" field: "If you have an engineering drawing for this
revision, enter this file's identifier") [P-UG10]. `JobHead.DrawNum` is described as
"Engineering Drawing Number. An optional field. Defaulted from BomHead" in a 10.2.100 column
list [S-forum], and `JobAsmbl.DrawNum` prints on the standard job traveler (section 2.3)
[S-forum]. Users who found it too short were told to use attachments [S-forum, 2023].

### 1.7 Key field lengths, and how to confirm them in the tenant

No Epicor data dictionary page was readable without a login. These are forum reports:

| Field | Reported length | Version and source | Confidence |
|---|---|---|---|
| `Part.PartNum` | 50 characters, `x(50)`; can't be widened ("No, that is not possible") | ERP 10, 2020 [S-forum] | Consistent across threads |
| Part number as printed | Standard reports "won't even show 20 characters"; one tracker shows 13 | ERP 10, 2020 [S-forum] | Advice, not a field limit |
| `RevisionNum` (Job Entry, same field family as `PartRev`) | 12: "Format cannot be wider than schema width of 12" | ERP 10, 2023 [S-forum] | High: the message is Epicor's |
| `DrawNum` | 20 characters ("increase the field size from 20 to 100") | Kinetic, 2023 [S-forum] | Medium; an Epicor 9 user reported 25 on the part master in 2017 [S-forum] |
| `JobHead.JobNum` | 14 characters | Kinetic, 2023 [S-forum] | Consistent across threads since Vantage |
| `ECOMtl.FindNum` | `nvarchar(10)` | ERP 10 [S-forum] | Medium |
| `PartDescription`, `RevDescription`, `MfgComment` | Long text: DMT templates show `x(16000)`; a display format of `x(1000)` "is actually Max" | ERP 10, 2019 [S-forum] | Low: the exact type isn't stated |

System field lengths can't be changed; the forum's answer each time is a user-defined (UD)
field [S-forum, 2023].

**How to confirm each length in the tenant (no database access needed):**

1. **Field Help, Technical Details.** In the Kinetic browser, open the Help and Support panel,
   turn on field-level help, click the field, and read the Technical Details tab: it names the
   table and field [S-forum, 2023 to 2025]. Epicor staff said field help is still being filled
   in for Kinetic (March 2025) [S-forum].
2. **Data Dictionary Viewer.** Load the table (`Part`, `PartRev`, `JobHead`, `XFileRef`) and
   read each field's description and format [S-forum, 2025][S-NET].
3. **BAQ Designer.** Add the table to a query and open its field details; the format string
   (`x(50)`) is the display width [S-forum].
4. **Extended Properties.** Trying to set a wider format reports the schema width, as in the
   `RevisionNum` message above [S-forum].
5. **A BAQ over `ZDataTable` and `ZDataField`.** These system tables list every table and
   field with its type; users have built dashboards on them [S-forum, 2018]. Not confirmed to be
   open to BAQs in the public cloud.
6. **REST `$metadata`** for a service (for example `Erp.BO.PartSvc/$metadata`) describes
   entities and fields [S-HB]. Whether it carries a `MaxLength` for each string wasn't checked.

---

## 2. The job side

### 2.1 Job tables

| Table | Holds | Notes | Source |
|---|---|---|---|
| `JobHead` | The job: `JobNum`, `PartNum`, `RevisionNum`, `PartDescription` (copied, "May differ from the current Part description"), `DrawNum`, `ProdQty`, `JobEngineered`, `JobReleased`, `TravelerLastPrinted` | One per job | [S-NET][S-forum] |
| `JobAsmbl` | Assemblies: `AssemblySeq` 0 is the top, then each pulled subassembly with its own `PartNum`, `RevisionNum`, `DrawNum`, `Description` | Pull As Assembly lines become rows here | [S-forum] |
| `JobMtl` | Materials per assembly: `MtlSeq`, `PartNum`, `QtyPer`, `RequiredQty`, `RelatedOperation`, `IssuedQty`, `BackFlush` | | [S-forum] |
| `JobOper` | Operations per assembly: `OprSeq`, `OpCode`, `OpDesc`, `CommentText`, `EstSetHours`, `EstProdHours`, `ProdStandard`, `StdFormat`, `RunQty` | | [S-forum] |
| `JobOpDtl` | Resource detail per operation: `ResourceGrpID`, `ResourceID`, `CapabilityID`, crew sizes | | [S-forum] |
| `JobPart`, `JobProd` | The parts a job makes and the demand it is linked to (order, stock, parent job) | | [S-forum] |

### 2.2 How Get Details copies a method into a job

In Job Entry, Actions > Job > Get Details copies a method into the job. Over REST and in code it
is `Erp.BO.JobEntrySvc` method `GetDetails` with these parameters [S-forum]:
`currJobNum`, `currAsmSeq`, `sourceFile` (`"Method"` for a part revision; also jobs and quotes),
`sourceQuote`, `sourceLine`, `sourceJob`, `sourceAsm`, `sourcePart`, `sourceRev`,
`sourceAltMethod`, `resequence`, `useMethodForParts`, `getCostsFromInv`, `getCostsFromTemp`.

What users report about it:

- **It is a snapshot.** "The 'Get Details' functionality pulls the method as it exists at that
  moment of creation. The only way to update any material revision would be a manual process"
  [S-forum, 2025]. Updating a job to a new revision means un-engineering it
  (`JobEngineered = false`), deleting its details, setting the new revision, running Get Details
  again, re-engineering and rescheduling [S-forum, 2024].
- **An engineered job is locked when the company setting prevents changes to engineered jobs.**
  The error "Update not allowed, Engineered and Prevent Changes" appears when code edits one
  [S-forum, 2026].
- **MRP runs the same copy** for jobs it creates, so a directive on the Get Details screen
  misses MRP jobs; a directive on job release catches both [S-forum].

### 2.3 The job traveler and what it can print

The standard Job Traveler is an SSRS report on the **JobTrav** report data definition (RDD).
Its standard query joins `JobHead`, `JobAsmbl`, `JobOper`, `JobOpDtl`, `ResourceTimeUsed`,
`JobMtl`, `OpMaster` and part-bin data, and prints among other fields `JobAsmbl.DrawNum`,
`JobAsmbl.RevisionNum`, `JobOper.CommentText`, operation and resource descriptions, and Code 39
barcodes built from calculated fields such as `Calc_BCJobNum` and `Calc_BCOprSeq` [S-forum].

- **Adding a field** means copying the report style, adding the table or field to a copied RDD,
  and editing the dataset query in the RDL; the old Sync Dataset button is gone in Kinetic and
  was said to break layouts [S-forum, 2021 and 2023]. A UD field on the part prints once its
  table is joined in the RDD and named in the RDL query [S-forum, 2023].
- **In the public cloud**, report styles are downloaded and uploaded as files through Report
  Style Maintenance and edited in Microsoft Report Builder; subreports travel in the same
  upload [S-forum, 2023 to 2026]. Users found the Kinetic screen hides upload errors that the
  classic screen showed [S-forum, 2025]; classic screens retired in May 2026 [P-251][P-252], so
  that fallback is gone.
- **Printing attachments with the traveler** is not standard. Users do it with Epicor ECM and
  Advanced Print Routing (a "Take ECM Document" step per part, revision or assembly, with
  `JobAsmbl` as the break table so each assembly's drawing prints after its traveler page), or
  with a low-cost add-on from Epicor's Custom Solutions Group named "Job Traveler Attachments"
  [S-forum, 2023]. Advanced Print Routing ships in the free Power Tools Client, still licensed
  separately [P-252].
- A 2022.1 bug stopped barcodes printing on travelers and pick lists until fixed [S-forum, 2022].

### 2.4 How drawings reach the shop floor

- **MES (Data Collection).** The Work Queue's job detail has a Documents button that lists the
  job's attachments at job, assembly, operation and material level. One user: "We attach the
  specs to the part rev which automatically pulls them into the JobHead" [S-forum, 2024]. A
  2026 post shows a Function run from that button to refresh attachments before the list opens
  [S-forum, 2026].
- **Job Tracker and Job Entry** show the same attachments through the paperclip panel
  [S-forum].
- **Printed travelers,** with attachments only through ECM routing or an add-on (section 2.3).
- **A snapshot at job start.** One shop attaches the engineering documents current at the
  first labor transaction to `JobHead` (a directive on `Erp.BO.Labor.Update`), because jobs are
  made months ahead and engineering changes in between; others prefer job release as the
  trigger [S-forum, 2024].

---

## 3. Attachments

### 3.1 The two tables

| Table | Holds | Fields | Source |
|---|---|---|---|
| `Ice.XFileRef` | One row per file or link | `XFileRefNum`, `XFileName` (the path, URL or storage key), `XFileDesc`, `BaseFileName`, `DocTypeID` | [S-forum][S-GH] |
| `Ice.XFileAttch` | One row per record a file is attached to | `RelatedToSchemaName` (`Erp`), `RelatedToFile` (the table: `PartRev`, `JobHead`, `JobMtl` and so on), `Key1` to `Key5` (the record's key: for `PartRev`, part, revision, alternate method; for `JobMtl`, job, assembly, material sequence), `ForeignSysRowID`, `AttachNum`, `XFileRefNum` | [S-forum] |

In a screen's dataset the attachments appear as `<Table>Attch` (`PartRevAttch`, `JobHeadAttch`,
`JobMtlAttch`). The service for them is `Ice.BO.AttachmentSvc`; it has `DeleteByID` and a
`DeleteFile` method, and `XFileRefSvc` creates the file row [S-forum, 2026][S-GH]. A BAQ on
`XFileAttch` grouped by `RelatedToFile` and `DocTypeID` shows where a company keeps its
attachments today.

### 3.2 Storage types, and which work in the public cloud

Setup is two programs: **Attachment Type Maintenance** (System Management > Document
Management) says where files are stored and how Kinetic signs in; **Document Type
Maintenance** sets each document type's storage type [S-forum][S-FL].

| Storage type | Public cloud | What Kinetic stores | Notes | Source |
|---|---|---|---|---|
| **Attachment Link** | Yes | Only the link text | Anyone can open it only if their PC can reach the target. Epicor KB0106846 covers adding web links [S-forum] | [S-forum] |
| **SharePoint** (Online or on-premises) | Yes | The file, in one document library per instance, one folder per company and table | Kinetic allows one SharePoint attachment type and creates the library itself; no subfolders; the document type is kept in a Category column, not as a SharePoint content type. SharePoint Online signs in with an Entra ID app and a certificate in Kinetic's Digital Certificate Store; cloud customers register one app per environment (Pilot, Live) | [S-forum, 2025][S-FL] |
| **Epicor ECM** (formerly DocStar) | Yes | The file, in ECM | Creates an ECM content type per document type; separate license, per user, with a storage overage fee [S-forum, 2024]. The cloud tenant must be able to reach the ECM server | [S-forum] |
| **Google Drive** and **Dropbox** | Yes, "available for both on-premises and cloud users" | The file | Added in 10.2.600 with the new Attachment Type Maintenance program [P-RG600]. One user: supported "if you're not in Gov Cloud" [S-forum] | [P-RG600] |
| **File system** (server-managed) | **No** | The file, on the application server's share | "Filesystem (not for cloud version)" [S-forum, 2023]; a poster identified as Epicor staff wrote in 2022 that Epicor Cloud doesn't support server-managed file system attachments | [S-forum] |

Licensing: one consultant recalls that the Document Management license shows the storage types
and that SharePoint and ECM need their own licenses, while Attachment Link is open to everyone
[S-forum, 2025]. Unconfirmed. **Size:** users report uploads topping out around 150 to 175 MB
through SharePoint and ECM in the cloud [S-forum, 2024]. **Changing type:** an attachment type
has one storage method at a time; moving from a file share to SharePoint breaks old attachments
until they are migrated and re-linked [S-forum, 2023].

### 3.3 Does a UNC path to an office file share work from the cloud?

Only as a **link**, only through the **Edge Agent**, and only on a PC inside the office network:

- The browser can't open a local or UNC path by itself; "there is no way to use link attachment
  with full path in browser without edge agent" [S-forum, 2024].
- With the Edge Agent installed, link attachments to network paths open from the browser; one
  on-premises shop with about 100,000 such links reports they "work via browser without issue",
  and a 2023.1.5 user reports CAD files, spreadsheets and PDFs opening from links [S-forum].
  UNC paths work; mapped drive letters were reported to fail and had to be rewritten as UNC
  [S-forum, 2024].
- Drag-and-drop no longer captures the full path, because the browser hides it; the Edge Agent
  can open a file dialog instead [S-forum, 2024].
- In 2026 the Edge Agent remains, minus launching the retired smart client; users say it is
  still needed for links to file shares, and not for ECM, SharePoint or https links
  [S-forum, 2025 to 2026].
- Kinetic in the cloud can't reach the share itself, so it can't preview, print through
  routing, or copy these files; a shop floor PC without the agent or off the network sees a
  dead link. Workarounds named: an internal web server publishing the share over https, or a
  relay service [S-forum].

### 3.4 How attachments follow a part revision to a job

- Epicor: attachments "linked to end products and components" flow automatically "to
  production planning and—eventually—the production floor" [P-PDM].
- Attachments on the **part revision** arrive on `JobHead` when a job is built from that
  revision [S-forum, 2024]. Attachments at assembly, operation and material level of the
  method appear at the same levels of the job [S-forum, 2023 and 2024].
- Attachments on the **part** (not the revision) are copied onto the BOM line when that part is
  added to a method in Engineering Workbench, and from there to jobs. The copy is a new
  `XFileAttch` row pointing at the file; replacing the part's attachment later doesn't update
  BOMs already built [S-forum, 2023]. One shop keeps the same file name across revisions so
  every copy points at the current file; that also means old jobs silently show the new
  drawing [S-forum].
- **Sales order line attachments don't copy to the job;** shops add a directive or Function
  [S-forum, 2024 and 2026].
- A copied attachment shares the stored file only for link, file-share and similar types;
  whether a SharePoint or Google Drive attachment copied to a job is a second upload or a
  shared reference wasn't found.

### 3.5 Best practice: several burn files and a PDF on one part

Drawn from the facts above; a judgment, not an Epicor rule.

1. **Attach to the revision, not the part.** `PartRev` attachments follow the method into each
   job and stay with that revision; part-level attachments get copied into every BOM that uses
   the part and then go stale.
2. **One document type per kind of file,** for example drawing PDF, cutting DXF, and NC
   program if ever stored. Document types drive storage, metadata and any ECM or routing rules,
   and let a BAQ, an MES user or a traveler pick out "the drawing" [S-forum].
3. **Store released copies, never the live CAD file.** Each attachment is a released PDF or DXF
   named with the part number, revision and a suffix, held in Kinetic-managed storage
   (SharePoint, Google Drive or ECM), so it opens from any browser and from MES without the
   Edge Agent. If files must stay on the office share, use links with UNC paths and install the
   Edge Agent on every viewing PC.
4. **Several files, several attachments.** Each burn file and the PDF is its own `XFileRef`
   row attached to the same `PartRev`; descriptions say which is which ("plate 1 of 3, 1/2 in
   AR400F").
5. **Put the drawing number in `PartRev.DrawNum`** only if it fits the field (about 20
   characters; confirm); otherwise leave it to the attachment.
6. **Decide what a running job shows when engineering changes:** the revision as of job
   creation (Get Details), or a snapshot at release or first labor (section 2.4).
7. **Nesting reads files, not Kinetic.** ProNest imports DXFs from a file location; keep the
   attachment as the record and the file share copy as ProNest's input, both from the same
   release step.

---

## 4. Integration

### 4.1 REST v1 and v2, API keys and the help pages

- "All Kinetic services, including business objects, processes, reports, BAQs, and Epicor
  Functions, are accessible through REST endpoints." "REST services follow the OData v4
  standard." "API keys, access scopes, and standard authentication methods control which
  services and methods are available to each integration." Kinetic includes "built-in
  interactive REST help" [P-REST].
- **v2** URLs carry the company (`/api/v2/odata/{Company}/...`) and need an API key on every
  call as well as a login; **v1** has neither [S-forum][S-HB]. BAQs: `.../BaqSvc/{BaqID}/Data`;
  Functions: `POST /api/v2/efx/{Company}/{Library}/{Function}` (see the `epicor-kinetic` module
  of the `business-apps` skill).
- **The tenant's own documentation:** Swagger at `https://{server}/{instance}/api/help/v2/`
  (and `/api/help/v1/`), and the REST help app at `https://{server}/{instance}/apps/resthelp/`
  [S-forum, 2022 to 2024]. Each business object is listed twice: OData and "custom methods"
  (RPC). In OData, Update maps to `UpdateExt` [S-forum, Epicor staff, 2019].
- **API keys and access scopes** are created in Kinetic, and a key can be limited to one
  company, several or all [S-NR]; one integration, one key, one scope, one user.
- Epicor staff on why REST isn't simpler than the screen: "Fields aren't just required they're
  required when x, but not y ... That's what ui trace is good for" [S-forum, 2019]. The working
  method is to trace the screen (browser developer tools, Network tab) and replay the calls.

### 4.2 Licenses and sessions

From the Kinetic REST Services Guide v1 (January 2023, a third-party copy) [P-RESTG]:

- "Normally, when a REST call is sent to Kinetic services, a standard Default User license is
  granted for the session. However, you can specify a different license in the call header."
- The `License` header claims a type by GUID; the guide gives DefaultUser and WebService
  GUIDs, and says others are in the license file. A `SessionInfo` header reuses a session made
  by `Ice.LIB.SessionModSvc` `Login`, closed with `Logout`.

From the forum:

- Without a session, each call gets a new session and license that time out later; "I've seen
  this cause an issue where you run out of licenses if your numbers are tight." Reuse one
  session [S-forum, 2020].
- Epicor KB0047344 (quoted on the forum): when Web Service licenses are all in use, Kinetic
  allocates a WebServiceShared license "with a 20 second penalty ... applied to every Business
  Object call" [S-forum, 2021 and 2024].
- In February 2026 one customer was told by their account manager that Web Service licenses
  "are no longer being sold"; another bought one about a year earlier. Data Collection (MES)
  licenses can be claimed for REST calls but limit what can be done [S-forum, 2026]. Ask Epicor.
- No published rate limit for the public cloud was found.

### 4.3 Epicor Functions and BAQ-backed REST

A Function holds the multi-step logic (check out, edit, approve, check in) on the server and
exposes one REST call; a BAQ holds the reads. This keeps the CAD-side tool thin and lets one
API key be scoped to one library. The rules for writing them are in the `epicor-kinetic` module
of the `business-apps` skill and aren't repeated here. Functions, DMT, Advanced Print Routing
and the SDK designer run from the free **Power Tools Client** after the smart client's
retirement, each still licensed [P-252].

### 4.4 The business objects a CAD or nesting integration would call

Names are as used in 2018 to 2026 posts; confirm each in the tenant's REST help.

| Task | Service and methods | Source |
|---|---|---|
| Create a part | `Erp.BO.PartSvc` (OData POST to `Parts`) | [S-forum] |
| Create a revision | `Erp.BO.PartSvc` (`PartRevs`) | [S-forum, 2019] |
| Create an ECO group | `Erp.BO.EngWorkBenchSvc` (OData POST, `ECOGroups`) | [S-forum] |
| Check out | `EngWorkBenchSvc` `CheckOut` (`ipGroupID`, `ipPartNum`, `ipRevisionNum`, `ipAltMethod`, `ipAsOfDate`, `ipCompleteTree`, `ipValidPassword`, `ipReturn`, `ipGetDatasetForTree`, `ipUseMethodForParts`) | [S-forum, 2023 and 2025] |
| Add or change BOM lines and operations | `EngWorkBenchSvc` `Update` or `UpdateExt` on `ECOMtl`, `ECOOpr`; `Update` needs a before-image row with `SysRevID`, `UpdateExt` matches on keys and needs `RowMod` only to delete | [S-forum, 2025] |
| Read a method | `EngWorkBenchSvc` `GetByID(groupID)`, `GetDatasetForTree`; read-only: `Erp.BO.BomSearchSvc` `GetDatasetForTree` | [S-forum] |
| Approve and check in | `EngWorkBenchSvc` `ApproveAll`, `CheckIn` (or `CheckInAll`) | [S-forum, 2019] |
| Create a job and copy a method | `Erp.BO.JobEntrySvc` `GetNewJobHead`/`Update`, `GetDetails`, `ChangeJobHeadJobEngineered`, `JobScheduling`, `ChangeJobHeadJobReleased` | [S-forum, 2022 and 2024] |
| Attach a file | `Ice.BO.XFileRefSvc` (file row), `Ice.BO.AttachmentSvc` (`GetNewXFileAttch`, `Update`, `DeleteByID`), or the screen service's `<Table>Attch` dataset; storage-type upload methods for SharePoint and ECM | [S-forum][S-GH] |
| Read job materials for nesting | A BAQ over `JobHead`, `JobAsmbl`, `JobMtl` | [P-REST] |
| Record material and labor back | Issue material and labor services (names not checked); NESTLink does this for ProNest | [P-NL] |

### 4.5 Commercial CAD-to-Kinetic connectors

Extends the table in `workflow-best-practices.md` section 4.2 with what each says about the
public cloud.

| Product | What it does | Public cloud | Source |
|---|---|---|---|
| **Epicor CADLink** (QBuild) | From inside SOLIDWORKS, AutoCAD and others, or from SOLIDWORKS PDM Professional: item master and multi-level BOM, live comparison, auto part numbering, ECN manager, routing, effectivity dates, Job BOM and Quote BOM options, Extended Field Mapping to `Part`, `PartMtl`, `JobMtl` and `QuoteMtl` UD fields. "Epicor's Only Certified CAD Integration Partner." Demonstrated pushing into an Engineering Workbench ECO group | **"Cloud Enabled"** in Epicor's ISV directory; QBuild: "web-based CADLink architecture", named licenses "for highly automated SaaS environments" | [P-ISV][P-QB][P-QBF][S-POD] |
| **Epicor PLM** (PRO.FILE) and **Epicor PDM** | Full PLM or PDM with Kinetic connectivity | Both "Cloud Enabled" in Epicor's ISV directory | [P-ISVG] |
| **OpenBOM** | Cloud BOM; Epicor through the vdR Nexus platform, "Separate subscription" | Cloud product; Kinetic cloud not stated | [S-OB] |
| **SharpSync** | Cloud BOM sync, SOLIDWORKS PDM to Epicor | Cloud product; needs PDM | [S-SS] |
| **Aletiq** (PLM) | Names Epicor among ERPs; vendor builds and hosts each interface; SFTP file exchange when no API | Not stated | [S-AL] |
| **QBuild PLMSync** | PLM-to-ERP middleware (Arena listing), Epicor Kinetic among targets | "on‑premises or cloud options" | [S-AR] |
| **Do it yourself** | A SOLIDWORKS macro reading custom properties, calling a Function or the services in 4.4 | Yes | [P-REST] |
| **DMT** | CSV loads of parts, revisions and BOMs (a forum user: macro to CSV, then DMT) | Runs from the Power Tools Client; licensed separately | [P-252][S-forum] |

One user of SOLIDWORKS PDM's REST API warns that its sessions hold a PDM license with no
working logout, which exhausted their licenses; they read the vault database instead
[S-forum, 2025]. Not relevant without PDM, but a warning for any vendor connector that logs in
per call.

### 4.6 Epicor CPQ (formerly KBMax) CAD automation

- Generates models and drawings from a configuration with AutoCAD, Inventor or SOLIDWORKS
  through the **Epicor CPQ Output Builder**, installed on a Windows CAD workstation the customer
  owns: "Unlike our cloud-based builder, the CAD builder relies on CAD software you own and have
  installed" [P-CPQCAD].
- Support: "we only qualify the last service pack of the year (e.g. SP5 for SolidWorks)", for
  about two years; the July 2026 table lists SOLIDWORKS 2022 to 2024 SP5, Inventor 2024 and 2025,
  AutoCAD 2024 and 2025. A newer release needs a support ticket to confirm. An ePDM extension
  checks files into SOLIDWORKS PDM Professional [P-CPQCAD].
- With Kinetic: CPQ configurators appear inside Kinetic screens, read BAQs as tables, and "can
  create the entire method of manufacture for the new part within Kinetic" [P-CPQKIN].
- Epicor's page also names PTC Creo [P-CPQ]. Separately licensed from Kinetic [S-ERPI].

### 4.7 Kinetic's built-in Product Configurator

The built-in configurator generates a part number, description, price and method (BOM and
routing) from questions and rules (Configurator Entry, Designer and Rule Entry; document rules
for quotes) [P-PDM][S-TOM]. No Epicor or partner source found describes it driving SOLIDWORKS.
Epicor positions CPQ as the extension for CAD output [P-PDM][S-TCP]. A configurator's rules can
call Epicor Functions and BAQs inside Kinetic, so a configured method could be read out over REST
by a CAD-side program; that is a design option, not a documented feature.

### 4.8 Hypertherm ProNest and Kinetic

Adds to `pronest.md` section 28:

- Hypertherm's ERP page names Epicor among successful integrations and says "Hypertherm has
  also partnered with QBuild software, a CAD ERP Integrator" (page updated 2024-05-02) [P-HT].
- ProNest 2025 reaches its own database only through **ProNest Server**, a REST service;
  Data Sync and Production Manager also go through it [P-HTS]. An ERP link therefore runs on
  the office network beside ProNest Server, and reaches Kinetic in the cloud outward over
  HTTPS.
- QBuild published a "NestLink for ProNest - Epicor" demo in February 2025 [P-QBLI]; an Epicor
  partner lists ProNest and SigmaNEST as supported [S-EPA]. NESTLink creates nesting work orders
  from Kinetic jobs, updates the job BOM with nested items and actual quantities, and keeps
  ProNest's part library and sheet stock in step with Kinetic [P-NL][S-EPA]. Which ProNest
  modules it needs wasn't found.

---

## 5. Documentation the customer can pull

Most of Epicor's product documentation needs a customer login. The owner can read all of these.

| Source | Where | What it answers |
|---|---|---|
| **Application help** (Kinetic Help) | In Kinetic, the ? icon in the main menu opens the Help and Support panel; help topics open from inside Kinetic only, and "a copied link to it does not work" [P-LRN][S-FL] | Each screen's fields and procedures: Engineering Workbench, Part Maintenance, Attachment Type Maintenance ("Setting Up Attachment Types"), Document Type Maintenance, Report Style, API keys. A screen's help usually has a Details section listing its fields [S-forum] |
| **Field Help, Technical Details** | Help and Support panel: turn on field-level help, then click a field [S-forum] | The table and field behind any box on screen |
| **Knowledge Agent** | Inside the Help and Support panel; AI answers drawn "exclusively" from Epicor content [P-LRN] | Quick how-to answers; check them against the help topic |
| **Data Dictionary Viewer** | A Kinetic program (search the menu for it) [S-forum] | Every table and field with description and format: field lengths |
| **BAQ Designer** | Kinetic, Executive Analysis > Business Activity Management (menu path not confirmed) | Tables, joins, field formats; test queries |
| **REST help (Swagger)** | `https://{server}/{instance}/api/help/v2/` and `/apps/resthelp/` on the tenant [S-forum] | Every service, method, parameter and schema for that release; try calls with an API key. Pilot first |
| **EpicCare** | Epicor's support portal (via the Customer Success Hub, `https://www.epicor.com/en-us/customers/`) [P-HUB] | Knowledge base articles (Solutions, Step by Step Procedures, FAQs, Quick Reference Guides, News and Alerts) [P-KAT]; support cases. Articles named in this file: KB0106846 (web links as attachments), KB0047344 (license types), KB0102348 and KB0048383 (alternate-method Get Details error) [S-forum] |
| **EpicWeb** | `https://epicweb.epicor.com/products/kinetic-erp/documentation/cloud` and `.../on-premises` [S-forum][P-CLOUDFAQ] | User guides and technical reference guides by release. Titles named on the forum: Kinetic REST Services Guide (v1 and v2), Material Requirements Planning Technical Reference Guide, Advanced Print Routing, Report Data Definition and SSRS guides, Kinetic Engineering user guide, Data Management Tool guide; cloud update notes and the cloud update schedule [S-forum][P-CLOUDFAQ]. User guides are being split by module [S-forum] |
| **Epicor Learning Center** | Sign up from `https://www.epicor.com/en-us/customers/epicor-learning/` [P-LRN] | Courses and learning paths for Engineering, Job Management, Document Management, BAQs, REST and Functions. "Customers with full access enjoy the entire learning catalog, while essential courses are available at no cost for others" [P-LRN] |
| **Knowledge on Demand videos** | `erpvideo.epicor.com`, public | Short videos, for example "Checking Out a Part in Part Maintenance" and "Understanding ECO Groups" [P-KOD] |
| **Epicor Ideas** | `epicor.ideas.aha.io` [S-forum] | Whether a gap (field help, upload errors) is known and voted on |
| **Epicor CPQ help** | `https://cpqhelp.zendesk.com/` (public) [P-CPQCAD] | CPQ CAD outputs, supported CAD versions, Kinetic integration |
| **EpiUsers.help** | `https://www.epiusers.help/`, public, free | Practitioner answers, code, traces; most [S-forum] facts here. Verify against help or a Pilot test |

---

## What a shop like this should adopt

1. **Kinetic is the record for part, revision, BOM, routing and released documents; CAD is the
   record for geometry.** An engineer releases a revision by approving and checking it in, with
   its PDF and cutting files attached to the revision at the same step.
2. **Revision attachments, one document type per file kind, released copies only** (section
   3.5). Choose Kinetic-managed storage (SharePoint, Google Drive or ECM, whichever is already
   licensed) over UNC links, so MES terminals and browsers open files without the Edge Agent.
3. **Confirm field lengths in the tenant before fixing a naming rule:** Part Number 50 (but
   plan for about 20 that prints in full), Revision 12, Drawing Number about 20. A file name can
   be longer than the part number, since the attachment holds the file name, not the part
   number field.
4. **Short-lived ECO groups,** one per change or per engineer per week, closed with Approve All
   and Check In, so methods load fast and locks don't linger.
5. **Decide when a job's documents freeze:** at Get Details (the default), or at release. Write
   it down; it decides what the floor sees after a revision change.
6. **Add `PartRev.DrawNum`, `JobAsmbl.RevisionNum` and a document list to the traveler** only
   after deciding whether printed drawings travel with it; printing attachments needs ECM with
   Advanced Print Routing or the Custom Solutions add-on.
7. **Before any integration:** a Pilot environment, one integration user, one API key with a
   narrow access scope, reused sessions, and a check of which license type the calls claim.
   Each monthly Kinetic update gets a re-test.
8. **Quote CADLink and NESTLink together** (one vendor, QBuild, for both sides), and ask each
   for the Kinetic public cloud references; compare with a small Function-plus-macro build.

---

## Questions this raises for the owner

1. **Which attachment types are set up?** Open Attachment Type Maintenance (System Management >
   Document Management) and note each type's Storage Type, Base URI and whether it is enabled
   and the company default. Then open Document Type Maintenance and list each document type
   and its storage type.
2. **Where are drawings attached today, and how many?** Build a BAQ on `XFileAttch` joined to
   `XFileRef` (on `XFileRefNum`), grouped by `RelatedToFile` and `DocTypeID`, with a count; export
   it to Excel. Sample ten `XFileName` values to see whether they are URLs, storage keys or UNC
   paths.
3. **What are the real field lengths?** In the Data Dictionary Viewer, open `Part`, `PartRev`
   and `JobHead`; screenshot or export `PartNum`, `PartDescription`, `RevisionNum`,
   `RevShortDesc`, `RevDescription`, `DrawNum` and `JobNum` with their formats.
4. **Is the Edge Agent installed on the office and shop-floor PCs?** Check one MES terminal and
   one engineering PC: do link attachments to the file share open from the browser?
5. **Which modules and licenses does the company own?** Ask the Epicor account manager, or check
   the licensing screen in the tenant, for: Document Management, Epicor ECM, SharePoint or
   Google Drive attachments, Advanced Print Routing, DMT, Epicor Functions (and Power
   Developer for C#), Product Configurator, Engineering Change Order, MES or Data Collection
   licenses, and Web Service licenses; and how many Default User licenses.
6. **Does the company configuration prevent changes to engineered jobs?** In Company
   Configuration, find the Job or Production settings for engineered jobs, and note the setting.
7. **How long do ECO groups stay open?** In Engineering Workbench, list the groups and how many
   revisions each has checked out.
8. **Are Use Part Rev and Track Inventory by Revision on?** Open five typical parts in Part
   Maintenance and note both check boxes.
9. **Which traveler is printed?** In Report Style Maintenance, open Job Traveler and note the
   default style, whether it is a copy (custom) and which RDD it uses.
10. **Does the floor use MES, and the Documents button?** Ask a lead whether operators open
    drawings from the Work Queue, and from which PCs.
11. **Are there API keys or integrations already?** Open the API key maintenance screen and list
    keys, scopes and the users they run as.
12. **Is there a Pilot environment, and is it refreshed?** Check the Epicor Cloud Management
    Portal for Pilot and its last database refresh.
13. **Who has EpicCare, EpicWeb and Epicor Learning Center logins,** and does the Learning
    Center account have the full catalog or only essential courses?
14. **Which families run through the Product Configurator?** Open Configurator Entry and export
    the list of configurators and the parts they serve.
15. **Has QBuild or Hypertherm quoted before?** Check purchasing records for CADLink, NESTLink
    or ProNest Data Sync quotes.

---

## Not found or unverified

- **Field lengths from Epicor's own data dictionary.** All lengths in section 1.7 are forum
   reports; `DrawNum` conflicts (20 in Kinetic, 25 in Epicor 9). `PartDescription`'s type
   wasn't found.
- **An Epicor statement on UNC links in the public cloud.** The Edge Agent behavior is from
  forum posts, including a 2022 reply from a poster identified as Epicor staff, not from
  documentation.
- **Whether a revision's attachments copy to jobs by a company setting,** and whether copying a
  SharePoint or Google Drive attachment uploads a second file.
- **The "Server Storage" type** named in one 2025 post: not defined anywhere found.
- **Published REST rate limits** for the public cloud, and whether Web Service licenses are
  still sold.
- **Exact API key and access scope screen names and menu paths** in Kinetic 2026.
- **Whether `ZDataField` is open to BAQs in the public cloud,** and whether REST `$metadata`
  carries field lengths.
- **Whether Epicor CPQ supports SOLIDWORKS 2025 or 2026;** its July 2026 table stops at 2024 SP5.
- **A CAD hook in Kinetic's built-in Product Configurator.**
- **Prices** for CADLink, NESTLink, ECM, Advanced Print Routing, the Job Traveler Attachments
  add-on, Epicor CPQ and Web Service licenses.
- **Which ProNest modules NESTLink needs,** and whether it runs on-premises beside ProNest Server.
- **Kinetic help pages themselves:** they open only inside a tenant and weren't read.
- **`PartRev` ECO field names** (`ECO`, `ECOGroup`) and **`Part.TrackInventoryByRevision`**:
  names inferred, not confirmed.

---

## Sources

All read 2026-12-04.

### Primary

| ID | Source | URL |
|---|---|---|
| P-UG10 | Epicor, *Epicor ERP User Guide, Application Part One*, 10.0.700 (2014): Engineering chapter (third-party copy) | https://www.ssh.com.mx/ftp_fiel/EPICOR%20Manuales/EpicorApplication_UserGuide_Part1of2_100700.pdf |
| P-RG600 | Epicor, *Epicor ERP 10.2.600 Release Guide* (October 2019), "Cloud Storage for Documents" (partner copy) | https://encompass-inc.com/wp-content/uploads/2020/11/Epicor-ERP-10.2.600-Release-Guide.pdf |
| P-RESTG | Epicor, *Kinetic REST Services Guide v.1*, 2022.2 (January 2023): License and SessionInfo headers (third-party copy) | copy of an Epicor REST services guide on a document-sharing site, read but not linked |
| P-CLOUDFAQ | Epicor, *Kinetic in the Public Cloud Buyer Guide FAQ* (2021-07-03), documentation and EpicWeb sections (partner copy) | https://content.encompass-inc.com/hubfs/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf?hsLang=en |
| P-PDM | Epicor, Kinetic Product Management (document control, CAD and PLM, configuration) | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/product-data-management/ |
| P-REST | Epicor, Open REST API | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/tools-and-technology/open-rest-api/ |
| P-ISV | Epicor, ISV directory: Epicor CADLink ("Cloud Enabled") | https://www.epicor.com/en/partners/isv-partners/directory/industry-category/manufacturing/epicor-cadlink/ |
| P-ISVG | Epicor, ISV Solution Gallery (Epicor PLM, Epicor PDM "Cloud Enabled") | https://www.epicor.com/en-us/partners/isv-partners/directory/ |
| P-NL | Epicor, NESTLink for Epicor Kinetic | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/ptw-nestlink/ |
| P-CPQ | Epicor, Epicor CPQ | https://www.epicor.com/en-us/products/digital-commerce/cpq/ |
| P-CPQCAD | Epicor CPQ help, "Understanding CAD Outputs" (updated 2026-07-14) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665038535437-Understanding-CAD-Outputs |
| P-CPQKIN | Epicor CPQ help, "About Epicor Kinetic & CPQ" (updated 2026-05-28) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665037880717-About-Epicor-Kinetic-CPQ |
| P-LRN | Epicor, Epicor Learning (Learning Center, Help and Support panel, Knowledge Agent) | https://www.epicor.com/en-us/customers/epicor-learning/ |
| P-HUB | Epicor, Customer Success Hub (EpicCare, EpicWeb, documentation) | https://www.epicor.com/en-us/customers/ |
| P-KAT | Epicor Learning course resource, "Knowledge Article Types in EpicCare" (search highlight only) | https://ondemand.epicor.com/courseResources/r2238_Knowledge%20Article%20Types%20in%20EpicCare_1.docx |
| P-KOD | Epicor, Knowledge on Demand: "Checking Out a Part in Part Maintenance"; "Understanding ECO Groups" | https://erpvideo.epicor.com/detail/video/5731606160001/checking-out-a-part-in-part-maintenance ; https://erpvideo.epicor.com/detail/videos/production-management/video/6099729469001/understanding-eco-groups |
| P-251 | Epicor blog, Release 2025.1 of Kinetic (smart client sunset May 2026) | https://www.epicor.com/en-us/blog/industries/kinetic-release-2025-1/ |
| P-252 | Epicor blog, Release 2025.2 of Kinetic (Power Tools Client: DMT, Functions, Advanced Print Routing, SDK Designer; Classic forms retired May 2026) | https://www.epicor.com/en-us/blog/industries/release-2025-2-of-kinetic/ |
| P-QB | QBuild, CADLink for Epicor | https://www.qbuildsoftware.com/cadlink/epicor-cadlink/ |
| P-QBF | QBuild, CADLink overview and FAQ (web-based architecture, licensing) | https://www.qbuildsoftware.com/cadlink/ |
| P-QBLI | QBuild, "NestLink for ProNest - Epicor Demo Video" (LinkedIn, 2025-02-05) | https://www.linkedin.com/posts/qbuild-software_nestlink-for-pronest-epicor-demo-video-activity-7292942440628424706-11q6 |
| P-HT | Hypertherm, ERP/MRP integration software (updated 2024-05-02) | https://www.hypertherm.com/products/software/pronest-erp-mrp-integration/ |
| P-HTS | Hypertherm, ProNest Server help | https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Databases/database_ProNestServer.htm |

### Secondary

| ID | Source | URL |
|---|---|---|
| S-NET | Netray, Epicor table reference and table explorer | https://netray.co/tools/epicor-erp-part-jobhead-orderhed-table-reference ; https://netray.co/tools/table-explorer/epicor |
| S-HB | Hyperbots, Epicor API guide (help URLs, `$metadata`) | https://blog.hyperbots.com/epicor-api-guide-rest-api-documentation-for-kinetic |
| S-NR | Netray, "Fix Epicor REST v2 API 401 Unauthorized" (API key scope) | https://netray.co/erp-help/epicor-rest-v2-api-401-unauthorized-fix |
| S-FL | Fluent ERP help, "Store Epicor attachments on SharePoint" | https://help.fluenterp.com/store-epicor-attachments-on-sharepoint-0ubfs |
| S-WCI | WCI knowledge base, Part BOM settings matrix (2024-06-21) | https://wcibags.atlassian.net/wiki/spaces/WCI/pages/827883521/Scheduling+In+Epicor |
| S-GIST | eltoraz, Inventor to DMT export (PartRev DMT fields), 2016 | https://gist.github.com/eltoraz/475d899be54519956d98e19c6472bb27 |
| S-GH | themachinist, attachments through business objects (XFileRef, Attachment BO) | https://github.com/themachinist/Using_Epicor_Business_Objects_Attachments/blob/master/EpicorUpdateAttachmentApplication/UpdateAttachmentForm.cs |
| S-EPA | Epaccsys (Epicor partner), NestLink integration | https://www.epaccsys.com/epicor-nestlink-nesting-software/ |
| S-OB | OpenBOM, integrations | https://www.openbom.com/integrations |
| S-SS | SharpSync, SOLIDWORKS PDM to Epicor (2024-05-02) | https://sharpsync.net/solidworks-pdm-epicor-integration/ |
| S-AL | Aletiq, integrations | https://www.aletiq.com/en/integration |
| S-AR | Arena marketplace, QBuild PLMSync | https://www.arenasolutions.com/solutions/marketplace/plmsync-qbuild/ |
| S-POD | WBSRocks podcast 925, Kinetic demo with CADLink (2026-10-28) | https://exa.ai/library/podcast/v7pfb86v0wx/episode/76cw868s5fl |
| S-ERPI | ERP Information, Epicor CPQ review (updated 2026-07-23) | https://www.erp-information.com/epicor-cpq |
| S-TCP | TCP, ETO, CTO and MTO in Epicor Kinetic (2026-11-18) | https://www.tcpamericas.com/en/blog/eto-cto-mto-epicor-kinetic |
| S-TOM | Tomerlin, Epicor Kinetic Product Configurator | https://tomerlin-erp.com/configurator/ |

### Epicor User Help Forum threads ([S-forum])

| Topic | URL |
|---|---|
| Revisions and effective dates; Use Part Rev | https://www.epiusers.help/t/epicor-bom-question-how-does-it-know-which-rev-to-choose-if-multiple-approved-revs-and-how-does-view-pull-as-assembly-impact-this/76449 |
| Quote picks latest approved revision by effective date (2024) | https://www.epiusers.help/t/quote-automatically-pull-latest-revision-when-quoting-a-part/113354 |
| Part revision control, Track Inventory by Revision (2025) | https://www.epiusers.help/t/part-revision-control/129148 |
| Job material revision; Get Details is a snapshot (2025) | https://www.epiusers.help/t/job-material-revision/130709 |
| Importing a part with a BOM into a job; Approve All and Check In (2021) | https://www.epiusers.help/t/how-to-import-a-part-with-a-bom-into-a-job/85091 |
| Job method made standard via Get Details (2024) | https://www.epiusers.help/t/jobmtl-to-partmtl/121397/2 |
| ECO groups stuck | https://www.epiusers.help/t/engineering-workbench-eco-groups-stuck/94671 |
| Plan and Pull as Assembly (2025) | https://www.epiusers.help/t/plan-as-assembly-and-pull-as-assembly/123320 |
| Phantom alternatives (help text, 2020) | https://www.epiusers.help/t/phantom-alternatives-for-made-to-stock-jobs/64007 |
| PartNum past 50 characters (2020) | https://www.epiusers.help/t/extend-part-number-past-50-characters/65956 |
| RevisionNum schema width 12 (2023) | https://www.epiusers.help/t/extended-properties-field-format/109524 |
| DrawNum label and length (2023) | https://www.epiusers.help/t/advice-new-label-for-the-field-drawnum-throughout-database/107511 |
| DrawNum 25 in Epicor 9 (2017) | https://www.epiusers.help/t/wants-to-update-drawing-number-field-with-ud-filed-in-part-table/37165 |
| Job number 14 characters (2023) | https://www.epiusers.help/t/configure-wbs-phase-job-numbers/69199/4 |
| ECOMtl.FindNum nvarchar(10) | https://www.epiusers.help/t/increase-size-of-nvarchar-field-ecomtl-findnum/51767 |
| Comment field width, x(1000) is max (2019) | https://www.epiusers.help/t/finding-the-true-column-width-for-a-comment-field/51858 |
| ZDataTable and ZDataField (2018) | https://www.epiusers.help/t/database-schema-table-and-fields/44237 |
| JobHead column descriptions incl. DrawNum (2022) | https://www.epiusers.help/t/jobhead-table-has-wrong-field-descriptions/90729 |
| Field help and Technical Details (2023, 2025) | https://www.epiusers.help/t/trying-to-find-sql-info-from-a-kinetic-window/101435 ; https://www.epiusers.help/t/field-help-missing/123777 ; https://www.epiusers.help/t/kinetic-field-help-is-still-missing/124209 |
| GetDetails parameters (2022) | https://www.epiusers.help/t/cant-figure-out-adding-assemblies-operations-to-jobs-created-with-the-rest-api/96247 |
| Function re-running Get Details on a job (2024) | https://www.epiusers.help/t/using-epicor-custom-functions-to-update-partopr-and-joboper/111368 |
| Get Details and MRP; BPM placement (2018) | https://www.epiusers.help/t/job-entry-actions-getdetails/50275 |
| Traveler RDD query and UD fields (2023) | https://www.epiusers.help/t/difficulty-getting-ud-field-onto-job-traveler/110179 |
| Adding a field to the traveler; Sync Dataset (2021) | https://www.epiusers.help/t/add-first-article-field-to-job-traveler/74244 |
| Barcodes missing in 2022.1 | https://www.epiusers.help/t/barcodes-in-ssrs-reports-in-kinetic-2022-1/94172 |
| SSRS upload in the cloud (2023, 2025, 2026) | https://www.epiusers.help/t/adding-a-custom-ssrs-subreport-in-the-cloud/103499 ; https://www.epiusers.help/t/modify-ssrs-report-kinetic-cloud/123126 ; https://www.epiusers.help/t/kinetic-ssrs-upload-error-question/122911 ; https://www.epiusers.help/t/is-ssrs-subreport-linking-possible-in-epicor-saas-cloud/132147 |
| Traveler printing PartRev attachments with ECM; Job Traveler Attachments add-on (2023) | https://www.epiusers.help/t/job-traveler-print-attachments-from-part-and-partrev/90087?page=3 |
| Attachments in Epicor, printing all (2023) | https://www.epiusers.help/t/attachments-in-epicor/103975?page=2 |
| MES Data Collection documents (2024) | https://www.epiusers.help/t/data-collection-mes-and-documents/115525 |
| Function deleting job attachments; AttachmentSvc, XFileAttch (2026) | https://www.epiusers.help/t/kinetic-function-to-delete-attachments-from-a-job/133900 |
| Snapshot attachments at job start (2024) | https://www.epiusers.help/t/is-my-logic-sound-how-would-you-do-it-etc/115329 |
| Work instructions as phantom pulled assemblies (2021) | https://www.epiusers.help/t/how-are-people-handling-assembly-or-process-instructions-in-epicor/82358/11 |
| Part attachments copied into methods (2023) | https://www.epiusers.help/t/part-attachments-automatically-getting-attached-in-method/101465 |
| XFileAttch keys for PartRev (2020) and JobMtl (2013) | https://www.epiusers.help/t/full-list-of-revisions-without-attachments/72540 ; https://www.epiusers.help/t/job-material-attachment-table-701-where-is-it/31156 |
| Copying order attachments to a job (2023) | https://www.epiusers.help/t/copy-order-entry-attachment-to-job-header/106271 |
| Storage types list, Filesystem not for cloud (2023) | https://www.epiusers.help/t/attaching-documents/101732 |
| Only the link is stored; SaaS options (2024) | https://www.epiusers.help/t/document-setup-sales-order-attachments/120678 |
| SharePoint attachment library structure (2025) | https://www.epiusers.help/t/how-to-check-whether-a-file-exists-in-a-sharepoint-folder-from-a-kinetic-function/128890 |
| Changing storage method breaks old attachments (2023) | https://www.epiusers.help/t/new-attachment-type-added-now-i-cant-open-old-attachments/109168 |
| Attachment storage options and ECM pricing (2024) | https://www.epiusers.help/t/attachment-storage/115896 |
| Upload size in the cloud (2024) | https://epiusers.help/t/document-attachments-greater-than-175-mb-in-epicor-kinetic-cloud/115608 |
| Local files, Edge Agent, client vs server file system (2022 to 2023) | https://www.epiusers.help/t/kinetic-can-not-open-local-files-or-folders-migration-path/87305 |
| UNC links through Edge Agent (2023, 2024) | https://www.epiusers.help/t/kinetic-display-unc-path-and-use-nav-link-to-open-path-in-browser-when-clicked/109684 ; https://www.epiusers.help/t/kinetic-application-studio-dynamic-link-to-network-file/114662 ; https://www.epiusers.help/t/2023-1-5-document-attachments-edge-agent-1-2-416-0-working-well/103928 |
| Edge Agent and web links; KB0106846 (2025) | https://www.epiusers.help/t/edge-client-now-required-to-open-web-pages-in-attachments/122624 |
| Edge Agent after 2026.1 | https://www.epiusers.help/t/edge-agent-after-2026-1/131097 |
| Edge Agent not needed to attach (2026) | https://www.epiusers.help/t/edge-agent-attachments/135966 |
| Cloud-ready connection to a local file server (2026) | https://www.epiusers.help/t/getting-cloud-ready-setting-up-connection-to-local-fileserver-for-kinetic-2025-2/136175 |
| Edge Agent and full paths (identified Epicor developer, 2024) | https://www.epiusers.help/t/2024-2/120757/90 |
| Custom attachment service; SOLIDWORKS PDM links (2025 to 2026) | https://www.epiusers.help/t/custom-attachment-service/130757 |
| REST help URLs (2022, 2023, 2024) | https://www.epiusers.help/t/woking-with-api-ver2/87658 ; https://www.epiusers.help/t/list-of-all-business-objects-rest-api/106542 ; https://www.epiusers.help/t/url-functioncall/110974 |
| JobEntrySvc and REST, Epicor staff (2019) | https://www.epiusers.help/t/jobentrysvc-for-rest-needs-documentation/55854 |
| REST license question; KB0047344 (2021) | https://www.epiusers.help/t/rest-license-question/84859 |
| Web Service vs normal license (2024 to 2025) | https://www.epiusers.help/t/web-service-license-vs-normal-api-license/112214 |
| License type header and sessions (2020) | https://www.epiusers.help/t/how-do-you-add-a-specific-license-type-to-a-rest-web-app-integration/65347 |
| Persistent session; Web Service licenses not sold (2026) | https://www.epiusers.help/t/persistent-session-for-api-usage/132550 |
| Creating PartMtl through REST; EngWorkBench sequence (2018 to 2019) | https://www.epiusers.help/t/creating-partmtl-through-the-rest-api/50338 |
| EngWorkBench CheckOut and GetDatasetForTree in code (2023) | https://www.epiusers.help/t/call-business-object-within-bpm-using-c-help-needed/106318 |
| ECOMtl update via REST, UpdateExt (2025) | https://www.epiusers.help/t/use-rest-api-to-modify-ecomtl-qtyper-value-erp-bo-engworkbenchsvc/128049 |
| PartMtl only through Engineering Workbench (2020) | https://www.epiusers.help/t/10-2-4-partmtl-rest-api/64347 |
| Create part revision error (RevisionNum input) | https://www.epiusers.help/t/create-part-rev-error/105516 |
| Exporting SOLIDWORKS BOMs into Epicor (2022) | https://www.epiusers.help/t/exporting-solidworks-bills-of-materials-into-epicor-erp/89183 |
| BOM flags, MRP technical reference (2023, 2025) | https://www.epiusers.help/t/bom-flag/106037 |
| User guides and tech refs on EpicWeb (2023, 2024) | https://www.epiusers.help/t/2024-1-user-guides-and-tech-ref-documents-available-on-epicweb/115483 ; https://www.epiusers.help/t/tech-reference-guide-def-rev/102330 |
| Get Details with alternate method; KB0102348, KB0048383 (2023) | https://www.epiusers.help/t/bl-exception-error-when-using-alternate-method/104553 |
