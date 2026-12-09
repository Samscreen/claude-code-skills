# Verification: R39 plasma cutting 0.125 to 1.25 in on two Hypertherm systems, and oxyfuel cutting 1.25 to 5 in (2026-12-09)

Research for a small North American maker of replacement screen media and wear parts, called
"the fabricator" in the text. It ran 2026-12-09 in the owner's session, not from a claude.ai
prompt, and is filed here because the owner allowed the general research to be public
(`docs/decisions.md`, 2026-12-04). It builds on R33 to R38 and names where it found them wrong.
The receiving session swept it for document-sharing links, unofficial copies of standards and
company detail, and removed one link to a copy of a handbook.

| Claim | Status | Checked against (2026-12-09) |
|---|---|---|
| Everything | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Plasma and oxyfuel cutting of A36, AR and Hardox plate (R39, 2026-12-09)

This run covers cutting A36, AR235, AR400, AR450, AR500 and Hardox 400, 450 and 500 on a CNC table: plasma from 1/8 in to 1-1/4 in on a Hypertherm XPR300 and MAXPRO200, and oxyfuel from 1-1/4 in to 5 in. It gives Hypertherm's processes, speeds, kerf, pierce and edge-start limits, True Hole, quality claims, bevel and consumable life; how AR and Hardox differ from the mild steel the charts assume; edge work before bending or welding; and oxyfuel tips, fuel gases, preheat, postheat, slag and multiple torches. It extends R33 machine practice (R33-MP §1) and R34 fabrication engineering (R34-FE §3), and does not repeat their ISO 9013 tables, SSAB's slow-speed Table 7 or the non-SSAB preheat tables. **Source marking:** unmarked sources are makers' own (Hypertherm, ESAB/Victor, Harris/Lincoln, Koike, SSAB, Algoma, NLMK, Linde). [S] is secondary; "(inference)" is a conclusion drawn here; "[chart]" is read from a figure. All sources read 2026-12-09.

## 1. The two plasma systems

| Item | XPR300 | MAXPRO200 | Source |
|---|---|---|---|
| Mild-steel processes | O2 plasma / air shield at 30 (O2/O2), 50, 80, 130, 170, 220, 300 A; N2 shield on some thick processes; argon-assist pierce | O2/air or air/air at 50, 130, 200 A | [H1] [H4] |
| Console | Core, CorePlus, VWI (Vented Water Injection), OptiMix. VWI and OptiMix add N2/H2O and F5 for **stainless and aluminum only**; for mild steel they add nothing over CorePlus | automatic gas control | [H2] |
| Production pierce, mild steel | 45 mm (1-3/4 in) standard O2; 50 mm (2 in) argon-assist (not on Core) | 32 mm (1-1/4 in), also its 100 % duty-cycle "maximum production cutting capacity" | [H2] [H4] |
| Severance | 80 mm (3-1/8 in) | 75 mm (3 in), "at approximately 125 mm/min (5 ipm) with reduced cut quality" | [H2] [H3] |
| "Virtually dross-free" | not stated | 20 mm (3/4 in) | [H3] |
| ISO 9013 claim, bevel, True Hole | range 2 thin, range 3 thick; 0-52°; yes | none; 45° or 66.5°; no | §5, §6 |

## 2. XPR300 on mild steel (cut chart manual 809830 rev 9)

All O2 plasma / air shield, above water [H1]. Category 1 is the "Process Core Thickness" ("virtually dross free"); 2 is thicker than core (better edge, "some low-speed dross"); 3 thinner and faster; 4 needs an edge start except with argon assist; 5 is severance. Kerf compensation is for new consumables; pierce delays assume "moderately worn" ones [H1].

