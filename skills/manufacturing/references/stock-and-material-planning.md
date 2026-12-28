# Stock counts, remnants and planning material

Read this for making plate, sheet, bar, wire and hardware counts trustworthy: cycle counting, units,
which remnants to keep, what to buy and when for uneven demand, labels, and checking a stock export.

Certificates and how far to trace a heat are `shop-quality`'s; nesting and what the table makes of a
sheet, `cad-to-cut`'s; swapping a grade, `structural-and-wear-plate`'s; steel prices in a quote,
`quoting-and-selling`'s; when jobs run, `optimization-and-scheduling`'s. Screens, count classes and
part setup belong to your ERP: for Epicor, `epicor-kinetic` and `epicor-engineering-data`. A
workbook that tracks stock follows `excel-modeling`.

## Rules

1. **Measure accuracy by record, not by dollars.** A record is right when the count falls inside its
   tolerance. Total value can match while half the parts are wrong.
2. **Aim for 95% right before letting a program plan purchases** (fact `smp-95`). Below that it
   orders what you have and misses what you don't.
3. **Count a few items every day, by class, and write down why each miss happened.** Correcting the
   number without the reason buys the same error again.
4. **Keep one stock unit for each part.** Sheets for plate, feet for bar, pieces for hardware. Let
   the system convert to pounds for cost.
5. **Record use when it happens,** by hand or by scan, for one-off jobs and anything traced by heat.
   Automatic deduction suits cheap, steady material (fact `smp-flush`).
6. **Decide on remnants by worth, not by size,** and mark grade, thickness and heat number before
   the piece leaves the table. No mark, no certified job.
7. **Buy uneven material to firm orders.** Save reorder points for cheap, steady items.
8. **One system owns each number.** If the nesting program and the ERP both hold plate, pick one to
   write and let the other read.

### Counting

| Class | What's in it | Tolerance (fact `smp-tolerance`) | Example interval |
|---|---|---|---|
| A | The few parts holding most of the money | 0.5% | 60 working days |
| B | The middle | 1% | 125 |
| C | The many cheap ones | 5% | 250 |

- **The work is small.** With 200 A, 300 B and 1,500 C parts (made up), those intervals come to 3.3,
  2.4 and 6.0 a day, about 12 counts.
- **A tolerance is for scales and long counts.** Half a percent of eight sheets is nothing: a sheet
  count is right or wrong.
- **Hide the system's number from the counter,** freeze movement at that spot, and recount a miss
  before posting. A second person approves anything over tolerance.
- **Count places as well as parts:** walk one rack and list what's there. A part-by-part count never
  finds the plate nobody recorded, or the bin that should be empty.
- **Don't trust a small sample.** 48 right of 50 reads 96%, but the truth could be anywhere from 87%
  to 99%. With 196 right of 200 it's 95% to 99% (95% Wilson intervals).
- **Give each miss one reason:** not issued, wrong unit, wrong part, wrong place, scrap not
  reported, received wrong, miscounted. Fix the commonest each week. No study was found that says
  which cause leads in a fabrication shop, so your own list is the evidence.
- **Units hide the biggest errors.** A 4 × 8 ft sheet of 1/2 in steel weighs 653 lb. Issue two
  sheets as "2" on a part kept in pounds, and 1,305 lb that's gone still shows.
- **The yearly count is the accountant's call.** The IRS asks for a physical inventory "at
  reasonable intervals" (fact `smp-physical`), and an auditor may accept cycle counts with records.
  Changing how stock is valued needs Form 3115, so ask first.

### Which remnants to keep

Keep one when the chance of using it, times what it saves, beats the cost of keeping it:

`chance × (new price − scrap price − finding cost) > marking and storing cost`

Invented numbers: new steel $0.60 a pound, scrap $0.10, marking and a year's rack space $25, finding
it later $10.

| Remnant, 24 × 36 in | Weight | Saved if used | Chance needed |
|---|---|---|---|
| 1/2 in | 122.5 lb | $51.26 | 49% |
| 1/8 in | 30.6 lb | $5.31 | never pays |

- **One weight works better than one size.** At those numbers and an even chance, the cut-off is 120
  lb in every thickness: 23.5 ft² of 1/8 in, 5.9 ft² of 1/2 in, 2.9 ft² of 1 in.
- **In a costlier grade, keep smaller pieces.** At $2.00 new and $0.50 scrap it falls to 40 lb. Set
  one weight a grade, and work it out again when steel moves.
- **Find the chance in your own records:** of last year's remnants, how many were cut again? Scrap
  what has sat past the age by which most were used.
- **Give each piece its own number, place and row.** "Remnants, 1,400 lb" can't be nested or found.
- **The heat number decides which jobs can use it.** Whether a job needs tracing at all is in its
  contract (`shop-quality`). Iowa's bridge rules, for one, allow stock that can be identified by
  heat number and mill test report (fact `smp-iowa`): an unmarked remnant can't be.
