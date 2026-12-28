# Verification: R73 from a spreadsheet to a real tool (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `from-request-to-tool`. Of 23 claims, 16 were verified, 2 were contradicted in part, and 5 couldn't be checked at a primary source and aren't used. 6 more rows are gaps that a source or a run filled. "Our run" is Linux, Python 3.13 and openpyxl 3.1.5, on made-up files.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| Errors in 94% of 85 inspected spreadsheets | verified, by hand: six groups of inspections, several days a spreadsheet, mostly by audit firms | Panko 2015, arXiv 1602.02601, table 2 |
| 3.9% of cells wrong in 14 lab studies; people find 60% of errors | verified; not used | Panko 2015 |
| 24% of Enron's workbooks with formulas hold an Excel error (search result in the report) | verified at the paper's open copy: 2,205 files; cut for length | Hermans and Murphy-Hill 2015, figshare |
| No delayed-issue effect in 171 projects | verified, with its limit: disciplined projects, before delivery. The module says both | Menzies and others, arXiv 1609.04886 |
| Projects take 30 to 40% more effort than estimated; 90% ranges hold 60 to 70% | verified, by hand; Jørgensen cites earlier work for both | Jørgensen 2007 |
| Expert judgment beat models in 10 of 16 studies | verified; cut for length | Jørgensen 2007 |
| Comparing with past work against building up from parts "was not tested in the sources opened" | contradicted in part: a study of seven teams did test it. Building up from parts is the safer default unless a very similar project is at hand | Jørgensen 2004, Simula's own copy |
| METR: 19% slower, believed 20% faster | verified; METR's page says the results are out of date, and its February 2026 update calls its newer data weak; cut for that reason | METR, both pages |
| Opinions not from users are assumptions | verified; the rule stays, its citation was cut for length | GOV.UK Service Manual |
| Incomplete or hidden requirements are a main problem (228 companies, 10 countries) | verified, by hand: 109 of 228, 48%; cut for length | NaPiRE, arXiv 1611.10288 |
| Example tables help students understand requirements | verified, by hand: 27 of 45 answers right with tables, 8 of 45 without | Ricca and others 2007, table 4 |
| Such tables cost extra reading time | contradicted in part: this paper found no significant difference overall in time; not used | Ricca and others 2007, section 3.2 |
| Excel's Inquire is in enterprise editions on Windows only | verified | Microsoft Support |
| Office 2021 support ended 2026-10-13 | verified; not used | Microsoft Learn, lifecycle |
| A written specification helps an AI assistant (preprints not opened) | verified in one preprint, 72 developers: a template cut failures by 8.7%, spelled-out limits by 47.2%. Its authors warn that tasks were small. Three more abstracts were read: 2609.00568 also gains from fuller requirements, 2608.21747 finds the format matters mostly to weaker models, and 2604.24712 found that vaguer prompts sometimes helped | arXiv 2611.20195, 2608.21747, 2609.00568, 2604.24712 |
| No study on how long to run both | verified as far as this search went; the module says none was found | our search |
| No study on why people go back to spreadsheets | verified in part, as a gap: none on replaced spreadsheets; a near one is used (see below) | our search |
| No head-to-head of side-by-side running against review | verified as a gap; the module claims none | the report's own C6 |
| CHAOS figures measure estimates, not success | couldn't be checked: the university's page and IEEE's refused, and only a search summary of the abstract was seen. Not used | none |
| Power Apps Premium rises from $20 to $22 on 2027-01-01 | couldn't be checked: Microsoft's page refused, though a search summary of it agrees. Not used | none |
| 88% of 113 spreadsheets | couldn't be checked; not used | none |
| Federal Student Aid's data migration guidance | not opened; not used | none |
| Agent tools' files and plan modes | not opened: other modules hold them, and this one names no tool | none |
| Gap: why staff build their own systems | found: a case study, 29 interviews, warehouse staff at one retailer | Davison and others, ECIS 2019, abstract only |
| Gap: a CSV from Excel can't prove cents | found: it saves values as displayed. LibreOffice's CSV did the same when told to save as shown: 11.666 became 11.67 | Microsoft Support; our run |
| Gap: a script that lists what a workbook hides | written and run: found a very hidden sheet, a hidden column and row, a note, a fill, a typed-over price and an odd formula | our run |
| Gap: a script that compares old and new | written and run: see part 4 | our run |
| Gap: a limit for each row hides a drift | found: 1,000 prices one cent high passed a one-cent limit and moved the total by 10.00. The script prints the totals | our run |
| Gap: workbook inventory on Linux and in other editions (report: "no equivalent") | filled by the first script | our run |
| The rest: LibreOffice dates, Spec Kit, five-year cost table, screen mock-ups | not checked, not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R73 · FORM: research-result v1
Save as: R73-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R73: From a spreadsheet or a request to a working tool — what the evidence supports

**TL;DR**
- The evidence supports the module's core direction (find hidden requirements, specify by example, test the new tool against the old numbers, estimate in calibrated ranges), but three of the eight "What we believe" items need correcting: the estimation claim compares the wrong things, ranges are only useful if widened well beyond instinct, and "AI agents build the wrong thing faster" is not established — the best controlled trial found experienced developers 19% slower with early-2025 AI tools, and its authors now call that result out of date.
- Spreadsheet error rates are real but rest on small, old, auditor-selected samples: Panko's 2015 EuSpRIG paper reports errors in 94% of 85 intensively inspected spreadsheets and a 3.9% average cell error rate across 14 lab studies; the widely quoted "88%" comes from an older Panko compilation whose page refused automated access in this run.
- The "100× dearer to fix later" curve and the Standish CHAOS failure rates should not appear in the module as facts: the largest test of the curve (171 projects) found no delayed-issue effect, and applying Standish's definitions to 1,211 real projects produced figures that "didn't reflect the reality" of those projects.

## 1. Summary

