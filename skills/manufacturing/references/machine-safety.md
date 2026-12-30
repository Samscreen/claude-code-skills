# Guarding, lockout, noise and fume on shop machines

Read this before a shop machine makes its first production part in the United States, or after it's
moved or altered: guarding, lockout, electrical approval, noise, fume, and who to call.

What the order and the acceptance test should say is `buying-machines`'. Work on a live fault is
`machine-upkeep`'. States with their own OSHA plan can ask for more; check yours. This is no
substitute for a safety professional who sees the machine.

## Rules

1. **The employer answers for guarding,** new or used, imported or not (facts `mg-employer`,
   `mg-origin`).
2. **No production until** the guards are checked, the lockout procedure is written and people are
   trained.
3. **Name the rule that applies.** Press brakes and hydraulic presses aren't under the power press
   rule.
4. **Nothing is "OSHA approved".** OSHA approves no products (fact `mg-approve`).
5. **Measure noise and fume in your own work.** A maker's figure tells you to look, not what you'll
   find.
6. **Read the regulation, not a summary.** The text is free, and summaries drop the conditions.
7. **Don't sign off a guard you can't test.** Call someone who can.

### Guarding

| Machine | What OSHA enforces | The consensus standard |
|---|---|---|
| Press brake | General guarding, 1910.212 | ANSI B11.3, 2022 |
| Hydraulic or air press | 1910.212 | ANSI B11.2, 2013 (R2020) |
| Mechanical power press | 1910.217, a rule of its own | ANSI B11.1, 2009 (R2020) |
| Plate or section rolls | 1910.212 | ANSI B11.12, 2005 (R2020) |
| Machining center | 1910.212 | ANSI B11.23, 2002 (R2020) |
| Plasma or oxyfuel table | 1910.212, and the cutting rules, 1910.252 to 1910.254 | None found in the B11 list |

- **The cutting rules** cover fire, ventilation, fuel gas and arc equipment (fact `mg-cutting`).
  **Belts, chains, gears and shafts** on any machine have their own rule, 1910.219.
- **1910.217 excludes press brakes and hydraulic presses** (fact `mg-217`), so its distance formula
  isn't law for them. The point of operation must still be guarded (fact `mg-212`).
- **Editions are from the B11 committee's own list,** read 2026-12-26 (fact `mg-b11`). The standards
  are sold, not free, and weren't read for this module.
- **A laser guard on a hydraulic press brake can be acceptable.** OSHA's 2004 letter withdrew a 2003
  memo that had ruled it out (fact `mg-laser`). It must protect people as used on that machine. The
  page prints the old memo below the letter, so it's easy to quote the wrong one.
- **Electrical equipment must be "approved"** (fact `mg-approved-elec`): marked by a nationally
  recognized testing laboratory. Two other routes exist (fact `mg-acceptable`): an inspection by the
  authority that enforces the electrical code, for a kind of equipment no such laboratory lists, and
  the maker's test data, which you keep, for custom-made equipment. **A CE mark isn't approval**
  (fact `mg-ce`).
- **No age exemption was found** for an old machine's guards.
- **Bolt it down,** if it's made for a fixed place (1910.212(b)).
- **A holder, tongs or a push stick is extra.** It never takes the place of the guard (fact
  `mg-tools`).
- **A mechanical power press** also needs its clutch, brake, antirepeat and single-stroke tested at
  least weekly, a signed record of its inspections and repairs, and every point-of-operation injury
  reported to OSHA within 30 days (1910.217(e) and (g)). It lists a few exceptions.

**Call a safety professional** when the machine is used or altered, when a guard depends on a
stopping time you can't measure, when a robot or second machine is joined to it, or when a serious
risk is left. **OSHA's On-Site Consultation is free, confidential and separate from enforcement**
(fact `mg-consult`). It's a good first call.

### Lockout

**Draft forms to start from** are in this skill's `assets/lockout/`: the program, a blank machine
procedure, two worked examples, sign-out, handover, inspection and training sheets.

- **Write the procedure for this machine,** listing every source: the main switch and any second
  supply, capacitors, hydraulic pressure, air, gas, springs, and anything gravity can move: a ram
  that can fall, a raised part, a loaded inclined conveyor, a hung weight.
- **A few simple machines need no written one,** if all eight conditions in 1910.147(c)(4)(i) hold:
  one energy source, nothing stored and no past accident are among them.
- **In this order** (fact `mg-verify`): tell the people affected, shut down, open every isolating
  device, put your own lock and tag on each, let out or block what's stored (a lock on the switch
  doesn't hold a weight), **then try to start it.** A qualified person tests electrical parts for
  dead. Work begins only when nothing moves and every gauge reads zero.
- **One person, one lock, one key.** In a group, each person's own lock goes on the box. At shift
  change the new lock goes on before the old comes off. Take off an absent person's lock only by a
  written procedure: they aren't in the building, every reasonable try to reach them, and they're
  told before they work again.
