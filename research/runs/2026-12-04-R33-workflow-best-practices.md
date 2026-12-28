# Verification: R33 workflow best practices (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on licensing, parametric design, automation, data management, ERP links and scaling. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| "SOLIDWORKS Design Professional" is product 5MB-SPXW, and each standalone or network seat grants one PDM Standard CAD Editor license "if applicable" | verified | Dassault, *Offering Specific Terms for SOLIDWORKS Desktop Release 2026* |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# CAD-to-floor workflow: options and best practice

Research for the owner's request of 2026-12-04: "look at general best practices for all, we want
to keep things parametric, automatic, and synced up if possible, everything for a workflow we
might want scalable." It covers SOLIDWORKS, AutoCAD LT, ProNest and Epicor Kinetic together, for
a two-engineer shop that makes many made-to-order variants of standard families. Research only:
nothing has been bought, installed or changed. Written 2026-12-04; every source was read that
day.

The companion reviews in this folder go deeper on each program's settings:
`solidworks.md`, `autocad-lt.md` and `pronest.md`. This file doesn't repeat their 120-odd setting
decisions. It covers licensing, parametric methods, automation, data management, integration and
scale, and ends with three target architectures.

Source tags: **[P]** is primary (the vendor's own documentation, license terms, price page or
release notes). **[S]** is secondary (a reseller, a partner, a forum). Every claim names its
source in the list at the end. "Not found" means it was searched for and not found.

---

## One-page summary

**What a customer has.** In Dassault's license terms for SOLIDWORKS 2026 (November 2025),
"SOLIDWORKS Design Professional" is the **desktop** product (product number 5MB-SPXW). The old
desktop "SOLIDWORKS Professional" took that name on 2025-11-15 [P-OST][S-CAD]. It can be held three
ways: a **device license** (a perpetual license plus yearly subscription, or a term license,
activated by serial number on one PC), a **SolidNetWork** floating license served from a
license server, or a **single-user license** tied to a person's 3DEXPERIENCE ID. Which way the
company holds it decides several answers below. Each Professional device seat includes one
SOLIDWORKS **PDM Standard** CAD Editor license, one **Visualize Standard** and one **CAM Standard**
add-on [P-OST]. Local data management (PDM Standard) is "available only with a device license"
[P-MX]. Design Checker, the full Task Scheduler and Toolbox are all in Professional, not in
Standard [P-DC][P-TSL][P-MX].

**What changes the questions to ask.**

1. **The license type, not the tier, is now the open question.** Whether the seats are device or
   single-user, perpetual or term, and whether the yearly subscription is paid up decides four
   things: whether PDM Standard is free to use (device only), whether the cloud collaboration
   apps work (a perpetual license must be current on its yearly charge), how a reinstall goes
   (deactivate by serial number, or sign in with a 3DEXPERIENCE ID), and the yearly reactivation
   that every perpetual license now needs [P-OST][P-MX][P-IG].
2. **PDM Standard may already be paid for, but it can't feed Epicor.** It has no API, no
   automated import or export, no automated tasks (such as PDF or DXF conversion), no email
   notices and no AutoCAD add-in. It allows one workflow, ten states and two revision schemes
   [P-PDMT]. Every off-the-shelf CAD-to-Epicor connector found either runs from inside
   SOLIDWORKS or needs **PDM Professional** [P-CADL].
3. **Epicor's public cloud has no direct database access.** Integrations go through the REST
   API, BAQs or Epicor's Automation Studio. A read-only replica copy is a paid option
   [P-EPC][P-REST][P-AS]. Kinetic in the cloud now updates **monthly** [P-EKC]. Any tool that
   expects an ODBC link to the ERP database won't work unchanged: DriveWorks Pro's ODBC rules,
   for one [P-DW], and possibly ProNest Data Sync, whose link method Hypertherm doesn't publish.
   Ask each vendor how their product reaches Kinetic in the cloud.
4. **A "file name = part number" rule collides with configurations.** One
   multi-configuration part holds many part numbers in one file. In 3DEXPERIENCE, configurations
   also become "CAD family" objects with their own lifecycle rules [P-CFG][P-CADF].
   SOLIDWORKS 2026 can split configurations into one file each [P-SPLIT]. The owner must choose
   how a family of variants is stored before building any parametric library.
5. **A family's rules should live in one place.** The company already uses Epicor's Product
   Configurator for some products. SOLIDWORKS design tables, DriveWorks rules and the Epicor
   configurator can each hold the same rules. Holding them in two places is the main way
   "parametric" stops being "synced". No published, off-the-shelf link from Epicor's built-in
   Product Configurator to SOLIDWORKS was found. Epicor's separate CPQ product (formerly KBMax)
   and DriveWorks Pro are the vendor routes [P-EPM][S-CPQ][P-DW].
6. **Google Drive isn't a place for live SOLIDWORKS files.** Resellers call working on CAD files
   in sync folders "bad practice": broken references, conflicts and corrupt saves [S-GE][S-SW].
   Kinetic in the cloud can store **attachments** in Google Drive, SharePoint or Epicor ECM, but
   not on the office file server [S-ATT]. That shapes where released PDFs and DXFs go.
7. **The Task Scheduler can't make flat-pattern DXFs.** Its Export Files task writes DXF and DWG
   from **drawings** only [P-TSX]. The cutting DXFs ProNest needs come from a macro or the API,
   which the company would write and maintain.

**Recommended direction.** Do the disciplined-share level now. It costs no new software and
makes every later step easier. Answer the licensing questions next, because PDM Standard
and cloud services may already be included. Price the middle level only after the owner says
which data must sync automatically and which can be checked by hand. Of the products found, only
Dassault's named-user SOLIDWORKS prices are published. Every integration product (CADLink,
NESTLink, ProNest Data Sync and modules, DriveWorks Solo and Pro, PDM Professional) is
**quote-only: prices not found**.

---

## 1. SOLIDWORKS licensing and tiers in 2026