- Treat any request, screenshot or workbook as an assumption to be tested against users; the UK Government Service Manual tells teams to treat opinions not from users as assumptions to be proven by research.\[1\]
- Incomplete or hidden requirements are identified as a main requirements problem in the NaPiRE family of surveys (228 companies, 10 countries), with weak qualification and lack of experience named as its main causes; plan for them explicitly rather than hoping a first conversation surfaces them.
- Examples in a table (Fit acceptance tables) significantly improved requirement understanding in controlled experiments with students, at the cost of extra reading time; this is the best direct evidence for "specification by example", and it does not specifically test real business numbers.\[2\]
- Assume a large working spreadsheet contains errors: every field audit and experiment Panko compiled found errors, intensive inspections found errors in 94% of 85 spreadsheets, and lab cell error rates average 3.9%.\[3\]\[4\]\[5\]
- People find only a fraction of spreadsheet errors by inspection: nine experiments averaged 60% detection, and single-inspector code review finds 20–40% of errors (Panko 2015).\[5\]\[6\] Recalculation against an independent implementation is therefore the stronger check, though no study directly compares it with review.
- On Windows with Microsoft 365 Apps for enterprise, Excel's Spreadsheet Inquire maps formulas, hidden sheets, links and errors; it is not in consumer, Home or standard Business editions, not on Linux, and an administrator can disable it.\[7\]\[8\]
- Office 2021 and Office LTSC 2021 reached end of support on 13 October 2026; any company PC still running Excel 2021 to read an old workbook is now unsupported.\[9\]
- Do not cite Standish CHAOS failure percentages; Eveleens and Verhoef (IEEE Software 2010) showed the definitions measure estimate accuracy, not project success.\[10\]
- Do not cite the "100× cost to fix later" curve as a law; Menzies et al. found no delayed-issue effect in 171 projects, though their sample was disciplined TSP projects measured before delivery.\[11\]
- Expert judgement was more accurate than formal estimation models in 10 of 16 comparison studies (Jørgensen 2007), but software work overran estimates by 30–40% on average.\[12\]\[13\]
- Ranges are not automatically better: expert 90% confidence intervals contained the actual effort only 60–70% of the time, so a stated range must be widened or calibrated against past actuals.\[12\]\[13\]
- METR's randomised trial (16 developers, 246 tasks, early-2025 tools) found tasks took 19% longer with AI allowed, while developers believed they were 20% faster; METR has since marked these results as out of date.\[14\]
- Every major coding agent now reads a project instruction file (CLAUDE.md, AGENTS.md, GEMINI.md, Copilot instructions, Cursor rules, Aider conventions) and several offer a plan or spec mode; peer-reviewed evidence that a written spec improves agent correctness was not found in this run.\[15\]\[16\]\[17\]\[18\]\[19\]\[20\]
- Low-code is not free at company scale: Power Apps Premium is listed by Microsoft (vendor) per user per month, billed annually; five-year cost depends on user count, not app count.\[21\]
- Keep the module neutral between Windows 11 and Linux: the requirements, estimation and parallel-run methods are the same on both; only the workbook-mapping tools differ.

## 2. Corrections

