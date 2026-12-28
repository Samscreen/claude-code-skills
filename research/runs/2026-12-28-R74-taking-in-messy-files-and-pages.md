# Verification: R74 taking in messy files and pages (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `data-intake`. The table has 31 rows: 21 verified, 4 contradicted
or incomplete, 5 found while checking, and 1 for what wasn't used or couldn't be checked. "Our run"
is Linux with Python 3.13, pandas 3.1.2, Polars 2.2.0, DuckDB 2.0.1, openpyxl 3.1.5, python-calamine
0.11.0 and RapidFuzz 4.0.1. Nothing was run on Windows or in Excel itself.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| Excel can turn off four automatic conversions, in Microsoft 365 and Excel 2024 | verified | Microsoft Support |
| Excel keeps 15 digits and holds 1,048,576 rows | verified; not a fact row | Microsoft Support |
| The 1900 and 1904 date systems differ by 1,462 days (the report: not found) | verified at the source; 2026-03-04 is 46085 in 1900 and 44623 in 1904 | support.microsoft.com, date systems; our run |
| openpyxl doesn't guard against entity attacks without defusedxml | verified; in our run Expat 2.9.0's own limit also stopped the bomb without it | openpyxl docs; our run |
| openpyxl's read-only mode trusts the sheet's stated size | verified: 1 of 2 rows came back until `reset_dimensions()` | openpyxl docs; our run |
| pandas with `dtype=str` still makes NA and null missing | verified | pandas docs; our run |
| DuckDB's `all_varchar` (the report had version 1.5's page) | verified for 2.0 | DuckDB 2.0 docs |
| LibreOffice's CSV import drops leading zeros and long digits | verified: 00123 became 123, 12E5 became 1200000; `3-4` and `3-MAR` stayed text | our run |
| calamine returns empty for errors, uncalculated formulas and empty cells alike | verified | our run |
| calamine is far quicker than openpyxl | verified: a million rows in 1.1 s against 13.7 s; not in the module | our run |
| Matching scores mislead on part numbers | verified: 12-3456-A against 12-3457-A scored 89, against 123456A 88 | our run |
| Pairs near the line need a person's review | verified | Murray, arXiv 1603.07816 |
| Table extraction study, 86,000 pages | verified in the abstract; Camelot about 0.20 | arXiv, Soric and others |
| Rule-based table tools are beaten by vision models | contradicted in part: the paper says rule-based tools compete with, and beat, them on one set. The module is softened | same paper, body |
| Invoice reading 87.46, 96.50 and 92.71% | verified; the arithmetic (one field in 8 to 28 wrong) is ours | arXiv, Berghaus and others |
| The best model's commonest error was altered values | verified; not used | Horn and Keuper |
| robots.txt isn't authorization; 4xx may be read as no limits, 5xx as disallow | verified | RFC 9309 |
| hiQ v. LinkedIn: public pages likely aren't "without authorization" | verified, a preliminary injunction | Ninth Circuit opinion, 2022 |
| hiQ settles the question of scraping | contradicted by omission: in 2022 the district court read LinkedIn's terms to prohibit it. The $500,000 judgment is from a secondary source, so it isn't in the module | N.D. Cal. order, 2022 |
| GDPR Article 14 covers personal data collected elsewhere | verified | gdpr-info.eu |
| The report's own loading script works (it said never run) | contradicted: its test passes, but it loads `Infinity`, `1E+5` and `1_000` as prices, drops an extra column silently, and an open quote swallowed 3 rows with none held | our run |
| "Quarantine duplicates" | contradicted by its own code, which loads the first of the two. The module holds both | our run |
| pypdf's version "contested" | verified: 7.4.2, 2026-12-19, BSD-3-Clause | PyPI |
| Licenses: PyMuPDF AGPL, Splink MIT, calamine MIT | verified | PyPI |
| Versions of 15 packages | verified, but docling is 2.159.2, not 2.159.1; versions aren't in the module | PyPI |
| Missing: an extra value in every row shifts pandas' columns with no error | found while checking | our run |
| Missing: a repeated header becomes `a.1` in pandas, and `csv` keeps the last | found while checking | our run |
| Missing: an uncalculated formula reads as `None` | found while checking | our run |
| Missing: loading the same file saved again | found while checking: values don't change; the same bytes are refused | our run |
| Missing: undoing a load | found while checking: deleting one load brings back the earlier price | our run |
| Meta v. Bright Data, the Dutch regulator, OLG Hamburg, the EDPB draft, Tesseract, Excel's build number, file locks | couldn't be checked, or not opened; not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R74 · FORM: research-result v1
Save as: R74-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R74: Taking in data from people's files, PDFs and web pages without letting errors through

Bottom line: treat every incoming file as untrusted text, declare a written contract for it, and check it at row and file level before it touches a table. Three of the eight beliefs need correcting: reading "everything as text" in pandas does not stop missing-value guessing; rule-based PDF table extraction is not reliable, even on PDFs made by software; and Excel's conversions can now be switched off in recent builds, though they remain on by default.

**TL;DR**
- **Spreadsheets/CSV:** In pandas 3.1.2, `dtype=str` alone still turns "NA", "null", "None" and empty cells into missing values; you also need `keep_default_na=False` (or `na_filter=False`). Excel still strips leading zeros and makes dates by default. Microsoft 365 and Excel 2024 have an Automatic Data Conversion setting to turn this off, but you can't count on every company PC having it.
- **PDFs and models:** Published benchmarks show rule-based libraries (Camelot, pdfplumber) score poorly on varied tables, model-based tools (Docling) do better, and even the best vision models still alter values. Any number taken from a PDF or a model must pass sums, known-list and range checks, or go to a person.
- **Web and matching:** In the US, scraping public, logged-out pages is unlikely to breach the CFAA (hiQ v. LinkedIn, 2022) or Meta's terms (Meta v. Bright Data, 2024). In the EU, GDPR still applies to public personal data, and copyright opt-outs must be machine-readable. Match records with explicit upper and lower thresholds and send the middle band to a person.

## 1. Summary

