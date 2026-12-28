# Data intake

Read this to take in a file someone else made, such as a workbook, a CSV export, a supplier's PDF
or a web page, without loading what's wrong in it.

Writing workbooks is `excel-master`'s, workbook formulas `excel-modeling`'s, a PDF's text
`document-search`'s, forms and safe CSV output `input-handling`'s, archives `python-security`'s,
APIs `python-http-clients`', tables `sql-craftsman`'s, ERP feeds `reporting-copy`'s, and DMT files
`epicor-engineering-data`'s. All of it holds on Windows (`py`) and Linux (`python3`), at home or at
work, where IT approves what you install and which AI tool may see a file.

## Rules

1. **Write the contract first,** with the sender: the columns in order, each one's form, the
   encoding.
2. **Read every value as text, then convert it by the contract.** Guessing turns `00123` into 123.
3. **Hold a bad row and say why,** by line and value. Never drop it, fix it or guess.
4. **Refuse the whole file** when its header is wrong, over 5% of rows are bad (our figure), it's
   far shorter than last time, or its total isn't the sender's.
5. **Keep the original bytes, named by their hash,** before anything reads them.
6. **Load in one transaction, each row marked with its load,** so a second try changes nothing and
   a bad load comes out.
7. **Check codes against a list of real ones.** Form alone can't tell `123` from a damaged `00123`.
8. **A number from a scan or a model is a draft** until a sum, a known list or a person agrees.
9. **Ask for an export or an API before reading a web page.**

### A CSV loader that holds bad rows

Standard library only. Change the contract and `wrong`:

```python
"""Load a price list, or say why not: python intake.py prices.csv"""

import csv
import hashlib
import io
import re
import sqlite3
import sys
from collections import Counter
from datetime import date
from pathlib import Path

COLUMNS = ["part_no", "price", "valid_from"]  # the contract, agreed with the sender
PART = re.compile(r"(?!\d+(\.\d+)?E\+\d+$)[A-Z0-9][A-Z0-9./-]{2,29}")  # and not 1.2E+05
PRICE = re.compile(r"[0-9]{1,7}(\.[0-9]{1,4})?")
Rows = list[tuple[int, list[str]]]
SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS load (id INTEGER PRIMARY KEY, sha256 TEXT NOT NULL UNIQUE,
  file TEXT NOT NULL, held TEXT NOT NULL, at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS price_row (load_id INTEGER NOT NULL REFERENCES load ON DELETE CASCADE,
  part_no TEXT NOT NULL, price TEXT NOT NULL, valid_from TEXT NOT NULL,
  PRIMARY KEY (part_no, load_id));
CREATE VIEW IF NOT EXISTS price AS SELECT * FROM price_row AS r WHERE load_id =
  (SELECT max(load_id) FROM price_row WHERE part_no = r.part_no);
"""


def csv_rows(data: bytes) -> Rows:
    reader = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    return [(reader.line_num, [cell.strip() for cell in row]) for row in reader if any(row)]


def wrong(row: list[str], times: Counter[str]) -> str:
    """What the sender should fix, or an empty string."""
    if len(row) != len(COLUMNS):
        return f"has {len(row)} values, not {len(COLUMNS)}: quote a value that holds a comma"
    part, price, day = row
    if not PART.fullmatch(part):
        return f"part_no {part!a} isn't a part number: did Excel change it?"
    if times[part] > 1:
        return f"part_no {part!a} is here {times[part]} times: which is right?"
    if not PRICE.fullmatch(price):
        return f"price {price!a} isn't a number like 1250.00"
    try:
        if str(date.fromisoformat(day)) != day:
            raise ValueError
    except ValueError:
        return f"valid_from {day!a} isn't a date like 2026-12-28"
    return ""


def load(path: Path, db: sqlite3.Connection) -> list[str]:
    """Load the good rows and return a line for each one held. ValueError: nothing was loaded."""
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    Path("kept").mkdir(exist_ok=True)
    Path("kept", sha + path.suffix).write_bytes(data)
    if db.execute("SELECT 1 FROM load WHERE sha256 = ?", (sha,)).fetchone():
        raise ValueError("this file is already loaded")
    try:
        header, *rows = csv_rows(data)
    except UnicodeDecodeError:
        raise ValueError("not UTF-8: in Excel, save it as CSV UTF-8") from None
    except csv.Error as error:
        raise ValueError(f"broken quotes: {error}") from None
    if header[1] != COLUMNS:
        raise ValueError(f"the first row must be {COLUMNS}, not {header[1]}")
    if any("\n" in cell for _, row in rows for cell in row):
        raise ValueError("a value spans lines: a stray quote?")
    times = Counter(row[0] for _, row in rows)
    checked = [(line, row, wrong(row, times)) for line, row in rows]
    held = [f"line {line}: {why}" for line, _, why in checked if why]
    good = [row for _, row, why in checked if not why]
    if not good or len(held) > len(rows) * 0.05:
        raise ValueError("\n".join([f"{len(held)} of {len(rows)} rows are wrong", *held[:20]]))
    before = db.execute("SELECT count(*) FROM price").fetchone()[0]
    if len(good) < before / 2:
        raise ValueError(f"only {len(good)} rows for {before} parts: is it all here?")
    with db:  # all of it, or none
        new = db.execute(
            "INSERT INTO load (sha256, file, held) VALUES (?, ?, ?)",
            (sha, path.name, "\n".join(held)),
        ).lastrowid
        db.executemany(f"INSERT INTO price_row VALUES ({new}, ?, ?, ?)", good)
    return held


if __name__ == "__main__":
    database = sqlite3.connect("prices.db")
    database.executescript(SCHEMA)
    try:
        print(*load(Path(sys.argv[1]), database), "Loaded.", sep="\n")
    except ValueError as refused:
        sys.exit(f"Nothing loaded: {refused}")
```