| # | What we believed | Status | Corrected fact | Source |
|---|---|---|---|---|
| C1 | "Estimates by comparison with past work beat ones built up from parts" | Wrong comparison | The strongest review found compares expert judgement with formal models, not analogy with bottom-up: expert estimates were more accurate in 10 of 16 studies.\[13\] Analogy versus decomposition was not tested in the sources opened. | Jørgensen 2007, cms.simula.no Jorgensen.2007.2.pdf\[13\] |
| C2 | "Ranges beat single numbers" | Out of date / overstated | Unaided ranges are systematically too narrow: 90% intervals held the actual effort only 60–70% of the time.\[13\] Ranges help only when calibrated against past actuals or deliberately widened. | Jørgensen 2007 (citing Jørgensen, Teigen & Moløkken 2004)\[12\]\[22\] |
| C3 | "AI coding agents build the wrong thing faster when the request is vague" | Unsupported in its "faster" part | The only randomised trial found opened measured a 19% slowdown with early-2025 AI tools for experienced developers, and the authors now say those results no longer reflect current tools.\[14\] "A short written specification helps" has only preprint evidence (not opened). | METR blog, 10 July 2025 |
| C4 | "The well-known 88% figure comes from small samples" | Partly corrected | Panko's current figure (EuSpRIG 2015) is 94% of 85 spreadsheets from intensive inspections, mostly by commercial audit firms;\[5\] the 88% of 113 figure belongs to an older compilation that could not be opened here. Both are small and auditor-selected. | Panko 2015, arxiv.org/abs/1602.02601\[3\] |
| C5 | "The 100× curve has weak evidence" | Confirmed, with a nuance | Weak, but contested rather than refuted: Boehm's data came from large 1970s systems, small projects showed a flatter curve even then, and the 171-project refutation covers only disciplined TSP projects before delivery. | Menzies et al., arxiv.org/abs/1609.04886\[11\] |
| C6 | "Running old and new side by side finds more than any review" | Overstated | No head-to-head study was found. Indirect support only: inspection finds a minority of errors, and two spreadsheets rebuilt in a financial modelling language both showed errors.\[5\] | Panko 2015, Tables 1–2 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Spreadsheets with errors, intensive inspections | 94% of 85 spreadsheets (6 studies, 1995–2001)\[5\] | https://arxiv.org/abs/1602.02601 | "Collectively, these studies found errors in 94% of the spreadsheets studied." | 2015 (EuSpRIG); read 28 Dec 2026\[3\] |
| 2 | Mean cell error rate, lab studies | 3.9%, 14 studies, 967 participants\[5\] | https://arxiv.org/abs/1602.02601 | Paraphrase, Table 1 | 2015\[3\] |
| 3 | Spreadsheet inspection detection rate | 60% average, 9 experiments, >1,000 participants\[5\] | https://arxiv.org/abs/1602.02601 | Paraphrase, §2.2 | 2015 |
| 4 | Error types in one experiment | 45% logic, 23% mechanical, 31% omission\[5\] | https://arxiv.org/abs/1602.02601 | Paraphrase, §2.2 (Panko & Halverson 2001) | 2015\[6\] |
| 5 | Enron corpus size | 9,120 spreadsheets with formulas; 20,277,835 formula cells\[5\] | https://arxiv.org/abs/1602.02601 | Paraphrase, §2.1 | 2015\[6\] |
| 6 | Delayed issue effect test | No effect found, 171 projects, 2006–2014 | https://arxiv.org/abs/1609.04886 | "We found no evidence for the delayed issue effect" | 16 Sep 2016 (EMSE 2017)\[11\] |
| 7 | Sample limits of that test | TSP projects, median team 6, median 61 days, pre-delivery data | https://arxiv.org/abs/1609.04886 | Paraphrase, §5.4 and §6.3 | 2016\[11\] |
| 8 | Evidence base of the 100× curve | Nearly every citation traces to Boehm 1981, data from large late-1970s systems | https://arxiv.org/abs/1609.04886 | Paraphrase, §4 | 2016\[11\] |
| 9 | Standish CHAOS validity | Definitions applied to 5,457 forecasts of 1,211 projects did not match reality | https://research.vu.nl/en/publications/the-rise-and-fall-of-the-chaos-report-figures/ | "The Standish figures didn't reflect the reality of the case studies at all." | 2010\[10\] |
| 10 | Standish 1994 success rate | 16% | https://research.vu.nl/en/publications/the-rise-and-fall-of-the-chaos-report-figures/ | Paraphrase, abstract | 2010\[10\] |
| 11 | Expert vs model estimation | Expert more accurate in 10 of 16 studies\[13\] | https://cms.simula.no/sites/default/files/publications/Jorgensen.2007.2.pdf | Paraphrase, abstract | Mar/May 2007\[13\] |
| 12 | Average effort overrun | 30–40% more effort than estimated\[13\] | https://cms.simula.no/sites/default/files/publications/Jorgensen.2007.2.pdf | Paraphrase, §1 | 2007\[12\] |
| 13 | Calibration of 90% ranges | Contain actual 60–70% of the time\[13\] | https://cms.simula.no/sites/default/files/publications/Jorgensen.2007.2.pdf | "90% confidence effort prediction intervals only include the actual effort 60-70% of the time" | 2007\[12\] |
| 14 | AI and experienced developers | Tasks took 19% longer with AI allowed (16 devs, 246 issues)\[14\] | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | "they take 19% longer than without—AI makes them slower" | 10 Jul 2025 |
| 15 | Perceived AI speed-up | Expected 24% faster; believed 20% faster afterwards\[14\] | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | Paraphrase, "Core Result" | 10 Jul 2025 |
| 16 | Status of METR result | Marked out of date; Feb 2026 update published\[14\] | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | Paraphrase, page banner | read 28 Dec 2026 |
| 17 | User needs research | Treat non-user opinions as assumptions\[1\] | https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs | "Treat any opinions or suggestions that do not come from users as assumptions" | page updated 9 Sep 2026 |
| 18 | Discovery questions | Who users are, how they do it now, problems, what they need\[1\] | https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs | Paraphrase, "When to research" | 2026 |
| 19 | NaPiRE sample | 228 companies, 10 countries, 21 problems analysed\[23\] | https://arxiv.org/abs/1611.10288 | "data obtained from 228 companies working in 10 countries" | 27 Nov 2016 |
| 20 | Example tables and understanding | Fit tables significantly improve understanding, cost extra effort\[2\] | https://profs.scienze.univr.it/~ceccato/papers/2007/iwpse2007.pdf | "Fit tables significantly improve requirement understanding, but tend to involve additional effort." | Sep 2007 |
| 21 | Spreadsheet Inquire availability | Excel for Windows, Microsoft 365 Apps for enterprise and equivalent\[8\] | https://support.microsoft.com/en-us/excel/analyze-a-workbook-with-spreadsheet-inquire | "available only in Excel for Windows in Microsoft 365 Apps for enterprise plans" | ms.date 18 May 2026 |
| 22 | Inquire limit | Sheets over 100 million used cells cannot be processed\[8\] | https://support.microsoft.com/en-us/excel/analyze-a-workbook-with-spreadsheet-inquire | Paraphrase, note under "Start the workbook analysis" | 2026 |
| 23 | Inquire can be disabled by IT | Missing entry means edition lacks it or admin removed it\[8\] | https://support.microsoft.com/en-us/excel/analyze-a-workbook-with-spreadsheet-inquire | Paraphrase, note under step 3 | 2026 |
| 24 | Office 2021 end of support | 13 Oct 2026\[24\] | https://support.microsoft.com/en-us/office/system-requirements/end-of-support-for-office-2021 | "Support for Office 2021 ends on October 13, 2026." | page updated 14 Oct 2026 |
| 25 | Parallel operation as a planned migration step | Separate "Plan Parallel Operation" task in US FSA guidance\[25\] | https://studentaid.gov/sites/default/files/fsawg/static/gw/docs/ciolibrary/Data_Migration_Roadmap_Guidance.pdf | "Plan Parallel Operation" | v3.2, 9 Jul 2019 |
| 26 | Power Platform pricing basis | Per month, billed annually, USD (vendor)\[21\] | https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf | "All subscription pricing is listed per month, billed annually." | Dec 2026 |
| 27 | Claude Code project memory | CLAUDE.md read at session start; four scopes | https://code.claude.com/docs/en/memory | "Claude reads them at the start of every session." | read 28 Dec 2026\[18\] |
| 28 | Codex project instructions | AGENTS.md gives Codex project context | https://developers.openai.com/codex/guides/agents-md | "Give Codex extra instructions and context for your project" | read 28 Dec 2026\[16\] |
| 29 | Kiro specs | Structured specs into implementation plans | https://kiro.dev/docs/specs/ | "Use Kiro's structured specifications to break down complex features into detailed implementation plans" | read 28 Dec 2026\[17\] |
| 30 | Aider conventions file | Conventions file for local or hosted models | https://aider.chat/docs/usage/conventions.html | "Tell aider to follow your coding conventions when it works on your code." | read 28 Dec 2026\[15\] |

## 4. Findings

### 4.1 Finding out what's needed

**Bottom line:** start from observed work and real examples, write the result on one or two pages as user needs plus example tables, and name who decides; the evidence that these practices reduce rework is mostly indirect.

**Questions that get past the first request.** The GOV.UK Service Manual's discovery questions are the most usable primary checklist: who the likely users are and what they are trying to do, how they do it now (which channels or tools), what problems and frustrations they hit, and what they need to reach their goal.\[1\] It adds two rules the module should adopt verbatim in spirit: research all kinds of users, including the people who operate or support the process (for a small company: the person who maintains the workbook, the one who checks it, the one who receives its output), and treat any suggestion not coming from users as an assumption to be proven.\[1\] It also separates stable, high-level user needs from narrower user stories, which describe features;\[1\] a request such as "add a button that exports to PDF" is a solution, and the need behind it ("I need to send the monthly figures to the bank") should be written first.

