# Buying a shop machine

Read this for buying a new or used shop machine in the United States: what the order should say,
what the building needs, and testing it before the last payment.

Guarding, lockout, noise and fume before the first production part are `machine-safety`'. Upkeep and
spares after that are `machine-upkeep`'. This isn't legal, tax or engineering advice: a business
attorney reads the terms, an accountant the lease, and an electrician the power.

## Rules

1. **Put it in the order.** Prints, backups, training, tests and response time cost least to ask for
   while the seller still wants the sale.
2. **Test twice:** at the maker's plant, and again on your floor. Hold money until the second
   passes.
3. **Agree on the parts, the measurements and the limits in writing before the first test.**
4. **Check the building before signing:** power, fault current, floor, air, crane, door.
5. **Its guards and its lockout procedure are yours to answer for,** new or used, imported or not
   (`machine-safety`). Price them with the machine.

### What the order should say

One large buyer's published terms show what a seller will accept from a customer who asks (Cummins,
capital equipment, revision B). They're copyrighted: write your own words.

| Ask for | What Cummins asks | Add for a small shop |
|---|---|---|
| Papers | Spare-parts list, manuals, drawings and software at no extra cost (fact `buy-docs`), matching the machine as accepted | Name them: electrical, hydraulic and air prints, the safety circuit, the foundation plan |
| Site needs | Within 30 days of the order (fact `buy-site`) | Full-load amps, short-circuit rating, air, gas, floor loads, lifting |
| Software | A perpetual license (fact `buy-license`) | Transfer on resale; no feature that stops when a subscription does |
| Backups | Not stated | Controller, drive and safety parameters, with passwords and the restore tried once in front of you |
| Spares | 15 years for special parts (fact `buy-spares`), 7 for bought-in | A priced critical-spares list with lead times |
| Warranty | 12 months from final acceptance (fact `buy-warranty`) | Never from shipment |
| Response | Within 24 hours of notice | By phone, remote and on site, with the nearest technician's town |
| Failed test | Seller pays for repeats (fact `buy-retest`); 30 days to pass | A holdback, released at final acceptance, big enough that the seller wants it |
| Remote access | Not stated | Only when you switch it on, and logged |

Whose terms win when both sides send a form is a question for the attorney.

**Compare quotes on the same list:** freight, rigging, foundation, electrical and air work,
extraction, tooling, training, spares, service, software fees and taxes. Ask each seller to price or
exclude every line.

### Before it arrives

- **Power:** voltage, phase and amps, then fault current. An industrial machine's nameplate states
  its short-circuit current rating, and the code bars installing it where the available fault
  current is higher (fact `buy-sccr`). Ask your electrician for the figure and put it in the request
  for quotes. Fixing it afterwards can mean a new panel.
- **An imported machine** may need a transformer: one press brake sold in the European version runs
  on 380 V (fact `buy-380`).
- **Import duty can move between order and arrival.** In October 2026 the President found that
  imported industrial machinery threatens national security and ordered talks, with a report due by
  late April 2027 (fact `buy-duty`). It set no duty then. Write who pays any new one into the order,
  and see `quoting-and-selling` for the duties in force.
- **Floor:** use the maker's foundation page. Haas says 6 in of concrete usually serves a small mill
  (fact `buy-mill-floor`), and asks for 8 in under a press brake. Keep off joints and cracks.
- **Tipping:** press brakes are top- and front-heavy. Guard against tipping until it's anchored
  (fact `buy-tip`).
- **Air:** flow, pressure and quality. A plasma torch wants it clean, dry and free of oil.
- **Lifting:** the crane, the forks, the rigger, and whether the machine fits the door.

### Accepting it

1. **At the maker's plant:** your material, your drawing, your inspector.
2. **On your floor:** level it, then repeat the same parts and measurements after it has warmed up.
3. **Decide how many parts beforehand.** No standard number was found. Five at each place is a
   modest start; a process you must prove capable needs far more (`shop-quality`).
4. **Test the safety devices too:** stop time, light curtain or laser distance, two-hand and foot
   controls, every mode.
5. **Try the restore** from the backup you were given.
6. **Accept with faults only in writing:** a list, a date for each and money held or taken off.

| Machine | What to measure |
|---|---|
| Machining center | Geometry, positioning, a ballbar, a cut test part. ASME B5.54 leaves tests and limits to the contract (fact `buy-b554`) |
| Press brake | Angle along a full-length bend, depth repeatability, back gauge position. No US acceptance standard was found |
| Plasma or oxyfuel table | Squareness by the diagonals, repeat positioning, hole roundness and edge angle to ISO 9013, on your thickness |

### Buying used

