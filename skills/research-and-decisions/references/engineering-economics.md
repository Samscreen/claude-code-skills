# Engineering economics

Read this for whether spending money pays: a machine, a repair, a tool, a lease or a part that lasts
longer. It covers present and annual worth, rate of return, payback, inflation, tax write-offs, make
or buy, repair or replace, the cost of downtime, and deciding on guesses.

`checking-and-deciding` says how to weigh options and sources, `quoting-and-selling` in
`manufacturing` sets a price, and `buying-machines` there writes the order. It builds on
`probability-and-statistics` in `data` for expected values, and on ordinary algebra. An accountant
decides what the tax law allows. This says what to ask them.

## Rules

### The basics

- **Money has a date.** At 10% a year, $1,100 next year is worth $1,000 today. The rate is what the
  money would earn in its next best use, or what it costs to raise.
- **Present worth (NPV)** is every cash flow moved to today and added. **Annual worth** is the same
  sum spread evenly over the years. They agree.
- **Rate of return (IRR)** is the rate that makes present worth zero.
- **Only differences count.** Leave out money that's the same whichever way you choose, and a **sunk
  cost**, money that's gone either way (fact `eec-sunk`).
- **Fixed costs** stay when volume moves, **variable costs** follow it, **marginal cost** is the
  next unit's, and **overhead** is shared cost spread by a formula, so one decision rarely saves it.

### The rules

1. **Write each choice as dated cash flows first,** "do nothing" included. Look for training,
   freight, floor work, scrap value, and the old machine's sale price.
2. **Decide by present or annual worth, and use rate of return to explain it.** Between two choices,
   take the return on the extra money.
3. **Count the sign changes before you trust a rate of return.** By Descartes' rule, one change
   means one answer (fact `eec-signs`). A cleanup cost at the end makes a second change, so there
   may be two answers or none, and a spreadsheet still shows one, picked by its starting guess (fact
   `eec-sheetirr`).
4. **Know where the spreadsheet puts time zero.** `NPV()` treats its first value as one period away
   (fact `eec-sheetnpv`). Put today's cost outside the function.
5. **Never mix real and nominal.** They're tied by Fisher's equation, 1 + nominal = (1 + real) × (1
   + inflation). Quotes, loans and leases are in future dollars: use a nominal rate. Savings figured
   at today's prices need a real one (fact `eec-real`). $10,000 a year for ten years, with an 8%
   nominal rate and 3% inflation, is worth $77,800. Mixing them gives $67,100.
6. **Compare over the same years.** Annual cost handles unequal lives only if you'd buy the short
   one again at about the same price.
7. **For repair or replace, charge the old machine what its sale would leave you today,** after tax,
   not its book value or what you paid. One already written off is taxed on the whole price: at 21%,
   a $40,000 sale leaves $31,600. If its costs are rising, compare next year's with the new one's
   lowest annual cost.
8. **For make or buy, count only the cost that goes away,** and charge a full machine for the work
   it displaces. Rank work by margin per hour of the scarce machine (fact `eec-scarce`).
9. **Price downtime by what's lost.** On a bottleneck with orders waiting, that's the lost margin.
   On a machine with slack, it's overtime and freight, which can be near zero.
10. **For lease or buy, first decide that you want the machine.** Then discount the after-tax lease
    and loan flows at the after-tax borrowing rate, and count who owns it at the end.
11. **Test the guess that could change the answer.** Find the value where the choice flips and ask
    if it's likely. A test or a study is never worth more than perfect information.

### Which method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| Present worth | Any choice over one set of years | Lives differ |
| Annual worth | Unequal lives, bought again | The need ends, or the price moves |
| Rate of return | Explaining one project | Signs change twice, or sizes differ |
| Modified rate of return | One answer, at a stated reinvestment rate | Still can't rank by size |
| Savings over investment | Rationing money over separate projects | Choices exclude each other |
| Payback | Short of cash, or fast-dating gear | Used to rank: it ignores later years (fact `eec-payback`) |
| Break-even | One unknown | Two move together |