- pandas is now on the 3.x line (3.0.0 on 21 January 2026; 3.1.2 on 30 November 2026).\[1\]\[2\] Text columns now get a dedicated `str` dtype by default and Copy-on-Write is always on, so old answers about `object` dtype are out of date.\[3\]
- pandas' docs say plainly that setting a dtype "does not change how missing values are parsed".\[4\] Safe text read: `dtype=str, keep_default_na=False, na_values=[]` (or `na_filter=False`), plus `encoding=` and `on_bad_lines="error"`, which is already the default.
- Polars: `infer_schema=False` reads every column as String.\[5\]\[6\] DuckDB has an equivalent all-text mode for CSV: `all_varchar`, which DuckDB's CSV import docs describe as "Skip type detection and assume all columns are of type VARCHAR" (checked on the 1.5 docs page, not 2.0).
- openpyxl does not calculate formulas. `data_only=True` returns only the value Excel last saved, and `None` when no spreadsheet program has saved one.\[7\]\[8\]\[9\]
- Excel keeps 15 significant digits and 1,048,576 rows per sheet: Microsoft Support's "Excel specifications and limits" page lists "1,048,576 rows by 16,384 columns" and "Number precision | 15 digits". Long part numbers and big exports get damaged silently.
- In Excel, File > Options > Data > Automatic Data Conversion can stop leading-zero removal and date conversion. Microsoft staff say it exists in Microsoft 365 and Excel 2024; older and some company-managed builds lack it.\[10\]
- DuckDB 2.0 is the current LTS (2.0.1, 20 Nov 2026).\[11\] 1.4 LTS lost support on 17 Nov 2026, and the extended 1.5 line ends in March 2027.\[11\]\[12\]
- PyMuPDF 2.3 (18 Dec 2026) is AGPL or Artifex commercial.\[13\] pdfplumber (MIT) and pypdf (BSD) are permissive.\[13\]\[14\] AGPL is free for internal company use if you honour its terms; the trouble comes when you ship it or serve it over a network.
- A 2025–26 benchmark (Soric et al., published at KDD '26; 86k pages, 15 methods tested end to end) found rule-based extractors weak on varied tables (Camelot end-to-end TEDS around 0.20 on PubTables, a figure still unverified on the opened page) and Docling much stronger, but no tool perfect.
- Vision LLMs: in Berghaus et al. (Fraunhofer IAIS, arXiv 2509.04469; 8 models, 3 datasets of 500/1,000/350 documents), "Gemini 2.5 Pro consistently achieved the highest accuracy": 87.46% on scanned receipts, 96.50% on clean invoices and 92.71% on scanned invoices. The top Gemini 3 models still showed "altered values" when checked by hand. Treat model output as a draft.
- RFC 9309: robots.txt rules "are not a form of access authorization".\[15\] They are a request, not a lock, and respecting them is your evidence of good faith.
- US: hiQ v. LinkedIn (9th Cir. 2022) held the CFAA's "without authorization" does not apply to public websites.\[16\]\[17\] Meta v. Bright Data (N.D. Cal. 2024) held Meta's terms did not bar logged-out scraping.\[18\] Contract, copyright and privacy claims remain open.
- EU: GDPR applies to personal data even when public, and the Dutch DPA's 2024 strict view is contested by the European Commission.\[19\]\[20\] Under DSM Directive Art. 4, a German appeal court (OLG Hamburg, 10 Dec 2025) required opt-outs to be machine-readable.\[21\]\[22\]
- Matching: use the Fellegi–Sunter three-way rule (match, review, non-match) with two thresholds. Splink implements it on DuckDB/Spark. Never auto-merge the middle band.\[23\]\[24\]\[25\]
- Loading safely means: hash and archive the original, check, quarantine with a message the sender can act on, upsert in one transaction, record a batch id so the load can be undone, and skip a file whose hash was already loaded.

## 2. Corrections

| Belief | Verdict | Correct fact and source |
|---|---|---|
| Excel turns part numbers into dates and drops leading zeros when a CSV is opened by double-click. | **True by default, out of date as stated** | Microsoft 365 and Excel 2024 have File > Options > Data > Automatic Data Conversion, which can disable these conversions and warn you when a CSV loads. A Microsoft External Staff moderator says the feature "is available in Microsoft 365 and Excel 2024" (https://learn.microsoft.com/en-us/answers/questions/5999945/leading-zero-converting-prompt, 11 Sep 2026; secondary, forum answer). Windows build 2309 or later per Microsoft's Insider blog (page refused to render; search excerpt only). It is per user and per install, so on company PCs IT or the update channel decides whether it exists. Also: 15-digit precision truncates long numeric codes even with the setting (Microsoft Support, "Excel specifications and limits": "Number precision | 15 digits"). |
| pandas guesses types and turns "NA" and empty cells into missing values, so read everything as text first. | **Half right; the remedy is wrong** | Reading as text does not stop NA conversion: "Specifying a `dtype` does not change how missing values are parsed" (pandas 3.1.2 `read_csv`, https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html, read 28 Dec 2026).\[4\] Add `keep_default_na=False` and an explicit `na_values` list, or `na_filter=False`. In pandas 3.x, text columns become `str` dtype, not `object`.\[1\] |
| A row that fails should be set aside and reported, never dropped or guessed. | **Confirmed as practice; needs one addition** | No primary standard found that states it. Addition: some failures are file-level (wrong columns, totals off, row count collapsed), and then the whole file must be rejected, not just rows. |
| Loading the same file twice must change nothing. | **Confirmed as a design rule** | No external primary source found. The example in Q2 enforces it with a SHA-256 of the file bytes plus key-based upserts. Note that a file with the same content but different bytes (re-saved by Excel) gets a new hash, so key-based upserts are the real guarantee. |
| Tables in a PDF made by software can be read reliably by rules, and scanned ones can't without a person checking. | **Wrong in its first half** | Rule-based tools are unreliable even on born-digital PDFs once layouts vary. Soric et al. report end-to-end TEDS of about 0.20 for Camelot and 0.19–0.22 for pdfplumber on PubTables, against 0.85–0.86 for Docling (arXiv 2511.16134 v2 HTML, search excerpt).\[26\]\[27\] Adhikari & Agarwal found Camelot detection F1 of 0.83 on tenders but 0.02 on patents (arXiv 2410.09871, search excerpt).\[28\] Second half confirmed: scanned tables need checks or review. |
| Vision models read tables well and invent a value now and then, with no sign of which. | **Broadly confirmed, with numbers** | Gemini 2.5 Pro: 87.46% (scanned receipts), 96.50% (clean invoices), 92.71% (scanned invoices) field accuracy (Berghaus et al., arXiv 2509.04469, full PDF read: "Gemini 2.5 Pro consistently achieved the highest accuracy across all three datasets"). Even top Gemini 3 models showed "misaligned spanning cells, altered values" (arXiv 2603.18652, search excerpt). "No sign of which": research probes exist (arXiv 2511.19806, title only) but no vendor feature that flags them reliably was found. Detection must come from your own checks. |
| PyMuPDF is AGPL or paid, and pdfplumber and pypdf are free for work use. | **Confirmed, with a nuance** | PyPI shows "License AGPL" for pymupdf 2.3 (https://pypi.org/project/pymupdf/). \[13\] AGPL is free of charge for work use, but if you distribute the software or offer it over a network you must release your source, or buy Artifex's licence (secondary: apryse.com, parsebridge.com).\[14\]\[29\] pdfplumber is MIT and pypdf BSD (secondary; one third-party site lists pypdf as BSD-2-Clause rather than BSD-3, so check its LICENSE file).\[14\]\[30\] Docling's code is MIT, but its bundled models carry their own licences (secondary).\[31\] |
| Public pages may often be read by a program, but a site's terms, personal data and copyright can still forbid the use. | **Confirmed; sharpened** | US: hiQ, 31 F.4th 1180 (9th Cir. 2022), whose opinion says "the concept of 'without authorization' does not apply to public websites" but also that "even computers and servers hosting public websites may contain areas that require authorization to access" (footnote 17); and Meta v. Bright Data (N.D. Cal., 23 Jan 2024). Logged-in scraping is where terms bite. EU: GDPR applies regardless of publicity; the DSM Art. 4 opt-out must be machine-readable (OLG Hamburg 5 U 104/24, secondary). robots.txt is not access control (RFC 9309). |

## 3. Facts table

"Excerpt" in the quote cell means the sentence came from a search excerpt of that URL, because the page refused to open or the fetch cut off before the sentence. Re-verify those first. Read date for all: 28 Dec 2026 unless the source's own date is given.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | pandas current stable | 3.1.2 | https://pandas.pydata.org/docs/whatsnew/v3.0.0.html | "What's new in 3.1.2 (November 30, 2026)" | 30 Nov 2026\[1\] |
| 2 | pandas 3.0.0 release | 21 Jan 2026 | same | "What's new in 3.0.0 (January 21, 2026)" | 21 Jan 2026\[1\] |
| 3 | pandas 3.0 default text dtype | `str` | https://pandas.pydata.org/community/blog/pandas-3.0.html | "string columns are now inferred as the new str dtype" (excerpt) | 2026\[3\] |
| 4 | dtype does not stop NA parsing | — | https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html | "Specifying a `dtype` does not change how missing values are parsed" | read 28 Dec 2026\[4\] |
| 5 | pandas default NA strings include "NA", "null", "None", "" | list | https://pandas.pydata.org/docs/user_guide/io.html | "'NA', '<NA>', '#NA', 'NULL', 'null', 'NaN'" (excerpt) | read 28 Dec 2026\[32\] |
| 6 | Polars all-text read | `infer_schema=False` | https://polars.io/posts/schema-evolution/ | "turns off schema inference and reads all columns as String" (excerpt) | 30 Apr 2026\[6\] |
| 7 | Polars current | 2.2.0, MIT | https://pypi.org/project/polars/ | "MIT License (Copyright (c) 2025 Ritchie Vink)" (excerpt, via subagent) | 24 Nov 2026\[33\] |
| 8 | DuckDB current LTS | 2.0.1 | https://duckdb.org/2026/11/20/announcing-duckdb-201 | "the first patch release in the 2.0 LTS (Cyanoptera) line" | 20 Nov 2026\[11\] |
| 9 | DuckDB 1.4 LTS end | 17 Nov 2026 (ended) | same | "Community support for DuckDB 1.4 LTS (Andium) ended on November 17, 2026" (excerpt) | 20 Nov 2026\[11\] |
| 10 | DuckDB 2.0 support | to at least Oct 2027; 1.5 to Mar 2027 | https://duckdb.org/2026/10/21/announcing-duckdb-200 | "support until at least October 2027" (excerpt) | 21 Oct 2026\[34\] |
| 11 | openpyxl data_only | cached value only | https://openpyxl.readthedocs.io/en/2.4/usage.html | "the value stored the last time Excel read the sheet" (excerpt; same wording in 3.1 docs per subagent) | read 28 Dec 2026\[7\] |
| 12 | openpyxl current | 3.1.5, MIT | https://libraries.io/pypi/openpyxl | "3.1.5: Jun 28, 2024" (excerpt via subagent; secondary) | 28 Jun 2024\[35\] |
| 13 | Excel conversion settings availability | M365 and Excel 2024 | https://learn.microsoft.com/en-us/answers/questions/5999945/leading-zero-converting-prompt | "is available in Microsoft 365 and Excel 2024" | 11 Sep 2026\[10\] |
| 14 | Excel setting minimum build (Windows) | 2309 (Build 16808.10000) | https://techcommunity.microsoft.com/blog/microsoft365insiderblog/control-data-conversions-in-excel-for-windows-and-mac/4215336 | "Version 2309 (Build 16808.10000) or later" (excerpt; page needs script) | 25 Aug 2024 (modified)\[36\] |
| 15 | Conversions can't be disabled during macros | — | same | "does not support disabling these conversions during macro execution" (excerpt) | 2024\[36\] |
| 16 | Excel row limit / precision | 1,048,576 rows; 15 digits | https://support.microsoft.com/en-us/excel/excel-specifications-and-limits | "1,048,576 rows by 16,384 columns"; "Number precision \| 15 digits" (via enricher) | read 28 Dec 2026 |
| 17 | PyMuPDF current, licence | 2.3, AGPL or commercial | https://pypi.org/project/pymupdf/ | "License AGPL" | 18 Dec 2026\[13\] |
| 18 | PyMuPDF 2.x line start | 2.0 on 19 Oct 2026 | https://packagetrack.dev/pypi/pymupdf | "2.0 19 Oct 2026" (excerpt; secondary) | 2026\[37\] |
| 19 | pdfplumber current | 0.11.11 | https://pypi.org/project/pdfplumber/ | "pdfplumber-0.11.11.tar.gz … Nov 21, 2026" (excerpt via subagent) | 21 Nov 2026\[38\] |
| 20 | pypdf current | 7.4.2 (third-party only) | https://releasealert.dev/pypi/pypdf | "Latest version: 7.4.2, last published: December 19, 2026" (excerpt via subagent; secondary) | 19 Dec 2026\[39\] |
| 21 | Tesseract current | 5.5.6 | https://github.com/tesseract-ocr/tesseract/releases | "5.5.6 Latest" (excerpt via subagent; year inferred) | 19 Dec 2026\[40\] |
| 22 | Docling current | 2.159.1, MIT code | https://docling.org/ | "2.159.1 latest version, released 16 Dec 2026" (excerpt; unofficial site, secondary) | 16 Dec 2026\[41\] |
| 23 | Table-extraction benchmark size | 86k pages; 39k new samples | https://arxiv.org/abs/2511.16134 | "TE remains challenging" | v2 31 Jul 2026\[26\] |
| 24 | Camelot vs Docling end-to-end TEDS (PubTables) | ~0.20 vs ~0.85 | https://arxiv.org/html/2511.16134v2 | "Docling, MonkeyOCR and Mathpix … have yet to achieve perfect TE" (excerpt) | 2026\[42\] |
| 25 | Rule-based detection varies by document type | Camelot F1 0.83 tenders, 0.02 patents | https://arxiv.org/html/2410.09871v1 | "Camelot performed best for Government Tenders" (excerpt) | 2024\[28\] |
| 26 | Invoice LLM accuracy | Gemini 2.5 Pro 87.46 / 96.50 / 92.71% (8 models; 500/1,000/350 documents) | https://arxiv.org/abs/2509.04469 | "native image processing generally outperforms structured approaches" | 29 Aug 2025 |
| 27 | Parser benchmark size | 21 parsers, 451 tables | https://arxiv.org/abs/2603.18652 | "Evaluating 21 contemporary PDF parsers across 100 synthetic documents" | v2 1 Jun 2026\[43\] |
| 28 | Top VLMs still alter values | — | same | "misaligned spanning cells, altered values" (excerpt) | 2026\[43\] |
| 29 | robots.txt is not authorization | RFC 9309 | https://www.rfc-editor.org/rfc/rfc9309.html | "These rules are not a form of access authorization." | Sep 2022\[15\] |
| 30 | CFAA and public websites | 9th Cir. 2022 | https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf | "'without authorization' does not apply to public websites" (via enricher) | 18 Apr 2022 |
| 31 | Meta terms and logged-out scraping | not a breach | https://www.courthousenews.com/federal-judge-rules-against-meta-in-data-scraping-case/ | "could not violate Meta's terms of service if it was not a user" | 23 Jan 2024\[18\] |
| 32 | Dutch DPA strict view contested | EC disagreed | https://www.hoganlovells.com/en/publications/dutch-dpa-issues-guidelines-on-data-scraping_1 | "the EC has invited the Dutch DPA to change its views" | 2024\[19\] |
| 33 | EU TDM opt-out must be machine-readable | OLG Hamburg 5 U 104/24 | https://www.lexology.com/library/detail.aspx?g=c063a211-7d76-43c9-9eb5-4ad8a2f3af6f | "no valid, machine-readable opt-out had been declared" (excerpt; page blocked) | 10 Dec 2025\[22\] |
| 34 | EDPB draft scraping guidelines | 03/2026, consultation to 30 Oct 2026 | https://www.praxikon.com/en/avg/richtsnoeren | "adopted on 7 July 2026 for public consultation" (excerpt; secondary) | 7 Jul 2026\[44\] |
| 35 | Fellegi–Sunter three-way rule | match / review / non-match | https://arxiv.org/pdf/1603.07816 | "Indeterminate pairs are sent out for clerical review." (excerpt) | 2016\[24\] |
| 36 | Python 3.10 end of life | 1 Oct 2026 (reached) | https://peps.python.org/pep-0619/ | "As of 2026-10-01, 3.10 has reached the end-of-life phase" (excerpt via subagent) | 1 Oct 2026\[45\] |

## 4. Findings

### Q1. Spreadsheets and CSV

**Encodings and separators.** Never let a library guess silently. In pandas, pass `encoding=` explicitly. `encoding_errors` defaults to `'strict'`, so a wrong guess fails loudly, which is what you want. `sep=None` sniffs the separator with `csv.Sniffer` and forces the slower Python engine (pandas 3.1.2 `read_csv` page).\[4\] Use sniffing only to propose a contract, never in production. For files from Excel on Windows, try `utf-8-sig` first (it strips a BOM if present), then the contract's declared legacy code page. Which code page Excel uses for "CSV" versus "CSV UTF-8" on each locale was **not verified this run**.

**Dates.** Read dates as text, then parse with an explicit `date_format=` per column. Reject a value that fits two formats (03/04/2026) unless the contract fixes day-first or month-first. Excel serial numbers and the 1900/1904 date systems: **not sourced this run** (see section 9).

**Numbers with units, thousands separators, decimal commas.** Keep the raw text and parse into `Decimal` with a per-column rule (for example, strip "kg" only in a weight column). pandas has `thousands=` and `decimal=` parameters,\[4\] but they apply to the whole file. Reject a mixture of units rather than converting it.

**Leading zeros and long codes.** Read as text in every tool. Excel's 15-digit precision ("Number precision | 15 digits", Microsoft Support, "Excel specifications and limits") means a 16-digit or longer code typed as a number has already lost digits before it reaches you. Detect this by length checks against the contract, because it cannot be repaired.

**Merged cells, hidden rows, formulas without saved values.** openpyxl's `data_only=True` returns "the value stored the last time Excel read the sheet" (openpyxl docs).\[7\]\[46\] A workbook written by a program and never opened in Excel has no cached values, so you get `None` (secondary sources agree).\[8\]\[9\]\[47\]\[48\] Treat `None` in a formula cell as an error, not as an empty cell. In openpyxl, a merged range stores its value only in the top-left cell (secondary: practitioner knowledge, not verified this run). Hidden rows and sheets are still read by every library named here, so the contract must say whether they count. Detecting hidden rows means reading openpyxl's row dimensions (API details **not verified this run**).

**Very large files.** Excel stops at 1,048,576 rows per sheet (Microsoft Support, "Excel specifications and limits": "1,048,576 rows by 16,384 columns"), so a customer "export" of exactly that many rows is probably truncated. Reject it at the file level. For big CSVs, use DuckDB or Polars (streaming or lazy reads) rather than pandas in memory. openpyxl's `read_only=True` streams large workbooks.\[47\]\[49\] python-calamine is a fast read-only reader for xlsx/xls/ods;\[50\] its current version was **not found** this run.

**Files still open in Excel.** On Windows, Excel holds a lock and creates a `~$name.xlsx` owner file. On Linux there is no mandatory lock, but you can read a half-saved file. Rule: copy the file to an intake folder, hash it, and read the copy. Skip any `~$*` file. (Lock behaviour itself was **not sourced this run**.)

**Safe reading, per tool**

- pandas 3.x: `pd.read_csv(p, dtype=str, keep_default_na=False, na_values=[], encoding="utf-8-sig", on_bad_lines="error")`. For Excel: `pd.read_excel(p, dtype=str, keep_default_na=False, na_values=[])`. Engine choice (openpyxl or calamine) changes what you get for dates, so test both.
- Polars 2.x: `pl.read_csv(p, infer_schema=False)` reads all columns as String (polars.io).\[6\]\[51\] Then cast explicitly with `strict=True`.
- DuckDB: read CSV with `all_varchar=true`. DuckDB's CSV import docs say it will "Skip type detection and assume all columns are of type VARCHAR", and that it "is only supported by the read_csv function" (checked on the 1.5 docs page; the 2.0 page was **not opened this run**).
- openpyxl: `load_workbook(p, read_only=True, data_only=True)` to read values. Load once more with `data_only=False` to find formula cells whose cached value is `None`.

**Giving a file back that Excel won't damage.** Prefer `.xlsx` over CSV. Write code columns as text cells with number format `@` (openpyxl), so Excel shows them as text on open. If you must send CSV, tell the recipient to use Data > From Text/CSV and set the columns to Text, or to turn off Automatic Data Conversion.\[10\] Quoting the field does not protect it (secondary).\[52\] Writing UTF-8 with a BOM so Excel detects the encoding is common practice, but it was **not verified this run**.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| pandas/Polars/DuckDB/openpyxl read settings | Same on both (pure Python/wheels) | Same on both | You install freely | pip or package index may be blocked; ask IT for an internal mirror (not found: specific policy) |
| Excel Automatic Data Conversion | M365/Excel 2024, build 2309+\[10\]\[36\] | Excel not native; LibreOffice behaviour not checked | You control updates | Update channel set by IT; option may be absent (secondary)\[53\] |
| Excel file lock while open | Lock plus `~$` file | No mandatory lock; read a copy | Same | Network shares add locks (not found) |
| Encoding of Excel-made CSV | Depends on Excel's save type and locale (not verified) | Files arrive from Windows users | Same | Same |

### Q2. Checking and loading

**A written contract per file.** One YAML or JSON file per source holds: sender, expected file name pattern, encoding, delimiter, sheet, header row, exact column list, per-column type and rule, key columns, allowed NA tokens, and file-level rules (min/max rows, total checks, maximum change since last load). Pandera (DataFrame schemas) and Great Expectations (expectation suites) can hold these rules in code. Their current versions and licences were **not found** this run, so pin whatever you install and check its PyPI page.

**Row checks and whole-file checks.** Row checks: types, required fields, allowed values, ranges, key format (regex for part numbers). File checks: column set matches exactly; row count within bounds; no duplicate keys; control totals (sum of line amounts equals the stated total); change since the last good load (for example, the row count must not move more than 50%, and no more than N% of prices may change by more than 20%). File-level failures reject the whole file.

**Quarantine with a message the sender can act on.** Write a file back with the original line number, the raw row and plain sentences ("unit_price '12,50 EUR' is not a plain number. Put the currency in the currency column"). Never write a stack trace.

**Loading twice safely, keeping the original, undoing.** Hash the bytes (SHA-256), copy the original to a write-once archive named by hash, and skip if that hash is already loaded. Upsert by business key in one transaction. Before each update, save the old row to a history table tagged with the batch id, so the latest batch can be undone exactly.

**Complete example: SQLite, standard library only. Not executed.** This code was written for this report and has **not been run**. Treat it as a reviewed draft and run its test before you rely on it. It needs SQLite 3.24+ for `ON CONFLICT … DO UPDATE` (version requirement not verified this run).

```python
"""intake_sqlite.py: contract-checked CSV loader with quarantine, idempotency and undo.
R74 draft: NOT EXECUTED. Run test_intake() before use."""
import csv, hashlib, shutil, sqlite3, uuid, datetime as dt
from decimal import Decimal, InvalidOperation
from pathlib import Path

CONTRACT = {
    "name": "supplier_prices_v1",
    "encoding": "utf-8-sig",
    "delimiter": ",",
    "columns": ["part_no", "description", "unit_price", "currency"],
    "currencies": {"USD", "EUR", "GBP"},
    "min_rows": 1,
    "max_row_change": 0.5,   # file-level: row count may not move more than 50 % vs last good load
}

class FileRejected(Exception):
    """Whole-file failure; message is written for the sender."""

def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()

def setup(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS load_log(batch_id TEXT PRIMARY KEY, file_sha256 TEXT NOT NULL,
        file_name TEXT, contract TEXT, loaded_at TEXT, rows_ok INTEGER, rows_bad INTEGER, status TEXT);
    CREATE INDEX IF NOT EXISTS ix_load_hash ON load_log(file_sha256);
    CREATE TABLE IF NOT EXISTS price(part_no TEXT PRIMARY KEY, description TEXT,
        unit_price TEXT NOT NULL, currency TEXT NOT NULL, batch_id TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS price_history(part_no TEXT, description TEXT, unit_price TEXT,
        currency TEXT, batch_id TEXT, replaced_by TEXT);
    CREATE TABLE IF NOT EXISTS quarantine(batch_id TEXT, line_no INTEGER, raw TEXT, problems TEXT);
    """)

def check_row(row):
    problems = []
    part = (row.get("part_no") or "").strip()
    if not part:
        problems.append("part_no is empty")
    raw_price = (row.get("unit_price") or "").strip()
    try:
        price = Decimal(raw_price)
        if price < 0:
            problems.append("unit_price is negative")
    except InvalidOperation:
        price = None
        problems.append(f"unit_price '{raw_price}' is not a plain number; "
                        "use digits and a dot only, and put the currency in the currency column")
    cur = (row.get("currency") or "").strip()
    if cur not in CONTRACT["currencies"]:
        problems.append(f"currency '{cur}' must be one of {sorted(CONTRACT['currencies'])}")
    return part, price, cur, problems

def read_rows(path: Path):
    try:
        with open(path, newline="", encoding=CONTRACT["encoding"], errors="strict") as f:
            reader = csv.DictReader(f, delimiter=CONTRACT["delimiter"])
            if reader.fieldnames != CONTRACT["columns"]:
                raise FileRejected(f"Columns must be exactly {CONTRACT['columns']}; "
                                   f"found {reader.fieldnames}.")
            # line_num counts physical lines, so it stays right for quoted multi-line fields
            return [(reader.line_num, r) for r in reader]
    except UnicodeDecodeError as e:
        raise FileRejected(f"File is not {CONTRACT['encoding']} text (byte {e.start}). "
                           "Save it as 'CSV UTF-8' and send it again.")

def load(db_path, csv_path, archive_dir, quarantine_dir):
    csv_path = Path(csv_path)
    db = sqlite3.connect(db_path)
    setup(db)
    digest = sha256_of(csv_path)
    if db.execute("SELECT 1 FROM load_log WHERE file_sha256=? AND status='loaded'",
                  (digest,)).fetchone():
        return {"status": "skipped", "reason": "identical file already loaded"}
    Path(archive_dir).mkdir(parents=True, exist_ok=True)
    kept = Path(archive_dir) / f"{digest}{csv_path.suffix}"
    if not kept.exists():
        shutil.copy2(csv_path, kept)                 # keep the original bytes, named by hash
    rows = read_rows(csv_path)
    if len(rows) < CONTRACT["min_rows"]:
        raise FileRejected("File has no data rows.")
    good, bad, seen = [], [], set()
    for line_no, r in rows:
        part, price, cur, problems = check_row(r)
        if part in seen:
            problems.append(f"part_no '{part}' appears more than once in this file")
        seen.add(part)
        (bad if problems else good).append((line_no, r, part, price, cur, problems))
    prev = db.execute("SELECT rows_ok FROM load_log WHERE status='loaded' "
                      "ORDER BY loaded_at DESC LIMIT 1").fetchone()
    if prev and prev[0] and abs(len(good) - prev[0]) / prev[0] > CONTRACT["max_row_change"]:
        raise FileRejected(f"{len(good)} valid rows vs {prev[0]} last time; "
                           "more than 50 % change. Please confirm the file is complete.")
    batch = str(uuid.uuid4())
    with db:                                          # one transaction: all or nothing
        db.execute("INSERT INTO load_log VALUES (?,?,?,?,?,?,?,?)",
                   (batch, digest, csv_path.name, CONTRACT["name"],
                    dt.datetime.now(dt.timezone.utc).isoformat(), len(good), len(bad), "loaded"))
        for _, r, part, price, cur, _ in good:
            db.execute("INSERT INTO price_history SELECT part_no, description, unit_price, "
                       "currency, batch_id, ? FROM price WHERE part_no=?", (batch, part))
            db.execute("""INSERT INTO price VALUES (?,?,?,?,?)
                          ON CONFLICT(part_no) DO UPDATE SET description=excluded.description,
                          unit_price=excluded.unit_price, currency=excluded.currency,
                          batch_id=excluded.batch_id""",
                       (part, r["description"], str(price), cur, batch))
        for line_no, r, *_, problems in bad:
            db.execute("INSERT INTO quarantine VALUES (?,?,?,?)",
                       (batch, line_no, repr(r), "; ".join(problems)))
    if bad:
        Path(quarantine_dir).mkdir(parents=True, exist_ok=True)
        with open(Path(quarantine_dir) / f"{csv_path.stem}.problems.csv", "w",
                  newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["line", *CONTRACT["columns"], "what to fix"])
            for line_no, r, *_, problems in bad:
                w.writerow([line_no, *[r.get(c, "") for c in CONTRACT["columns"]],
                            "; ".join(problems)])
    return {"status": "loaded", "batch_id": batch, "rows_ok": len(good), "rows_bad": len(bad)}

def undo_latest(db_path):
    db = sqlite3.connect(db_path)
    row = db.execute("SELECT batch_id FROM load_log WHERE status='loaded' "
                     "ORDER BY loaded_at DESC LIMIT 1").fetchone()
    if not row:
        return None
    batch = row[0]
    with db:
        db.execute("DELETE FROM price WHERE batch_id=?", (batch,))
        db.execute("INSERT INTO price SELECT part_no, description, unit_price, currency, batch_id "
                   "FROM price_history WHERE replaced_by=?", (batch,))
        db.execute("DELETE FROM price_history WHERE replaced_by=?", (batch,))
        db.execute("UPDATE load_log SET status='undone' WHERE batch_id=?", (batch,))
    return batch

def test_intake():
    import tempfile
    d = Path(tempfile.mkdtemp())
    src = d / "prices.csv"
    src.write_text("part_no,description,unit_price,currency\n"
                   "00123,Bolt,0.10,EUR\n0456,Nut,0.05,EUR\n0789,Washer,12,50 EUR,EUR\n",
                   encoding="utf-8")
    # third row has 5 fields; DictReader puts the extra in key None and unit_price='12'
    db = d / "t.db"
    r1 = load(db, src, d / "arc", d / "q")
    assert r1["status"] == "loaded"
    con = sqlite3.connect(db)
    assert con.execute("SELECT part_no FROM price WHERE part_no='00123'").fetchone()  # zeros kept
    r2 = load(db, src, d / "arc", d / "q")
    assert r2["status"] == "skipped"                    # loading twice changes nothing
    undo_latest(db)
    assert con.execute("SELECT COUNT(*) FROM price").fetchone()[0] == 0
    print("ok", r1)

if __name__ == "__main__":
    test_intake()
```

Known gap, deliberately left visible: a row with too many fields (the `0789` line) is not rejected by `check_row`, because `DictReader` puts the extra fields under the key `None`. Add `if None in row: problems.append("too many fields")` before production. The test above will expose this when run, because the row loads with price 12. SQL Server version: same design using a staging table and `MERGE` or `UPDATE` then `INSERT` inside one transaction. Not written or verified this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Example code (Python 3.11+, sqlite3 stdlib) | Same on both (not executed) | Same on both | Runs as-is | Archive and quarantine folders may need IT-approved locations; company data stays on company storage |
| Hashing and archive | Same on both | Same on both | — | Retention rules may apply (not found) |
| SQL Server target | Native | SQL Server for Linux exists (not verified this run) | Developer edition licensing (not verified) | IT-managed instance; credentials via IT |

### Q3. PDFs, scans and models

**Libraries by licence.** pdfplumber (MIT), pypdf (BSD), Camelot (MIT per secondary; not verified), Docling (MIT code; models have their own licences), PyMuPDF (AGPL-3.0 or Artifex commercial),\[54\] Tesseract (Apache-2.0 per common knowledge; licence **not verified this run**).\[13\]\[31\]\[41\] For a company tool you distribute or host for others, PyMuPDF needs either AGPL compliance or a paid licence.\[55\] For a script used only inside the company, AGPL obligations are generally lighter, but get the company's licence policy in writing. Whether "internal network use" triggers AGPL §13 depends on who interacts with it (secondary).

**Accuracy on tables (published benchmarks).**

| Study | What was measured | Sample | Result | Year | Repeated? |
|---|---|---|---|---|---|
| Soric et al., arXiv 2511.16134 (DOI 10.1145/3770855.3817462; KDD '26) | End-to-end table extraction (TEDS, GriTS) | 86k pages; 2 new datasets, 39k samples; 15 methods end to end | Camelot ~0.20, pdfplumber ~0.19–0.22 on PubTables; Docling ~0.85–0.86; nothing perfect (TEDS figures from excerpt, not yet verified on the opened page) | 2025 (v2 2026) | Partly: a 2026 GROBID study reran its protocol (arXiv 2609.26381, excerpt) |
| Adhikari & Agarwal, arXiv 2410.09871 | Table detection F1 across 6 document types | 10 tools | Camelot 0.83 tenders vs 0.02 patents; pdfplumber 0.69 manuals\[28\] | 2024 | Not found |
| Horn & Keuper, arXiv 2603.18652 | Semantic table quality (LLM judge validated r=0.93 vs humans) | 21 parsers, 451 tables | Gemini 3 best; rule-based PyMuPDF4LLM/GROBID lag; errors remain\[43\] | 2026\[43\] | Not found |
| Berghaus et al. (Fraunhofer IAIS), arXiv 2509.04469 | Invoice field accuracy, image vs markdown | 8 models (GPT-5, Gemini 2.5, Gemma 3), 3 datasets of 500/1,000/350 documents | Gemini 2.5 Pro 87.46/96.50/92.71% (full PDF read) | 2025 | Not found |
| Zhong et al., arXiv 1911.10683 | TEDS on PubTabNet, off-the-shelf tools | PubTabNet test set | Camelot 73.0, pdfplumber 40.4 (PDF input)\[56\] | 2019 | Older; superseded by the above |

What it means: rule-based extraction is fine for one supplier's fixed layout, once you have tested it on that layout and protected it with checks. It is not a general solution. Model-based extractors are better on varied layouts but slower; Soric et al. note Docling is much slower than plain libraries (excerpt).\[57\]

**OCR.** Tesseract 5.5.6 (19 Dec 2026, excerpt via subagent) is the free local baseline.\[40\] Docling and PyMuPDF can call OCR engines. Per-page OCR error rates for Tesseract on supplier documents: **not found** in a primary benchmark this run.

**Hosted and local vision models.** Measured: 87–97% field accuracy for the best hosted model on invoices (2025).\[58\] The small local Gemma 3 4B model fell to 45.69% on clean invoices with native image input (Berghaus et al., Table I: it "struggled significantly with direct image analysis"). Routing documents through Docling to markdown first did worse still: on scanned receipts the best model reached 87.46% with native images "compared to a maximum of only 47.00% using the Docling method". Smaller local models are markedly worse. In practice, roughly 1 field in 10–30 is wrong even for the best model, so plan for review at that rate unless your checks catch the errors.

**Checks that catch an invented number.** (1) Line items × quantity must equal the line total, and the line totals must equal the document total, to the cent. (2) Every part number must exist in your item master or the supplier's known list. Unknown part numbers go to review. (3) Price within ±X% of the last price for that part. (4) Dates within the order's window. (5) Extract twice by independent routes (text layer versus vision model) and accept only agreement. (6) Keep page and bounding-box references, so a reviewer can see the source cell. A value that passes (1) to (3) by chance is unlikely but possible, so sample-audit.

**What company documents may be sent where.** For every AI tool: assume anything sent to a hosted model leaves company control under that vendor's terms. Follow the company's data-classification policy, and never send personal data or confidential supplier pricing without written approval. Per-vendor differences (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor) in retention, training use and business-plan terms were **not verified this run**. Do not rely on memory for them. Models run on one's own PC keep the document local, at the measured accuracy cost above.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| pdfplumber/pypdf/PyMuPDF wheels | Same on both (pip) | Same on both | Free | Free; PyMuPDF needs a licence decision |
| Tesseract | Installer needed (source not verified) | Distro package (`tesseract`/`tesseract-ocr`, not verified) | Admin install OK | May need IT; immutable distros need toolbox/layering (not verified) |
| Docling models | Downloads models on first run | Same | — | Proxy or firewall may block model download (not found) |
| Hosted vision model | Same on both | Same on both | Personal plan terms | Only company-approved tools and plans |

### Q4. Web pages and matching

**Prefer an API or export.** Ask the site owner for an API, a feed or an export first. It is more stable and gives you clear permission. Scrape only when none exists.

**robots.txt.** RFC 9309 (Sep 2022) defines the format and says its rules "are not a form of access authorization".\[15\] Honour it anyway: it is the machine-readable signal courts and regulators look at, and in the EU it is a recognised way to express a TDM opt-out (OLG Hamburg, secondary).\[59\]

**Law, US (as of Dec 2026).** hiQ v. LinkedIn: the Ninth Circuit's opinion (No. 17-16783, 18 Apr 2022) says "Van Buren therefore reinforces our conclusion that the concept of 'without authorization' does not apply to public websites", while footnote 17 warns that "even computers and servers hosting public websites may contain areas that require authorization to access". That was a preliminary-injunction ruling, so it found serious questions, not a final rule.\[60\] Meta v. Bright Data (N.D. Cal., Judge Chen, 23 Jan 2024): Meta's terms did not bar logged-out scraping of public data.\[18\]\[61\] Logged-in scraping and the contract you accepted remain risky. Copyright and state privacy law still apply.\[62\]

**Law, EU.** GDPR applies to public personal data.\[20\] The Dutch DPA said in May 2024 that commercial scraping of personal data is almost always unlawful; the European Commission disagreed with its narrow reading of legitimate interest (Hogan Lovells).\[19\] This is **contested**. The EDPB adopted draft Guidelines 03/2026 on web scraping on 7 July 2026, with consultation to 30 Oct 2026 (secondary; final text **not found**).\[44\]\[63\] Copyright: DSM Directive Art. 4 lets rights holders opt out of text and data mining. OLG Hamburg (5 U 104/24, 10 Dec 2025) held a natural-language opt-out was not machine-readable in 2021 (secondary).\[21\]\[64\] Database rights and site terms can still apply.

**Polite rates and pages that change.** Identify your client with a User-Agent and contact address, keep to one request at a time per host with a delay, back off on 429/503, and cache. A specific "polite" rate from a primary source was **not found**. Detect page changes by checking the shape (expected selectors and column headers) and quarantining the whole run when it changes. Never "best guess" a moved field.

**Browser automation as a last resort.** Use it only for pages that need script to render. It is slower, more fragile and more likely to break terms. Tool versions (Playwright, Selenium) were **not covered**.

**Matching names, addresses and part numbers.** Normalise first: case, whitespace, punctuation, and known abbreviations ("Ltd" vs "Limited").\[25\] For part numbers, strip separators only if the contract says they're insignificant, and keep leading zeros. Exact key match first. Then use probabilistic (Fellegi–Sunter) scoring with two thresholds: above the upper one, match; below the lower one, non-match; in between, clerical review (arXiv 1603.07816, excerpt).\[23\]\[24\] Splink implements this with EM-estimated weights on DuckDB, Spark and others (secondary).\[23\]\[65\] RapidFuzz provides fast string similarity for single fields. Set thresholds from a labelled sample of your own data, start conservative, and log every reviewer decision so you can re-tune. Splink and RapidFuzz versions and licences were **not found** this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| HTTP scraping (requests/httpx) | Same on both | Same on both | Your own risk | Company proxy, acceptable-use policy and legal sign-off |
| Browser automation | Same on both (not verified) | Needs browser deps (not verified) | — | May be blocked by endpoint security (not found) |
| Splink on DuckDB / RapidFuzz | Same on both (pip) | Same on both | Free | Licence check needed (not found) |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| pandas | DataFrames, CSV/Excel read | 3.1.2 | 30 Nov 2026\[1\] | `py -m pip install pandas` | `python3 -m pip install pandas` (in a venv) | BSD-3 (not verified this run); free | pandas.pydata.org |
| Polars | Fast DataFrames | 2.2.0 (excerpt) | 24 Nov 2026 | `py -m pip install polars` | `python3 -m pip install polars` | MIT; free | pypi.org/project/polars (excerpt)\[33\] |
| DuckDB | SQL on files | 2.0.1 LTS | 20 Nov 2026\[11\] | `py -m pip install duckdb` | `python3 -m pip install duckdb` | MIT (not verified this run); free | duckdb.org\[11\] |
| openpyxl | Read/write xlsx | 3.1.5 (secondary) | 28 Jun 2024 | `py -m pip install openpyxl` | `python3 -m pip install openpyxl` | MIT (secondary); free | libraries.io\[66\] |
| python-calamine | Fast xlsx/ods read | not found | not found | `py -m pip install python-calamine` | same with `python3` | not found | — |
| pdfplumber | PDF text/tables | 0.11.11 (excerpt) | 21 Nov 2026 | `py -m pip install pdfplumber` | same with `python3` | MIT (secondary); free | pypi.org/project/pdfplumber\[38\] |
| pypdf | PDF manipulation/text | 7.4.2 (secondary) | 19 Dec 2026 | `py -m pip install pypdf` | same with `python3` | BSD (3- vs 2-clause contested); free | releasealert.dev\[39\] |
| PyMuPDF | Fast PDF engine | 2.3 | 18 Dec 2026 | `py -m pip install pymupdf` | same with `python3` | AGPL-3.0 or commercial; free only if AGPL met | pypi.org/project/pymupdf\[13\]\[29\] |
| Camelot | PDF tables (rule-based) | not found | not found | `py -m pip install camelot-py` | same | not found | — |
| Docling | Model-based document conversion | 2.159.1 (secondary) | 16 Dec 2026 | `py -m pip install docling` | same | MIT code; model licences vary | docling.org (unofficial)\[41\] |
| Tesseract | OCR | 5.5.6 (excerpt) | 19 Dec 2026 | installer (not verified) | distro package (not verified) | not verified this run | github.com/tesseract-ocr\[40\] |
| Pandera / Great Expectations | Data contracts | not found | not found | `py -m pip install pandera` / `great-expectations` | same | not found | — |
| Splink / RapidFuzz | Record matching | not found | not found | `py -m pip install splink rapidfuzz` | same | not found | — |

On company PCs, pip may be blocked or proxied, so ask IT for the approved index. On immutable Fedora relatives (Bazzite), install Python packages in a venv or toolbox rather than the base image (not verified this run).

## 6. Changing in the next 12 months

- **DuckDB 1.5** support ends in **March 2027** (one excerpt gives 1 Mar 2027).\[12\] **Flag: within 12 months.** DuckDB 2.0 is supported to at least Oct 2027, also within about 12 months. DuckDB 2.1.0 is planned for the first half of 2027 (secondary).\[67\] Files written by 2.0 can't be read by 1.x (excerpt).\[34\]
- **DuckDB 1.4 LTS** already ended on 17 Nov 2026.\[68\] Upgrade now.
- **Python 3.10** reached end of life on 1 Oct 2026 (PEP 619, excerpt).\[45\] pandas 3.x and PyMuPDF 2.x require Python 3.11+ (secondary).\[2\]\[69\]
- **pandas 3.x**: the string dtype and Copy-on-Write changes are already live. Code that checks `dtype == object` for text breaks (secondary).\[70\]
- **PyMuPDF 2.x** began 19 Oct 2026 (secondary).\[69\] Pin the major version.
- **EDPB Guidelines 03/2026 (web scraping)**: the final adoption date was not found. Watch for it.
- Excel: no announced change to the Automatic Data Conversion defaults was found.

## 7. Common mistakes (including AI assistants')

- **pandas defaults:** claiming `dtype=str` keeps "NA" or "null" as text. It doesn't (pandas 3.1.2 docs).\[4\] Also suggesting `dtype=object` checks for strings in pandas 3.x.
- **Excel dates and zeros:** saying "just quote the field in the CSV". Quoting doesn't stop Excel's conversion (secondary).\[52\] Also assuming every user has the Automatic Data Conversion switch; it requires M365/Excel 2024.\[10\]\[71\]
- **openpyxl:** assuming `data_only=True` calculates formulas. It returns a cached value or `None`.\[8\]\[72\]\[73\]
- **Encodings:** using `errors="ignore"` or `"replace"`, which silently corrupts names. Fail and ask instead.
- **PDF licences:** calling PyMuPDF "free for commercial use", or calling AGPL "non-commercial only". Both are wrong: AGPL allows commercial use with source obligations.\[54\]
- **Scraping law:** citing hiQ as "scraping is legal". It only addressed the CFAA at the injunction stage.\[60\] Ignoring GDPR because data is public is also wrong.\[62\]\[74\]
- **Asking a model to read tables:** accepting output without sum and known-list checks. Even top models alter values (arXiv 2603.18652).\[43\]
- **Matching:** a single similarity threshold that auto-merges; no review band.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| pandas docs | BSD-3 (project; docs licence not verified) | Yes, brief | Yes | Yes, keep BSD notice | "pandas documentation, pandas.pydata.org" |
| Polars blog/docs | not verified | Brief fair use | Yes | Not without checking | Link |
| DuckDB blog | not verified | Brief fair use | Yes | No | Link |
| openpyxl docs | not verified | Brief | Yes | Check | Link |
| PyPI project pages | Content per project | Brief | Yes | No | Link |
| RFC 9309 | IETF Trust; code components Revised BSD | Yes | Yes | Code components under BSD | "RFC 9309, IETF"\[15\] |
| arXiv papers | Per-paper licence (often arXiv non-exclusive) | Brief | Yes | No | Authors, title, arXiv id |
| Microsoft Q&A / Tech Community | Microsoft terms of use | Brief fair use | Yes | No | Link |
| Court opinions (hiQ) | US public domain (judicial opinions) | Yes | Yes | n/a | Case citation |
| Courthouse News, Hogan Lovells, Lexology, secondary blogs | Copyright reserved | Brief fair use only | Yes | No | Publisher and link |

Our own code in section 4 is original and may be released under Apache-2.0.

## 9. Not found, contested, not covered

**Header note.** The brief names the repository as Samscreen/claude-code-skills, but its required first line says rmccann-hub/claude-code-skills. The line was reproduced exactly as instructed. The receiving session should confirm which name is correct.

**Quotes.** Quotes were shortened to key phrases, under 15 words each, from the exact sentence. Where a page refused or cut off, the quote is from the search excerpt of that URL and marked "excerpt". Rule 10 asks for opened-page quotes, so treat excerpt rows as unverified until re-opened.

**Pages that refused or cut off.**
- techcommunity.microsoft.com Excel data-conversion blog: rendered no body without script. Hoped for: build numbers and the macro limitation.
- lexology.com (OLG Hamburg): bot block. Hoped for: holding on machine-readable opt-outs.
- pandas v3.0.0 what's new: fetched, but only the sidebar rendered within the limit. Hoped for: the string dtype sentence.
- polars.io schema post: cut off before the body.
- courthousenews.com: body behind a terms wall; meta description used.
- PyPI main pages for openpyxl, pypdf, camelot-py, pandera, great-expectations, splink, rapidfuzz and python-calamine, and peps.python.org: refused or not reached by the subagent. The raw.githubusercontent.com alternatives were not tried, because the search budget ran out.

**Not found.** Excel 1900/1904 date systems and the 1900 leap-year behaviour; Windows/Excel file-lock documentation; the DuckDB `all_varchar` doc page for 2.0; current versions and licences for python-calamine, Camelot, Pandera, Great Expectations, Splink and RapidFuzz; Tesseract licence and OCR error rates; per-vendor AI data-retention terms; primary guidance on polite crawl rates; the final EDPB guidelines.

**Contested.** pypdf licence (BSD-3 per most secondary sources, BSD-2 per one); Dutch DPA's reading of legitimate interest versus the European Commission's view;\[19\] whether natural-language opt-outs are machine-readable (the Hamburg Regional Court in 2024 leaned yes in an obiter dictum, the Higher Regional Court in 2025 said no for 2021).\[21\]\[75\]

**Not covered.** SQL Server version of the example; browser-automation tool versions; replication of most benchmarks; Windows Home vs Pro/Enterprise policy differences for Python installs (not found).

**Execution status.** The tested example in Q2 was **not executed**.

## Sources

1. [What’s new in 3.0.0 (January 21, 2026) — pandas 3.1.2 documentation](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html)
2. [Pandas 3.0 is here: Copy-on-Write, PyArrow strings, and the upgrade gotchas to expect](https://alijabbary.com/blog/pandas-3-copy-on-write-pyarrow-migration)
3. [pandas - Python Data Analysis Library](https://pandas.pydata.org/community/blog/pandas-3.0.html)
4. [pandas.read\_csv — pandas 3.1.2 documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
5. [read\_csv - Polars R Package](https://pola-rs.github.io/r-polars/man/pl__read_csv.html)
6. [Handling Schema Issues in Polars](https://polars.io/posts/schema-evolution/)
7. [Simple usage — openpyxl 2.4.11 documentation](https://openpyxl.readthedocs.io/en/2.4/usage.html)
8. [Read a Cell Value from Excel with openpyxl · Python Excel Automation](https://python-excel-automation.com/getting-started-with-python-excel-automation/using-openpyxl-for-excel-file-manipulation/read-cell-value-from-excel-with-openpyxl/)
9. [openpyxl Can't Calculate Formulas — The Python Recipe That Can](https://formualizer.com/articles/openpyxl-calculate-formulas)
10. [leading zero converting prompt - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5999945/leading-zero-converting-prompt)
11. [Announcing DuckDB 2.0.1 LTS](https://duckdb.org/2026/11/20/announcing-duckdb-201)
12. [DuckDB End of Life & End of Support Dates · StraitOfVuln](https://straitofvuln.com/lifecycle/duckdb)
13. [pymupdf](https://pypi.org/project/pymupdf/)
14. [Best Python PDF Libraries Compared (2026)](https://apryse.com/blog/free-python-pdf-libraries-compared)
15. [RFC 9309: Robots Exclusion Protocol](https://rfc-editor.org/rfc/rfc9309.html)
16. [HIQ LABS, INC. V. LINKEDIN CORPORATION, No. 17-16783 (9th Cir. 2022) :: Justia](https://law.justia.com/cases/federal/appellate-courts/ca9/17-16783/17-16783-2022-04-18.html)
17. [Ninth Circuit: Data-Scraping on LinkedIn Doesn’t Violate CFAA](https://www.vitallaw.com/news/ninth-circuit-data-scraping-on-linkedin-doesn-t-violate-cfaa/cspd01e99b2ada7e2410008ff5000d3a8abb4e02)
18. [Federal judge rules against Meta in data scraping case](https://www.courthousenews.com/federal-judge-rules-against-meta-in-data-scraping-case/)
19. [Dutch DPA issues guidelines on data scraping](https://www.hoganlovells.com/en/publications/dutch-dpa-issues-guidelines-on-data-scraping_1)
20. [Is Web Scraping Legal Under GDPR? What You Need to Know - GDPR Local](https://gdprlocal.com/is-website-scraping-legal-all-you-need-to-know/)
21. [Robert Kneschke v. LAION: Judgment of 10 December 2025 (Ref.: 5 U 104/24) - Lexology](https://www.lexology.com/library/detail.aspx?g=416499bf-6871-4d25-b788-eec780d13be2)
22. [Higher Regional Court Hamburg Confirms AI Training was Permitted (Kneschke v. LAION) - Lexology](https://www.lexology.com/library/detail.aspx?g=c063a211-7d76-43c9-9eb5-4ad8a2f3af6f)
23. [Entity Resolution & Record Linkage: Fuzzy Matching, Splink & Dedupe at Scale](https://medium.com/@potureddigowtham/entity-resolution-record-linkage-fuzzy-matching-splink-dedupe-at-scale-3c8df8e60ee1)
24. [Probabilistic Record Linkage and Deduplication after Indexing, Blocking, and Filtering](https://arxiv.org/pdf/1603.07816)
25. [Record linkage](https://en.wikipedia.org/wiki/Record_linkage)
26. [Benchmarking Table Extraction from Heterogeneous Scientific PDF Documents](https://arxiv.org/abs/2511.16134)
27. [GitHub - soricm/table-extraction-benchmark · GitHub](https://github.com/soricm/table-extraction-benchmark)
28. [A Comparative Study of PDF Parsing Tools Across Diverse Document Categories](https://arxiv.org/html/2410.09871v1)
29. [PyMuPDF License: AGPL, Commercial Use and Pricing - Parsebridge](https://parsebridge.com/blog/pymupdf-license/)
30. [Pypdf: overview and alternatives](https://www.productapp.com/products/pypdf)
31. [docling-eval · PyPI](https://pypi.org/project/docling-eval/)
32. [IO tools (text, CSV, HDF5, …) — pandas 3.1.2 documentation](https://pandas.pydata.org/docs/user_guide/io.html)
33. [polars · PyPI](https://pypi.org/project/polars/)
34. [Announcing DuckDB 2.0.0 LTS “Cinnamon Teal”](https://duckdb.org/2026/10/21/announcing-duckdb-200)
35. [openpyxl 3.1.5 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/openpyxl)
36. [Control data conversions in Excel for Windows and Mac](https://techcommunity.microsoft.com/blog/microsoft365insiderblog/control-data-conversions-in-excel-for-windows-and-mac/4215336)
37. [pymupdf changelog and release notes](https://packagetrack.dev/pypi/pymupdf)
38. [pdfplumber · PyPI](https://pypi.org/project/pdfplumber/)
39. [pypdf on Python Package Index](https://releasealert.dev/pypi/pypdf)
40. [Releases · tesseract-ocr/tesseract · GitHub](https://github.com/tesseract-ocr/tesseract/releases)
41. [Docling Guide: What It Is, Install, CLI, OCR & RAG (2026)](https://docling.org/)
42. [Benchmarking Table Extraction from Heterogeneous Scientific PDF Documents \[Extended Version\]](https://arxiv.org/html/2511.16134v2)
43. <https://arxiv.org/pdf/2603.18652>
44. [GDPR guidelines from the EDPB and the Dutch DPA: status and meaning](https://www.praxikon.com/en/avg/richtsnoeren)
45. [PEP 619](https://peps.python.org/pep-0619/)
46. [Tutorial — openpyxl 3.1.3 documentation](https://openpyxl.readthedocs.io/en/stable/tutorial.html)
47. [opensquilla/src/opensquilla/skills/bundled/xlsx/references/openpyxl.md at main · TokenRhythm/opensquilla · GitHub](https://github.com/TokenRhythm/opensquilla/blob/main/src/opensquilla/skills/bundled/xlsx/references/openpyxl.md)
48. [Excel Automation with Python: Read, Write and Format Files with openpyxl](https://www.mindstick.com/blog/307129/excel-automation-with-python-read-write-and-format-files-with-openpyxl)
49. [openpyxl.reader.excel module — openpyxl 3.1.4 documentation](https://openpyxl.readthedocs.io/en/3.1/api/openpyxl.reader.excel.html)
50. [Profile of dima\_st\_bk · PyPI](https://pypi.org/user/dima_st_bk/)
51. [Polars CSV schema: preserve IDs — Built with Rust](https://builtwithrust.com/guides/polars-csv-schema-inference)
52. [Stop Excel removing leading zeros from CSV files](https://rowslice.com/guides/csv-leading-zeros-excel/)
53. [How to Find Automatic Data Conversion Settings in Excel](https://www.wps.com/office-quick-solution/excel-data-problems/how-to-find-automatic-data-conversion-settings-in-excel/)
54. [Open-Source PDF Libraries Compared: 2026 Developer Benchmark](https://pdfsdoctor.com/blog/open-source-pdf-libraries-compared-benchmark)
55. [Pypdf Migration Check — find imports and show replacement lines](https://getreadystack.com/tools/pypdf-migration-check)
56. [Image-based table recognition: data, model, and evaluation](https://arxiv.org/pdf/1911.10683)
57. [(PDF) Benchmarking Table Extraction from Heterogeneous Scientific Extraction Documents](https://www.researchgate.net/publication/397823705_Benchmarking_Table_Extraction_from_Heterogeneous_Scientific_Extraction_Documents)
58. <https://arxiv.org/pdf/2509.04469>
59. [AI Training & Copyright Part 2: Text-and-data mining under court scrutiny](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/ai-training-copyright-part-2-text-and-data-mining-under-court-scrutiny-102mebl)
60. [hiQ Labs, Inc. v. LinkedIn Corporation, 31 F.4th 1180 (9th Cir. 2022) — Case Note · JLCW](https://www.jlcw.org/case-law/hiq-labs-v-linkedin-9th-cir-2022)
61. [Judge Sides Against Meta In Battle Over Scraping Public Data 01/25/2024](https://www.mediapost.com/publications/article/392920/judge-sides-against-meta-in-battle-over-scraping-p.html?edition=)
62. [quinn emanuel urquhart & sullivan, llp Attorney Advertising. Prior results do](https://www.quinnemanuel.com/media/bq0josrj/bright-data-questions-answered-and-unanswered-45.pdf)
63. [Is Web Scraping GDPR Compliant? A Buyer's Guide](https://thedatahq.com/blog/web-scraping-gdpr-compliant)
64. [AI Litigation Case Law Tracker](https://digital-client-solutions.hlc.com/resources/ai-litigation-case-law-tracker/case/robert-kneschke-vs-laion-e-v/decision/1)
65. [Entity Resolution - Architect Knowledge Library](https://erikevenson.github.io/architect/patterns/entity-resolution/)
66. [openpyxl 3.1.5](https://api.agentdatahub.de/packages/pypi/openpyxl)
67. [DuckDB Python Guide (2027): Parquet, CSV, 2.0 Changes](https://pynions.com/duckdb)
68. [DuckDB 2.0 Upgrade Guide: 12 Breaking Changes and How to Fix Them](https://www.apex-logic.net/news/duckdb-2-0-upgrade-guide-2026)
69. [PyMuPDF: Python Document Automation Library (2026) — Zaira Labs](https://zairalabs.ai/guide/libraries/pymupdf/)
70. [Orientation, Technical Training, Placement & Continuity](https://www.refontelearning.com/blog/pandas-3-0-breaking-changes-common-code-patterns)
71. [How To Keep Leading Zeros In Excel (2026)](https://thedroidguy.com/excel-leading-zeros-1296555)
72. [OpenPyXL Formulas: SUM, AVERAGE, IF & Excel Calculations](https://www.plus2net.com/python/openpyxl-formulas.php)
73. [OpenPyXL in Python: Read and Write Excel Files - AskPython](https://www.askpython.com/python-modules/openpyxl-in-python)
74. [Is Web Scraping Legal in Europe? How to Scrape and Stay Safe](https://thunderbit.com/blog/web-scraping-legal-europe-guide)
75. [Germany - Hamburg District Court, 310 O.22723, LAION v Robert Kneschke - EUIPO](https://www.euipo.europa.eu/en/law/recent-case-law/germany-hamburg-district-court-310-o-22723-laion-v-robert-kneschke)