- **Customers' plate stays theirs.** Its own place and owner's name, no value in your books, and
  their word on who keeps the drops.

### What to buy, and when

| Demand | Such as | Plan it by |
|---|---|---|
| Steady and cheap | Bolts, wire, gas, abrasives | Two bins: when the first runs out, open the second and reorder |
| Steady and costly | A sheet size in most jobs | Reorder point: use over the lead time plus a buffer |
| Uneven | Thick plate, odd grades | Firm orders, bought job by job |

**Test for uneven** (fact `smp-lumpy`): months divided by months with demand above 1.32, **and** the
squared ratio of spread to mean, among months with demand, above 0.49. A made-up year of sheets: 0,
0, 1, 0, 0, 0, 12, 0, 2, 0, 0, 11.

- Demand in 4 of 12 months gives 3.00. Sizes 1, 12, 2 and 11 give 0.60. It's lumpy.
- The usual reorder formula, two months' lead time and a 1.65 factor, says 15 sheets, about 7 months
  of average use. The most any two months took was 12: it overbuys here. An order for 20 still beats
  it.
- The average size over the average gap, 6.5 ÷ 3, with the Syntetos-Boylan correction of 0.95 (fact
  `smp-sba`), is 2.06 sheets a month: good for a yearly budget or a supplier's blanket order, no use
  for next week. A program's Croston forecast can differ a lot on a year this short: smoothed by 0.1
  from the first demand, ours said 0.95.

**Settings that go wrong:** a lead time nobody has checked against receipts; a minimum equal to the
maximum, which orders constantly; fixed lots on uneven plate, which leave remnants; two settings
that each deduct material (fact `smp-twice`). Plate shared by several jobs is charged to each by the
area it used, drop included, by one written rule.

### Labels

- **Put a readable line beside every code:** part, grade, thickness, size, heat, place. A scanner
  with a dead battery shouldn't stop a cut.
- **Two-dimensional codes** (Data Matrix, QR) hold a heat number in little space and need a camera
  scanner. GS1, the barcode body, endorses its own versions for permanent marks on parts (fact
  `smp-gs1`). Inside your shop a plain code with your own number is enough; GS1's matter when a
  customer's order asks.
- **Try the tag first.** Leave samples of ink, tag and glue on plate in the weather, the oil and the
  plasma dust for a month before buying a printer.

### Checking a stock export

Works on Windows 11 (`py check_stock.py stock.csv`) and Linux (`python3 check_stock.py stock.csv`).
Rename your export's columns to match. On a company PC, IT decides whether Python may run and which
AI tools may hold the file; no tool posts adjustments by itself.

```python
"""List what's wrong in an exported stock file. Usage: python check_stock.py stock.csv"""

import csv
import datetime as dt
import math
import sys
from pathlib import Path

NEEDED = {"part", "on_hand", "uom", "abc_code", "is_remnant", "heat", "last_count"}
DAYS = {"A": 85, "B": 175, "C": 350}  # calendar days between counts: set your own


def check_row(row: dict[str, str], today: dt.date) -> list[str]:
    found = []
    try:
        count = float(row["on_hand"].replace(",", ""))
        if not math.isfinite(count):
            raise ValueError
        if count < 0:
            found.append("negative on hand")
        if row["uom"] == "SHEET" and count != int(count):
            found.append("part of a sheet")
    except ValueError:
        found.append(f"on_hand isn't a number: {row['on_hand']!r}")
    if row["abc_code"] not in DAYS:
        found.append(f"no count class: {row['abc_code']!r}")
    if row["is_remnant"].upper() == "Y" and not row["heat"]:
        found.append("remnant with no heat number")
    try:
        age = (today - dt.date.fromisoformat(row["last_count"])).days
        if age < 0 or age > DAYS.get(row["abc_code"], 350):
            found.append("last count is in the future" if age < 0 else f"counted {age} days ago")
    except ValueError:
        found.append(f"last_count isn't a YYYY-MM-DD date: {row['last_count']!r}")
    return found


def main(name: str) -> int:
    rows = problems = 0
    with Path(name).open(newline="", encoding="utf-8-sig", errors="replace") as file:
        reader = csv.DictReader(file)
        missing = NEEDED - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"missing columns: {', '.join(sorted(missing))}")
        for raw in reader:
            rows += 1
            row = {key: (raw[key] or "").strip() for key in NEEDED}
            for problem in check_row(row, dt.date.today()):
                problems += 1
                print(f"line {reader.line_num}: {ascii(row['part'])}: {problem}")
    print(f"{rows} rows read, {problems} problems")
    return 1 if problems or not rows else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
```

## Mistakes

