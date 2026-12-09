# Verification: R39 3-roll and 4-roll plate rolling, and bend radii for steel plate (2026-12-09)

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
# Rolling plate on 3-roll and 4-roll plate rolls, and bend radii for steel plate (R39, 2026-12-09)

This report covers rolling plate into cylinders and cones: machine types and their flat ends, sequences, derating capacity charts for yield, width and diameter, the smallest diameter each grade reaches against the top roll, springback, edge preparation, cracking and temperature, makers' guidance for AR500 and Hardox, measuring, and safety. It ends with one table of minimum inside bend radii, across and along rolling, for A36, A572-50, A514, AR235, AR400, AR450, AR500 and Hardox from 0.125 in to 1.25 in. It extends R33 (§3), R34 (§§1–2), R35 and the `plate-and-sheet-forming` module; §12 lists what was wrong in them.

**Source marking.** Unmarked sources are primary (maker's or mill's own document, AISI, OSHA, API). **[S]** is secondary, including a maker's document hosted by a dealer. **(inference)** is a conclusion drawn here; **(derived)** a number computed here. "Needs the standard" marks a paid-standard figure.

## 1. Machine types, prebending and flat ends

A flat end is the straight edge that never sits between the bending contact points [DAVI-FE].

| Type | How it prebends | Flat end the maker states | Source |
|---|---|---|---|
| 3-roll pyramid | Doesn't: bump the ends on a brake first, or cut the flats off | "Relatively long" | [WDM] |
| 3-roll initial pinch | Leading edge fed from the back, rolled 4–10 in, plate removed and re-entered from the front | 1.5–2t | [WDM] |
| 3-roll double pinch (pinch pyramid) | Either lower roll pinches; both ends in one insertion, pinch swapped near the end ("maintain control of work piece") | 1.5–2t up to 4–6× top roll diameter, 2–6t larger; Roundo "as short as one time the plate thickness" | [WDM] [ROU][S] |
| 3-roll variable geometry (translating) | Top roll vertical, both lower rolls translate; both edges "in two operations without removing the plate"; wider lower rolls add leverage | Heavy chart: flat = k·t, k 1.20 (250 MPa) to 1.95 (480 MPa), by t and D | [FAC-HAV] [DAVI-VA] [HAE-V][S] |
| 4-roll double pinch | Plate clamped throughout; each side roll prebends one end, one insertion | WDM 1.5–2t; Bertsch 1–1.5t; MG 1.8t; Carell "1.5 to 3 x… in pre-bending and greater in rolling"; Haeusler example 3.84t (12 mm at 1000 mm D) near capacity | [WDM] [BER-M][S] [MG-K] [CAR] [CAR-4R][S] [HAE-T][S] |

- **Prebend capacity is 0.73–0.87 of rolling capacity** on maker charts (short lever arm at the edge [DAVI-PB]): Faccin 4HEL-3149 36/42 mm (1.42/1.65 in) [FAC-3149][S], MG M3015C 0.307/0.354 in [MG-M3015][S], Faccin table 5/6 to 15/20 mm [FAC-CAT][S]. Bertsch claims prebend "at rated rolling capacity" [BER-B][S].
- **The flat grows near capacity**: Haeusler's k rises with thickness and falls with diameter (inference from [HAE-T] [HAE-V]). Read the flat off the machine's own chart.

## 2. Sequences

- **Initial pinch:** set the pinch to t; enter from the rear; raise the bending roll and roll 4–10 in; reverse out; re-enter from the front, raise to the forming position, roll to completion [WDM].
- **4-roll:** square against the far roll, clamp; reverse to just short of the pinch line; raise the near roll and prebend 4–10 in; drop it, raise the far roll, roll through; the trailing edge prebends as it nears the pinch; then "two to three closing passes" [WDM] [BER-M][S]. Bertsch prebends "slightly larger than the desire[d] curvature" to avoid "a tight spot and accompanying flat behind the pre-form", and for 4–10 ft diameters alternates side rolls over 5–7 passes, "never at the same time" [BER-M][S]. WDM: "use only 3 rolls at a time" [WDM].
- **Double pinch:** clamp with one lower roll, prebend with the other, roll, swap, prebend the second edge [ROU][S].
- **Blank length:** WDM uses π × (ID + 0.8t) [WDM]; the mean-diameter π × (ID + t) is 0.31 in longer at 1/2 in (derived). Settle it with a trial per grade and thickness.
- **Cone:** develop on mean diameters (geometry, inference): slant s = √(H² + ((D − d)/2)²), outer radius R₂ = s·D/(D − d), inner R₁ = R₂ − s, sweep 180°·D/R₂. Tilt the bending roll so the small end forms tighter, and on a blank wider than half the roll angle the pinch roll to grip the long end [WDM]. Put the small end against a hardened snubber at least as thick as the plate, its edge radiused to the minor arc [BER-M][S]. Prebend both edges, roll to "½–¾ of finish diameter", then close; finish in the reverse direction or the ends skew [WDM]. Allow 1–2 in trim at the minor end, where upset "is unavoidable", and keep radial lines drawn on the blank parallel to the top roll [BER-M][S]. Cone capacity: MG 50–70 % [MG-K], Carell 60 % [CAR-4R][S], Parmigiani about 75 % of prebend [CAR-VBH][S]. Tilt: Davi 100 mm per 3 m (4 in per 10 ft) [DAVI-CB]; Bertsch up to 8 in [BER-M][S].

