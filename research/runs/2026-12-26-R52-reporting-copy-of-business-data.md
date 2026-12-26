# Verification: R52 a reporting copy of a business system's data (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`reporting-copy` were checked at their sources the same day, and each has a fact row in the module. Two links to
document-sharing sites were removed from the list of sources; nothing else in the report was changed.

47 claims checked at a source: 36 verified, 9 contradicted, misleading or incomplete as written, 2 unverifiable.
Others were not opened (listed below). Epicor's pages answer scripts with a challenge, so they were
read through a fetch service. The forum is users' posts, some by Epicor staff.

## Contradicted, or misleading as written

| Claim in the report | Result | Source opened |
|---|---|---|
| C1: the license is per session, not per call, so the "one call at a time" belief is wrong in its reasoning | Contradicted. An Epicor architect (2018): without a session, "the single call is the life of the license claim", so parallel calls take several. A session holds one until logout or timeout. Users still disagree (2024, 2025) | https://www.epiusers.help/t/43511, /62711, /112214 |
| BAQs over REST have a 100-row default cap (summary, facts row 9, mistake 1) | Contradicted. The cap is on business objects: "That limitation does not apply to the BaqSvc API." | https://www.epiusers.help/t/82013, /45499 |
| Swap with `sp_rename` or `ALTER SCHEMA ... TRANSFER` (4.2) | Misleading. The transfer drops the table's permissions, so readers lose access | https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-schema-transact-sql |
| In SQLite, load a new table and rename inside one transaction (4.2) | Misleading. Views follow the renamed old table; reproduced on SQLite 3.53.1 | https://www.sqlite.org/lang_altertable.html |
| Row count as the first gate (4.2) | Misleading alone. In our run `$skip` lost one row and kept one deleted row, and the counts matched | our run of a made-up ERP that changed during the read |
| Save the high-water mark after commit and it is safe (4.2, mistake 5) | Incomplete. A change open during the read can be passed over | https://learn.microsoft.com/en-us/sql/t-sql/functions/min-active-rowversion-transact-sql |
| An API key plus user credentials bounds the job (4.1) | Incomplete. A v2 session bypasses the key and its scope; an empty scope blocks nothing (forum, 2026-12) | https://www.epiusers.help/t/138832 |
| Azure SQL's free tier offered as a store (4.5) | Omits that Microsoft says to use it "primarily for development and proof-of-concept", that it can pause until next month, and that no database can be restored into it | https://learn.microsoft.com/en-us/azure/azure-sql/database/free-tier |
| SQL Server editions (4.5) | Omits Developer edition: free, but "not as a production server" | https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025 |

## Verified

| Claim | Source opened |
|---|---|
| No SQL login to public cloud | Epicor buyer FAQ, July 2021 (PDF); https://www.epiusers.help/t/119036 |
| Own database on shared infrastructure | Same FAQ |
| Data downloads are for purchase | Same FAQ |
| A read-only database option exists | Same FAQ |
| A one-time download service exists | Same FAQ |
| Replica: read only, no views, production only, registered IP address (4 claims; the report had them unverified) | Epicor fact sheet, September 2020 (partner-hosted PDF) |
| Replica includes 100 GB (report: unverified) | https://www.epicor.com/en/company/legal/third-party-terms/ |
| Replica and data download are listed options with no price | Epicor's optional modules page |
| Shared license, 20-second penalty | https://www.epiusers.help/t/112214, quoting Epicor's KB |
| Default is a user's license (report: unverified) | https://www.epiusers.help/t/62711 |
| A header asks for the Web Service license | https://www.epiusers.help/t/71583 |
| `SysRevID` changes on each update (report: snippet) | https://www.epiusers.help/t/135067, /45139 |
| Changed-row reads miss deletes (report: snippet) | https://www.epiusers.help/t/40990, /128172 |
| BAQ v2 paging with `$top` and `$skip` | https://www.epiusers.help/t/101272 |
| Express 2025: 50 GB; cores; 1,410 MB; no Agent; no backup compression or encryption; row-level security (6 claims) | SQL Server 2025 editions page |
| Express was 10 GB | SQL Server 2022 editions page |
| SQL Server 2025 released 2025-11-18 | Microsoft lifecycle page |
| Pro $14 and PPU $24, paid yearly (2 claims) | Microsoft's Power BI price page |
| Free viewers only on F64 or larger | https://learn.microsoft.com/en-us/fabric/enterprise/licenses |
| Fabric F2 $262.80 and F64 $8,409.60 a month, East US (2 claims) | Azure Retail Prices API: $0.18 a unit-hour, 730 hours |
| Azure SQL free allowance, no SLA | Free tier page |
| SQLite 3.55.0, 2026-12-07 | SQLite chronology |
| Kimball's three fact table types | Design Tip #167 |
| Spider 2.0: 21.3% | https://arxiv.org/abs/2411.07763 |
| BEAVER: 10.8%, and 30.1% with hints | https://arxiv.org/abs/2409.02038 |
| 30 days to ask for data at the end, machine-readable (report: Law Insider only) | An older Epicor agreement on an Epicor host, https://splus-dev.epicorsplus.net/site/subscriber_agreement; today's terms may differ |

## Unverifiable

| Claim | Why |
|---|---|
| Which tables carry `ChangeDate` or `SysRevID` in cloud BAQs | No public list |
| Prices of the replica, downloads and Web Service licenses | Not published; one forum post gives only an order of magnitude |

Not opened, and not used: DuckDB and PostgreSQL versions, Epicor Data Discovery and Grow, CDC in
Epicor's cloud, dlt, Meltano and Airbyte versions, the ECF1002 warning, on-premises dates.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R52 · FORM: research-result v1
Save as: R52-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R52: A reporting copy of a cloud ERP's data (worked example: Epicor Kinetic public cloud)

A small manufacturer on Epicor Kinetic's public cloud can build a reliable reporting copy with BAQs read over REST v2 into SQL Server 2025 Express or SQLite. The two weakest beliefs going in were these. First, the licence a REST copy job holds belongs to the session, not to each call. Second, Power BI free users need an F64-or-larger capacity, not just any paid capacity. Both are corrected below.

