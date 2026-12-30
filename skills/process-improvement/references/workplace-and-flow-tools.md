# Workplace and flow tools

Read this for 5S, visual controls, andon, standard work, mistake-proofing (poka-yoke), quick
changeover (SMED), kanban, job caps (CONWIP), supermarkets, one-piece flow, cells, leveling
(heijunka) and operator care: what each solves, where it fails, and what a procedure on it needs.

`machine-safety` holds guards and lockout, `machine-upkeep` maintenance,
`stock-and-material-planning` order points, and `dispatching-rules` which job runs next. It builds
on `work-methods-and-layout` for takt, Little's law and balancing, and on `overrides-and-slack` for
queues.

## Rules

### The basics

- **Order:** steady the work, make it visible, shorten changeovers, cut lots and cap jobs. Leveling
  comes last.
- **Work in process (WIP)** is every job started and not finished.
- **Pull** means there's a stated cap on WIP (fact `wft-pull`). Cards alone aren't pull.

| Tool | Problem it solves | Where it fails |
|---|---|---|
| 5S: sort, set in order, shine, standardize, sustain. 6S adds safety | Searching, clutter, hidden leaks | As a cleaning day, or a score for its own sake |
| Visual controls, shadow boards | Can't tell normal from not | More signs than anyone reads |
| Andon: a light or call for help; jidoka: the machine stops itself | Scrap made, or problems waited on, in silence | Nobody comes, or the stop gets bypassed |
| Standard work | Each person's own way | Written by someone who doesn't do it |
| Mistake-proofing (poka-yoke) | The same slip, again | It's slow, so it gets removed |
| SMED, single-minute exchange of die | Lots too big, capacity lost | Off the bottleneck, if lots stay the same |
| Kanban: a card per bin; two-bin for screws and wire | Repeat parts run out, or are made too early | One-offs, lumpy demand |
| Supermarket: a small marked stock; FIFO lane: first in, first out | Steps that can't be joined | It holds one of everything, or due dates differ widely |
| CONWIP: constant work in process; POLCA caps each pair of cells | Too many jobs open | Rush jobs that skip the cap |
| Drum-buffer-rope: release to suit the bottleneck | Piles at one machine | The bottleneck moves weekly |
| Cell; one-piece flow | Walks between steps, lots waiting on lots | Setups are long, the family changes, nobody is cross-trained |
| Heijunka: spread the mix over the day | Lumpy output, repeat products | Setups are long or orders are custom |
| Autonomous care: operators clean, look, report | Small faults that grow | It replaces skilled maintenance |

### Rules by tool

1. **5S in one area that hurts, with its people.** Before anything moves, find the chemicals,
   unlabeled containers, waste, records and customers' property, and hand each to its owner. Then
   tag what isn't needed. Use a blue "5S HOLD" tag, not the books' red one, which looks like a
   danger or lockout tag. Five minutes a shift beats one day a year.
2. **Lock out for a changeover or a cleaning if a start, a falling part or trapped pressure could
   hurt someone.** The federal rule counts tool changes and cleaning as servicing (fact
   `wft-servicing`). Its one exception for this work is narrow, and every part must be true:
   *minor* tool changes, adjustments and servicing; *during normal production* (fact `wft-minor`);
   routine; repetitive; integral to using the machine for production; and done with other effective
   protection. "We do it daily" isn't enough, and a full punch and die swap doesn't look minor. A
   stop button isolates nothing (fact `wft-button`). Whoever answers for safety decides for each
   machine, in writing.
3. **Red and yellow are taken.** Federal rules keep red for fire equipment, danger and stops (fact
   `wft-red`), and yellow for physical hazards. Use other colors for scrap or scores, with words
   too.
4. **Standard work is today's best known way.** For one-offs, standardize what surrounds the part:
   the setup, the first-piece check, the handoff.
5. **Mistake-proofing beats reminders.** Best, it can't be done wrong. Next, it stops. Then it
   warns (fact `wft-order`). A sign comes last, in the author's reading. None of these replaces a
   guard.
6. **Changeover:** watch one; split what needs production stopped from what doesn't; move the
   second kind before; then shorten the first, but never the make-safe steps.
7. **In a job shop, cap jobs, not parts.** Kanban is only for steady, repeated parts (fact
   `wft-kanban`): hardware, wire, brackets, blanks.

**Try first:** changeover at the bottleneck, once you have two weeks of recorded times.

### Filled-in example: a changeover sheet (made up)

| Brake setup step | Now, minutes | Production stopped? | After |
|---|---|---|---|
| Find punch and die | 9 | No | 0, on a cart beforehand |
| Get print, call up program | 5 | No | 0, with the cart |
| Tell people nearby, lower and block the ram, lock out, release pressure, try to start | 4 | Yes | 4 |
| Take off old tools | 5 | Yes | 4 |
| Set and clamp new tools | 7 | Yes | 5 |
| Clear tools and people, guards back and set, unlock, power on | 3 | Yes | 3 |
| Set backgauge, hands clear | 4 | Yes | 2 |
| Trial bends and first-piece check | 10 | Yes | 4 |
| **Total** | **47** | **33 yes, 14 no** | **22** |