## 3. Capacity charts and derating

**Read the chart's footnote first; the basis differs by maker.**

| Maker | Yield basis | Diameter basis | Source |
|---|---|---|---|
| Davi | ≈355 N/mm² (S355, ≈51.5 ksi) | — | [DAVI-YS] |
| MG | 260 N/mm²; US brochure 38,500 psi | 3× top roll ("other producers… 5 times") | [MG-WHO] [MG-K] [MG-M3015][S] |
| Faccin | 260 and 360 N/mm² | 5× and 1.3× | [FAC-3149][S] |
| Haeusler | 240–250 N/mm² (also 360, 480) | per D | [HAE-T][S] [HAE-V][S] |
| Akyapak | St-37, 240 N/mm² | 3× | [AKY][S] |
| Carell/Parmigiani | 36,000 and 50,000 psi "maximum Yield Points" | 5× and 1.4–1.5× | [CAR-4R][S] [CAR-VBH][S] |
| Roundo | carbon steel "through ASTM Grade A-36" | 5× | [ROU][S] |
| Bertsch | 45,000 psi; classes to 65,000 psi maximum yield | 5× and minimum | [BER-B][S] [BER-M][S] |

Bertsch requires "the chart for the type or grade of material be used and not the mill specification report", each class at its *maximum* yield [BER-M][S]. A36 averages 46.9 ksi yield to 3/4 in (R35), so a roll rated at "36 ksi" sees about 30 % more (inference).

**Yield.** Force goes 1:1 with yield and with t² [WDM] [DAVI-YS], so equivalent thickness = t_rated × √(Y_basis/Y_plate) (derived). MG's own K factors are slightly more conservative: at 50, 70, 100 and 130 ksi, K = 0.84, 0.70, 0.60, 0.50 against √(38.5/Y) = 0.88, 0.74, 0.62, 0.54 [MG-M3015][S]. Use the maker's K where published.

**Thickness a roll rated 0.500 in at full width will take (derived, √ rule):**

| Grade (yield used, ksi) | Rated at 36 ksi | at 45 ksi | at S355 (51.5) |
|---|---|---|---|
| A36 minimum (36) / typical (47) | 0.500 / 0.438 | 0.559 / 0.489 | 0.598 / 0.523 |
| A572-50 typical (58) | 0.394 | 0.440 | 0.471 |
| AR235 (70, CMC) | 0.359 | 0.401 | 0.429 |
| A514 minimum (100) | 0.300 | 0.335 | 0.359 |
| AR400F (150, SSAB) / Hardox 400 (159) | 0.245 / 0.238 | 0.274 / 0.266 | 0.293 / 0.285 |
| Hardox 450, CMC AR450F (181) | 0.223 | 0.249 | 0.267 |
| Hardox 500 (203) / CMC AR500F (220) | 0.211 / 0.202 | 0.235 / 0.226 | 0.252 / 0.242 |

Yields from [SSAB-400F] [CMC-450] [CMC-500] and R34. AR400–AR500 rolls at about 40–50 % of the chart's mild-steel thickness; Industeel puts Creusabro 4800 (370 HB) at "about double" S355's force [CRE].

**Width.** Makers disagree; don't extrapolate. Bertsch's 70 % and 30 % width columns rise ×1.19 and ×1.82, which is √(1/width fraction) [BER-B][S]; MG's half width ×1.41 [MG-M3015][S]; Faccin's half length only ×1.19 (42 → 50 mm) [FAC-3149][S]. Centre narrow plate [WDM].

**Diameter.** Faccin at 1.3× versus 5× top roll: 36 versus 42 mm (×0.86) [FAC-3149][S]. MG at 1.1× versus 3×: 0.354 versus 0.591 in (×0.60); at full capacity the minimum is 3× the top roll, at 60 % capacity 1.1× [MG-M3015][S]. Carell 4R HS 30-260: 5/16 in at 1.5× versus 3/8 in at 5× [CAR-4R][S]. Below the one-pass diameter, use "the several pass rolling procedure" [BER-M][S] [DAVI-MP].