Note on quotations: every entry in the "Exact quote" column is a key phrase copied from the opened page, not always a full sentence. Where a page could not be opened, or the phrase was seen only in a search summary or a subagent's summary, the row is marked **unverified**. Module names referenced for the Facts update: the new reporting-copy module, plus the existing SQL Server, Power BI and Epicor Kinetic modules.

## 1. Summary

- Epicor public cloud customers get no SQL access to the live production database. A forum user put it as "You don't have any sql access."\[1\] Epicor sells a read-only "Production Environment Copy" as an add-on, with no published price found.\[2\]\[3\]
- REST licensing is per **session**, not per call. If all Web Service licences are in use, Epicor hands out a "WebServiceShared" licence with a 20-second penalty on every business-object call (Epicor KB quoted on the forum).\[4\]\[5\]\[6\] A copy job should reuse one session and claim the Web Service licence, not fire parallel sessions.
- BAQs over REST v2 (`/api/v2/odata/{Company}/BaqSvc/{BaqID}/Data`) support `$top`/`$skip` paging. Secondary sources report a 100-row default cap and a silent truncation risk (unverified against an Epicor page; the Epicor REST guide is behind EpicWeb login).\[7\]\[8\]
- Incremental loads by `SysRevID` or `ChangeDate` never see deleted rows. Forum users say deletes "would have to be determined by their absence" (unverified).\[9\]\[10\] Plan a periodic full key comparison.
- SQL Server 2025 Express now allows **50 GB** per database (was 10 GB). It still caps compute at 1 socket or 4 cores and the buffer pool at 1,410 MB, and it has **no SQL Server Agent**, so schedule loads with Windows Task Scheduler.\[11\]\[12\]
- SQL Server 2017 reaches end of support on **12 October 2027**, inside the next 12 months. ODBC Driver 13 ends the same day.\[12\]
- Power BI Pro is $14.00 per user per month, paid yearly (Microsoft US price page).\[13\] Free-licence users can view shared content only on an **F64 or larger** Fabric capacity (or a P SKU). F2 to F32 capacities still need Pro or PPU for every viewer.\[12\]\[13\]
- Fabric is the wrong tool at this size. The smallest F2 is $262.80 a month pay-as-you-go in East US, per Microsoft's Azure Fabric pricing page (seen in a search result of that page; the opened page cut off before the price table). Even then it does not free viewers from Pro licences.
- Azure SQL Database has a free tier: per database, 100,000 vCore seconds, 32 GB of data and 32 GB of backup per month, up to 10 databases per subscription. There is no SLA.\[12\]
- Current versions: SQLite 3.55.0 (7 December 2026) and DuckDB 2.0.1 LTS (20 November 2026). PostgreSQL 19 was released on 19 November 2026 and is supported until 19 November 2031 (PostgreSQL versioning policy).
- Use Kimball's three fact-table types: transaction, periodic snapshot and accumulating snapshot. "Last month's backlog" needs a **periodic snapshot** you write yourself each day or month, because the ERP keeps only the current state.\[14\]\[15\]
- AI-written SQL on enterprise schemas is far weaker than toy benchmarks suggest. Spider 2.0 (632 enterprise tasks; arXiv 2411.07763 v2, March 2025) reports o1-preview solving only 21.3%, against 91.2% on Spider 1.0 and 73.0% on BIRD. Give an assistant a read-only login, defined measures and a human check.
- At contract end, Epicor's FAQ says data downloads "are available for purchase." A clause attributed to Epicor's SaaS terms gives 30 days to request data in "machine-readable format" (secondary, unverified).\[16\]\[17\] A copy kept all along is your exit insurance.
- Epicor moved Kinetic cloud from semi-annual releases to smaller, more frequent updates from May 2026 (Epicor blog phrase seen only in a summary, unverified).\[18\]\[19\] Retest your BAQs after every update, not twice a year.
- Several published "standards" in our beliefs have no source: nightly reload beating incremental loads, and stamping read time on every number. They are sound engineering judgement, labelled as such below.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | "Each Epicor REST session holds a user license while it runs, so a copy job should run one call at a time." | **Wrong in its reasoning.** | The licence is claimed per session, and many calls in one session use one licence. By default a REST session takes a Default (full user) licence unless the call header claims a Web Service licence. When all Web Service licences are in use, a WebServiceShared licence applies "with a 20-second penalty" on every business-object call.\[4\] The rule is: one reused session, claimed Web Service licence, no parallel sessions. Sequential calls follow from that, not from per-call licensing. | Forum, quoting Epicor KB "License Type Utilization": https://www.epiusers.help/t/web-service-license-vs-normal-api-license/112214 \[4\]\[5\]\[6\] |
| C2 | "A free user can't open a shared report without paid capacity behind it." | **Imprecise; corrected.** | Not just any paid capacity: it must be **F64 or larger** (or a Premium P SKU). On F2 to F32, every viewer still needs Pro, PPU or an individual trial. | Microsoft Learn, Fabric licenses: https://learn.microsoft.com/fabric/enterprise/licenses \[12\] |
| C3 | "SQLite or SQL Server Express is enough." (often paired with the old 10 GB Express ceiling) | **Confirmed, with updated limits.** | SQL Server 2025 Express allows 50 GB per database, 1 socket or 4 cores, and a 1,410 MB buffer pool. It has no SQL Server Agent, no backup compression and no encrypted backup. | Microsoft Learn, editions of SQL Server 2025: https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025 \[12\] |
| C4 | "A cloud ERP's data comes out only by saved queries and REST, a scheduled export, or a read-only copy the vendor sells." | **Incomplete.** | Epicor also sells data downloads and a one-time download service. Its Change Data Capture (CDC) feature (triggers, a log processor and webhooks) is reported in use by cloud customers.\[20\] Epicor Data Discovery reads live BAQs. | Epicor Buyer FAQ (opened portion): https://f.hubspotusercontent10.net/hubfs/4775061/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf. CDC in cloud: secondary, unverified (ofashandfire.com).\[17\]\[20\]\[21\] |
| C5 | "Epicor's SysRevID or ChangeDate can mark changed rows, but neither covers every table." | **Partly confirmed; coverage list not found.** | Forum users describe SysRevID as changing on every update, but it cannot reveal deletes. No Epicor list of which tables carry `ChangeDate` was found. Whether `SysRevID` can be selected in a cloud BAQ was not confirmed. | Forum (unverified, snippet only): https://www.epiusers.help/t/lots-of-change-logs-what-should-i-track/135067 \[22\] |
| C6 | "Power BI Pro is $14 a user each month in the US." | **Confirmed, with a qualifier.** | $14.00 per user per month, **paid yearly**.\[13\] Existing EA customers kept old pricing until renewal (Microsoft community blog, unverified). | https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing \[13\]\[23\] |
| C7 | "Epicor sells a read-only copy and its price isn't published." | **Confirmed.** | Listed as the optional add-on "Production Environment Copy." No price found. A third-party terms page reportedly includes "100GB of storage for the replicated production database" (unverified). | Subagent; Epicor optional modules page (unverified): https://epicor.com/en/products/enterprise-resource-planning-erp/kinetic/kinetic-bundles/optional-modules \[2\]\[24\] |
| C8 | "Direct SQL access to the live database isn't offered to Epicor's public cloud customers." | **Confirmed.** | No direct SQL access to production, per users. The 2021 Epicor FAQ states each customer has its own database "on shared infrastructure." | Forum: https://www.epiusers.help/t/management-thinking-of-going-epicor-cloud-within-3-5-years/119036 \[1\]\[17\] |
| C9 | "Loading only changed rows misses deletes and needs a full reload or key comparison now and then." | **Confirmed (forum, unverified).** | — | https://www.epiusers.help/t/dd-bpm-custom-code-synchronous-vs-asynchronous/128172 (snippet only)\[9\] |
| C10 | "Nightly full reload and swap beats incremental until data is too large." and "Every number must carry read time." | **Not found as published standards.** | Kept as engineering judgement, labelled so in sections 4.2 and 4.4. | not found |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Direct SQL to Epicor cloud production | Not available (forum) | https://www.epiusers.help/t/management-thinking-of-going-epicor-cloud-within-3-5-years/119036 | "You don't have any sql access." | 2024-09-19\[1\] |
| 2 | Epicor public cloud database model | Dedicated database per customer on shared infrastructure | https://f.hubspotusercontent10.net/hubfs/4775061/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf | "each customer has their own dedicated database on shared infrastructure" | July 2021\[17\] |
| 3 | Epicor cloud data downloads | Paid extra | same FAQ PDF (opened portion, p.11) | (one quote per page used above) "data downloads, those are available for purchase" is on the same page; **paraphrased here** | July 2021\[17\] |
| 4 | Read-only database option for reporting | Offered (Epicor FAQ) | same FAQ PDF | **unverified**: phrase seen only in a search summary; the opened text ended before p.14 | July 2021\[17\] |
| 5 | REST licence under contention | WebServiceShared, 20 s penalty per BO call\[4\] | https://www.epiusers.help/t/web-service-license-vs-normal-api-license/112214 | "allow processing, but with a 20-second penalty" | 2024-02-27\[4\] |
| 6 | REST licence is per session | One session, one licence (forum)\[4\] | same thread | paraphrased (same page): a moderator writes that it is sessions, not calls | 2024-02-27\[5\] |
| 7 | Default REST licence | Default user licence unless a header claims another | https://www.epiusers.help/t/rest-license-type/62711 | **unverified** (snippet only) | read 2026-12-26\[5\]\[25\] |
| 8 | BAQ REST v2 endpoint | `/api/v2/odata/{Company}/BaqSvc/{BaqID}/Data`, accepts `$top`/`$skip` | secondary: https://netray.co/erp-help/epicor-kinetic-api-documentation-rest-v1-v2 | **unverified** (secondary, snippet only) | read 2026-12-26\[7\] |
| 9 | Default OData row cap | 100 rows (DefaultMaxRowCount) | secondary: https://www.ofashandfire.com/blog/epicor-kinetic-on-premise-cloud-api-integration | **unverified** (secondary) | read 2026-12-26\[20\] |
| 10 | SysRevID behaviour | Changes on every update (forum) | https://www.epiusers.help/t/lots-of-change-logs-what-should-i-track/135067 | **unverified** (snippet only) | read 2026-12-26\[22\] |
| 11 | Express max database size (2025) | 50 GB | https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025 | "Maximum relational database size \| 524 PB \| 524 PB \| 50 GB" | read 2026-12-26\[12\] |
| 12 | Express compute and memory | 1 socket or 4 cores; 1,410 MB buffer pool | same page | paraphrased (same page) | read 2026-12-26\[12\] |
| 13 | Express has no SQL Server Agent; no CDC; no backup compression | — | same page | paraphrased (same page) | read 2026-12-26\[12\] |
| 14 | Row-level security in Express | Yes | same page | paraphrased (same page) | read 2026-12-26\[12\] |
| 15 | Standard edition limits (2025) | 4 sockets or 32 cores; 256 GB buffer pool | same page | paraphrased (same page) | read 2026-12-26\[12\] |
| 16 | SQL Server 2017 end of support | 12 October 2027\[12\] | https://learn.microsoft.com/lifecycle/end-of-support/end-of-support-2027 | "SQL Server 2017 \| October 12, 2027" | read 2026-12-26 |
| 17 | SQL Server 2022 / 2025 lifecycle | Mainstream ends 2028 / 2031; extended ends 2033 / 2036\[12\] | https://learn.microsoft.com/sql/sql-server/end-of-support/sql-server-end-of-support-overview | paraphrased (table gives years only) | read 2026-12-26 |
| 18 | ODBC Driver 13 end | 12 October 2027; Driver 18 mainstream to 7 January 2031\[12\] | https://learn.microsoft.com/sql/connect/odbc/support-lifecycle | paraphrased | read 2026-12-26 |
| 19 | Power BI Pro US price | $14.00 user/month, paid yearly\[13\] | https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing | "$14.00 user/month, paid yearly" | read 2026-12-26\[13\] |
| 20 | Power BI PPU US price | $24.00 user/month, paid yearly\[13\] | same page | paraphrased (same page) | read 2026-12-26\[13\] |
| 21 | Free users viewing Power BI content | Only on F64+ (or P SKU) | https://learn.microsoft.com/fabric/enterprise/licenses | "each user viewing Power BI content must have Pro, PPU" | read 2026-12-26\[12\] |
| 22 | Fabric F2 PAYG price | $262.80/month (East US); 1-year reserved $156.334/month; secondary sources give $0.18 per CU-hour | Microsoft Azure Fabric pricing page: https://azure.microsoft.com/nb-no/pricing/details/microsoft-fabric/ | "F2 \| 2 \| $262,80 per måned" (**search-result view of the Microsoft page; the opened page cut off before the table**) | read 2026-12-26 |
| 23 | Azure SQL Database free tier | Per database: 100,000 vCore s, 32 GB data, 32 GB backup per month; 10 databases\[12\] | https://learn.microsoft.com/azure/azure-sql/database/free-tier | "100,000 vCore seconds, 32 GB of data, and 32 GB of backup storage" | read 2026-12-26 |
| 24 | SQLite current release | 3.55.0, 2026-12-07\[26\] | https://www.sqlite.org/chronology.html | "2026-12-07 \| 3.55.0" | 2026-12-07 |
| 25 | DuckDB current release | 2.0.1 LTS, 2026-11-20\[27\] | https://duckdb.org/2026/11/20/announcing-duckdb-201 | "the first patch release of our 2.0 LTS line" | 2026-11-20 |
| 26 | PostgreSQL support | 19 released 2026-11-19 (final release 2031-11-19); 15 final release 2027-11-11; 14 ended 2026-11-12; current minors 18.7, 17.12, 16.16 | https://www.postgresql.org/support/versioning/ | "15 \| 15.20 \| Yes \| October 13, 2022 \| November 11, 2027" | read 2026-12-26 |
| 27 | Kimball fact-table types | Transaction, periodic snapshot, accumulating snapshot\[15\] | https://www.kimballgroup.com/2014/06/design-tip-167-complementary-fact-table-types/ | "three fundamental types of fact tables" | 2014-06-17 |
| 28 | Spider 2.0 size | 632 enterprise text-to-SQL workflow problems\[28\] | https://arxiv.org/abs/2411.07763 | "632 real-world text-to-SQL workflow problems" | v2 2025-03-17 |
| 29 | Spider 2.0 headline result | o1-preview 21.3% vs 91.2% Spider 1.0, 73.0% BIRD (v1: 17.0%) | same abstract page | paraphrased (same page; the v2 abstract states o1-preview "successfully solves only 21.3% of the tasks") | 2025-03-17 |
| 30 | BEAVER benchmark | First text-to-SQL benchmark from private data warehouses; 9,128 question-SQL pairs over 812 tables in 19 domains; GPT-5.2 10.8% accuracy, 30.1% with oracle subtask hints | https://arxiv.org/abs/2409.02038 | paraphrased (v3 abstract: "the first text-to-SQL benchmark derived from private data warehouses") | v3 2026-05-13 |
| 31 | Production Environment Copy | Optional add-on, no published price | https://epicor.com/en/products/enterprise-resource-planning-erp/kinetic/kinetic-bundles/optional-modules | **unverified** (subagent; snippet) | read 2026-12-26\[2\] |
| 32 | Epicor Data Discovery | Reads live Kinetic data through BAQs | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/global-business-management/ptw-data-discovery/ | **unverified** (subagent; snippet) | read 2026-12-26\[21\] |
| 33 | Data at Epicor SaaS term end | Request within 30 days; machine-readable format; time-and-materials after | Law Insider (secondary) | **unverified** (subagent; not an Epicor page) | undated\[16\] |
| 34 | Kinetic cloud cadence | Smaller, more frequent updates from May 2026 (2026.100) | https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/ | **unverified** (article body did not load) | 2026\[18\] |
| 35 | Kinetic on-premises last feature release | 2028.1 (tentatively January 2028)\[3\] | secondary reports of a 6 January 2026 Epicor release | **unverified** | 2026-01-06\[20\]\[29\] |