Moving the outside work costs nothing and saves 14. The rest saves 11. Making safe, guards and the
first-piece check keep their full time. Follow the maker's manual where it differs.

### Worked examples

**1. How big a lot?** Setup 20 minutes, 3 a piece, 100 pieces a day, 480 minutes. Running takes
300, so 180 are left for 9 setups: lots of 12 at least. But a lot of 12 leaves the machine 97%
busy, and jobs pile up. With jobs arriving at random and lot times varying as widely:

| Lot | 12 | 20 | **25** | 30 | 50 | 100 |
|---|---|---|---|---|---|---|
| Average time through, minutes | 2,016 | 480 | **456** | 466 | 583 | 960 |

Steady setups would cut these times by a third to a half, with the best lot near 23. Too small is
worse than too big, so err upward. One-piece lots would need 100 × 23 = 2,300 minutes a day.

**2. Cards.** 40 pieces a day, 3 days to refill, 25% spare, bins of 25: 40 × 3 × 1.25 ÷ 25 = 6. The
other common form, (cards − 1) × bin = demand × refill days, gives 5.8, so 6 too.

**3. The cap.** The bottleneck finishes 10 jobs a day and a job is 6 days of pure work: 60 jobs
keep it busy if nothing varies. A cap of 40 starves it, at 40 ÷ 6 = 6.7 a day. Start well above 60
and lower it a step at a time. When the bottleneck starts to wait for work, go back up one step and
hold.

```python
from math import ceil
SETUP, EACH, PER_MIN = 20, 3, 100 / 480

def through(lot):                         # random arrivals and lot times
    busy = PER_MIN * (EACH + SETUP / lot)
    return (SETUP + lot * EACH) / (1 - busy) if busy < 1 else float("inf")

assert [round(through(q)) for q in (12, 20, 25, 30, 50, 100)] == [2016, 480, 456, 466, 583, 960]
assert min(range(1, 200), key=through) == 25 and ceil(180 / 20) == 9 and ceil(100 / 9) == 12
assert ceil(40 * 3 * 1.25 / 25) == ceil(1 + 40 * 3 / 25) == 6
```

### Famous claims, traced

- **"5S raises productivity 10% to 30%."** No study was found behind it. In 203 Spanish plants 5S
  went with better quality and productivity (fact `wft-5s`), which isn't cause. In a dissertation
  on one plant, quality improved while performance fell and maintenance cost rose (fact
  `wft-5smix`).
- **"One-piece batches are always best."** Only when setups are near zero. See example 1.

### What a procedure on this needs

`work-instructions` covers how to write one.

| Procedure | Purpose and roles | Steps in order | Record | Limits and safety | Checked by | Fails when |
|---|---|---|---|---|---|---|
| 5S and its audit | Find anything in 30 seconds. Crew does it, lead owns it, another lead audits | **Hazard walk first** (rule 1); hand over what it finds; photograph; tag; move to a dated hold area; set places and limits; clean, machines locked out (rule 2); guards back; list who does what each shift; decide after 30 days; audit monthly | Hazard walk, tag log, map, one-page audit | Exits, extinguishers, eyewash and electrical panels stay clear, even during the event. No unlabeled container in the hold area. Who may scrap | Three items named at random, found or not | The score is the goal |
| Visual controls | Normal or not at a glance. The process owner | Name the question; choose mark, limit and response; post; review | List of boards with owner and update time | Reserved colors. Words with every color | Ask a newcomer to read it | Out of date by a week |
| Standard work | One best way today. Crew writes, lead approves | Watch several people; agree on order, times, checks and hazards; engineering and safety review; trial by someone new; approve; train every shift; post; pull the old one | The sheet, revision, who's trained | Protective gear, guards, lifting, stop points, quality checks | Watch a full cycle | Changes need a month |
| Changeover | Same setup, same time. The setter owns it | Kit and check tools; clear the last job; tell people nearby; shut down, ram lowered and blocked; authorized person locks out, releases pressure and tries to start it, or follows the written alternative; take off; put on, clamp; clear tools and people; guards back, set for this die; same person unlocks; set the gauge at slow speed; first piece; sign off; release; put away | Setup sheet, times, first-piece sign-off | Who may lock out, who may set up. Blocks, die weight, lifting gear. No cycle until guards are back. Mechanical power presses have their own die-setting rule, 29 CFR 1910.217(d)(9) | Last ten times, scrap after, and one watched for the safe steps | Speed is scored, and safe steps shrink |
| Kanban | Refill what's used, no more. Users pull, one owner sets counts | Choose parts; count two ways; size bins one person can lift; use up old stock; label part, revision, count, place; say when the card goes, who takes it and who orders; train; run; recount quarterly | Card list: part, bin, count, refill time | Shelf load, shelf life, revision changes, lost cards | Shortages and stock, monthly | Demand changed and counts didn't |
| Job cap (CONWIP) | Fewer open jobs, shorter lead time. One named releaser | Count open jobs; find the bottleneck; set the cap (example 3); hold new jobs in a dated line; release one when one ships; review weekly; lower by one or two; if the bottleneck waits for work, go back a step | Board: open jobs, cap, line | Who may break the cap, why, and what comes out in exchange. Order material on time anyway | Lead time and bottleneck idle hours, weekly | Rush jobs go around it |
| Andon | Help comes in minutes. Operator calls, a named person answers | Set reasons and signal; name who answers and a backup, each shift; set the minutes; on a call, make safe; fix or hold; log; review weekly | Call log: called, answered, cause | It's never the emergency stop, or instead of it | Minutes to answer | Calls count against people |
| Mistake-proofing | A slip can't pass. The engineer or lead owns each device | Pick a repeated error; find its moment; design; test with bad parts; add to setup check | Device list, test dates, test pieces | It isn't a safeguard. Bad test parts are marked, numbered, locked up and counted back. Who may bypass it, and what's checked meanwhile | A known bad part each shift, off the machine if it could crash the tool | It failed quietly |
| Operator care | Catch small faults. Operator checks, maintenance fixes | Look and listen from outside the guards; stop; authorized person locks out, releases pressure and tries to start it; clean; inspect; adjust only what's listed; clear tools and people; guards back; same person unlocks; test; tag and report | Check sheet, tags | The listed points, and nothing else. Chemicals' own rules. Cleaning air under 30 psi, with chip guards and eye protection (fact `ssp-air`), never on skin or clothes | Tags closed on time | Boxes ticked at the desk |

