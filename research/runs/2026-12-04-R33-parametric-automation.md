# Verification: R33 parametric automation (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on parametric design, configurators, PDM and automation for a small shop. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| Each Design Professional seat grants one PDM Standard CAD Editor license "if applicable" | verified | Dassault, *Offering Specific Terms for SOLIDWORKS Desktop Release 2026* |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Parametric, automatic and synced: tools, costs, limits and a staged path

Research for a small US fabricator that wants its design work "parametric, automatic and synced":
a few engineers on SOLIDWORKS Design Professional 2026 without PDM, AutoCAD LT, Hypertherm ProNest
and Epicor Kinetic in Epicor's public cloud. The case is a shop making made-to-order variants of a few
standard families. Research only: nothing has been bought, installed or changed. Written 2026-12-04;
every source was read that day.

This file extends `workflow-best-practices.md` (sections 2 to 6) and `solidworks.md` in this
folder. It doesn't repeat their tables. Where they already answer something, it cites them by
section or decision number and adds what they left thin: how configurations fail at scale, the
three product families, DriveWorks licensing and its REST reach, Epicor CPQ's CAD support, the
PDM Standard entitlement in the 2026 terms, file-server and backup practice, the maintenance
burden of each piece of automation glue, and costs.

Source tags: **[P-…]** is primary (the vendor's own help, terms, price page or release notes, or
a regulator). **[S-…]** is secondary (a reseller, a partner, a forum, an aggregator). The tags
resolve in *Sources* at the end. "Not found" means searched for and not found.

---

## One-page summary

1. **Dassault now says one part number per file.** Its 2026 guidance for production parts and
   assemblies is "only one SOLIDWORKS configuration" per file that becomes a product; library or
   purchased parts may keep up to 20 size configurations, and above 20 "each configuration needs
   to be saved to an individual part file" [P-5STRAT]. Every configuration that has ever been
   activated adds file size and rebuild-and-save time [P-CFGDATA]. That matches a
   "file name = part number" rule: a **family master** that generates **one released file per
   part number**, with configurations kept for simplified views and true catalog parts.
2. **Hole count is the perforated-plate problem, and SOLIDWORKS has the right tool.** The Fill
   Pattern's *Perforation* layout takes spacing, stagger angle and margins, and its *Geometry
   pattern* option "speeds up the creation and rebuilding of a pattern" [P-FILL]. A reseller's
   test of 841 holes rebuilt in 25.3 s as a feature pattern and 1.3 s as a geometry pattern
   [S-GEPAT]. Cosmetic patterns are faster still but are an appearance, not geometry, so they
   can't feed a cutting DXF [P-COSM].
3. **DriveWorks is the most direct route from rules to SOLIDWORKS files.** Xpress is free and
   limited; Solo adds sheet metal, weldments, Hole Wizard and DXF, PDF and STEP output on one
   desktop; Pro adds unattended generation, SQL Server, web configurators and a *Send HTTP
   Request* task that can call any REST service, Kinetic's included [P-DWCMP][P-DWHTTP]. No
   Epicor connector was found, and Pro checks files into **PDM Professional only**, not PDM
   Standard [P-DWCMP]. A reseller puts most DriveWorks projects at **$12,000 to $60,000**,
   implementation included [S-GEDWBG]. DriveWorks 23 SP1 and later support SOLIDWORKS 2026
   [P-DWVER].
4. **Epicor CPQ drives SOLIDWORKS, but not yet the newest release.** Its CAD outputs run
   on an "Output Builder" installed on the customer's own Windows CAD workstation. Its
   qualified-versions table (updated 2026-07-14) lists SOLIDWORKS only up to **2024 SP5,
   supported until December 2026**; 2025 and 2026 aren't listed [P-CPQCAD]. It connects to
   Kinetic with a base URL and a Kinetic user's credentials, and can build methods of
   manufacture from its own rules [P-CPQKIN][P-CPQSET]. Kinetic's own Product Configurator has
   no CAD output; it holds rules, part numbers and methods of manufacture [S-TOM][S-E2B].
5. **PDM Standard is confirmed in the 2026 terms.** Each Design Professional license, standalone
   or network, includes "one (1) SolidNetWork License of with SOLIDWORKS PDM Standard CAD Editor"
   [P-OST]. It still needs a Windows server, a SolidNetWork license manager and SQL Server
   Express, which has no SQL Agent, so its database backups need a script and Windows Task
   Scheduler [S-SSPDMBK]. A reseller prices the step up to PDM Professional at **$2,742 per CAD
   Editor plus $746 a year**, plus SQL Server Standard and about $9,000 of implementation
   [S-GEPDM].
6. **The file share has two Windows settings that matter and one that doesn't.** Turn Offline
   Files off for the CAD share (`CachingMode None`) [P-SMBSET]; Microsoft's own blog calls data
   "used by several users" "unfit" for Offline Files [P-MSOFF]. Leave SMB oplocks and leases on:
   Microsoft "don't recommend disabling oplocks" [P-SMBSET]. Dassault advises antivirus
   exemptions for SOLIDWORKS "file types and folder locations" for performance [P-SWREQ];
   process and program-folder exclusions get most of that benefit without leaving CAD files
   unscanned [S-HRAV][S-SBAV].
7. **Google Drive is an off-site copy, not a backup and not a workspace.** Drive deletes an
   uploaded file's old versions after 30 days or 100 newer versions unless pinned [P-GDVER], and
   CISA warns that synced cloud copies can be overwritten by files a ransomware attack has
   encrypted [P-CISARW]. Keep at least one offline copy and test a restore.
8. **Every piece of glue has a clock.** Kinetic in the cloud updates monthly [P-EKC]; the
   SOLIDWORKS Document Manager key is renewed with each major release [S-HRDM]; DriveWorks and
   Epicor CPQ each qualify new SOLIDWORKS releases on their own schedule [P-DWVER][P-CPQCAD].
   Budget an owner and a retest for each link, not only its purchase price.

**Recommended direction.** Decide now, at no cost: one file per part number; a frozen list of
property names that match Epicor's fields; a shallow folder plan with unique file names; and
whether each family's rules live in Epicor or in CAD. Build the first family master with
SOLIDWORKS alone (global variables, a linked equations file, a Fill Pattern, a gauge table, a
property tab) and a flat-pattern DXF macro. Price DriveWorks Solo against the engineer hours the
first two families take. Move to PDM Standard when the share's lack of check-in starts costing
rework, and to DriveWorks Pro or Epicor CPQ only if people outside engineering must configure.

---

## 1. SOLIDWORKS-native parametrics