- **Every load's rows stay,** and the view `price` shows each part's newest. To undo load 7, turn on
  `PRAGMA foreign_keys`, then `DELETE FROM load WHERE id = 7`: the earlier price is back.
- **A missing part keeps its last price, and an old file loaded late wins.** If that's wrong for
  you, change the view.
- **In 30 test loads** (Linux, Python 3.13; Windows untried) it held `1.23E+05`, `3-Mar`,
  `12.50 EUR`, both rows of a duplicate and an unquoted comma. It refused a swapped column,
  Windows-1252, a stray quote and a short file.

### What a workbook's cell holds

| You see | It holds | So |
|---|---|---|
| 3/4/2026 | 46085, days counted from 1900 | On the 1904 system the same day is 44623, so a copied serial is 1,462 days off (fact `din-1904`) |
| 03/04/2026, on the left | Text | March 4 or April 3? Only the contract knows |
| 10.13 | Maybe 10.126 | Three total 30.38, not 30.39: agree on the rounding. Use `Decimal(str(x))`, never `Decimal(x)` |
| 00123 | 123 with the format `00000`, or text | The format gives the zeros back |
| 1.23E+18 | 15 digits; the rest are gone (fact `din-conversions`) | Ask again: it can't be repaired |
| A total | A formula, and its result when last saved | No result if a program wrote it (fact `xl-openpyxl-load`) |

Read a workbook with openpyxl 3.1.5, and install `defusedxml` too (fact `din-defused`). Load it
twice, with `data_only=True` and without, and give `load` rows of this:

```python
import re
from datetime import datetime

from openpyxl.cell.cell import Cell


def as_text(cell: Cell, formula: Cell) -> str:
    """One cell as the contract's text. Give the same cell from both ways of loading."""
    value = cell.value
    if cell.data_type == "e" or (value is None and formula.value is not None):
        raise ValueError(f"{cell.coordinate} has an error or no result: save it in Excel")
    if isinstance(value, datetime):
        return value.isoformat(" ").removesuffix(" 00:00:00")
    if isinstance(value, int) and re.fullmatch("0+", cell.number_format):
        return str(value).zfill(len(cell.number_format))  # 123 shown as 00123
    return "" if value is None else str(value).strip()
```

