# Verification: R72 stock remnants and material planning (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited, but for links to document-sharing sites, which are now plain notes.

Checked 2026-12-28 for the module `stock-and-material-planning`. The table has 24 rows: 14 verified, 3
corrected, 1 left as our own search found it, and 6 not verified, so not used as fact. "Our run" is Python 3 on Linux; nothing was run on Windows.

| Claim | Result | Source opened (2026-12-28) |
|---|---|---|
| 95% record accuracy before planning by MRP | verified, as a review of case studies says it. It isn't a measured threshold | Rossetti, Collins and Kurgund, 2001 |
| Tolerances of 0.5%, 1% and 5% by class | verified, as that review cites APICS; APICS itself wasn't opened | same |
| A record is right if the count is inside its tolerance | verified | same |
| Sheppard and Brown: value and quantity on hand predict errors, transaction count doesn't | verified through the review, which adds that the plant's own controls may explain the last part | same |
| The same study found weigh-counting predicts errors | not confirmed: the review lists it as tested, not as found, and the paper's page refused us. Not used | same |
| No measured shares of error causes in manufacturing | not contradicted: none turned up. The module says so | our search |
| Automatic deduction suits low-value, low-variance, untraced material | verified | Microsoft Learn, flushing principles |
| Clashing settings deduct twice or not at all | verified | Microsoft Learn |
| A yearly full count: contested | corrected: for US tax the rule is a physical inventory "at reasonable intervals", and the accountant decides | IRS Publication 538 |
| LIFO and FIFO when prices rise; Form 970; Form 3115 | verified; only Form 3115 is used | IRS Publication 538 |
| Remnant break-even: 57% for 1/2 in, never for 1/8 in | corrected: it charges finding the piece even when it's never used. Charged only on reuse, 1/2 in needs 49%; 1/8 in still never pays. At one price the cut-off is one weight (120 lb at even odds) | our run |
| Demand ratios of 1.32 and 0.49 mark lumpy demand | verified | Solis and others, 2012 |
| Worked demand example: 3.00, 0.598, reorder point 14.18, forecast 2.058 | verified. "About 7 months of average use" is right for 15 sheets | our run |
| The forecast's correction factor, 1 − α ÷ 2 | verified | fable's manual |
| Slow item: 0.910 and 0.986 | verified; not used | our run |
| The stock-check script | corrected. As written it crashes on a file Excel saved as CSV UTF-8 (`KeyError: 'part'`), on `1,204`, `n/a` or a US-style date, and it leaves the file open. Rewritten: it closes the file, reports each bad cell with its line, names missing columns and exits 1 on a problem | our run, 9 rows of made-up data in 4 files |
| AISC doesn't require traceability, only identification | not opened here: aisc.org refused the fetch. `shop-quality` already carries it, read by hand on 2026-12-26 (fact `qual-trace`), so this module points there. The edition isn't stated on that page as recorded | none |
| A certified job can require heat numbers on stock material | verified with a public contract rule | Iowa DOT 2408, revised 2026-10-20 |
| GS1 endorses its Data Matrix and QR for part marks; release 26.0, January 2026 | verified. The document is copyrighted: one short quote is used and no table | GS1 General Specifications |
| Steel mill prices up 38.9% in a year | not verified: bls.gov refused the fetch. Not used | none |
| 65% of records wrong in stores | not verified at a page we could open. The module says only that most published figures are from retail | none |
| Oliver Wight's 99.5% | not verified; not used | none |
| "The normal formula always runs short on uneven items" is wrong | verified in the example: it overbuys, and a bigger order still beats it | our run |
| Epicor, Odoo, ERPNext, SigmaNEST, ProNest and PowerFab claims, and the 90-day plan | mostly forum or snippet; not checked and not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R72 · FORM: research-result v1
Save as: R72-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R72: Knowing what material is on the floor (stock, plate remnants, planning what to buy)

## TL;DR

- Material planning in an ERP can be trusted once roughly 95% of item records match a count within a tolerance set per ABC class (A 0.5%, B 1%, C 5% per APICS as cited in a university review). Overall dollar accuracy is not the test. Oliver Wight's white paper "Laying the Foundation – Six Steps to 95% Inventory Record Accuracy" (updated 22 Dec 2025) says "The world-class standard for inventory record accuracy today stands at 99.5 percent – as a minimum." It calls 99.5% world-class, not Class A.
- Five of the seven "What we believe" items need correcting or narrowing. No measured shares of error causes exist for manufacturing. A remnant cut-off should be set by weight times price and the odds of reuse, not by size alone. Under AISC the default is material identification; heat-number traceability applies only when the contract asks for it. Whether reorder-point formulas over- or under-stock lumpy items depends on the data.
- Practical path: give every part an ABC code, enforce reason codes on count variances, issue material at the time of use (manual or pick-based flushing) on one-off jobs, tag every kept remnant with grade, thickness and heat, plan lumpy plate against firm orders instead of reorder points, and run a small script over the exported stock file each day. US steel mill product prices rose 38.9% in the 12 months to November 2026 (BLS, preliminary), so this is worth doing now.

## 1. Summary

