# Everyday process settings

Read this for the first setting to try on MIG, flux-core, laser, waterjet, drilling, sawing, milling
or turning in common steels, stainless and 6061, and for the test piece that proves it.

It covers starting points for uncoded work. Plasma and oxyfuel are `cutting-process-settings`; TIG
and wire, `wire-welding`; codes, WPS and preheat, `welding-procedures`; which process to pick and
hole limits, `plate-cutting-and-machining`; hot-work steel and thick plate,
`tool-steel-and-thick-plate-welding`; guards and fume control, `machine-safety`.

## Rules

1. **Take the setting from the maker's sheet for your exact wire, tool or machine, then prove it on
   scrap.** These are other makers' starting values, and they say as much (facts `eps-ssab`,
   `eps-osg`). The chart in your welder's door or on your insert box beats them.
2. **Coded, structural, pressure or lifting work needs its WPS,** and the settings come from that. A
   good test piece doesn't qualify a procedure.
3. **For MIG on carbon steel, start here,** ER70S-6 wire, clean metal, gun voltage:

   | Steel | Mode, gas | Wire, in | Wire in/min | Amps | Volts | Travel in/min |
   |---|---|---|---|---|---|---|
   | 24 ga | short-circuit, CO2 | .025 | 100 | 35 | 17 | 10 |
   | 20 ga | short-circuit, CO2 | .030 | 125 | 55 | 18 | 14 |
   | 16 ga | short-circuit, CO2 | .035 | 150 | 120 | 19 | 20 |
   | 10 ga | short-circuit, CO2 | .035 | 250 | 175 | 22 | 20 |
   | 3/16 in | short-circuit, CO2 | .045 | 150 | 165 | 19 to 21 | 15 |
   | 1/4 in, 3/16 leg | spray, 90/10 | .045 | 350 | 285 | 27 | 25 |
   | 3/8 in, 5/16 leg | spray, 90/10 | .045 | 475 | 335 | 30 | 13 |
   | 1/2 in, 3/8 leg | spray, 90/10 | .052 | 485 | 430 | 32 | 13 |

   They're Lincoln's, for fillets, flat or horizontal. **On 75/25 gas take 2 volts off the
   short-circuit rows** (fact `eps-lincoln`). Always write wire speed beside the wire's size: 250
   in/min is three different currents on three wires. Miller's rule, 1 amp per 0.001 in (fact
   `eps-miller-amps`), gives 60 A at 16 gauge against Lincoln's 120: start low on thin metal.
4. **Don't short-circuit plate.** It lies on top without fusing, and looks fine. Lincoln's usual
   range stops near 3/16 in (fact `eps-lincoln`), though its tables print a 1/4 in row. D1.1 doesn't
   prequalify it at any thickness (fact `eps-not-prequal`). From 1/4 in up, use spray flat or
   horizontal (fact `eps-lincoln-more`), and pulse or gas-shielded flux-core out of position.
5. **Set the gas and the stickout before the volts.** Short-circuit takes 25 to 30 cfh and spray 35
   to 50 (fact `eps-lincoln-more`). Lincoln holds the contact tip 1/2 in from the work for
   short-circuit and 5/8 to 3/4 for spray; Hobart, 1/4 to 3/8 for short-circuit. Longer stickout
   drops the current and the fusion at the same wire speed.
6. **For gas-shielded flux-core, start .045 E71T-1 at 250 in/min, 22 to 27 V, about 150 A,** 1 in
   tip to work, 40 to 50 cfh, for all positions (fact `eps-fcaw`). Self-shielded wire usually runs
   on the other polarity, electrode negative: read its label.
7. **Weld the test piece in the job's own thickness, fit, position and gas.** Make a T-joint 6 to 12
   in long, welded on one side:
   - Saw across it an inch from each end, sand, and etch with a weld-shop etchant by its safety
     sheet. The weld must reach the root (fact `eps-root`).
   - In a face shield, break the rest by folding the upright over onto the weld. That shows the
     whole length, where a cut shows one slice (fact `eps-break`). Bright, unfused plate at the root
     or a leg is a fail, however good the bead looks.
   - Then change one setting at a time: volts for a bead that ropes or splatters, wire speed for
     size, travel last.
8. **Read the fault.** Porosity: gas flow, leaks, drafts, dirt, stickout. Lack of fusion: arc on the
   puddle's leading edge, more wire speed or volts. Undercut: less current and voltage, slower
   travel (fact `eps-bernard`, for all three). Burn-through: the reverse of lack of fusion, with
   faster travel.