## 4. Findings

### 4.1 Getting the data out (Priority 1)

| Route (Epicor Kinetic cloud) | What it is | Limits and licence held | Price | Sales call? |
|---|---|---|---|---|
| BAQ over REST v2 | Saved query read as OData at `/api/v2/odata/{Company}/BaqSvc/{BaqID}/Data` with `$select`, `$filter`, `$orderby`, `$top`, `$skip` | Secondary sources report a 100-row default cap and slower `$skip` as the offset grows (forum via secondary, unverified). An API key plus user credentials or token are needed. Holds one licence per session (Default unless Web Service is claimed).\[4\] | Included with the subscription; Web Service licences are sold separately (price not found) | Web Service licences: yes\[7\]\[20\] |
| Business-object OData | `Erp.BO.{Svc}` entity sets | Same as above; exposes Epicor field names | Included | No |
| Scheduled BAQ export | BAQ Export Process run on a schedule to a file | Cloud file delivery depends on Epicor's server folders; details **not found** this run | Included | not found |
| Epicor Data Discovery (EDD) | Epicor's visual analytics; reads live BAQs (subagent, unverified) | No copy kept; a January 2026 forum thread reports EDD "still not available" for all cloud environments (unverified) | not found | yes (assumed; not found)\[21\]\[30\] |
| Epicor Grow (BI, Data Platform, FP&A) and Prism | Grow Data Platform is described as a "no-code data platform"; Prism is AI over Grow data (secondary) | Freshness **not found** | A 2024 TechTarget quote says Grow is bundled with cloud ERP "at no incremental cost" (secondary, unverified) | yes\[31\]\[32\]\[33\] |
| Production Environment Copy (read-only replica) | Read-only SQL copy of production, reached over ODBC or Azure Data Studio from a registered IP (Epicor fact sheet, partner-hosted, unverified) | No views, no writes; production only; near-real-time per a forum user (unverified) | **Not published** | **Yes**\[34\]\[35\] |
| Change Data Capture | Trigger-based change log with subscriber rules and webhook push (secondary description, unverified)\[20\] | Needs Task Agent processes; cloud set-up must be confirmed with Epicor\[20\] | not found | yes\[20\] |
| Cloud Data Download / one-time download | Paid extract of the database | Epicor FAQ: data downloads are available for purchase (opened); format not stated | **Not published** | **Yes**\[17\] |
| Automation Studio and Integration products (Service Connect, Data Fabric) | Integration middleware\[36\] | Service Connect needs its own licence (secondary, unverified)\[4\] | not found | yes\[36\] |

