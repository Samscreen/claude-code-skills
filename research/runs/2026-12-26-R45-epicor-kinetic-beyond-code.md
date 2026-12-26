# Verification: R45 Epicor Kinetic beyond code (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`epicor-data-and-reports`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited, except that sources 29
and 30 lost their links, which led to document-sharing sites.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Monthly releases were announced for May 2026, but new features began with 2026.103 | Verified | Epicor staff on the user forum, 2026-10-12: 2026.101 and .102 were internal only |
| 2026.104 was the first required release | Verified, as a user relaying Epicor's notice | Forum thread 137560, 2026-10-02 |
| 2026.104's production update was postponed | Verified | Forum thread 138335, quoting Epicor's schedule, 2026-11-05 |
| Only 2026.104 was postponed | Imprecise: 2026.105's automatic production update was postponed too, which the report missed | Epicor staff, forum thread 134486, 2026-12-11 |
| Each release has a two-month window to take it | Verified, as staff's statement | Epicor staff, forum thread 134486, 2026-05-04 and 2026-05-07; a partner's page says the same |
| Flex, Life Sciences, Enterprise and Government Cloud tenants aren't on the monthly track | Verified, as staff's statement | Epicor staff, forum thread 134486, 2026-12-11 |
| The next yearly release is 2027.100, in March 2027 | Imprecise: expected in March, with no official date yet | Forum thread 139216, quoting Epicor support, 2026-12-22 |
| 2028.1 is the last on-premises feature release, and only a news site gives its support end | Not verified again: Epicor's page refused a scripted read; an existing fact, `ek-onprem-final`, already quotes Epicor's own announcement for both | Fact checked 2026-11-26 |
| DMT needing its own license is out of date | Imprecise: the separate license ended with 2023.1, but DMT is still a licensed module, and each user needs a box turned on | Forum thread 103999, 2023-06 and 2023-09 |
| DMT ships in the Power Tools client | Verified, as a user's statement | Forum thread 103947, 2026-04-13 |
| DMT uses the screens' business logic and reads Excel and CSV | Not verified at Epicor, whose page refused a scripted read; a forum case shows BPMs run on a DMT load | Forum thread 117027, 2024-07 |
| Load order: codes, then customers and suppliers, then parts, revisions and methods | Verified for parts to materials, from two users; the codes and customers part is reasoning | Forum threads 41666 (2017) and 117820 (2024) |
| A bad load is undone with a DMT delete or an update from an earlier export | Verified for the update; no restore by Epicor was found | Forum thread 77783, 2021-04 |
| A copied report style is safe across updates | Imprecise: it needs its own path under CustomReports, and users still saw old files return | Forum threads 102783 (2023) and 131163 (2025-12) |
| Copied report data definitions survive an update by design | Contradicted: a copy isn't updated, so a form can fail when Epicor's program expects new columns | Forum threads 136154 (2026-07) and 119627 (2024) |
| Advanced Print Routing is licensed separately | Verified, as a user's statement from 2017 | Forum thread 38452 |
| Its rules can't be edited in the browser | Verified, 2026-04 | Forum thread 134122 |
| Drawings can't print with the traveler | Contradicted: print routing with Epicor's ECM does it, PDFs only for one user | Forum threads 90087 (2022) and 122793 (2025-07) |
| No barcode guidance was found | Contradicted: the cloud's report servers have a Code 128 font, whose text must be encoded for it | Forum thread 117725, 2024-08 |
| Edge Agent has been required since 2026.1 for local printing and network files | Contradicted as a flat rule: staff say it isn't required, only simpler; the printer icon needs it and print preview doesn't | Forum thread 131097, 2025-12-02 and 2026-01-15 |
| ECM and SharePoint attachments open without Edge Agent | Verified, as users' statements | Forum threads 129462 (2025-10) and 131408 (2025-12) |
| Actual labor uses the employee's rate, not the resource group's | Imprecise: true for Time and Quantity entry; quantity only and backflushed labor use the resource group's rate | Forum threads 135440 (2026-06), 117815 (2024-08) and 46575 (2018) |
| Burden comes from the resource group | Verified, as users' statements; its hours depend on the group's Burden = Labor and Split Burden boxes | Forum threads 117815 and 136874 (2026-08, quoting Epicor's help) |
| Crew size multiplies estimated labor but not estimated burden | Verified, as a user's finding | Forum thread 67207, 2020-05 |
| The estimate is frozen on the job | Verified for unit costs, as a user's statement; deleting the details and getting them again refreshes it | Forum threads 137322 (2026-09) and 87892 (2022) |
| A job's cost is final after closing and COS/WIP capture | Verified, as users' statements | Forum threads 72827 (2021) and 137322 (2026-09) |
| Whether a revision's attachment reaches the job wasn't found | Contradicted: several users say it does; changing the job's part or revision replaces the set | Existing fact `eed-att-rev`; forum thread 113876, 2024-04 |
| Planning by revision is licensed, and sold in the Advanced Manufacturing bundle | Verified as licensed, by users; the bundle isn't verified, as Epicor's page refused a scripted read | Forum threads 96063 (2022-11) and 129148 (2025-10) |
| Epicor staff said planning by revision needs a license | Imprecise: a user passed on an answer without naming who gave it; staff said separately that they believe it needs one | Forum threads 96063 and 129148 |
| The Signature package includes a read-only database copy | Not verified: Epicor's page refused a scripted read; a user says it can be bought at extra cost | Forum thread 132534, 2026-02 |
| The drawing number field is more likely 20 characters than 25 | Not verified: a guess from post dates; the existing module's "disputed" stands | Forum thread 107511, 2023-09 |
| The Kinetic configurator and Epicor CPQ are separate products | Verified: staff said in 2023 there was no plan to retire the configurator | Forum thread 104896, 2023-07 |
| CPQ writes a whole method into Kinetic | Not verified: the help page refused a scripted read | None |

Not used from the report: the bundle contents, backup retention and uptime figures, CPQ's Snap
language, the labor and material service calls (leads only), the Enterprise Times support dates, the
Epicor Ideas entry, and the list of tool versions.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R45 · FORM: research-result v1
Save as: R45-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R45: Epicor Kinetic beyond code: loading data, reports, travelers, attachments, configurator and monthly updates

## 1. Summary

The bottom line: Kinetic's public cloud now updates monthly, but the rollout has been uneven. 2026.100 shipped in May 2026, the first monthly feature release was 2026.103 in August,\[1\]\[2\] 104 was the first required one, and 104's production rollout was postponed in November.\[3\]\[4\] A cloud customer therefore needs a standing monthly regression routine, not a twice-a-year upgrade project.

**TL;DR**
- Monthly cloud releases are real but newer and messier than "since May 2026" suggests. Epicor announced the cadence with 2026.100 in May 2026. Epicor's Tim Shoemaker describes a two-month window to self-apply each release.\[5\] Most public-cloud tenants are on the "Continuous" track, and a March annual baseline (2027.100) is next.\[2\]\[6\]
- Epicor's own pages settle two points that until now rested on forum posts. Planning by Revision (PBR) is a separately sold item in the Advanced Manufacturing bundle, and the Signature cloud package includes a read-only copy of the live database.\[7\] DMT validates against business logic and reads Excel and CSV files.\[8\]
- Much of the rest (APR, report styles, attachments, job costing, Pull/Plan as Assembly, `DrawNum` length) is documented publicly only on the user forum or in customer-only help. Several items in "What we believe" need correcting. Each open question below names the screen or test that settles it in the customer's own system.

**More**
- The last on-premises Kinetic release is 2028.1. Epicor's page says it is the last to include new on-premises features, but gives no month or support end dates.\[9\] Enterprise Times (9 January 2026) reports Epicor's schedule as 2028.1 tentatively in January 2028, with Active Support through 31 December 2029 and Sustaining Support from 1 January 2030. This is secondary; we opened no Epicor press release.
- In Epicor's terms, "monthly" covers only eligible public-cloud tenants.\[2\] Flex subscription, Life Sciences, Enterprise Cloud and Gov Cloud tenants are on the Maintenance track.\[2\]\[6\]
- Epicor's bundles page still advertises "Bi-annual upgrades with 30-day testing window" for Select and 90-day deferral for Signature.\[7\] That wording predates the monthly model, so don't quote it as current.
- SSRS Breaking/Routing (Advanced Print Routing) is still not in the browser. Forum users in May 2026 could edit rules only through the classic screen in the Power Tools client.\[10\]
- From Kinetic 2026.1, Epicor's Edge Agent/Client is needed for local printing and network-file attachments. ECM and SharePoint attachments open natively in the browser without it.\[11\]
- Actual labor cost comes from the employee's rate, not the resource group. The resource-group labor rate drives only the estimate.\[12\] This is a common source of quoted-vs-actual variance.
- Pull as Assembly and Plan as Assembly are mutually exclusive. Pull builds the subassembly inside the parent job, Plan creates a separate make-direct job, and leaving both clear consumes from stock (forum consensus, February 2025).\[13\]
- Epicor CPQ (formerly KBMax) can write a whole method of manufacture into Kinetic from configurator rules written in its "Snap" language.\[14\]\[15\] The native Kinetic configurator is a separate product.\[16\]
- Inventory by revision is included in the base product, but planning by revision in MRP needs a licence (Epicor staff, relayed on the forum, November 2022). The bundles page confirms PBR is sold in a bundle.\[7\]\[17\]
- Release 104 production was postponed in November 2026,\[3\] and in December some tenants' Live sat on 2026.100.x while Pilot was on 2026.105.\[6\] Check Live and Pilot versions in the Cloud Management Portal each month.
- No peer-reviewed studies apply to this run's questions.
- Customers must test four things in their own pilot: `DrawNum` length, which revision a job gets on an effective-date tie, the REST call sequence for nesting feedback, and whether revision attachments follow the method to the job.

## 2. Corrections

| # | What we believed | Correct fact | Source |
|---|---|---|---|
| C1 | "Since May 2026 Kinetic's cloud updates monthly." | Partly wrong. Epicor announced the monthly cadence with 2026.100 in May 2026.\[5\] Per Epicor's Tim Shoemaker, 2026.101 and .102 were internal only and new features did not ship until 2026.103 (August 2026). A forum user reported an Epicor notice that 103 was optional and 104 "the first 'required' monthly release". 104's production rollout was then postponed in November 2026.\[3\]\[4\]\[18\] Monthly also applies only to the Continuous track, i.e. eligible public cloud.\[2\]\[19\] | Epicor blog, 5 May 2026; forum, 2 October and 5 November 2026; forum (Shoemaker), 11 December 2026 |
| C2 | "Last on-premises release is 2028.1." | Confirmed. Epicor's page says 2028.1 is the last to include new on-premises features but gives no month or support dates. "January 2028" and Active Support through 31 December 2029 (Sustaining Support from 1 January 2030) are reported by Enterprise Times, 9 January 2026. That is secondary; no Epicor press release was opened. | Epicor Innovation page (no date); Enterprise Times, 9 January 2026 (secondary) |
| C3 | "DMT … needs its own license." | Out of date. On the forum, Greg Payne ("DMT License PSA", 14 June 2023) wrote that the standalone DMT licence was "fully depreciated" in 2023.1. A later post in that thread says to verify the DataManagementTool module is licensed and enabled. Forum results we did not open say DMT ships in the Power Tools client. The customer should check the licence file (Company/Licensing screen) and EpicCare. | Forum (Payne), 14 June 2023; not found (primary) |
| C4 | "DMT loads data through the same business logic as the screens and reads spreadsheets and CSV."\[8\] | Confirmed by Epicor.\[20\] | Epicor DMT page |
| C5 | "A cloud customer edits a copied report style, never the system one." | Confirmed in substance, as forum practice rather than an Epicor statement. Also copy the RDD and give the copied style a new RDL path, or upgrades overwrite the changes.\[21\] Forum users also report 2024.2–2025.2 bugs in which an uploaded RDL was not picked up.\[22\]\[23\] | Forum (search results; see §9) |
| C6 | "Advanced Print Routing … licensed separately." | Likely true but not verified from an opened page.\[24\]\[25\] The opened forum thread shows APR rule editing is still not in the browser in 2026, and only the classic screen exposes the designer.\[10\] | Forum, 14 April–26 May 2026 |
| C7 | "Classic screens are gone; customizations must be rebuilt in Application Studio." | Out of date in one important way. Classic screens remain reachable through the Power Tools client for some tools: APR rule design needed the classic Report Style screen in May 2026.\[10\] Most UI customizations must still be rebuilt in Application Studio.\[26\] | Forum, May 2026 |
| C8 | "Attachments … not on a server file share; opening one may need Edge Agent." | Refine. From 2026.1, Edge Agent/Client is required for local printing and local/network file access. ECM and SharePoint attachments are browser-native and don't need it.\[11\] Google Drive/Dropbox support and the lack of server-side file system storage in the cloud appear only in forum results we did not open.\[27\]\[28\] | Forum (Wonsil), 18 October 2025 |
| C9 | "Job costing … rates come from the resource group." | Wrong for actual labor. Actual labor is costed at the employee's rate, and the resource-group labor rate drives only estimates.\[12\] Burden rates for estimate and actual do come from the resource or resource group (costing burden rate), per forum discussion we saw only in search results.\[29\]\[30\] | Forum, 2 August 2018 |
| C10 | "The estimate is frozen on the job." | Contested/unverified. Forum results (unopened) say changing resource-group rates affects only new jobs, and that estimates are recalculated when the job's method changes.\[31\] Test in pilot. | Not found (primary) |
| C11 | "An attachment on a part's revision is copied to the job with the method." | Not found. No opened source confirms or refutes it. The customer must test it with Get Details in pilot. | — |
| C12 | "Product configurator writes methods and prices; retest at each update." | Confirmed for Epicor CPQ writing methods.\[15\] The retesting advice is good practice; no Epicor source mandates it. | Epicor CPQ help, 28 May 2026 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Monthly cadence announced | From May 2026 release (2026.100)\[18\] | https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/ | "Starting in May 2026, cloud customers will receive smaller, more frequent updates."\[18\] | 5 May 2026 |
| F2 | Self-apply window | ~2 months per release via CMP (Epicor staff, forum)\[5\] | https://www.epiusers.help/t/kinetics-transition-to-monthly-ci-cd-releases-what-is-your-opinion/134486?page=3 | "take the update anytime in the two month window"\[32\] | 4 May 2026 (forum) |
| F3 | Track membership | Public cloud = Continuous unless Flex, Life Sciences, Enterprise or Gov Cloud\[6\] | https://www.epiusers.help/t/kinetics-transition-to-monthly-ci-cd-releases-what-is-your-opinion/134486?page=19 | "You are continuous track unless they have a flex subscription"\[6\] | 11 December 2026 (forum) |
| F4 | First required monthly release | 2026.104 | https://www.epiusers.help/t/ci-cd-releases-2026-103-2026-104-via-cmp/137560 | "104 will be the first 'required' monthly release"\[4\] | 2 October 2026 (forum) |
| F5 | 104 production postponed | Date TBD at the time | https://www.epiusers.help/t/so-is-104-production-postponed-this-weekend/138335 | "Postponed-date to be announced once it is rescheduled"\[3\] | 5 November 2026 (forum) |
| F6 | Annual baseline | Each March (secondary)\[2\] | https://onekloudx.com.au/epicor-kinetic-monthly-releases/ | "the bigger changes concentrated into one annual baseline release each March"\[2\] | 28 August 2026 (secondary) |
| F7 | Last on-prem release | 2028.1 | https://www.epicor.com/en-us/sp/innovation-moves-to-the-cloud/ | "This will be the last to include new features deployed on-premises."\[9\] | No date (read 26 December 2026) |
| F8 | DMT uses business logic | Yes | https://www.epicor.com/en-us/industry-productivity-solutions/modules/data-management-connectivity/dmt/ | "DMT validates data integrity against business logic and will inform you of required fields."\[20\] | No date (read 26 December 2026) |
| F9 | Read-only DB copy | Included in Cloud Signature\[7\] | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/ptw-kinetic-bundles/ | "Read-only copy of live database"\[7\] | No date, © 2026 |
| F10 | Edge Client needed | From 2026.1 for local printing and network files\[11\] | https://www.epiusers.help/t/attachments-in-kinetic-temporary-files/129462 | "Starting with Kinetic 2026.1, you'll have to install it" | 18 October 2025 (forum) |
| F11 | APR rules in browser | Not available in 2026\[10\] | https://www.epiusers.help/t/ssrs-breaking-and-routing/134122 | "SSRS Breaking/Routing is in Power Tools. It's not in the browser, yet." | 14 April 2026 (forum) |
| F12 | Pull as Assembly | Built inside parent job\[13\] | https://www.epiusers.help/t/plan-as-assembly-and-pull-as-assembly/123320 | "Pull As Assembly: assembly made within the parent job" | 19 February 2025 (forum) |
| F13 | Actual labor rate | Employee rate, not resource group\[12\] | https://www.epiusers.help/t/labor-posting/46575 | "not used by the system for actual labor" | 2 August 2018 (forum) |
| F14 | Planning by revision | Licensed\[17\] | https://www.epiusers.help/t/inventory-by-revision-licensed-or-not/96063 | "If you want to Plan by Revision (MRP) – this is a license" | 3 November 2022 (forum) |
| F15 | CPQ writes MOM | Yes, via Snap rules\[15\] | https://cpqhelp.zendesk.com/hc/en-us/articles/25665037880717-About-Epicor-Kinetic-CPQ | "CPQ's Snap logic can create the entire method of manufacture" | 28 May 2026 |

Paraphrased facts from the same pages (one quote per page): the bundles page (F9) lists "Planning by Revision (PBR)" in the Advanced Manufacturing bundle.\[7\] The same page gives Select daily backups retained 30 days, a 30-day upgrade testing window, Production/Pilot/Education environments and a 99.98% historic SLA, and Enterprise deferral of annual upgrades for up to 18 months.\[5\]\[7\] The DMT page (F8) says DMT imports Excel and .CSV and offers more than 60 pre-built import templates and an error log.\[20\] In the December 2026 forum thread (F3), a user reported Live on 2026.100.14 and Pilot on 2026.105.0.\[6\]

## 4. Findings

### 4.1 Loading and correcting data in bulk (Priority 1)

**What each tool touches**
- **DMT** is Epicor's bulk add/update/delete tool. It reads Excel and CSV, runs through business logic and so enforces required fields (F8),\[8\] ships with more than 60 import templates, and logs errors.\[20\] It runs on a Windows PC. Forum results (not opened) say it ships inside the Power Tools client and works against the public cloud.\[33\] Confirm the DMT module appears in the customer's licence before planning a migration.
- **Excel paste (Paste Insert/Paste Update in grids)**, **updatable BAQs**, **REST v2** and **Epicor Functions** are covered by existing modules and left out here. Their cloud-relevant difference: all of them also go through business objects, but only DMT gives a template-driven, logged, restartable batch with no code.
- **Load order.** No Epicor primary source opened. The order that follows from the data's own dependencies is: company and site setup → GL and code tables (UOM, part classes, product groups, warehouses/bins, resource groups/resources, operations) → customers and suppliers → parts → part revisions → bills of operation and materials (method) → price lists and their part/customer links. Child records fail when their parent is missing, and DMT's error log shows which ones did. Treat this as reasoned practice, not a sourced Epicor sequence.
- **Pilot first.** Every public-cloud package includes a Pilot environment (bundles page, paraphrased under F9).\[5\]\[7\] Load to Pilot and reconcile row counts and a sample by BAQ before touching Live.
- **Undoing a bad load.** Not found in Epicor sources. In practice you reverse it with a DMT "Delete" or a corrective "Update" built from a BAQ export taken before the load. Public cloud gives no direct SQL access (forum, unopened),\[34\] so a database restore needs an EpicCare case. Select keeps daily backups for 30 days (bundles page),\[5\]\[7\] but whether a single-table restore is offered is not found.
- **Public-cloud limits.** Not found as published numbers (throughput, row caps, timeouts). The customer must ask Epicor Cloud Ops or test in Pilot.

### 4.2 Job traveler and forms (Priority 2)

- **How a form is built.** Report Data Definition (RDD: tables, relationships, exclusions) → Report Style (links RDD to an SSRS RDL and a path) → SSRS renders. Forum practice: copy the RDD, copy the report style, download the RDL, edit it in Report Builder, upload it under CustomReports. Changes to system styles or RDLs are overwritten on upgrade.\[21\]\[35\]\[36\] These details come from forum threads seen in search results (not opened; listed in §9).
- **Known cloud defects.** Forum results (unopened) describe 2024.2 and 2025.2.3 cloud bugs where an uploaded custom RDL was ignored. The workaround was copying the style to a new folder name.\[22\]\[23\] Re-print one copied style after each monthly update.
- **Printing drawings and burn files with the traveler.** Not found in Epicor sources. SSRS cannot embed arbitrary PDFs or DXFs. Options are an image field for raster images, or a separate print of the attachment. With ECM/SharePoint storage, printing an attachment is a browser action, and local printing in 2026.1+ needs the Edge Client (F10).
- **Barcodes/QR.** Not found in an opened source. Kinetic's SSRS forms render barcodes with fonts or SSRS images. Confirm in the customer's RDL.
- **Automatic printing and routing.** APR (SSRS Breaking/Routing) attaches rules to a report style.\[25\]\[37\] In 2026 those rules cannot be edited in the browser (F11). One user found that even Power Tools opened the Kinetic UI, and editing worked only after setting the menu item back to "user choice" so the classic screen opened (same thread, 26 May 2026).\[10\] Forum results (unopened) say routing fields must exist in the RDD, and that a routing workflow is locked to its RDD, so build a custom RDD before adding APR.\[37\]\[38\]
- **What survives an update.** Copied styles, custom RDDs and RDLs under CustomReports survive by design. System styles do not. APR rules survive but must be re-tested, because a monthly update can break the classic Power Tools path.

### 4.3 Quoting and job costing (Priority 3)

- **Quote → job.** Quote lines with a method are converted with Order Job Wizard or Job Entry's Get Details from the quote. Epicor's Job Costing Technical Reference Guide is on EpicWeb (customer login), so primary detail is not available publicly.
- **Where rates live.** Estimated labor and burden are valued at resource/resource-group rates.\[39\] Actual labor uses the employee's rate (F13): "Employee labor rates do come from the employee record," as another poster put it in the same thread.\[12\] Actual burden uses the resource group's costing burden rate (forum, unopened).\[29\] Material burden comes from the part record (forum, unopened).\[40\]
- **When cost is final.** Job closing and the month-end WIP/COS capture process. Not detailed from an opened source.
- **Costing methods.** Standard, average, FIFO, last and lot are part-level options in Kinetic. How each changes job cost was not researched to source depth (see Not covered).
- **Standard reports.** Production Detail report and Job Cost/Job Adjustment trackers (forum, unopened).\[12\] Confirm the names in the customer's menu.
- **Why the numbers are wrong (forum evidence):**
  - Employee rates differ from resource-group rates (F13).\[12\]
  - Crew size is applied to estimated labor but not to estimated burden, while Burden = Labor applies to actuals only (forum, unopened).\[41\]
  - Resource-group rate changes reach only new jobs (forum, unopened).\[31\]
  - Labor goes to the wrong operation, or material is issued to the wrong assembly.

### 4.4 Monthly update test list for a cloud customer (Priority 4)

**What Epicor publishes and when**
- Release notes for each monthly release on EpicWeb (login).
- The Cloud Ops schedule on EpicWeb and status.epicor.com. Forum users read the postponement there (F5).\[3\]
- Monthly releases can be self-applied in CMP within about two months, after which Epicor applies them (F2).\[2\]\[32\]
- Shoemaker also wrote that breaking changes found during a feature build are pushed to the next annual (LTS) release (same thread, May 2026).\[32\] That is a statement of intent, not a guarantee.

**Schedule**
- Pilot first, then Production, inside the two-month window (F2).
- Watch for version skew: one tenant had Live on 2026.100.14 and Pilot on 2026.105.0 in December 2026 (F3 thread).\[6\]

**Test list, in order of observed breakage**
1. Application Studio layers and events on high-use screens (Job Entry, Quote Entry, Time Entry, Engineering Workbench).
2. BPMs and Functions that call business objects. A forum report shows a Kinetic update broke LaborHed/LaborDtl creation from BPM code (search result, not opened).\[42\]\[43\]
3. Copied report styles: traveler, quote form, packing slip, invoice. Print one of each, and re-check APR emails.
4. Integrations using REST v2/API keys (nesting, CAD/PDM, EDI). Replay a recorded call set against Pilot.
5. Dashboards and BAQs used by managers. Spot-check row counts.
6. Attachments: open one ECM/SharePoint file and one Edge-dependent file.
7. MRP and scheduling. One forum poster reported MRP "fully broken for 2 months, in production" (search result, December 2026, not opened),\[44\] so run a net-change MRP in Pilot.

**Automation, deferral and reporting**
- Automate REST call replays and BAQ row-count comparisons with scripts. Epicor offers no public automated UI test harness (not found).
- Standard monthly releases can't be skipped (secondary, F6 page), so you can only defer within the window.\[2\]
- Report problems through an EpicCare case. A forum user has proposed an Epicor Idea (KIN-I-8169) to label each environment's track in CMP (F3 thread).\[6\]

### 4.5 Attachments in the public cloud (Priority 5)

- **Storage types.**
  - ECM and SharePoint: Kinetic stores a link, the file lives in their storage, and they open natively in the browser (F10 thread, Wonsil).\[11\]
  - Google Drive, Dropbox and "Link" types appear in forum results only (unopened).\[27\]\[45\]
  - Server-side File System storage is reported unsupported in the cloud (forum, unopened).\[28\]
  - Client-side file and network-folder access needs the Edge Client from 2026.1 (F10).\[11\]
- **Right revision to the job.** Not found. Options are attaching to the part revision (test whether Get Details copies it, see C11) or using the `DrawNum` field plus a document naming rule. The module released on 26 December covers these tables.
- **SharePoint sign-in.** Forum results reference Epicor KB0117150 for SharePoint attachment-type setup (unopened, customer KB).\[28\] Not detailed here.
- **What Epicor said in 2026.** The only 2026 Epicor-sourced item found is the Edge Client requirement from 2026.1, relayed on the forum. No 2026 Epicor public page on attachments was found.

### 4.6 Engineering data that rested on forum posts (Priority 6)

| Question | Status | Settle it by |
|---|---|---|
| Is planning by revision separately licensed? | **Settled (primary).** Epicor's bundles page lists "Planning by Revision (PBR)" in the Advanced Manufacturing bundle.\[7\] Epicor staff, relayed on the forum, say inventory by revision is included and planning by revision is licensed (F14).\[17\] | Check the licence file for the PBR module. |
| Pull as Assembly vs Plan as Assembly | **Forum consensus; data dictionary contested.** Pull: subassembly built inside the parent job. Plan: separate make-direct job with a demand link. Neither: consumed from stock. The boxes are mutually exclusive (F12 thread).\[13\] Field help reportedly says Plan "can be true only if PullAsAsm = true", which users say is wrong (forum, unopened).\[46\] | In pilot, set each state on one material, run Get Details and MRP, and inspect JobAsmbl and JobMtl. |
| `DrawNum` length | **Contested.** A Kinetic-era forum post ("Advice? New Label for DrawNum", thread 107511) asks Epicor to raise it "from 20 to 100 characters". An older Yahoo-archive thread ("Customization question", 31454) reports it won't accept more than 25 characters. We saw both only in search results. The 25-character report predates Kinetic, so 20 is more likely current. | Data Dictionary Viewer → PartRev.DrawNum (format x(N)), or Field Help on Part → Revisions. |
| Which revision a job gets when two approved revisions share an effective date | **Not found.** | In pilot, create two approved revisions with the same effective date and run Get Details and MRP for each. Record the chosen revision. |
| REST/BO calls to post labor and material from nesting | **Leads only (forum, unopened).** Erp.BO.LaborSvc (GetNewLaborHed1 / GetNewLaborDtl / Default* / Update; StartActivity/EndActivity for MES-style) and Erp.BO.IssueReturnSvc (GetNewJobAsmblMultiple / OnChangingToJobSeq / PrePerformMaterialMovement / PerformMaterialMovement).\[43\]\[47\]\[48\] | Trace the screens with browser dev tools in pilot and check signatures in the REST help at /api/help/v2. Updates have broken these call sequences before.\[42\]\[49\] |

### 4.7 Product configurator and Epicor CPQ (Standard)
Epicor CPQ embeds inside Kinetic quote and order screens with no second login. It can import BAQs as lookup tables and create a full method of manufacture with its Snap language (F15).\[15\] The native Kinetic configurator, which uses C# rules, suits rule-based CTO. CPQ pays where 3D/visual selling, CAD output or web self-service is needed.\[16\]\[50\] Moving rules between environments, CPQ pricing and testing practice: not covered.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Epicor Kinetic (public cloud) | ERP | 2026.105 seen on Pilot;\[6\] Live on 2026.100.x for some tenants\[6\] | December 2026 (forum) | Browser; no install | Proprietary subscription | F3 |
| Kinetic 2026.100 | Baseline/annual release | 2026.100 | 5 May 2026 | — | Proprietary | F1 |
| Next baseline | Annual LTS | 2027.100 | Due March 2027 (secondary; not confirmed by an opened Epicor page)\[44\] | — | Proprietary | F6 |
| Data Management Tool (DMT) | Bulk add/update/delete | Tracks Kinetic version (not found) | — | Power Tools client (forum, unopened)\[33\] | Proprietary; licence module | F8 |
| Epicor Cloud Management Portal | Self-apply updates, restart sites | Not found | — | From the Kinetic menu (forum)\[51\] | Included with public cloud | F2 |
| Edge Agent/Client | Local printing and file access from the browser | Not found | Required from 2026.1 | Installer from Epicor | Proprietary | F10 |
| Power Tools client | DMT, APR design, classic tools | Not found | — | Installer from Epicor | Proprietary | F11 |
| Epicor CPQ | Visual configurator | Not found | — | SaaS | Proprietary | F15 |

## 6. Changing in the next 12 months

- **March 2027: annual baseline 2027.100** (secondary; Shoemaker referred to 2027.100 as the LTS on the forum).\[32\] Maintenance-track tenants move then.\[2\] Plan a full regression.
- **Monthly releases continue** with about a two-month self-apply window (F2). Epicor has already postponed one production rollout (F5).\[3\]\[32\]
- **Bundles page wording** still says biannual upgrades and 90-day deferral (F9 page).\[7\] Expect Epicor to revise it. Don't build contracts or plans on it.
- **On-premises:** 2028.1 is the last feature release (F7).\[9\] Its Active Support end of 31 December 2029 is secondary and falls outside 12 months.\[52\]\[53\] Nothing found reaches end of support within 12 months, but check EpicWeb's Support Lifecycle Policy for the 2026.100 Maintenance track.

## 7. Common mistakes, including AI assistants'

- Saying "Kinetic has updated monthly since May 2026." Features started in August (2026.103), 104 was the first required release, and not every tenant is on the Continuous track (C1, F3, F4).\[3\]\[4\]
- Telling users to edit APR rules in the browser Report Style screen. In 2026 that section is greyed out there (F11).\[10\]
- Saying the resource group sets actual labor cost. The employee rate does (F13).\[12\]
- Treating Pull and Plan as Assembly as combinable, or quoting the field-help line literally (F12).\[13\]
- Stating `DrawNum` is 20, or 25, characters as fact. It is contested; check the Data Dictionary.
- Saying planning by revision is in core. PBR is in the Advanced Manufacturing bundle (F9 page, F14).\[7\]\[54\]
- Quoting Epicor's bundles page "Bi-annual upgrades" as the current cadence.\[7\]
- Inventing cloud SQL access. Public-cloud customers get the Signature read-only copy (F9), not the live database.\[7\]\[34\]\[55\]
- Assuming Edge Agent is needed for every attachment. It isn't for ECM/SharePoint (F10).\[11\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| epicor.com (blog, bundles, DMT, Innovation pages) | © Epicor Software Corporation, all rights reserved | Brief quotes only | Yes | No code offered | "Epicor Software Corporation, [page title], URL, date read" |
| cpqhelp.zendesk.com (Epicor CPQ help) | © Epicor Software Corporation | Brief quotes only | Yes | No | Same as above |
| epiusers.help (forum) | Licence not stated on the pages read; posts belong to their authors | Brief quotes with author and date | Yes | Only with the author's permission; code snippets carry no stated licence | "Author, Epicor User Help Forum, thread title, date, URL" |
| onekloudx.com.au (partner blog, secondary) | © OneKloudX, all rights reserved | Brief quote | Yes | No | "OneKloudX, B. Walt, 28 August 2026, URL" |

## 9. Not found, contested, not covered

**Not found**
- Epicor primary documentation on: DMT licensing today; public-cloud load limits; undo/restore of a single load; drawing/burn-file printing; barcode guidance; APR licence terms; the revision chosen on an effective-date tie; revision attachments copying to jobs; 2026 Epicor statements on attachments; Edge Agent version; costing-method effects; the official 2027.100 date; and an Epicor public statement about pausing the Continuous track (only forum and status-page evidence).

**Contested**
- `DrawNum` length: 20 vs 25 (both forum, unopened; the 25-character report predates Kinetic, so 20 is more likely current).
- PlanAsAsm field help vs observed behaviour.
- Whether the job estimate is frozen.

**Pages seen only in search results (not opened, so not cited as fact)**
- Forum: "DMT License PSA" (103999), "Can you DMT to the Cloud?" (103947), "Modify SSRS report - Kinetic cloud" (123126), "SSRS 2025.2.3 Public Cloud" (130574), "Refresh fields in APR" (116720), "Attaching documents" (101732), "Job Costing Labor and OH Rate Change" (86407), "Job Costing - Estimated Burden and Crew size" (67207), "Advice? New Label for DrawNum" (107511), "Customization question" (31454), "MRP cannot copy BOM" (83251), "Silly Question, when is 2027.100 available" page 1.
- Third-party pages giving the 31 December 2029 Active Support date (Enterprise Times, 9 January 2026, reports it as Epicor's January 2026 schedule).
- The Kinetic in the Public Cloud Buyer Guide FAQ PDF on read-only database and data export. That PDF says Epicor offers a fee-based one-time download of company data (unopened).\[55\]

**Not covered (Standard questions)**
- 8: dashboards, Data Discovery, Epicor Grow/Prism vs Power BI.
- 9: data replica pricing and contract exit terms. Only the Signature read-only copy (F9) was confirmed.
- 10: shop-floor labor entry, Advanced MES and mobile apps.
- 7: configurator rule migration between environments.

**Studies**
- None relevant. No measured effect sizes apply to these questions.

## Sources

1. [Epicor ERP Review 2026: Kinetic and Prophet 21, Independently Scored](https://erpscorecard.com/articles/epicor-erp-review-2026)
2. [The End of the Big ERP Upgrade-Epicor Kinetic Release 2026.103](https://onekloudx.com.au/epicor-kinetic-monthly-releases/)
3. [So is 104 Production Postponed This Weekend? - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/so-is-104-production-postponed-this-weekend/138335)
4. [CI/CD Releases 2026.103 & 2026.104 via CMP](https://www.epiusers.help/t/ci-cd-releases-2026-103-2026-104-via-cmp/137560)
5. [Epicor Kinetic (Epicor ERP) Review 2026: Pricing & Features](https://www.erp-information.com/epicor-erp-review)
6. [Kinetic's Transition to Monthly CI/CD Releases - what is your opinion](https://www.epiusers.help/t/kinetics-transition-to-monthly-ci-cd-releases-what-is-your-opinion/134486?page=19)
7. [Getting Started With Epicor Kinetic](https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/ptw-kinetic-bundles/)
8. [Data Management Tool (DMT) Software](https://www.epicor.com/en-au/business-need/data-management-and-connectivity/dmt/)
9. [Innovation Moves to the Cloud](https://www.epicor.com/en-us/sp/innovation-moves-to-the-cloud/)
10. [SSRS Breaking and Routing](https://www.epiusers.help/t/ssrs-breaking-and-routing/134122)
11. [Attachments in Kinetic - Temporary Files?](https://www.epiusers.help/t/attachments-in-kinetic-temporary-files/129462)
12. [Labor Posting - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/labor-posting/46575)
13. [Plan as Assembly’ and ‘Pull as Assembly’](https://www.epiusers.help/t/plan-as-assembly-and-pull-as-assembly/123320)
14. [CPQ Software for Manufacturing: 10 Tools Scored (2026)](https://factoryinvestigator.com/cpq-software-for-manufacturing/)
15. [About Epicor Kinetic & CPQ](https://cpqhelp.zendesk.com/hc/en-us/articles/25665037880717-About-Epicor-Kinetic-CPQ)
16. [Engineer to Order in Epicor Kinetic: ETO, CTO and MTO](https://www.tcpamericas.com/en/blog/eto-cto-mto-epicor-kinetic)
17. [Inventory by Revision - Licensed or Not?](https://www.epiusers.help/t/inventory-by-revision-licensed-or-not/96063)
18. [Kinetic 2026.100 ERP Release: Planning, Financials, UX Updates](https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/)
19. [Kinetic's Transition to Monthly CI/CD Releases - what is your opinion - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/kinetics-transition-to-monthly-ci-cd-releases-what-is-your-opinion/134486)
20. [Data Migration Tools](https://www.epicor.com/en-us/industry-productivity-solutions/modules/data-management-connectivity/dmt/)
21. [Importing a Field to SSRS Report - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/importing-a-field-to-ssrs-report/110334)
22. [SSRS 2025.2.3 Public Cloud - Epicor reporting not seeing uploaded RDL - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/ssrs-2025-2-3-public-cloud-epicor-reporting-not-seeing-uploaded-rdl/130574)
23. [Has anyone been able to edit SSRS reports in 2024.2? - Page 2 - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/has-anyone-been-able-to-edit-ssrs-reports-in-2024-2/123546?page=2)
24. [Invoices and customer statements auto processing(emailing out) - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/invoices-and-customer-statements-auto-processing-emailing-out/119344)
25. [Advance Print management- How to Use? - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/advance-print-management-how-to-use/40204)
26. [Epicor Kinetic, Explained: What It Is, What It Costs, Who It Fits (2026)](https://erpscorecard.com/articles/epicor-kinetic-explained)
27. [Document Setup - Sales Order Attachments - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/document-setup-sales-order-attachments/120678)
28. [Sharepoint Migration - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/sharepoint-migration/131408)
29. [link to a document-sharing site removed]
30. [link to a document-sharing site removed]
31. [Job Costing Labor and OH Rate Change - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/job-costing-labor-and-oh-rate-change/86407)
32. [Kinetic's Transition to Monthly CI/CD Releases - what is your opinion](https://www.epiusers.help/t/kinetics-transition-to-monthly-ci-cd-releases-what-is-your-opinion/134486?page=3)
33. [Can you DMT to the Cloud? - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/can-you-dmt-to-the-cloud/103947)
34. [Epicor Kinetic Enterprise Edition - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/epicor-kinetic-enterprise-edition/127365)
35. [Adding a custom SSRS subreport in the cloud - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/adding-a-custom-ssrs-subreport-in-the-cloud/103499)
36. [SSRS Subreport how to - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/ssrs-subreport-how-to/120063)
37. [SSRS Breaking/Routing - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/ssrs-breaking-routing/38452)
38. [Refresh fields in Advanced Print Routing (APR)\\ Breaking and Routing - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/refresh-fields-in-advanced-print-routing-apr-breaking-and-routing/116720)
39. [Job Costing - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/job-costing/117304)
40. [How is Material Burden Cost applied to Job Material? - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/how-is-material-burden-cost-applied-to-job-material/123241)
41. [Job Costing - Estimated Burden and Crew size - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/job-costing-estimated-burden-and-crew-size/67207)
42. [Kinetic update broke LaborHed/LaborDtl creation from code, has the required structure changed? - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/kinetic-update-broke-laborhed-labordtl-creation-from-code-has-the-required-structure-changed/136642)
43. [Kinetic update broke LaborHed/LaborDtl creation from code, has the required structure changed? - Page 2 - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/kinetic-update-broke-laborhed-labordtl-creation-from-code-has-the-required-structure-changed/136642?page=2)
44. [Silly Question, when is 2027.100 available - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/silly-question-when-is-2027-100-available/139216?page=2)
45. [Attaching documents - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/attaching-documents/101732)
46. [MRP cannot copy BOM - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/mrp-cannot-copy-bom/83251)
47. [REST API Start and Stop Production Activity - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/rest-api-start-and-stop-production-activity/94885)
48. [Visual Studio & Material Issue & REST - Page 2 - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/visual-studio-material-issue-rest/112285?page=2)
49. [REST LaborSvc/Update "An attribute set must be specified." - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/rest-laborsvc-update-an-attribute-set-must-be-specified/102309)
50. [Best CPQ Software for Manufacturers in 2026](https://www.aktivsoftware.com/best-cpq-software-for-manufacturers-in-2026/)
51. [Cloud Portal Released For Pilot / Additional - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/cloud-portal-released-for-pilot-additional/124664)
52. [Epicor to sunset on-premises products -](https://www.enterprisetimes.co.uk/2026/01/09/epicor-to-sunset-on-premises-products/)
53. [Epicor Kinetic Pricing 2026: Per-User Costs & Licensing](https://blog.hyperbots.com/epicor-kinetic-pricing-2026-per-user-costs-licensing)
54. [Epicor Kinetic Pricing: What Drives 3-Year Cost](https://www.tcpamericas.com/en/blog/epicor-kinetic-pricing)
55. [Kinetic in the Public Cloud Buyer Guide FAQ](<https://f.hubspotusercontent10.net/hubfs/4775061/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf>)