`workflow-best-practices.md` §2.1 already covers equations, global variables, linked equation
files, configurations, design tables, Configuration Publisher, Split Configurations, library
features and DriveWorksXpress. `solidworks.md` covers gauge tables (#19), weldment profiles
(#22), the Design Library (#26) and perforated plate as an open question (#40). This section adds
the tools those leave out and what fails as a family grows.

### 1.1 Tools not covered elsewhere

| Tool | What it does | Fits | Source |
|---|---|---|---|
| **Linked values** | Links two or more dimensions "without using equations or relations"; "any member of the group can be used as a driving dimension"; the shared name appears in the Equations folder | Keeping thickness, hole size or hook depth equal across features of one part | P-LINK |
| **Smart components** | A component that carries associated components and features (extruded and revolved bosses and cuts, simple holes, Hole Wizard holes) into an assembly; configurations of the smart component map to configurations of what it brings | Hardware or a mounting tab that always needs the same holes in its parent | P-SMART |
| **Configuration Publisher** | A custom PropertyManager for picking a configuration by its parameters when a part is inserted | A catalog part with many sizes, used in many assemblies | P-CPUB |
| **Fill Pattern, Perforation layout** | Fills a boundary with "a sheet metal perforation-style pattern": instance spacing, stagger angle, margins (zero allowed), pattern direction; seed cut can be a circle, square, diamond or polygon; *Geometry pattern* skips solving each instance | Perforated plate | P-FILL |
| **Cosmetic pattern** | A RealView-only appearance that shows a hole pattern "instead of showing fully-tessellated solid models"; planar, parallel faces only | Display of large patterns, never cutting output | P-COSM |
| **Rebuild on Save and Display Data marks** | Choose which configurations keep their full data set and display list on save | Holding a multi-configuration file's size down | P-CFGDATA |

### 1.2 What breaks at scale

- **Activated configurations cost size and time.** A configuration from a design table carries
  "only the essential defining data" until first activated. After that its full data set "updates
  and saves every time you save the document", and "for each configuration that you activate, the
  file size of the model increases, as does the time required to rebuild and save the file"
  [P-CFGDATA]. Purging cached configuration data and clearing Rebuild on Save marks controls it.
  No published configuration-count limit was found.
- **Many configurations per file slow the 3DEXPERIENCE path.** Dassault's SolidPractices note of
  2026-06-10 warns that multiple product configurations per file mean every configuration's
  "attribute and lifecycle information" is processed on open and save, and that revision and
  lifecycle actions apply to all of them together. Its rule: one product configuration per
  production file; up to 20 for library parts; above 20, one file per size; assemblies always
  one per file [P-5STRAT]. Moving pre-existing designs to the platform means splitting
  configurations that are really separate part numbers, which "can be automated using a
  SOLIDWORKS macro" [P-5STRAT]. SOLIDWORKS 2026's Split Configurations does the same from the
  menu (`workflow-best-practices.md` §2.1).
- **Assemblies that drive parts need matched configurations.** SOLIDWORKS help's best practice for
  configurations with external references is one part configuration per assembly configuration;
  many-to-one draws a warning on save [P-EXTREF]. In-context references are also what DriveWorks
  resellers clean up first, because they cause "slow rebuilds and unpredictable errors once you
  are generating hundreds of variants unattended" [S-GEDWBG].
- **Hole patterns dominate rebuild time.** In the reseller test above, a 29 × 29 pattern took
  25.34 s as a feature pattern, 23.79 s as a sketch pattern, 1.34 s as a geometry pattern and
  0.00 s as a cosmetic pattern [S-GEPAT]. A perforated plate with several thousand holes is
  feasible as a geometry pattern; as a feature pattern it is not.
- **Design tables depend on Excel.** SOLIDWORKS 2026 supports Office 2021 and 2024; support for
  Office 2021 ends at SOLIDWORKS 2026 SP5 [P-SWREQ]. Names in a design table must match the model
  exactly (`workflow-best-practices.md` §2.3).
- **Windows 11 is now required.** Windows 10's support ended at SOLIDWORKS 2025 SP5 [P-SWREQ], and
  DriveWorks 23 SP1 and later don't support Windows 10 either [P-DWVER].

### 1.3 Best practice for the three families

These are design judgments built on the sources above, not vendor statements.

**Perforated plate.**

- One master part per plate family, driven by global variables: length, width, thickness (from
  the gauge table or the plate list), hole diameter, pitch, stagger angle (60° staggered, 90°
  straight), and the four margins.
- The holes as a Fill Pattern with the Perforation layout and **Geometry pattern** on [P-FILL].
  Open area and hole count as equations written to custom properties, so the drawing, Epicor
  description and quote all read the same numbers.
- A standard size the shop stocks or sells repeatedly becomes its own file, generated from the
  master (Save As or Split Configurations, or later DriveWorks); a one-off order is a copy given
  its own part number. Neither keeps hundreds of sizes as configurations [P-5STRAT].
- Whether the DXF carries every hole or ProNest applies the pattern is still open
  (`solidworks.md` #40). Test one real plate both ways before building the master.

**Woven and piano-wire screens with hooks.**

- Don't model every wire. Model the screen as a sheet or plate body with the cloth's real
  thickness and weight, an appearance for display, and wire diameter, opening, weave and wire
  specification as custom properties. The flat blank and the hooks are what manufacturing needs.
- Model the hook as sheet metal (an edge flange or sketched bend with a custom profile), with
  the radius and K-factor from a gauge table keyed to the material (`solidworks.md` #19, #20).
  Hook styles the shop repeats can be library features or a small master per style [P-LIB].
- Keep the screen's rules (opening for a given wire and mesh, open area, hook allowance) in one
  linked equations file or one table, so every screen master reads the same numbers
  (`workflow-best-practices.md` §2.3, linked equation files).

**Plate weldments.**

- One weldment per part number, its overall dimensions from global variables, its plates as
  bodies with cut-list properties (`solidworks.md` #22, #23). Avoid configurations for different
  sizes: each size is a product with its own revision [P-5STRAT].
- Each plasma-cut plate body needs its own DXF and its own part number in Epicor if it is
  stocked or routed separately. Decide early whether plates are bodies in a weldment part or
  parts in an assembly, because DXF export, the BOM and the Epicor method all follow from it.
- Driving weldment and sheet-metal features from rules needs DriveWorks Solo or Pro; Xpress
  drives only dimensions, features and properties [P-DWCMP].

---

## 2. DriveWorks: Xpress, Solo and Pro

### 2.1 What each adds

From DriveWorks' feature comparison (DriveWorks Pro 24 documentation) [P-DWCMP]:

| Capability | Xpress (free in SOLIDWORKS) | Solo (paid add-in) | Pro (paid, modular) |
|---|---|---|---|
| Drive dimensions, features, custom properties | Yes | Yes | Yes |
| Drive sheet metal, weldments, Hole Wizard, color, material, instances, replace components | — | Yes | Yes |
| Drawings | One per part or assembly | Several, with view, sheet, annotation, layer control | Adds drawing macros and tasks (auto-balloon, arrange, rescale) |
| Outputs | Native SOLIDWORKS only | Adds STEP, STL, PDF, DXF, DWG, JPEG | Same, plus Word, Excel, XML, HTML email |
| Data | — | Internal tables, pasted Excel data | Adds ODBC and SQL Server read and write, group-level tables, calculation tables |
| Integration | — | — | File import and export, ODBC, web services, documented API, PDM Professional check-in, Salesforce |
| Generation | Immediate, on the engineer's seat | Immediate, with real-time preview | Adds a queue, unattended generation, load balancing |
| Where it runs | Windows 11 desktop | Windows 11 desktop | Desktop plus Windows Server 2019, 2022 or 2025; Azure or AWS hosting |
| Database | Rules inside the model | Local SQLite | SQLite or Microsoft SQL Server |

Projects move up: Xpress projects import into Solo, and Solo projects into Pro [P-DWCMP].

### 2.2 License model

- **Pro modules** [P-DWLIC][S-GEDWBG]: *Administrator* (builds projects; fixed or network
  license), *User* (configures on the local network without a SOLIDWORKS seat; fixed or network),
  *Autopilot* (generates unattended on a dedicated machine with SOLIDWORKS; **fixed license
  only**), *Live* (browser configurator; centralized licenses by concurrent sessions, with
  optional OnDemand overrun). *Pro Server*, *Data Management* and *License Management* need no
  license. A license can be returned and moved at most twice in 24 hours [P-DWLIC].
- **SOLIDWORKS seats:** Xpress and Solo need one for every user; Pro needs one only on servers
  and administrator stations [S-GEDWBG].
- **Perpetual or term:** perpetual licenses with optional yearly subscription, or term licenses,
  both sold through resellers [S-DWPRICE]. Renewals are quoted at the current list; list prices
  rose an average of 4% on 2026-05-01 [S-GEDWPI].
- **Version support:** DriveWorks 23 SP1 and later support SOLIDWORKS 2026; DriveWorks 24 SP1
  adds 2027. SOLIDWORKS 2026 and 2027 need the *Legacy Appearances* option to drive a part's
  color or texture [P-DWVER].

### 2.3 Pricing signals

| Item | Signal | Source |
|---|---|---|
| Xpress | Free with an active SOLIDWORKS license | S-GEDWBG |
| Solo | "Standalone per seat"; aggregators list $3,600 one-time (currency unclear); reseller quote required | S-GEDWBG, S-DWPRICE |
| Pro | "Most DriveWorks projects land somewhere between $12,000 and $60,000 USD", covering licenses, implementation, training and support | S-GEDWBG |

### 2.4 Data in and out, and Epicor Kinetic in the cloud

- **Reads and writes:** Excel data pasted into tables (Solo and Pro); ODBC and SQL Server (Pro);
  JSON files and web services (Pro) [P-DWCMP][P-DWINT].
- **REST:** the *Send HTTP Request* task sends any verb to any REST URL with headers and a body,
  stores the response, and has *XPathJsonGet* to read JSON. It runs in a specification macro or
  the specification flow, including unattended on Autopilot [P-DWHTTP][S-B10].
- **Outputs:** SOLIDWORKS models and drawings, DXF, DWG, PDF, STEP; BOMs and quote documents;
  JSON documents built from a schema [P-DWCMP][P-DWJSON].
- **Kinetic in Epicor's cloud:** there is no direct database (`workflow-best-practices.md` §4.2),
  so Pro's ODBC rules can't reach it unchanged. Two routes exist: *Send HTTP Request* to Kinetic's
  REST v2 (a BAQ to read, an Epicor Function to write; §5.4 below), or a third-party ODBC driver
  that translates SQL to Kinetic's REST API, such as CData's [P-CDATA]. **No DriveWorks connector
  or PowerPack for Epicor was found**; resellers list PowerPacks for Salesforce and SYSPRO only
  [S-GEDWBG]. Solo has no web-service or ODBC link at all [P-DWCMP].
- **PDM:** Pro's built-in check-in is to **PDM Professional** [P-DWCMP]. With PDM Standard,
  generated files would be checked in by hand.

---

## 3. The Epicor side

### 3.1 Kinetic's Product Configurator

- **What it does:** question-and-answer or smart-string configuration launched from quotes, orders,
  jobs, purchase orders and demand entry; generates part numbers, descriptions, prices and the
  method of manufacture (BOM and operations) [S-TOM][S-E2BFS]. It is built in *Configurator
  Entry* (part creation, pricing rules, document rules), *Configurator Designer* (inputs and page
  events) and *Configurator Rule Entry* (method rules, *Keep When*) [S-TOM].
- **Logic:** rules in C# expressions; lookup tables; server-side user-defined methods [S-E2B].
  In Kinetic, a UD method returns one value; `out` and `ref` parameters are gone "by design",
  per Epicor support as reported on the users' forum [S-UDM].
- **CAD:** no CAD output was found in any source. Shops on the users' forum either write the
  configurator's inputs to UD fields and let an outside program generate drawings over REST
  (one generates DXFs with a .NET DXF library outside Epicor), or keep the logic in DriveWorks and
  struggle to run the configurator without opening it [S-EPCFG1][S-EPCFG2].
- **Fit:** good where Epicor must own the rules (sales configures, the method of manufacture
  follows). Poor where the model is the source: the rules then exist twice.

### 3.2 Epicor CPQ (formerly KBMax)

- **Product:** a separate cloud subscription, "an additional subscription is required" [S-ENSRG].
  Rules in Epicor's *Snap* language, 3D configurators, quote documents, and CAD outputs
  [P-CPQKIN][P-CPQCAD].
- **CAD automation:** an *Output Builder* is installed on a Windows CAD workstation the customer
  owns; templates are uploaded and their parameters captured; builds generate models and drawings
  saved to the cloud or the workstation; exports to PDF and other formats are optional; a *CAD
  Extension* allows scripting, and an *ePDM Extension* checks files into PDM Professional
  [P-CPQCAD][P-CPQEXT]. Supported platforms: AutoCAD, Inventor and SOLIDWORKS.
- **SOLIDWORKS release support:** Epicor qualifies only "the last service pack of the year (e.g.
  SP5 for SolidWorks)" with roughly two years of support. The table (last updated 2026-07-14)
  shows SOLIDWORKS 2022 SP5 to 2024 SP5, the last supported until December 2026 [P-CPQCAD].
  **A shop on SOLIDWORKS 2026 is outside the published table.** The same page says SOLIDWORKS PDM
  integrations are customer-built and not supported by Epicor, though an ePDM extension is
  documented [P-CPQCAD][P-CPQEXT].
- **Kinetic integration:** a Kinetic base URL plus the username and password of a dedicated
  integration user [P-CPQSET]. Configurators appear inside Kinetic screens; CPQ can import BAQs
  as tables, decide whether a configuration needs a new part revision, and build the method of
  manufacture [P-CPQKIN]. CPQ 2026.1 sends nested configurations to Kinetic as several quote or
  order lines [P-CPQ261].
- **Price:** not published by Epicor. Aggregators list $100 to $150 per user per month for an
  entry plan, figures that may predate Epicor's ownership [S-CPQPRICE].
- **Fit for a 12-user Kinetic shop:** the per-user subscription, the Windows CAD builder machine
  with its own SOLIDWORKS license, and the SOLIDWORKS-version lag all fall on a two-engineer team.
  It earns its cost when sales, dealers or customers configure; for engineering-only
  configuration, DriveWorks Solo does the CAD half for less. A judgment, not a vendor statement.

### 3.3 Other configurator and CAD-automation products, briefly

| Product | Owner and status | CAD | Fit for a small shop | Source |
|---|---|---|---|---|
| **Tacton CPQ + Design Automation** | Tacton; SaaS CPQ, product description v5.0 released 2026-11-24 | SOLIDWORKS, Inventor, Creo; constraint-based rules; CAD automation is an add-on | Built for complex, high-variant manufacturers; enterprise scale | P-TACDA, P-TACPD |
| **Configure One** | Autodesk bought it in 2015; now part of Revalize (formed 2021) | CPQ; CAD integration not verified here | Mid-market CPQ | P-ADSKC1, S-REVAL |
| **Rulestream** | Siemens since 2009; tied to NX and Teamcenter | NX | Not a SOLIDWORKS fit | S-RULE |
| **Logik.ai (formerly Logik.io)** | ServiceNow agreed to acquire it 2025-04-03; Salesforce-native configurator | None found | Sales configuration only | P-SNOW, P-LOGIKAX |

---

## 4. Data management, without and with PDM

### 4.1 The PDM Standard entitlement, confirmed

The *Offering Specific Terms for SOLIDWORKS Desktop Release 2026* (November 2025), §2.2.1
(single-user standalone) and §2.2.2 (SolidNetWork), Tables 1 and 3: SOLIDWORKS Design
Professional (5MB-SPXW) and Design Professional Network (5CB-SPXW-O) each include **one
SolidNetWork license of PDM Standard CAD Editor**, as do the Premium offerings; Design Standard
doesn't [P-OST]. A SolidNetWork license is served from a license server, and SNL offerings carry
"a one-time fee payment, which may be applied upon the initiation of any network server" [P-OST];
whether that fee applies to a server that serves only PDM Standard wasn't found.

### 4.2 Options compared

`workflow-best-practices.md` §4.1 has the feature table. Costs and limits added here:

| Option | Cost signal | Limits and burden added here | Source |
|---|---|---|---|
| Disciplined share | None | No check-in; a dropped connection during save can corrupt a file; references break when files move in Explorer | S-GENP |
| PDM Standard | Included; reseller puts implementation at about $5,000 and training at $2,000 per role | SQL Express has no SQL Agent, so backups need a script and Task Scheduler; Dassault advises no other applications on the archive or database server | S-GEPDM, S-SSPDMBK, P-SWREQ |
| PDM Professional | $2,742 per CAD Editor plus $746 a year (reseller list); SQL Server Standard extra; implementation about $9,000 | Dassault recommends separate, dedicated archive and database servers | S-GEPDM, P-SWREQ |
| 3DEXPERIENCE (Collaborative Designer, Cloud Services) | SOLIDWORKS Design Professional with Cloud Services: $3,456 a year per user (US list, term) | Revisions and maturity states in the browser; no ERP integration and no workflow customization, per a reseller; configurations become product configurations (see §1.2) | P-SWCSPRICE, P-COLLAB, S-GEPDM |
| Google Drive or shared drives | Already owned | Not CAD-aware; old versions of uploaded files deleted after 30 days or 100 newer versions unless pinned; a shared drive holds at most 500,000 items | S-SSCLOUD, P-GDVER, P-GDSHR |

### 4.3 Pack and Go, and the multi-user environment

- **Pack and Go** gathers a model's parts, assemblies, drawings, design tables, decals,
  appearances, scenes and Simulation results into a folder or zip, and from inside SOLIDWORKS
  also finds drawings in named folders and parents of derived parts [P-PACK]. It is the safe way
  to copy a project, send one to a vendor, or move one into a vault [S-CIPDM].
- **Multi-user environment:** settings in `solidworks.md` #7. It warns; it doesn't lock.

### 4.4 File-server practice

| Setting | Recommendation | Reason | Source |
|---|---|---|---|
| Path | UNC, never a mapped drive letter | Mapped drives fail with administrative-image installs; references resolve the same on every PC | P-IG26, S-GENP |
| Offline Files | Off for the CAD share: `Set-SmbShare -Name <share> -CachingMode None` | "None - Prevents users from storing documents and programs offline"; data "used by several users" is "unfit to be used with Offline Files"; a stale offline copy can leave a file locked or overwritten | P-SMBSET, P-MSOFF, S-SIEMRO |
| Oplocks and leases | Leave on (`LeasingMode Full`, the SMB3 default) | "We don't recommend disabling oplocks"; leases cut round trips about 15% for office workloads | P-SMBSET, P-SMBFEAT |
| SMB version | SMB 3, never SMB 1 | SMB 2 and 3 bring durable handles and lease caching that SMB 1 lacks | P-SMBVER |
| Antivirus | Process exclusions (`sldworks.exe`, `sldworks_fs.exe`, `swShellFileLauncher.exe`, the Task Scheduler's `swboengine.exe`) and program-folder exclusions; don't exclude `.sldprt` and `.sldasm` everywhere | Dassault: "Consider creating exemptions for SOLIDWORKS file types and folder locations" for open and save performance. Resellers relay Dassault knowledge-base articles QA00000104930 and QA00000112557 for the process list, and warn that excluding CAD file types hides ransomware-encrypted files | P-SWREQ, S-HRAV, S-SBAV |
| SOLIDWORKS backup and auto-recover folders | Local disk | They "must be a folder on your local system" | `solidworks.md` #6 |
| Share permissions | Engineers read and write; others read only; standards folder read-only to users | Nothing else controls who changes what without PDM | S-GENP |
| VPN | Not certified by Dassault; best-effort support | Remote work over VPN on a share is the riskiest case | P-SWREQ |

### 4.5 Backup and ransomware

- **3-2-1 with an offline copy:** CISA's small-business guidance (`workflow-best-practices.md`
  §5) and its ransomware guide: "Maintain offline, encrypted backups of critical data, and
  regularly test the availability and integrity of backups", because attackers "attempt to find
  and subsequently delete or encrypt accessible backups". It adds: "Automated cloud backups may
  not be sufficient because if local files are encrypted by an attacker, these files will be
  synced to the cloud, possibly overwriting unaffected data" [P-CISARW].
- **Versioning:** without PDM, the server's snapshots are the only version history of a CAD
  file, so their retention is a design decision (`workflow-best-practices.md` §5). Google Drive's
  own versions last 30 days or 100 newer versions [P-GDVER].
- **Databases:** ProNest's database, and PDM's if adopted, need their own SQL backups. PDM
  Standard's SQL Express can't schedule them itself [S-SSPDMBK].

### 4.6 From file server to PDM Standard later, with little rework

Resellers' migration checklists agree on what makes a later move cheap [S-BBPDM][S-TMPDM]
[S-CIPDM][S-JAVPDM]. Each item below can be decided now on the share:

1. **Unique file names across the whole share.** PDM can refuse duplicate names vault-wide, and
   duplicates are "the single most common blocker" [S-BBPDM]. File name = part number already
   gives this, if vendor files and copies follow it too.
2. **One property name per meaning.** Variables on a PDM data card map to SOLIDWORKS custom
   properties and must be set up before files are added, or existing properties aren't indexed
   [S-JAVPDM]. Freeze the list now (`solidworks.md` #15), using Epicor's field names.
3. **File-level or configuration-level, decided once.** Each data-card variable maps to one or
   the other [S-BBPDM]. With one part number per file, put part number, description and material
   at file level.
4. **Revision as a property, never in the file name** (already decided). PDM's workflow then
   takes over the revision; imported released files are set to their current revision at import
   [S-CIPDM].
5. **Clean references now.** Rename and move only with SOLIDWORKS tools or Pack and Go; broken
   references "will migrate broken" [S-BBPDM].
6. **A shallow folder plan by how people find data** (family, product line, library, vendor
   files), not one folder per job [S-BBPDM]. Keep released PDFs and DXFs out of the CAD tree, in
   the export area that PDM's workflow would later fill.
7. **Libraries, templates and Toolbox in their own read-only area**, so they move as one unit
   (`solidworks.md` #2).

PDM Standard has no automated data import [P-PDMT via `workflow-best-practices.md` §4.1], so
files go in by Pack and Go or drag and drop with *Update References*; a clean share keeps that a
day's work rather than a project.

---

## 5. Automation glue

### 5.1 SOLIDWORKS API

- **Macro languages:** VBA (`.swp`), and VSTA in VB.NET or C#; recording asks which type to save,
  and VSTA (3.0) 2015 is active by default [P-VSTA, read through a search extract].
- **Add-ins:** compiled .NET (C#) add-ins load with SOLIDWORKS; a session started from code loads
  no add-ins [P-SWAPI].
- **Running unattended:** the SOLIDWORKS Task Scheduler runs a macro as *Run Custom Task*; the
  computer must be on (`workflow-best-practices.md` §3.1). Windows Task Scheduler can start
  SOLIDWORKS with a macro, but GUI programs generally don't run under "Run whether user is
  logged on or not" [S-SMARTB]. Plan on a logged-on session on a dedicated machine. No Dassault
  statement either way was found.
- **Document Manager API:** reads and writes SOLIDWORKS file data (properties, references,
  configurations, previews) without SOLIDWORKS installed [S-HRDMI]. The license key "is free and
  available to customers currently under subscription" [P-SWAPISUP]; each user needs one, and it
  must be renewed with each new major release [S-HRDM]. It suits a property audit or an Epicor
  sync that runs on a server with no SOLIDWORKS seat.
- **Mechanics:** the public `business-apps` skill's `solidworks-automation` module (flat-pattern
  DXF with `ExportToDWG2`, load errors, COM release).

### 5.2 AutoLISP in AutoCAD LT

Covered in `autocad-lt.md` #29 to #32: AutoLISP and DCL run in LT 2024 and later; no VLIDE, no
ActiveX object creation, no .NET, ObjectARX or VBA; code loads only from trusted locations under
SECURELOAD [S-LT3][S-LT4]. **Limit for this topic:** LISP can check and fix a DXF or DWG inside
LT, but it can't read SOLIDWORKS files, call a web service or reach Epicor.

### 5.3 ProNest

| Method | What it automates | Source |
|---|---|---|
| **OneClick** | "Runs all of your most common job tasks automatically"; can be paused to adjust leads, then resumed | P-PN27, P-PN23WN |
| **Part Library Load Service** | Watches a folder and imports any DXF or DWG into the ProNest Part Library; works with ProNest Server | P-PN21WN |
| **Data Sync** | Import and export tasks between ProNest and an ERP; export file names can carry the job ID; required for ERP integrations | P-PN21WN, P-PN11 |
| **Work Order Processing, Plate Inventory** | Work orders and plate usage through Data Sync | P-PN10 |
| **Part list files (`.pnl`)** | A part list built by another system and opened in ProNest | P-PNCW (2017 course) |
| **Command line and database** | Tekla PowerFab's integration calls `DataSyncCmd.exe` and reads the ProNest SQL Server database; this shows how Data Sync can be driven, though Hypertherm doesn't document it publicly | S-TRIM |
| **ProNest API** | Hypertherm says its STRUMIS and Tekla PowerFab connectors use an API; no public API documentation was found | P-PNMOD, P-PN23WN |

So the cheapest automatic link from SOLIDWORKS to ProNest is a macro that writes flat-pattern
DXFs into the folder the Part Library Load Service watches. Whether that service needs a module
license wasn't found. Data Sync's prices, and whether it can reach Kinetic in Epicor's cloud,
remain open (`pronest.md` #28).

### 5.4 Epicor Kinetic REST from scripts

- **Surface:** every Kinetic service is on REST under OData v4, controlled by "API keys, access
  scopes, and standard authentication methods" [P-REST]. REST v2 needs an API key in the
  `x-api-key` header and a login on every call [S-EPV2].
- **Read through a BAQ** at `/api/v2/odata/{Company}/BaqSvc/{BaqID}/Data`; **write through an
  Epicor Function** at `/api/v2/efx/{Company}/{Library}/{Function}` [S-EPSHAPE]. Functions hold
  C# and can be called "from BPM directives, application events, RESTful services, scheduled
  jobs, or other functions" [P-EFX].
- **From PowerShell:** `Invoke-RestMethod` with the key and credentials from Windows Credential
  Manager or an environment variable, never in the script. **From Python:** `requests`, as in
  the `business-apps` skill's `epicor-kinetic` module.
- **Cadence:** monthly cloud releases since May 2026 [P-EKC]; test every script in Pilot first.
- **DMT** (CSV loads) also works in the cloud once Epicor adds it to the license and each user is
  enabled, per users' reports [S-DMTLIC].

### 5.5 Windows Task Scheduler and PowerShell as the scheduler

- Fine for exports, copies, backups and REST calls that need no GUI [S-SSPDMBK].
- PowerShell's execution policy "isn't a security boundary, it's defense in depth" [P-PSEP]:
  keep scripts in a folder only administrators can write, signed if possible.
- Run each task under its own account with only the rights it needs, log every run to a file,
  and email or flag failures. A judgment, not a cited rule.

### 5.6 Security and maintenance burden, side by side

| Glue | Who maintains it | What breaks it | Security exposure | Retest when |
|---|---|---|---|---|
| SOLIDWORKS macro (VBA or VSTA) | One engineer | Major release API changes; changed templates or property names | Runs with the user's rights; macros on a writable share can be altered | Each SOLIDWORKS major release and SP |
| .NET add-in | A developer | Same, plus .NET and installer upkeep | Loads into every session | Each release |
| Document Manager tool | A developer | Key renewal each major release | Key is a secret; never ship it | Each major release |
| AutoLISP library | One engineer | Rarely: LT's LISP is stable | Only from trusted paths | Each LT release |
| ProNest load service or Data Sync | ProNest administrator | ProNest updates; column mapping | Database credentials | Each ProNest update |
| Kinetic REST script | The script's owner | Monthly Kinetic releases; BAQ or Function changes | API key and service-account password | Monthly, in Pilot |
| DriveWorks Solo or Pro | A DriveWorks-trained engineer | Model renames; SOLIDWORKS and DriveWorks releases | Pro: SQL Server, web exposure if Live is public | Each release of either |
| Epicor CPQ | CPQ administrator plus a CAD builder machine | Epicor's SOLIDWORKS qualification lag; Kinetic releases | Kinetic integration user's password stored in CPQ | Each release of any of the three |

---

## 6. A staged path

Costs are list or reseller figures where found; "quote" means no price was found. Admin time is
this review's estimate.

### Stage 1: now, no new software

- **Decide** the early choices in the next subsection.
- **Build** one family master in SOLIDWORKS: global variables, a linked equations file on the
  share, a Fill Pattern with Geometry pattern on for perforations, the company gauge table, a
  property tab tied to Epicor's fields. Generate standard sizes as separate files.
- **Automate** the flat-pattern DXF and drawing PDF with one company macro; point ProNest's Part
  Library Load Service, if licensed, at the DXF output folder.
- **Share:** UNC path, Offline Files off, oplocks on, SMB 3, antivirus process exclusions,
  read-only standards and library folders.
- **Backups:** a tested restore and one offline copy; Google Drive as an off-site copy only.
- **Epicor:** manual entry checked at release, or a BAQ the macro reads to check a part number
  exists before release.
- **Cost:** $0 in licenses; perhaps 40 to 80 engineer hours for the first master, macro and
  share settings (estimate).

### Stage 2: modest spend

- **PDM Standard** on a Windows Server with SQL Express and the SolidNetWork license manager,
  once both seats are confirmed Professional device or network licenses. License included;
  implementation about $5,000 and training $2,000 per role [S-GEPDM]; plus a server and Windows
  Server license.
- **DriveWorks Solo** for the two families that take the most engineer time: quote per seat
  [S-GEDWBG][S-DWPRICE].
- **One Kinetic REST script** (PowerShell or Python): read a BAQ before release, write part,
  revision and BOM through an Epicor Function after review. Development time only, plus a
  monthly Pilot retest.
- **ProNest Data Sync** with Work Order Processing, quoted against Kinetic in the cloud
  (`pronest.md` #28).
- **Cost:** low five figures in total, mostly services and a server (estimate).

### Stage 3: full integration

- **DriveWorks Pro** (Administrator, Autopilot, Live) on SQL Server, calling Kinetic over REST,
  if sales or customers must configure: $12,000 to $60,000 per project [S-GEDWBG]; **or Epicor
  CPQ** if Epicor should own the rules and the front end, once it qualifies the shop's SOLIDWORKS
  release [P-CPQCAD]: per-user subscription, quote.
- **PDM Professional** for automated PDF and DXF on release and an API: $2,742 plus $746 a year
  per CAD Editor, SQL Server Standard, implementation about $9,000 [S-GEPDM]; or CADLink from PDM
  into Kinetic (`workflow-best-practices.md` §4.2), quote.
- **ProNest** Data Sync, Work Order Processing and Plate Inventory, or NESTLink: quote.
- **Cost:** tens of thousands of dollars in year one, a part-time administrator, and a release
  calendar across SOLIDWORKS, DriveWorks or CPQ, ProNest and Kinetic (estimate).

### Decisions to make before Stage 1, so later stages don't rename or remodel

| Decision | Choose now | Why it can't wait |
|---|---|---|
| Part number to file | One released part number per file; masters separate from released files | Splitting configurations later is a migration [P-5STRAT]; PDM and Epicor key on the file |
| Configurations | Only for representations and library parts of 20 sizes or fewer | Dassault's threshold [P-5STRAT]; file size and save time [P-CFGDATA] |
| Property names | One frozen list, named as Epicor's fields, file-level for identity properties | PDM data cards and every integration map to these names [S-JAVPDM] |
| File names | Unique across the share, letters, digits, hyphen and period | PDM can refuse duplicates [S-BBPDM]; ProNest and Epicor match on name |
| Folder plan | Shallow: families, library, vendor files, released exports | Moving files later breaks references [S-GENP] |
| Where rules live | Per family: Epicor configurator, SOLIDWORKS, or DriveWorks, never two | Two copies drift (`workflow-best-practices.md` §2.3) |
| Model style | Bottom-up, no in-context references in family masters | DriveWorks and batch generation fail on in-context models [S-GEDWBG][P-EXTREF] |
| Perforation output | Holes in the DXF or applied in ProNest | Decides the master's features and the DXF size (`solidworks.md` #40) |
| Weldment structure | Plates as bodies in a weldment part, or parts in an assembly | Drives DXF export, BOM and the Epicor method |
| SOLIDWORKS version policy | Move both seats together, and check every automation product's qualified list first | CPQ lists only up to 2024 SP5 [P-CPQCAD]; DriveWorks needs 23 SP1 or later for 2026 [P-DWVER] |
| Paths | UNC everywhere | Mapped drives break installs and references [P-IG26] |

---

## What a shop like this should adopt

1. **One released part number per file**, generated from a family master; configurations only
   for simplified views and for library parts with 20 sizes or fewer.
2. **A Fill Pattern with the Perforation layout and Geometry pattern on** for perforated plate,
   after a one-plate trial of holes in the DXF against ProNest's own pattern tools.
3. **Screens modeled as plate with properties, hooks as sheet metal**, never wire by wire.
4. **A frozen property list named after Epicor's fields**, file-level for identity, and unique
   file names across the share, so PDM Standard can be adopted later without renaming.
5. **The CAD share set correctly:** UNC path, Offline Files off, oplocks on, SMB 3, process-level
   antivirus exclusions, read-only standards and library folders.
6. **Backups with one offline copy and a tested restore.** Google Drive for released copies and
   off-site storage only.
7. **One company macro** for flat-pattern DXFs and PDFs, kept in version control with one owner,
   feeding a folder ProNest watches.
8. **DriveWorks Solo before DriveWorks Pro or Epicor CPQ**, unless sales or customers must
   configure; and check any product's SOLIDWORKS support list before upgrading SOLIDWORKS.
9. **A named owner and a retest date for every link** (macro, script, DriveWorks project, Data
   Sync mapping), recorded beside the standards on the share.

---

## Questions this raises for the owner

1. Are both SOLIDWORKS seats Design Professional, and are they standalone, network or
   single-user (3DEXPERIENCE ID) licenses? (*Help > Licenses* in SOLIDWORKS, and the reseller's
   last invoice.)
2. Is the yearly SOLIDWORKS subscription current on both seats? (Reseller invoice or the
   SOLIDWORKS customer portal; it gates the Document Manager key and PDM Standard updates.)
3. Is a Windows server available for a SolidNetWork license manager and PDM Standard, and who
   looks after it? (IT or whoever manages the office file server.)
4. Which families take the most engineer hours per order today, and roughly how many orders a
   month each? (The engineers' own estimate, or Epicor job history by part class.)
5. For each family, should Epicor's configurator own the rules (sales configures), or should the
   CAD model? (A decision for the owner with sales and engineering.)
6. Will anyone outside engineering need to configure products, now or within three years?
   (Sales management.)
7. Which Epicor configurators exist today, and for which products? (Kinetic: *Configurator
   Entry*, listing configurator IDs.)
8. Is the Epicor Product Configurator, Epicor CPQ or DMT on the Kinetic license? (The Epicor
   account manager; Kinetic's own license screen was not checked for this review.)
9. Which ProNest modules are licensed, including Data Sync and the Part Library Load Service?
   (ProNest *Help > About*, or Hypertherm's license certificate.)
10. Should perforations go in the DXF, or be applied in ProNest? (A one-plate trial by an
    engineer and the ProNest programmer.)
11. Are plate weldments to be weldment parts with plate bodies, or assemblies of plate parts?
    (An engineering decision; check how Epicor methods are built today for one weldment.)
12. Is Offline Files enabled on the CAD share, and what are the server snapshot retention and
    offline backup today? (`Get-SmbShare | Select Name,CachingMode` on the server; the backup
    software's job list.)
13. What does the company's antivirus exclude now, and who can change it? (IT or the antivirus
    console.)
14. Who will own each piece of automation, and how many hours a month can they give it?
    (The owner.)
15. What is the budget ceiling for the next twelve months, so the right quotes are requested?
    (The owner.)

---

## Not found or unverified

- **Prices:** DriveWorks Solo and Pro list prices (only a reseller's project range and
  aggregator figures in unclear currency); Epicor CPQ (aggregator figures only); Tacton;
  Configure One; ProNest Data Sync and the Part Library Load Service; CADLink; NESTLink; the
  SolidNetWork server fee for a PDM-only license server.
- **Epicor CPQ and SOLIDWORKS 2025 or 2026:** not in Epicor's published table as of 2026-07-14;
  whether qualification is in progress wasn't found.
- **DriveWorks and Epicor:** no connector, PowerPack or published case of DriveWorks writing to
  Kinetic in the cloud. The REST route is inferred from DriveWorks' generic HTTP task.
- **Kinetic Product Configurator:** whether it is a separately licensed module in the cloud; any
  CAD output.
- **Configure One's** current SOLIDWORKS integration, and how it moved from Autodesk to Revalize.
- **ProNest:** a public API or automation-interface document; how Data Sync reaches a cloud ERP;
  whether the Part Library Load Service ships with ProNest 2025 or needs a module.
- **SOLIDWORKS unattended runs:** a Dassault statement on running SOLIDWORKS automation without a
  logged-on user. The advice above rests on general Windows behavior [S-SMARTB].
- **SOLIDWORKS 2026 help pages** for macros and VSTA couldn't be fetched; their content was read
  through a search extract [P-VSTA].
- **Configuration limits:** no published maximum configuration count or file size was found
  beyond Dassault's 20-configuration guidance for the 3DEXPERIENCE path [P-5STRAT].
- **ProNest with thousands of holes per part:** performance and DXF size not tested.

---

## Sources

All read 2026-12-04.

### Primary

| Tag | Source | URL |
|---|---|---|
| P-OST | Dassault Systèmes, Offering Specific Terms for SOLIDWORKS Desktop Release 2026 (November 2025), §2.2.1, §2.2.2, Tables 1 and 3 | https://www.3ds.com/assets/Terms/OfferingSpecificTerms/SOLIDWORKS_Desktop_2026_.pdf |
| P-SWREQ | SOLIDWORKS, System Requirements (antivirus, Windows and Office lifecycle, notes 9 and 10) | https://www.solidworks.com/support/system-requirements |
| P-IG26 | SOLIDWORKS 2026 Installation and Administration guide (UNC paths for administrative images) | https://files.solidworks.com/Supportfiles/SW_Installation_Guide/2026/English/install_guide.pdf |
| P-CFGDATA | SOLIDWORKS 2026 help, Managing Configuration Data | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_Managing_Configuration_Data_Help.htm |
| P-5STRAT | Dassault SolidPractices, "5 Recommended Strategies for Working With Part and Assembly Configurations" (2026-06-10) | https://3dswym.3dexperience.3ds.com/wiki/solidworks-news-info/5-recommended-strategies-for-working-with-part-and-assembly-configurations_rY9md8q-Q7qqH430xV6-TQ |
| P-EXTREF | SOLIDWORKS 2022 help, Best Practice for Configurations with External References | https://help.solidworks.com/2022/English/SolidWorks/sldworks/HID_EXTERN_REFS_MSG_WARNING_HELP.htm |
| P-LINK | SOLIDWORKS 2026 help, Linked Values | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_shared_values.htm |
| P-SMART | SOLIDWORKS 2026 help, Smart Components | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_smart_components.htm |
| P-CPUB | SOLIDWORKS 2026 help, Configuration Publisher | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_configuration_publisher_top.htm |
| P-FILL | SOLIDWORKS 2026 help, Fill Pattern PropertyManager | https://help.solidworks.com/2026/english/SolidWorks/sldworks/HIDD_DVE_AREA_FILL_PATTERN.htm |
| P-COSM | SOLIDWORKS 2026 help, Cosmetic Patterns | https://help.solidworks.com/2026/english/SolidWorks/sldworks/t_Cosmetic_Patterns_Overview.htm |
| P-LIB | SOLIDWORKS 2026 help, Library Features | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_library_features.htm |
| P-PACK | SOLIDWORKS 2026 help, Pack and Go Overview | https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_Pack_and_Go.htm |
| P-VSTA | SOLIDWORKS 2026 API help, VSTA 2015 (read through a search extract; the page needs JavaScript) | https://help.solidworks.com/2026/english/api/sldworksapiprogguide/GettingStarted/VSTA_2015.htm |
| P-SWAPI | SOLIDWORKS 2027 API help, Standalone and Add-in Applications Overview (as cited in the `business-apps` skill, checked 2026-11-26) | https://help.solidworks.com/2027/English/api/sldworksapiprogguide/GettingStarted/SolidWorks_API_Standalone_and_Add-in_Applications_Overview.htm |
| P-SWAPISUP | SOLIDWORKS, API Support (Document Manager key) | https://www.solidworks.com/sw/support/api-support.htm |
| P-SWCSPRICE | SOLIDWORKS, Design with Cloud Services Plans and Pricing | https://www.solidworks.com/how-to-buy/solidworks-design-cloud-services-plans-pricing |
| P-COLLAB | SOLIDWORKS, Collaborative Designer for SOLIDWORKS | https://www.solidworks.com/product/collaborative-designer-solidworks |
| P-DWCMP | DriveWorks Pro 24 documentation, DriveWorks Feature Comparison | https://docs.driveworkspro.com/Topic/DriveWorksFeatureComparison |
| P-DWLIC | DriveWorks documentation, Licensing; Fixed Licenses | https://docs.driveworkspro.com/topic/Licensing ; https://docs.driveworkspro.com/topic/FixedLicenses |
| P-DWHTTP | DriveWorks documentation, Send HTTP Request | https://docs.driveworkspro.com/topic/SendHTTPRequest |
| P-DWINT | DriveWorks documentation, Integrating DriveWorks with Business Systems | https://docs.driveworkspro.com/topic/Integration |
| P-DWJSON | DriveWorks documentation, JSON Document | https://docs.driveworkspro.com/topic/JSONDocument |
| P-DWVER | DriveWorks documentation, Supported DriveWorks Versions (KB13103006); 23 SP1 and 24 SP1 information | https://docs.driveworkspro.com/topic/SupportedVersions ; https://docs.driveworkspro.com/Topic/23SP1Information ; https://help.driveworkssolo.com/topic/24SP1Information |
| P-CPQCAD | Epicor CPQ help, Understanding CAD Outputs (updated 2026-07-14) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665038535437-Understanding-CAD-Outputs |
| P-CPQEXT | Epicor CPQ help, SolidWorks Events and Functions (updated 2026-04-30) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665009211533-SolidWorks-Events-and-Functions |
| P-CPQKIN | Epicor CPQ help, About Epicor Kinetic & CPQ (updated 2026-05-28) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665037880717-About-Epicor-Kinetic-CPQ |
| P-CPQSET | Epicor CPQ help, Integrations Settings (updated 2026-03-27) | https://cpqhelp.zendesk.com/hc/en-us/articles/25665056410125-Integrations-Settings |
| P-CPQ261 | Epicor CPQ help, What's New in CPQ 2026.1 (updated 2026-08-19) | https://cpqhelp.zendesk.com/hc/en-us/articles/48074363749645-What-s-New-in-CPQ-2026-1 |
| P-REST | Epicor, Open REST API | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/tools-and-technology/open-rest-api/ |
| P-EFX | Epicor, Epicor Functions (as cited in the `business-apps` skill, checked 2026-11-26) | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/tools-and-technology/epicor-functions/ |
| P-EKC | Epicor blog, Release 2026.100 of Kinetic (monthly cadence) | https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/ |
| P-TACDA | Tacton, Design Automation | https://www.tacton.com/use-case/design-automation/ |
| P-TACPD | Tacton, CPQ SaaS Product Description v5.0 (released 2026-11-24), §4.2.7 | https://www.tacton.com/wp-content/uploads/2026/03/Tacton-CPQ-SaaS-Product-Description_v01.pdf |
| P-ADSKC1 | Autodesk News, "Autodesk Expands into Configure-Price-Quote with Acquisition of Configure One" (2015-10-29) | https://adsknews.autodesk.com/en/news/autodesk-expands-into-configure-price-quote-with-acquisition-of-configure-one/ |
| P-SNOW | ServiceNow press release, acquisition of Logik.ai (2025-04-03) | https://newsroom.servicenow.com/press-releases/details/2025/ServiceNow-to-boost-CRM-offering-with-acquisition-of-Logik-ais-best-in-class-AI-powered-CPQ-solution/default.aspx |
| P-LOGIKAX | Salesforce AppExchange, Logik.io listing | https://appexchange.salesforce.com/appxListingDetail?listingId=a0N4V00000DkV9tUAF |
| P-PN27 | Hypertherm, ProNest 2027 product page | https://www.hypertherm.com/hypertherm/pronest/pronest-cadcam-nesting-software/ |
| P-PNMOD | Hypertherm, ProNest optional modules | https://www.hypertherm.com/products/software/pronest-optional-modules/ |
| P-PN21WN | Hypertherm, What's New in ProNest (2021 releases; HYP239382) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP239382 |
| P-PN23WN | Hypertherm, What's New in ProNest 2023 (HYP266532) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP266532 |
| P-PN10 | Hypertherm, ERP/MRP/MES integration brochure | https://www.hypertherm.com/Download?fileId=HYP121900&zip=False |
| P-PN11 | Hypertherm, Data Sync brochure | https://www.hypertherm.com/Download?fileId=HYP162303&zip=False |
| P-PNCW | Hypertherm, Coursework – ProNest 2017 student workbook (HYP169701) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP169701 |
| P-SMBSET | Microsoft Learn, Set-SmbShare (CachingMode, LeasingMode) | https://learn.microsoft.com/en-us/powershell/module/smbshare/set-smbshare?view=windowsserver2025-ps |
| P-SMBFEAT | Microsoft Learn, SMB features in Windows and Windows Server | https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-feature-descriptions |
| P-SMBVER | Microsoft Learn, Detect, enable, and disable SMBv1, SMBv2, and SMBv3 | https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3 |
| P-MSOFF | Microsoft Tech Community (Storage at Microsoft blog), "Demystify Offline Files" (2019-04-10) | https://techcommunity.microsoft.com/blog/filecab/demystify-offline-files/425572 |
| P-PSEP | Microsoft Learn, about_Execution_Policies | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies |
| P-GDVER | Google Drive Help, Check activity & file versions | https://support.google.com/drive/answer/2409045 |
| P-GDSHR | Google Workspace Learning Center, Shared drive limits | https://support.google.com/a/users/answer/7338880 |
| P-CISARW | CISA, #StopRansomware Guide (October 2023 edition) | https://www.cisa.gov/stopransomware/ransomware-guide ; https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf |
| P-CDATA | CData, Epicor Kinetic drivers and connectors (the vendor's own product page) | https://www.cdata.com/drivers/epicorkinetic/ |

### Secondary

| Tag | Source | URL |
|---|---|---|
| S-GEPAT | GoEngineer, "SOLIDWORKS Design for Performance with Patterns" (2020-07-27) | https://www.goengineer.com/blog/SOLIDWORKS-Design-for-Performance-with-Patterns |
| S-GEDWBG | GoEngineer, "The DriveWorks Buyer's Guide" (2026-11-23) | https://www.goengineer.com/driveworks-buying-guide |
| S-GEDWPI | GoEngineer, "DriveWorks Price Increase 2026 – FAQ" (2026-11-23) | https://www.goengineer.com/blog/driveworks-price-increase |
| S-DWPRICE | Aggregator listings for DriveWorks (SourceForge, Capterra), via search extract | https://sourceforge.net/software/product/DriveWorks/ ; https://www.capterra.com/p/102692/DriveWorks/ |
| S-B10 | Base 10 Consultants, "Calling web services from DriveWorks" (2026-11-15) | https://base10consultants.com/driveworks/driveworks-http-request-json-xml/ |
| S-TOM | Tomerlin-ERP (Epicor partner), Epicor Kinetic Product Configurator | https://tomerlin-erp.com/configurator/ |
| S-E2BFS | Epicor 10.1.500 Feature Highlights, partner-hosted copy | https://tomerlin-erp.com/wp-content/uploads/2017/01/Epicor10_FeatureSummaryHighlights_101500.pdf |
| S-E2B | e2b teknologies, "Making Sense of Configured Products & Rules-Based Configurators" (2018-07-25) | https://e2btek.com/making-sense-configured-products-rules-based-configurators/ |
| S-UDM | EpiUsers, "Can't use out and ref in Kinetic Configurator UD methods" (2024-03-06) | https://www.epiusers.help/t/cant-use-out-and-ref-in-kinetic-configurator-ud-methods/112481 |
| S-EPCFG1 | EpiUsers, "Dynamic drawings (blueprints) with Epicor configurator?" | https://www.epiusers.help/t/dynamic-drawings-blueprints-with-epicor-configurator/77221 |
| S-EPCFG2 | EpiUsers, "Configurator - Update MOM upon receiving data from external calculations" (2018-10-24) | https://www.epiusers.help/t/configurator-update-mom-upon-receiving-data-from-external-calculations/49042 |
| S-ENSRG | Encompass (Epicor partner), Kinetic 2021.2 Release Guide (Epicor CPQ subscription) | https://encompass-inc.com/storage/2025/08/MFG-Kinetic-2021.2-Release-Guide-ENS.pdf |
| S-CPQPRICE | Aggregator listings for Epicor CPQ (Capterra, Software Advice, SourceForge), via search extract | https://www.capterra.com/p/160099/KBMax-3D-CPQ/pricing/ ; https://sourceforge.net/software/product/Epicor-CPQ |
| S-REVAL | Configure One company profile and Revalize formation, via search extract | https://configureone.com/ |
| S-RULE | Automation World, "Siemens PLM Software Acquires RuleStream" (2009-10-13) | https://www.automationworld.com/home/news/13299231/siemens-plm-software-acquires-rulestream |
| S-GEPDM | GoEngineer, "Your Guide to Buying SOLIDWORKS PDM" (2025-04-11) | https://www.goengineer.com/guide-to-buying-solidworks-pdm |
| S-SSPDMBK | Solid Solutions, "How to Backup your Data in SOLIDWORKS PDM Standard" (2024-12-23) | https://www.solidsolutions.co.uk/standard-procedure-how-to-backup-your-data-in-solidworks-pdm-standard/ |
| S-GENP | GoEngineer, "Non-PDM File Management Recommendations" (2014-07-15) | https://www.goengineer.com/blog/non-pdm-file-management-recommendations |
| S-SSCLOUD | Solid Solutions, "Cloud Storage and SOLIDWORKS Best Practices" | https://swooddocs.web.app/swood/about-cloud-storage |
| S-SIEMRO | Siemens community, "Assemblies stuck as read only" (2024-03-13; an Offline Files lock case) | https://community.sw.siemens.com/s/question/0D5Vb000003mKcUKAU/assemblies-stuck-as-read-only |
| S-HRAV | Hawk Ridge Systems, "What are Antivirus Recommendations for SOLIDWORKS?" (updated 2026-10-06) | https://support.hawkridgesys.com/hc/en-us/articles/360060162592-What-are-Antivirus-Recommendations-for-SOLIDWORKS |
| S-SBAV | Solidboris, "SOLIDWORKS Antivirus Guide" (2026-10-15) | https://solidboris.com/our-blog/tpost/solidworks-antivirus |
| S-HRDM | Hawk Ridge Systems, "How to Request a SOLIDWORKS Document Manager API License Key" (updated 2026-10-06) | https://support.hawkridgesys.com/hc/en-us/articles/360037482172-How-to-Request-a-SOLIDWORKS-Document-Manager-API-License-Key |
| S-HRDMI | Hawk Ridge Systems, "How to Install and Activate the SOLIDWORKS Document Manager API" (updated 2026-10-23) | https://support.hawkridgesys.com/hc/en-us/articles/16030304818445-How-to-Install-and-Activate-the-SOLIDWORKS-Document-Manager-API |
| S-BBPDM | Blue Byte Systems, "Migrating Data to SOLIDWORKS PDM: The Complete Checklist" (2026-11-05) | https://bluebyte.biz/solidworks/solidworkspdm/migrating-data-to-solidworks-pdm-checklist/ |
| S-TMPDM | TriMech, "SOLIDWORKS PDM Data Migration Best Practices Guide" (2025-10-07) | https://trimech.com/solidworks-pdm-data-migration-best-practices-guide/ |
| S-CIPDM | Central Innovation, "Moving files to SolidWorks PDM vault" | https://centralinnovation.com/resources/moving-files-to-solidworks-pdm-vault |
| S-JAVPDM | Javelin, "Migrating to SOLIDWORKS PDM Standard or Professional" (2015-12-09) | https://www.javelin-tech.com/blog/2015/12/migrating-to-solidworks-pdm-standard/ |
| S-TRIM | Trimble Help, Tekla PowerFab, "3. ProNest Initial Setup" | https://help.trimble.com/article/3-pronest-initial-setup |
| S-SMARTB | SmartBear TestComplete docs, "The operation cannot be performed because the user session is non-interactive" (GUI programs under scheduled tasks) | https://support.smartbear.com/testcomplete/docs/testing-with/running/messages/operation-cannot-be-performed-user-session-noninteractive.html |
| S-EPV2 | EpiUsers, "Rest Services V2" (as cited in the `business-apps` skill, checked 2026-11-26) | https://www.epiusers.help/t/rest-services-v2/57725 |
| S-EPSHAPE | EpiUsers, "REST EFX BAQ examples from a Python script" (as cited in the `business-apps` skill, checked 2026-11-26) | https://www.epiusers.help/t/rest-efx-baq-examples-from-a-python-script/115273 |
| S-DMTLIC | EpiUsers, "DMT License PSA" and related threads, via search extract | https://www.epiusers.help/t/dmt-license-psa/103999 |
| S-LT3, S-LT4 | Autodesk AutoCAD LT 2027 help on AutoLISP, as cited in `autocad-lt.md` [S3], [S4] | https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-LT-AutoLISP/files/GUID-037BF4D4-755E-4A5C-8136-80E85CCEDF3E.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-LT-Customization/files/GUID-FDB4038D-1620-4A56-8824-D37729D42520.htm |

Notes: S-LT3 and S-LT4 are Autodesk's own help and so primary in substance; they keep the
companion file's tags. The companion reviews in this folder (`workflow-best-practices.md`,
`solidworks.md`, `autocad-lt.md`, `pronest.md`) are cited by section or decision number, and
their source lists carry the URLs for those citations.