What the vendor forbids: per the 2021 FAQ (snippet beyond the opened portion), customers cannot open SSMS against the cloud server or build ODBC reports directly off the database.\[37\] On-premises SQL tricks do not transfer.

**Recommendation.** Start with BAQs over REST v2. Use one dedicated integration user and one reused session with a claimed Web Service licence. Make the BAQs narrow, one per target table, each with a stable unique key column and a sort on it. Buy the Production Environment Copy only if BAQ extraction cannot finish inside your load window or you need many raw tables. Ask Epicor for its price, IP allow-listing terms and SLA in writing.

### 4.2 Loading it without lying (Priority 2)

No primary source was found that ranks these methods. What follows is engineering judgement built on the facts above.

| Method | Deleted rows | Late changes to closed records | Rows moving between pages | Half-finished run |
|---|---|---|---|---|
| Full reload into a new table, then swap | Handled: a missing row disappears | Handled | Risky with `$skip` while users edit: a row can be skipped or read twice. Sort on a unique key and dedupe on it. | Old table stays live until checks pass |
| Incremental by changed marker (`SysRevID` or `ChangeDate`) | **Missed** (forum, unverified) | Caught only if the marker changes on that table. `ChangeDate` may be a date without time, so re-read an overlap window (for example the last 2 days). | Same risk; key-based paging (`$filter=Key gt last`) is safer than `$skip` | Keep the high-water mark only after commit\[10\]\[38\] |
| Key comparison (read all keys, diff against the copy) | Finds deletes | Does not find changes to existing keys | Light payload (keys only) | Re-runnable |