- Accuracy is counted per record, and a record counts as right only when the count falls inside its class tolerance. A University of Arkansas review cites APICS tolerances of 0.5% (A), 1% (B) and 5% (C), and says records must be "95% accurate and above" for MRP II.\[1\]
- Peer-reviewed work on manufacturing record errors is thin. The one field experiment in a manufacturing stockroom (Sheppard & Brown 1993, at an electronics manufacturer) found that unit value, weigh-counting, quantity on hand, dollar value on hand and the number of places a part is used predicted errors.\[2\]\[3\] The number of transactions did not.\[1\]\[2\]
- The best-known measured figure, 65% of records wrong, comes from retail (DeHoratius & Raman 2008, nearly 370,000 records in 37 stores).\[3\]\[4\] Do not quote it as a manufacturing rate.
- Backflushing (automatic consumption) suits material with low variance, low value and no tracking requirement. Microsoft's own documentation says so. Use manual issue where quantities vary or batch or heat tracking is needed.\[5\]
- Badly set flushing parameters can deduct material twice or not at all. Microsoft Dynamics 365 warns about exactly this.\[5\]
- In Epicor Kinetic, cycle counting needs an ABC code on every part in the warehouse. Tolerances (percent, quantity, value) are copied into the count when it is started, so changing them afterwards has no effect on that count (users' forum, secondary).\[6\]\[7\]
- Nesting programs (SigmaNEST, ProNest) keep their own plate and remnant inventory, and they can trade it with an ERP both ways.\[8\]\[9\] Heat number, location and job reservation can map across, as Tekla PowerFab's SigmaNEST settings show.\[10\]\[11\]
- Whether a remnant is worth keeping depends on weight times price, the chance it gets reused, and handling cost. In the worked example in Finding 2, a 24 × 36 in, ½ in plate remnant pays for itself at a reuse chance of about 57%. The same size in ⅛ in sheet never does.
- AISC treats material identification as the default. Its Steel Solutions Center FAQ 2.1 says that when traceability is required, "the requirement must be clearly specified in the contract documents prior to the ordering of material", and that traceability is "significantly more expensive than the identification requirements" (snippet; the page blocked the fetch). Where a certificate must follow the material, every remnant has to carry the original heat number.\[12\]\[13\]
- For lumpy demand, the Syntetos–Boylan–Croston classification (ADI 1.32, CV² 0.49) tells you which forecasting method fits.\[14\] In a job shop, lumpy plate demand usually arrives as firm orders. Plan it with MRP against those orders, not with a reorder point.
- The US Producer Price Index for steel mill products rose 38.9% from November 2025 to November 2026 (preliminary).\[15\] Fix steel prices on quotes and buy against firm jobs.
- For direct marking on metal, GS1 endorses GS1 DataMatrix, and GS1-128 is used on logistics labels.\[16\] The current GS1 General Specifications is Release 26.0, ratified January 2026.\[16\]
- Epicor will make 2028.1 (tentatively January 2028) its final on-premises Kinetic feature release, with Active Support to 31 December 2029.\[17\]\[18\] Nothing in this module's stack was confirmed to reach end of support within 12 months.
- The tax rules in IRS Publication 538 (revised January 2022) still govern FIFO and LIFO for US firms.\[19\]\[20\] The FIFO and LIFO wording itself is quoted from search snippets, because the page was truncated before that section.
- Every check in Finding 4 is a plain CSV check. It runs the same on Windows 11 and Linux, and on a home or a company PC. What changes between them is whether company data may leave the PC.

## 2. Corrections

| # | What we believed | Verdict | The right fact | Source |
|---|---|---|---|---|
| 1 | Record accuracy above 95% is needed before ERP material planning can be trusted. | Confirmed, but incomplete | The 95% is a share of item records that match the count within a tolerance per ABC class (A 0.5%, B 1%, C 5%). It is not dollar accuracy. A simulation study found that the frequency of errors alone is "less than sufficient" and that the size of errors and their place in the bill of materials matter too (snippet). Oliver Wight's white paper "Laying the Foundation – Six Steps to 95% Inventory Record Accuracy" (published 4 May 2014, updated 22 Dec 2025; page opened by the enricher) says "The world-class standard for inventory record accuracy today stands at 99.5 percent – as a minimum." It calls this world-class, not Class A. The Class A link (Class A Checklist, 6th edition) is still snippet-only. | Rossetti, Collins & Kurgund 2001 review (opened by subagent); Brown, Inman & Calloway 2001 (snippet); Oliver Wight EAME white paper (opened by enricher) |
| 2 | Cycle counting a few items daily finds causes, and a yearly count only corrects numbers. | Mostly confirmed. The yearly count is contested | Epicor makes users enter count discrepancy reason codes for parts out of tolerance, which is the mechanism for finding causes. Odoo's documentation still says companies "should conduct a full inventory count once per year" (snippet). The Oliver Wight ABCD Checklist for MRP Planning and Control, item 5-19c, says "The cycle counting process has replaced the periodic physical inventory." Item 5-19 asks that at least 95% of item records match counts within tolerance (snippet; acspg.com refused the fetch). Whether a yearly count can be dropped is for the auditor to decide. | Epicor cycle count course (secondary copy); Odoo 18 docs (snippet); Oliver Wight ABCD Checklist item 5-19c (snippet) |
| 3 | Most errors come from unrecorded use, wrong units and late scrap reports. | Not supported by any measured shares | No peer-reviewed measured shares of causes were found for manufacturing. The only manufacturing field experiment found that weigh-counting (a units problem), unit value, quantity on hand, dollar value on hand and the number of places a part is used predict errors, and that transaction count does not. In retail, Chuang & Oliva (Journal of Operations Management 39–40:63–78, 2015; SSRN abstract opened by the enricher) found "backroom and shelf shrinkage are found to be predominant drivers of IRI", with recording and shelving errors having "negligible impacts". That came from a simulation; their store data covered five stores of one retail chain. | Sheppard & Brown 1993 abstract (opened by subagent); Chuang & Oliva 2015 (SSRN abstract, opened by enricher) |
| 4 | Backflushing works for steady products and hides errors on one-off jobs. | Confirmed | Microsoft says Start and Finish flushing are "relevant if… the variance in the consumption is low, the materials are low-value materials, there are no tracking requirements". Use Manual where batch or serial quantities "must be accounted for".\[5\] | Microsoft Learn, flushing principles |
| 5 | Remnants under a set size cost more to store and find than they're worth. | Narrowed | A single size cut-off is wrong across thicknesses and grades. The break-even depends on weight × price × chance of reuse against handling cost (worked example, Finding 2). ProNest's auto-crop has a "minimum remnant area" setting, but the shop has to choose the value.\[21\] | Worked by hand; ProNest manual (snippet of a copy) |
| 6 | Reorder-point formulas that assume steady demand order too much of slow items and run out of lumpy ones. | Contested. The direction depends on the data | In the worked example, the normal-distribution reorder point (15 sheets) is higher than the largest two-month demand seen (12). It overstocks rather than running out. The real fault is the method: lumpy items need Croston or SBA forecasting, or, in a job shop, planning against firm orders.\[14\]\[22\] | Worked by hand; Syntetos, Boylan & Croston 2005 classification (via snippets) |
| 7 | A remnant must keep its heat number to be sold with a certificate. | Confirmed for certified sale, but the context needs correcting | When a certificate or traceability is required, the remnant must be re-marked with the original heat number (secondary). AISC requires material identification by default, and traceability only when the contract documents specify it.\[12\]\[23\] | AISC Steel Solutions Center FAQ 2.1 (snippet; fetch blocked); testcert.co (secondary) |

## 3. Facts table

Quotes marked "(opened)" were copied from a page this run, or its subagent, actually opened. Quotes marked "(snippet)" came from a search result whose page refused the fetch or was cut off before that passage. Under Rule 12 these do not count as sourced, so re-open each one before relying on it. Date is the source's own date where known; otherwise it is the date read, 28 Dec 2026.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Accuracy threshold for MRP II | ≥95% of records | https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/7/795/files/2016/08/ierc_2001_a_kurgand.pdf | "accurate inventory records (95% accurate and above) are a prerequisite" (opened)\[1\] | 2001 |
| 2 | Count tolerances by ABC class (APICS, as cited) | A 0.5%, B 1%, C 5% | same as #1 | "class A, B, and C items have tolerance of 0.5%, 1%, and 5%" (opened)\[1\] | 2001 |
| 3 | Rule for an accurate record | Count within tolerance | same as #1 | "If the physical count is within the counting tolerance then the record is considered accurate." (opened)\[1\] | 2001 |
| 4 | Oliver Wight survey of 410 manufacturers using cycle counting | 20% reached ≥98%; over 60% reached 90–97% | same as #1 | "20% of those firms using cycle counting achieved an (inventory record) accuracy of 98%" (opened)\[1\] | 2001 (survey older) |
| 5 | Manufacturing case (Meyer, c. 1990, via review) | 65% → 95% accuracy; duration not given | same as #1 | "inventory accuracy went from 65% to 95%" (opened)\[1\] | 2001 |
| 6 | First field experiment in a manufacturing stockroom | Sheppard & Brown, IJPE 32(1):39–51 | https://www.sciencedirect.com/science/article/abs/pii/0925527393900067 | "assess the causes of inventory record errors in a manufacturing setting" (opened)\[2\]\[3\]\[24\] | Aug 1993 |
| 7 | Predictors found not significant | Quantity per transaction; number of transactions | same as #6 | "neither the quantity per transaction… nor the number of transactions" (opened)\[2\] | Aug 1993 |
| 8 | Retail rate of inaccurate records | 65% of ~370,000 records, 37 stores | https://www.semanticscholar.org/paper/1-Inventory-Record-Inaccuracy-:-An-Empirical-DeHoratius-Raman/d6131649cba76346baeeb6b95ac91d9049ec9f92/figure/0 | "nearly 370,000 inventory records from 37 stores… 65% to be inaccurate" (snippet)\[3\] | 2008 |
| 9 | MRP simulation: error frequency alone is not enough | Error size and BOM level matter | DOI 10.1080/09537280150203979 (page blocked) | "Frequency of error… is found to be less than sufficient" (snippet)\[25\] | 2001 |
| 10 | When backflush (Start) flushing suits | Low variance, low value, no tracking | https://learn.microsoft.com/dynamics365/supply-chain/production-control/flushing-principles | "the materials are low-value materials, there are no tracking requirements" (opened)\[5\] | read 28 Dec 2026 |
| 11 | Risk from conflicting consumption settings | Double deduction or none | https://learn.microsoft.com/dynamics365/supply-chain/production-control/production-parameters-manufacturing-execution | "materials might be deducted from inventory two times or not at all" (opened)\[5\] | read 28 Dec 2026 |
| 12 | Business Central change to the Manual flushing method | Pick + Manual replaces Manual where picks are required (2025 release wave 1) | https://learn.microsoft.com/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-w1 | "A new Pick + Manual flushing method replaces Manual" (opened)\[5\] | 2025 wave 1 |
| 13 | D365 cycle count thresholds | Counts triggered by quantity or percentage | https://learn.microsoft.com/dynamics365/supply-chain/warehousing/cycle-counting | "A cycle counting threshold indicates the quantity or percentage limit of inventory items." (opened)\[5\] | read 28 Dec 2026 |
| 14 | D365 counts outside a worker's deviation limit | Go to pending review | same as #13 | "The counted value isn't within the deviation limits specified" (opened)\[5\] | read 28 Dec 2026 |
| 15 | Epicor needs an ABC code on every part to cycle count | Required | https://calclosets.atlassian.net/wiki/spaces/ES/pages/2227634177/Education+-+Cycle+and+Physical+Count (secondary copy of Epicor course) | "At least one ABC code must be set up" (snippet)\[26\] | not found |
| 16 | Epicor tolerances are frozen at count start | Copied to CCDtl | https://www.epiusers.help/t/cycle-count-variance/129851 (secondary, forum) | "copied to the CCDtl table when the cycle count is initiated" (snippet)\[7\] | 8 Oct 2025 |
| 17 | Odoo cycle counts | Done per location; yearly full count advised | https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management/cycle_counts.html (blocked) | "companies should conduct a full inventory count once per year" (snippet)\[27\] | not found |
| 18 | Odoo 19 reordering rule | Order up to Max when the forecast falls below Min | https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html (blocked) | "Max: The maximum quantity at which the stock is replenished." (snippet)\[28\] | not found |
| 19 | SigmaNEST inventory features | Heat tracking; two-way ERP exchange; consigned sheets | https://www.sigmateksystems.com/en/sigmanest | "Easily identify customer consigned sheets or reserved inventory" (snippet)\[11\] | not found |
| 20 | PowerFab–SigmaNEST heat number mapping | Automatic | https://support.tekla.com/doc/tekla-powerfab/2026/integr_enable_sigmanest | "The heat number of an inventory item automatically maps across to SigmaNest." (snippet; opened page showed navigation only)\[10\] | 2026 |
| 21 | ProNest Plate Inventory | Saves remnants and skeletons; updates automatically | https://www.hypertherm.com/products/software/pronest-optional-modules/ | "Plate inventory will be updated automatically as the plate is consumed" (snippet)\[8\] | not found |
| 22 | AISC: traceability vs identification | Traceability only if the contract specifies it | https://www.aisc.org/aisc/solutions-center/engineering-faqs/21-material-identification-and-traceability/ (blocked) | "Traceability is not a requirement in the AISC Specification." (snippet)\[23\] | not found |
| 23 | Classification cut-offs for lumpy demand | ADI ≥ 1.32 and CV² ≥ 0.49 | http://www.msc-les.org/proceedings/mas/2012/MAS2012_367.pdf | "lumpy demand: ADI > 1.32, CV2 > 0.49" (snippet)\[14\] | 2012 (scheme 2005) |
| 24 | US steel price swing | PPI steel mill products +38.9%, Nov 2025–Nov 2026 (p) | https://www.bls.gov/news.release/ppi.htm | "Steel mill products(2) … 38.9" (snippet, table row)\[15\] | 15 Dec 2026 |
| 25 | Latest month | +1.5% (p) in Nov 2026 | https://www.bls.gov/ppi/ | "Steel mill products +1.5%(p) in Nov 2026" (snippet; opened page showed navigation only)\[29\] | 15 Dec 2026 |
| 26 | GS1 General Specifications current release | 26.0, ratified Jan 2026 | https://ref.gs1.org/standards/genspecs/ | "Release 26.0, Ratified, Jan 26" (opened)\[16\] | Jan 2026 |
| 27 | GS1 on direct part marking | DataMatrix and QR endorsed | same as #26 | "endorsed by GS1 for those applications that require permanent marking" (snippet)\[16\] | Jan 2026 |
| 28 | IRS Pub 538 revision in force | January 2022 | https://www.irs.gov/publications/p538 | "Revised: January 2022" (opened)\[20\] | Jan 2022 |
| 29 | LIFO vs FIFO when prices rise | LIFO: higher COGS, lower closing inventory | https://www.irs.gov/publications/p538 (truncated before this section) | "LIFO will produce a larger cost of goods sold and a lower closing inventory" (snippet)\[19\] | Jan 2022 |
| 30 | Epicor final on-premises Kinetic release | 2028.1 (tentatively Jan 2028); Active Support to 31 Dec 2029 | https://www.constellationr.com/insights/news/epicor-set-final-prem-release-dates-kinetic-prophet-21-and-bistrack (secondary) | "Active Support for release 2028.1 through December 31, 2029" (snippet)\[17\] | 6 Jan 2026 |
| 31 | Kinetic deployment | Cloud-focused, on-premises still possible | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/ | "Cloud-focused solution with flexibility for on-premises and hybrid deployments" (opened)\[30\] | read 28 Dec 2026 |
| 32 | Current Kinetic release | 2026.100 (May 2026), monthly cloud cadence | https://www.erp-information.com/epicor-erp-review (secondary) | "Kinetic 2026.100 (May 2026), the first on a monthly cloud release cadence" (snippet)\[31\] | 28 Sep 2026 |
| 33 | ERPNext major version | v16 (v16.0.0 adds a Stock UOM column to Stock Reconciliation) | https://github.com/frappe/erpnext/releases/tag/v16.0.0 | "Added a read-only Stock UOM column to the items table in Stock Reconciliation" (snippet)\[32\] | not found |

## 4. Findings

### 4.1 Getting the count right

**Causes, with measured shares.** No peer-reviewed study found gives measured percentage shares of error causes in a manufacturing shop. Our module should not state shares. The evidence that does exist:
- Sheppard & Brown (1993) ran a stockroom field experiment at an electronics manufacturer. They found that unit value, weigh-counting, quantity on hand, dollar value on hand, the number of places a part was used, and staff ratings of error likelihood predicted errors.\[3\] Quantity per transaction and number of transactions did not.\[2\] Sample size and error rates are behind a paywall: not found. Replication: none found in manufacturing.
- In retail, DeHoratius & Raman (2008, Management Science 54(4):627–641) found 65% of nearly 370,000 records inaccurate across 37 stores, with item cost, selling quantity and distribution method explaining the variation.\[3\]\[33\] This is retail, not a job shop. Treat it as a warning, not a benchmark.
- Simulation work (Brown, Inman & Calloway 2001) found that the size of errors and where they sit in the bill of materials matter as much as how often they happen.\[34\]
- What this means for plate and bar: weigh-counting and the wrong unit (pounds against sheets) are the plausible high-risk points. That is an inference from Sheppard & Brown's weigh-counting finding, not a measured share.

**Cycle counting: which items, how many, what tolerance.**
- Classify by ABC. Count A items most often. Set tolerances by class: A 0.5%, B 1%, C 5% (APICS, as cited by Rossetti et al. 2001). A record is accurate if its count falls within its tolerance.\[1\]
- Epicor Kinetic: every part in a warehouse needs an ABC code, and count frequency is set per ABC code. Tolerances are percent, quantity and value, and they can be overridden at site, warehouse and part. Parts out of tolerance need a count discrepancy reason code. Forum users report that tolerances are frozen when the count is started (secondary). To spread the first counts, Epicor's "Initialize Last Cycle Count Dates" program staggers the last-count dates (secondary course copy).\[6\]\[7\]\[35\]\[36\]
- Microsoft Dynamics 365: count work can be triggered by thresholds (quantity or percentage), by plans (maximum counts per run, days between counts), or as spot counts. Counts outside a worker's percentage or quantity deviation limit go to "Pending review".\[5\]
- Odoo: counts are done per location, with an inventory frequency in days (snippet). Version 18 added blind counting, hiding the system quantity during a count (secondary).\[37\]\[38\]\[39\]
- How many per day: no primary source gives a daily number. Work it out from the class intervals, e.g. 200 A items counted every 60 days is about 3.3 per working day at 60 working days. A practitioner on the Epicor forum warns that ABC counting "doesn't lead to 100% accuracy for quantity and location" and suggests adding empty-bin audits (secondary, 31 Jul 2026).\[40\]

**Units.** Hold plate stock in pieces, and convert to weight for cost. Weigh-counting is a significant error predictor (Sheppard & Brown).\[2\] ERPNext v16 shows the stock unit on the Stock Reconciliation lines so the counter sees which unit is expected (snippet).\[32\] Keep one stock unit per part, with fixed conversions to pounds and square feet.

**Locations.** D365 and Odoo both count by location.\[5\]\[39\] Count a location, not a part across the plant, and record remnant rack positions as locations.

**Issue at time of use or backflush.** Use backflush (Start or Finish flushing) only for low-variance, low-value material with no tracking (Microsoft). On one-off jobs, and on any plate whose heat must be traced, use manual issue or pick-based issue. Business Central now has "Pick + Manual" for locations where warehouse picks are required. Check that consumption settings do not overlap, or material will be deducted twice or not at all.\[5\]

**Scrap.** No primary source on how scrap reporting timing affects accuracy was found: not found. Recommendation, not a sourced fact: report scrap on the same transaction as the job's material issue.

**What a small shop reached, and how long it took.** Not found for a shop of 20–200 people with a duration. The nearest is Meyer's case (c. 1990, via the 2001 review): 65% to 95% at a manufacturing company, about $3M a year saved, size and months not given. An Oliver Wight survey of 410 manufacturers using cycle counting found 20% at 98% or better and over 60% at 90–97%.\[1\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| ERP cycle-count screens (Kinetic browser, D365, Odoo, ERPNext) | Browser | Browser; the same on both | Usually no ERP at home; test instances only | IT controls accounts and roles |
| Epicor Smart Client (classic screens) | Was Windows-only; last shipped in 2025.2 (secondary)\[31\]\[41\]\[42\] | Not available; use browser forms | n/a | Expect browser forms only from 2026.1\[41\]\[43\] |
| Count devices (scanners or mobile apps) | not found | not found | n/a | IT decides on devices and apps |

### 4.2 Plate, sheet and remnants

**What to keep: worked cost (worked by hand, not executed).** The inputs are assumptions for illustration, not sourced prices.
- Steel weight per square foot per inch of thickness = 0.2836 lb/in³ × 144 in² = 40.84 lb/ft²·in. The density is an assumption, not sourced this run.
- Remnant: 24 × 36 in = 6 ft².
- Case A, ½ in plate: weight = 6 × 40.84 × 0.5 = 122.5 lb. At an assumed $0.60/lb new price, it displaces $73.50 of new plate. At an assumed $0.10/lb scrap price it is worth $12.25 as scrap. Gain if reused = 73.50 − 12.25 = $61.25.
- Case B, ⅛ in sheet: weight = 6 × 40.84 × 0.125 = 30.6 lb. New value $18.38, scrap $3.06. Gain if reused = $15.32.
- Cost to keep, assumed: marking and putting away 0.25 h × $60 = $15, plus a year of rack space $10, plus finding and retrieving it $10. Total $35.
- Break-even reuse chance p* = cost to keep ÷ gain if reused. Case A: 35 ÷ 61.25 = 0.571. Case B: 35 ÷ 15.32 = 2.28. That is above 1, so keeping it never pays.
- Meaning: set the cut-off by thickness and grade (in effect, by value), and lower it for stainless or alloy. Re-run the numbers when the steel price moves. Prices rose 38.9% in a year, which pushes p* down.

**Marking and storing.** Each kept remnant needs grade, thickness, size and heat number. Re-mark it with the original heat before it goes back on the rack (secondary: testcert.co).\[12\] SigmaNEST holds sheet name, location, heat number, mill, prime code and bin per sheet (secondary reseller page).\[44\] Recommendation: give each remnant its own location, and keep remnants apart from full sheets.

**Keeping heat and grade traceable.** AISC requires a written, practised method of material identification. Heat traceability (lot, piece-mark or piece) is required only when the contract specifies it, and each level "adds significant costs" (snippet).\[23\]\[45\] For a certified sale, or EN 10204 3.1 work, the certificate follows the heat number, so a remnant without its heat can be sold only as uncertified material.\[13\] Our steel-grades and mill-certificates module holds the certificate types.

**How nesting programs and ERPs hold remnants and pass them across.**
- SigmaNEST: an integrated stock and remnant database, real-time sheet and heat tracking, and two-way exchange with ERP (snippet, vendor).\[11\]
- ProNest Plate Inventory: saves remnants and skeletons, updates as plates are consumed, and exchanges data with ERP/MRP through Data Sync (snippet, vendor and trade press).\[8\]\[9\]
- Tekla PowerFab with SigmaNEST: the heat number maps automatically, and the PO number, secondary location and job reservation can also be mapped (snippet).\[10\]\[46\]
- Tekla's ProNest cheat sheet warns to save remnants before exporting and "don't go back and do it later" (snippet).\[47\]
- Epicor Kinetic's native remnant handling: not found this run.
- The failure to watch for is two systems of record. Decide which system owns plate quantity and heat, and sync the other from it.

**Theoretical against actual weight.** No source opened this run gives ASTM A6/A480 weight tolerances: not found. Recommendation: cost on theoretical weight, receive on scale weight where the supplier invoices by scale weight, and post any difference to a price-variance account.

**Customer-owned material.** SigmaNEST flags customer-consigned sheets (snippet).\[11\] ERPNext has an "Is Customer Provided Item" flag that cannot be changed once stock has moved (snippet, v16 release notes).\[48\] Customer-owned stock should be held at zero cost in its own location or warehouse so it stays out of valuation. That is a recommendation; no source for Epicor's handling was found.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| SigmaNEST, ProNest desktop | not found (believed Windows-only, not verified) | not found | Commercial licence; no personal free tier found | IT installs; licence server |
| Tekla PowerFab | not found | not found | n/a | IT installs |
| Remnant cut-off calculation | Any spreadsheet; the same on both | The same on both | The same on both | The same on both |

### 4.3 What to buy and when

**MRP settings in plain words, and what goes wrong when each is set badly.** No single primary source covers all of these. The definitions are standard. The vendor sources are named where they exist.
- Min/Max (Odoo reordering rule): when the forecast falls below Min, order up to Max (snippet). Min equal to Max causes many tiny orders. Min set to zero on a stocked item causes run-outs.\[28\]\[49\]\[50\]\[51\]
- Order multiple: rounds the order up to a pack or bundle (Odoo, snippet).\[51\]\[52\] If wrong, it over-buys plate in mill bundles.
- Lead time: if set too short, orders arrive late. If set too long, stock comes in early and cash is tied up.
- Safety stock: if set by habit, it sits as dead stock on slow items and gives false comfort on lumpy ones.
- Lot sizing (lot-for-lot against a fixed quantity): fixed lots on lumpy plate leave remnants and excess stock.
- Flushing or consumption method (D365, Business Central): conflicting settings deduct twice or not at all.\[5\]
- Cycle-count ABC codes (Epicor): a part with no code is not counted and its tolerance is not applied.\[6\]\[7\]

**Safety stock and reorder points for lumpy, slow and long-lead items (worked by hand, not executed).**
- Data, 12 months of sheet demand: 0, 0, 1, 0, 0, 0, 12, 0, 2, 0, 0, 11. Total 26, with 4 months of demand.
- ADI = 12 ÷ 4 = 3.00. Non-zero sizes 1, 12, 2, 11, mean 6.5. Population variance = (30.25 + 30.25 + 20.25 + 20.25) ÷ 4 = 25.25, sd 5.025, CV 0.773, CV² 0.598.
- ADI ≥ 1.32 and CV² ≥ 0.49, so the item is **lumpy** (Syntetos–Boylan–Croston cut-offs).\[14\]
- Normal reorder point: d̄ = 26 ÷ 12 = 2.167 per month. Monthly sd σ = √(213.67 ÷ 12) = 4.220. Lead time L = 2 months, z = 1.65.
  - ROP = d̄·L + z·σ·√L = 4.333 + 1.65 × 4.220 × 1.414 = 4.333 + 9.846 = **14.18, round up to 15 sheets**.
- Empirical check: the eleven two-month windows are 0, 1, 1, 0, 0, 12, 12, 2, 2, 0, 11, so the largest is 12. The normal formula holds about 7 months of average use and overstocks against history. One future order of 20 would still run out. Neither formula sees the order coming.
- SBA forecast (Syntetos–Boylan approximation), α = 0.1: (1 − α/2) × (mean size ÷ ADI) = 0.95 × 6.5 ÷ 3 = **2.058 sheets per month**.\[53\]
- Slow item (Poisson, mean lead-time demand 0.5): P(≤1) = e^−0.5 × (1 + 0.5) = 0.6065 × 1.5 = 0.910, and P(≤2) = 0.910 + 0.6065 × 0.125 = 0.986. So a reorder point of 2 gives at least 95% cycle service. The normal formula gives 0.5 + 1.65 × √0.5 = 1.67, also rounding to 2. Here the two agree.
- Long-lead items: lead time sits under the square root in the normal formula, so doubling lead time raises safety stock by about 41%, not 100%. Check this with the item's real lead-time spread.
- Conclusion: for lumpy plate in a job shop, plan against firm orders and quotes (MRP lot-for-lot with a small buffer). Use reorder points only for cheap, common items.

**Steel price swings and minimum buys.** The PPI for steel mill products rose 38.9% from November 2025 to November 2026 and 1.5% in November alone (BLS, preliminary).\[15\]\[29\] Mill and service-centre minimum buys: not found. Recommendations: put price-validity dates on quotes, add escalation clauses for long jobs, and buy plate when the job is firm.

**Shared material across jobs.** MRP pegs common stock to the demands it covers. When one plate is nested for several jobs, issue it to the jobs by nested area, or carry it as stock and issue it at cut time. Epicor's specific method was not found.

**Planning by a simple list or two bins.** A two-bin system draws from one bin. The empty bin is the reorder signal, and the second bin covers the lead time (secondary sources only; no open textbook was opened).\[54\]\[55\]\[56\] Use it for hardware, consumables and wire, not for plate.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| ERP MRP run | Browser or server; the same on both | The same on both | n/a | IT and ERP admin schedule it |
| Spreadsheet ROP/SBA calculation | Excel or LibreOffice | LibreOffice | Free | Excel licence via the company |
| Python check of the calculation | `py` launcher (not tested) | `python3` (not tested) | Admin rights to install | May be blocked by application control |

### 4.4 Making it stick

**Labels and scanners for a dirty shop.** GS1 endorses GS1 DataMatrix and GS1 QR Code for permanent direct part marking, and lists dot peen and laser as suitable methods (snippet; General Specifications 26.0, January 2026).\[16\]\[57\] GS1-128 is the linear symbol used for logistic and attribute data. Our module should state that 2D codes need imaging scanners.\[58\]\[59\] Printers and tag materials that survive plasma dust, oil and outdoor racks: not found this run.

**Who may move stock.** D365 controls this per work user: cycle count supervisor status and maximum percentage, quantity and value limits.\[5\] Recommendation: let only named stores staff post moves and adjustments, and route every adjustment above tolerance to a supervisor.

**Reports worth reading each day.** These are recommendations, not sourced: negative on-hand; parts out of tolerance with their reason codes; transactions posted late; remnants with no heat number; parts with no ABC code; WIP jobs with material issued but no labour.

**Tying counts to the accounts.** US tax law lets firms value inventory by specific identification, FIFO or LIFO. When prices rise, LIFO gives a higher cost of goods sold and a lower closing inventory, and FIFO the reverse (IRS Pub 538, snippet).\[19\]\[60\] Adopting LIFO requires Form 970 (snippet).\[61\] In plain words:
- FIFO: the oldest cost leaves first.\[19\]
- LIFO: the newest cost leaves first.\[62\]
- Average: every unit carries the running mean.
- With steel up 38.9% in a year, the choice moves reported margin noticeably.
- FASB ASC 330 pages: not opened, not found. Ask the controller before changing method, because a change in accounting method needs IRS approval (Form 3115).\[63\]

**A 90-day plan from wrong to trusted.** This is a recommendation built on the sources above.
- Days 1–15: assign ABC codes to every part. Set tolerances (A 0.5%, B 1%, C 5%). Create reason codes. Freeze new item creation without a unit and location.
- Days 16–45: count A items and all plate and remnants by location. Re-tag every remnant with grade, thickness and heat. Switch one-off jobs to issue at the time of use.
- Days 46–75: daily cycle counts at the class intervals. Review reason codes weekly and fix the top two causes.
- Days 76–90: measure the record accuracy percentage. Turn on MRP for B and C items once at least 95% is held for 4 weeks. Keep plate on firm-order planning.

**Checks an AI tool or a script can run on an exported stock file.** The Python below has not been executed (written and checked by reading only). It runs the same on Windows 11 (`py check_stock.py stock.csv`) and on Linux (`python3 check_stock.py stock.csv`). Column names are assumptions; map them to your export.

```python
import csv, sys, datetime as dt
today = dt.date.today()
issues = []
for r in csv.DictReader(open(sys.argv[1], newline='', encoding='utf-8')):
    part, qty = r['part'], float(r['on_hand'] or 0)
    if qty < 0: issues.append((part, 'negative on-hand'))
    if not r.get('abc_code'): issues.append((part, 'no ABC code'))
    if r.get('uom') == 'SHT' and qty != int(qty): issues.append((part, 'fractional sheets'))
    if r.get('is_remnant') == 'Y' and not r.get('heat'): issues.append((part, 'remnant without heat'))
    last = r.get('last_count')
    if last and (today - dt.date.fromisoformat(last)).days > int(r.get('count_interval_days') or 365):
        issues.append((part, 'count overdue'))
for p, why in issues: print(f'{p}\t{why}')
```

What holds for every AI assistant: each can read a CSV you give it and write or explain a script like this one. None should be trusted to post adjustments into the ERP unattended. Company stock data is company data, so on a company PC follow IT's rules on which AI services are approved. On a home PC, check whether your plan lets the vendor train on your data. Differences between Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run locally (data retention, file-size limits, whether code runs in a sandbox) were not researched this run: not found. A model run on your own PC keeps the file on that PC, which is the safest choice for company data where IT allows it.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Stock-check script | `py` (not tested) | `python3` (not tested) | Install freely | Python may be blocked; ask IT |
| Uploading the stock file to a cloud AI | Same | Same | Your choice | Only to IT-approved tools |
| Local model | not found | not found | Allowed | Subject to IT policy |
| 2D barcode scanners | not found | not found | n/a | IT-managed devices |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Epicor Kinetic | ERP: cycle count, MRP, backflush | 2026.100 (secondary)\[31\] | May 2026 (secondary)\[31\] | Browser | Browser | Commercial; not free | erp-information.com (secondary); epicor.com |
| Microsoft Dynamics 365 SCM / Business Central | ERP: flushing, cycle counting | Continuous updates; BC 2025 wave 1 change cited | 2025 | Browser | Browser | Commercial | learn.microsoft.com |
| Odoo | ERP: cycle counts, reordering rules | 19.0 (docs live); release date not verified | not found | Browser; self-host not checked | Browser; self-host not checked | Community LGPL-3 (not verified this run); Enterprise paid | odoo.com docs (snippet) |
| ERPNext | ERP: stock reconciliation | v16 line (v16.63.0 seen) | not found | Browser | Browser; self-host via Frappe bench (not checked) | GPL-3.0 (not verified this run); free to self-host | github.com/frappe/erpnext (snippet) |
| SigmaNEST | Nesting with remnant inventory | not found | not found | not found | not found | Commercial | sigmateksystems.com (snippet) |
| ProNest (Plate Inventory, Data Sync) | Nesting with remnant inventory | not found | not found | not found | not found | Commercial | hypertherm.com (snippet) |
| Tekla PowerFab | Fabrication MIS linked to nesting | 2026 / 2026i (versions listed) | 2026 | not found | not found | Commercial | support.tekla.com (opened) |
| Python 3 + the script above | Daily stock-file checks | not checked | not checked | `py check_stock.py stock.csv` (not tested) | `python3 check_stock.py stock.csv` (not tested) | PSF licence; free for work | not checked this run |

## 6. Changing in the next 12 months

- Epicor Kinetic: 2025.2 was the last release with the Smart Client. Browser forms replace it from 2026.1, so any classic-screen customisations must be rebuilt (secondary: tcpamericas.com, erp-information.com).\[31\]\[41\]\[42\]\[43\] The final on-premises feature release is 2028.1 (tentatively January 2028), Active Support runs to 31 December 2029, and Sustaining Support starts 1 January 2030 (Constellation Research, 6 January 2026, secondary).\[17\]\[18\] This is outside the 12-month window, but it shapes any on-premises upgrade decision now. Epicor also moved Kinetic cloud to monthly releases from 2026.100 (secondary).\[31\]
- Epicor BisTrack Desktop: final on-premises release 2026.2 (December 2026), with Active Support to 31 December 2028 (secondary).\[64\]\[65\] Listed only because Epicor shops may run it.
- Microsoft Business Central: under the "Manual" flushing feature switch, existing Manual items convert to "Pick + Manual" (2025 release wave 1).\[5\] Check this when upgrading.
- GS1 General Specifications: Release 26.0 is current (January 2026).\[16\] The next release date was not found.
- BLS: the December 2026 PPI is due 14 January 2027 (snippet).\[29\]
- Odoo and ERPNext end-of-support dates: not found. No component in this module was confirmed to reach end of support within 12 months.

## 7. Common mistakes (including AI assistants')

- **Reorder points for lumpy demand:** using d̄·L + z·σ·√L on intermittent data. Check ADI and CV² first. Lumpy items need SBA or Croston, or planning against firm orders (Syntetos–Boylan–Croston).\[14\]\[22\] AI assistants often state that the normal formula "always under-stocks lumpy items". The worked example shows it can just as well overstock.
- **Quoting 65% as a manufacturing error rate:** it is retail (DeHoratius & Raman 2008).\[3\]
- **Measuring accuracy in dollars or with no tolerance:** accuracy is the share of records within their ABC tolerance (Rossetti et al., citing APICS).\[1\]
- **MRP settings:** Min equal to Max, fixed lots on lumpy plate, and lead times that are never reviewed. In Epicor, parts with no ABC code drop out of cycle counts and tolerance checks (forum, secondary).\[7\]
- **Backflushing:** using backflush on heat-traced or variable-consumption material (against Microsoft's guidance), and overlapping consumption stages that deduct twice.\[5\]
- **Remnant value:** valuing a remnant at its full new price with no allowance for handling and reuse chance, or using one size cut-off for every thickness (worked example).
- **Heat numbers:** claiming AISC always needs heat traceability. It needs identification, and traceability only when the contract says so (snippet).\[23\]\[66\]
- **Barcode formats:** treating GS1-128 and GS1 DataMatrix as interchangeable. Direct marks on metal use DataMatrix or QR (GS1), and 2D codes need imaging scanners.\[16\]\[59\] Plain Code 128 is not the same as GS1-128, which carries Application Identifiers. That last point comes from general knowledge and is not sourced this run.
- **LIFO:** assuming a firm can switch freely. LIFO needs Form 970 and a change of method needs IRS approval (Pub 538, snippet).\[61\]\[63\]

## 8. Sources and licenses

Licences marked "not verified" were not checked on the page this run. An Apache-2.0 repository may quote any of these briefly with attribution under fair use. It may not copy code from copyleft sources into Apache-2.0 files.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (D365, Business Central) | Docs CC BY 4.0, code MIT (not verified this run) | Yes, brief | Yes | Samples yes if MIT | "Microsoft Learn, <page title>, URL" |
| IRS Publication 538 | US government work, public domain | Yes | Yes | n/a | "IRS Pub. 538 (Rev. Jan 2022)" |
| BLS PPI / FRED | BLS data public domain; FRED terms not checked | Yes | Yes | n/a | "U.S. BLS, PPI WPU1017" |
| GS1 General Specifications 26.0 | © GS1 AISBL; GS1 IP Policy | Brief | Yes | No | "GS1 General Specifications, Release 26.0" |
| AISC Steel Solutions Center FAQ | © AISC (not verified) | Brief | Yes | n/a | "AISC FAQ 2.1" |
| Sheppard & Brown 1993 (Elsevier) | © Elsevier | Brief abstract quote | Yes | n/a | Full citation and DOI |
| DeHoratius & Raman 2008 (INFORMS) | © INFORMS | Brief | Yes | n/a | Full citation |
| Rossetti, Collins & Kurgund 2001 (U. Arkansas) | Copyright of the authors (not verified) | Brief | Yes | n/a | Full citation |
| Odoo documentation | CC BY-SA 4.0 (not verified) | Brief | Yes, carefully (ShareAlike) | Do not copy into Apache files | "Odoo 19.0 documentation" |
| ERPNext release notes | Code GPL-3.0 (not verified) | Brief | Yes | No (copyleft) | "frappe/erpnext release vX" |
| Epicor pages and the epiusers.help forum | © Epicor; forum posts © their authors | Brief | Yes | No | Page title, URL; label the forum as secondary |
| Tekla / Trimble help | © Trimble | Brief | Yes | No | "Tekla PowerFab 2026 help" |
| SigmaTEK, Hypertherm pages | © vendor; vendor claims | Brief | Yes, labelled "vendor" | No | Vendor, page, URL |
| testcert.co, erp-information.com, Constellation Research | © publisher; secondary | Brief | Yes, labelled "secondary" | No | Publisher, URL |

## 9. Not found, contested, not covered

**Not found (or seen only as a snippet).**
- The Oliver Wight ABCD Checklist text (95%, and 99.5% in later editions). Refused: acspg.com (robots), epdf.pub (robots).
- Sheppard & Brown's sample size and error rates (paywall).
- Measured shares of error causes in manufacturing.
- A small-shop case with a timeline. The USP thesis PDF refused the fetch (robots).
- Brown et al. 2001 full abstract (Louisiana Tech portal blocked it).
- The AISC FAQ page, blocked by bot detection. The quote is a snippet.
- Odoo 18 and 19 documentation pages (robots), so quotes are snippets.
- IRS Pub 538: opened, but the fetch was cut off before Inventories. The FIFO, LIFO and Form 970 quotes are snippets.
- BLS PPI and FRED pages: opened, but only navigation came through. Figures are from snippets.
- Hypertherm ProNest page: navigation only.
- Epicor's native remnant handling and its current version on an Epicor page.
- ASTM weight tolerances for theoretical against actual weight.
- Mill and service-centre minimum buys.
- Printers and tag materials that survive a dirty shop.
- FASB ASC 330 pages.
- Windows and Linux support for SigmaNEST, ProNest and PowerFab.
- Release dates for Odoo 19 and ERPNext v16.
- Licence pages for each source.
- Differences between AI vendors.
- Semantic Scholar API: DOI 10.1287/mnsc.1070.0807 returned a different paper, so the DeHoratius DOI is not confirmed.

**Contested.**
- Yearly full count: Odoo says do one each year (snippet). Oliver Wight ABCD Checklist item 5-19c says "The cycle counting process has replaced the periodic physical inventory" (snippet).
- Accuracy threshold: 95% (Rossetti 2001; Oliver Wight ABCD Checklist item 5-19, snippet) against 99.5% "as a minimum" as the world-class standard in Oliver Wight's "Six Steps to 95% Inventory Record Accuracy" white paper (updated 22 Dec 2025, opened by enricher). A Class A figure of 99.5% in the 6th-edition checklist remains snippet-only.
- Direction of reorder-point error on lumpy items: it depends on the data (worked example).

**Not covered.** Wire and fastener lot control beyond two-bin. Stocking finished goods made to stock. Serialisation. RFID. Cycle-count staffing models. Specific scanner and printer models.

## Sources

1. <https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/7/795/files/2016/08/ierc_2001_a_kurgand.pdf>
2. [Predicting inventory record-keeping errors with discriminant analysis: A field experiment - ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/0925527393900067)
3. [Table 1 from - 1-Inventory Record Inaccuracy : An Empirical Analysis](https://www.semanticscholar.org/paper/1-Inventory-Record-Inaccuracy-:-An-Empirical-DeHoratius-Raman/d6131649cba76346baeeb6b95ac91d9049ec9f92/figure/0)
4. [Inventory record inaccuracy: what the research found](https://www.inventory.et/blog/your-stock-record-is-probably-wrong)
5. Microsoft Learn
6. EPICOR Inventory Management (copy on a document-sharing site, read but not linked)
7. [Cycle Count Variance - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/cycle-count-variance/129851)
8. [ProNest nesting software optional modules](https://www.hypertherm.com/products/software/pronest-optional-modules/)
9. [Advantages in using software for managing remanants](https://fsmdirect.com/software/3813-maximum-usage)
10. [Enable SigmaNest for plate nesting](https://support.tekla.com/doc/tekla-powerfab/2026/integr_enable_sigmanest)
11. [SigmaNEST Software](https://www.sigmateksystems.com/en/sigmanest)
12. [Heat Number Traceability: How It Works in Practice](https://testcert.co/guides/heat-number-traceability)
13. [Material Traceability in Steel Fabrication: The Audit You're Not Ready For](https://www.testcert.co/blog/material-traceability-steel-guide)
14. [INTERMITTENT DEMAND FORECASTING AND STOCK CONTROL: AN EMPIRICAL STUDY Adriano](http://www.msc-les.org/proceedings/mas/2012/MAS2012_367.pdf)
15. [Producer Price Index News Release - 2026 M11 Results](https://www.bls.gov/news.release/ppi.htm)
16. [Standard](https://ref.gs1.org/standards/genspecs/)
17. [Epicor set final on-prem release dates for Kinetic, Prophet 21 and BisTrack](https://www.constellationr.com/insights/news/epicor-set-final-prem-release-dates-kinetic-prophet-21-and-bistrack)
18. [Epicor Announces Schedule of Final On-prem Feature Releases of Epicor Kinetic©, Epicor Prophet 21®, and Epicor BisTrack©](https://enterprisesoftwareexpress.com/epicor-announces-schedule-of-final-on-prem-feature-releases-of-epicor-kinetic-epicor-prophet-21-and-epicor-bistrack/)
19. [Publication 538 - Accounting Periods and Methods - Accounting Methods](https://taxmap.irs.gov/taxmap2016/pubs/p538-001.htm)
20. [Publication 538 (01/2022), Accounting Periods and Methods | Internal Revenue Service](https://www.irs.gov/publications/p538)
21. ProNest 8 Manual (copy on a document-sharing site, read but not linked)
22. [Combining Probabilistic Forecasts of Intermittent Demand](https://arxiv.org/pdf/2304.03092)
23. [2.1. Material Identification and Traceability](https://www.aisc.org/aisc/solutions-center/engineering-faqs/21-material-identification-and-traceability/)
24. [Inventory Record Inaccuracy: An Empirical Analysis](https://www.researchgate.net/publication/220535173_Inventory_Record_Inaccuracy_An_Empirical_Analysis)
25. [Measuring the effects of inventory inaccuracy in MRP inventory and delivery performance - Louisiana Tech University Research Portal](https://latech.elsevierpure.com/en/publications/measuring-the-effects-of-inventory-inaccuracy-in-mrp-inventory-an/)
26. [Education - Cycle and Physical Count - ERP Support - Confluence](https://calclosets.atlassian.net/wiki/spaces/ES/pages/2227634177/Education+-+Cycle+and+Physical+Count)
27. [Cycle counts — Odoo 18.0 documentation](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management/cycle_counts.html)
28. [Reordering rules — Odoo 19.0 documentation](https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html)
29. [Producer Price Index Home : U.S. Bureau of Labor Statistics](https://www.bls.gov/ppi/)
30. <https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/>
31. [Epicor Kinetic (Epicor ERP) Review 2026: Pricing & Features](https://www.erp-information.com/epicor-erp-review)
32. [Release v16.0.0 · frappe/erpnext · GitHub](https://github.com/frappe/erpnext/releases/tag/v16.0.0)
33. [Inventory Record Inaccuracy: An Empirical Analysis](https://www.hbs.edu/faculty/Pages/item.aspx?num=30461)
34. [(PDF) Different Types of Inventory Control in Brazilian Companies](https://www.researchgate.net/publication/288445174_Different_types_of_inventory_control_in_Brazilian_companies)
35. EpicorImplementation UserGuide 100600 (copy on a document-sharing site, read but not linked)
36. [Cycle Count - ABC Codes - Yahoo Archive - Epicor User Help Forum](https://www.epiusers.help/t/cycle-count-abc-codes/31391)
37. [Locations — Odoo 18.0 documentation](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management/use_locations.html)
38. [Odoo Community Inventory: stock management made simple](https://bluefoxconsultant.com/en/blog/blue-fox-articles-2/odoo-community-s-inventory-module-managing-your-stock-without-the-bloat-239)
39. [Cycle counts — Odoo 18.0 documentation](https://erp.nzvps.com/documentation/18.0/en/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management/cycle_counts.html)
40. [Epicor cycle count - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/epicor-cycle-count/136627)
41. [Epicor 10 to Kinetic Upgrade: What It Involves](https://www.tcpamericas.com/en/blog/epicor-10-to-kinetic-upgrade)
42. [Kinetic Browser UX](https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/browser-ux/)
43. [Epicor ERP Kinetic](https://invgate.com/itdb/epicor-erp-kinetic)
44. [SigmaNEST](https://mecadmfg.co.za/3509-2/)
45. [AISC main member tracability standard?](https://app.aws.org/forum/topic_show.pl?tid=22301)
46. [1\. SigmaNest and Tekla PowerFab Setup](https://support.tekla.com/article/1-sigmanest-and-tekla-powerfab-setup)
47. [8\. ProNest Integration Cheat Sheet](https://help.trimble.com/article/8-pronest-integration-cheat-sheet)
48. [Release v16.63.0 · frappe/erpnext · GitHub](https://github.com/frappe/erpnext/releases/tag/v16.63.0)
49. [Never Stock Out: Reorder Rules in Odoo 19](https://octurasolutions.com/resources/odoo-19-safety-stock-and-reorder-rules-never-run-out-of-your-best-sellers)
50. [Reordering rules in Odoo 16-20: restock before you run out](https://hawklify.com/blog/odoo-reordering-rules-min-max-replenishment/)
51. [Odoo Reordering Rules: Automatic Replenishment Guide 2026](https://www.odooskillz.com/blog/odoo-skillz-insights-1/odoo-reordering-rules-automatic-replenishment-setup-guide-356)
52. [Odoo Reordering Rules: Set Min/Max Levels, Lead Times, And Manual Review](https://inventorycontroller.org/odoo-reordering-rules-min-max-lead-times-manual-review)
53. [Classify intermittent demand and score Croston SBA by mnavaya · Pull Request #3 · mnavaya/supplychain-risk-intelligence · GitHub](https://github.com/mnavaya/supplychain-risk-intelligence/pull/3)
54. [JIT, Kanban, Two-Bin](https://open-exam-prep.com/study-guides/ptcb-supply-chain/inventory-methods/jit-kanban-two-bin-seasonal-emergency-forecasting)
55. [Two-Bin Kanban System](https://www.tryharmony.ai/two-bin-kanban-system)
56. [Two-Bin Kanban System: How It Works and Where It Breaks](https://opsmavix.com/blog/kanban-2-bin-system/)
57. [GS1 DataMatrix Guideline Overview and technical introduction to the use of GS1](https://www.gs1.org/sites/default/files/docs/barcodes/GS1_DataMatrix_Guideline.pdf)
58. [Standard](https://vb.nweurope.eu/media/14883/gs1_general_specifications-2101.pdf)
59. [Identification of Components and Parts in](https://www.gs1.org/sites/gs1/files/2023-04/application-standard-identification-of-components-and-parts-in-rail-industry.pdf)
60. [Publication 538 (Rev. December 2012)](https://www.irs.gov/pub/irs-prior/p538--2012.pdf)
61. [COGS Calculator: Cost of Goods Sold Formula and FIFO, LIFO](https://draivix.com/templates/cogs-calculator)
62. [Publication 538: Accounting Periods and Methods; Inventories](https://www.unclefed.com/IRS-Forms/2000/HTML/p53806.html)
63. [Publication 538 - Accounting Periods and Methods - Accounting Methods](https://taxmap.irs.gov/taxmap/pubs/p538-001.htm)
64. [Epicor On-Premises Sunset: Final Releases & Data Migration](https://clonepartner.com/blog/epicor-on-premises-sunset-final-releases-data-migration)
65. [Epicor on-premises ending: Kinetic, P21, BisTrack](https://www.sm-c.com.au/epicor-on-premises-end-of-support/)
66. [Material Traceability for Fab Shops: What EN 1090 and AISC Need](https://eziil.com/material-traceability-steel-fabrication/)