With level savings, a 4-year payback returns 7.9% if the machine lasts 5 years, 21.4% at 10 and
24.7% at 20. Payback never asks for the life.

### US tax write-offs, checked December 29, 2026

A write-off is worth the tax it saves, and when.

| Question | What the source says |
|---|---|
| Expensing limit, tax years beginning in 2026 | $2,560,000, falling dollar for dollar past $4,090,000 placed in service (fact `eec-now`) |
| The same for 2027 | $2,640,000 and $4,230,000 (fact `eec-next`) |
| Can it make a loss? | Expensing can't: it stops at business income, and the rest carries to next year (fact `eec-income`). Bonus has no such stop |
| Bonus depreciation | 100% for property acquired after January 19, 2025 (fact `eec-bonus`). New, or used if you never used it and a related party didn't sell it. It applies unless you elect out |
| Ordered by January 19, 2025? | From stock on a binding contract, the contract date usually decides (fact `eec-contract`). **Built to order, it's when real work on it began,** or, if you choose, when you'd paid or owed over 10% (fact `eec-built`) |
| Acquired by then? | 40% if placed in service in 2025, 20% in 2026 (fact `eec-step`), none after (fact `eec-end`). A few big, slow-built items run a year behind |
| A factory building | Its own 100% allowance if you elect it: building starts after January 19, 2025 and before 2029, and it's in use before 2031 (fact `eec-building`). Not offices, not a landlord, and taxed back if its use changes within 10 years |
| The state | It may not follow. New York corporations add back the bonus and the factory allowance (fact `eec-state`), and the form doesn't list expensing |

**Take to the accountant** the order and its cancellation terms, the date work on the machine began,
what you'd paid by then, the in-service date (ready for use), this year's taxable income and the
state.

### Worked examples

**A cheap part or one that lasts.** The plain part costs $500 and lasts 4 months, the hard one
$2,400 and 14 months. A change takes 3 hours at $60. By yearly count: the plain part costs 3 × $680
= $2,040, the hard one 12/14 × $2,580 = $2,211, so buy the plain one. If the stopped machine also
loses $400 an hour, it's $5,640 against $3,240, and the hard part wins. By setting them equal, the
choice flips at $27 an hour lost.

**Two rates of return.** Pay $20,000, collect $51,000 in a year, then pay $31,500 to clean up.
Present worth is zero at 5% and at 50%. At a 12% cost of money it's +$424, and at 3% it's −$177. A
spreadsheet that shows "5%" would have you turn down a project that pays. By factoring, 1.05 and
1.50 add to 51/20 and multiply to 31.5/20, which checks both.

**What the acquired date is worth.** A $300,000 machine, 7-year property, 21% tax, 10% rate. Written
off at once, the saving is worth $63,000/1.1 = $57,273. With 20% bonus and the rest on the 7-year
table it's $47,816. So the date is worth $9,457. A firm under the expensing limit with enough income
gets the first figure either way.

```python
def npv(rate, flows):                       # flows[0] is today
    return sum(f / (1 + rate) ** t for t, f in enumerate(flows))

def all_rates(flows, lo=-0.9, hi=10.0, steps=9973):
    """Every rate of return from lo to hi, not only the first one found."""
    out, h = [], (hi - lo) / steps
    for k in range(steps):
        x, y = lo + k * h, lo + (k + 1) * h
        if npv(x, flows) * npv(y, flows) < 0:
            for _ in range(60):
                m = (x + y) / 2
                x, y = (m, y) if npv(x, flows) * npv(m, flows) > 0 else (x, m)
            out.append(x)
    return out

odd = [-20_000, 51_000, -31_500]
r = all_rates(odd)
assert len(r) == 2 and abs(r[0] - 0.05) < 1e-6 and abs(r[1] - 0.50) < 1e-6
assert npv(0.12, odd) > 0 > npv(0.03, odd)
small, big = [-10_000] + [3_500] * 5, [-30_000] + [9_300] * 5
extra = [b - s for s, b in zip(small, big)]
assert all_rates(small)[0] > all_rates(big)[0]      # the small one has the higher return
assert npv(0.10, big) > npv(0.10, small)            # the big one earns more money
assert all_rates(extra)[0] > 0.10                   # because the extra $20,000 pays
```