### 1.1 What "SOLIDWORKS Design Professional" is

- **The desktop product's current name.** Dassault's *Offering Specific Terms for SOLIDWORKS
  Desktop Release 2026* (dated November 2025) lists "SOLIDWORKS Design Standard (5MB-SWXW)",
  "SOLIDWORKS Design Professional (5MB-SPXW)" and "SOLIDWORKS Design Premium (5MB-SMXW)" under the
  portfolio "SOLIDWORKS Desktop" [P-OST]. The 2026 help is titled "SOLIDWORKS Design Help"
  throughout [P-TS].
- **The rename date.** "As of November 15, 2025, Dassault Systèmes unified the product naming
  under SOLIDWORKS Design Standard, SOLIDWORKS Design Professional and SOLIDWORKS Design Premium"
  [S-CAD]. The same names now cover both the desktop (device) offering and the cloud-connected
  single-user offering [S-CAD][P-STORE].
- **A fourth tier, Ultimate,** sits above Premium. It adds cloud release and product-structure
  management [P-MX].
- **"2026 SP5.2"** reads like a desktop service-pack number. How it was licensed can't be told
  from the version alone (see 1.4).

### 1.2 What each tier includes (2026)

From the SOLIDWORKS Design product matrix (October 2025; it states "This information applies to
SOLIDWORKS Design and SOLIDWORKS Design with Cloud Services") [P-MX], the 2026 help and the 2026
license terms:

| Capability | Standard | Professional | Premium | Source |
|---|---|---|---|---|
| Parts, assemblies, drawings, sheet metal, weldments, configurations, design tables | Yes | Yes | Yes | P-MX, P-CFG |
| Toolbox ("Intelligent CAD Libraries", fasteners) | No | Yes | Yes | P-MX, P-TBX |
| Design Checker ("CAD Standards and Drawings Checking") | No | Yes | Yes | P-DC: "available in SOLIDWORKS Design Professional, SOLIDWORKS Design Premium, and SOLIDWORKS Design Ultimate only" |
| Task Scheduler, all tasks | Convert Files only | Yes | Yes | P-TSL |
| Costing, tolerance stack-up, reverse engineering | No | Yes | Yes | P-MX |
| PDM Standard (local data management) | No | Yes, device license only | Yes, device license only | P-MX, P-OST |
| Cloud storage, revisions, lifecycle ("Store and Revise", "Data and Lifecycle Management") | Yes | Yes | Yes | P-MX |
| Sheet-metal nesting and NC programming (cloud) | Yes | Yes | Yes | P-MX; P-OST names it "NC Shop Floor Programmer" |
| Visualize Standard (rendering) | No | Yes | Yes | P-OST Table 1; P-DT |
| CAM Standard add-on | Yes | Yes | Yes | P-OST Table 1 |
| Simulation, motion, routing | No | No | Yes | P-MX |
| DriveWorksXpress | Yes | Yes | Yes | S-GEDW: "Included at no additional cost with all SOLIDWORKS licenses"; P-DWP: "Free entry-level design automation included inside SOLIDWORKS" |
| eDrawings Professional | Not stated in the 2026 matrix | Not found for 2026 | Not found for 2026 | S-GEPK lists it with Professional (undated) |

Two notes. The license terms grant **one PDM Standard CAD Editor (SolidNetWork) license per
Professional or Premium seat**. Other bundled items depend on being "current on ALC" (the yearly
charge) or on a yearly or quarterly license [P-OST §2.2.1]. The 2026 Task Scheduler page adds
that only Professional and above can "Distribute Convert Files and 3DEXPERIENCE Transition tasks
between multiple computers" [P-TS].

### 1.3 License types and what each means

| Type | How it works | New user | Reinstall or new PC | Source |
|---|---|---|---|---|
| **Device, perpetual (PLC plus yearly ALC)** | Serial number activated on one machine. "A perpetual license never expires but needs to be reactivated" once a year since SOLIDWORKS 2022. The yearly ALC pays for support and new releases | A license follows the machine, not the person | "Deactivate the license before removing the SOLIDWORKS Design installation", then activate on the new PC. If the old disk died, "reactivation is still successful in most cases", or the reseller helps | P-OST §6.2, P-IG |
| **Device, term (TBL or YLC)** | Same activation, for a fixed term. Lower cost up front; "flexibility to change products at the end of each term" | As above | As above | P-DT, P-OST §6.2 |
| **SolidNetWork (SNL)** | Floating licenses served by the SolidNetWork License Manager on a server; clients name `port@server`. Licenses can be borrowed for travel. The server "is subject to a one-time fee payment" | Anyone on the network, up to the number of seats | Reinstall the client and point it at the server; move the server by deactivating and reactivating | P-OST §2.2.2, P-IG |
| **Single user (named user, 3DEXPERIENCE ID)** | "Your license is tied to your 3DEXPERIENCE ID", usable on several devices, with offline use. Yearly subscription | Assign the role to the person's ID; a seat can move to another user after 30 days | Sign in on the new PC; nothing to deactivate | P-STORE, P-FAQ |

**Published prices (named user, yearly, USD, before tax):** Standard $2,820; Professional
$3,456; Premium $4,716 [P-STORE]. Device-license prices (perpetual, yearly ALC or term) and the
SNL server fee aren't published. Resellers quote them: **not found**.

**What the type changes downstream:**

- **PDM Standard** works only with a device license [P-MX].
- **Cloud Services** (3DEXPERIENCE apps: 3DSwymer, Collaborative Industry Innovator,
  Collaborative Designer for SOLIDWORKS and NC Shop Floor Programmer) come with "SOLIDWORKS
  Design ... with Cloud Services" packages. For perpetual licences, "access to those Online
  Services is granted only if Customer is current on ALC payment" [P-OST §2.2.8]. New Design
  seats include Cloud Services; a device license switches the connection on "when ready"
  [S-CAD][S-SWCS]. Included cloud storage per user: **not found** in a primary source.
- **Single-user installs behave differently.** Task Scheduler opens only from inside SOLIDWORKS;
  some multi-user and external-reference options aren't available; design-table comments and
  linked equation files work differently [P-TS][P-MU][P-DTC][P-EQS].
- **Every perpetual license must reactivate yearly** or it stops until reactivated [P-OST §2.1].
  Put that date on a calendar.

### 1.4 How to tell which type a company has

Read *Help > Licenses* in SOLIDWORKS on each PC. A device license shows a serial number and can be
deactivated there; an SNL client names a `port@server`; a single-user install is signed in to a
3DEXPERIENCE ID [P-IG][P-TS]. The reseller's invoice says whether the seats are perpetual with a
current yearly charge, or a term. Confirm **both** seats: whether the second engineer also has
Professional decides whether there are two PDM Standard licenses and two Design Checker seats.

---

## 2. Parametric design for families of custom variants

### 2.1 The tools, smallest first

| Method | What it does | Scales to | Breaks when | Source |
|---|---|---|---|---|
| **Equations and global variables** | Drive dimensions from named values; global variables can be configured per configuration | One part or assembly's internal logic | Logic is copied between files by hand | P-EQ, P-GV |
| **Linked equation files** | Export equations to a text file and "Link to external file, so that changes to the text file are propagated to the model" (not for 3DEXPERIENCE installs) | Shared constants across a family: gauge tables, clearances, standard widths | The file moves, or single-user installs are used | P-EQS |
| **Configurations** | "Families of parts with different dimensions, features, and properties, including custom properties" in one file | Tens of variants of one part | Every variant needs its own part number under "file name = part number"; huge files; multi-user edits collide | P-CFG |
| **Design tables (Excel)** | Configurations driven from an embedded worksheet: dimensions, suppression, Hole Wizard sizes, materials, custom properties, part number in the BOM, equations. The table is embedded, "not linked to the original Excel file" unless linked | A catalog of standard sizes | Excel isn't installed; names drift; two people edit the same file; rules are duplicated in Epicor | P-DTC, P-EQDT |
| **Configuration Publisher** | A custom selection form for inserting the right configuration into an assembly | Making a large configured part usable | — | P-CPUB |
| **Split Configurations** (2026) | Splits each configuration into its own file named `<file>.<config>.SLDPRT` and updates where-used | Moving to one file per part number | The output names follow SOLIDWORKS's pattern, not the company's, unless renamed | P-SPLIT |
| **Library features (`.sldlfp`)** | Reusable feature sets such as slots, hole patterns or mounting tabs | Repeated features across families | — | P-LIB |
| **DriveWorksXpress** (free) | Captures a master model; rules drive dimensions, features and properties; creates new files from a form, with one drawing per part | A few simple families | No real-time preview, no tables or external data, no outputs beyond SOLIDWORKS files, no sharing or server | S-GEDW |
| **DriveWorks Solo** (paid add-in) | Adds a project designer, data tables, documents such as quotes and BOMs, and PDF, DXF and STEP outputs | One engineer automating several families | Runs on one desktop; no web; no ERP link | P-DW, S-GEDW |
| **DriveWorks Pro** (paid, server) | Adds a web configurator, ODBC data in rules, export to ODBC, "3rd party system Integration through web services", and a Windows Server | Sales or customers configuring, and output generated without an engineer | Needs a server and an administrator; ODBC can't reach Kinetic cloud's database, so web services (REST) would be the route | P-DW, P-EPC |

DriveWorks prices: **not found**; resellers quote them. Models and rules move up from Xpress to
Solo to Pro without being rebuilt [S-GEDW].

### 2.2 The Epicor side

Kinetic's Configurator "enables on-the-fly configuration of highly customizable and dimensional
products via a straightforward question and answer evaluation", and the configured
manufacturing details flow on to purchasing and production. Epicor CPQ "extends configuration
capabilities" [P-EPM]. Epicor CPQ (formerly KBMax) advertises generating "sales drawings, CAD
files, Bill of Materials" with SOLIDWORKS among the supported CAD systems [S-CPQ]. How its CAD
connection is set up wasn't found in Epicor's documentation. **No documented link from Kinetic's
built-in Product Configurator to SOLIDWORKS was found.**

### 2.3 What scales and what breaks: best practice for a small shop

- **One master per family, one source of rules.** Decide whether a family's rules live in Epicor
  (sales configures, and engineering's model follows) or in CAD (engineering's model drives, and
  Epicor gets the result). Rules in both drift apart. This is a design judgment drawn from the
  sources above, not a vendor statement.
- **Standard sizes as configurations; one-offs as copies.** A design table suits a fixed
  catalog (screen panel sizes, gauge and opening combinations). A true custom order is usually
  better as a new part copied from the master, given its own part number, so the released
  file never changes.
- **Name what Excel drives exactly.** "The names of dimensions, features, components, and
  configurations must match the name in the model" [P-DTC]. A renamed sketch silently breaks the
  table, so the family's master needs a short note on which names are fixed.
- **Keep shared constants in linked equation files on the share.** One gauge or opening table
  then feeds every family [P-EQS]. That works only with device-installed SOLIDWORKS.
- **Think ahead about the cloud.** If the company may move to 3DEXPERIENCE, configurations
  become CAD family objects. Lifecycle actions on one variant then apply to the whole family
  [P-CADF], and the 3DEXPERIENCE Transition task "modifies custom properties and configuration
  behavior" [P-TST]. Heavily configured files are harder to move than one-file-per-part
  families.

---

## 3. Automation

### 3.1 SOLIDWORKS

- **Task Scheduler** (Professional and above for everything beyond file conversion [P-TSL]).
  Tasks include Export Files, Update Custom Properties, Create Drawings, Print Files, Design
  Checker, Run Custom Task (a macro or a program) and Update Files. Tasks run on a schedule
  (once, daily, weekly or monthly), and "your computer must be on at the scheduled start time"
  [P-TSK][P-TSCP]. **Export Files writes DXF and DWG only from drawings**; PDF, STEP, IGES and
  others from parts and assemblies [P-TSX]. Batch PDFs of drawings and STEP of parts suit the
  Task Scheduler. Flat-pattern cutting DXFs don't.
- **Macros and the API** for flat-pattern DXF export, property filling and batch STEP or PDF.
  The public `business-apps` skill's `solidworks-automation` module covers the mechanics (open,
  check load errors, export the flat pattern, release COM objects). A macro can run from the Task
  Scheduler's Run Custom Task [P-TSK]. A macro is company code: keep it on the share, under
  version control, with one owner.
