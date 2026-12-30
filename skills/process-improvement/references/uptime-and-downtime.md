# Uptime and downtime

Read this for how much of the time a machine makes good parts and what stops it: one time model from
the calendar down, OEE, TEEP, availability and use, reason codes, logging by hand or from the
machine, arc-on and spindle time, what an hour down costs, and procedures for any of it.

`machine-data` in `operations` gets the readings off a control, `machine-upkeep` in `manufacturing`
fixes and maintains, `reliability-and-risk` has failure statistics, `workplace-and-flow-tools` cuts
changeovers, and `work-instructions` owns how to write a procedure. It builds on `time-study`, whose
readings, with no allowance added, give the ideal time.

## Rules

**A target for uptime never outranks a guard, an interlock or a lockout.** If a guard comes off or a
hand goes where the machine moves, lock it out first (fact `upt-lockout`; exceptions in
`machine-safety`, in `manufacturing`). A sensor inside a cabinet is a qualified person's job.

### The basics

1. **Count the minutes, then name the biggest loss.** The percentage is a by-product.
2. **Start with the machine work waits for.** Time saved anywhere else ships nothing more.
3. **Log what stopped the machine, never who.** Codes used for blame turn into guesses.
4. **Fix one thing, then log again.** A log nobody acts on is waste.

**OEE** (overall equipment effectiveness) is good parts at the ideal speed over the time you planned
to run. **TEEP** (total effective equipment performance) is the same over every hour of the
calendar. **Availability** is running time over planned time. **Use** or **utilization** has no
fixed meaning: ask "over what?".

**To try it:** one machine, one paper sheet, seven reasons, two to four weeks, before any software.
It worked if nearly every minute has a reason and one loss shrank, with as many good parts shipped.
By a quarter, fix three losses, then add a machine. Stop if someone's written up from a sheet, or
nothing's fixed by week four.

### What a procedure on this needs

| | Logging downtime and its reasons | Reporting uptime or OEE |
|---|---|---|
| **Purpose** | Find what to fix on the machine that limits shipping | Show whether fixes worked, against the same machine's past |
| **Who** | Operator marks; supervisor asks about blanks that day; one owner keeps the codes | One person computes; operators and supervisor see it first; a manager clears what they can't |
| **Steps** | Fill in the top; mark each stop from the last good part, with what stopped it first; tally short stops; at shift change, close an open stop and start it again on the next sheet; fill in the counts; total by reason; pick one to fix | Close the hours and counts; ideal hours = the sum over parts of all pieces, good and bad, × that part's ideal time; check the levels; compute by the definition; show the top three losses, no-orders hours and parts shipped; assign one; review the last |
| **Record** | The sheet below, top and bottom filled in | Hours at each level, reasons, definition, action and its owner |
| **Limits, safety** | Mark it once it's safe; no names; kept apart from the pay clock | Which machine; which stops are planned; ideal times, never standard times; never for pay |
| **People told** | Operators, and the union first if there is one: what it's for, who sees it, what got fixed | Any change of definition, with both figures shown |
| **Checked by** | Someone watches an hour and compares | Good parts match what the next step received, plus what's still waiting |
| **Fails when** | Over about ten codes, or "?" and blanks pass 10% | The figure rises but shipments don't |

### One time model

Every measure is a level over another. Made-up week, one machine:

| Level | Hours | What was taken off to get here |
|---|---|---|
| Calendar | 168 | |
| Open | 80 | Nights, weekend |
| Planned to run | 63 | No orders 8, breaks 5, maintenance 4 |
| Running | 40 | Changeovers 12, breakdowns 6, waiting 5 |
| At ideal speed | 37.5 | Short stops and slow running: 1,500 parts × 1.5 min |
| Good parts | 36.75 | 30 bad parts |

- **Availability** 40/63 = 63.5%. **Performance** 37.5/40 = 93.8%. **Quality** 1,470/1,500 = 98%.
- **OEE** = 36.75/63 = **58.3%**, the three multiplied.
- **TEEP** = 36.75/168 = 21.9%. **Running over open** = 40/80 = 50%.

