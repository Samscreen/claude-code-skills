# From a request to a tool

Read this for turning a request, or an old spreadsheet people depend on, into a small tool they
use: finding the real rules, deciding whether to build, estimating, a first version, proving its
numbers match the old ones, switching over, and what to do when nobody uses it.

Replacing a large system in pieces is `legacy-modernization`'s, and who owns which fact among many
tools `tool-families`'. How to watch people work is `studying-work`'s, what a habit is for
`human-factors`', messy files `data-intake`'s, better workbooks `excel-modeling`'s, right answers
with nothing to compare `test-oracles`', and the web app itself `python-web-apps`'. All of it holds
on Windows and Linux, at home or in a company.

## Rules

1. **Start from the last real case, not the request.** Ask to see the last order, quote or week
   done, start to finish. A request names a solution; the case shows the problem.
2. **Treat what anyone says users need as a guess until you've seen it.**
3. **Dig the rules out of the old file before writing any:** hidden sheets, notes, colors, and
   numbers typed over formulas.
4. **Write each rule as one row with a worked example,** and have the person who owns it agree.
5. **Try four answers before "build":** stop doing it, fix the workbook, use what you own, buy.
6. **Estimate from pieces and from your own past misses,** and give a range.
7. **Build one job for one person, end to end, with real data,** before a second screen.
8. **Prove the numbers with a program that can fail.** Every difference gets a reason and a name.
9. **Only one of the two is official on any day.** Say which, on both.
10. **Agree before the switch what "used" means,** and what you'll do if it isn't.

### Finding the real rules

The file holds more than its owner can tell you. Auditors who spent days on each found errors in 94%
of 85 working spreadsheets (fact `frt-panko`), so the old answer is evidence, not truth.

This lists what a workbook doesn't show. It needs `openpyxl`, and it only reads:

```python
"""List what a workbook doesn't show: python hunt.py old.xlsx"""

import sys
from collections import Counter

from openpyxl import load_workbook
from openpyxl.formula.translate import Translator

for sheet in load_workbook(sys.argv[1]).worksheets:
    lines = [*sheet.column_dimensions.items(), *sheet.row_dimensions.items()]
    print(f"{sheet.title}: {sheet.sheet_state}, hides {[n for n, line in lines if line.hidden]}")
    for column in sheet.iter_cols():
        shapes: dict[str, str] = {}  # each formula, as it would read in row 1000
        for cell in column:
            if cell.comment:
                print(f"  {cell.coordinate} note: {cell.comment.text}")
            if cell.fill.fill_type and cell.value is not None:
                print(f"  {cell.coordinate} is filled {cell.fill.start_color.rgb}")
            if isinstance(cell.value, str) and cell.value.startswith("="):
                move = Translator(cell.value, cell.coordinate)
                shapes[cell.coordinate] = move.translate_formula(f"{cell.column_letter}1000")
        usual = Counter(shapes.values()).most_common(1)
        for cell in column if usual else ():
            if cell.value is not None and shapes.get(cell.coordinate) != usual[0][0]:
                print(f"  {cell.coordinate} holds {cell.value!r}, not {usual[0][0]}")
```

On our made-up file it found the hidden sheet, column and row, a yellow cell, a note saying "10%
off, always", a price typed over its formula, and the one formula with `*0.9`. It doesn't read
macros, color rules, defined names, Power Query or links to other files: open those by hand.
Excel's Inquire add-in reports much of this, in enterprise editions on Windows (fact
`frt-inquire`).

Then ask the owner, with the file open: what does yellow mean? Who may type over this number? What
do you fix by hand every time? What would a stand-in get wrong?

Give each rule a row:

| Rule | Found in | Example | Kind | Agreed by |
|---|---|---|---|---|
| 10% off for one customer | note on D8 | 8 × 3.333 × 0.9 + 5 = 29.00 | policy | the owner of prices |
| Orders after 3 PM count as tomorrow's | seen twice | in late Friday, dated Monday | habit | nobody yet |

**Kind** decides what happens next: a law, contract or customer rule stays; a policy stays until its
owner changes it; a bug is fixed on purpose, never copied; and a habit is asked about, since some
guard against something real. Examples help: 15 students got 27 of 45 answers right with example
tables, and 8 of 45 from text alone (fact `frt-tables`).

### Should you build it?

Take the first that fits:

1. **Stop.** Nobody can name a decision the output changes.
2. **Fix the workbook.** One person uses it, a wrong number is cheap, or the rules change weekly.
3. **Use what you own.** A report, a setting or a field in the system that already holds the data.
4. **Buy,** when the rules are everyone's: time sheets, tickets, payroll, tax.
5. **Build,** when the rules are yours and several people need the answer at once, a wrong number
   costs money or safety, or other tools need the data.

Do the math. Three people saving 20 minutes a day over 250 days is 250 hours a year. Fifteen
8-hour days to build and 4 hours a month to look after it is 168 hours the first year. If the two
are close, don't build: the upkeep is certain, and the saving isn't. Name who looks after it, too.