- **Design Checker** is standards enforcement without PDM. Build a `.swstd` file, or learn one
  from a finished template, and check documents by hand or as a scheduled task. It can
  auto-correct some failures [P-DC][P-TSK].
- **The Settings Administrator and administrative images** push identical options and
  installs to each seat. An admin image installs "from a single network location", and clients
  update automatically when the image's share is updated; the image path must be under 58
  characters [P-AI]. Details are in `solidworks.md`, decisions 4 and 5.

### 3.2 AutoCAD LT 2027

The companion review verified this against the LT 2027 help (`autocad-lt.md`, decisions 29, 30,
33 and 34). In short: AutoLISP and DCL run in LT for Windows. "Most VL, VLA, VLAX and VLR
functions" work; compiled FAS and VLX run, but compiling needs full AutoCAD. There is no VLIDE,
no ActiveX object creation (`vlax-create-object`), no .NET, ObjectARX or VBA, no CAD Standards
checker, no Action Recorder, no data extraction and no user profiles. Scripts (`.scr`) and
`acadlt.lsp` / `acadltdoc.lsp` start-up files work. So a company LISP library on the share can
set up every session and check a drawing's layers and units before a cutting DXF goes to ProNest.
It can't read SOLIDWORKS or Epicor data.

**Licensing:** AutoCAD LT is a subscription (desktop, web and mobile). Each subscription can
install the three previous versions [P-ACF]. Full AutoCAD lists at $2,095 a year (Autodesk FAQ,
read through a search extract; the page's own text didn't show the figure when fetched) and adds
the toolsets, 3D and the full automation APIs [P-ACF]. The US list price of LT wasn't confirmed
on an Autodesk page; secondary listings give $480 to $540 a year [S-LTP]. Full AutoCAD is worth
pricing only if LT's limits start to cost engineer time.