| Thickness | Category 1 process: speed, kerf comp., pierce delay | Other choices (category) |
|---|---|---|
| 10 ga (0.135 in) | 50 A: 145 ipm, 0.06 in, 0.5 s | 130 A (3) 240 ipm |
| 3/16 in | 50 A: 95 ipm, 0.07 in, 0.5 s | 130 A (3) 190 |
| 1/4 in | 80 A: 110 ipm, 0.07 in, 0.3 s; 130 A: 150 ipm, 0.09 in | 220 A (3) 240 |
| 3/8 in | 130 A: 110 ipm, 0.10 in; 170 A: 140 ipm, 0.11 in | 300 A (3) 180 |
| 1/2 in | 170 A: 115 ipm, 0.10 in, 0.5 s; 220 A: 125 ipm, 0.12 in | 300 A (3, N2 shield) 155 |
| 5/8 in | 220 A: 110 ipm, 0.13 in; 300 A: 130 ipm, 0.15 in | 170 A (1) 80 |
| 3/4 in | 300 A: 105 ipm, 0.16 in, 0.7 s | 220 A (1) 85 |
| 1 in | 300 A: 75 ipm, 0.17 in, 1.0 s | 220 A (2) 60 |
| 1-1/4 in | none | 300 A (2) 55 ipm, 0.20 in, 1.8 s, pierce height 0.50 in |
| 1-1/2 in | none | 300 A (2) 40 ipm, 3.0 s |
| 1-3/4 in | none | 300 A, N2 shield, 30 ipm, 4.5 s, pierce height 0.85 in |
| 2 in | none | 300 A argon-assist pierce (4) 21 ipm, 8.0 s, pierce height 1.30 in; or edge start |
| 2-1/4 to 3 in | none | 300 A edge start: 17, 14, 10, 7 ipm (3 in is category 5) |

Use a lead-in about as long as the plate is thick, and hold the torch above cut height until it clears the pierce puddle; argon assist is needed above 45 mm (1.75 in) [H1]. Underwater mild-steel charts exist (80-300 A) but give "decreased cutting speeds and a rougher cut-edge" [H1].

## 3. MAXPRO200 on mild steel (manual 807700 rev 8)

Speeds in ipm; arc voltages assume 100 ft (30.5 m) leads; kerf from the manual's metric kerf table, converted [H4].

| Thickness | 130 A O2/air | 200 A O2/air (pierce delay) | 200 A air/air | Kerf, 200 A O2/air |
|---|---|---|---|---|
| 0.135 in | 240 (50 A: 130) | — | — | 50 A: 1.44 mm (0.057 in) |
| 1/4 in | 150 | 235 (0.3 s) | 190 | 2.55 mm (0.100 in) |
| 1/2 in | 80 | 130 (0.3 s) | 110 | 3.04 mm (0.120 in) |
| 3/4 in | 50 | 80 (0.6 s) | 60 | 3.44 mm (0.135 in) |
| 1 in | 25, edge start | 55 (0.8 s) | 35 | 3.96 mm (0.156 in) |
| 1-1/4 in | 20, edge start | 32 (1.5 s, pierce height 0.35 in) | 25 | 4.60 mm (0.181 in) |
| 1-1/2 in | 12, edge start | 22, edge start | 20, edge start | 5.15 mm (0.203 in) |
| 2 in | — | 10, edge start | 8, edge start | 6.40 mm (0.252 in) |

130 A pierces only to 3/4 in. Pierce height is 1.5 to 2 times cut height [H4]. O2/air is faster than air/air at every thickness and better for welding (§8).

## 4. Who pierces what, 1/8 in to 5 in

| Band | XPR300 | MAXPRO200 | Oxyfuel (§9) |
|---|---|---|---|
| to 1-1/4 in | pierce | pierce (limit at 1-1/4 in, 32 ipm) | 14-16 ipm at 1-1/4 in |
| 1-1/2 to 1-3/4 in | pierce (1-3/4 in N2 shield) | edge start only | 12-18 ipm |
| 2 in | argon pierce or edge start, 21 ipm | edge start, 10 ipm | 11-16 ipm |
| 2-1/4 to 3 in | edge start, 17-7 ipm | 3 in severance only | 9-14 ipm |
| over 3-1/8 in | none | none | 6-12 ipm |

**(inference)** From the charts: plasma is about three times oxyfuel's speed at 1-1/4 in, level near 2 in, and slower from about 2-1/2 in.

## 5. True Hole and holes