- **At least once a year, someone else inspects its use** (fact `mg-annual`): an authorized employee
  who doesn't use that procedure, who also goes over their duties with **each** one who does. The
  certificate names the machine, date, people and inspector (fact `mg-certify`).
- **Minor tool changes are exempt only if** they're routine, repetitive, part of production and done
  with other effective protection (fact `mg-minor`).
- **Contractors:** you and they tell each other your procedures. The rigger and the maker's
  technician count.
- **A stop button or selector switch isn't an isolating device.** OSHA plans to reconsider this for
  computer controls. The proposal was due in November 2026, and none was in the Federal Register on
  2026-12-26 (fact `mg-loto-plan`).

### Air, noise and fire

- **Noise:** measure at the operator's ear in real work. A hearing program starts at 85 dBA averaged
  over eight hours, counting everything from 80 up and ignoring ear protection (fact `mg-85`). Above
  90 dBA over eight hours, 100 over two or 105 over one, feasible controls come first, then ear
  protection (fact `mg-g16`). Never over 115, or 140 dB peak. `noise-control` in
  `audio-and-acoustics` has the sums. One 125 A plasma test by
  Hypertherm averaged 106.6 dBA at 1 m and 98.5 at 3 m over a minute, and it says a longer real job
  may be much lower (fact `mg-noise`). Quote the A-weighted average, not the peak column. The
  program is measurements, free hearing tests and training each year, a choice of protectors, and
  the rule posted on the wall. Measurements are kept two years, and hearing tests as long as the
  person works there (1910.95(c) to (m)).
- **Chromium in the metal or filler can make hexavalent chromium fume:** stainless, hardfacing,
  overlay and wear plate that lists chromium. Determine each exposed person's exposure, by air
  samples or by data that closely match your work (fact `mg-cr6`). The only way out is data showing
  the job stays under 0.5 µg/m³ over eight hours (1910.1026(a)(4)). `wear-surfacing` has the
  limits.
- **Aluminum on a water table can build up hydrogen and explode.** Hypertherm says not to, unless
  the gas is prevented from collecting, and never aluminum-lithium with water (fact `mg-hydrogen`).
- **Metal dust and sparks in a collector burn.** Ask the maker about spark arresting and a dust
  hazard analysis, and which edition of the combustible-dust standard its answer uses.

### Changing a machine later

Moving it, adding a robot, changing a guard or its controls puts you back at the start: check the
guards, the stop time and the lockout steps again. Whoever rebuilds or alters a mechanical power
press must do it to the rule's construction section (fact `mg-rebuild`).

### What to keep for each machine

The lockout procedure, each yearly certificate, the guard checks with stop times, noise and air
results, training dates, and the prints. Keep them where the night shift can find them.

## Mistakes

- **Quoting 1910.217 for a press brake.** It excludes them.
- **"CE marked, so it's fine here,"** or "OSHA approved".
- **Calling the yearly lockout inspection a review of the paperwork.** It checks that people follow
  the procedure.
- **Citing the 2003 laser memo as OSHA's position.** The letter above it changed it.
- **Locking out the main switch only,** with the plasma supply on another, or the ram still up.
- **"It's old, so it's exempt."**

## Audit

| Look for | Rating |
|---|---|
| A machine in production with an unguarded point of operation, or a bypassed guard | `BLOCKER` |
| No lockout procedure where one is required, or people not trained | `BLOCKER` |
| An interlock or stop button used as the lockout | `BLOCKER` |
| No yearly lockout inspection certificate | `GAP` |
| Loud or stainless work with no noise or chromium determination | `GAP` |
| Superseded standards named in a procedure or purchase | `DRIFT` |

## Why

### Guarding before production

**The reason:** the danger is there from the first part, and a new machine is the one people know
least. **Cost:** days between delivery and output, so schedule them. **Choose differently:** never
for the guards; the paint and the floor marks can wait.

### Naming the rule

**The reason:** a wrong rule gives a wrong distance or a false comfort, and an inspector will know.
**Cost:** a few minutes with the free text. **Choose differently** where the state plan or your
insurer asks for more: follow the stricter one.

### Measuring here