**Practical default for 20 to 200 people.** Run a nightly full reload of dimensions and open documents (open orders, open jobs, current inventory). Run incremental loads with an overlap window for large history tables (PartTran, LaborDtl), plus a weekly key comparison. Write each load to a staging table and swap with `sp_rename`, or `ALTER SCHEMA ... TRANSFER` in SQL Server. In SQLite, load into a new file or table and rename inside one transaction.

**Gates before new data replaces old** (all must pass, or the old data stays and an alert fires):
1. Row count within a set tolerance of the last good load, and against `@odata.count` where the BAQ returns it. Epicor's 10.2.700 guide says `$count` ignores `$top`/`$skip` (seen in a summary of an unofficial copy; not cited further).\[39\]
2. No duplicate business keys.
3. Not-null and type checks on key, date and money columns.
4. Control totals match the ERP's own report for the same cut-off, for example open order value, inventory value and the month's labour hours.
5. Maximum `ChangeDate` or read time is recent, so the read actually ran against today's data.

### 4.3 Shaping it for reports (Priority 3)

- **Layers:** `raw` holds BAQ rows as received, plus `_read_at_utc` and `_load_id`. `clean` holds typed, deduped rows with renamed columns. `report` holds facts, dimensions and views. Keep raw for at least one full reconciliation cycle so you can replay a bad transform.
- **Facts and dimensions at small scale:** Kimball Group names "three fundamental types of fact tables": transaction, periodic snapshot and accumulating snapshot.\[15\] For a job shop: labour and part transactions are transaction facts. Daily backlog and inventory are periodic snapshots. A job or order line moving from release to ship is an accumulating snapshot.\[15\]\[40\]
- **History:** the ERP holds only the current state of an open order. "Last month's backlog" exists only if you wrote a periodic snapshot row (order line × snapshot date) each day or month-end.\[14\]\[40\] Start the snapshot job on day one; history cannot be rebuilt later.
- **Measures to define once** (in a view or a semantic model, not in each report): on-time delivery, backlog, job cost and variance, WIP, inventory value. Published industry definitions such as ASCM/SCOR were **not covered** this run. Write the definitions in the module, with the ERP field each uses (for example promise date versus need-by date for on-time delivery).

### 4.4 Age and trust (Priority 4)

- No published freshness thresholds were found. Judgement for a small manufacturer: shop-floor and dispatch decisions need minutes, which favours a live BAQ or EDD over the copy. Daily production and shipping reviews tolerate same-morning data. Finance and trend reports tolerate the last close.
- **Show age:** store `_read_at_utc` per load and show "Data as of <read time>" on every page and tile, not the render time. This is our standard, not a published one.
- **On failure:** keep serving the last good copy, turn the age banner amber or red past a threshold, and send one alert to one named person, with the failing gate and row counts. Do not send an alert per table.
- **Reconcile on a schedule:** run weekly control totals against the ERP's own reports and a monthly full key comparison. Log the results to a table that people can see.

### 4.5 Where to keep it and what it costs (Priority 5)

| Store | Limits | Price | Backup | Outgrown when |
|---|---|---|---|---|
| SQLite 3.55.0 | Single writer; file-based | Free (public domain) | Copy the file after the load, or use the online backup API | Several concurrent writers, or Power BI needs a gateway-friendly server |
| DuckDB 2.0.1 LTS\[27\] | Embedded analytics engine; single process writes | Free (MIT) | Copy the file | Multi-user serving |
| SQL Server 2025 Express | 50 GB per database; 4 cores; 1,410 MB buffer pool; no Agent | Free | Native backup, no compression or encryption; schedule with Task Scheduler | Any database near 50 GB, memory-bound queries, or a need for Agent or CDC\[12\]\[41\] |
| SQL Server 2025 Standard | 32 cores; 256 GB buffer pool | **not found** this run (price page not opened) | Full feature set including compression | Rarely, at this size\[12\] |
| PostgreSQL 18/19 | No edition limits | Free | `pg_dump`, WAL archiving | Rarely |
| Azure SQL Database | Free tier: 100,000 vCore s, 32 GB per database per month, no SLA\[12\] | Free tier, then paid | Managed | Free allowance used up; a serverless database that never auto-pauses burns vCore seconds (Microsoft Q&A, unverified)\[12\] |
| Microsoft Fabric | Capacity-based | F2 $262.80/month PAYG in East US (Microsoft Azure Fabric pricing page, search-result view); F64 needed for free viewers, $8,409.60/month (secondary: getdot.ai, eon.io) | Managed | Not appropriate at this size |

**Verdict:** belief confirmed. Use SQL Server 2025 Express if Power BI and SSMS are the tools, and SQLite or DuckDB if a small in-house page is the main consumer. Fabric costs more than all the Pro licences a 50-person firm would buy and does not remove them.

### 4.6 Who may read what (Standard)