**Same week, three "OEEs":** 45.9% over open time, 58.3% as above, 72.1% if changeovers count as
planned. The parts shipped are the same. Write the definition down, and leave changeovers inside.

### 85%: where it came from

Seiichi Nakajima's TPM book (1984, in English 1988) gave over 90%, 95% and 99% for the three parts,
and over 85% together (fact `upt-target`). But 0.90 × 0.95 × 0.99 = **84.6%**: a plant at all three
floors misses it. He's said to have noted that every winner of a Japanese TPM prize topped it (fact
`upt-prize`): plants picked for doing well. **It's one author's aim, not a survey.** 884 machines at
23 Swedish companies averaged 65%, by a generous count (fact `upt-average`). Beat your last quarter.

### The traps

1. **OEE can't see demand** (fact `upt-over`). Take orders for 200 one-minute parts in a 480-minute
   day. With no-orders time left in, OEE tops out at 41.7%, and at 90% it makes 432: 232 nobody
   ordered. Take 240 minutes out as no orders, as this model does, and the same 200 parts read 83%.
   So report no-orders hours and parts shipped too.
2. **It rises when planned stops are redefined.** If planned hours fell, ask why.
3. **High use of a machine that isn't the bottleneck** builds stock and hides the real limit. Ask
   whether the next step ever waits.
4. **100% performance or quality is usually a blank.** In that Swedish study 80% of machines showed
   exactly 100% performance (fact `mdt-oee`), the system's default. Then OEE is only availability.
5. **A soft ideal time** lifts performance. Use that part's best steady time, **never the standard
   time** in the quote or router: its allowance hides the small stops OEE is there to show. In the
   week above, a 15% allowance (1.725 min) makes performance 107.8% and turns 58.3% into 67.1%.
6. **Never average percentages.** Add hours, then divide.

### Reasons, and the sheet

Seven to start. 6 and 7 come out of planned time, the rest don't. Split one only if it's a top loss.

| Code | Means | Goes to |
|---|---|---|
| 1 Setup | Last good part to first good part: tools, plate, trial cuts | Supervisor |
| 2 Waiting | Material, crane, print, program, approval | Planning, engineering |
| 3 No operator | Helping elsewhere, absent | Supervisor |
| 4 Broken | Machine, tooling, air, power, or a consumable failing mid-job | Maintenance |
| 5 Quality | Rework, or a bad part mid-run | Quality |
| 6 Planned | Break, meeting, maintenance | Nobody, unless it grows |
| 7 No orders | Nothing to run | Sales, planning |
| ? | Don't know: an honest answer | Supervisor asks that day |

**Top,** in shop clock time, with 30 minutes' unpaid lunch left out of the 480:

```text
Table 1, Dec 1, day shift, 7:00 to 3:30, 480 minutes
Start  Stop   Min  Code  Note
 7:00   7:35   35  1     New plate, consumables
 8:50   9:10   20  2     Crane busy
 9:30   9:50   20  6     Breaks
10:45  11:20   35  4     Height control fault
 1:05   1:20   15  3     Helping at shear
 2:00   2:25   25  2     No plate cut list
```

**Short stops,** under 5 minutes: 12 marks, about 2 minutes each. **Bottom,** the counts:

| Part | Good | Bad | Ideal min each | Ideal min, all | Ideal min, good |
|---|---|---|---|---|---|
| A | 116 | 4 | 1.5 | 180 | 174 |
| B | 44 | 0 | 2.5 | 110 | 110 |

- **Availability:** planned 480 − 20 = 460, stopped 130, running 330: 71.7%.
- **Performance:** 290/330 = 87.9%. The short stops (24) and slow running (16) are the 40 lost here.
- **Quality:** 284/290 = 97.9%. **OEE:** 284/460 = 61.7%.
- **Fix first:** waiting (45), not the fault everyone remembers (35).