**Why this matters: hidden requirements dominate.** NaPiRE, a replicated practitioner survey run across 228 companies in 10 countries, analysed 21 requirements problems; the paper's text (arXiv HTML, §2.1) identifies incomplete and/or hidden requirements as a main problem in reaching good requirements and names weak qualification and lack of experience as its main causes (2014/15 survey data); the exact percentage share was not reached, so it is under "Not found". For the module, the practical implication is that the first request will be incomplete by default and that the questions above, plus watching the work, are the counter-measure.

**Watching the work.** The Service Manual lists interviewing and observing actual users and talking to people who work alongside them as primary methods.\[1\] No controlled study was found measuring how much observation reduces rework compared with interviews alone; the module should present observation as standard practice, not as a measured effect.

**Examples with real data as the specification.** Ricca, Torchiano, Ceccato and Tonella (IWPSE 2007) ran a controlled experiment on change requests: participants given Fit acceptance tables alongside the written requirement understood it significantly better, but spent more time reading.\[2\] A follow-up "series of experiments" was published in Information and Software Technology 51(2), 2009\[26\]\[27\] (abstract not opened in this run), so the result has been internally replicated; participants were students and the tables were constructed examples, not a company's live numbers. Verdict on "Examples with real numbers are understood better than written requirements": **partly supported** — examples improve understanding; "real numbers" specifically was not tested.

**What must not change, and who decides.** No primary source opened addresses "invariants" in this setting directly. The recommended practice, stated here as the module's own guidance rather than a sourced finding: list the outputs that other people or systems rely on (totals sent to accounts, file formats received by a bank, report layouts), and record the named person who can approve a change to each. The GOV.UK guidance to include people who provide or support a service is the nearest primary support for naming those owners.\[1\]

**Writing it on a page or two.** The Service Manual's user-need format ("As a… I need… So that…") and its advice to focus on what matters most so the list stays manageable give a compact structure.\[1\] A two-page specification for the module: (1) the need, in the user's words; (2) who uses it and who decides; (3) example table(s) with inputs and expected outputs; (4) what must not change; (5) what is out of scope for version one.

**Evidence on practices that lower rework.** Direct, quantified evidence was not found. The often-repeated claim that most defects originate in requirements appears in the Ricca paper's introduction as a secondary citation ("on average 85%" estimated),\[2\] and its source was not opened; treat it as unverified.

**What-we-believe verdicts covered here:** "Examples with real numbers…" — partly supported (above).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Discovery questions, user needs, example tables | The same on both | The same on both | Same | Same; company data in example tables may need anonymising under company policy (policy itself not researched) |
| Writing the 1–2 page spec (Markdown) | The same on both | The same on both | Same | Same; storage location may be dictated by IT (not researched) |
| Observation sessions | The same on both | The same on both | Same | Requires manager consent and may involve personal data; specific rules not found |

### 4.2 Reading an old workbook

**Bottom line:** assume errors exist, map the workbook mechanically before reading it by eye, and prove the replacement by recomputing the same inputs and reconciling outputs line by line, recording each difference as bug, rule or wish.

**Measured error rates and their sources.** Panko's 2015 EuSpRIG paper is the most current primary summary opened:
- Field evidence: six intensive inspection studies (Hicks, Coopers & Lybrand, KPMG, Lukasic, Butler, Lawrence & Lee; 1995–2001) covering 85 spreadsheets found errors in 94% overall; most inspections were done by commercial audit firms, which implies selection of spreadsheets that someone already worried about.\[3\] Only two studies reported cell error rates (1.2%; 2.2% and 2.5%).\[5\]\[6\]
- Lab evidence: 14 development experiments with 967 participants working alone averaged a 3.9% cell error rate; in one experiment 45% of errors were logic, 23% mechanical and 31% omissions.\[3\]\[5\]\[6\]
- Detection: nine inspection experiments with over 1,000 participants averaged 60% detection; in one study three of 14 seeded errors were found by fewer than 10% of inspectors.\[5\]
- Scale: the Enron corpus (Hermans & Murphy-Hill 2015) holds 9,120 spreadsheets with formulas and over 20 million formula cells, which is why per-cell rates translate into a high chance of at least one wrong bottom-line figure. That chance is Panko's model calculation (his Figure 1), not a measurement.\[5\]\[6\]
- The Enron paper's own headline, per its TU Delft repository copy (seen as a search result, not fetched), is that 2,205 spreadsheets — 24% of those with formulas, 14% of all spreadsheets — contained at least one Excel error value such as #REF!, with 1,662,340 erroneous formulas; this counts only visible error values, a lower bound.

Verdict on "Most large working spreadsheets hold at least one error, though the well-known 88% figure comes from small samples": **confirmed in substance, corrected in detail** (see C4). The samples are small, old (1995–2001) and auditor-selected; no recent large random audit was found.

**Tools and steps to map formulas, links, macros, hidden sheets and overrides.**
1. Inventory first. On Windows with Microsoft 365 Apps for enterprise (or equivalent, per Microsoft), enable the Inquire COM add-in (File > Options > Add-Ins > COM Add-ins) and run Inquire > Workbook Analysis. Its report categories are Summary, Workbook, Formulas, Cells, Ranges and Warnings; Microsoft's example shows it counting formulas, hidden sheets, linked workbooks, external data connections, array formulas and error formulas, and it exports to a workbook for documentation. It cannot process a sheet whose used range exceeds 100 million cells. If the add-in is missing, the edition lacks it or an administrator has removed it.\[8\]
2. Compare versions. Microsoft's Inquire family also includes Compare Files and Spreadsheet Compare (linked from the same page; not opened in this run).\[8\]
3. On Linux, and on Windows without an enterprise licence, there is no equivalent Microsoft tool. A scripted inventory (for example, Python reading the .xlsx package to list sheets with visibility state, defined names, external links, VBA presence and formula cells) is the portable route; no specific library documentation was opened in this run, so versions and exact calls are under "Not found".
4. Hand-typed overrides. Panko's error taxonomy (omissions and logic errors dominate) supports looking specifically for constants typed into ranges that otherwise hold formulas;\[5\]\[6\] no tool documentation for "override detection" was opened.

**Telling a rule from a habit and a bug from a wish.** No study was found that tests a method for this. The module's recommended procedure, stated as guidance: for every difference found during reconciliation, ask the named decider to classify it as (a) bug in the old sheet (new tool should differ), (b) business rule (new tool must match), (c) habit (can be dropped), or (d) wish (new requirement, goes to backlog); record the classification and the decider's name. Verdict on "A workbook's hidden rules live in its exceptions: colors, comments and one person's memory": **lacks evidence** — plausible and consistent with the high omission-error share, but no study measured where undocumented rules live.