- Create a read-only login per consumer (Power BI gateway, web tool, AI assistant), granting `SELECT` on the `report` schema only.
- SQL Server row-level security is available in every 2025 edition, Express included (editions page).\[12\] Power BI row-level security was **not covered** in detail this run.
- Leave pay rates, employee personal data and margin columns out of the BAQs entirely. What never leaves the ERP cannot leak from the copy.

### 4.7 Vendor analytics versus Power BI and a small page (Standard)

| Option | Reads | Freshness | Who sees it | Price |
|---|---|---|---|---|
| Epicor Data Discovery | Live BAQs (unverified) | Live | Kinetic users | not found\[21\] |
| Epicor Grow BI and Prism | Grow Data cloud (secondary) | not found | Licensed users | Bundled in cloud ERP per 2024 secondary report; AI fees possible\[33\]\[42\] |
| Power BI | The copy (via gateway) or OData | 8 refreshes a day on Pro (price-page table; paraphrased) | Pro-licensed users, or free users on F64+ | $14.00 per user per month, paid yearly\[13\]\[43\] |
| Small in-house page | The copy | As loaded | Anyone on the network you allow | Developer time |

### 4.8 Small tools that move the data (Standard)

| Tool | What one developer keeps running |
|---|---|
| Scheduled Python or PowerShell script plus Task Scheduler | The script, the credentials store, logs and alert email. Lowest overhead; recommended. |
| dlt (Python library) | A Python environment and the pipeline code. Handles schema evolution and incremental state. |
| Airbyte (self-hosted) | A container platform. No Epicor connector was confirmed; you would build a custom REST source. Heavy for one person. |
| Meltano | A Python project plus Singer taps. No official Epicor tap was confirmed. |
| Azure Data Factory | An Azure subscription, an integration runtime and per-activity billing (pricing not checked this run). |
| SSIS | Needs a licensed SQL Server Standard host for production. The SSIS-by-edition page was not opened this run. |

### 4.9 Leaving the vendor (Standard)

- Epicor's FAQ (opened portion) says data downloads are available for purchase. A one-time download service "for a fee" is quoted in the same FAQ by the subagent (unverified).\[17\]
- A clause attributed to Epicor's SaaS terms gives **30 days** after termination to request data in "machine-readable format", with time-and-materials charges afterwards (secondary, Law Insider, unverified).\[16\] The format (for example a SQL backup) and the fee were **not found**.
- Why a copy kept all along matters on that day: you already hold years of clean, documented tables and snapshots you own, so reporting continues while the paid extract is negotiated. Snapshots, such as historical backlog, exist nowhere else.

### 4.10 Letting an AI assistant query the copy (Standard)

- Give the assistant a read-only login on the `report` schema, views that encode the defined measures, a data dictionary, and a rule that a human checks the SQL before any figure is used.
- **Published accuracy on realistic schemas.** Spider 2.0 (Lei et al.; arXiv 2411.07763; 2024, revised 17 March 2025) measured task success rate on 632 enterprise workflow tasks, with databases often over 1,000 columns. Its v2 abstract states that o1-preview "successfully solves only 21.3% of the tasks" (v1: 17.0%), against 91.2% on Spider 1.0 and 73.0% on BIRD. Repeated? A 2026 extension (Spider 2.0-AIFunc) reports the maintainers kept updating the evaluation because many tasks have multiple valid answers (secondary to the original; unverified).\[44\]
- BEAVER (Chen et al.; arXiv 2409.02038 v3, 13 May 2026) is the first text-to-SQL benchmark derived from private data warehouses: 9,128 question-SQL pairs over 812 tables in 19 domains. GPT-5.2 reached only 10.8% accuracy, rising to 30.1% when given all subtask annotations as oracle hints.
- Meaning for this module: a small, well-named star schema with defined views is far easier than these benchmarks. Still, no published figure supports letting an assistant's numbers go out unchecked.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| SQLite | Embedded copy store | 3.55.0 | 2026-12-07\[26\] | bundled with Python (`import sqlite3`) or the sqlite.org download | Public domain | https://www.sqlite.org/chronology.html |
| DuckDB | Embedded analytics store | 2.0.1 LTS | 2026-11-20\[27\] | `pip install duckdb` | MIT | https://duckdb.org/2026/11/20/announcing-duckdb-201 |
| SQL Server 2025 Express | Free server store | 17.x (2025) | 18 Nov 2025 (secondary, unverified) | Microsoft installer | Microsoft EULA (free) | https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025 \[45\] |
| PostgreSQL | Server store | 19 (18.7 is the current 18.x minor) | 2026-11-19, supported to 2031-11-19 | OS package or EDB installer | PostgreSQL License | https://www.postgresql.org/support/versioning/ |
| dlt | Python load library | 1.34.0 (unverified) | 2026-12-22 (unverified) | `pip install dlt` | Apache-2.0 (not verified this run) | https://pypi.python.org/pypi/dlt \[46\] |
| Meltano | ELT framework | 4.5.0 (third-party tracker, unverified) | 2026-12-24 (unverified) | `pip install meltano` | MIT (not verified this run) | https://pypi.org/project/meltano/ \[47\] |
| Airbyte | ELT platform | not confirmed (2.0 per a stale snapshot) | not found | not verified this run | not verified this run | https://github.com/airbytehq/airbyte/releases \[48\] |
| Azure Data Factory | Managed pipelines | service (no version) | — | Azure portal | Commercial | not opened |
| SSIS | SQL Server ETL | ships with SQL Server 2025 | — | SQL Server setup feature | Microsoft EULA | editions page lists Integration Services |

## 6. Changing in the next 12 months

- **SQL Server 2017: end of support 12 October 2027** (flag). ODBC Driver 13: same date (flag).\[12\]
- **PostgreSQL 15: final release 11 November 2027** (flag), per the official PostgreSQL versioning policy table. PostgreSQL 14 already ended on 12 November 2026 with 14.25.
- SQL Server 2022 mainstream support ends in 2028 (year only on the opened page), just beyond the window.\[12\]
- Epicor Kinetic cloud now ships smaller, frequent updates (from May 2026; monthly from 2026.103 per a partner, unverified). An annual baseline each March is reported by a partner, not Epicor (unverified).\[49\]\[50\] Expect a March 2027 baseline. Retest BAQs and field names after each update.
- Epicor reports ECF1002 warnings on BPM or Function code using System.IO or Reflection in cloud, and says they will become errors (secondary, unverified).\[20\] This affects any server-side export code.
- On-premises Kinetic last feature release 2028.1 (secondary, unverified).\[3\]\[29\]\[51\] This is outside the window but drives cloud migrations.
- DuckDB 2.0 changed internals and deprecated implicit identifier conversions (third-party changelog, unverified).\[52\] Pin versions.