### Collecting it, by machine

Paper catches reasons and misses short stops (fact `upt-short`). A machine catches every stop and no
reasons. Use both.

| Machine | Counts as running | What fools it |
|---|---|---|
| Cutting table | Torch or beam on, or moving in a program | A program held at a pause |
| Welder | Arc on | Fit-up and grinding, which are work too |
| Press brake | Ram strokes | Strokes with no part; long handling between them |
| Machining center | Spindle under load | "Active" in MTConnect means only that it's executing (fact `upt-active`): air cuts, tool changes and warm-up count |

**Arc-on time isn't a score.** For hand-held MIG, a welding institute prints 30 to 45%, setup left
out (fact `upt-arc`), and a maker says 10 to 12% is average (fact `upt-arclow`). Set no target: see
what keeps the arc off.

### What an hour down costs

- **The machine everything waits for:** the sale price less material and other per-piece costs,
  times the good parts lost, plus the repair and any late charges. At $90 left a part and 20 an
  hour, that's $1,800 before the repair. If overtime wins the parts back, count its cost instead.
- **Any other machine:** the repair, and nothing more while parts are waiting for the next step and
  this machine has spare hours to catch up.
- **Never the shop rate.**

**Fix first,** at the bottleneck, what gives back the most hours for the money. In the Swedish data,
90% of stop time with a reason was work around the machine, such as changeovers (fact `upt-people`).

### Uptime from failures

12 failures in 520 planned hours, 60 hours down, 40 of them waiting for a person or a part. **Mean
time between failures** (MTBF) is 460/12 = 38.3 hours, mean time to repair (MTTR) 1.7, and mean down
time 5.0. **Inherent** availability, 95.8%, leaves the waiting out, and **operational**, 88.5%,
keeps it (fact `upt-ao`). Halving the wait gains 20 hours, halving repair 10. Few failures say
little: the true mean lies between 22 and 74 hours (95%). A drop from 12 to 6 next quarter happens
by luck 12% of the time.

```python
from math import comb, isclose, prod

def factors(planned, stopped, parts):
    """Minutes, and (good, bad, ideal minutes each) for every part number."""
    running = planned - stopped
    ideal = sum((good + bad) * each for good, bad, each in parts)
    good_ideal = sum(good * each for good, bad, each in parts)
    assert good_ideal <= ideal <= running <= planned    # else a count or an ideal time is wrong
    return running / planned, ideal / running, good_ideal / ideal

day = factors(460, 130, [(116, 4, 1.5), (44, 0, 2.5)])
assert isclose(prod(day), 284 / 460) and [round(f, 3) for f in day] == [0.717, 0.879, 0.979]
week = factors(63 * 60, 23 * 60, [(1470, 30, 1.5)])
assert round(prod(week), 3) == 0.583
luck = sum(comb(18, k) for k in range(7)) / 2**18       # 12 then 6, if nothing changed
assert round(luck, 2) == 0.12
```

### Second checks

- The levels fall in order and add back to the calendar.
- Good parts × ideal time ÷ planned time equals the three factors multiplied.

## Mistakes

- **One OEE for the whole shop.** It hides the machine that matters.
- **Docking pay for downtime.** Waiting around for a repair is paid work (fact `tst-wait`).
- **Letting maintenance slide.**

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | Jams cleared, or guards off, to save uptime | BLOCKER | Stop, lock out, drop the target |
| Definition | No written list of planned stops | GAP | Write it, restate last quarter |
| Defaults | Performance or quality at exactly 100% | GAP | Enter ideal times and scrap |
| Reasons | "?" and blanks over 10% | GAP | Ask the same day, recut the codes |
| Action | Nothing fixed in a month | GAP | Fix one, or stop logging |
| Ideal times | An allowance in them, or performance over 100% | GAP | Take it out, restate |
| Ideal times | Tooling or material changed | DRIFT | Time again, no allowance |

## Why

### Hours by reason before a percentage

**The advice.** Lead with "12 hours of setups", then the OEE.