**Proof that the new program gives the same numbers, or a better one.** Panko 2015 argues the main response to spreadsheet error must be far more testing, and that software code-inspection methods carry over; his Table 2 includes Lukasic (1998), who rebuilt two spreadsheets in a financial modelling language and found errors in both.\[5\] That is the closest published analogue to "run old and new on the same data". The recommended evidence pack: the same input snapshot; outputs from both; a line-by-line difference report; each difference classified and signed off as above. Verdict on "Running the old and new side by side finds more than any review": **overstated** (C6) — strong indirect support, no direct comparison.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Spreadsheet Inquire / Workbook Analysis | Only in Microsoft 365 Apps for enterprise and equivalent editions\[7\]\[8\] | Not available; use a scripted inventory | Not in consumer editions per Microsoft's wording (consumer SKUs not individually confirmed) | Available only if licensed and not disabled by IT |
| Scripted inventory of .xlsx | Works (runtime availability depends on IT allowing Python) | Works | Admin rights let you install a runtime | Installing interpreters or packages may be blocked; not researched per policy |
| Running VBA macros to understand them | Excel only; macro policy set by IT on managed PCs (not researched in detail) | LibreOffice runs some VBA; fidelity not researched | Your choice | Often blocked by policy; not researched |
| Reconciliation method (same inputs, diff outputs) | The same on both | The same on both | Same | Same; copies of company data must stay where policy allows (not researched) |
| Office 2021 to open the old workbook | Unsupported since 13 Oct 2026\[24\] | N/A | Upgrade or accept risk | Unsupported; IT should have migrated |

### 4.3 Whether and how small

**Bottom line:** decide with an explicit five-year cost comparison, build the smallest version that replaces one painful output end to end, and estimate in ranges deliberately wider than feels comfortable; do not use CHAOS rates or the 100× curve to justify the decision.

**Keep, fix, buy, low-code or build.** No primary study of this decision for small companies was found. What the sources do support:
- Keeping the sheet carries a measurable error risk that grows with size and cascade length (Panko),\[5\] so "keep" should usually mean "keep and test".
- Low-code licences scale with users, not apps. Microsoft's December 2026 Power Platform Licensing Guide (vendor) states pricing is per month and billed annually, and lists Power Apps Premium as a per-user licence for unlimited apps;\[21\] the per-user dollar figure sits in a table not reached in the opened excerpt. Microsoft's Licensing News post "New pricing for Power Apps Premium" (9 September 2026) gives $20 per user per month before and $22 from 1 January 2027, with the 2,000-seat plan moving from $12 to $14, and says existing subscriptions keep their current price through the end of their term (vendor; figures read from the search result of that Microsoft page, whose body did not render when opened).
- For a five-year total cost, the module should list, per option: licences × users × 60 months; build hours; one person's ongoing support hours per month; data migration; training; and the cost of an error (from the error rates above). No published small-company TCO model was found, so the template is guidance, not evidence. Verdict on "A spreadsheet is the right tool until several people edit it at once, history matters, or a wrong number costs real money": **lacks evidence** — a reasonable heuristic; no source tests these thresholds.

**Choosing the first version.** No study was found. Guidance: pick one output that a named person depends on, reproduce it from the same inputs, and run it alongside the sheet (4.4).

**Estimating with ranges, and accuracy.**
- Jørgensen's 2007 review of 16 studies found expert judgement more accurate than formal models in 10; models did better when calibrated to the organisation, and combinations matched the best single method.\[13\]\[28\]
- The same paper reports average overruns of 30–40% and that 90% intervals contained the actual 60–70% of the time.\[12\]\[13\] The practical rule for the module: ask for a range, then check it against the record of your own past estimates; if fewer than nine in ten past actuals fell inside your "90%" ranges, widen.
- Verdict on "Estimates by comparison with past work beat ones built up from parts, and ranges beat single numbers": **corrected** (C1, C2).
- The CHAOS figures and the cost-of-change curve are often used to argue for bigger up-front requirements work; both are weak (Facts 6–10).\[10\]\[11\] Verdict on "The Standish CHAOS failure rates and the '100 times dearer to fix later' curve have weak evidence": **confirmed**, with the nuance in C5.

**Work done with AI agents.** METR's 2025 RCT is the only randomised measurement opened: experienced maintainers in their own large repositories took 19% longer with AI allowed, forecast a 24% speed-up beforehand and still believed in a 20% speed-up afterwards. METR's own page lists claims it does not support (it does not show AI fails to speed up most developers) and now marks the result out of date, pointing to its 24 February 2026 update ("We are Changing our Developer Productivity Experiment Design": 57 developers, 143 repositories, 800+ tasks), which estimated a change in task time of −18% (CI −38% to +9%; negative means faster) for returning developers and −4% (CI −15% to +9%) for new ones, but which METR itself describes as an unreliable signal because of selection effects, while saying developers are likely more sped up by AI tools now (update read via the enrichment pass, not opened in this run). For estimation, the robust lesson is about perception: self-reported AI speed-ups were badly miscalibrated, so estimates for AI-assisted work should be checked against measured actuals, not felt speed.

**When to stop.** No primary source found. Guidance: stop or shrink when the reconciliation backlog of "rule" differences stops falling, or when the five-year cost of the build exceeds that of keeping and testing the sheet.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Five-year cost template | The same on both | The same on both | Personal licences may be free only for personal use (check each tool) | Company licences, IT approval and data rules add cost (not quantified) |
| Power Apps (low-code) | Runs in browser; Windows apps available (not researched) | Browser only (not researched) | Free Developer Plan is non-production (secondary)\[29\] | Needs Microsoft tenant and per-user licences (vendor) |
| Estimation method (ranges calibrated to past actuals) | The same on both | The same on both | Same | Same |

### 4.4 Changing over

**Bottom line:** run old and new in parallel on the same inputs for a defined period with written exit criteria, migrate data with reconciled counts and totals, keep the sheet's fast paths (paste, bulk edit) in version one, and hand the agent the same one-to-two-page spec you would give a person.

**Parallel running and cutover.** The US Federal Student Aid Data Migration Roadmap Guidance (v3.2, 2019) treats parallel operation as its own planned task with a plan and exit report, alongside data quality, archival and test plans.\[25\] The module should require: a parallel-run plan (duration, which outputs are compared, who signs off), and a cutover only when the agreed outputs match or every difference is classified (4.2). No study measuring the optimal length of a parallel run was found.