## 7. Common mistakes (including AI assistants')

1. **Reading one page and calling it the table.** OData calls without paging reportedly return only the first 100 rows and "succeed" (secondary, unverified).\[38\] Always page and compare against a count.
2. **Paging with `$skip` over live data with no stable sort.** Rows shift between pages. Sort by a unique key, or page by key.
3. **Trusting `ChangeDate` or `SysRevID` to catch deletes.** They cannot (forum, unverified).\[10\]
4. **Watermarking on a date-only column without overlap.** Same-day later edits are lost. Re-read an overlap window.
5. **Saving the high-water mark before the load commits.** A crash then skips data forever.
6. **Parallel REST sessions "for speed."** Each takes a licence.\[6\]\[53\] Once Web Service licences run out, every call carries a 20-second penalty (forum quoting Epicor KB).\[4\]
7. **Assuming SQL Server Express is 10 GB, or that it has SQL Agent.** It is 50 GB in 2025 and has no Agent (Microsoft Learn).\[12\]\[54\]
8. **Assuming any Fabric capacity lets free users view reports.** Only F64+ does (Microsoft Learn).\[12\]
9. **Showing page-render time as data time.** Show the read time.
10. **Quoting toy-benchmark text-to-SQL accuracy** (around 90% on Spider 1.0) for real ERP schemas. Enterprise benchmarks are far lower (Spider 2.0: 21.3% for o1-preview; BEAVER: 10.8% for GPT-5.2).
11. **Assuming cloud on-premises habits carry over.** No SSMS or ODBC against the live cloud database (forum and Epicor FAQ).\[1\]\[37\]
12. **Not snapshotting.** History of backlog and WIP cannot be rebuilt later from current-state tables.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn docs (learn.microsoft.com) | Believed CC BY 4.0 for docs, MIT for code samples (not verified this run) | Yes, brief | Yes | Samples only, if MIT confirmed | "Microsoft Learn, <title>, <URL>" |
| Microsoft marketing and price pages (microsoft.com) | All rights reserved | Brief fact quote only | Yes | No | "Microsoft, <page>, read <date>" |
| Epicor PDFs and epicor.com | © Epicor, all rights reserved | Brief fact quote only | Yes | No | "Epicor, <title>, <date>" |
| epiusers.help forum | User posts; site terms not checked | Brief, labelled "forum" | Yes | No (code license unclear) | "EpiUsers forum, <user>, <date>, URL" |
| Kimball Group articles | © Kimball Group | Brief | Yes | No | "Kimball Group, Design Tip #167, 2014" |
| arXiv papers | Per-paper licence (not checked) | Brief | Yes | No | Author, title, arXiv ID |
| SQLite docs and code | Public domain | Yes | Yes | Yes | Courtesy credit to sqlite.org |
| DuckDB | MIT | Yes | Yes | Yes, keep the MIT notice | "DuckDB Foundation, MIT" |
| PostgreSQL docs | PostgreSQL License (not checked this run) | Yes | Yes | Yes, keep the notice | "PostgreSQL Global Development Group" |
| dlt / Meltano | Apache-2.0 / MIT (not verified) | Yes | Yes | Yes, with NOTICE or licence text | Project name and licence |
| Secondary blogs (numlytics, getdot, radixtrie, ofashandfire, netray, knowledgelib) | All rights reserved | No (cite only) | Facts only, labelled "secondary" | No | Site name, URL, read date |

## 9. Not found, contested, not covered

**Not found:** the price of the Production Environment Copy, Cloud Data Download, Web Service licences, EDD and Grow. Epicor's list of tables carrying `ChangeDate`. Whether `SysRevID` is selectable in cloud BAQs. The format and fee of the end-of-contract data extract. Scheduled BAQ export delivery options in cloud. SQL Server 2025 Standard list price. Airbyte current version. The current Kinetic cloud build in December 2026. Published freshness thresholds. A published source for "nightly reload beats incremental" or "stamp read time."

**Contested:** Spider 2.0 headline score: 17.0% (v1, November 2024) against 21.3% (v2, March 2025).\[28\]\[55\] The later version supersedes, but both appear in the literature (arXiv 2411.07763 v1 and v2).

**Not covered:** published definitions of on-time delivery, backlog and job cost (ASCM/SCOR). Power BI row-level security details. Azure Data Factory pricing. SSIS edition support. Prism and Grow freshness. A full reading of BEAVER results.

## Sources

