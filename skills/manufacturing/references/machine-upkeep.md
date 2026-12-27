# Keeping shop machines running

Read this for a fault that comes and goes, for proving a repair worked, for grounding and electrical
noise on a plasma table, and for deciding what to inspect, replace, stock and record on shop machines.

Cut settings and consumable life are `cutting-process-settings`'. Buying a machine, and guarding and lockout
before first use are `buying-machines`' and `machine-safety`'. A controller's Windows and network are `operations`'.

## Rules

1. **Write the fault down before touching anything:** code, position, moment in the cycle, program,
   setting, time and temperature. Log the good starts too, or "one in twenty" can't be known.
2. **Look for where faults cluster before buying a part.**
3. **Change one thing at a time,** with the date and the start count.
4. **Call it fixed only after enough clean starts under the same conditions.** The table below says how many.
5. **Follow the maker's current procedure for that model,** and its own hours, not a general interval.
6. **Count hours or starts, not months,** for parts that wear with use.
7. **Work inside a power supply or drive cabinet is for a qualified person,** locked out, discharged and
   tested dead. An interlock isn't a lockout (fact `mu-interlock`).
8. **Keep what was removed,** labeled, until the fix is proven.

### Finding a fault that comes and goes

Put one row per fault in a sheet, then sort by each column in turn:

| Faults cluster at | Look first at |
|---|---|
| One place along the rail or gantry | Cables and hoses that bend there, connectors, the rail's ground straps and joints |
| Pierce or arc transfer | The work lead, slats and plate contact, then the start circuit |
| Warm afternoons, or an hour after power-on | Heat: fans, filters, coolant, a joint that opens when hot |
| Times other machines run | Power quality, noise, shared air pressure |
| One program, thickness or setting | The settings, not the hardware |
| Nothing at all | Too few faults logged. Keep logging |

The table is reasoning from how parts fail, not a maker's rule. A cable that bends all day fails in
its insulation or shield before it shows outside, and a broken shield looks like bad electronics (fact
`mu-flex`).

- **Try to make it happen on demand.** Jog across the place, run the program cold and hot. With the power
  locked out, flex the cable there while a meter watches continuity. A fault you can call up is
  proven fixed in a few tries.
- **A swap is a fair test** when it's one part, it can be swapped back, and the fault is frequent enough
  to prove the result. In a quiet spell, any swap looks like a cure.
- **Call the maker** when it needs measurements inside the supply, survives the ground checks, or
  touches a safety circuit. Send the log: codes, serial numbers, firmware and what was tried.

### How many clean starts prove a fix

If a fault came once in N starts, this many clean starts in a row would come by luck
only 10%, 5% or 1% of the time with nothing fixed:

| Fault rate before | 90% | 95% | 99% |
|---|---|---|---|
| 1 in 20 | 45 | 59 | 90 |
| 1 in 50 | 114 | 149 | 228 |
| 1 in 200 | 460 | 598 | 919 |

For any other rate, take three times N for 95%. The formula is `ln(1 - C) / ln(1 - 1/N)`, rounded up,
with C the confidence as a decimal.

- **Twenty clean starts against a 1 in 20 fault prove little:** luck gives that 36% of the time.
- **Count only starts under the fault's own conditions.** If it came one time in 15 on hot
  afternoons, 44 clean hot-afternoon starts are needed, however many mornings went well.
- **Run longer than the longest quiet spell in the log,** since faults come in bunches.

### Grounding and noise on a plasma table

There are three grounds, and one doesn't do another's work: the safety ground back to the electrical
panel, the cutting current's path through the work lead, and the high-frequency ground for noise.

What Hypertherm asks for, in its 2006 bulletin and its current XPR guide:

- **One bus bar on the table is the common, or star, point** (fact `mu-star`). Each cabinet has its own
  cable to it. A second bar on the gantry collects the gantry's parts, and one heavy cable joins it
  to the table's (fact `mu-gantry`). So a gantry isn't wrongly "daisy-chained" when it's wired that way.
  **The ignition (high-frequency) console is the exception:** its cable runs straight to the table's bar (fact `mu-rhf`).
- **Rails not welded to the table** are wired to it from both ends, by the shortest path.
- **A ground rod within 6 m (20 ft)** (fact `mu-rod`), meeting local code.
- **Under 1 ohm** is satisfactory for most (fact `mu-ohm`); the guide doesn't say between which points. Measure
  the bonded joints, and leave the rod's resistance to earth to an electrician. Cable size differs by document: 4 AWG in the
  XPR guide. Use your model's.
- **Copper or brass hardware;** only the studs welded to the table may be steel (fact `mu-hardware`).
- **Copper braid at least ½ in wide** from the torch breakaway to the lifter (fact `mu-braid`).
- **The arc-voltage divider's cable has its shield joined at the plasma supply only;** other signal cables join at
  both ends, on the connector's shell, never through a pin.