**The reason.** A percent moves when its definition does.

**What others do and why.** One number fits a dashboard.

**What it costs.** No ranking.

**When to choose differently.** A customer asks for OEE: send both.

### Paper before sensors

**The advice.** Two to four weeks by hand first.

**The reason.** You learn which codes work. In the Swedish data, almost half the losses had no
usable reason (fact `upt-nocode`).

**What others do and why.** Monitoring, since people forget.

**What it costs.** Missed short stops.

**When to choose differently.** Unattended machines.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `upt-target` | Nakajima's figures, second hand | [Emerson](https://www.emerson.com/is/content/emerson/en/corporate/shared-assets/documents/introduction-to-overall-equipment-effectiveness.pdf) | "Availability >90% Productivity >95% Quality >99% OEE >85% Source: Nakajima" | 2026-12-29 | 2028-12-29 |
| `upt-prize` | The prize winners, second hand | [Vorne](https://oee.com/world-class-oee) | "all of the companies winning the Distinguished Plant Prize" | 2026-12-29 | 2027-12-29 |
| `upt-average` | A measured average, planned stops left out | [Hedman, thesis, 2016](https://publications.lib.chalmers.se/records/fulltext/239660/239660.pdf) | "the overall median OEE of all 23 companies is 70%, whereas the average OEE is 65%" | 2026-12-29 | 2028-12-29 |
| `upt-people` | Stops are around the machine | [Hedman and others, 2016](https://research.chalmers.se/en/publication/246913) | "could be directly related to supporting activities performed by operators" | 2026-12-29 | 2028-12-29 |
| `upt-nocode` | Losses with no reason | [Hedman and others, 2016](https://research.chalmers.se/en/publication/246913) | "Almost half of the recorded OEE losses could not be classified" | 2026-12-29 | 2028-12-29 |
| `upt-over` | OEE ignores demand | [JIEM paper](https://www.jiem.org/index.php/jiem/article/download/537/425) | "high utilization of the machine is encouraged regardless of the customer demand" | 2026-12-29 | 2028-12-29 |
| `upt-short` | Stops of zero to 10 minutes | [EPA](https://www.epa.gov/sustainability/lean-thinking-and-methods-tpm) | "difficult to record manually" | 2026-12-29 | 2028-12-29 |
| `upt-lockout` | When production work needs lockout | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "An employee is required to remove or bypass a guard or other safety device" | 2026-12-29 | 2027-12-29 |
| `upt-active` | MTConnect 2.8, ACTIVE | [MTConnect](https://model.mtconnect.org/Version2.8/Profile/DataTypes/ExecutionEnum/) | "Component is actively executing an instruction" | 2026-12-29 | 2027-12-29 |
| `upt-arc` | Arc time by process, no setup | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/welding-costs-096) | "MIG/MAG (GMAW) 30 - 45" | 2026-12-29 | 2028-12-29 |
| `upt-arclow` | A maker's lower figure | [Miller](https://www.millerwelds.com/resources/article-library/what-is-welding-arc-on-time-and-are-you-overestimating-it) | "the average arc-on time in a semi-automatic welding operation is only 10-12%" | 2026-12-29 | 2028-12-29 |
| `upt-ao` | What operational downtime adds | [NASA KSC](https://extapps.ksc.nasa.gov/Reliability/Documents/160727.1_Availability_What_is_it.pdf) | "Logistics delay time, and" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| EPA, NASA, eCFR | Short stops, availability, lockout | US government work |
| Hedman, the JIEM paper | Measured OEE, overproduction | Cited |
| MTConnect, TWI, Miller, Emerson, Vorne | Signals, arc time, 85% | Cited |

**Not read or verified:** Nakajima's book, only two companies' accounts of it; ISO 22400 and SEMI
E10, the paid standards on these measures. The seven codes, the 5 minutes, the 10% limits and the
two to four weeks are judgment. Code run on Python 3.14. No licensed or academic expert has reviewed
this.