### Estimating

- **List the pieces and add them up,** unless you've built nearly the same thing. With seven
  teams, a good whole-job estimate seemed to need a very similar past job (fact `frt-bottom-up`).
  Count the forgotten pieces: old data, access, comparing, training, the switch, later fixes.
- **Multiply by your own record.** Keep each job's estimate and actual. Say five past tools took
  1.4, 1.13, 1.9, 1.17 and 1.25 times their estimates. A new sum of 8 days becomes 10 (the middle,
  1.25), and "it could be 15" (the worst, 1.9).
- **With no record, don't trust a narrow range.** A review reported projects taking 30 to 40% more
  effort than estimated, and "90% sure" ranges holding the answer 60 to 70% of the time
  (fact `frt-estimates`).
- **Before you start, set the day you'll stop** and look again.

### The first version

- **One path, whole:** one real input, the rules it needs, one answer, on the user's own screen.
- **Read-only first,** so it can be wrong beside the old one without harm.
- **In their hands within two weeks** (our figure). Then watch them use it, saying nothing.
- **Write a "not yet" list,** and show it.
- **Tell an AI assistant what must never happen,** not only what to build. In one preprint, 72
  people had it write small programs: a plain template cut hidden-test failures by 8.7%, and
  spelling out limits, edge cases, ties and errors cut them by 47.2% (fact `frt-spec`). Your
  rules table is that list.

### Proving the numbers match

1. **Freeze one moment.** Copy the old file, and give the new tool the same inputs. Otherwise you
   compare two days.
2. **Get the old numbers at full precision.** Excel's CSV holds what cells *display* (fact
   `frt-csv`): 11.666 shown as 11.67 is saved as 11.67. Show more decimals first.
3. **Take rows of every kind:** each customer type, month end, zero, blank, the largest, and every
   row someone fixed by hand.
4. **Compare by program:**

```python
"""Do two exports give the same numbers? python same.py old.csv new.csv explained.csv"""

import csv
import sys
from decimal import Decimal, InvalidOperation

KEY = "Order"  # what makes a row one thing; join two columns first if it takes two
CHECK = {"Hours": Decimal("0.01"), "Price": Decimal("0.01"), "Due": None}  # None: same text


def read(path: str) -> dict[str, dict[str, str]]:
    rows: dict[str, dict[str, str]] = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for line in csv.DictReader(f, strict=True):
            key = (line[KEY] or "").strip()
            if not key or key in rows:
                sys.exit(f"{path}: {KEY} {key!r} is empty or there twice")
            rows[key] = {c: (line[c] or "").strip() for c in CHECK}
    if not rows:
        sys.exit(f"{path}: no rows, so nothing was compared")
    return rows


def gap(old: str, new: str) -> Decimal | None:
    try:
        by = Decimal(new) - Decimal(old)
    except InvalidOperation:
        return None
    return by if by.is_finite() else None


def main(old_path: str, new_path: str, explained_path: str) -> int:
    old, new = read(old_path), read(new_path)
    with open(explained_path, encoding="utf-8-sig", newline="") as f:
        reasons = {
            (r[KEY], r["Column"], r["Old"], r["New"]): (r["Why"] or "").strip()
            for r in csv.DictReader(f, strict=True)
        }
    differences = [(k, "row", "there", "missing") for k in old.keys() - new.keys()]
    differences += [(k, "row", "missing", "there") for k in new.keys() - old.keys()]
    both = old.keys() & new.keys()
    for column, within in CHECK.items():
        drift = Decimal(0)
        for k in both:
            a, b = old[k][column], new[k][column]
            by = gap(a, b) if within is not None else None
            drift += by or 0
            if a != b and (by is None or within is None or abs(by) > within):
                differences.append((k, column, a, b))
        if within is not None:
            print(f"{column}: the new total is {drift:+} against the old")
    for d in sorted(differences):
        print(*d, "|", reasons.get(d) or "UNEXPLAINED")
    for d in sorted(reasons.keys() - set(differences)):
        print(*d, "| explained, but no longer there")
    unexplained = [d for d in differences if not reasons.get(d)]
    print(
        f"{len(both)} rows in both, {len(differences)} differences, {len(unexplained)} unexplained"
    )
    return 1 if unexplained or not both else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
```

`explained.csv` has the columns `Order,Column,Old,New,Why`, one row for each accepted difference,
with who agreed. An explanation covers those two numbers only. The script exits with 1 while
anything is unexplained, nothing matched, or a key is blank or repeated: we planted each of those,
and it caught each.

**Read the total too.** We made 1,000 prices one cent high: every row passed the one-cent limit, and
only the line "+10.00" showed it.

5. **Sort each difference:** a bug in the new, a bug in the old, a rule nobody told you, a rule
   changed on purpose, or timing. The third kind is why you do this: add it to the table.
6. **Work five cases by hand** with the owner. Two tools that agree can share one wrong rule, and
   they will if you copied the formula.

### Running both, and switching