**Two warnings.** The XPR guide gives the lifter's ground two routes on one page: straight to the table's
bar, and to the gantry's bar. Ask the table's builder which it used. And Hypertherm says its practices "are not
known to succeed in every case" (fact `mu-nocure`): good grounding rules out a cause, it doesn't promise a cure.

**The ground rod doesn't replace the safety ground.** Earth resists too much for a fault to trip the
breaker through it (fact `mu-earth`). Disconnecting a safety ground "to stop noise" can kill.

Check each month: joints tight, bright and unpainted; cables whole; slats and the work clamp on clean metal.

### Deciding what to maintain, and when

- **Most failures don't follow age.** Across three studies NASA cites, 77% to 92% were random (fact
  `mu-random`), mostly in aircraft and ships. Overhauling such parts on a calendar can add failures (fact
  `mu-overhaul`).
- **Parts that wear, tire or corrode do follow use:** contactors, relays, leads, seals, belts, filters,
  coolant. Replace those by hours.
- **Inspect at least three times within the warning period,** from the first sign to failure (fact `mu-three`). If a
  bearing gives six weeks of noise, listen every two weeks. Look three to four times as often once
  there's a sign.
- **Run some things to failure on purpose:** cheap, spared, harmless, quick to change.
- **Convert a maker's calendar to your hours.** One press brake maker's table assumes one shift (fact
  `mu-shift`), and a compressor's says every 2,000 hours or six months (fact `mu-comp`). With two shifts, the hours
  come first; on a machine that sits, the months do.

**An example by arc hours.** Hypertherm's XPR guide calls arc hours most accurate (fact `mu-arc`), and
puts 500 a year on each daily shift (fact `mu-500`). Read the real figure from the controller (`machine-data`, in `operations`), since a
busy table passes it. At its intervals, a shop that cuts 1,500 hours a year reaches the
3,000-hour items in two years, not six.

**Savings claims.** The US Energy Department estimates 12% to 18% saved by preventive over reactive
maintenance (fact `mu-doe`). "Reactive costs three to five times as much" had no study behind it that could be
found. Use your own downtime.

### Spares and records

- **Stock a part when a day's stop costs more than the part, it's slow to arrive, and it does fail.** Ask the
  maker for its critical-spares list with prices and lead times.
- **Note which serial numbers a part fits.** Boards change within one model's life.
- **Keep one folder a machine:** serial numbers, firmware, prints, manuals with revision, settings and a
  backup, the fault log, hours at each service, who to call and the customer number.

### Electrical work

Discharge capacitors, then test for dead: turning a machine off does neither (facts `mu-cap`,
`mu-dead`). Hypertherm limits any work behind the power supply's covers to a qualified technician (fact
`mu-qual`). An operator can look, clean outside, read counters and write the log. Tightening a
ground joint, with the power locked out, is for someone trained and authorized to lock out (fact `mu-authorized`).

## Mistakes

- **Replacing three parts at once.** If it stops, you've learned nothing; if it doesn't, neither.
- **"It's been fine since Tuesday."** Count starts, under the same conditions.
- **Blaming the last part changed** for a fault that was there before it.
- **Adding ground rods until the noise stops.** Check the joints and the star first.
- **Telling an operator to open a power supply** to clean a contact.

## Audit

| Look for | Rating |
|---|---|
| Work in a cabinet with no lockout, discharge and test, or by someone unqualified | `BLOCKER` |
| A safety ground cut, or a rod used in its place | `BLOCKER` |
| A repeating fault with no log of place, time and starts | `GAP` |
| A fix called done on fewer clean starts than the table asks | `GAP` |
| No backup of a machine's settings, or no record of its hours | `GAP` |
| Calendar intervals on a machine whose hours are known | `DRIFT` |

## Why

### Logging before swapping

**The reason:** a fault that comes and goes stops by itself for a while, so a swap in a quiet
spell gets the credit. It's reasoned practice: no study was found. **Cost:** a line for each fault and a count of starts. **Choose
differently** when the fault is constant: then test and replace straight away.

### Proving by count

**The reason:** "it seems better" becomes a number anyone can check. **Cost:** a rare
fault needs hundreds of starts. **Choose differently** when you can trigger the fault at will; a few
tries then settle it.

### Hours over the calendar