### 3.3 ProNest

From the companion review (`pronest.md`, decisions 1, 2, 20, 24 and 28), checked against
Hypertherm's brochures in this folder:

- **Edition gates everything.** ProNest LT can't connect to an ERP, keep plate inventory or
  process work orders. Full ProNest is perpetual or network-licensed [P-PN2].
- **Modules:** Advanced Automatic Nesting, Nesting System Optimization, the Advanced
  Productivity Pack (common-line, chain and bridge cutting, skeleton cut-up), Data Sync, Plate
  Inventory, Work Order Processing, Production Manager, Quote Manager and a SOLIDWORKS interface
  [P-PN3]. Collision avoidance is standard from ProNest 2027 and was a separate item in 2025
  [P-PN4].
- **ERP:** "Data Sync is required for all ProNest integrations with third-party ERP/MRP/MES
  software" (Data Sync brochure) [P-PN11]. The ERP brochure says "Required for most
  integrations" and "some integrations may take longer, or require custom development work"
  [P-PN10]. Work Order Processing "uses the Data Sync module to connect ProNest directly to your
  ERP/MRP/MES system and import work order information" [P-PN13]. **How Data Sync connects (files,
  database or API) isn't published.** Whether it can reach Kinetic in Epicor's cloud, which has no
  direct database access, must be asked of Hypertherm.
- **Prices:** Hypertherm publishes none; modules are quoted [P-PN3]. **Not found.**
- **The SOLIDWORKS interface module** imports `.sldprt` directly but needs a SOLIDWORKS license
  on the ProNest PC [P-PN18]. DXF export avoids that.

---

## 4. Sync and a single source of truth

### 4.1 Data management options

| Option | What it gives | What it needs | Limits | Cost |
|---|---|---|---|---|
| **Disciplined share** (today) | One UNC share, one folder per family, file name = part number, read-only standards folder; SOLIDWORKS multi-user environment ("read/write access control and tracking for two or more users") | The office server and its backups; written rules | Nothing enforces the rules; no check-in, no version history beyond server backups; a network drop during a save can leave a file unrecoverable [S-MLC] | None |
| **SOLIDWORKS PDM Standard** | Vault with check-in and check-out, versions, one workflow with up to 10 states, two revision schemes, eDrawings preview, offline mode, Copy Tree | Device-licensed Professional or Premium seats (one CAD Editor license each); a Windows machine running SQL Server Express (1 GB RAM, 10 GB database limits), archive and database servers, and the SolidNetWork License Manager | No API, no automated data import or export, no automated tasks, no email notices, no Active Directory login, no web client, no AutoCAD add-in; designed for "less than 20 concurrent users" | Possibly already licensed [P-OST]. Server, Windows and admin time are extra |
| **SOLIDWORKS PDM Professional** | Unlimited workflows, API, automated tasks (PDF and DXF on state change), data import and export (the ERP hook), web client, AutoCAD and Office add-ins, Active Directory, email | SQL Server Standard (a separate Microsoft license), the same server roles, CAD Editor licenses per user | Admin skill; a server to maintain | Quote only: **not found** |
| **3DEXPERIENCE cloud (Cloud Services)** | CAD-aware cloud storage, file locks, revisions, maturity states, change actions, issues, routes; share-and-markup with anyone; nothing to host | Subscription current (perpetual) or included (new seats); internet; a migration with the 3DEXPERIENCE Transition task | Configurations become CAD families; storage allowance not found in a primary source; some desktop options don't apply to platform installs | Included with new or current seats [P-OST][P-DT]; extra roles quoted |
| **Google Drive sync folders** | Off-site copies | — | Resellers: working live on CAD files there is "bad practice", with corrupt saves and broken references [S-GE][S-SW] | Already owned |