**Moving old data.** The same guidance includes data profiling, a data quality plan and an archival strategy;\[25\] the module should require reconciling row counts and control totals between the old sheet and the new store before cutover.

**Keeping the sheet's good parts; what brings people back.** No primary study was found on why users return to spreadsheets after a replacement. Guidance only: version one should accept pasted ranges, allow quick inline edits and bulk changes, and export back to a spreadsheet, because these are what the sheet did well; record every case where someone keeps a side copy, as a requirement signal.

**Support by one person and handing over.** No primary source found specific to small companies. Guidance: keep the two-page spec, the reconciliation record and the decisions log in the repository; these double as the handover pack.

**Specifications as input to AI coding agents.**

What holds for all of them: each major tool reads a project instruction file from the repository and several provide a mode that plans before editing; none of the vendor pages opened claims a measured accuracy benefit.

| Tool | Instruction file | Plan/spec feature | Evidence opened |
|---|---|---|---|
| Claude Code | CLAUDE.md at managed, user, project and local scopes; read each session; can read AGENTS.md | Plan mode (page not opened) | code.claude.com memory page\[18\] |
| OpenAI Codex | AGENTS.md | Approval/plan modes (page not opened) | developers.openai.com AGENTS.md page (body text not rendered)\[16\] |
| Gemini CLI | GEMINI.md (renameable, per search snippet) | Plan mode as read-only approval mode (snippet only) | Not opened\[20\]\[30\] |
| GitHub Copilot | Repository custom instructions | Coding agent / plan agent | Not opened |
| Cursor | Rules | Plan Mode (snippet only) | Not opened\[19\]\[31\] |
| Kiro | Specs (requirements, design, tasks per snippet) | Spec-driven workflow is the product's core | kiro.dev specs page\[17\] |
| GitHub Spec Kit (works with many agents) | Constitution and spec files | /speckit commands turning spec into plan, tasks, code\[32\] | Releases page opened but list not rendered |
| Local models (e.g. Aider with Ollama) | Conventions file, loaded explicitly | No dedicated plan mode found | aider.chat conventions page\[33\] |

Measured results: METR's RCT (4.3) is the only randomised measurement opened, and it concerns AI assistance in general, not specifications. Preprints that test specification explicitness or spec formats for agents were identified but not opened (Not found).\[34\]\[35\] Verdict on "AI coding agents build the wrong thing faster when the request is vague, and a short written specification helps": **corrected** (C3) for "faster"; "a short spec helps" is **plausible but unproven** in the sources opened.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Parallel run and reconciliation | The same on both | The same on both | Same | Same; may need IT to host both systems |
| Agent instruction files (Markdown in repo) | The same on both | The same on both | Same | Some agents or cloud models may be prohibited by company AI policy (not researched) |
| Spec Kit scripts | Snippet indicates PowerShell 7 required for scripts; unverified\[36\] | Bash (unverified) | Install needs Python and uv (secondary)\[32\] | Installing uv/Python tools may be blocked\[36\] |
| Local models | Possible; GPU and admin rights affect it (not researched) | Possible (not researched) | Usually feasible | Keeps company data on device, but installation may be blocked |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Excel Spreadsheet Inquire | Map formulas, hidden sheets, links, errors; compare files | Ships with Microsoft 365 Apps for enterprise (no separate version) | not found | File > Options > Add-Ins > COM Add-ins > Inquire\[8\]\[37\] | Not available | Proprietary; requires enterprise-class licence, not free | support.microsoft.com Inquire page |
| Office LTSC 2021 / Office 2021 (Excel 2021) | Opening legacy workbooks | n/a | 2021 | n/a | n/a | Proprietary; **support ended 13 Oct 2026**\[9\]\[24\] | support.microsoft.com Office 2021 page |
| LibreOffice Calc | Open and inspect workbooks on both systems | 26.8 branch; point release 26.8.3 (12 Nov 2026) or 26.8.4 (22 Dec 2026) — contested between secondary sources | 26 Aug 2026 (26.8)\[38\]\[39\] | not verified | not verified (distribution packages or Flatpak; not checked) | MPL-2.0 (not verified on page); free for work | endoflife.date (table not rendered on open), Wikipedia (secondary) |
| GitHub Spec Kit (specify-cli) | Spec-driven workflow for coding agents | 1.5.1 per search results (not confirmed on opened page) | 15 Dec 2026 (search result) | uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX (snippet, unverified) | same (unverified) | MIT (secondary); free for work\[32\]\[40\]\[41\] | github.com/github/spec-kit/releases\[36\]\[42\] |
| Claude Code | Coding agent; CLAUDE.md, plan mode | not found | not found | not found | not found | Proprietary; paid plans (not researched) | code.claude.com |
| OpenAI Codex | Coding agent; AGENTS.md | not found | not found | not found | not found | not found | developers.openai.com |
| Kiro | Spec-driven agentic IDE | IDE 1.x (exact not found) | not found | not found | not found | not found | kiro.dev\[17\] |
| Aider | Terminal coding agent usable with local models | not found | not found | not found | not found | Apache-2.0 (not verified on page) | aider.chat |
| Power Apps | Low-code alternative | Service | n/a | Browser | Browser | Proprietary; per-user licence (vendor); free Developer Plan is non-production (secondary)\[21\]\[29\] | Power Platform Licensing Guide Dec 2026 |

## 6. Changing in the next 12 months

- **Office 2021 / Office LTSC 2021**: end of support passed on 13 October 2026\[9\]\[24\] (already past; flag any company PC still on it).
- **LibreOffice 26.8**: security support reported to end 13 June 2027\[38\]\[43\] (within 12 months; from endoflife.date search result, table not rendered on open). A 27.2 beta appeared 15 December 2026 per secondary sources,\[39\] implying a 27.2 release within about six months — unverified.
- **Power Apps Premium price**: Microsoft's Licensing News post "New pricing for Power Apps Premium" (9 September 2026) lists a rise from $20 to $22 per user per month from 1 January 2027 (2,000-seat plan $12 to $14), with existing subscriptions keeping their price until term end (vendor; figures from the search result of that Microsoft page, body not rendered on open).
- **Spec Kit**: very frequent releases (two minor versions within a week in December 2026 per secondary sources) and a reported move to require PowerShell 7 for scripts\[36\]\[40\] — treat command syntax in the module as volatile and pin versions.\[36\]
- **METR**: has marked its 2025 RCT out of date; its 24 February 2026 update reports estimates it calls an unreliable signal, so check it before citing any AI-productivity number.
- Windows 10, Microsoft 365 Apps channel changes and agent-tool deprecations: not researched in this run.