**The reason:** wear follows use, and makers' tables assume a use that may not be yours. **Cost:**
someone must read the counters. **Choose differently** for what ages anyway, such as oil, hoses and
rubber: keep the maker's calendar limit too.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mu-interlock` | An interlock isn't lockout | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "Interlocks for electric equipment may not be used as a substitute for lockout and tagging procedures." | 2026-12-26 | 2027-12-26 |
| `mu-cap` | Discharge capacitors | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "Capacitors shall be discharged and high capacitance elements shall be short-circuited and grounded" | 2026-12-26 | 2027-12-26 |
| `mu-dead` | Test for dead | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "A qualified person shall use test equipment to test the circuit elements" | 2026-12-26 | 2027-12-26 |
| `mu-flex` | Bending breaks shields | [igus](https://www.igus.com/_wpck/pdf/US_en/TechTalk-6-Common-Cable-Failure-Modes.pdf) | "breaks and abrasions due to continuous bending" | 2026-12-26 | 2027-12-26 |
| `mu-star` | The table is the star point | [Hypertherm 805400](https://www.hypertherm.com/Download?fileId=HYP103900&zip=False) | "must have a separate ground cable to the common (star) point on the table" | 2026-12-26 | 2027-12-26 |
| `mu-gantry` | Gantry bar, then one heavy cable | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html) | "A single heavy cable then connects the gantry ground bus to the table ground bus." | 2026-12-26 | 2027-12-26 |
| `mu-rhf` | The ignition console's own cable | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html) | "must each run separately to the table ground bus" | 2026-12-26 | 2027-12-26 |
| `mu-rod` | Rod within 6 m | [Hypertherm 805400](https://www.hypertherm.com/Download?fileId=HYP103900&zip=False) | "must be installed within 6m (20 feet) of the table" | 2026-12-26 | 2027-12-26 |
| `mu-ohm` | Under 1 ohm | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html) | "under 1 ohm resistance is satisfactory for most applications" | 2026-12-26 | 2027-12-26 |
| `mu-hardware` | Brass or copper | [Hypertherm 805400](https://www.hypertherm.com/Download?fileId=HYP103900&zip=False) | "Under no circumstances should aluminum or steel hardware be used." | 2026-12-26 | 2027-12-26 |
| `mu-braid` | Braid at the breakaway | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html) | "copper braid at least 12.7 mm (0.5 inches) wide" | 2026-12-26 | 2027-12-26 |
| `mu-nocure` | No promise of a cure | [Hypertherm 805400](https://www.hypertherm.com/Download?fileId=HYP103900&zip=False) | "not known to succeed in every case" | 2026-12-26 | 2027-12-26 |
| `mu-earth` | Earth won't trip a breaker | [Mike Holt on NEC 250.54](https://www.mikeholt.com/files/PDF/23_BG_250.54.pdf) | "very little fault current returns to the source" | 2026-12-26 | 2027-12-26 |
| `mu-random` | Most failures are random | [NASA guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "random failures are between 77 and 92 percent of the total failures" | 2026-12-26 | 2028-12-26 |
| `mu-overhaul` | Overhaul can add failures | [NASA guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "scheduled overhaul increases the overall failure rate" | 2026-12-26 | 2028-12-26 |
| `mu-three` | Three checks in the window | [NASA guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) | "three monitoring intervals before the anticipated" | 2026-12-26 | 2028-12-26 |
| `mu-shift` | One shift assumed | [Cincinnati EM-560](https://wwwassets.e-ci.com/PDF/Preinstallation/Press-Brakes/em-560-n-06-14-osmm-90-350-proform-plus.pdf) | "BASED ON ONE SHIFT AND NORMAL PRESS BRAKE OPERATION" | 2026-12-26 | 2027-12-26 |
| `mu-comp` | Hours or months, whichever first | [Sullair manual](https://www.sullair.com/sites/default/files/support/products/manuals/02250231-030%28r12%29.pdf) | "After 2000 hours of normal operation, or at a minimum every six months" | 2026-12-26 | 2027-12-26 |
| `mu-arc` | Arc hours are the best basis | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html) | "The use of arc hours is the most accurate method" | 2026-12-26 | 2027-12-26 |
| `mu-500` | 500 hours a shift a year | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html) | "Number of shifts per day Number of arc hours per year 1 500 2 1,000 3 1,500" | 2026-12-26 | 2027-12-26 |
| `mu-qual` | Covers off: qualified only | [Hypertherm XPR guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html) | "must be done by a qualified technician" | 2026-12-26 | 2027-12-26 |
| `mu-authorized` | Who may lock out | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "performed only by the authorized employees who are performing the servicing or maintenance" | 2026-12-26 | 2027-12-26 |
| `mu-doe` | 12% to 18% saved | [DOE guide, chapter 5](https://www1.eere.energy.gov/femp/pdfs/om_5.pdf) | "Studies indicate that this savings can amount to as much as 12% to 18% on the average." | 2026-12-26 | 2028-12-26 |

## Sources

- [Hypertherm XPR preventive maintenance guide](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html): the
  replacement schedule by arc hours, and its grounding page
- [NASA's reliability-centered maintenance guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf), 2008: how
  parts fail and how often to look
- [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333): safe work on electrical equipment
- The count of clean starts and the 36% are this module's own arithmetic, checked 2026-12-26