9. **Change the setup, not only the number, for other metals.**
   - **Stainless:** matching wire. Short-circuit takes a mostly helium gas: at 16 gauge, .035 at 180
     to 205 in/min, 85 to 95 A, 19 to 20 V; spray on 1/4 in, 98 argon and 2 oxygen, .045 at 300 to
     325, 25 to 26 V (fact `eps-stainless`). Its fume carries hexavalent chromium, which causes
     cancer: exhaust it at the arc, and have the exposure determined (facts `wear-cr6-pel`,
     `mg-cr6`). Joined to mild steel, 309L (fact `wirew-309l-dissimilar`).
   - **Galvanized:** take the zinc off 1 to 4 in each side, both faces (fact `eps-zinc`), and keep
     exhaust at the arc (fact `zinc-indoors`). Restore the coating after.
   - **Aluminum:** argon, U-groove rolls, and a spool gun or push-pull gun for thin wire (fact
     `eps-aluminum`).
10. **For cutting tools, turn surface speed into rpm, then rpm into feed.** Inch: rpm = 12 × SFM
    (feet/min) ÷ (π × inches). Metric: rpm = 1000 × m/min ÷ (π × mm). One m/min is 3.28 SFM. A
    drill or lathe feed is per turn; a mill's is per tooth, times teeth. In a sheet, with SFM in A2,
    diameter in B2, feed in C2 and teeth in D2 (1 for a drill):

    ```text
    rpm      =12*A2/(PI()*B2)
    in/min   =12*A2/(PI()*B2)*C2*D2
    ```

    A 1/2 in drill at 105 SFM and 0.010 in a turn is 802 rpm and 8.0 in/min. The lowest marked limit
    of cutter, chuck and machine wins.
11. **Start cutting at the low end,** in SFM, and feed at the maker's figure:

    | Tool | Low-carbon (A36, 1018) | 4140 | 304, 316 | 6061 | Hardox 400 |
    |---|---|---|---|---|---|
    | Cobalt drill (OSG; SSAB) | 105 to 130 | 65 to 80 | 40 to 60 | ask maker | 23 to 30 |
    | Its feed, 1/2 in, in/turn | .010 to .013 | .010 to .013 | .005 to .013 | ask maker | .004, at 10 mm |
    | Carbide end mill (Harvey; SSAB) | 100 to 300 | 50 to 250 (4340) | 100 to 250 | 800 to 1,500 | 246 to 328 |
    | Its chip, 1/2 in, in/tooth | .003 | .001 | .0015 | .004 | by width |
    | Insert, turning (Kyocera; SSAB) | 590 to 860 | 500 to 790 | 330 to 590 | 660 to 1,650 | 427 at .004 |
    | HSS lathe bit (Army) | 80 to 100 | 60 to 80 | 40 to 50 | 200 to 300 | no |
    | Bimetal band saw, 4 in (Lenox) | 250 to 270 | 225 | 90 to 115 | 300 and up | ask maker |

    Facts `eps-osg`, `eps-harvey`, `eps-kyocera`, `eps-army`, `eps-lenox`, `eps-ssab`. The insert
    row is one maker's grades on a rigid machine, a continuous cut and roughing feeds. A light
    machine, a long overhang or no coolant starts lower. A dry saw loses 30 to 50%.
12. **Keep the feed on in stainless.** It hardens under a tool that rubs, so never dwell, peck
    lightly or finish by a hair (fact `eps-dwell`). If it squeals, slow the spindle.
13. **In wear plate, stiffness decides.** On a drill press use a short cobalt drill, clamp hard, and
    ease off as it breaks through; carbide, at 164 to 230 SFM, needs a rigid machine and coolant
    through the drill. Cobalt drills stop at about 500 Brinell.
14. **Prove a cut on one part, then read the tool.** Even wear on the flank: lower the speed. Metal
    stuck on the edge: raise it. Chipped edge: stiffen the setup, ease the feed (fact `eps-wear`).
    Blue chips from an HSS tool mean slow down.
15. **On laser and waterjet, the machine's cut chart sets the numbers; you set the result.** Tell
    the cutter: material and grade, thickness, tolerance, which edges get welded or painted, and
    which holes are drilled later. Three things to know:
    - Oxygen leaves an oxide skin that paint may not hold to; ask for nitrogen, or have the edge
      cleaned (fact `eps-nitrogen`).
    - One cutter's laser holes start at about half the thickness (fact `eps-hole`). Drill smaller.
    - Garnet alone is about $15 to $30 an hour at a pound a minute (fact `eps-garnet`), so ask for
      slow, fine edges only where they matter.

    Cut one part with the job's smallest hole and longest slot, measure it, then release the sheet.