Sources for the PDM rows: the 2026 help tables [P-PDM][P-PDMT][P-PDMS]. Upgrading a PDM
Standard vault to Professional needs no data migration, but a Professional vault can't go back
to Standard [S-PDMUP].

### 4.2 CAD to Epicor Kinetic (part master, BOM, revisions, attachments)

**The constraint.** Kinetic in Epicor's public cloud: "Customers are not able to log in to a
server in the cloud, open SSMS, and run a Select statement or create an ODBC report directly off
the database". A read-only replica database is an option to ask Epicor about; otherwise BAQs or
the REST API [S-EPC, a partner's copy of Epicor's buyer FAQ, 2021; confirmed by EpiUsers posts,
2026-01-28]. "All Kinetic services, including business objects, processes, reports, BAQs, and
Epicor Functions, are accessible through REST endpoints", controlled by API keys and scopes
[P-REST]. Kinetic in the cloud moved to monthly releases from May 2026 [P-EKC], so every
integration is retested monthly or bought from a vendor who does that.

| Route | What it syncs | Needs | Cloud Kinetic | Cost |
|---|---|---|---|---|
| **Manual entry, checked at release** (the simplest) | Whatever the engineer keys | Discipline; a release checklist | Yes | Time |
| **SOLIDWORKS macro → CSV → Epicor DMT** | Parts, revisions, BOMs as CSV loads (a user describes a VB macro that exports the BOM to CSV, then DMT imports it) | DMT license (not checked); a person to run it | DMT works against the cloud: not confirmed | Not found |
| **Macro or small program → Kinetic REST** (or an Epicor Function called by REST) | Part, PartRev, BOM (ECO) and attachment links, as designed | API key; company code; testing after monthly updates | Yes [P-REST] | Development time |
| **Epicor Automation Studio** (Workato) | Recipes between Kinetic and 1,000+ apps; an on-premises agent reaches office folders "without having to open ports" | Automation Studio subscription | Yes [P-AS] | Not found |
| **Epicor CADLink** (by QBuild, sold through Epicor) | Item master and BOM "with a simple click", live comparison, auto part numbering, ECN manager, custom field mapping, optional MBoM and routing | Works from inside SOLIDWORKS, AutoCAD and others, or from SOLIDWORKS **PDM Professional** | Not stated by Epicor or QBuild; ask | Quote only: **not found** |
| **Epicor PLM** (PRO.FILE by Revalize, white-labeled by Epicor) | Full PLM with "native Epicor Kinetic and E10 connectivity" and CAD add-ins including SOLIDWORKS and AutoCAD | A PLM system, its administration and a partner | Not stated | Not found |
| **Other connectors naming Epicor:** OpenBOM (cloud BOM, Epicor through the vdR Nexus integration platform, "separate subscription"), SharpSync (cloud, SOLIDWORKS PDM to Epicor), Agni Link (Epicor "planned"), COUNTERPART | BOMs and items | Varies; SharpSync names SOLIDWORKS PDM | Varies; ask | Not found |

Sources: P-CADL, P-EPM, S-QB, S-GECL, S-ECS (2026-08-24), S-PRO, S-OB, S-SS, S-AGNI, S-DMT.

**Attachments.** Community posts list Kinetic attachment storage types as SharePoint, Epicor
ECM, Google Drive and Dropbox, "Filesystem (not for cloud version)" [S-ATT]. With Google
Workspace, released PDFs and DXFs could be linked to Epicor parts through a Google Drive
attachment type, kept as **released copies**, never as the live CAD files. How the company
attaches drawings to parts today wasn't found in this review.

### 4.3 ProNest to Epicor

| Route | Notes | Source |
|---|---|---|
| Manual | Engineers read Epicor jobs and build ProNest jobs; results keyed back | pronest.md #28 |
| ProNest Data Sync (+ Work Order Processing, Plate Inventory) | Required for ERP integration; link method unpublished; reaching cloud Kinetic must be confirmed | P-PN10, P-PN11, P-PN13 |
| **NESTLink for Epicor Kinetic** (QBuild, sold through Epicor) | "Generate work orders directly from Epicor Kinetic", record material and scrap, update job materials and labor, sync part and sheet stock, "secure API-based integration" | P-NL; ProNest named as supported per pronest.md [P39] |
| Custom, through Kinetic REST | BAQ export to CSV for ProNest import, results back by REST | P-REST |

Prices: **not found** for any of them.

---

## 5. Scalability and transfer

- **Onboarding a new engineer.** Everything a new seat needs should come from the share:
  admin image (SOLIDWORKS), deployment image (LT), settings file, templates, standards
  folder, macros and a one-page checklist. That makes a seat repeatable in an afternoon. A
  named-user license makes onboarding an ID assignment; a device license moves with the PC
  [P-AI][P-IG][P-FAQ]. PDM, if adopted, adds a vault view and a user account.
