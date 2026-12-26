# RESEARCH RUN R45: Epicor Kinetic beyond code: loading data, reports, travelers, attachments, configurator and monthly updates

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs a new module on Epicor Kinetic's data and reports for a make-to-order and engineer-to-order manufacturer in Epicor's public cloud. The skills already hold BPMs, BAQs, Epicor Functions, REST v1 and v2, API keys, C# in Kinetic, and, from an earlier run, the engineering data model: Part, PartRev, PartMtl, PartOpr, ECOMtl, revisions, effective dates, alternate methods, phantoms, Get Details, and the attachment tables. Leave those out unless something changed in 2026. Kinetic's own help opens only to customers, so say plainly what a customer must look up or test in their own system.

## Rules

1. Primary sources first: Epicor's public pages, release announcements, published user guides, the Epicor Learning and EpicCare pages that open without a sign-in, and Epicor's partner and marketplace listings. The Epicor User Help Forum (epiusers.help) is the best secondary source: label each such answer "forum" with its date, and prefer answers that show a screen or several people agreeing. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R45 · FORM: research-result v1
Save as: R45-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about Kinetic, such as menus, fields and methods that don't exist, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Since May 2026 Kinetic's cloud updates monthly, and the last on-premises release is 2028.1.
- DMT loads and updates data through the same business logic as the screens, runs on a PC, reads spreadsheets and CSV files, needs its own license, and works against the public cloud.
- Kinetic's printed forms are SSRS reports driven by Report Data Definitions, and a cloud customer edits a copied report style, never the system one.
- Advanced Print Routing sends documents to printers and email by rule, and is licensed separately.
- The classic screens are gone or going, and customizations must be rebuilt in Application Studio.
- In the public cloud an attachment is best kept in SharePoint or Epicor's own document management, since a link to a file share doesn't open from the cloud's side.
- Job costing compares estimated with actual by labor, burden, material and subcontract. The estimate is frozen on the job, and rates come from the resource group.
- The product configurator writes methods and prices from answers, and its C# or its rules must be tested again at each update.

## Questions

### Priority

1. Loading and correcting data in bulk: DMT, Excel paste, updatable BAQs, REST and Functions compared. What each can touch, the order to load parts, revisions, methods, customers and price lists, trying it in a pilot company, undoing a bad load, limits in the public cloud, and licensing.
2. The job traveler and other forms: how a form is built (Report Data Definition, style, SSRS), copying and changing one in the cloud, printing drawings and burn files with it, barcodes and QR codes, automatic printing and routing, and what survives an update.
3. Quoting and job costing: how a quote becomes a job, where labor and burden rates live, how estimated and actual costs are gathered and when a job's cost is final, the costing methods and what changes with each, the standard reports for quoted against actual, and the common reasons the numbers are wrong.
4. A monthly update test list for a cloud customer: what Epicor publishes before each update and when, the pilot and production schedule, what breaks most often (customizations, BPMs, reports, integrations, dashboards), what can be tested automatically, and how to put off or report a problem.
5. Attachments and documents in the public cloud today: each storage type and its limits, linking a drawing so the right revision reaches the job, SharePoint sign-in, and what Epicor said in 2026.

### Standard

6. The product configurator and Epicor CPQ for engineer-to-order work: when each pays, what they write, testing them, and moving rules between environments.
7. Dashboards and reports for managers: Kinetic dashboards, Data Discovery, Epicor Grow and any newer AI features against Power BI on a BAQ or a data service, with licenses, data age and who may see costs.
8. Keeping a company's own copy of its Kinetic cloud data: what Epicor offers (read-only replica, data lake, backups on request), its price and limits, and what a contract says about getting the data back.
9. Shop floor data: labor entry, Kinetic's MES and the newer mobile apps, and what makes actual hours trustworthy.