- **Requirements:** XPR or HPRXD, mild steel only, hole diameter 2 to 1 times thickness (0.5:1 "depending on OEM machine design"), True Hole CAM or CNC, no water at or above the plate [H5] [H6]; water at least 25 mm (1 in) below the plate, never underwater [H1].
- **Coverage by amperage** (data sheet rev 6, 2/2026; columns matched by position [chart]): 30 A 10 ga-3/16 in; 50 A 10 ga-1/4 in; 80 A 1/4-3/8 in; 130 A 1/4-1/2 in; 170 A 3/8-3/4 in; 220 A 1/2-3/4 in; **300 A 5/8-1 in**; 1-1/4 and 1-1/2 in only at 460 A [H6].
- **(inference)** The "up to 38 mm (1-1/2")" data sheet and "up to 25 mm (1")" web page both hold: **an XPR300's True Hole limit is 1 in.**
- **MAXPRO200:** no True Hole; use R33-MP §1.3 (hole ≥ thickness, about 60 % speed under 1 in diameter, height control locked).
- **On AR and Hardox:** True Hole results on Q&T plate not found.

## 6. Cut quality and bevel

- **XPR:** "Consistent ISO range 2 results on thin mild steel" and "extended ISO range 3" [H2]; HPR held range 4 [H7]. 80 A on 1/4 in "remains in Range 2 for roughly 1300 20 second cuts"; 300 A on 3/4 in holds range 3 "for nearly its entire process life of 1368 20-second cuts"; "capable of maintaining ISO 9013 Class 1 and 2 tolerances" on "a high quality cutting machine" [H8]. High-definition angularity: 2-3° under 3/8 in, 1° at 1/2-1-1/2 in, under 1° at 2 in [H9].
- **MAXPRO200:** no range claim; its data-sheet consumable-life chart (1/2 in, 200 A air/air) is labelled ranges 4 and 5 [chart] [H3]. "A cut part whose 4 sides average less than 4° of cut angle is considered acceptable" [H4].
- **Bevel, XPR:** torch 0-52° with the tip nearest the plate; 2-3 mm (0.08-0.12 in) clearance; pierce square, then tilt; True Bevel tables in R33-MP §1.2 [H1].
- **Bevel, MAXPRO200:** **45° with standard consumables, 66.5° with the extreme-bevel kit** (528058, longer water tube 420823) at 2 mm (0.080 in) clearance, with its own 130 A and 200 A charts; 1/2 in at 60° cuts like 1 in square [H4].

## 7. Consumable life

| Factor | Maker's statement | Source |
|---|---|---|
| Life | XPR: "close to 1,400 20 second cuts on ¾" mild steel" against about 1,000 before. By gas: air "up to 600 starts", O2 "800-1500", N2 over 1,000 | [H7] [H10] |
| Ramp-down errors (arc runs off the plate, hole lead-outs, slugs dropping) | about 50 % life loss on most systems, under 10 % on XPR300; XPR protection is best at or below 140 ipm (3,560 mm/min) | [H7] [H11] |
| Starts and stops | start and stop on the plate, never fire in air; chain-cut; slow near the end; stop the arc in scrap | [H11] [H4] |
| Material | "do not cut armor plate that has a high nickel content"; magnetised plate shortens life | [H11] [H4] |
| Gas and settings | moisture, wrong pressure, settings off the chart | [H4] |
| Marking a whole nest first | "can reduce the life of consumable parts" | [H1] |
| Change point | electrode pit 1 mm (XPR under 130 A; MAXPRO200), 1.25 mm (130-220 A), 1.5 mm (220 A and over); change nozzle with it | R33-MP §1.7; [H4] |

## 8. AR and Hardox against A36

**Speed.** SSAB: "There is no difference in plasma cutting Hardox® wear steel compared to ordinary mild steel"; gases as for steels up to 355 MPa yield [A1]. Algoma calls plasma "ideal" for its heat-treated plate [A3]. **(inference)** Start on the mild-steel chart and trim by test cut; no source gives AR plasma speeds.

**Edge hardness.** Re-hardened outer 1-2 mm (0.04-0.08 in), tempered band behind; SSAB plasma HAZ 2-5 mm (0.08-0.20 in) (R34-FE §3.1), against Hypertherm's "typically less than 0.25 mm (0.010")" [H9]. A Hypertherm engineer: AR shows "slight softening, usually less than 0.010 in. from the edge" under air or O2 plasma [S] [M1].

**Oxygen plasma can need the oxyfuel preheat.** SSAB 2025: "when plasma cutting thick Hardox® plate with oxygen as plasma gas, either preheating or postheating may be required. Use the same parameters as for oxy-fuel cutting (Table 6)"; preheat is not recommended for N2 plasma or laser [A1]. Both machines cut with O2. Inside plasma range (inference from Table 6): **Hardox 500 from 25 mm (0.984 in)**, Hardox 450 from 40 mm (1.575 in), Hardox 400 from 45 mm (1.772 in), each at 100 °C (212 °F). SSAB does not define "thick".

**Small parts and strips.** SSAB's 200 mm (7.9 in) rule applies to **oxyfuel** on plate 30 mm (1.18 in) and thicker; below that smaller parts are possible; check the part's temperature against the 225 °C (437 °F) maximum for Hardox 400-500. Plasma or laser is preferred for small parts; water cooling stops "global" softening but leaves a 5-10 mm (0.2-0.4 in) soft edge [A1]. Lincoln: small parts, close nests and torches 150-500 mm (6-20 in) apart can push plate above 300 °C (572 °F) [L1], above every Hardox maximum (inference). Minimum plasma strip width that keeps hardness: not found.

**Before bending or welding a plasma edge:**

| Grade or case | Rule | Source |
|---|---|---|
| AR200, AR235 | "The hardened, heat-affected zones adjacent to the cut surfaces should be removed before any subsequent forming or welding operation" | [A4] |
| AR400F | grind burrs, cut-edge HAZ and gas-cut hole edges "on or near the bend axis" before cold forming | [A5] |
| AlgoTuf | grind or machine the hardened layer off flame-cut edges under "dynamic loading, forming, or restraint during welding" | [A3] |
| Hardox | grind the oxide or nitride layer, about 0.2 mm (0.008 in), before welding; grind edges in the bend zone | R33-FW §2.2 |
| Gas choice | "For carbon steel, oxygen plasma is the preferred choice when weld-ready edges are required"; air or N2 plasma nitriding "can cause porosity in welds", corrected with wire carrying denitriders and deoxidizers | [H12] [H10] |
| Nitride depth | 0.006-0.010 in for air plasma | [S] [M1] |

**(inference)** On the MAXPRO200, cut parts to be bent or welded with O2/air, not air/air.

## 9. Oxyfuel 1-1/4 in to 5 in: tips, pressures, speeds

Makers' data are for clean mild steel; pressures at the regulator; preheat-oxygen pressure applies to three-hose machine torches only [V1] [V2] [K1]. Tip numbers differ between makers.

| Thickness | Victor 1-101 acetylene: tip, cut O2 psig, fuel psig, ipm, kerf in | Koike 102 acetylene: tip, cut O2, fuel, ipm, kerf | Victor GPN propane/NG: tip, cut O2, fuel, ipm, kerf | Victor MTHN machine (85-95 psig O2): tip, ipm | Harris 6290 VVC machine propane/NG (100 psig O2): tip, ipm, kerf | Koike 102D7 divergent (100 psig): ipm |
|---|---|---|---|---|---|---|
| 1-1/4 in | — | — | — | 1, 16-20 | 0-1/2, 14-16, 0.08 | — |
| 1-1/2 in | 2, 40-45, 3-7, 13-17, 0.09 | 3, 45, 2.8, 14, 0.09 | 2, 35-45, 4-9, 12-16, 0.09 | 1, 12-16 | — | 18 |
| 2 in | 3, 40-45, 4-9, 12-15, 0.11 | 4, 45, 3.6, 12.5, 0.11 | 3, 40-50, 5-10, 10-14, 0.10 | 2, 11-15 | 1, 13-15, 0.09 | 16 |
| 3 in | 4, 40-50, 5-10, 9-12, 0.12 | 5, 55, 4.3, 10, 0.12 | 4, 45-50, 8-12, 8-11, 0.12 | 2, 9-11 | 1-1/2, 9-12, 0.11 | 12.5 |
| 4 in | 5, 45-55, 5-12, 8-11, 0.15 | 6, 55, 5.0, 8, 0.14 | 5, 45-55, 8-12, 7-10, 0.14 | 3, 7-10 | 2, 7-9, 0.12 | 10 |
| 5 in | 5, 50-55, 5-13, 7-9, 0.15 | 6, 55, 5.0, 7, 0.14 | 5, 45-55, 8-12, 6-9, 0.14 | 3, 6-8 | 2-1/2, 6-8, 0.13 | 9 |

Sources: [V1] [V2] [V3] [HA1] [K1]. Koike's 106 (propane) and 107 (natural gas) tips run the 102's tip numbers and speeds at 3.6-5.7 and 2.1 psig fuel [K1]. Harris: divergent machine tips give "an approximate 20% speed increase" [HA2]. ESAB: oxygen purity at least 99.5 % [E1].

**Fuel gas:**

| | Acetylene | Propane | Natural gas | Source |
|---|---|---|---|---|
| Maximum flame temperature in O2 | 3,160 °C (5,720 °F) | 2,828 °C (5,122 °F) | 2,786 °C (5,047 °F) | [G1] |
| O2 : fuel at that temperature | 1.5 | 4.3 | 1.8 | [G1] |
| Primary-flame heat | 18,890 kJ/m³ | 10,433 kJ/m³ | 1,490 kJ/m³ | [G1] |
| Pierce | fastest, "typically one third" of propane's time | slower | slowest | [G2] [E1] |
| Cutting speed | — | "about the same as for acetylene" | lower | [G2] [E1] |

ESAB: on thick plate speed "is limited by the capability of the cutting Oxygen stream, not the preheat" [E2]. TWI: gas is "1-2%" of cutting cost [G2]. Acetylene: draw no more than 1/7 of a cylinder per hour; manifold beyond that [V1]. **(inference)** For 1-1/4 in to 5 in with few pierces, propane or natural gas cut at about acetylene's speed; acetylene pays on many pierces and bevels.

## 10. Preheat, postheat and slow cooling of thick AR and Hardox

| Grade | No preheat below | Preheat | Max | Source |
|---|---|---|---|---|
| Hardox 400 | 45 mm (1.772 in) | 100 °C (212 °F) to 59.9 mm; 150 °C (302 °F) 60-80 mm (2.36-3.15 in); 175 °C (347 °F) above | 225 °C (437 °F) | [A1] |
| Hardox 450 | 40 mm (1.575 in) | 100 °C to 49.9 mm; 150 °C 50-69.9 mm; 175 °C from 70 mm (2.756 in) | 225 °C | [A1] |
| Hardox 500 | 25 mm (0.984 in) | 100 °C to 49.9 mm; 150 °C 50-59.9 mm; 175 °C from 60 mm (2.362 in) | 225 °C | [A1] |
| AlgoTuf 400F / 450F / 500 | 1.5 in / 0.63 in / none | 210 °F (100 °C); plate at least room temperature | not stated | [A3] |
| NLMK Quard 400 / 450 / 500 | 50 / 40 / 30 mm (1.97 / 1.57 / 1.18 in) | 100-125 °C (212-257 °F); Quard 500 100-150 °C | not stated | [A6] |
| SSAB Americas AR400F, Nucor Invincia, AR235 | not found on their pages | — | — | [A4] [A5] [A7] |
| A36 | no cutting preheat in any source; ESAB flags plate with "Carbon Levels above 0.25%" | — | — | [E2] |

**(inference)** Use the table of the mill named on the test report; generic "AR500" has none.

**The 60-minute rule.** SSAB 2025: time "between the start of the cutting procedure and the start of the postheating procedure should be as short as possible, and never exceed 60 minutes" [A1]. Furnace: at least 5 min per mm, not above the maximum; that is 159 min at 1-1/4 in, 254 min at 2 in and 635 min at 5 in (inference). Torch: edge not above 700 °C (1,292 °F), preferably 300-500 °C (572-932 °F), "just start to glow (very dark red)", big soft flame [A1]. **(inference)** The clock starts with cutting, so on a long thick nest postheat each part as it is freed.

**Slow cooling.** Stack warm parts under insulation [A1]; "Never accelerate the cooling" [A6]. **Slow cutting** is a weaker substitute: SSAB's 2025 Table 7 adds 45 mm (1.772 in) limits of 230, 200 and 170 mm/min (9.1, 7.9, 6.7 ipm) for Hardox 400, 450 and 500, with a smaller nozzle and lower oxygen pressure [A1]; NLMK caps speed at 50 % of normal [A6]. Against Victor's 12-15 ipm at 2 in, SSAB's 8.3 ipm for 50 mm Hardox 400 is about 40 % slower (inference).

## 11. Slag, squareness and multiple torches

| Symptom | Cause | Fix | Source |
|---|---|---|---|
| Rounded or beaded top edge | too much preheat, tip too high, too slow | lower preheat ("does not increase cutting speed"), lower tip, speed up | [HA2] [E2] |
| Hard slag on the bottom, drag lines raked back | too fast or too little cutting O2 | slow down, check pressure | [HA2] [E1] |
| Gouges or pressure marks | too much cutting O2, tip too big, too slow | lower pressure, smaller tip, speed up | [HA2] |
| Bevelled face | tip too high or torch out of square | set height, square torch | [HA2] [E1] |
| Pierce takes 20-120 s | high preheat too low; correct high/low preheat pierces 1/2-6 in "in 10 seconds or less" | raise high preheat | [E2] |

Multiple torches: about 10 m³/h (350 scfh) oxygen per 100 mm (4 in) of thickness per torch and 1 m³/h (35 scfh) fuel per torch; two-stage regulation; cutting and heating oxygen regulated separately; no single cylinders; acetylene from a multi-cylinder pack [M2]. Lincoln: one manifold feeds 1 torch to 300 mm (12 in), 2 to 150 mm, 3 to 100 mm, 4 to 80 mm (3.1 in) [L1].

## 12. Corrections to earlier runs

| Earlier claim | Correction | Source |
|---|---|---|
| R33-MP §1.9: SSAB postheat "started within 30 minutes" | The 2016 edition said 30 minutes; the 2025 edition says never more than **60 minutes from the start of cutting** | [A1] |
| R33-MP §1.9 and summary 7: plasma needs no preheat or postheat except on Hardox 600 and Extreme | 2016 wording. The 2025 edition says O2 plasma on thick Hardox may need Table 6, which reaches Hardox 500 at 25 mm (1 in) | [A1] |
| R33-MP §1.1: MAXPRO200 bevel 66.5° and 45° "disagree" | Both are right: 45° with standard consumables, 66.5° with the extreme-bevel kit | [H4] |
| R33-MP §1.2: True Hole limit 1 in or 1-1/2 in | Depends on amperage: 1-1/2 in needs 460 A, so the XPR300's limit is 1 in | [H6] |
| R33-MP §1.4: MAXPRO200 130 A O2/air kerf 0.170 in at 1-1/2 in | 0.170 in is the 1-1/4 in value; 1-1/2 in is 0.188 in (4.78 mm) | [H4] |
| R33-MP §1.1: XPR300 pierces 1-3/4 in with "air shield" | The 1-3/4 in process (1204) uses an N2 shield; the product page calls it "standard O2" | [H1] [H2] |

## Issues and resolutions

| Problem | Cause | Fix | Source |
|---|---|---|---|
| MAXPRO200 will not pierce 1-1/2 in | production pierce 1-1/4 in | edge start or move to XPR300 | [H3] [H1] |
| XPR300 will not pierce 2 in | Core console has no argon | CorePlus, VWI or OptiMix, process 1205 | [H1] |
| True Hole wanted above 1 in | XPR300's True Hole stops at 1 in | drill, or plasma holes ≥ 1:1 | [H6] |
| Parts drift oversize | kerf grows with wear | raise kerf compensation; change parts at pit limit | [H1] [H4] |
| Short consumable life | ramp-down errors, firing in air, wet gas | start and stop on plate, chain cut, dry gas | [H7] [H11] |
| Hardox 500 cracks after O2 plasma at 1 in or more | hydrogen and residual stress | Table 6 preheat or postheat | [A1] |
| Thick AR cracks 48 h or more after oxyfuel | no preheat or late postheat | mill's preheat; postheat within 60 min; cool under a blanket | [A1] [A6] |
| Small thick parts soften | heat stored in parts under 200 mm | plasma, waterjet or submerged cut; check part temperature | [A1] |
| Weld porosity on plasma edges | nitride from air or N2 plasma | O2 plasma, denitriding wire, or grind | [H10] [H12] |
| Bend cracks from cut edges | hard re-quenched band | grind the HAZ at the bend line | [A4] [A5] |
| Multi-torch acetylene starving | cylinder drawn above 1/7 per hour | manifold, or propane or natural gas | [V1] [M2] |

## Gaps

- **AR and Hardox plasma speeds, consumable life on AR, True Hole on Q&T plate:** not published. Run shop coupons and log starts per R33-MP §1.7.
- **"Thick" for O2-plasma preheat on Hardox:** undefined. Ask SSAB Tech Support.
- **Cutting preheat for SSAB Americas AR400F, Nucor Invincia, AR450, AR500 and AR235:** not found. Ask the mill on the test report.
- **MAXPRO200 ISO 9013 range:** not stated. Measure a test part against ISO 9013 or AWS C4.6M (bought standards).
- **Minimum plasma strip width that keeps hardness:** not found. Test hardness on strips.
- **Torch-maker oxyfuel charts on Q&T plate:** mild steel only; SSAB says oxyfuel performance is "unaffected by the hardness" [A1], so only the preheat and slow-speed limits change.

## Sources

- [H1] Hypertherm, *XPR Cut Charts* 809830 rev 9: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP184133 (read 2026-12-09)
- [H2] Hypertherm, XPR300: https://www.hypertherm.com/hypertherm/xpr/xpr300/ (read 2026-12-09)
- [H3] Hypertherm, MAXPRO200 data sheet 870890 rev 5: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP113684 ; page: https://www.hypertherm.com/hypertherm/longlife/maxpro200/ (read 2026-12-09)
- [H4] Hypertherm, *MAXPRO200 Instruction Manual* 807700 rev 8 (dealer-hosted copy of the maker's manual): https://lonestarcuttingsolutions.com/uploads/catalog/690e0ee0d9ada.pdf (read 2026-12-09)
- [H5] Hypertherm, True Hole: https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/ (read 2026-12-09)
- [H6] Hypertherm, *True Hole* data sheet 897200 rev 6: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP179051 (read 2026-12-09)
- [H7] Hypertherm, "Reduce plasma cutting operating costs with XPR300": https://www.hypertherm.com/resources/more-resources/articles/more-profitable-with-xpr300/ (read 2026-12-09)
- [H8] Hypertherm, "XPR300 is a viable alternative to fiber laser": https://www.hypertherm.com/resources/more-resources/articles/plasma-viable-alternative-to-laser/ (read 2026-12-09)
- [H9] Hypertherm, "Understanding plasma attributes": https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/ (read 2026-12-09)
- [H10] Hypertherm, "Gas selection guide": https://www.hypertherm.com/resources/more-resources/articles/guide-to-plasma-gas-selection/ (read 2026-12-09)
- [H11] Hypertherm, *XPR300 Instruction Manual* 809480 rev 9: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP176529 (read 2026-12-09)
- [H12] Hypertherm, "What does weld ready mean" (2026-06-10): https://www.hypertherm.com/resources/more-resources/blogs/weld-ready-meaning/ (read 2026-12-09)
- [A1] SSAB, *Cutting Hardox wear plate* 106-En V3 2025: https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf ; 2016 edition: https://www.ssab.com/-/media/files/en/general-multibrand/ssab-cutting-of-hardox-and-strenx-v2-2016.pdf (read 2026-12-09)
- [A3] Algoma, *Heat-Treated Steel Plate*: https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf (read 2026-12-09)
- [A4] SSAB Americas, AR235: https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235 ; AR200: https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/200 (read 2026-12-09)
- [A5] SSAB Americas, AR400F: https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f (read 2026-12-09)
- [A6] NLMK, *Quard and Quend: Cutting* (03/2019): https://qt.nlmk.com/app/uploads/2024/09/techrecom-cutting-2024-en.pdf (read 2026-12-09)
- [A7] Nucor, Invincia: https://nucor.com/products/invincia/ (read 2026-12-09)
- [V1] ESAB, Victor Type 101 acetylene tips: https://esab.com/us/nam_en/products-solutions/product/gas-equipment/wear-parts/type-101-acetylene-cutting-tips/ ; Victor catalogue page (distributor-hosted) [S]: https://cdn-e.soneparcanada.io/PIM_Docs/Docs/STEP_ASSETS_PDF/127009317.pdf (read 2026-12-09)
- [V2] ESAB, Victor Type GPN Series 1: https://esab.com/us/nam_en/products-solutions/product/gas-equipment/wear-parts/type-gpn-series-1-cutting-tips-propane-natural-gas/ (read 2026-12-09)
- [V3] ESAB, Victor Type MTHN: https://www.esab.com/us/nam_en/products-solutions/product/gas-equipment/wear-parts/type-mthn-high-speed-propane-natural-gas-cutting-tip/ (read 2026-12-09)
- [HA1] Harris (Lincoln Electric), *Cutting tip charts* PN 9500593 rev E: https://ch-delivery.lincolnelectric.com/api/public/content/12cdb1fe6a7c49719b7b1ed89f40c255 (read 2026-12-09)
- [HA2] Harris, *Machine cutting guide* PN 9700208: https://ch-delivery.lincolnelectric.com/api/public/content/148be29b4a2c4c2c8a1da012b6e2cd8f ; *General theory of oxy-fuel cutting*: https://ch-delivery.lincolnelectric.com/api/public/content/cd62425a5f8b45fda8bbfccfeb4f2f17 (read 2026-12-09)
- [K1] Koike Aronson, *Cutting Tips* V1-2510: https://www.koike.com/content/Literature/Cutting%20Tips_V1.pdf (read 2026-12-09)
- [E1] ESAB, "What is oxy-fuel cutting?": https://esab.com/us/nam_en/esab-university/articles/what-is-oxy-fuel-cutting/ ; https://esab.com/gb/eur_en/esab-university/blogs/how-does-the-oxy-fuel-cutting-process-work/ (read 2026-12-09)
- [E2] ESAB, "Oxy-fuel torch preheat adjustment": https://esab.com/us/nam_en/esab-university/blogs/oxy-fuel-torch-preheat-and-its-proper-adjustment/ (read 2026-12-09)
- [G1] Linde, "Fuel gases": https://www.linde-gas.com/products-and-services/gases/fuel-gases (read 2026-12-09)
- [G2] TWI, Job Knowledge 49 and 50: https://www.twi-global.com/technical-knowledge/job-knowledge/oxyfuel-cutting-process-and-fuel-gases-049 ; https://www.twi-global.com/technical-knowledge/job-knowledge/cutting-processes-application-of-oxyfuel-cutting-050 (read 2026-12-09)
- [L1] Lincoln Electric, oxycutting manifold manual 8695 4180: https://assets.lincolnelectric.com/assets/EU/OperatorManuals/Automation/4180-en-d.pdf (read 2026-12-09)
- [M1] J. Colt (Hypertherm), "Troubleshooting CNC plasma cutting, Part II", *The Fabricator*, 2015 [S]: https://www.thefabricator.com/thewelder/article/cuttingweldprep/troubleshooting-cnc-plasma-cutting-part-ii (read 2026-12-09)
- [M2] IHT Automation, AN 310 *Autogen cutting gas supply system*: https://www.iht-automation.com/fileadmin/files/pdfs/application_notes/AN_310_Gas_Supply_Autogen_Cutting.pdf (read 2026-12-09)
- Earlier runs: `research/runs/2026-12-04-R33-machine-practice.md` (R33-MP), `2026-12-04-R33-forming-and-welding.md` (R33-FW), `2026-12-04-R34-fabrication-engineering.md` (R34-FE).