## 7. Common mistakes

| Mistake | Why it is wrong | Source |
|---|---|---|
| Citing "only 16% of IT projects succeed" (CHAOS 1994) or later CHAOS rates as fact | Definitions measure forecast accuracy, are one-sided, and did not match 1,211 real projects | Eveleens & Verhoef 2010\[10\] |
| Presenting the 1:10:100 or 100× cost-of-late-fixes curve as a law | Evidence is sparse and old; 171-project test found no effect; small projects were flatter even in Boehm's era | Menzies et al. 2016/2017\[11\] |
| "88% of spreadsheets have 1% or more errors" | Conflates the share of spreadsheets with at least one error and the cell error rate; Panko's current figure is 94% of 85 audited spreadsheets, and cell rates are about 1–5%\[5\] | Panko 2015\[3\]\[44\] |
| Treating the 88%/94% figures as rates for all spreadsheets | Samples were small, mostly commercial audits of spreadsheets chosen for review, 1995–2001\[5\] | Panko 2015, Table 2\[3\] |
| Writing user stories before user needs, or treating a requested feature as the need | GOV.UK separates stable user needs from feature-level stories and asks for evidence, not assumptions\[1\] | GOV.UK Service Manual |
| Believing a range is automatically safe | Expert 90% ranges hit only 60–70%\[13\] | Jørgensen 2007\[12\] |
| Saying "analogy beats bottom-up" on the authority of Jørgensen | The review compares expert judgement with formal models\[13\] | Jørgensen 2007\[13\] |
| Stating "AI makes developers 19% slower" as a general truth, or the reverse | One setting, 16 developers, early-2025 tools, now marked out of date by its authors\[14\] | METR 2025 |
| Assuming every Excel has Inquire | Only Excel for Windows in enterprise-class editions; IT can disable it\[8\] | Microsoft Support |
| Presenting one agent's feature (e.g. a plan mode) as universal | Instruction files are near-universal; plan/spec modes differ by tool and some were not verifiable | Section 4.4 table |

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Panko 2015, EuSpRIG (arXiv 1602.02601) | © 2015 EuSpRIG and author; arXiv distribution licence | Yes, brief | Yes | No code | Author, title, EuSpRIG 2015, arXiv ID |
| Menzies, Nichols, Shull, Layman (arXiv 1609.04886) | arXiv distribution licence (specific licence not checked) | Yes, brief | Yes | No code | Authors, title, EMSE 2017, arXiv ID |
| Eveleens & Verhoef, VU research portal abstract | © 2010 IEEE | Yes, brief | Yes | No code | Authors, IEEE Software 27(1) 2010 |
| Jørgensen 2007, Simula preprint | Author copyright (licence not stated) | Yes, brief | Yes | No code | Author, title, Int. J. Forecasting 2007 |
| METR blog 2025 | not found | Yes, brief (fair quotation) | Yes | No code | METR, title, 10 Jul 2025 |
| GOV.UK Service Manual | Open Government Licence v3.0 (standard GOV.UK terms; footer not seen in extract) | Yes | Yes | n/a | "Contains public sector information licensed under the OGL v3.0" |
| NaPiRE, Méndez Fernández et al. (arXiv 1611.10288) | arXiv distribution licence (not checked) | Yes, brief | Yes | No code | Authors, EMSE 22, 2017 |
| Ricca et al., IWPSE 2007 PDF | © 2007 ACM (notice on page) | Yes, brief | Yes | No code | Authors, IWPSE 2007 |
| Microsoft Support (Inquire; Office 2021) | Microsoft copyright | Yes, brief | Yes | No code | Microsoft Support, page title, date |
| Power Platform Licensing Guide Dec 2026 | Microsoft copyright | Yes, brief | Yes | n/a | Microsoft, guide title, Dec 2026 |
| US FSA Data Migration Roadmap Guidance | US federal work; likely public domain (not confirmed on page) | Yes | Yes | n/a | US Dept. of Education FSA, v3.2, 2019 |
| Claude Code docs | Anthropic copyright (licence not checked) | Yes, brief | Yes | not checked | Anthropic, page title |
| OpenAI Codex docs | OpenAI copyright (licence not checked) | Yes, brief | Yes | not checked | OpenAI, page title |
| Kiro docs | AWS copyright (licence not checked) | Yes, brief | Yes | not checked | Kiro, page title |
| Aider docs | not verified | Yes, brief | Yes | not checked | Aider, page title |

## 9. Not found, contested, not covered

**Quotation convention.** Each quote in this report is copied verbatim from the opened page, kept under 15 words, and limited to one per source; other facts from the same source are paraphrased with a section or table pointer.

**Pages that refused or did not render:**
- panko.shidler.hawaii.edu "What We Know About Spreadsheet Errors" — robots.txt could not be read; wanted the 88% of 113 field-audit figure and its table.
- dl.acm.org Hermans & Murphy-Hill 2015 — bot detection; wanted the 24% Excel-error figure.
- github.com/github/spec-kit/releases — opened, but release list not rendered; wanted the current version and date.
- endoflife.date/libreoffice — opened, table not rendered; wanted current branch and end-of-life dates.
- Gemini CLI, GitHub Copilot, Cursor docs; Claude Code plan-mode page; Codex approval modes — not opened (subagent budget); wanted feature quotes and versions.
- Power Platform Licensing Guide pricing table — not reached in the opened excerpt; wanted the per-user figure.

**Not found:** a study comparing parallel running with review; a study locating undocumented spreadsheet rules; any measured test of "rule vs habit" classification; small-company five-year TCO data; a study of why users return to spreadsheets; peer-reviewed evidence that written specs improve AI-agent correctness (four arXiv preprints were identified but not opened: 2611.20195, 2608.21747, 2609.00568, 2604.24712); the exact NaPiRE share for incomplete/hidden requirements; the source behind "85% of defects originate in requirements"; versions and release dates for Claude Code, Codex, Gemini CLI, Copilot, Cursor, Kiro, Aider; Python spreadsheet-library versions; Microsoft 365 Apps current build; install commands verified on Windows 11 and Linux.