- **How long** is an event, not a number of weeks: through one month end, or whatever happens
  rarely and matters. We found no study that gives a length.
- **Compare every day while both run,** and give the differences to a named person. Two lists nobody
  compares are twice the work and no proof.
- **Before the day:** no unexplained differences, a rehearsal on a copy, and the way back written
  down, with what happens to records entered since.
- **On the day:** make the old file read-only, put the new address in its first cell, and keep it.
  Left editable, it's still in use.
- **Change one thing.** Switch with the same numbers; improve the rules afterward.

### When it isn't used

Count work done in it, not sign-ins. If people do 50 orders a week and the tool has 20, go and see
where the other 30 are.

- **A new spreadsheet beside it is a report, not disobedience.** In a study with 29 interviews,
  warehouse staff built their own systems because the official one failed their work (fact
  `frt-shadow`). Ask to see the file: it holds the missing rule.
- **Fix the biggest gap and count again.** After two tries (ours), retire it: say so, and give the
  data back in a file.

## Mistakes

- **Copying the sheet's layout into a web page.** Its columns were its storage, not the job.
- **"A bug costs 100 times more later" as the case for a long specification.** In 171 well-run
  projects, researchers found no such effect before delivery (fact `frt-delay`).
- **A tolerance widened until it passes.**
- **What AI assistants write:** rules made up where you were silent, as plain as the real ones; a
  comparison that prints "all match" after matching nothing; every feature at once.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Numbers never proved | A switch with no comparison kept | `BLOCKER` | Run it now, on a frozen copy |
| Two official answers | Both files still edited | `BLOCKER` | Name one; lock the other |
| Rules with no source | A figure in code nobody agreed | `GAP` | Rules table, with a name |
| Built, not used | Few records saved a week | `DRIFT` | Go and see |

## Why

- **The reason:** a rule nobody told you gives a wrong answer from perfect code. Real cases and a
  comparison find those rules; a longer meeting doesn't.
- **What others do:** write a full specification first. This writes only the rules.
- **The cost:** a week of digging and comparing before anyone sees much.
- **When to choose differently:** where a wrong number can hurt someone, or a law sets the steps,
  get a specification reviewed first.
- **What this rests on:** few studies, some of students, some old, one a preprint. None tested this
  whole sequence. We ran the scripts on made-up files, on Linux.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `frt-panko` | Errors in 94% of 85 inspected | [Panko 2015](https://arxiv.org/pdf/1602.02601) | Checked by hand, 2026-12-28: “found errors in 94% of the spreadsheets studied” | 2026-12-28 | 2027-12-28 |
| `frt-inquire` | Which Excel has Inquire | [Microsoft](https://support.microsoft.com/en-us/excel/analyze-a-workbook-with-spreadsheet-inquire) | "available only in Excel for Windows" | 2026-12-28 | 2027-06-28 |
| `frt-tables` | 15 students; Fit tables | [Ricca and others 2007](https://profs.scienze.univr.it/~ceccato/papers/2007/iwpse2007.pdf) | Checked by hand, 2026-12-28, table 4: “Fit (+) 18 27” and “Text (−) 37 8”, wrong then correct | 2026-12-28 | 2027-12-28 |
| `frt-bottom-up` | Seven teams, two projects each | [Jørgensen 2004](https://web-backend.simula.no/sites/default/files/publications/SE.4.Joergensen.2004.d.pdf) | Checked by hand, 2026-12-28: “apply the bottom-up strategy unless the estimators have experience from” | 2026-12-28 | 2027-12-28 |
| `frt-estimates` | Overruns and ranges | [Jørgensen 2007](https://cms.simula.no/sites/default/files/publications/Jorgensen.2007.2.pdf) | Checked by hand, 2026-12-28: “on average 30-40% more effort than is estimated” | 2026-12-28 | 2027-12-28 |
| `frt-spec` | 72 developers; a preprint | [arXiv 2611.20195](https://arxiv.org/abs/2611.20195) | "reduced hidden-test failures by only 8.7%" and "cut failures by 47.2%" | 2026-12-28 | 2027-06-28 |
| `frt-csv` | CSV holds displayed values | [Microsoft](https://support.microsoft.com/en-us/excel/excel-formatting-and-features-that-are-not-transferred-to-other-file-formats) | "saves only the text and values as they are displayed" | 2026-12-28 | 2027-12-28 |
| `frt-shadow` | One retailer's Hong Kong warehouse | [Davison and others 2019](https://aisel.aisnet.org/ecis2019_rp/19) | "an inadequate information system failed to support essential work practices" | 2026-12-28 | 2027-12-28 |
| `frt-delay` | 171 projects, 2006 to 2014 | [Menzies and others 2016](https://arxiv.org/abs/1609.04886) | "We found no evidence for the delayed issue effect" | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| The papers and abstracts above | Findings | Authors' copyright: short quotes |
| Microsoft support | Excel | Microsoft's: short quotes |
| openpyxl 3.1.5; our runs, 2026-12-28 | The scripts, "we" and "our" | MIT; our own words |