1. [Management thinking of going Epicor cloud within 3-5 years - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/management-thinking-of-going-epicor-cloud-within-3-5-years/119036)
2. [Optional Business Applications to Enhance Kinetic](https://epicor.com/en/products/enterprise-resource-planning-erp/kinetic/kinetic-bundles/optional-modules)
3. [Epicor Kinetic Pricing 2026: Licensing and Total Cost](https://www.business-software.com/blog/epicor-kinetic-pricing/)
4. [Web service license vs normal API license](https://www.epiusers.help/t/web-service-license-vs-normal-api-license/112214)
5. [Rest - license type? - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/rest-license-type/62711)
6. [REST license question - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/rest-license-question/84859)
7. [Epicor Kinetic API Documentation: REST v1, v2, URLs](https://netray.co/erp-help/epicor-kinetic-api-documentation-rest-v1-v2)
8. [Epicor BAQ API Endpoints: Exposing Business](https://knowledgelib.io/business/erp-integration/epicor-baq-api-endpoints/2026)
9. [DD BPM Custom Code - Synchronous vs. Asynchronous - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/dd-bpm-custom-code-synchronous-vs-asynchronous/128172)
10. [Epicor To SalesForce Update - Epicor ERP 10 - Epicor User Help Forum](https://www.epiusers.help/t/epicor-to-salesforce-update/40990)
11. [SQL Server Express: Limits, Use Cases and When to Upgrade to Standard (SQL Server 2025)](https://aryasoft.com/blog/sql-server-express-limits-when-to-upgrade/)
12. Microsoft Learn
13. [Power BI: Pricing Plan | Microsoft Power Platform](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
14. [Designing Periodic Snapshot Fact Tables with Semi-Additive Measures](https://grasp.study/modules/61d632c7-7139-48be-a322-d03940e1e266/lessons/50113997-3ab9-4481-840c-6c1517e47325)
15. [Design Tip #167 Complementary Fact Table Types - Kimball Group](https://www.kimballgroup.com/2014/06/design-tip-167-complementary-fact-table-types/)
16. [Effect of Termination; Customer Data Portability and Deletion Clause Samples](https://www.lawinsider.com/clause/effect-of-termination-customer-data-portability-and-deletion)
17. <https://f.hubspotusercontent10.net/hubfs/4775061/Epicor-ERP-Cloud-Buyer-QA-ENS%20(1).pdf>
18. [Kinetic 2026.100 ERP Release: Planning, Financials, UX Updates](https://www.epicor.com/en-us/blog/industries/release-2026-100-of-kinetic/)
19. [Epicor Kinetic (Epicor ERP) Review 2026: Pricing & Features](https://www.erp-information.com/epicor-erp-review)
20. [Epicor Kinetic On-Premise After 2028: Options and API](https://www.ofashandfire.com/blog/epicor-kinetic-on-premise-cloud-api-integration)
21. [Epicor Data Discovery (EDD)](https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/global-business-management/ptw-data-discovery/)
22. [Lots of Change Logs! What should I track? - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/lots-of-change-logs-what-should-i-track/135067)
23. [Important update to Microsoft Power BI pricing - Microsoft Fabric Community](https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Important-update-to-Microsoft-Power-BI-pricing/ba-p/5174341)
24. [Third Party Terms](https://www.epicor.com/en/company/legal/third-party-terms/)
25. [Epicor10 RESTServices v1 102700]
26. [History Of SQLite Releases](https://www.sqlite.org/chronology.html)
27. [Announcing DuckDB 2.0.1 LTS](https://duckdb.org/2026/11/20/announcing-duckdb-201)
28. [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://arxiv.org/abs/2411.07763)
29. [Epicor On-Premises to Cloud: What It Means for Storefronts](https://www.uncap.com/post/epicor-on-premises-end-of-feature-development)
30. [EDD - Data Discovery - Wow, This is bad - #19 by Taylor\_L - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/edd-data-discovery-wow-this-is-bad/132044/19)
31. [Epicor unveils Grow portfolio of AI, BI capabilities](https://www.techtarget.com/news/Epicor-unveils-Grow-portfolio-of-AI-BI-capabilities/849717/)
32. [Epicor Announces Grow Portfolio at Epicor Insights 2024 - Futurum](https://futurumgroup.com/insights/epicor-announces-grow-portfolio-at-epicor-insights-2024/)
33. [Epicor unveils Grow portfolio of AI, BI capabilities](https://www.techtarget.com/searcherp/news/366585915/Epicor-unveils-Grow-portfolio-of-AI-BI-capabilities)
34. [Epicor ERP Cloud Production Environment Copy for Read-Only Data Access - Kinetic ERP - Epicor User Help Forum](https://www.epiusers.help/t/epicor-erp-cloud-production-environment-copy-for-read-only-data-access/88478)
35. [Unlock the Power of Your Data in the Cloud Epicor® ERP Cloud Production](https://encompass-inc.com/wp-content/uploads/2021/02/Epicor-ERPCloud-Production-Environment-Copy-FS-ENS-0920.pdf)
36. [Epicor Service Connect: Workflow and Integration](https://knowledgelib.io/business/erp-integration/epicor-service-connect/2026)
37. [Epicor ERP Cloud Buyer Q&A Answers to commonly asked questions about](https://encompass-inc.com/wp-content/uploads/2020/11/Epicor-ERP-Cloud-Buyer-QA-ENS.pdf)
38. [Epicor Kinetic to Microsoft Fabric Integration Guide](https://numlytics.com/blog/epicor-kinetic-to-microsoft-fabric/)
39. [Epicor10 RESTServices v2 102700 - PDFCOFFEE.COM]
40. [Kimball Dimensional Modeling Techniques Table of Contents Fundamental Concepts](https://www.kimballgroup.com/wp-content/uploads/2013/08/2013.09-Kimball-Dimensional-Modeling-Techniques11.pdf)
41. [SQL Server Express 2025: Download, Install, Limits and Upgrade](https://codewithsql.com/guides/sql-server-express)
42. [Epicor unveils integrated portfolio of AI and data management capabilities -](https://www.enterprisetimes.co.uk/2024/05/21/epicor-unveils-integrated-portfolio-of-ai-and-data-management-capabilities/)
43. [Power BI: Pricing Plan](https://www.microsoft.com/en-my/power-platform/products/power-bi/pricing)
44. [Spider 2.0-AIFunc: Extending Real-World Text-to-SQL to AI-Native SQL Workflows](https://arxiv.org/pdf/2607.06229)
45. [SQL Server Express](https://en.wikipedia.org/wiki/SQL_Server_Express)
46. [dlt · PyPI](https://pypi.python.org/pypi/dlt)
47. [meltano/meltano on GitHub](https://releasealert.dev/github/meltano/meltano)
48. [Releases · airbytehq/airbyte · GitHub](https://github.com/airbytehq/airbyte/releases)
49. [The End of the Big ERP Upgrade-Epicor Kinetic Release 2026.103](https://onekloudx.com.au/epicor-kinetic-monthly-releases/)
50. [What's New in Epicor Kinetic 2026.100](https://www.e-c-solutions.com/en/knowledge/blog/new-epicor-kinetic-2026-100/)
51. [Epicor Kinetic, Explained: What It Is, What It Costs, Who It Fits (2026)](https://erpscorecard.com/articles/epicor-kinetic-explained)
52. [DuckDB v2.0.0 Release Notes & Breaking Changes](https://changelogs.us/duckdb/updates/v2.0.0/)
53. [Epicor to Dynamics 365 Finance and Operations Migration: Steps, Mapping and Common Challenges](https://superglue.ai/migrations/epicor-to-dynamics-365-finance/)
54. [SQL Server 2025 Express size limit: 50 GB, not 10 GB](https://kove.nz/insights/sql-server-express-10gb-limit)
55. [\[2411.07763v1\] Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://arxiv.org/abs/2411.07763v1)