**The reason:** noise and fume depend on the metal, the settings, the room and the hours. **Cost:**
a survey, which the consultation program can do free. **Choose differently** for chromium when data
from closely matching work already answers it; the rule allows that.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mg-employer` | OSHA regulates the employer | [OSHA, 1985-07-01](https://www.osha.gov/laws-regs/standardinterpretations/1985-07-01) | "OSHA regulates the employer at a workplace, rather than the manufacturer" | 2026-12-26 | 2028-12-26 |
| `mg-origin` | Imported or not, same guards | [OSHA, 1985-07-01](https://www.osha.gov/laws-regs/standardinterpretations/1985-07-01) | "would have no impact on the guarding requirements" | 2026-12-26 | 2028-12-26 |
| `mg-approve` | OSHA approves no products | [OSHA, 2004-02-11](https://www.osha.gov/laws-regs/standardinterpretations/2004-02-11) | "OSHA does not formally test, evaluate, certify, or approve products" | 2026-12-26 | 2028-12-26 |
| `mg-laser` | Laser guards aren't barred | [OSHA, 2004-02-11](https://www.osha.gov/laws-regs/standardinterpretations/2004-02-11) | "the laser guarding device may be considered an acceptable form of guarding under 29 CFR 1910.212" | 2026-12-26 | 2027-12-26 |
| `mg-217` | 1910.217 leaves out press brakes | [29 CFR 1910.217](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.217) | "Press brakes, hydraulic and pneumatic power presses" | 2026-12-26 | 2027-12-26 |
| `mg-rebuild` | Altering a power press | [29 CFR 1910.217](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.217) | "It shall be the responsibility of any person reconstructing, or modifying a mechanical power press" | 2026-12-26 | 2027-12-26 |
| `mg-212` | Guard the point of operation | [29 CFR 1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212) | "whose operation exposes an employee to injury, shall be guarded" | 2026-12-26 | 2027-12-26 |
| `mg-tools` | Hand tools only supplement | [29 CFR 1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212) | "Such tools shall not be in lieu of other guarding required by this section" | 2026-12-28 | 2027-12-28 |
| `mg-b11` | Current editions | [B11 list](https://www.b11standards.org/current-standards) | "Following are the current editions the B11 series" | 2026-12-26 | 2027-06-26 |
| `mg-approved-elec` | Electrical equipment approved | [29 CFR 1910.303](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.303) | "shall be acceptable only if approved" | 2026-12-26 | 2027-12-26 |
| `mg-acceptable` | What counts as approved | [29 CFR 1910.399](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.399) | "determined to be safe for its intended use by its manufacturer on the basis of test data" | 2026-12-26 | 2027-12-26 |
| `mg-ce` | A CE mark isn't approval | [OSHA](https://www.osha.gov/nationally-recognized-testing-laboratory-program/frequently-asked-questions) | "The CE mark is unrelated to the requirements for product safety in the United States." | 2026-12-26 | 2027-12-26 |
| `mg-cutting` | Cutting's own rules | [29 CFR 1910.254](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.254) | "1910 Subpart Q" and "Welding, Cutting and Brazing" | 2026-12-26 | 2027-12-26 |
| `mg-consult` | Free, confidential help | [OSHA consultation](https://www.osha.gov/consultation) | "Confidential - separate from OSHA or State Plan enforcement activities" | 2026-12-26 | 2027-12-26 |
| `mg-annual` | Inspected yearly by another | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "conduct a periodic inspection of the energy control procedure at least annually" | 2026-12-26 | 2027-06-26 |
| `mg-verify` | Verify before work starts | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "Prior to starting work on machines or equipment that have been locked out or tagged out" | 2026-12-28 | 2027-06-28 |
| `mg-certify` | And certified | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "The employer shall certify that the periodic inspections have been performed." | 2026-12-26 | 2027-06-26 |
| `mg-minor` | The minor-work exception | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "routine, repetitive, and integral to the use of the equipment for production" | 2026-12-26 | 2027-06-26 |
| `mg-loto-plan` | A proposal is still to come | [OSHA rulemaking](https://www.osha.gov/control-hazardous-energy/rulemaking) | "The next step in the rulemaking process is for the agency to publish a proposed rule." | 2026-12-26 | 2027-03-26 |
| `mg-85` | Hearing program at 85 | [29 CFR 1910.95](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.95) | "(TWA) of 85 decibels" | 2026-12-26 | 2027-12-26 |
| `mg-g16` | Controls first above Table G-16 | [29 CFR 1910.95](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.95) | "feasible administrative or engineering controls shall be utilized" | 2026-12-26 | 2027-12-26 |
| `mg-noise` | Short tests overstate a day | [Hypertherm](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP118237) | "for longer durations may be much lower" | 2026-12-26 | 2027-12-26 |
| `mg-cr6` | Determine chromium exposure | [29 CFR 1910.1026](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026) | "shall determine the 8-hour TWA exposure for each employee exposed to chromium (VI)" | 2026-12-26 | 2027-12-26 |
| `mg-hydrogen` | Aluminum over water | [Hypertherm SYNC guide](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP254749) | "Never cut aluminum-lithium alloys in the presence of water." | 2026-12-26 | 2027-12-26 |

## Sources

- [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147), lockout, and
  [1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212), guarding
- [OSHA On-Site Consultation](https://www.osha.gov/consultation): free help by state
- [The B11 committee's list of current standards](https://www.b11standards.org/current-standards)