All of the above, and before paying: see it run your part; read the nameplate and the electrical
label; ask whether the maker still supports the controller; get the parameters and passwords; look
for bypassed guards, leaks and altered wiring; price the guards it lacks. Rebuilding or altering a
mechanical power press brings duties of its own (`machine-safety`).

## Mistakes

- **Paying in full at delivery.** The unpaid part is what brings the technician back.
- **Accepting on the seller's sample part.**
- **Asking for fault current after the machine is on the floor.** It belongs in the quote.
- **"CE marked, so the electrical side is fine."** It isn't US approval (`machine-safety`).

## Audit

| Look for | Rating |
|---|---|
| A short-circuit rating below the available fault current, or either unknown | `BLOCKER` |
| An order with no acceptance test, holdback, prints or backup | `GAP` |
| Superseded standards named in a purchase specification | `DRIFT` |

## Why

### Asking in the order

**The reason:** large buyers' terms demand prints, software and spares at no extra cost, which shows
sellers agree to it. That it's cheapest then is trade sense; no study was found. **Cost:** a longer
order and some haggling. **Choose differently** for a cheap standard tool: take the maker's terms
and read the warranty.

### Two tests and a holdback

**The reason:** a machine is taken apart, trucked and releveled between the plant and your floor.
Money still owed gets faults fixed. **Cost:** travel, and a seller who may price the delay. **Choose
differently** for a stock machine with a good dealer nearby: one test on your floor, still with
money held.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `buy-docs` | Papers at no extra cost | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "a complete listing of recommended spare parts for the Equipment" | 2026-12-26 | 2027-12-26 |
| `buy-site` | Site needs within 30 days | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "no more than thirty (30) days after receipt of Buyer's purchase order" | 2026-12-26 | 2027-12-26 |
| `buy-license` | A license for good | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "irrevocable, perpetual, paid-up" | 2026-12-26 | 2027-12-26 |
| `buy-spares` | Special parts for 15 years | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "for a period of fifteen (15) years after the delivery of the Equipment" | 2026-12-26 | 2027-12-26 |
| `buy-warranty` | Warranty from acceptance | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "twelve (12) months after the date of Final Acceptance" | 2026-12-26 | 2027-12-26 |
| `buy-retest` | Seller pays for repeats | [Cummins terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf) | "tests performed after the first one" | 2026-12-26 | 2027-12-26 |
| `buy-sccr` | Rating against fault current, NEC 670.5 | [Eaton, 2020 code changes](https://www.eaton.com/content/dam/eaton/products/electrical-circuit-protection/fuses/code-updates/bus-ele-br-10970-nec-code-changes-2020.pdf) | "If the SCCR is less than the available fault current, the industrial machinery shall not be installed" | 2026-12-26 | 2027-12-26 |
| `buy-380` | A 380 V press brake | [Haas HPB-170-10-CE](https://haascnc.com/pre-install-guide/hpb-170-10-ce) | "Machines use a 3-phase 380V power supply." | 2026-12-26 | 2027-12-26 |
| `buy-mill-floor` | 6 in often serves | [Haas Mini Mill](https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/minimill-install-guide.html) | "concrete floor in industrial buildings is usually sufficient" | 2026-12-26 | 2027-12-26 |
| `buy-tip` | Tipping until anchored | [Haas HPB-170-10-CE](https://haascnc.com/pre-install-guide/hpb-170-10-ce) | "Press brakes have a high center of gravity and can become front heavy" | 2026-12-26 | 2027-12-26 |
| `buy-duty` | Machinery imports, 2026-10-28 | [Proclamation 11077](https://www.govinfo.gov/content/pkg/FR-2026-11-02/html/2026-22385.htm) | "one of these updates within 180 days of the date of this proclamation" | 2026-12-28 | 2027-04-26 |
| `buy-b554` | Tests are for the contract | [ASME B5.54](https://www.asme.org/codes-standards/find-codes-standards/b5-54-methods-performance-evaluation-computer-numerically-controlled-machining-centers) | "shall be the subject of contractual agreement between the Supplier and the User" | 2026-12-26 | 2027-12-26 |

## Sources

- [Cummins' capital equipment terms](https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf),
  revision B, read 2026-12-26: an example to learn from, not to copy
- [Eaton's summary of the 2020 electrical code](https://www.eaton.com/content/dam/eaton/products/electrical-circuit-protection/fuses/code-updates/bus-ele-br-10970-nec-code-changes-2020.pdf):
  short-circuit ratings
- [Haas pre-installation guides](https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/minimill-install-guide.html):
  what a maker's site page looks like
- [Proclamation 11077](https://www.govinfo.gov/content/pkg/FR-2026-11-02/html/2026-22385.htm), a US
  government work: imported machinery