- **Reinstalling a PC.** Device license: deactivate first (*Help > Licenses > Deactivate*); if
  that can't be done, reactivation usually succeeds or the reseller helps [P-IG]. SNL: nothing
  per client. Named user: sign in. ProNest: by key or license server; ask Hypertherm before
  wiping a PC that holds a software key (pronest.md #4).
- **Version upgrades.** Both SOLIDWORKS seats move together, because a file saved in a newer
  major release won't open in an older one (solidworks.md #1). Each Professional device seat
  gets updates only while the yearly ALC is current [P-OST §6.2]. The Task Scheduler's Convert
  Files task (any license) and the Upgrade Assistant test a migration first [P-TSK]. AutoCAD LT
  subscribers can install the three previous versions [P-ACF]. Kinetic updates monthly whether
  or not the company is ready [P-EKC]: integrations need a monthly retest in Pilot.
- **Backups and disaster recovery.** The CISA small-business guidance: 3 copies, 2 media types,
  1 off-site, automatic, tested restores, able "to roll back data at least seven days" [P-CISA].
  Without PDM, versioned server snapshots are the only history of a CAD file, so their
  retention is a CAD decision, not only an IT one. Protect the ProNest database and the PDM SQL
  database (if adopted) by their own documented backup steps (pronest.md, PDM admin guide).
  SOLIDWORKS's own auto-recover and backup folders must be local (solidworks.md #6).
- **Enforcing standards as the team grows.** In order of strength: written rules → templates and
  the read-only standards folder → Design Checker before release (SOLIDWORKS) and a LISP check
  (LT) → PDM workflow states that only a checker can move → an integration that refuses bad
  data at the ERP boundary. Each step works without the next.
- **Small-shop best practice, not enterprise.** Two engineers don't need replication, multi-site
  or a PLM. They need one place for files, one numbering rule, one release step, one backup they
  have restored from, and automation only where it saves recurring time. That is a judgment from
  the sources, not a vendor statement.

---

## 6. Target architecture: three levels

Admin time and risk below are this review's judgment, not measured or quoted figures.

### Level 1: now, with what they have

- **Files:** one UNC share; per-family folders; file name = part number; released PDFs, DXFs
  and STEPs written to a `Released` area by macro or Task Scheduler. Live CAD stays off Google
  Drive.
- **SOLIDWORKS:** templates, materials, gauge tables and linked equation files on the share;
  design tables only for fixed catalog families; multi-user environment on; Design Checker
  `.swstd` run before release; Task Scheduler for batch drawing PDFs; one company macro for
  flat-pattern DXFs to the ProNest import folder.
- **AutoCAD LT:** start-up LISP and a check command (autocad-lt.md).
- **ProNest:** DXF import mapped to the shared layer names; jobs keyed by Epicor job number.
- **Epicor:** manual entry checked at release (approved standard); configurator unchanged.
- **Backups:** 3-2-1 with a restore test.
- **Cost:** no new licenses. **Admin time:** high at set-up (templates, macro, rules), low after.
  **Risk:** nothing enforces the rules; one bad save on the share has no version history beyond
  the server's snapshots.

### Level 2: modest spend

- **PDM Standard,** if both seats are device-licensed Professional (check first). Needs a
  Windows server role, SQL Server Express and the SolidNetWork License Manager. It gives
  check-in and check-out, versions and a release state. It can't feed Epicor or convert files
  on release.
  **Or Cloud Services,** if the subscription is current: CAD-aware cloud storage with
  revisions and maturity states and nothing to host, at the cost of the configuration-to-family
  model and an internet dependency.
- **DriveWorks Solo** for the two or three families that take the most engineer time.
- **One small Kinetic REST integration** (company code or Automation Studio): push part,
  revision and BOM from SOLIDWORKS properties into Pilot, then Live, with a review step. Or
  price CADLink against it.
- **ProNest:** quote Data Sync with Work Order Processing, and NESTLink, both against Kinetic
  in the cloud.
- **Cost:** DriveWorks Solo, Automation Studio or CADLink, and ProNest modules are all
  quote-only (**not found**); PDM Standard may be included. **Admin time:** a server to keep
  (PDM), an integration to retest monthly. **Risk:** moderate; a homegrown integration has one
  maintainer.

### Level 3: full integration

- **PDM Professional** (SQL Server Standard; automated PDF and DXF on release; data
  import and export; API), **plus CADLink** from PDM into Kinetic, **or** Epicor PLM
  (PRO.FILE).
- **DriveWorks Pro** or **Epicor CPQ** so sales or customers configure, with rules held once
  and models, drawings and DXFs generated without an engineer. Its data link to Kinetic
  goes over REST or web services, not ODBC.
- **ProNest** Data Sync, Work Order Processing and Plate Inventory, or NESTLink, so cut jobs
  come from Epicor and material and labor go back.
- **Cost:** every component is quote-only (**not found**), plus a Windows Server and SQL
  Server Standard license, and implementation by partners. **Admin time:** an ongoing part-time
  administrator role. **Risk:** highest set-up risk; each link must survive monthly Kinetic
  updates and yearly SOLIDWORKS releases; vendor dependence.

### Questions the owner must answer to choose

1. **Licenses:** For each SOLIDWORKS seat: device (perpetual or term), SolidNetWork, or single
   user (3DEXPERIENCE ID)? Is the yearly subscription current? Are both seats Professional?
   (Read *Help > Licenses* and the last reseller invoice.)
2. **ProNest:** Which edition (ProNest or ProNest LT), which modules, and how many licenses?
   (pronest.md decision 1 gates the rest.)
3. **What must sync automatically, and what can a person check?** Rank part master, BOM,
   revision, drawing attachment, cut job and material usage. Only the top one or two justify
   spending at first.
4. **Where do a family's rules live:** in Epicor's configurator, in SOLIDWORKS, or in a
   configurator product (DriveWorks or Epicor CPQ)? Who maintains them?
5. **How is a family of variants stored:** one multi-configuration file, or one file per part
   number? (The approved "file name = part number" standard needs this answered.)
6. **Who configures custom orders:** engineering only, or sales or customers too? (DriveWorks
   Pro and Epicor CPQ exist for the second case.)
7. **On premises or cloud for CAD data?** Is there a server to keep (PDM), or should CAD data
   move to Dassault's cloud as Epicor already has?
8. **Who administers it,** and how many hours a month can they give: one of the two engineers,
   IT, or a reseller under contract?
9. **Growth:** how many engineers in three years, and will anyone work off-site?
10. **Budget ceiling and timing,** so quotes can be requested for the right level: CADLink,
    NESTLink, ProNest Data Sync and modules, DriveWorks Solo and Pro, PDM Professional, and
    Automation Studio.

---

## Not found

- Prices: SOLIDWORKS device licenses (perpetual, yearly ALC, term) and the SNL server fee;
  PDM Professional; DriveWorks Solo and Pro; CADLink; NESTLink; Epicor PLM; Epicor CPQ;
  Automation Studio; DMT; all ProNest modules; AutoCAD LT's US list price on an Autodesk page.
- Whether CADLink, NESTLink and ProNest Data Sync support Kinetic in **Epicor's public cloud**
  (CADLink: not stated; NESTLink: "API-based"; Data Sync: method unpublished).
- How ProNest Data Sync exchanges data (files, database or API).
- A documented link from Kinetic's built-in Product Configurator to SOLIDWORKS.
- Cloud Services' included storage per user (a reseller says 5 GB in 3DDrive; not confirmed).
- eDrawings Professional's tier placement in the 2026 matrix.
- Whether Epicor DMT is licensed for, and works against, a cloud tenant.
- Whether PDM Professional's AutoCAD add-in works with AutoCAD LT.

## Sources

All read 2026-12-04. The SOLIDWORKS 2026 help pages were read from the page data that
help.solidworks.com serves (the visible page needs JavaScript); the companion review's note that
the 2026 help refused scripted reads applies to the reader it used, not to this one.

### Primary

| Tag | Source | URL |
|---|---|---|
| P-OST | Dassault, Offering Specific Terms for SOLIDWORKS Desktop Release 2026 (November 2025) | https://www.3ds.com/assets/Terms/OfferingSpecificTerms/SOLIDWORKS_Desktop_2026_.pdf |
| P-MX | SOLIDWORKS Design Product Matrix (October 2025) | https://www.solidworks.com/sites/default/filesd10/25docs11/SOLIDWORKS_Design_Product_Matrix_October_2025.pdf |
| P-DT | SOLIDWORKS Device Term License datasheet (2026) | https://www.solidworks.com/sites/default/filesd10/26docs03/SOLIDWORKS-Device-Term-License-Datasheet.pdf |
| P-STORE | 3DS store, SOLIDWORKS Design (prices, named user) | https://www.3ds.com/store/solidworks-design |
| P-FAQ | 3DS store FAQ, professionals | https://www.3ds.com/store/faq/professionals |
| P-IG | SOLIDWORKS 2026 Installation and Administration guide (PDF, text taken by the companion review the same day) | https://files.solidworks.com/Supportfiles/SW_Installation_Guide/2026/English/install_guide.pdf |
| P-AI | 2026 help, Using Administrative Images | https://help.solidworks.com/2026/english/SolidWorks/install_guide/c_administrative_images.htm |
| P-TS | 2026 help, SOLIDWORKS Task Scheduler | https://help.solidworks.com/2026/English/SolidWorks/sldworks/c_SOLIDWORKS_Task_Scheduler_Overview.htm |
| P-TSL | 2026 help, License Requirements (Task Scheduler) | https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_licensing_requirements.htm |
| P-TSK | 2026 help, Tasks | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_task_scheduler_tasks_top.htm |
| P-TSX | 2026 help, Export Files | https://help.solidworks.com/2026/english/SolidWorks/sldworks/HIDD_TASK_FILE_EXPORT.htm |
| P-TSCP | 2026 help, Update Custom Properties | https://help.solidworks.com/2026/english/SolidWorks/sldworks/HIDD_TASK_CUSTOM_PROPS.htm |
| P-TST | 2026 help, 3DEXPERIENCE Transition | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_3DEXPERIENCE_transition_task.htm |
| P-DC | 2026 help, Welcome to SOLIDWORKS Design Checker | https://help.solidworks.com/2026/english/SolidWorks/solidworks_design_checker/c_welcome_design_checker.htm |
| P-TBX | 2026 help, SOLIDWORKS Toolbox Overview | https://help.solidworks.com/2026/english/SolidWorks/toolbox/c_toolbox_overview.htm |
| P-CFG | 2026 help, Configurations | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_Configurations_Overview.htm |
| P-DTC | 2026 help, Design Table Configurations | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_Design_Table_Configurations.htm |
| P-EQDT | 2026 help, Design Tables and Equations | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_equations_and_design_tables.htm |
| P-EQ | 2026 help, Equations | https://help.solidworks.com/2026/english/SolidWorks/sldworks/HIDD_EQUATION_MANAGER.htm |
| P-GV | 2026 help, Global Variables | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_global_variables.htm |
| P-EQS | 2026 help, Share Equations Among Models | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_sharing_equations_among_models.htm |
| P-CADF | 2026 help, CAD Family Objects | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_CAD_Family_Objects.htm |
| P-CPUB | 2026 help, Configuration Publisher | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_configuration_publisher_top.htm |
| P-SPLIT | 2026 help, Splitting Out Configurations Into Individual Files | https://help.solidworks.com/2026/english/SolidWorks/sldworks/r_help_split_configs_indiv_files.htm |
| P-LIB | 2026 help, Library Features | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_library_features.htm |
| P-MU | 2026 help, Multi-User Environment | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_multi_user_environment.htm |
| P-PDM | 2026 help, SOLIDWORKS PDM and SOLIDWORKS Manage | https://help.solidworks.com/2026/English/SolidWorks/Install_Guide/c_pdm_and_manage.htm |
| P-PDMT | 2026 help, About SOLIDWORKS PDM Professional (Standard vs Professional table) | https://help.solidworks.com/2026/English/EnterprisePDM/Admin/c_About_SOLIDWORKS_PDM_Professional.htm |
| P-PDMS | 2026 help, Listing of PDM Server Components | https://help.solidworks.com/2026/english/SolidWorks/install_guide/c_pdm_server_components.htm |
| P-DW | DriveWorks Pro 24 documentation, Feature Comparison | https://docs.driveworkspro.com/Topic/DriveWorksFeatureComparison |
| P-DWP | DriveWorks, Products | https://www.driveworks.co.uk/products/ |
| P-EPM | Epicor, Kinetic Product Management | https://www.epicor.com/en/products/enterprise-resource-planning-erp/kinetic/product-data-management/ |
| P-CADL | Epicor, Epicor CADLink | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/product-data-management/ptw-cadlink/ |
| P-NL | Epicor, NESTLink for Epicor Kinetic | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/ptw-nestlink/ |
| P-REST | Epicor, Open REST API | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/tools-and-technology/open-rest-api/ |
| P-AS | Epicor, Automation Studio | https://www.epicor.com/en-us/products/business-intelligence-and-data-management/ipaas/automation-studio/ |
| P-EKC | Epicor blog, Release 2026.100 of Kinetic (monthly cadence; as cited in the `epicor-kinetic` skill module, checked 2026-11-26) | https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/ |
| P-ACF | Autodesk, AutoCAD subscription FAQ | https://autodesk.com/solutions/autocad-subscription-faq |
| P-CISA | CISA, Back Up Business Data | https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data |
| P-PN2 | Hypertherm, ProNest and ProNest LT comparison | https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/nesting-software-comparison/ |
| P-PN3 | Hypertherm, ProNest optional modules | https://www.hypertherm.com/products/software/pronest-optional-modules/ |
| P-PN4 | Hypertherm, What's New in ProNest 2027 | https://www.hypertherm.com/Download?fileId=HYP319500&zip=False |
| P-PN10 | Hypertherm, ERP/MRP/MES integration brochure | https://www.hypertherm.com/Download?fileId=HYP121900&zip=False |
| P-PN11 | Hypertherm, Data Sync brochure | https://www.hypertherm.com/Download?fileId=HYP162303&zip=False |
| P-PN13 | Hypertherm, Work Order Processing brochure | https://www.hypertherm.com/Download?fileId=HYP112240&zip=False |
| P-PN18 | Hypertherm, SOLIDWORKS interface brochure | https://www.hypertherm.com/Download?fileId=HYP116988&zip=False |

### Secondary

| Tag | Source | URL |
|---|---|---|
| S-CAD | CADimensions, "SOLIDWORKS 2026: Where 3DEXPERIENCE Fits Now" (2025-11-15) | https://resources.cadimensions.com/cadimensions-resources/solidworks-name-changes-explained-what-happened-to-connected-augmented-and-3dexperience |
| S-SWCS | SOLIDWORKS Cloud Services page and reseller summary, via search extract | https://www.solidworks.com/cloud-services |
| S-GEDW | GoEngineer, "Compare DriveWorks Packages" (2024-03-29) | https://www.goengineer.com/blog/compare-driveworks-packages |
| S-GEPK | GoEngineer, "Comparing SOLIDWORKS Packages" (undated) | https://www.goengineer.com/en-us/blog/comparing-solidworks-packages |
| S-PDMUP | SOLIDWORKS help (older releases) and resellers, via search extract: Standard-to-Professional upgrade without migration | https://www.goengineer.com/en-us/solidworks-pdm-standard-vs-professional-guide |
| S-MLC | MLC CAD Systems, "Utilizing Cloud Storage with SOLIDWORKS" | https://www.mlc-cad.com/solidworks-help-center/utilizing-cloud-storage-with-solidworks/ |
| S-GE | GoEngineer, "Non-CAD-Aware Cloud File Management Recommendations" (2025-10-27) | https://www.goengineer.com/blog/non-cad-aware-cloud-file-management-recommendations |
| S-SW | Solid Solutions, "Cloud Storage and SOLIDWORKS Best Practices" | https://swooddocs.web.app/swood/about-cloud-storage |
| S-CPQ | Epicor CPQ (KBMax), CAD automation for manufacturers | https://kbmax.com/configure-price-quote-technology/cad-automation-for-manufacturers/ |
| S-EPC | Encompass (Epicor partner), "Kinetic in the Public Cloud Buyer Guide FAQ" (2021-07-03); EpiUsers, "Cloud Direct SQL Access" (2026-01-28) | https://content.encompass-inc.com/hubfs/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf?hsLang=en ; https://www.epiusers.help/t/cloud-direct-sql-access/132332 |
| S-ATT | EpiUsers forum, attachment storage threads (undated extracts) | https://www.epiusers.help/t/attachment-storage/115896 |
| S-DMT | EpiUsers, "Exporting Solidworks Bills of Materials into Epicor ERP" | https://www.epiusers.help/t/exporting-solidworks-bills-of-materials-into-epicor-erp/89183 |
| S-QB | QBuild, Epicor partner page (CADLink, NESTLink) | https://www.qbuildsoftware.com/partners-erp-partners-epicor/ |
| S-GECL | GoEngineer, CADLink ERP integration | https://www.goengineer.com/cadlink-erp-integration |
| S-ECS | EC Solutions, "Epicor to CAD Integration" (2026-08-24) | https://www.e-c-solutions.com/en/knowledge/blog/epicor-cad-integration/ |
| S-PRO | Cre8tive, Pro.File PLM (Epicor PLM delivery partner) | https://ctnd.com/services/plm/ |
| S-OB | OpenBOM, Integrations | https://www.openbom.com/integrations |
| S-SS | SharpSync, SOLIDWORKS PDM to Epicor (2024-05-02) | https://sharpsync.net/solidworks-pdm-epicor-integration/ |
| S-AGNI | Elmo Solutions, Agni Link | https://elmosolutions.com/agni-link/ |
| S-LTP | Third-party price listings for AutoCAD LT, via search extract (Vendr, Subger, Activepieces) | https://www.vendr.com/marketplace/autodesk |

The companion reviews in this folder (`solidworks.md`, `autocad-lt.md`, `pronest.md`), written
the same day, are cited by decision number where this file relies on them. Their source lists
carry the URLs.