### Second checks

- Add the flows at 0%. If the total is negative, no usual project pays.
- Work it as present and as annual worth. The choice must match.


## Mistakes

- **Ranking by rate of return.** $10,000 at 22% can earn less than $30,000 at 17%.
- **Spending on because so much is spent.** Compare the cost to finish with the worth of finishing.
- **Pricing a saved hour at the shop rate** when the hour won't be sold or taken off the payroll.
- **Buying for the write-off.** At a 21% tax rate, a dollar written off still costs 79 cents.
- **Taking the order date as the tax date** for a machine built to order.


## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Time zero | Today's cost inside a spreadsheet `NPV()` | GAP | Move it outside |
| Rate and dollars | Today's prices with a loan rate | GAP | Match real with real |
| Two sign changes | One rate of return shown | GAP | Show present worth across rates |
| Base case | No "do nothing", or no resale value | GAP | Add both |
| Tax figure | No year, acquired date or source | BLOCKER | Accountant confirms before signing |

| Age | Rates, prices or limits over a year old | DRIFT | Look them up again |

## Why

### Present worth decides, not rate of return

**The advice.** Choose by present or annual worth, then report the return.

**The reason.** The return is a percentage, and you spend dollars. Earning it to the end also needs
the money that comes back to earn it again (fact `eec-reinvest`).

**What others do and why.** Many firms rank by return, since it needs no agreed cost of money.

**What it costs.** You have to agree on a rate.

**When to choose differently.** One ordinary project: either gives the same yes or no.

### Payback is a cash test

**The advice.** Use it to ask how long money is tied up, never to rank.

**The reason.** A 4-year payback can mean 8% or 25%.

**What others do and why.** Shops use a 2-year limit: later forecasts are guesses.

**What it costs.** Slow-paying choices need a longer talk.