**Contested:** LibreOffice's latest point release (26.8.3 on 12 Nov 2026 per endoflife.date search result versus 26.8.4 on 22 Dec 2026 per Wikipedia; both secondary and not opened).\[38\]\[39\] The delayed-issue effect (Boehm-era data and NASA/Toshiba/IBM reports versus Menzies et al.'s 171 projects; both sides in arXiv 1609.04886).\[11\]

**Not covered:** company-policy specifics (Intune/Group Policy for macros, AI-tool approval), Windows Home versus Pro/Enterprise differences beyond Inquire, immutable Linux (Bazzite) installation paths, Digital.gov guidance, ISO/IEEE free requirements pages, published postmortems.

**Header note:** the brief names the repository Samscreen/claude-code-skills but prescribes the first line as rmccann-hub/claude-code-skills; the prescribed line was kept verbatim — the receiving session should confirm which repository is correct.

## Sources

1. [Learning about users and their needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)
2. <https://profs.scienze.univr.it/~ceccato/papers/2007/iwpse2007.pdf>
3. [When the Spreadsheet Is the System: Modernizing Excel-Run Business Processes](https://keyholesoftware.com/spreadsheet-modernization/)
4. [What We Know About Spreadsheet Errors](https://www.irma-international.org/viewtitle/55750/?isxn=9781466638358)
5. <https://arxiv.org/pdf/1602.02601>
6. [Eusprig](https://eusprig.org/wp-content/uploads/1602.02601.pdf)
7. [How to Review Excel Workbook Integrity with Inquire Analysis](https://www.wps.com/office-quick-solution/office-app-problems/how-to-review-excel-workbook-integrity-with-inquire-analysis/)
8. [Analyze a workbook with Spreadsheet Inquire | Microsoft Support](https://support.microsoft.com/en-us/excel/analyze-a-workbook-with-spreadsheet-inquire)
9. [Office 2021 End of Support: LTSC 2024 or Microsoft 365 Apps?](https://i3solutions.com/answers/office-2021-ltsc-end-of-support/)
10. <https://research.vu.nl/en/publications/the-rise-and-fall-of-the-chaos-report-figures/>
11. <https://arxiv.org/pdf/1609.04886>
12. [Forecasting of software development work effort: Evidence on expert judgement and formal models - ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S016920700700074X)
13. [1 Forecasting of Software Development Work Effort:](https://cms.simula.no/sites/default/files/publications/Jorgensen.2007.2.pdf)
14. [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
15. [Specifying coding conventions](https://aider.chat/docs/usage/conventions.html)
16. [Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
17. [Specs - Features - Docs - Kiro](https://kiro.dev/docs/specs/)
18. <https://code.claude.com/docs/en/memory>
19. [Plan mode](https://cursor.com/help/ai-features/plan-mode)
20. [gemini-cli/docs/cli/configuration.md at 5c4c833ddde197e19ec192896710f6b4c8e178d7 · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/blob/5c4c833ddde197e19ec192896710f6b4c8e178d7/docs/cli/configuration.md)
21. <https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf>
22. [1 A Review of Studies on Expert Estimation of Software Development Effort M.](https://cms.simula.no/sites/default/files/publications/SE.4.Joergensen.2004.c.pdf)
23. [Naming the Pain in Requirements Engineering: Contemporary Problems, Causes, and Effects in Practice](https://arxiv.org/abs/1611.10288)
24. [End of support for Office 2021](https://support.microsoft.com/en-us/office/system-requirements/end-of-support-for-office-2021)
25. [Data Migration Roadmap Guidance](https://studentaid.gov/sites/default/files/fsawg/static/gw/docs/ciolibrary/Data_Migration_Roadmap_Guidance.pdf)
26. [Using acceptance tests as a support for clarifying requirements: A series of experiments: Information and Software Technology: Vol 51, No 2](https://dl.acm.org/doi/10.1016/j.infsof.2008.01.007)
27. [(PDF) On the effectiveness of screen mockups in requirements engineering: results from an internal replication](https://www.academia.edu/19900485/On_the_effectiveness_of_screen_mockups_in_requirements_engineering_results_from_an_internal_replication)
28. [\[PDF\] A review of studies on expert estimation of software development effort](https://www.semanticscholar.org/paper/A-review-of-studies-on-expert-estimation-of-effort-J%C3%B8rgensen/1ba2b2a382e2593d4ec3dab39e61d47123afc37b)
29. [PowerApps Pricing 2026: Plans, Real Costs and Hidden Fees](https://www.superblocks.com/blog/powerapps-pricing)
30. [gemini-cli/docs/reference/configuration.md at main · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md)
31. [Cursor Plan Mode Explained: What It Does and Where the Docs Are Silent (2026)](https://www.alexdunlop.com/writing/cursor-plan-mode-explained)
32. [GitHub Spec Kit: What It Is, Commands and Workflow](https://qa.tech/blog/github-spec-kit)
33. [Pin Your Conventions File Into Every Aider Session (2026 Guide)](https://www.memorylake.ai/en/blogs/pin-conventions-into-aider)
34. [How Specification Explicitness Shapes Failure in LLM-Generated Code Elmira](https://arxiv.org/pdf/2611.20195v1)
35. [Architecture as Capability Equalizerfor Coding Agents](https://arxiv.org/html/2608.21747v1)
36. [Releases · github/spec-kit · GitHub](https://github.com/github/spec-kit/releases)
37. [Excel Add-ins - Inquire](https://bettersolutions.com/excel/add-ins/inquire.htm)
38. [LibreOffice](https://endoflife.date/libreoffice)
39. [LibreOffice Calc](https://en.wikipedia.org/wiki/LibreOffice_Calc)
40. [GitHub Spec Kit Explained: Commands and Checks](https://agileailabs.com/github-spec-kit-explained.html)
41. [GitHub Spec Kit: Spec-Driven Development Guide](https://www.su8.codes/blog/github-spec-kit)
42. [Release Spec Kit - 1.0.12 · github/spec-kit · GitHub](https://github.com/github/spec-kit/releases/tag/v1.0.12)
43. [LibreOffice end of life & support dates · OpenAdvisories](https://www.openadvisories.org/eol/libreoffice)
44. [Blog Cassotis I 88% of the Excel spreadsheets have errors](https://www.cassotis.com/insights/88-of-the-excel-spreadsheets-have-errors)
