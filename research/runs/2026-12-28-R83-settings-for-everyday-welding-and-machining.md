# Verification: R83 settings for everyday welding and machining (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited, but for links to document-sharing sites, which are now plain notes.

Checked 2026-12-28 for the module `everyday-process-settings`. Of 26 claims, 18 were verified, 5 were contradicted in whole or part, and 3 couldn't be checked and aren't used. 4 more rows are gaps in the report that a source filled. PDFs were read by hand; every web-page quote in the module was found again by script. No weld was made and no metal was cut.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| Lincoln's 2014 settings pages (67 to 77) weren't readable, so the 1998 edition is used | contradicted: C4.200 08/14 opens in full and its tables are the module's MIG numbers | Lincoln C4.200, distributor copy (Lincoln's own URL answers 403) |
| "Decrease 2 volts for Argon/CO2 blend" | verified, in the 2014 edition too | C4.200, page 67 |
| Short-circuit ends at 0.20 in ("Lincoln's 0.20 inch limit") | contradicted as a limit: page 7 says "typically considered"; page 67 prints a 1/4 in row and page 68 vertical-up fillets on 5/16 and 3/8 in | C4.200, pages 7, 67, 68 |
| Short-circuit gas 20 to 35 cfh, spray 35 to 50 | verified | C4.200, page 28; Hobart QCL-6 sheet |
| Spray needs 18% CO2 or less, flat and horizontal only | verified | C4.200, page 9 |
| Transition currents by wire on 90/10 | verified; not used | C4.200, page 9 |
| Stainless 98/2 CO2 transition rows look inverted | verified as printed; not used | C4.200, page 9 |
| One stickout for every maker | contradicted: Hobart's sheet uses 1/4 to 3/8 in tip to work for short-circuit, Lincoln 1/2, and Lincoln's own text and spray tables differ | Hobart QCL-6, rev 180301; C4.200, pages 17, 67, 68 |
| Miller: 1 amp per 0.001 in; in/min per amp by wire | verified | Miller, Setting the Correct Parameters |
| Lincoln's sheet amps run about twice Miller's rule | verified: 120 A against 60 at 16 gauge | Both |
| GMAW-S isn't prequalified in D1.1; D1.3 allows it to 3/16 in | verified in a trade column by a welding inspector; the codes themselves weren't opened | The Fabricator, updated 2024-02-08 |
| Weld test: section, etch, break | verified | OpenWA chapter 17.3; ESAB, destructive testing |
| Flux-core settings: not found | gap filled for gas-shielded .045 E71T-1; self-shielded tables still not found | Lincoln UltraCore 71A85, C3.12.6, 08/24 |
| Stainless settings and the helium mix | verified | C4.200, pages 71 to 74 |
| Zinc off 1 to 4 in each side, both faces | verified | American Galvanizers Association |
| Aluminum push feeding: limited, U-groove rolls | verified | Miller |
| Undercut and burnback cures (no opened source) | gap filled | Bernard, MIG troubleshooting |
| SSAB: Hardox 400 at 7 to 9 m/min HSS and 50 to 70 carbide | verified, plus its milling and turning rows, which the report didn't have | SSAB, Machining of Hardox, 2024 |
| `speeds.py` and its worked examples | verified: we ran it and every assert passes. The module gives the same sums as two spreadsheet formulas instead | Our run |
| "10 to 15 SFM for carbide in AR" is an HSS number | verified in effect: SSAB's HSS range for Hardox 500 is 3 to 5 m/min, 10 to 16 SFM | SSAB, 2024 |
| Drill, mill, turning and saw speeds for A36, 4140, 304 and 6061: not found from a maker | gap filled, apart from drilling 6061 | OSG list 1000/1500; Harvey Tool; Kyocera D46; US Army TC 9-524 table 7-2; Lenox guide, July 2017 |
| Wear sign to cure table (secondary) | gap filled at a maker | Seco; SSAB pages 20 and 21 agree on flank wear and build-up |
| OMAX: laser "generally less than 0.25 in" | contradicted: a 6 kW data sheet gives 25 mm in mild steel, 32 mm with a thick-sheet package. Not used in the module | Trumpf TruLaser 5030 data sheet |
| OMAX: 1 lb of garnet a minute; price a pound | verified; prices undated | OMAX |
| OMAX: $25 to $35 an hour to run | contradicted in part: the page gives $25 to $30 and $25 to $35, and garnet alone at its own prices is $15 to $30, so the total is likely low. Total not used | OMAX, before buying |
| Nitrogen edges and paint | verified, 2021 | Bystronic |
| Holes at least half the thickness by laser | verified as one vendor's rule | SendCutSend |
| Lincoln 1998 guide | couldn't be checked: its host fails TLS from here. Not used | |
| Sandvik formula pages; Trumpf's own site | couldn't be checked: empty script page, 403. Not used | |
| D1.1:2025's clause number for GMAW-S | couldn't be checked: secondary only. Not used | |

The rest of the report (OSHA hexavalent chromium, ordering checklist, tool versions) repeats modules that exist or wasn't used.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R83 · FORM: research-result v1
Save as: R83-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R83: Starting settings for everyday MIG welding, laser, waterjet, drilling, milling and turning

Module named: `everyday-process-settings` (metal-fabrication skill). Researched 28 December 2026.

The bottom line: four of the seven "What we believe" items need correcting, and the three biggest corrections are these. Short-circuit MIG runs out of fusion margin below 1/4 inch: Lincoln's current guide puts its useful range at 0.024 to 0.20 inch.\[1\] Carbide on AR plate is not a "low speed" tool: SSAB's carbide speeds on Hardox 400 are about seven times its HSS speeds.\[2\] And "slow the speed first" holds only when the tool is wearing, not when it chips or rubs.

## 1. Summary