16. **Write down what worked:** material, tool or wire and maker, gas, settings, machine, date, and
    the test result. The second job starts there, not here. At a company the welding lead or
    programmer owns that sheet; at home, a notebook.

## Mistakes

- **Wire speed or rpm with no wire or tool size.** It means nothing alone.
- **HSS speeds on carbide, or the reverse.** They differ several times over; 10 to 15 SFM for
  carbide in AR400 is an HSS habit.
- **SFM typed into the metric formula.** The spindle runs 3.28 times too fast.
- **Feed per turn used as feed per tooth.** A four-flute cutter then sees four times the feed.
- **Trusting the bead.** Cold lap hides under a good one.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Coded work off a chart | Structural or lifting weld, no WPS | `BLOCKER` | `welding-procedures` |
| Short-circuit on plate | 1/4 in or more, no fusion test | `BLOCKER` | Spray, pulse or flux-core; test |
| No test piece | A new setting straight on the job | `GAP` | Rules 7 and 14 |
| Setting with no size or maker | Bare in/min, rpm or volts | `GAP` | Name the wire or tool |
| Feed units | in/turn or in/tooth unclear | `DRIFT` | State both |
| Settings unrecorded | Each shift finds its own | `DRIFT` | Rule 16 |

## Why

- **The reason:** a chart knows the wire or tool, not your machine, fit-up, cable or clamp. The bad
  cases are quiet: a cold weld looks good.
- **What others do:** makers publish starting ranges; codes ask for a qualified procedure instead.
- **What it costs:** two scraps and a saw cut for each new setting.
- **When to choose differently:** a machine with proven programs or a synergic welder with its own
  chart: start from those, and still test.

## Facts