**Before and after:** search time, changeover, lateness.

### Second checks

- Time changeovers from last good piece to first, make-safe steps included.

## Mistakes

- **Cutting lots before setups.** The machine fills up.
- **Skipping the first-piece check** or a guard to save time.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Changeover or cleaning | Hands in a machine that can start or fall | BLOCKER | Stop. Lockout or the written alternative |
| Hold area | Unlabeled containers | BLOCKER | Call who handles chemicals |

## Why

### Changeover before small lots

**The advice.** Shorten the setup, then the lot. **The reason.** Setups eat the hours small lots
need. **What others do and why.** Cut lots first, to expose problems. **What it costs.** A slow
start. **When to choose differently.** The machine has hours to spare.

### Cap the jobs, whatever the part

**The advice.** One cap for the shop or line. **The reason.** Custom parts don't repeat, so there's
nothing to refill. **What others do and why.** Kanban, because books show it. **What it costs.**
Orders wait in plain sight. **When to choose differently.** Parts that repeat weekly.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wft-pull` | What pull means | [Hopp and Spearman](https://projectproduction.org/journal/reprint-to-pull-or-not-to-pull-what-is-the-question/) | "explicitly limits the amount of work in process that can be in the system" | 2026-12-29 | 2028-12-29 |
| `wft-red` | What red is for | [29 CFR 1910.144](https://www.ecfr.gov/current/title-29/section-1910.144) | "Red shall be the basic color for the identification of" | 2026-12-29 | 2027-12-29 |
| `wft-servicing` | What counts as servicing | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "These activities include lubrication, cleaning or unjamming of machines or equipment and making adjustments or tool changes" | 2026-12-29 | 2027-12-29 |
| `wft-minor` | Lockout's exception, (a)(2)(ii) | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "Minor tool changes and adjustments, and other minor servicing activities, which take place during normal production operations" | 2026-12-29 | 2027-12-29 |
| `wft-button` | Buttons don't isolate | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "Push buttons, selector switches and other control circuit type devices are not energy isolating devices." | 2026-12-29 | 2027-12-29 |
| `wft-order` | Order of devices | [AHRQ](https://www.govinfo.gov/content/pkg/GOVPUB-HE20_6500-PURL-gpo3107/pdf/GOVPUB-HE20_6500-PURL-gpo3107.pdf) | "forced control, shutdown, warning, and sensory alert are preferred, in that order." | 2026-12-29 | 2028-12-29 |
| `wft-kanban` | Where the formula works | [Oracle](https://docs.oracle.com/cd/A60725_05/html/comnls/us/mrp/kbovw.htm) | "this formula works best when the demand for the kanban item is steady" | 2026-12-29 | 2028-12-29 |
| `wft-5s` | 5S in 203 plants | [Bayo-Moriones and others](https://openalex.org/W2023802257) | "positively related to some operational performance measures, especially those referring to quality and productivity" | 2026-12-29 | 2028-12-29 |
| `wft-5smix` | 5S in one plant | [Old Dominion University](https://digitalcommons.odu.edu/stemps_etds/121) | "led to a decrease in performance and an increase in maintenance costs" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| The pages in the table | Rules, definitions and claims | Federal text is public domain. The rest, short quotes |

**Not read or verified:** Ohno's and Shingo's books, and the 5S studies past their abstracts. State
safety rules may add to the federal ones. A qualified safety person should read the changeover, 5S
and operator-care rows. No licensed or academic expert in this field has reviewed this.