- **Refuse first:** a second or hidden sheet, a filter, hidden rows, merged cells, or over 50 MB
  unpacked, by `zipfile`'s `infolist`. Ours took 6 MB on disk and 920 MB of memory.
- **`read_only=True` believes the size a file claims** (fact `din-dimensions`): ours claimed one
  row, held two, and gave one. Call `reset_dimensions()`. It can't see hidden rows either.
- **calamine,** which pandas is moving to (fact `xl-pandas-engine`), gives an error, a formula with
  no result or an empty cell as empty.

### What the libraries do on their own

Our runs, pandas 3.1.2, Polars 2.2.0 and DuckDB 2.0.1:

| Library | On its own | Ask for |
|---|---|---|
| pandas | `NA`, `null` and `None` become missing, even with `dtype=str` (fact `din-pandas-na`) | `dtype=str, keep_default_na=False` |
| pandas, one value too many in every row | Shifts every column, silently | `index_col=False`: it drops the extra, and warns |
| Polars; DuckDB | Guess types | `infer_schema=False`; `all_varchar=true` (fact `din-duckdb`) |
| Python's `csv` | `"12" wide` loses its quote; an open quote swallows rows | `strict=True` |
| `Decimal` | Takes `NaN`, `1e5` and `1_000` | A pattern first |

### Encodings, separators and Excel

- **Decode as `utf-8-sig`, and let it fail,** as an accent in Windows-1252 does. UTF-8 read as 1252
  loads, as `MÃ¼ller`.
- **Semicolons often come with decimal commas,** as `1.250,00`: another contract.
- **Excel changes a CSV as it opens it:** zeros go, long numbers keep 15 digits, `12E5` becomes a
  number and `MAR1` a date. Microsoft 365 and Excel 2024 have a setting against it (fact
  `din-conversions`). LibreOffice did the first three here. Send codes back in an `.xlsx`, as text.

### PDFs, scans and AI models

- **Rules can read one supplier's layout.** No tool reads them all (fact `din-tables`).
- **A model misreads quietly.** The best of eight got 96.5% of fields on clean invoices and 87.5% on
  scanned receipts (fact `din-invoices`): one wrong in 29, and in 8.
- **Ask any model for each value with its page and the exact words beside it,** and null when it
  can't read one. Give it no tools: a document can hold instructions (`ai-agent-security`). What may
  be sent to a hosted one is `model-choice`'s.
- **Then check by code:** quantity × price is the line, lines add to the total, the part is on your
  list, the price is near the last. A person reads what fails.

### Web pages

- **United States:** in 2022 an appeals court found the federal computer-crime law's "without
  authorization" doesn't reach public pages (fact `din-hiq`). A lower court then read the same
  site's terms to forbid the scraping (fact `din-hiq-terms`). So read the terms, don't sign in to
  scrape, and ask a lawyer first. **EU:** taking people's data from a page brings duties to
  them (fact `din-gdpr`).
- **`robots.txt` gives no permission** (fact `din-robots`), but obey it. A 5xx for it means keep
  out; a 404, no rules.
- **One request at a time, seconds apart,** with a contact. Stop on 429 or 403, and refuse the page
  when a heading moves.

### Matching names and part numbers

- **Part numbers match exactly or not at all.** `12-3456-A` and `12-3457-A` scored 89 of 100 in
  RapidFuzz 4.0.1. One part written two ways scored 88.
- **Names take two limits:** above one, match; below the other, new; a person decides between (fact
  `din-review`). "Johnson Machine Works" and "Johnston Machine Works" scored 98: match a ZIP code or
  an order number too.
- **Keep each answer:** their code, your ID, who, when. Nobody decides twice.

## Mistakes

- **Keeping the first of two duplicates.** It may be the wrong one.
- **Fixing the sender's file by hand,** again next month.
- **What AI assistants get wrong:** `dtype=str` called enough; `on_bad_lines="skip"`;
  `errors="replace"`; "scraping public pages is legal".

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Rows dropped quietly | `skip`, `coerce`, `ignore`, a bare `except` | `BLOCKER` | Hold and report them |
| Types guessed | `read_csv` or `read_excel` with no `dtype` | `GAP` | Rule 2 |
| Model output loaded | No sum or list check | `BLOCKER` | Rule 8 |
| No way back | No load ID, no original | `GAP` | Rules 5 and 6 |