Worked again on 2026-12-28: the rpm sums, and that Lincoln's spray rows deposit enough metal for the
leg they name.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eps-lincoln` | Guide C4.200, 08/14: pages 7, 67, 68 | [Lincoln, by a distributor](https://static.gasandsupply.com/docs/LIN_c4200.pdf) | Checked by hand, 2026-12-28: “Decrease 2 volts for Argon/CO2 blend” and “typically considered to be 0.024” – 0.20”” | 2026-12-28 | 2027-12-28 |
| `eps-lincoln-more` | Spray needs 82% argon or more; pages 9 and 28 | [Same guide](https://static.gasandsupply.com/docs/LIN_c4200.pdf) | Checked by hand, 2026-12-28: “Restricted to the flat and horizontal welding positions” and “nominally set at 35 - 50 cfh” | 2026-12-28 | 2027-12-28 |
| `eps-stainless` | Pages 71 to 74; 90 helium, 7.5 argon, 2.5 CO2 | [Same guide](https://static.gasandsupply.com/docs/LIN_c4200.pdf) | Checked by hand, 2026-12-28: tables, not prose | 2026-12-28 | 2027-12-28 |
| `eps-miller-amps` | Rule of thumb | [Miller](https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/mig-welding-setting-the-correct-parameters) | "each .001 inch of material thickness requires 1 amp of output" | 2026-12-28 | 2027-12-28 |
| `eps-not-prequal` | D1.3 does prequalify it, to 3/16 in | [The Fabricator](https://www.thefabricator.com/thewelder/article/arcwelding/short-circuit-mig-prequalification-in-aws-welding-codes) | Checked by hand, 2026-12-28: “GMAW-S is not a prequalified process per AWS D1.1” | 2026-12-28 | 2027-12-28 |
| `eps-fcaw` | UltraCore 71A85, 75 to 85% argon, DC+ | [Lincoln](https://ch-delivery.lincolnelectric.com/api/public/content/bccbb0275c274b939093bd89ddb193f5) | Checked by hand, 2026-12-28: “22-27” volts at “(250)” in/min | 2026-12-28 | 2027-12-28 |
| `eps-root` | How a fillet's etched slice is judged | [OpenWA](https://openwa.pressbooks.pub/welding1/chapter/wa17-3/) | "Fillet welds shall have fusion to the root of the joint" | 2026-12-28 | 2027-12-28 |
| `eps-break` | Break and etch show different things | [ESAB](https://esab.com/us/nam_en/esab-university/blogs/introduction-to-destructive-weld-testing/) | Checked by hand, 2026-12-28: “rather than a cross-sectional snapshot, like the macro etch test” | 2026-12-28 | 2027-12-28 |
| `eps-bernard` | Porosity, fusion and undercut | [Bernard](https://www.bernardtregaskiss.com/the-basics-mig-troubleshooting/) | "first check the regulator or flow meter" and "reduce the welding current, decrease the welding arc voltage" | 2026-12-28 | 2027-12-28 |
| `eps-zinc` | Galvanized preparation | [AGA](https://galvanizeit.org/knowledgebase/article/can-you-weld-galvanized-steel) | "removed at least 1-4 inches from either side of the intended weld" | 2026-12-28 | 2027-12-28 |
| `eps-aluminum` | .030 in wire misfeeds when pushed | [Miller](https://www.millerwelds.com/en-US/resources/knowledge-hub/aluminum-welding/mig/mig-welding-aluminum-important-questions-and-best-practices) | "It requires u-groove drive rolls" | 2026-12-28 | 2027-12-28 |
| `eps-osg` | EX-GOLD cobalt drills, page 352 | [OSG](https://osgtool.com/content/literature/8002024CA/Tech%20pg.%20List%20(s)-%201000_%201500.pdf) | Checked by hand, 2026-12-28: “Recommended feeds and speeds are starting points only.” | 2026-12-28 | 2027-12-28 |
| `eps-harvey` | Small carbide end mills | [Harvey Tool](https://harveytool.com/resources/general-machining-guidelines) | "10XX, 11XX, 13XX" and "4340, 6150, 52100, H-11, H-13" | 2026-12-28 | 2027-12-28 |
| `eps-kyocera` | Negative inserts, CA55 and CA65 grades, page D46 | [Kyocera](https://cdn.shopify.com/s/files/1/0612/0733/files/Kyocera_Turning_Parameters-Negative_Inserts.pdf) | Checked by hand, 2026-12-28: “590 - 730 - 860” | 2026-12-28 | 2027-12-28 |
| `eps-army` | TC 9-524, Table 7-2, 1996 | [US Army](https://archive.org/download/MManuals/UsArmyMachinistFundamentals-machineTools1996.pdf) | Checked by hand, 2026-12-28: “Straight Turning and Threading With HSS Tool Bits” | 2026-12-28 | 2027-12-28 |
| `eps-lenox` | Bimetal, annealed, flood; July 2017 | [Lenox, by a distributor](https://www.dillonsupply.com/UserFiles/documents/resources/dillon_lenox_sawing_solutions_guide_july_2017.compressed.pdf) | Checked by hand, 2026-12-28: a table, not prose | 2026-12-28 | 2027-12-28 |
| `eps-ssab` | Hardox drilling, milling, turning, 2024 | [SSAB](https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf) | Checked by hand, 2026-12-28: “to test and verify the same” | 2026-12-28 | 2027-12-28 |
| `eps-dwell` | Austenitic stainless, drilling | [BSSA](https://bssa.org.uk/bssa_articles/speeds-and-feeds-for-drilling-and-reaming-stainless-steels/) | "Dwell or rubbing must be avoided." | 2026-12-28 | 2027-12-28 |
| `eps-wear` | Wear signs and cures | [Seco](https://www.secotools.com/article/tool_wear_patterns_in_machining?language=en) | "reduce the cutting speed" and "increase the cutting speed and or feed rate" | 2026-12-28 | 2027-12-28 |
| `eps-nitrogen` | Why the assist gas matters | [Bystronic](https://bystronic.com/usa/en-us/news/211001-high-powered-lasers-and-assist-gas) | "Powder coatings and paint often cannot adhere to oxidized metal edges." | 2026-12-28 | 2027-12-28 |
| `eps-hole` | One vendor's limit; ask yours | [SendCutSend](https://sendcutsend.com/blog/understanding-small-geometry-in-laser-cutting/) | "approximately 50% of the material thickness" | 2026-12-28 | 2027-06-28 |
| `eps-garnet` | $0.25 to $0.50 a pound, undated | [OMAX](https://www.omax.com/en/media-center/tips/gem-makes-cut/) | "approximately 1 lb of garnet per minute" | 2026-12-28 | 2027-06-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| Lincoln, Miller, Bernard, ESAB, Hobart (QCL-6) | Welding | All rights reserved: figures and short quotes |
| OpenWA Introduction to Welding | Fillet test | CC BY 4.0 |
| OSG, Harvey Tool, Kyocera, Lenox, SSAB, Seco, BSSA | Cutting | All rights reserved: figures and short quotes |
| US Army TC 9-524 | HSS turning | Public domain |
| Bystronic, SendCutSend, OMAX, AGA, The Fabricator | Laser, waterjet, zinc, D1.1 | Their own terms: short quotes |