- Set MIG by wire feed speed (WFS) first. At a fixed wire size and stickout, WFS sets the current; voltage then sets arc length. Miller's starting rule is 1 A per 0.001 inch of thickness for a single pass.\[3\]
- WFS for the same current depends heavily on wire size. Miller's multipliers are 2 in/min per amp for .030 wire, 1.6 for .035 and 1 for .045, so a WFS number is meaningless without the wire size.\[3\]
- Lincoln's 2014 GMAW guide puts short-circuit transfer (GMAW-S) at 0.024 to 0.20 inch base metal, plus open roots on heavier plate.\[1\] The 1998 edition said 1/8 inch.\[1\]\[4\] Above about 3/16 inch, use spray, pulse or gas-shielded flux-cored wire.
- Under AWS D1.1, GMAW-S is not prequalified: Braun Intertec's Paul Cameron, writing in The Fabricator (updated Feb 8 2024), notes that short-circuit "has the potential to generate a lack of fusion". Code work in short-circuit needs a WPS qualified by test. A good-looking test piece is not a substitute.
- Gas: 75/25 argon/CO2, or 100% CO2, for short-circuit. Lincoln limits axial spray to CO2 of 18% or less, and its spray tables use 90/10.\[1\]\[4\]\[5\]
- Flow: makers give 20–35 cfh for short-circuit and 35–50 cfh for spray. Stickout is 3/8–1/2 inch for short-circuit and 3/4–1 inch for spray.\[1\]\[4\]\[6\]\[7\]
- Spray transfer is limited to flat and horizontal.\[1\] Out of position, Hobart says short-circuit or pulsed spray "must be used".\[1\]\[6\]
- Galvanized: grind the zinc back 1–4 inches from the joint (American Galvanizers Association).\[8\] Stainless: the fume carries hexavalent chromium, with an OSHA PEL of 5 µg/m³ as an 8-hour TWA and an action level of 2.5 µg/m³ (29 CFR 1910.1026; osha.gov text via search extract).
- Aluminum wire needs U-groove drive rolls and a short feed path: a spool gun or push-pull gun, or push-only on a limited basis with a straight cable.\[1\]\[9\]\[10\]
- OMAX's own comparison gives waterjet ±0.003 inch average against plasma's ±0.030–0.060 inch.\[11\] Its claim that lasers cut "generally less than 0.25 inch" is out of date for fiber lasers (contested).\[11\]\[12\]
- OMAX (vendor) puts waterjet operating cost at roughly USD 25–35 per hour before labor. Garnet, used at about 1 lb/min, is the biggest consumable.\[13\]\[14\]
- AR plate (SSAB Hardox data): use HSS or HSS-Co only on unstable machines and only up to 500 HB, at 7–9 m/min on Hardox 400 and 3–5 m/min on Hardox 500. Solid carbide runs 50–70 and 35–50 m/min, on a stable machine with internal coolant.\[2\]\[15\]
- The arithmetic is the same everywhere: rpm = SFM × 12 / (π × D in inches), or rpm = Vc × 1000 / (π × D in mm). Table feed = rpm × chip load × teeth; drill feed = rpm × feed per rev.\[2\]\[16\]\[17\]\[18\]
- Speed shortens tool life more than feed does (Taylor).\[19\]\[20\] But diagnose before changing anything: wear means slow down, chipping means lower feed or more rigidity, and rubbing or work-hardening means more feed.
- Every maker chart we opened carries a "test and verify" disclaimer.\[2\] Run a test piece on your own machine, and for code work, qualify the WPS.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| 1 | Set MIG by WFS first, then voltage, then travel; amperage follows WFS for a given wire and stickout. | **Confirmed, with two additions** | Correct for constant-voltage machines. (a) WFS in in/min only means something with the wire size: Miller gives 2 in/amp for .030, 1.6 for .035 and 1 for .045.\[3\] (b) On thin sheet, travel speed is the working heat control. Miller fixes burn-through by "reducing voltage or wire feed speed" and adds that faster travel "may also help".\[21\] | Miller, "MIG Welding: Setting the Correct Parameters" (Jun 30 2025); Miller, "Tips for Troubleshooting Common MIG Weld Defects" (Feb 19 2024) |
| 2 | Short-circuit on plate of 1/4 inch and up risks lack of fusion that looks sound. | **Corrected: the limit is lower** | Lincoln's 2014 guide gives a usable range of 0.024–0.20 inch. Its limitations list says "Poor welding procedure control can result in incomplete fusion." The 1998 edition said "not more than 1/8 in." Hobart: short-circuit suits thin material, "usually 1/8 inch or less". GMAW-S is still the right choice for open roots on heavier plate.\[1\]\[4\]\[22\] | Lincoln C4.200 (08/14 and 9/98); Hobart transfer-modes article (modified 2025-05-05; search extract, see section 9) |
| 3 | 75/25 suits short-circuit; spray needs more than about 80% argon. | **First half confirmed; second half contested** | Lincoln: short-circuit uses 100% CO2 or "75-80% argon, plus 25-20% CO2". For axial spray, Lincoln requires CO2 "18% or less", which means at least 82% argon.\[1\] An open textbook and The Fabricator say a minimum of 80% argon, and The Fabricator lists a .035 spray transition at 195 A on 80/20 (both search extracts).\[23\]\[24\] Practical answer: use 90/10 or 95/5 argon/oxygen for spray. Do not count on 80/20. | Lincoln C4.200 (08/14); Open Washington "Introduction to Welding" 10.4; The Fabricator |
| 4 | Laser beats plasma on thin sheet and small holes; waterjet wins on thick, heat-sensitive or mixed material at a higher cost per inch. | **Mostly confirmed; one vendor figure is out of date** | OMAX's table gives laser ±0.001 inch and plasma ±0.030–0.060 inch, and says waterjet has no heat-affected zone and cuts "virtually all materials". The same table puts laser thickness at "Generally less than 0.25" inch. Fiber lasers now cut far thicker: Trumpf's TruLaser 5030/5040/5060 page lists "Maximum sheet thickness, stainless steel 25 mm" with the 6 kW TruFiber 6001 (vendor). Cost per inch: no primary per-inch figure was found. OMAX gives hourly running cost only. | OMAX "Waterjet cutting compared" (read 2026-12-28); Trumpf TruLaser 5030/5040/5060 page (vendor) |
| 5 | Speed wears a tool faster than feed, so when a tool fails early, slow the surface speed before the feed. | **First half confirmed; the rule is corrected** | Taylor's law makes speed the dominant variable (Lund University thesis, search extract: "cutting speed vc will be the most influential factor").\[20\] Slowing down only cures wear-type failures: flank wear, cratering, heat colour. Chipping or breakage needs lower feed or a more rigid setup. Rubbing in 304/316 or AR plate needs more feed, because a light feed work-hardens the surface. SSAB's troubleshooting tables tell you to raise speed for some symptoms and lower it for others.\[25\] | Lund University (Johansson); SSAB Hardox machining brochure (2024) |
| 6 | AR400 can be drilled with cobalt or carbide at low speed and steady feed; AR500 needs carbide. | **Corrected** | SSAB: "HSS drills are only suitable up to 500 Brinell", and only for unstable machines: 7–9 m/min on Hardox 400 and 3–5 m/min on Hardox 500. Carbide is not slow. Solid carbide runs 50–70 m/min on Hardox 400 (164–230 SFM)\[15\] and 35–50 m/min on Hardox 500, and needs a stable machine and internal coolant. Hardox 500 runs 450–540 HBW\[2\] and generic AR500 is often quoted at 460–544 HB (secondary).\[15\]\[26\] Plate above 500 HB is carbide-only, so carbide is the safe default for AR500, but HSS-Co is not ruled out below 500 HB. | SSAB "Machining recommendations for Hardox" (2024) |
| 7 | A chart is a starting point; the settings that count come from a test piece on the shop's own machine. | **Confirmed, with a code caveat** | SSAB's brochure: "It is the user's responsibility … to test and verify the same." For AWS D1.1 work, a shop test piece does not qualify a GMAW-S procedure: The Fabricator (Cameron, updated Feb 8 2024) states "GMAW-S is not a prequalified process per AWS D1.1", so the WPS must be qualified by test. AWS D1.3 (sheet steel) does allow prequalified GMAW-S on material "3/16-in. thick or less". | SSAB (2024); The Fabricator, Cameron, "Short-circuit MIG prequalification in AWS welding codes" |

## 3. Facts table