## Why

- **The reason:** a wrong value that loads looks like a right one.
- **What others do:** load what parses, as pandas does on its own.
- **What it costs:** a contract for each sender, and a person for the held rows.
- **When to choose differently:** a one-time look that loads nothing.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `din-1904` | Two date systems, 1,462 days apart | [Microsoft](https://support.microsoft.com/en-us/excel/date-systems-in-excel) | "The difference between the two date systems is 1,462 days." | 2026-12-28 | 2027-12-28 |
| `din-conversions` | Four changes, on by default, that newer Excel can stop | [Microsoft](https://support.microsoft.com/en-us/excel/set-automatic-data-conversions) | "by default Excel converts it to the number", "Keep first 15 digits of long numbers" and "Convert continuous letters and numbers to a date." | 2026-12-28 | 2027-06-28 |
| `din-defused` | openpyxl needs defusedxml against XML bombs | [openpyxl](https://openpyxl.readthedocs.io/en/stable/) | "To guard against these attacks install defusedxml." | 2026-12-28 | 2027-06-28 |
| `din-dimensions` | Read-only mode trusts the stated size | [openpyxl](https://openpyxl.readthedocs.io/en/stable/optimized.html) | "Some applications set this incorrectly." | 2026-12-28 | 2027-06-28 |
| `din-pandas-na` | `dtype` doesn't stop missing values | [pandas](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html) | "does not change how missing values are parsed" | 2026-12-28 | 2027-06-28 |
| `din-duckdb` | All columns as text | [DuckDB](https://duckdb.org/docs/2.0/data/csv/overview.html) | "Skip type detection and assume all columns are of type" | 2026-12-28 | 2027-06-28 |
| `din-tables` | 86,000 pages; no tool general | [Soric and others, KDD 2026](https://arxiv.org/abs/2511.16134) | "a lack of generalizability when facing heterogeneous data" | 2026-12-28 | 2027-12-28 |
| `din-invoices` | Eight models, three sets of invoices; preprint, 2025 | [Berghaus and others](https://arxiv.org/pdf/2509.04469) | Checked by hand, 2026-12-28: “87.46% on Scanned Receipts, 96.50% on Clean Invoices” | 2026-12-28 | 2027-06-28 |
| `din-hiq` | hiQ v. LinkedIn, 2022: public pages | [Ninth Circuit](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf) | Checked by hand, 2026-12-28: “does not apply to public websites” | 2026-12-28 | 2027-12-28 |
| `din-hiq-terms` | The terms forbade it; whether they'd been waived was left open | [District court order](https://infobytes.orrick.com/wp-content/uploads/pdf/Buckley%20InfoBytes%20-%20HiQ%20Labs%2C%20Inc.%20v.%20LinkedIn%20Corp.%20-%20Order%202022.11.03.pdf) | Checked by hand, 2026-12-28: “unambiguously prohibits hiQ’s scraping” | 2026-12-28 | 2027-12-28 |
| `din-gdpr` | Duties for data not got from the person | [GDPR, Article 14](https://gdpr-info.eu/art-14-gdpr/) | "Where personal data have not been obtained from the data subject" | 2026-12-28 | 2027-12-28 |
| `din-robots` | Rules for crawlers, not access | [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.txt) | "These rules are not a form of access authorization." | 2026-12-28 | 2027-12-28 |
| `din-review` | The middle band goes to people | [Murray](https://arxiv.org/pdf/1603.07816) | Checked by hand, 2026-12-28: “pairs are sent out for clerical review” | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Support | What Excel does | Microsoft's terms: short quotes |
| openpyxl; pandas; DuckDB | Defaults | MIT; BSD-3-Clause; MIT: short quotes |
| The papers | Error rates, review | Theirs: short quotes |
| US court opinions; GDPR; RFC 9309 | Law and manners | Public; reuse allowed; IETF Trust |
| Our runs, 2026-12-28 | The code and our figures | Our own |