**When to choose differently.** When running out of cash is the danger, payback comes first.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eec-sunk` | Sunk costs don't affect a choice | [NIST Handbook 135](https://nvlpubs.nist.gov/nistpubs/hb/2022/NIST.HB.135e2022.pdf) | "Sunk costs cannot be changed by the selection of any project alternative" | 2026-12-29 | 2028-12-29 |
| `eec-signs` | One sign change, one rate of return | [Simerská, 2008](https://dml.cz/bitstream/handle/10338.dmlcz/702871/PANM_14-2008-1_24.pdf) | "Exactly one sign change in S implies a unique IRR." | 2026-12-29 | 2028-12-29 |
| `eec-sheetirr` | Excel's `IRR` iterates from a guess | [Microsoft](https://support.microsoft.com/en-us/office/irr-function-64925eaa-9988-495b-b290-3ad0c163c1bc) | "Starting with guess, IRR cycles through the calculation" | 2026-12-29 | 2027-12-29 |
| `eec-sheetnpv` | Excel's `NPV` starts one period early | [Microsoft](https://support.microsoft.com/en-us/office/npv-function-8672cb67-2576-4d07-b67b-ac28acf2a568) | "The NPV investment begins one period before the date of the value1 cash flow" | 2026-12-29 | 2027-12-29 |
| `eec-real` | Real rates go with today's dollars | [OMB, 2026 rates](https://www.whitehouse.gov/wp-content/uploads/2026/03/CircularA-94Appendix-C.pdf) | "These real rates are to be used for discounting constant-dollar flows" | 2026-12-29 | 2027-12-29 |
| `eec-scarce` | Rank by margin per scarce unit | [NIST](https://xlinux.nist.gov/dads/HTML/fractionalKnapsack.html) | "Take as much as possible of the material that is most valuable per unit volume." | 2026-12-29 | 2028-12-29 |
| `eec-payback` | Payback ignores what comes after | [NIST Handbook 135](https://nvlpubs.nist.gov/nistpubs/hb/2022/NIST.HB.135e2022.pdf) | "savings occurring after the point in time in which payback is reached" | 2026-12-29 | 2028-12-29 |
| `eec-reinvest` | The return assumes reinvestment at itself | [NIST Handbook 135](https://nvlpubs.nist.gov/nistpubs/hb/2022/NIST.HB.135e2022.pdf) | "The IRR implicitly assumes that interim proceeds (savings) will be reinvested at the calculated rate of return" | 2026-12-29 | 2028-12-29 |
| `eec-now` | 2026 expensing limits | [Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) | "placed in service during the 2026 taxable year exceeds $4,090,000" | 2026-12-29 | 2027-12-29 |
| `eec-next` | 2027 expensing limits | [Rev. Proc. 2026-35](https://www.irs.gov/pub/irs-drop/rp-26-35.pdf) | "placed in service during the 2027 taxable year exceeds $4,230,000" | 2026-12-29 | 2027-12-29 |
| `eec-income` | Expensing stops at business income | [IRS Pub. 946](https://www.irs.gov/publications/p946) | "is limited to the taxable income from the active conduct of any trade or business" | 2026-12-29 | 2027-12-29 |
| `eec-bonus` | 100% bonus is permanent law now | [Notice 2026-11](https://www.irs.gov/pub/irs-drop/n-26-11.pdf) | "permanent 100 percent additional first year depreciation deduction for qualified property acquired" | 2026-12-29 | 2027-12-29 |
| `eec-contract` | The contract date counts | [Notice 2026-11](https://www.irs.gov/pub/irs-drop/n-26-11.pdf) | "property is not treated as acquired after the date a written binding contract is entered into" | 2026-12-29 | 2027-12-29 |
| `eec-built` | Built to order counts from the work | [26 CFR 1.168(k)-2](https://www.ecfr.gov/current/title-26/section-1.168%28k%29-2) | "is not acquired pursuant to a written binding contract but is considered to be self-constructed property" | 2026-12-29 | 2027-12-29 |
| `eec-step` | 20% in 2026 for older property | [Public Law 115-97](https://www.congress.gov/115/plaws/publ97/PLAW-115publ97.htm) | "service after December 31, 2025, and before January 1, 2027, 20 percent" | 2026-12-29 | 2027-12-29 |
| `eec-end` | None for older property from 2027 | [Notice 2026-11](https://www.irs.gov/pub/irs-drop/n-26-11.pdf) | "placed in service before January 1, 2027 (January 1, 2028, for certain property" | 2026-12-29 | 2027-12-29 |
| `eec-building` | Factory building dates | [Notice 2026-16](https://www.irs.gov/pub/irs-drop/n-26-16.pdf) | "placed in service after July 4, 2025, and before January 1, 2031" | 2026-12-29 | 2027-12-29 |
| `eec-state` | New York adds the bonus back | [NY CT-399 instructions](https://www.tax.ny.gov/forms/html-instructions/2026/ct/ct399i-2026.htm) | "the depreciation modifications disallow the federal depreciation deductions listed above" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST Handbook 135, OMB Circular A-94 | Methods, rates | US government work |
| IRS, eCFR, Congress and New York tax pages | Write-offs | Government work, cited |
| Microsoft, NIST's Dictionary of Algorithms and Data Structures, Simerská | Spreadsheets, ranking by the scarce unit, signs | Cited |

**Not read or verified:** NIST's 2026 discount factors weren't found; 2025's were. No rule replacing
Notice 2026-11 was found. Other states weren't checked. The 2-year payback habit and rule 11's test
are the author's judgment. The code was run here on Python 3.14. No licensed or academic expert in
this field has reviewed this.