- **Turning on material planning to fix bad counts.** It multiplies them.
- **Quoting a store's error rate for a shop.** Most published figures come from retail.
- **One remnant size for every thickness and grade.**
- **Charging the cost of finding a remnant to the ones never used.** It's spent only on reuse.
- **Weighing hardware to count it** without checking one piece's weight for that lot.
- **Copying barcode standards' tables into a work instruction.** They're copyrighted: link them.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Traced stock | Remnants on certified jobs with no heat number | `BLOCKER` | Quarantine; prove it or scrap it |
| Record accuracy | Planning runs and nobody knows the percentage | `BLOCKER` | Count 200 records at random |
| Reasons | Adjustments posted with no reason | `GAP` | Require one |
| Units | Fractions of a sheet, or plate held in pounds | `GAP` | One unit a part |
| Two owners | ERP and nesting totals that differ | `DRIFT` | Name the owner; read one way |
| Remnant rule | A size limit older than the last price move | `DRIFT` | Work out the weight again |
| Class C | Bolts counted as often as plate | `OVER` | Two bins |
| Yearly count | Whether the auditor accepts cycle counts | `UNVERIFIABLE-HERE` | Ask, in writing |

## Why

- **The advice:** small daily counts with reasons, one unit, remnants by weight, uneven plate bought
  to orders.
- **The reason:** planning subtracts stock from need, so a wrong count is a wrong order. The one
  field experiment in a manufacturing stockroom tied errors to value and quantity on hand, not to
  how often a part moved (fact `smp-experiment`).
- **What others do:** a yearly shutdown count, quick to grasp and liked by auditors. It finds errors
  a year late, with no cause. Some makers let the system deduct material at completion, which saves
  keystrokes on steady products.
- **What it costs:** twelve counts at five minutes each is an hour a day, and scanning at the saw
  and table.
- **When to choose differently:** a shop with a rack and one buyer can look at the rack. Count
  everything once first if records are mostly wrong: daily counts take months to reach every part.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `smp-95` | 95% before planning by program | [Rossetti and others, 2001](https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/7/795/files/2016/08/ierc_2001_a_kurgand.pdf) | Checked by hand, 2026-12-28: “accurate inventory records (95% accurate and above) are a prerequisite” | 2026-12-28 | 2027-12-28 |
| `smp-tolerance` | APICS's, as the same review cites them | [Rossetti and others, 2001](https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/7/795/files/2016/08/ierc_2001_a_kurgand.pdf) | Checked by hand, 2026-12-28: “tolerance of 0.5%, 1%, and 5% respectively” | 2026-12-28 | 2027-12-28 |
| `smp-experiment` | Sheppard and Brown, 1993, as the review reports it | [Rossetti and others, 2001](https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/7/795/files/2016/08/ierc_2001_a_kurgand.pdf) | Checked by hand, 2026-12-28: “do play a role in determining the likelihood of error” | 2026-12-28 | 2027-12-28 |
| `smp-flush` | When automatic deduction fits | [Microsoft](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/flushing-principles) | "the materials are low-value materials, there are no tracking requirements" | 2026-12-28 | 2027-12-28 |
| `smp-twice` | Clashing settings | [Microsoft](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-parameters-manufacturing-execution) | "materials might be deducted from inventory two times or not at all" | 2026-12-28 | 2027-12-28 |
| `smp-physical` | Physical count, US tax | [IRS Publication 538](https://www.irs.gov/publications/p538) | "You must take a physical inventory at reasonable intervals" and "you must file Form 3115" | 2026-12-28 | 2027-12-28 |
| `smp-iowa` | Stock for state bridges | [Iowa DOT 2408](https://ia.iowadot.gov/erl/current/GS/content/2408.htm) | "can be identified by heat number and mill test report" | 2026-12-28 | 2027-12-28 |
| `smp-lumpy` | The cut-offs | [Solis and others, 2012](https://www.msc-les.org/proceedings/mas/2012/MAS2012_367.pdf) | Checked by hand, 2026-12-28: “lumpy demand: ADI > 1.32, CV2 > 0.49” | 2026-12-28 | 2027-12-28 |
| `smp-sba` | Correction of 1 − α ÷ 2, here α = 0.1 | [fable's manual](https://search.r-project.org/CRAN/refmans/fable/html/CROSTON.html) | "Syntetos-Boylan approximation" | 2026-12-28 | 2027-12-28 |
| `smp-gs1` | Marks on parts, release 26.0 | [GS1 General Specifications](https://ref.gs1.org/standards/genspecs/) | Checked by hand, 2026-12-28: “in direct part marking applications is endorsed by GS1” | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| Rossetti, Collins and Kurgund, a review of cycle counting | Accuracy, tolerances, causes | Authors' copyright; short quotes |
| Microsoft Learn | Automatic deduction | CC BY 4.0; short quotes |
| IRS; Iowa DOT | Physical counts; heat numbers | US government work; state's, short quote |
| Solis and others; fable's manual | Uneven demand | Theirs; own words, short quotes |
| GS1 General Specifications 26.0 | Part marks | GS1's copyright; one short quote |