"Snippet" marks a quote taken from a search extract because the page body did not render when opened. Re-open it before relying on it (see section 9).

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Usable thickness for short-circuit MIG (Lincoln, current) | 0.024–0.20 in\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "typically considered to be 0.024" – 0.20" (0.6 – 5.0 mm) material" | Issue 08/14\[1\] |
| 2 | Same limit, older Lincoln edition | ≤1/8 in\[4\] | https://referenciaict.uo.edu.cu/sites/default/files/Guia%20de%20soldadura%20MIG-MAG.pdf | "generally limited to metal thicknesses not more than 1/8 in." | 9/98 |
| 3 | Short-circuit fusion risk | Incomplete fusion (cold lap)\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "Poor welding procedure control can result in incomplete fusion." | 08/14\[1\] |
| 4 | Short-circuit gases | 100% CO2 or 75–80% Ar + 25–20% CO2\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "a mixture of 75-80% argon, plus 25-20% CO2" | 08/14\[1\] |
| 5 | Axial spray gas limit | CO2 ≤18%\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "argon + CO2, where the CO2 levels are 18% or less" | 08/14\[1\] |
| 6 | Spray position limit | Flat and horizontal only\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "Restricted to the flat and horizontal welding positions." | 08/14\[1\] |
| 7 | Spray transition current, .035 solid, 90/10 | 175–185 A\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "0.035 (0.9) 90% Argon, 10% CO2 175 - 185" | 08/14\[1\] |
| 8 | Pulsed spray gas limit, carbon steel | ≤18% CO2\[1\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "Argon based shielding gas selection with a maximum of 18% CO2" | 08/14\[1\] |
| 9 | Gas flow, short-circuit (Lincoln) | 25–30 cfh | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "is usually 25 - 30 cfh" | 08/14\[1\] |
| 10 | Gas flow, globular/spray (Lincoln) | 35–50 cfh | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "nominally set at 35 - 50 cfh" | 08/14\[1\] |
| 11 | Stickout, short-circuit (Lincoln) | 3/8–1/2 in\[7\] | https://static.gasandsupply.com/docs/LIN_c4200.pdf | "held between 3/8"-1/2"" | 08/14\[1\] |
| 12 | Gas and flow, short-circuit (Hobart QCL-6) | CO2 or 75/25 at 20–35 cfh\[6\] | https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/QCL_6.pdf | "100% CO2 or 75% Ar/25% CO2 at 20-35 cfh" | Rev. 2018-03-01\[6\] |
| 13 | Gas and flow, spray (Hobart QCL-6) | 90/10 at 35–50 cfh\[6\] | same as #12 | "90% Ar/10% CO2 at 35-50 cfh" | 2018-03-01\[6\] |
| 14 | Out-of-position transfer (Hobart) | Short-circuit or pulse only\[6\] | same as #12 | "short circuit or pulsed spray transfer modes must be used." | 2018-03-01 |
| 15 | Amperage rule (Miller) | 1 A per 0.001 in; WFS multipliers .030 = 2, .035 = 1.6, .045 = 1 in/amp\[3\] | https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/mig-welding-setting-the-correct-parameters | "each .001 inch of material thickness requires 1 amp of output." | 2025-06-30\[3\] |
| 16 | Lincoln table voltage with mixed gas | Subtract 2 V from CO2 values\[4\] | https://referenciaict.uo.edu.cu/sites/default/files/Guia%20de%20soldadura%20MIG-MAG.pdf | "Decrease 2 Volts for Ar/CO2 Mix." | 9/98 |
| 17 | Wire stickout limit for porosity (Miller) | ≤1/2 in past the nozzle | https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/troubleshooting-weld-defects | "extend the wire no more than 1/2 inch past the nozzle."\[21\] | 2024-02-19 |
| 18 | Arc placement against lack of fusion (Miller) | Leading edge, 0–15° gun angle | same as #17 | "keeping the arc on the leading edge of the weld pool"\[21\] | 2024-02-19 |
| 19 | Self-shielded flux-cored polarity (Miller) | DCEN, drag technique | same as #17 | "weld with straight polarity (electrode negative)"\[21\] | 2024-02-19 |
| 20 | GMAW-S under AWS D1.1 | Not prequalified; WPS must be qualified by test. AWS D1.3 allows prequalified GMAW-S at 3/16 in or less | The Fabricator / The Welder, P. Cameron (Braun Intertec), "Short-circuit MIG prequalification in AWS welding codes" (exact URL not captured; search by title) | "GMAW-S is not a prequalified process per AWS D1.1" | 2014-04-21, updated 2024-02-08 |
| 21 | Galvanized prep (AGA) | Remove zinc 1–4 in each side, both faces | https://galvanizeit.org/knowledgebase/article/can-you-weld-galvanized-steel (snippet) | "removed at least 1-4 inches from either side of the intended weld"\[8\] | Read 2026-12-28 |
| 22 | Aluminum push-only feeding (Miller) | U-groove rolls, straight cable | https://www.millerwelds.com/en-US/resources/knowledge-hub/aluminum-welding/mig/mig-welding-aluminum-important-questions-and-best-practices (snippet) | "requires u-groove drive rolls to provide more surface contact"\[9\] | Read 2026-12-28 |
| 23 | Waterjet accuracy (OMAX, vendor) | ±0.003 in average, to ±0.001 in | https://www.omax.com/en/learn/waterjet-cutting-compared/ | "Average of ±0.003" (±0.08 mm)"\[11\] | Read 2026-12-28 |
| 24 | Plasma accuracy (OMAX table, vendor) | ±0.030 to ±0.060 in | same as #23 | "±0.030 to ±0.060" (±0.75 to ±1.55 mm)"\[11\] | Read 2026-12-28 |
| 25 | Laser thickness (OMAX table; contested) | "<0.25 in" | same as #23 | "Generally less than 0.25"(6.35mm)"\[11\] | Read 2026-12-28 |
| 26 | Waterjet thickness (OMAX, vendor) | Up to 24 in | same as #23 | "Up to 24" (61cm), virtually any material"\[11\] | Read 2026-12-28 |
| 27 | Waterjet operating cost (OMAX, vendor) | USD 25–35/h, labor excluded | https://www.omax.com/en/learn/what-to-consider-before-buying/ (snippet) | "UDS $25-35 per hour, not including labor cost" (typo "UDS" is OMAX's)\[14\] | Read 2026-12-28 |
| 28 | Garnet use and price (OMAX, vendor) | ~1 lb/min; alluvial $0.25–0.30/lb, hard-rock $0.40–0.50/lb | https://www.omax.com/en/media-center/tips/gem-makes-cut/ (snippet) | "approximately 1 lb of garnet per minute"\[13\] | Undated; read 2026-12-28 |
| 29 | Laser minimum hole (SendCutSend, vendor) | ≈50% of material thickness | https://sendcutsend.com/blog/understanding-small-geometry-in-laser-cutting/ (snippet) | "need to be approximately 50% of the material thickness"\[27\] | 2022-11-16, mod. 2024-04-05 |
| 30 | Hardox typical hardness | 400: 370–430 HBW; 500: 450–540 HBW | https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf?m=20240912073253 | "Hardox® 500 450 – 540"\[2\] | 2024 (file stamp 2024-09-12) |
| 31 | HSS drill limit on Hardox | ≤500 HB, unstable machines only | same as #30 | "HSS drills are only suitable up to 500 Brinell."\[2\] | 2024 |
| 32 | HSS drill speed | Hardox 400: 7–9 m/min; 500: 3–5 m/min | same as #30 | "Hardox® 500 3 – 5 0.08"\[2\] | 2024 |
| 33 | Solid carbide drill speed | Hardox 400: 50–70 m/min; 500: 35–50 m/min | same as #30 | "Hardox® 400 50 – 70 0.03 – 0.06"\[2\] | 2024 |
| 34 | Indexable insert drill speed | Hardox 400: 60–120 m/min; 500: 40–70 m/min | same as #30 | "Hardox® 400 60 – 120 0.04 – 0.10"\[2\] | 2024 |
| 35 | Coolant concentration (SSAB) | 8–12% | same as #30 | "Coolant mix 8-12%."\[2\] | 2024 |
| 36 | Breakthrough technique (SSAB) | Stop feeding about 1 s before breakthrough | same as #30 | "disengage the feed rate for about a second"\[2\] | 2024 |
| 37 | Tapping Hardox | ≤500 HB with 4-flute taps; hole may be 3% oversize | same as #30 | "tapping up to 500 Brinell with four-flute taps"\[2\] | 2024 |
| 38 | Milling flame-cut edges (SSAB) | Depth of cut ≥2 mm | same as #30 | "should be at least 2 mm"\[2\] | 2024 |
| 39 | Spindle speed formula (SSAB, metric) | n = Vc × 1000 / (π × Dc) | same as #30 | "n = Vc x 1000/(π x Dc)"\[2\] | 2024 |
| 40 | Chart disclaimer (SSAB) | User must test | same as #30 | "to test and verify the same"\[2\] | 2024 |

## 4. Findings

### 4.1 Q1 — MIG and flux-cored welding on carbon steel, 22 gauge to 3/4 inch

**How to set the machine.** On a constant-voltage MIG machine, WFS sets the current at a given wire size and stickout. Miller starts from "1 amp of output" per 0.001 inch of thickness for a single pass.\[3\] It sizes wire by current: .023 for 30–130 A, .030 for 40–145 A, .035 for 50–180 A, .045 for 75–250 A. It converts current to WFS at 2 in/amp (.030), 1.6 (.035) and 1 (.045). Voltage is then tuned "for a crisp, stable arc".\[3\] Lengthening the stickout at the same WFS lowers the current.\[1\]\[4\] Miller warns that excess stickout causes porosity and spatter.\[21\] So stickout is a setting, not a habit.

**Starting values agreed across three makers, ER70S-6 solid wire.** Lincoln's thickness rows are from C4.200 (9/98) Table 6, written for CO2. Lincoln's footnote says to subtract 2 V for argon/CO2.\[4\] Hobart QCL-6 gives current against WFS with no thickness, so we matched it at Lincoln's WFS.\[6\] Miller's column is our arithmetic from Miller's rule. The spread between makers is the real uncertainty band. Lincoln runs hotter than Miller's rule on sheet.

| Thickness | Wire | Lincoln WFS / V (CO2) / approx. A | Hobart A at that WFS (.035 short-circuit) | Miller rule: A → WFS | Mode |
|---|---|---|---|---|---|
| 22–20 ga (0.030–0.036 in) | .030 | 125 in/min / 18 V / 55 A (20 ga) | below Hobart's lowest point (70 A at 95 in/min) | 36 A → 72 in/min | Short-circuit |
| 18 ga (0.048 in) | .030 | 150 / 18 V / 70 A (Table 7, vertical-down) | n/a | 48 A → 96 in/min | Short-circuit |
| 16 ga (0.060 in) | .035 | 150 / 19 V / 120 A | 100 A at 150 in/min, 18.5 V | 60 A → 96 in/min | Short-circuit |
| 14 ga (0.075 in) | .035 | 175 / 20 V / 130 A | ≈115 A at 190 in/min, 19.5 V | 75 A → 120 in/min | Short-circuit |
| 12 ga (0.105 in) | .035 | 225 / 21 V / 160 A | 145 A at 225 in/min, 20.5 V | 105 A → 168 in/min | Short-circuit |
| 10 ga (0.135 in) | .035 | 250 / 22 V / 175 A | ≈155 A at 265 in/min, 20.5 V | 135 A → 216 in/min | Short-circuit |
| 3/16 in | .045 | 150 / 19–21 V / 165 A | n/a | 188 A → 188 in/min | Short-circuit at its upper limit (Lincoln 2014: 0.20 in) |
| 1/4 in | .045 | Spray, 90/10: 350 / 27 V / 285 A (Table 9, 3/16 in leg) | Hobart .045 spray: 260 A at 310 in/min, 27.0 V | 250 A → 250 in/min (top of .045 range) | Spray or pulse (flat/horizontal); otherwise FCAW-G or pulse |
| 3/8 in | .045 | Spray: 475 / 30 V / 335 A (5/16 in leg) | 325 A at 425 in/min, 27.0 V | beyond single-pass rule | Spray, multi-pass |
| 1/2 in | .052 | Spray: 485 / 32 V / 430 A (3/8 in leg) | .052: 390 A at 420 in/min, 29.0 V | beyond rule | Spray, multi-pass |
| 3/4 in | — | not found in the tables opened | not found | — | Multi-pass spray or FCAW-G; build to the WPS |

Common to all three makers: short-circuit gas is 75/25 or CO2 at 20–35 cfh (Hobart 20–35, Lincoln 2014 25–30, Lincoln 1998 25–35). Spray gas is 90/10 at 35–50 cfh.\[4\]\[6\] Short-circuit stickout is 3/8–1/2 inch (Lincoln 2014).\[1\]\[6\] Spray stickout is 3/4–1 inch (Lincoln) or 5/8–3/4 inch contact-tip-to-work (Hobart).\[4\]\[6\]\[7\] Travel speeds in Lincoln Table 6 run 10–20 in/min for the sheet rows.\[4\]

**Transfer modes and where each is allowed.**
- **Short-circuit (GMAW-S):** sheet from 0.024 to 0.20 inch, plus open roots on plate. It works in all positions and "Handles poor fit-up" (Lincoln).\[1\] It is not prequalified under AWS D1.1: The Fabricator (Cameron, updated Feb 8 2024) states "GMAW-S is not a prequalified process per AWS D1.1", so code work needs a WPS qualified by test; AWS D1.3 allows prequalified GMAW-S on sheet "3/16-in. thick or less".
- **Globular:** cheap CO2 and fast travel, but it is "Prone to cold lap or cold shut incomplete fusion defects" (Lincoln 2014).\[1\] Avoid it for structural fillets.
- **Axial spray:** CO2 ≤18% in argon, current above the transition (.035 on 90/10 is 175–185 A). Flat and horizontal only. Lincoln adds that it gives its best results on joints free of mill scale.\[1\]
- **Pulsed spray (GMAW-P):** CO2 ≤18%. Lincoln calls it "More resistant to lack of fusion defects than other modes." It allows out-of-position welding, but needs a pulse-capable power source.\[1\]
- **Flux-cored:** maker tables were not opened this run, so FCAW settings are not found. Miller: self-shielded wires run DCEN with a drag technique.\[21\]

**Joint fit-up.** Lincoln's short-circuit table assumes a root opening of 0 to 1/16 inch.\[4\] For square butt welds, Lincoln recommends a backing strip and suggests a short-circuit first pass where fit-up is poor (search extract).\[1\]\[28\] Groove geometry for 3/8–3/4 inch plate belongs to the prequalified joint details in AWS D1.1. Those were not opened this run (not found).

**A five-minute test piece.** This is our suggested shop practice, not a sourced standard; we found no primary source for a timed procedure.
1. Weld a single-pass fillet, about 6 inches long, in a T-joint of the production thickness, position and setting.
2. Saw a cross-section 1 inch from each end, grind and sand it, and etch it with a commercial weld etchant. Root fusion and toe wetting should be visible on both legs.
3. Hammer or press the remaining length so the stem folds over onto the weld root, and break it. A sound weld tears through the throat or the plate. A cold-lapped weld peels cleanly off one leg and shows shiny unfused faces.

AWS's fillet-weld break and macroetch tests are the formal versions. We did not open their text this run, so see section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| MIG starting tables and transfer-mode limits | The same on both (shop data, no software) | The same on both | The same on both | The same on both; for code work the company's WPS governs, not this table |
| Opening maker PDFs (Lincoln, Hobart, SSAB) | Any browser or PDF reader | Any browser or PDF reader | Free | Free to read; downloads may be blocked by IT policy (not found which shops block) |

### 4.2 Q2 — Stainless, galvanized, mixed joints and aluminum on the same machine

**Stainless.**
- *Gas.* Lincoln's guide recommends a helium tri-mix for short-circuit on stainless: 90% helium, 7.5% argon, 2.5% CO2, at 30 cfh with 1/2 inch stickout (C4.200 9/98, Table 17; search extract). For spray, use argon with 1–2% oxygen or CO2.\[4\]
- *Transition currents.* Lincoln's 2014 table gives 140–150 A for .035 stainless on 98% argon/2% O2. Its 98/2 CO2 rows show .035 at 200–210 A and .045 at 145–155 A.\[1\] That order is inverted, so it is probably a transcription error in the table (contested). Use the O2 rows.
- *Heat.* Lincoln's guide covers sensitization and hot cracking.\[1\] Keeping heat input low is the general rule; specific interpass limits were not opened this run (not found).
- *Fume.* Welding stainless produces hexavalent chromium. OSHA 29 CFR 1910.1026(c) bars exposure "in excess of 5 micrograms per cubic meter of air" as an 8-hour TWA, and 1910.1026(b) sets the action level at 2.5 µg/m³ (osha.gov text via search extract; direct fetch refused, section 9). Plan for local exhaust and air sampling before the first stainless job.

**Galvanized.** The American Galvanizers Association says to remove the zinc "at least 1-4 inches from either side of the intended weld" and on both faces, and to restore the coating after welding. Zinc oxide fume causes metal fume fever (search extract).\[8\] A secondary page reports AGA advice that welding through the zinc lowers penetration, raises spatter and needs a wider butt-joint gap.\[29\] Treat galvanized work as a fume-control job first and a settings job second.

**Mixed joints (carbon steel to stainless).** Lincoln advises "low heat input short-circuiting transfer" to limit arc deflection when welding magnetic to non-magnetic steels (search extract).\[1\] Filler choice for carbon-to-stainless joints is not found in a page opened this run. See section 9; do not take the filler from this report.

**Feeding aluminum.** Miller: push-only feeding "can be done on a limited basis" with U-groove rolls, adequate roll pressure and a straight cable.\[9\] A spool gun puts a 1-lb spool on the gun. A push-pull gun adds a pulling motor and allows larger spools.\[10\] The Fabricator adds: use "the lowest drive-roll pressure that still provides consistent wire feeding" (search extracts).\[30\] Lincoln's guide (search extract) warns against short-circuit on aluminum for fusion reasons.\[31\] Use spray or pulse on aluminum with 100% argon.\[24\]

**Common faults: cause, check and fix, in the order to try them.** Cheapest and most likely first; mainly Miller (opened) and Bernard (search extract).

| Fault | Most likely causes | Check, in order | Fix |
|---|---|---|---|
| Porosity | Lost gas shield; dirty metal; long stickout; wet gas\[21\] | 1. Cylinder open and flow at 20–35 cfh (short-circuit) or 35–50 (spray). 2. Drafts and fans. 3. Spatter in the nozzle and tip recess. 4. Hose and gun leaks. 5. Mill scale, oil or zinc on the joint. 6. Stickout. | Restore flow; screen drafts; clean the nozzle; clean to bright metal; stickout ≤1/2 inch (Miller)\[21\] |
| Undercut | Voltage too high or travel too fast; bad gun angle | 1. Voltage against the chart. 2. Travel speed. 3. Work angle and arc position at the toes. | Lower voltage 1 V at a time; slow down; aim the arc at the toe. Undercut is not covered on the Miller page opened; this comes from general practice (not found as a primary source) |
| Cold lap / lack of fusion | Settings too cold; arc behind the puddle; wrong transfer mode for the thickness | 1. Is the plate above about 0.20 inch in short-circuit? 2. Gun angle 0–15°. 3. Arc on the leading edge. 4. Voltage and WFS. 5. Mill scale. | Change mode (spray, pulse or FCAW-G) above 3/16 inch; keep the arc at the leading edge; raise voltage or WFS (Miller).\[32\] Miller also lists "incorrect travel speeds" for cold lap\[21\] |
| Spatter | Voltage or travel too high; long stickout; dirty wire or metal; wrong or worn tip; wrong polarity on flux-core\[21\] | 1. Polarity (DCEN for self-shielded). 2. Stickout. 3. Tip size, wear and recess. 4. Voltage. | Shorten stickout; replace the tip; lower settings for solid wire; raise voltage for flux- or metal-cored wire if it spatters at low volts (Miller)\[21\] |
| Burnback (wire fused to the tip) | WFS too low; gun too close to the work; worn tip; feed drag\[33\]\[34\] | 1. Contact tip wear and bore. 2. Feed path: roll tension, liner, spool brake. 3. WFS. 4. Distance to the work. | Replace the tip; fix the feed drag; raise WFS; lengthen the nozzle-to-work distance to about 1/2 inch (Bernard)\[33\] |

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Stainless, galvanized and aluminum guidance | The same on both | The same on both | The same on both | Same physics; at a company the employer carries the OSHA duties (Cr(VI) monitoring, exhaust). On your own premises, find out which OSHA rules apply to you (not covered) |

### 4.3 Q3 — Laser and waterjet for a buyer or new owner

**What each cuts well.** OMAX's comparison table is vendor data; its laser row is out of date.
- Waterjet: accuracy averages ±0.003 inch and reaches ±0.001 inch. It cuts up to 24 inches thick, "virtually all materials", with no heat-affected zone and no distortion.\[11\]
- Laser: ±0.001 inch, very fast in thin non-reflective metal, excellent edge.\[11\]
- Plasma: ±0.030–0.060 inch.\[11\]
- OMAX's laser row ("generally less than 0.25 inch", "only non-reflective metals") does not match current fiber lasers. Trumpf's own TruLaser 5030/5040/5060 page lists "Maximum sheet thickness, stainless steel 25 mm" with the 6 kW TruFiber 6001 (35 mm with the thick-sheet package) and 40 mm with the 9 kW TruFiber 9001 (vendor). OMAX's row is therefore contested by the laser maker's own data.

**Assist gas (laser).** Nitrogen gives oxide-free edges on stainless and aluminum, and on carbon steel that will be painted or welded without cleanup. Oxygen cuts thicker carbon steel because the reaction adds heat, but it leaves an oxide edge.\[35\]\[36\] Air is the low-cost choice on thin sheet.\[37\] All of this is secondary; no maker page was opened this run, so a cut-chart or pressure table is not found. One secondary page reports a Trumpf claim of up to 70% less nitrogen with its newer fusion-cutting technology (vendor, via secondary).\[38\] Nitrogen supply is a real running cost on thick stainless; get a quote for bulk liquid supply before you buy.

**Small holes and edges.** SendCutSend (a service bureau, vendor) sizes laser holes at about 50% of material thickness. It gives 0.070 inch as its smallest waterjet hole, because its waterjet stream is 0.070 inch wide (search extracts).\[27\]\[39\] Holes smaller than the thickness on plate should be drilled or punched, or cut on a waterjet if they are at least the stream width.

**Running cost, with dates.** All waterjet figures are vendor, read 28 Dec 2026, undated by OMAX.
- Hourly: about USD 25–35 per hour excluding labor; separately, "$25 - $30 per hour" for consumables and maintenance parts.\[14\]
- Abrasive: "approximately 1 lb of garnet per minute". Alluvial garnet costs $0.25–0.30/lb and hard-rock $0.40–0.50/lb,\[13\] so garnet alone is about USD 15–30 per hour at 1 lb/min (our arithmetic).
- Pressure: OMAX says operating above 60,000 psi raises maintenance.\[14\]
- Laser running cost per hour: not found in a primary source.
- Outside waterjet shop rates (secondary, unverified): USD 75–175 per hour.\[40\]

**When to send work out.** Recommendation, based on the data above.
- Send it out when the job is occasional, heat-sensitive (hardened plate, tool steel, titanium), thicker than your laser handles cleanly, or non-metallic. That is waterjet work.\[41\]
- Send it out when you need a ±0.005 inch profile that plasma cannot hold, in a quantity that does not pay for a machine.
- Bring cutting in-house when thin-sheet profile work is steady enough that a fiber laser runs most of a shift. The laser's speed on thin sheet is the case for buying one.
- Keep AR400/AR500 off oxy-fuel where hardness at the edge matters. That is an inference from SSAB's advice to mill flame-cut edges at least 2 mm deep, to get under the hard layer.\[2\]

**What a drawing or DXF for an outside cutter must say.** Partly sourced; the rest is our checklist.
1. Units in inches or millimetres. SendCutSend: files "must be in either inches or millimeters" (search extract).\[42\]
2. Drawn 1:1, as a flat pattern for bent parts, with closed contours and no duplicate or overlapping lines. The file should be a "simple map" of the cut path, without title blocks or dimensions in the cut layer (SendCutSend, search extract).\[39\]
3. A separate PDF or drawing giving material grade and thickness, quantity, critical dimensions with tolerances, and which holes are to be drilled or reamed afterward.
4. Edge requirements: oxide-free (nitrogen) or not, and whether a heat-affected zone is allowed. Grain or brushed-finish direction where it matters.
5. Hole sizes at or above the cutter's stated minimum for that thickness. Taps and countersinks called out as secondary operations.
6. Your revision letter in the file name and on the drawing.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Producing and checking a DXF | LibreCAD, QCAD or a commercial CAD package | LibreCAD and QCAD run natively (versions not checked this run) | Free open-source viewers work | Installing CAD may need IT approval; sending drawings outside may break company data rules, so check before uploading to an online quoting site |
| Online quoting portals | Browser | Browser | Fine | Uploading customer drawings to a third-party site can breach NDAs; not found whether the portals' terms allow confidential work |

### 4.4 Q4 — Drilling, tapping, sawing, milling and turning

**The arithmetic, in both unit systems.**
- Metric: n (rpm) = Vc (m/min) × 1000 / (π × D in mm). This is SSAB's printed formula ("n = Vc x 1000/(π x Dc)"), and Sandvik Coromant gives the same.\[2\]\[16\]\[18\]
- Inch: n (rpm) = SFM × 12 / (π × D in inches), about 3.82 × SFM / D (Sandvik inch formula, search extract).\[17\]\[18\]\[43\]
- Milling table feed: Vf = n × fz (chip load per tooth) × z (effective teeth).\[2\]\[18\]
- Drilling or turning feed: Vf = n × fn (feed per rev).\[16\]\[18\]
- Conversions: 1 m/min = 3.281 SFM; 1 SFM = 0.3048 m/min.

**AR400 and AR500 (SSAB Hardox data, opened).** Hardox 400 runs 370–430 HBW and Hardox 500 450–540 HBW.\[2\] Generic AR400 and AR500 are not the same product; check the mill certificate hardness.

| Operation (Hardox) | 400 | 500 | Conditions |
|---|---|---|---|
| HSS / HSS-Co drill | 7–9 m/min (23–30 SFM); fn 0.11 mm/rev at Ø10\[2\] | 3–5 m/min (10–16 SFM); fn 0.08 at Ø10\[2\] | Unstable machines only; ≤500 HB; 8% Co, small helix, robust core\[2\] |
| Solid carbide drill | 50–70 m/min (164–230 SFM); fn 0.06–0.12 at Ø5–10\[2\]\[15\] | 35–50 m/min (115–164 SFM); fn 0.05–0.10 at Ø5–10\[2\] | Stable machine, internal coolant. With external coolant, cut speed and feed by 20%. At 7×D depth, cut feed by 20%\[2\] |
| Indexable insert drill | 60–120 m/min; fn 0.04–0.10 at Ø12–20\[2\] | 40–70 m/min; fn 0.04–0.08 at Ø12–20\[2\] | Stable machine, internal coolant, 2×D tools\[2\] |
| Chamdrill or SumoCham on an unstable machine | 12–22 m/min\[2\] | 8–14 m/min\[2\] | SSAB: almost 3× faster than HSS in its radial-drill tests\[2\] |
| Tapping | 4–8 m/min\[2\] | 1–3 m/min\[2\] | 4-flute coated taps; tap drill may be 3% oversize\[2\] |
| Thread milling | 60–80 m/min, fz 0.02–0.05\[2\] | 40–60 m/min\[2\] | CNC; two passes; climb milling\[2\] |

SSAB's working rules:
- Use coolant mixed at 8–12%.\[2\]
- Stop feeding for about a second just before breakthrough.\[2\]
- Support the plate with metal underneath and clamp it securely.\[2\]
- Mill with inserts dry, climb mill, and roll into the cut.\[2\]
- Take at least 2 mm off flame-cut edges.\[2\]
- Tap only up to 500 HB. Above that, thread mill.\[2\]

**A36, A572, 4140, 304/316 and 6061.** No tool-maker table for these grades was opened this run; Kennametal, Sandvik, Iscar and Guhring pages are under "Not found". Secondary aggregator charts disagree by a factor of three for the same grade. Example: 4140 with carbide is listed at 75 SFM (for 300–400 HB) on one site and 250–500 SFM (annealed) on another.\[44\]\[45\] The difference is the heat-treat condition. Starting ranges for a test cut (secondary, spread shown):

| Material | HSS SFM | Carbide SFM | Note |
|---|---|---|---|
| A36 / mild steel | 80–110\[46\]\[47\] | 300–550\[46\]\[47\] | A572 Gr 50 is similar or slightly lower; no source found specific to A572 |
| 4140 annealed / pre-hard | 50–80\[47\] | 250–400 annealed; much lower above 300 HB\[47\]\[48\] | Check the hardness first |
| 304 / 316 | 30–70\[47\] | 150–350\[47\] | Work-hardens: keep feed up, never dwell; 316 runs slower than 304\[49\] |
| 6061-T6 | 250–600 | 600–1500+\[50\] | Built-up edge is the failure, not heat |

Coolant: flood soluble oil for steel and stainless drilling (SSAB 8–12% for AR plate). SSAB recommends dry milling with inserts on AR plate.\[2\] 6061 coolant practice is not found in a primary source.

**Tool-life signs and what to change.** Derived from Taylor and SSAB; specific wear-pattern pictures from tool makers were not opened.
- Even flank wear, blue or purple chips, edge heat: speed is too high. Slow down 10–20%.
- Chipped or broken corners: feed too high, poor rigidity, or interrupted cut. Lower feed, shorten stickout, clamp harder.
- Squeal, glazed hole, hardened skin in 304/316 or AR plate: rubbing. Raise feed; never let the drill dwell.
- Built-up edge in 6061: raise speed, use a sharp polished tool, lubricate.
- Drill tip snaps at exit: stop feeding before breakthrough (SSAB).\[2\]

**Holding thin and warped plate.** SSAB, for plate below 8 mm:
- Support the plate well underneath to stop it deflecting.\[2\]
- Prefer an indexable drill, which starts cutting at the periphery.\[2\]
- With drills over Ø10 mm, support the exit side, or the hole comes out oval and undersized.\[2\]
- Reduce feed and raise cutting speed.\[2\]
- For warped plate, shim the high corners so the clamps do not spring the plate flat. A sprung plate drills accurately and moves after it is released (our recommendation).

**Sawing and turning.** Band-saw and turning tables for these grades were not opened this run (not found). SSAB's brochure has a turning section that our fetch cut off.

**Calculator (Python 3, standard library only).** Save it as `speeds.py`. The asserts encode the worked examples, which were checked by hand. The receiving session should run it once to confirm, because it was not executed in this run.

```python
#!/usr/bin/env python3
"""speeds.py - surface speed to rpm and feed, inch and metric. Stdlib only."""
import math

def rpm_from_sfm(sfm, dia_in):
    """rpm = SFM x 12 / (pi x D[in])"""
    return sfm * 12.0 / (math.pi * dia_in)

def rpm_from_m_min(vc, dia_mm):
    """rpm = Vc[m/min] x 1000 / (pi x D[mm])  (SSAB / Sandvik form)"""
    return vc * 1000.0 / (math.pi * dia_mm)

def sfm_from_m_min(vc):
    return vc / 0.3048

def feed_mill(rpm, chip_per_tooth, teeth):
    """table feed = rpm x fz x z (in/min or mm/min, matching fz units)"""
    return rpm * chip_per_tooth * teeth

def feed_drill(rpm, feed_per_rev):
    """penetration rate = rpm x fn"""
    return rpm * feed_per_rev

if __name__ == "__main__":
    # 1. Hardox 400, 10 mm HSS-Co drill, SSAB 8 m/min, fn 0.11 mm/rev
    n = rpm_from_m_min(8, 10)
    assert round(n, 1) == 254.6
    assert round(feed_drill(n, 0.11), 1) == 28.0
    # 2. Hardox 400, 10 mm solid carbide, SSAB 60 m/min, fn 0.09
    n = rpm_from_m_min(60, 10)
    assert round(n, 1) == 1909.9
    assert round(feed_drill(n, 0.09), 1) == 171.9
    # 3. Hardox 500, 10 mm HSS-Co, 4 m/min
    assert round(rpm_from_m_min(4, 10), 1) == 127.3
    # 4. 1/2 in 4-flute carbide end mill, 300 SFM, 0.002 in/tooth
    n = rpm_from_sfm(300, 0.5)
    assert round(n, 1) == 2291.8
    assert round(feed_mill(n, 0.002, 4), 1) == 18.3
    # 5. SSAB carbide range in SFM
    assert round(sfm_from_m_min(50), 1) == 164.0
    assert round(sfm_from_m_min(70), 1) == 229.7
    # 6. 1/2 in carbide drill in AR400 at 180 SFM
    assert round(rpm_from_sfm(180, 0.5), 1) == 1375.1
    print("all worked examples pass")
```

Hand check of example 2: 60 × 1000 = 60,000; π × 10 = 31.416; 60,000 / 31.416 = 1909.9 rpm. Then 1909.9 × 0.09 = 171.9 mm/min.

**Spreadsheet formulas.** These work in Excel, LibreOffice Calc and Google Sheets. Put SFM or Vc in A2, diameter in B2, chip load or feed per rev in C2, and teeth in D2.
- rpm, inch: `=A2*12/(PI()*B2)`
- rpm, metric: `=A2*1000/(PI()*B2)`
- milling feed: `=(A2*12/(PI()*B2))*C2*D2`
- drill feed: `=(A2*12/(PI()*B2))*C2`
- SFM from m/min: `=A2/0.3048`

The formulas pass no arguments to a function, so they paste unchanged into locales that use a semicolon separator. In locales with a decimal comma, the typed values change; the formulas do not.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Run `speeds.py` | `py speeds.py` (Python launcher) or `python speeds.py` | `python3 speeds.py`. Python 3 is usually present on Fedora, Ubuntu, Debian and Arch, and on immutable Bazzite in the base image (not verified this run) | You are the administrator; install Python if it is missing | Installing Python may be blocked; Windows Store, winget or python.org installs may need IT approval. The spreadsheet formulas need only an existing Excel licence |
| Spreadsheet formulas | Excel, LibreOffice Calc, Google Sheets | LibreOffice Calc, Google Sheets (no native Excel) | All free except Excel | Use the company-licensed Excel or approved suite; Google Sheets may be barred for company data |
| Data leaving the PC | Script and formulas are local | Local | — | Nothing is sent anywhere; Google Sheets stores data in Google's cloud |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Python 3 | Run `speeds.py` | Not checked this run | Not checked | `py speeds.py`; install from python.org or the Microsoft Store (winget package ID not verified) | `python3 speeds.py`; `sudo dnf install python3` (Fedora), `sudo apt install python3` (Ubuntu/Debian), `sudo pacman -S python` (Arch); on Bazzite, use the base image or a toolbox container (not verified) | PSF License; free for work use (not re-verified this run) | Not opened this run |
| LibreOffice Calc | Spreadsheet calculator | Not checked | Not checked | Installer from libreoffice.org | Distro package or Flatpak | MPL-2.0; free for work use (not re-verified) | Not opened this run |
| Microsoft Excel | Spreadsheet calculator | Not checked | Not checked | Microsoft 365 | Not native; web version in a browser | Commercial; a work licence is required | Not opened this run |
| Google Sheets | Spreadsheet calculator | Web service | — | Browser | Browser | Free personal accounts; work use under Google Workspace terms (not verified) | Not opened this run |
| LibreCAD / QCAD | Check DXF files before sending them out | Not checked | Not checked | Installer | Distro package | LibreCAD GPLv2; QCAD community edition GPLv3 (not re-verified) | Not opened this run |
| OMAX IntelliMAX | Waterjet programming, time and cost estimates | Not checked | — | Ships with OMAX machines | Not found | Proprietary, with the machine | omax.com (navigation only) |

Every version cell is "not checked" because no version page was opened this run. The receiving session must fill these in before publishing.

## 6. Changing in the next 12 months

- **AWS D1.1:** secondary sources cite D1.1:2025 as the current edition and its Clause 5.5.1 exclusion of GMAW-S.\[51\]\[52\] AWS's free scope page was not opened. Next-edition timing: not found.
- **Lincoln C4.200:** the newest edition found is 08/14. Lincoln has published no newer guide that we found. The 1998 and 2014 editions disagree on the short-circuit thickness limit (1/8 inch against 0.20 inch);\[1\]\[4\] use 2014.
- **SSAB Hardox machining brochure:** file version 2024 (stamp 2024-09-12). Later versions: not found.
- **OSHA Cr(VI) standard 1910.1026:** no announced change found. (Directive (EU) 2017/2398 set a transitional Cr(VI) limit of 0.025 mg/m³ for welding fume "until 17 January 2025", after which the general 0.005 mg/m³ limit applies. That does not apply to US shops.)
- **Software end-of-support dates** (Python, LibreOffice, Excel): not checked this run, so we cannot flag anything reaching end of support within 12 months. The receiving session must check.

## 7. Common mistakes (including those AI assistants make)

What holds for every AI assistant: chat assistants and coding agents generate MIG and machining numbers from blended web text. Unless they are told the wire size, gas, machine, tool grade and material hardness, they average across sources that assume different conditions. No vendor-specific test of these errors was found for Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor or local models, so differences between them are not found. Any of them will repeat the errors below if the prompt leaves out the conditions. Tools with web search can quote a maker chart, but only if asked to open it and cite it.

1. **WFS without the wire size.** "Set 250 in/min" means about 125 A on .030 wire, 156 A on .035 and 250 A on .045, from Miller's 2, 1.6 and 1 in/amp.\[3\] Always state the wire with the WFS.
2. **Too much or too little gas.** Makers give 20–35 cfh for short-circuit and 35–50 cfh for spray (Lincoln, Hobart).\[1\]\[6\] Porosity is usually a shield problem (drafts, spatter-clogged nozzle, leaks), not a reason to turn the flow up to 50+ cfh.\[53\]\[54\]
3. **Short-circuit on plate.** Advice to run "short arc on 3/8 plate, just go slower" ignores Lincoln's 0.20 inch limit\[1\] and D1.1's exclusion of GMAW-S from prequalification. Cold lap looks good on the surface. Section the test piece.
4. **Applying CO2 voltages to 75/25.** Lincoln's 1998 tables are for CO2 and say to subtract 2 V for argon mixes.\[4\]
5. **Cutting speed for AR plate.** Quoting 10–15 SFM for carbide applies an HSS number to carbide. SSAB gives 7–9 m/min HSS and 50–70 m/min carbide on Hardox 400.\[2\] The opposite error, running carbide at mild-steel speeds on AR500, burns the corners.
6. **Chip load confusion.** Feed per tooth (fz, milling) and feed per rev (fn, drilling and turning) get swapped. A four-flute cutter fed at a drill's per-rev feed is overloaded four times over. Sandvik also corrects fz for entering angle (fz = hex / sin κr) and corrects speed for chip thickness.\[55\] An uncorrected "chip load" from one source is not comparable with another's.
7. **Speeds copied between tool makers.** One maker's Vc is tied to its grade, coating, geometry and reference tool life. Sandvik's example derates a 283 m/min table value by 0.925 for the actual chip thickness.\[56\] Moving a number to another maker's insert, or from annealed to pre-hard 4140, moves you off the curve.
8. **Mixing units.** Putting m/min into the SFM formula gives a spindle speed 3.28 times too low; putting SFM into the metric formula gives one 3.28 times too high. Label every cell.
9. **Treating an AR grade name as a hardness.** Generic AR500 is often quoted as 460–544 HB,\[15\]\[26\] Hardox 500 as 450–540. Above 500 HB, SSAB's HSS limit applies.\[2\]

## 8. Sources and licenses

US copyright; none of the maker sources carries an open licence. Under Apache-2.0 the repository can carry short attributed quotations (fair use) and paraphrased facts and numbers. Facts and numbers are not copyrightable, but whole charts and layouts are. Code adaptation is not applicable unless noted.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Lincoln Electric C4.200 GMAW Welding Guide (08/14; 9/98) | © Lincoln Electric, all rights reserved | Short quotes only | Yes, facts and numbers | No code | "Lincoln Electric, GMAW Welding Guide C4.200 (issue 08/14)" |
| Hobart Brothers QCL-6 data sheet; transfer-modes article | © Hobart Brothers (ITW) | Short quotes | Yes | No code | "Hobart Brothers, QCL-6 data sheet, rev. 2018-03-01" |
| Miller Electric knowledge-hub articles | © Miller Electric Mfg. LLC | Short quotes | Yes | No code | "Miller Electric, [title], [date]" |
| SSAB "Machining recommendations for Hardox" | © SSAB AB; supplied "as is" with a disclaimer\[2\] | Short quotes | Yes, numbers with attribution | Formulas are standard; free to use | "SSAB, Machining recommendations for Hardox® (2024)" |
| OMAX web pages | © Hypertherm Associates / OMAX | Short quotes; label as vendor | Yes, labelled vendor | No code | "OMAX (vendor), [page], read 2026-12-28" |
| SendCutSend guidelines | © SendCutSend | Short quotes | Yes, labelled vendor | No code | "SendCutSend (vendor), [page]" |
| Sandvik Coromant formula pages | © Sandvik Coromant | Short quotes | Yes; the formulas themselves are standard | Yes, formulas | "Sandvik Coromant, Milling/Drilling formulas" |
| Open Washington "Introduction to Welding" (WA SBCTC) | Open textbook; licence not confirmed this run (terms page not opened) | Yes if CC BY, with attribution | Yes | n/a | Author, title, publisher, licence, once confirmed |
| The Fabricator; American Galvanizers Association; AWS forum; clause5.io; pblasers.com; Lund University thesis | © respective owners | Short quotes, labelled secondary | Yes | No | Name and URL |
| `speeds.py` and the spreadsheet formulas in this report | Written for this repository; Apache-2.0 | — | — | Yes | Repository notice |

## 9. Not found, contested, not covered

**Header discrepancy.** The brief names the repository Samscreen/claude-code-skills. The required first line says rmccann-hub/claude-code-skills. We kept the first line exactly as instructed; the owner should confirm which name is right.

**Pages that refused us, or gave no body text, and what we wanted from them:**
- osha.gov 1910.252 and 1910.1026: rejected by the fetch tool. We wanted the zinc and Cr(VI) rule text, so the Cr(VI) figures here come from the osha.gov 1910.1026 text in a search extract.
- Hobart transfer-modes article; Open Washington chapter 10.4: navigation only, no body text. We wanted the "1/8 inch or less" and "at least 80% argon" sentences, which are search extracts here.
- Sandvik Coromant drilling-formulas page: empty shell. We wanted the inch formula verbatim.
- OMAX "before buying" page: navigation only. We wanted the operating-cost sentence (search extract).
- SendCutSend small-geometry page: navigation only. We wanted the hole-size sentences (search extract).
- Miller owner's manual o1326w (client error) and Miller MIG handbook (robots.txt): wanted door-chart values. Found by the subagent.
- Lincoln C4.200 08/14 pages 67–77: our fetch cut off before them. We wanted the 2014 table values.

**Not found:**
- Manufacturer 22 ga row: Lincoln starts at 24 and 20 ga.
- FCAW-G and FCAW-S setting tables.
- 3/4 inch MIG procedure from a maker.
- AWS D1.1 prequalified joint details and free scope page.
- A timed test-piece procedure in a primary source.
- Filler for carbon-to-stainless joints, from a page opened this run.
- Laser cut charts and assist-gas pressures from Trumpf, Bystronic or Amada.
- Laser running cost per hour.
- Waterjet cost per inch.
- Primary Kennametal, Iscar or Guhring speeds for A36, A572, 4140, 304, 316 and 6061.
- Band-saw speeds.
- SSAB turning tables (fetch cut off).
- Tool-wear photo guides.
- Software versions and end-of-support dates.
- Studies (rule 8): no peer-reviewed tool-life or weld-penetration study was opened this run, so no effect sizes are reported. The Lund thesis is cited only for the general speed-feed hierarchy (search extract).

**Contested:**
1. Minimum argon for spray: at least 80% (open textbook, The Fabricator) against CO2 ≤18%, i.e. at least 82% argon (Lincoln 2014).
2. Short-circuit thickness limit: 1/8 inch (Lincoln 1998, Hobart "usually") against 0.20 inch (Lincoln 2014).
3. Laser thickness: "generally less than 0.25 in" (OMAX) against 25 mm of stainless at 6 kW (Trumpf TruLaser page, vendor).
4. Lincoln 2014 Table 1, stainless 98/2 CO2 rows: transition currents appear inverted.
5. Amperage on sheet: Lincoln's tables run well above Miller's 1 A per 0.001 inch (for example, 16 ga: 120 A against 60 A).

**Not covered:** sawing settings; turning settings beyond the formula; a full stainless heat-input procedure; cost models for buying a laser or waterjet; OSHA applicability to sole proprietors.

## Sources

1. <https://static.gasandsupply.com/docs/LIN_c4200.pdf>
2. <https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf?m=20240912073253>
3. [MIG Welding: Setting the Correct Parameters](https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/mig-welding-setting-the-correct-parameters)
4. <https://referenciaict.uo.edu.cu/sites/default/files/Guia%20de%20soldadura%20MIG-MAG.pdf>
5. C4200 (copy of Lincoln's guide C4.200 on a document-sharing site, read but not linked)
6. [FEATURES: BENEFITS: • Smooth, stable arc in high to low wire](https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/QCL_6.pdf)
7. [Gas Metal Arc Welding Product and Procedure Selection](<https://harrisweldingsupplies.com/content/catalogs/lincoln-gmaw-welding-guide-(gas-metal-arc-welding).pdf>)
8. [Can You Weld Galvanized Steel?](https://galvanizeit.org/knowledgebase/article/can-you-weld-galvanized-steel)
9. [MIG Welding Aluminum Important Questions and Best Practices](https://www.millerwelds.com/en-US/resources/knowledge-hub/aluminum-welding/mig/mig-welding-aluminum-important-questions-and-best-practices)
10. [The Most Common MIG Weld Defects on Aluminum and Steel and How to Avoid Them](https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/the-most-common-mig-weld-defects-on-aluminum-and-steel-and-how-to-avoid-them)
11. [Waterjet cutting compared to other cutting methods | OMAX Waterjet](https://www.omax.com/en/learn/waterjet-cutting-compared/)
12. [Laser cutting stainless steel: power, gas, edge](https://pblasers.com/resources/laser-cutting-stainless-steel)
13. [The Gem That Makes the Cut: Garnet's Role in Abrasive Waterjet](https://www.omax.com/en/media-center/tips/gem-makes-cut/)
14. [Things to consider before buying a waterjet](https://www.omax.com/en/learn/what-to-consider-before-buying/)
15. [AR400 & AR500 Wear Plate Cutting, Forming & Machining](https://steelcrestprecision.com/materials/wear-resistant-steel)
16. [Drilling formulas and definitions](https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/drilling-formulas-definitions)
17. [Milling speeds and feeds: RPM, chip load and setup limits](https://jumboindustrial.com/guides/milling-speeds-feeds-basics/)
18. [Milling Formulas and Definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions)
19. [Tool Life Management: Predicting and Planning Insert Replacement](https://resources.utec.co/cutting-tools/tool-life-management-replacement/)
20. [LUND UNIVERSITY PO Box 117 221 00 Lund +46 46-222 00 00 Tool Life and Cutting](https://lucris.lub.lu.se/ws/portalfiles/portal/64577539/Daniel_Johansson_Tool_Life_and_Cutting_Data_Modelling_KAPPAN.pdf)
21. [Tips for Troubleshooting Common MIG Weld Defects | MillerWelds](https://www.millerwelds.com/en-us/resources/knowledge-hub/mig-welding/how-to/troubleshooting-weld-defects)
22. [Welding Transfer Modes: Tips for Achieving the Best Results](https://www.hobartbrothers.com/resources/technical-articles/welding-transfer-modes-tips-for-achieving-the-best-results/)
23. [Understanding GMAW transfer modes](https://www.thefabricator.com/thewelder/article/consumables/understanding-gmaw-transfer-modes-1)
24. [10.4 GMAW Operation and Welding Techniques](https://openwa.pressbooks.pub/welding1/chapter/wa10-4/)
25. [Product document](https://manuals.plus/m/529fa71e1bb6d1c97ee8c3f33a7d8487902ab17a0c22ac6bafba4b2ec0ffa515)
26. [Abrasion resistant steel](https://en.wikipedia.org/wiki/Abrasion_resistant_steel)
27. [Understanding Small Geometry in Laser Cutting Projects](https://sendcutsend.com/blog/understanding-small-geometry-in-laser-cutting/)
28. [Lincoln MIG Welding Guide - docshare.tips](https://docshare.tips/lincoln-mig-welding-guide_58aaf6f5b6d87f82478b540f.html)
29. [Welding Galvanized Steel: The Safety Rules That Matter](https://mobileweldinglayton.com/welding-galvanized-steel/)
30. [Aluminum MIG wire feed difficulties in welding](https://www.thefabricator.com/thewelder/article/consumables/aluminum-mig-wire-feed-difficulties-in-welding)
31. [Welding power supply for pulsed spray welding](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6204476)
32. [Reduce Weld Rework With These Tips](https://www.millerwelds.com/en-us/resources/knowledge-hub/industrial-welding/quality/reduce-weld-rework-with-these-tips)
33. [The Basics: MIG Troubleshooting - Bernard and Tregaskiss](https://www.bernardtregaskiss.com/the-basics-mig-troubleshooting/)
34. [Mig Welding Troubleshooting - ToolsGearLab](https://toolsgearlab.com/mig-welding-troubleshooting/)
35. [Fiber Laser Cutting Assist Gas Guide 2026: Nitrogen, Oxygen & Air](https://ruchengmachinery.com/blogs/fiber-laser-cutting-assist-gas-guide.html)
36. [Nitrogen vs oxygen assist gas: a material-by-material guide](https://nevatronixlaser.com/blog/nitrogen-vs-oxygen-assist-gas/)
37. [Nitrogen vs Oxygen vs Air: Laser Cutting Assist Gas Guide](https://www.stylecnc.com/user-manual/laser-cutting-assist-gas.html)
38. [Fiber Laser Assist Gas Selection on TRUMPF 2D Lasers — Maintecx Machine Tool LLC](https://www.maintecx.com/resource-center/fiber-laser-high-power-assist-gas-selection)
39. [10 Reasons Your Laser Cut File is Failing Preflight - SendCutSend](https://sendcutsend.com/blog/10-common-reasons-your-design-is-failing-sendcutsend-preflight/)
40. [Waterjet Cutting Cost Per Inch - The Axhera Network](https://axhera.com/waterjet/cost-guide)
41. [Waterjet Cutting Compared](https://www.aquajet.co.uk/waterjet/waterjet-cutting-compared/)
42. [Forget the Hardware Store - Design Custom Laser Cut Parts Instead](https://sendcutsend.com/blog/forget-the-hardware-store-design-custom-laser-cut-parts-instead/)
43. [CNC Spindle Speed Formula: RPM, Cutting Speed and SFM](https://tenco-cnc.com/blog/spindle-speed-guide-rpm-cutting-speed-and-cnc-formulas/)
44. [Cutting Speed Chart (SFM) by Material](https://carbide-tooling.com/tools/cutting-speed-chart/)
45. [SFM Calculator: Surface Feet per Minute to RPM, by Material](https://machiningcalc.us/)
46. [Feeds and Speeds Chart](https://formulafactory.tools/reference-charts/feeds-and-speeds-chart/)
47. [Cutting Speed Chart — SFM by Material and Tool Type](https://feedandspeed.com/cutting-speed-chart/)
48. [SFM Chart for Milling & Turning — Cutting Speeds by Material (HSS & Carbide)](https://sfmcalculator.com/sfm-chart/)
49. [CNC Speeds and Feeds Calculator - RPM, Feed & MRR](https://machinecalcs.com/cnc-speeds-and-feeds-calculator)
50. [Speeds and Feeds Calculator: RPM, IPM, Chipload for CNC](https://uscalculators.com/machining/speeds-and-feeds-calculator/)
51. [Prequalified WPS - D1.1:2025 Requirements and Limits](https://clause5.io/welding/prequalified-wps/)
52. [Spray Arc Welding - GMAW Transfer Modes per D1.1](https://clause5.io/welding/welding-transfer-modes/)
53. [MIG Settings for Sheet Metal: Complete Voltage, Wire Speed & Gas Guide (2026) - WeldGallery.Com](https://weldgallery.com/mig-settings-for-sheet-metal-complete-voltage-wire-speed-gas-guide-2026/)
54. [MIG Welding Problems: Diagnosis and Fixes](https://welders-supply.com/troubleshooting/mig-welding-problems/)
55. [Metalcutting Technical Guide (D) Milling](https://dcngli4g50fhp.cloudfront.net/userfiles/ad/sandvik/documents/sandvik_5747275_catalog.pdf)
56. [D 22 Milling A B C D E F G H](https://www.directools.com/documents/all/Sandvik_5747275_Catalog.pdf)