## 4. Minimum rolled diameter against the top roll

| Material or machine | Minimum finished diameter | Source |
|---|---|---|
| 1010 mild steel / M-1020 mild steel | 1.1× / 1.2× top roll | [WDM] |
| Stainless | 1.2–1.4× | [WDM] |
| Thin galvanized or cold-rolled sheet, 20–28 ga | 1.5× | [WDM] |
| "A.R. Plate, T-1, Other Super Alloys" | "2 or more x Top Roll Diameter" | [WDM] |
| Best 4-roll geometry, at reduced load | 1.1× (Davi, MG, Bertsch); MG says others 1.3×; Davi says linear-guide machines 1.4–1.5× | [DAVI-PB] [MG-K] [BER-B][S] [KLO][S] |
| Parmigiani 4-roll, S235 | 13.5 in ID on an 11.42 in top roll (1.18×) | [CAR-VBH][S] |
| Creusabro 4800, rolling | inside Ø ≥ 30t, plate above 10 °C (50 °F) | [CRE] |

**Why AR needs 2× or more (derived).** The rolls set the *loaded* diameter, 1.1–1.5× the top roll at best. Finished ID after springback (R33's relation, E = 29,000 ksi), as a multiple of the top roll:

| Plate | Loaded at 1.1× | Loaded at 1.5× |
|---|---|---|
| 1/2 in A36 (47 ksi) | 1.17× | 1.63× |
| 1/2 in AR400F (150 ksi) | 1.35× | 1.99× |
| 1/2 in Hardox 500 (203 ksi) | 1.46× | 2.23× |
| 1/4 in AR400F | 1.69× | 2.79× |
| 1/4 in CMC AR500F (220 ksi) | 2.19× | 4.27× |

WDM's "2 or more" fits 1/2 in AR400 on a 1.5× machine; thin AR500 needs 3–4× (derived). **The mill's minimum R/t applies to the loaded radius**, the tightest strain the plate sees (inference). For 1/2 in plate on a 10 in top roll at 1.1× that is 11t, clear of every limit in §11 except Creusabro's rolling rule. But 1 in plate on a 14 in top roll at 1.1× loads to 7.7t, under AlgoTuf 450F's 8t (derived from [ALG]).

## 5. Springback and over-rolling

R_loaded/R_final = 4x³ − 3x + 1, x = R_loaded·Y/(E·t), radii to mid-thickness (R33 §3.5). It is elastic–perfectly-plastic, so it gives a first setting only.

**Loaded ID needed for a target ID, inches (derived):**

| Plate | Target 24 | Target 48 | Target 96 |
|---|---|---|---|
| 1/4 in A36 (47) | 19.4 | 32.8 | 50.3 |
| 1/4 in AR400F (150) | 13.8 | 19.8 | 25.8 |
| 1/4 in Hardox 500 (203) | 12.0 | 16.5 | 20.8 |
| 1/2 in A36 (47) | 21.4 | 38.8 | 65.5 |
| 1/2 in A514 (100) | 19.1 | 32.0 | 48.7 |
| 1/2 in AR400F (150) | 17.3 | 27.5 | 39.5 |
| 1/2 in Hardox 500 (203) | 15.8 | 24.0 | 33.0 |

No set at all occurs until the loaded diameter is under E·t/Y: about 48 in for 1/4 in AR400F, 96 in for 1/2 in (derived). AR400's 360–444 HBW band spans a wide yield range, so finished diameter swings plate to plate (inference); Bertsch: "No two plates will roll to the same diameter with the exact same roll settings" [BER-M][S].

**Over-rolling.** WDM: "better to roll a bit tight (small) than too loose", as shells open in handling [WDM]. Bertsch: first pass "slightly oversized", then close in passes; one-pass attempts come out "undersized and difficult to open" [BER-M][S]. SSAB, JFE and Dillinger: avoid rebending AR plate [SSAB-HB] [JFE] [DIL]. **For AR, approach from the open side in same-direction passes and never roll tight then open back** (inference); WDM's "tight" is mild-steel practice. Record settings per plate [BER-M][S] [DAVI-RC].

## 6. Edge preparation before rolling AR

| Producer | Instruction | Source |
|---|---|---|
| SSAB (Hardox, Strenx) | "Thermal cut and sheared edges should be deburred and rounded with a grinder"; grind scratches across the bend line | [SSAB-HB] [SSAB-STR] |
| SSAB AR400F / AR235 | Grind shear burrs and thermal-cut HAZ "on or near the bend axis", and hole corners there / remove the hardened HAZ | [SSAB-400F] [SSAB-235] |
| Bisalloy | Remove the 1–2 mm (0.04–0.08 in) flame-cut HAZ; round thick and hard plate edges; its radii are "for cold rolling or bending" | [BIS] |
| Dillinger | 400 HBW up: grind the oxy-cut edge, round it on the outer fiber | [DIL] |
| Creusabro | "Bevelling by grinding of edge angle especially on extended skin" | [CRE] |
| AISI, quoting AISC | "Flame-cut edges of hardenable steels should be machined or softened… Nicks should be ground out"; imperfections of 1/8 in or deeper matter | [AISI] |
| WDM | Hardened rolls for flame-, plasma- or laser-cut parts and for AR | [WDM] |

In rolling, the strained edges are the two that become the shell's rims; grind those full length. The leading and trailing edges become the seam and are prepared for welding. On perforated AR plate every cut hole lies on the bend (inference). For cut-outs, tab the drop back in so the section stays even [WDM].

## 7. Cracking risk and temperature

| Grade or producer | Minimum forming temperature | Heating limit | Source |
|---|---|---|---|
| SSAB AR235 | 68 °F (20 °C) | — | [SSAB-235] |
| NuHeat 400F/450F/500F | +60 °F (16 °C) | — | [NUH][S] |
| Creusabro 4800 | above 50 °F (10 °C) | hot form 450–500 °C (840–930 °F) | [CRE] |
| Bisalloy Wear | 20–100 °C (68–212 °F); colder needs larger radii | hot forming "not recommended" | [BIS] |
| AlgoTuf 400F >1 in; 450F >0.787 in; 500 | — | 480 °F (250 °C) 10 min; same; 350 °F (175 °C) 20 min | [ALG] |
| Hardox | — | 250 °C (482 °F) (R34) | R34 |

Cracking sources are the press brake's: unground cut edges, bend axis parallel to rolling, a stamp on the outer fiber, heavy blasting, cold plate, reverse bending [SSAB-HB] [DIL] [JFE]. Run the plate's rolling direction round the circumference; WDM adds that rolling across it leaves flats [WDM].

## 8. Rolling AR500 and Hardox: the makers' guidance

- **SSAB publishes no roll-bending guidance for Hardox**; its documents cover the press brake [SSAB-HB] [SSAB-G] [SSAB-20Q]. Apply the punch-radius minimums to the loaded radius (inference). Hardox 550 and 600: "Please contact SSAB Tech Support" [SSAB-HB].
- **Algoma:** forming AlgoTuf 500 "is not recommended"; if essential, at least 10t across the grain, to 0.787 in [ALG].
- **JFE:** no minimum is proposed for roll benders; 12 mm C400LE, C450LE and C500LE over a 200 mm roll (R/t ≈ 8.3) did not crack [JFE].
- **Bisalloy:** radii apply to rolling; Wear 500 at 16 mm and up "transverse direction only"; add at least 50 % for single-pass forming [BIS].
- **thyssenkrupp perdur:** forming "on presses and rolls"; support-roller clear width ≥ 2r + 3t [TK].
- **Industeel:** Øi ≥ 30t; double S355's force [CRE].
- **Roll makers:** "2 or more" × top roll [WDM]; capacity "scales proportionally with material yield strength and thickness squared", Hardox included [DAVI-YS].

## 9. Measuring diameter and peaking

- Gauge only with the machine stopped: an inside radius gauge, which may be several feet long, for large radii; an outside gauge for small ones. "If… a gage gets caught… LET GO OF IT!" [BER-M][S]. Davi sells laser and electronic tools [DAVI-RC].
- Diameter from circumference: D = C/π, minus 2t for ID (geometry).
- ASME VIII-1 UG-80: Dmax − Dmin ≤ 1 % of nominal [API-SIFE]. API 650 §7.5.4: peaking ≤ 1/2 in (13 mm) under a 36 in (900 mm) sweep board cut to radius (Needs the standard; quoted by [HSM][S]). For wear parts, put a tolerance on the drawing (inference). Prebend flats show as peaking (inference).
- Fixes: re-roll after welding [DAVI-RR]; hourglass means too much crown, barrel too little, bell mouth too much pinch, each shimmed or reset [WDM] [BER-M][S].

## 10. Safety

- OSHA 1910.212(a)(3)(iv)(i) lists "Forming rolls and calenders" for point-of-operation guarding; (a)(1) names "ingoing nip points" [OSHA-212]. OSHA 3170 calls in-running nips the main amputation hazard on roll benders. It lists infeed guards, trip bars or cables, reachable e-stops, one control station at a time, jog feeding and lockout (1910.147). One case: an employee "wearing gloves caught his left hand" [OSHA-3170]. A state-plan memo accepts a knee-level trip bar or wire along the full feed rolls, or a hold-to-run foot pedal with a full view [SC-OSH]. ANSI B11.12 covers "four-roll-bending machines" (Needs the standard [B11]).
- Bertsch: no gloves; nobody in front, behind or under overhanging plate; "Bending pressures may break a plate or force it from the machine"; a wet or oversized wood block "can jump" [BER-M][S]. Creusabro: "not to stand in front of the machine, but at the side" [CRE].
- Support shells where D ≥ 300t; they unbend or collapse under their own weight [WDM] [DAVI-SB].

## 11. Minimum inside bend radius, by grade and thickness

Cells give R/t **across / along** rolling ("across": bend line perpendicular to the plate's rolling direction, the easier way). CMC's "transverse" means the bend line *parallel* to rolling, so CMC values are converted. "—" not published; "n/c" not covered. ASTM/AISI give inside radii; Hardox gives punch radii, and "the final inner radius often becomes somewhat smaller" [SSAB-STR].

| Grade (source) | 0.125 | 0.1875 | 0.25 | 0.375 | 0.5 | 0.625 | 0.75 | 1.0 | 1.25 |
|---|---|---|---|---|---|---|---|---|---|
| A36, A6 X4 Group B [AISI] | n/c (sheet) | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 |
| A572-50, Group C [AISI] | n/c | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 1.5/2.25 | 2.0/3.0 |
| A514, Group F [AISI]; SSAB A514 the same (R35) | — | 1.75/2.63 | 1.75/2.63 | 1.75/2.63 | 1.75/2.63 | 1.75/2.63 | 1.75/2.63 | 2.25/3.38 | 4.5/6.75 |
| Algoma 100 (A514) [ALG] | — | 2/3 | 2/3 | 2/3 | 2/3 | 2/3 | 2/3 | 2/3 | 3/4 |
| SSAB AR235 [SSAB-235] | — | 3/4.5 | 3/4.5 | 4/6 | 4/6 | 8/10 | 8/10 | 8/10 | — (to 1.00 in) |
| CMC AR235F [CMC-235] | — | —/2 | —/2 | —/2 | —/2 | — | — | — | — |
| SSAB AR400F [SSAB-400F] | — | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 5/6 | 5/6 |
| CMC AR400F [CMC-400] | — | 2.5/3 | 2.5/3 | 3/3.5 | 3/3.5 | larger | — | — | — |
| AlgoTuf 400F [ALG] | — | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | 6/— | 6/— |
| NuHeat 400F, 2011 [NUH][S] | — | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 | 3/4 |
| Hardox 400 [SSAB-HB] [SSAB-G] | 3.0/4.0 sheet | 2.5/3.0 | 2.5/3.0 | 3.0/4.0 | 3.0/4.0 | 3.0/4.0 | 3.0/4.0 | 4.0/5.0 | 4.0/5.0 |
| CMC AR450F [CMC-450] | — | 3/3.5 | 3/3.5 | 3.5/4 | 3.5/4 | larger | — | — | — |
| AlgoTuf 450F [ALG] | — | 6/— | 6/— | 6/— | 6/— | 6/— | 6/— | 8/— | 8/— |
| NuHeat 450F, 2012 [NUH][S] | — | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 |
| Hardox 450 and HiAce [SSAB-HB] | 3.0/4.0 sheet | 3.0/3.5 | 3.0/3.5 | 3.5/4.5 | 3.5/4.5 | 3.5/4.5 | 3.5/4.5 | 4.5/5.0 | 4.5/5.0 |
| CMC AR500F [CMC-500] | — | 3.5/4 | 3.5/4 | larger | — | — | — | — | — |
| AlgoTuf 500 [ALG] | — | — (from 0.236) | ≥10/—, "not recommended" | ≥10/— | ≥10/— | ≥10/— | ≥10/— | — | — |
| NuHeat 500F, 2012 [NUH][S] | — | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 |
| Hardox 500 [SSAB-HB] [SSAB-G] | 3.5/4.0 sheet | 3.5/4.5 | 3.5/4.5 | 4.0/4.5 | 4.0/4.5 | 4.5/5.0 | 4.5/5.0 | 5.5/6.0 | 5.5/6.0 |
| Hardox 500 Tuf [SSAB-HB] | 3.0/4.0 sheet | 3.0/3.5 | 3.0/3.5 | 3.5/4.5 | 3.5/4.5 | 3.5/4.5 | 3.5/4.5 | 4.5/5.0 | 4.5/5.0 |
| Hardox 550 / 600 [SSAB-HB] | "Please contact SSAB Tech Support" | | | | | | | | |

Notes: Hardox's 8, 15 and 20 mm breaks are 0.315, 0.591 and 0.787 in; 0.1875 in Hardox bought as *sheet* is class A, 3.0/3.5 [SSAB-G]. A6 X4 values are "suggested", assume a die shoulder of at least 8t and ground gas-cut edges, and take along = 1.5 × across [AISI] (R35). Die openings are in R34 §1.1. Within one class the spread is real (1/2 in AR400: 3t to 4t; AR500: 3.5t to 10t), so take the radius from the mill named on the MTR.

## 12. Earlier runs checked

- **R34 §2, "No AR producer read publishes a minimum roll diameter": wrong.** Creusabro 4800 gives "Øi ≥ 30 th" and force "about double that of a S355 type steel" [CRE].
- **R33-MP §3.3, ratings "often given at 1.2 to 1.5 × top roll diameter" [S]: not what makers show.** Headline ratings are at 3× (MG, Akyapak) or 5× (Roundo, Carell, Faccin, Bertsch), with tight-diameter ratings separate and lower; Davi's basis is S355, not 36 ksi [MG-WHO] [AKY][S] [ROU][S] [CAR-4R][S] [FAC-3149][S] [DAVI-YS].
- **Module fact `form-roll-flats` (1.5–2t): incomplete.** It is WDM's light-duty rule; Carell gives 1.5–3t and Haeusler about 3.8t near capacity [CAR-4R][S] [HAE-T][S].
- Confirmed: R35's A6 X4 groups against AISI RP98-1 Table 10; R34's CMC, SSAB, Algoma and Hardox radii; R33's √ yield rule, which MG's K shows is slightly optimistic at high yield.

## Issues and resolutions

| Problem | Cause | Fix | Source |
|---|---|---|---|
| Overload on "rated" A36 | Rated at 36 ksi; A36 averages 47 ksi | Chart at the grade's maximum yield | [BER-M][S] (R35) |
| AR plate barely curves | Springback (§5) | Bend much tighter in passes; small enough top roll | [WDM] (derived) |
| Shell undersized and won't open | Rolled to size in one pass | First pass oversized, close in passes | [BER-M][S] |
| AR cracks at the rim | Unground thermal-cut rim edges; bend axis along rolling; cold plate | Grind and round the rim edges; orient rolling direction round the circumference; plate ≥ 60–68 °F | [SSAB-HB] [SSAB-235] [NUH][S] |
| Long flats or peaked seam | Pyramid machine; prebend over capacity; rolling across grain | Prebend within capacity or on the brake; trim allowance; roll with the grain; re-roll after welding | [WDM] [DAVI-RR] |
| Hourglass / barrel / bell mouth | Too much crown / too little crown / pinch too tight | Edge shims / centre shim or less pinch / open pinch to ≥ t at the ends | [WDM] |
| Obround or skewed shell | Cut-outs; off-square entry; one-way cone rolling | Tab drops in; square the plate; finish cones in reverse | [WDM] |
| Large thin shell collapses | D ≥ 300t | Side and overhead supports | [WDM] |
| Cone upsets at minor end | Snubber thrust | Hardened, radiused snubber; 1–2 in trim; light pinch tilt; soapy water | [BER-M][S] |
| Hand drawn into nip | Unguarded in-running nip | Guard, trip bar, hold-to-run, no gloves, jog feed, lockout | [OSHA-3170] [SC-OSH] [BER-M][S] |

## Gaps

- **Hardox rolling** (diameter, springback, passes): SSAB publishes none. Ask SSAB Tech Support per grade and thickness.
- **Perforated AR plate:** no mill rolling or hole-edge rule. Test perforated coupons at the loaded radius.
- **AR450/AR500 over 0.5 in from North American mills:** CMC stops at 0.5 in, Algoma gives no along-rolling value, current Nucor sheets not found (2011–2014 copies [S]); SSAB AR500F only as an unreadable scan [S]. Ask Nucor, Algoma and SSAB Americas.
- **Each owned roll's chart:** derates differ by maker (§3). Get the chart for the serial number.
- **API 650, ASME UG-80, ANSI B11.12 text:** Needs the standard.
- **§5's relation is idealised:** log measured loaded and finished diameters per grade.

## Sources

- [WDM] Waldemar Design and Machine, *Roll Bending Tips*, rev. 2024-12-12. https://wdmrolls.com/wp-content/uploads/2025/11/2024-12-12-Revision-Roll-Bending-Tips.pdf (2026-12-09)
- Davi, *Metal Forming & Plate Rolling Glossary* entries (2026-12-09): [DAVI-YS] https://www.davi.com/en/resources/glossary/yield-strength; [DAVI-PB] https://www.davi.com/en/resources/glossary/pre-bending; [DAVI-VA] https://www.davi.com/en/resources/glossary/variable-axis; [DAVI-FE] https://www.davi.com/en/resources/glossary/flat-end-; [DAVI-CB] https://www.davi.com/en/resources/glossary/cone-bending; [DAVI-MP] https://www.davi.com/en/resources/glossary/multi-pass-bending; [DAVI-RR] https://www.davi.com/en/resources/glossary/re-rolling; [DAVI-RC] https://www.davi.com/en/resources/glossary/radius-correction; [DAVI-SB] https://www.davi.com/en/resources/glossary/spring-back
- [KLO] Klöckner Metals blog on the Davi MCB [S]. https://www.kloecknermetals.com/blog/introducing-the-four-roll-mcb-davi-rolling-machine/ (2026-12-09)
- [FAC-HAV] Faccin, HAV 3-Roll Variable Axis Plate Roll. https://www.faccingroup.com/wp-content/uploads/2026/02/HAV-Faccin-3-Roll-Variable-Axis-Plate-Roll.pdf (2026-12-09)
- [FAC-CAT] Faccin catalog and 4HEL table, dealer-hosted [S]. https://cdn.machineseeker.com/data/listing/doc/73/47/5372823-01.pdf (2026-12-09)
- [FAC-3149] Faccin, 4HEL-3149 technical specifications, dealer-hosted [S]. https://assets.mach4metal.com/media/481403/Faccin-4HEL-3149-Technical-data.pdf (2026-12-09)
- [HAE-T] Haeusler, Rollmeister Tetra 105 capacity chart, dealer-hosted [S]. https://mach4metal.com/media/download/125 (2026-12-09)
- [HAE-V] Haeusler, VRM-hy 3500-4712 capacity chart, dealer-hosted [S]. https://mach4metal.com/media/download/518997 (2026-12-09)
- [MG-WHO] MG, *Who we are*, 2022. https://mgsrl.com/wp-content/uploads/2022/05/2022-WHO-WE-ARE-ENG.pdf (2026-12-09)
- [MG-K] MG, K-line catalog. https://mgsrl.com/wp-content/uploads/2019/06/K-LINE-PDF-CATALOGO-1.pdf (2026-12-09)
- [MG-M3015] MG M3015C brochure, dealer-hosted [S]. https://cmarshallfab.com/wp-content/uploads/2015/09/M3015C.pdf (2026-12-09)
- [BER-B] Bertsch plate and angle rolls brochure, dealer-hosted [S]. https://piranhafab.com/pdf/brochure/piranha-bertsch-bending-rolls.pdf (2026-12-09)
- [BER-M] Bertsch roll operator's and owner's manual, marketplace-hosted [S]. https://machinehub.com/download/MachineFileAttachment/85569 (2026-12-09)
- [CAR] Carell, Plate Roll Overview. https://carellcorp.com/PlateRolls.html (2026-12-09)
- [CAR-4R] Carell 4R HMS 1550×180 specification, dealer listing [S]. https://federalequip.com/listing/1-4-x-5-ft-new-carell-hydraulic-plate-bending-roll-4-rollmodel-4r-hms-1550-x-180/ (2026-12-09)
- [CAR-VBH] Carell/Parmigiani VBH 2600/16 specification, dealer listing [S]. https://www.elitemetaltools.com/tool-shop/products/carell-industrial-parmigiani-480v-three-phase-8-x-5/8-vbh-2600/16-hydrotronic-4?sku=VBH-8%2F290 (2026-12-09)
- [ROU] Roundo 3-roll plate bending machines type PS, dealer-hosted [S]. https://grlakesmachinetool.com/pdfs/Roundo%203%20roll%20plate%20bending%20machines.pdf (2026-12-09)
- [AKY] Akyapak roll manual excerpt, seller-hosted [S]. https://5.imimg.com/data5/SELLER/Doc/2023/4/300307695/LH/IA/OX/100076187/plate-rolling-job-work.pdf (2026-12-09)
- [SSAB-HB] SSAB, *Bending Hardox wear plate* (105, v3, 2024). https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf (2026-12-09)
- [SSAB-G] SSAB, *Hardox Guarantees* (155, v5, 2026). https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf (2026-12-09)
- [SSAB-STR] SSAB, *Bending of Strenx* (422, v2, 2026). https://www.ssab.com/-/media/files/en/strenx/422-en-bending_of_strenx-v2-2026-consid_ab-a4-web.pdf (2026-12-09)
- [SSAB-20Q] SSAB, 20 questions about bending. https://www.ssab.com/en/support/how-to-process/how-to-bend/bending/20-questions (2026-12-09)
- [SSAB-400F] SSAB Americas, AR400F. https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f (2026-12-09)
- [SSAB-235] SSAB Americas, AR235. https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235 (2026-12-09)
- [CMC-235] CMC, TruWEAR AR235 Plate. https://www.cmc.com/steel-products/impact-metals/truwear/ar235-plate (2026-12-09)
- [CMC-400] CMC, TruWEAR AR400F Plate. https://www.cmc.com/steel-products/impact-metals/truwear/ar400-plate (2026-12-09)
- [CMC-450] CMC, TruWEAR AR450F Plate. https://www.cmc.com/steel-products/impact-metals/truwear/ar450-plate (2026-12-09)
- [CMC-500] CMC, TruWEAR AR500F Plate. https://www.cmc.com/steel-products/impact-metals/truwear/ar500-plate (2026-12-09)
- [ALG] Algoma Steel, *Heat-Treated Steel Plate* (2025-09). https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf (2026-12-09)
- [NUH] Nucor NUHEAT 400F (2011), 450F and 500F (2012) data sheets, distributor-hosted [S]. https://highstrengthplates.com/wp-content/uploads/2021/07/NUHEAT-400-Datasheet-2011-Nov.pdf ; https://highstrengthplates.com/wp-content/uploads/2021/07/NUHEAT-450-Datasheet-2012-Sept.pdf ; https://highstrengthplates.com/wp-content/uploads/2021/07/NUHEAT-500-Datasheet-2012-Sept-1.pdf (2026-12-09)
- [AISI] AISI RP98-1, *Fabrication Guidelines for Cold Bending* (Brockenbrough, 1998). https://www.cfsei.org/assets/docs/research_report/AISI%20RP98-1%20Fabrication%20Guidelines%20for%20Cold%20Bending.pdf (2026-12-09)
- [CRE] Industeel, Creusabro 4800 data sheet (11/2022). https://www.creusabro.com/sites/default/files/2025-07/DS-WRS-Creusabro-4800-11-2022.pdf (2026-12-09)
- [DIL] Dillinger, DILLIDUR processing information: forming (06/2022). https://en.dillinger.de/app/uploads/2024/02/Modul_forming_DILLIDUR_06_2022_neu.pdf (2026-12-09)
- [JFE] JFE Steel, EVERHARD bending (C1E-014). https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-014.pdf (2026-12-09)
- [BIS] Bisalloy, *Technical Guide: Bending, Rolling, Shearing & Punching*. https://www.bisalloy.com/app/uploads/sites/6/2023/10/200723-C1L2P1-Technical-Guide-Bending-Rolling-Shearing-Punching-WEB-SINGLES.pdf (2026-12-09)
- [TK] thyssenkrupp Steel, perdur notes on use and processing. https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/perdur_1/tk_steel_processing_recommendation_perdur_en.pdf (2026-12-09)
- [OSHA-212] OSHA, 29 CFR 1910.212. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212/ (2026-12-09)
- [OSHA-3170] OSHA 3170, *Safeguarding Equipment and Protecting Employees from Amputations*. https://obis.osha.gov/Publications/OSHA3170/osha3170.html (2026-12-09)
- [SC-OSH] South Carolina OSH Information Memorandum 89-X-78, Guarding of Forming Rolls. https://osha.llr.sc.gov/pdfs/Memo/52%20%2089-x-78(attachment).pdf (2026-12-09)
- [B11] ANSI B11.12-2005 (R2020), preview pages. https://webstore.ansi.org/preview-pages/AMT/preview_ANSI+B11.12-2005+(R2020).pdf (2026-12-09)
- [API-SIFE] API, *Guide for Source Inspection and Quality Surveillance of Fixed Equipment* (2015). https://www.api.org/~/media/files/certification/icp/icp-certification-programs/si_suite_documents/sife/sife_studyguide_english_update-9-17-2015.pdf (2026-12-09)
- [HSM] HSM University, BLR-230 lesson 5, on API 650 peaking and banding [S]. https://hsmuniversity.org/us/course/blr-230-tanks-and-field-erection/lesson-5-shell-welding-plumbness-and-roundness (2026-12-09)
- Earlier runs: `research/runs/2026-12-04-R33-machine-practice.md`, `2026-12-04-R34-fabrication-engineering.md`, `2026-12-04-R34-branded-grades-and-hardox.md`, `2026-12-04-R35-a36-a572.md`, `2026-12-04-R35-a514.md`, and `skills/manufacturing/references/plate-and-sheet-forming.md` (2026-12-09).
