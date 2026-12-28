# Verification: R37 AR mill welding data (2026-12-05)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US maker of replacement screen media on the preheat, interpass and heat-input limits North American AR plate producers publish, against a 3/16 in strip fillet-welded to AR400, AR450 and AR500 plate. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R34 to R36, and "the
fabricator" in the text is the reader. Links to copies on document-sharing sites were removed
before filing; the text names each document. The data file the text names is filed as `2026-12-05-R37-ar-mill-welding-data.jsonl`.
The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| SSAB Americas' abrasion-resistant page lists AR200, AR235 and AR400F only | verified | [SSAB, abrasion-resistant steels (US)](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels) |
| The Astralloy 2013 guide itself prints "3.94 - 11.81 kJ/in", so the unit error R35 corrected is the guide's, not R34's | reported by the researcher from the guide (pages 14 and 22); the guide was read on a document-sharing copy and isn't re-read here. R34's data note now says so | the guide, not linked |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# AR plate welding limits by producer: preheat, maximum interpass and heat input

Research run of 2026-12-05 for a screen fabricator: 3/16 in A36 hook strips fillet-welded to AR400,
AR450 and AR500 plate from 3/8 in to 1-1/4 in, under AWS D14.0/D14.0M:2024 with procedures also
qualifiable under D1.1/D1.1M:2025. It fills what the earlier runs lacked and does not repeat them:

- `claude-code-skills/research/runs/2026-12-04-R34-fabrication-engineering.md` §4 (cited **R34-FE**):
  carbon equivalents, Hardox and Bisalloy tables, consumables.
- `.../2026-12-04-R35-welding-practice.md` (cited **R35-WP**): heat-input formulas, k factors,
  Lincoln starting parameters (§4.1), and the "not found" list this run works from.
- `.../2026-12-04-R35-welding-codes.md` (cited **R35-WC**): D1.1 status of AR plate (qualify by
  test), Category B preheat for A36.

Every source below was read on 2026-12-05 (the brief is dated 2026-12-04; this run read on the
next day). **[S]** marks a secondary source; **[S host]** a producer's own document read from a
distributor's or document site's copy; **(inference)** a conclusion drawn here; **(one source)**
a single source. Units: 1 kJ/mm = 25.4 kJ/in; 1 kJ/cm = 2.54 kJ/in; a temperature *difference*
of 25 °C is 45 °F.

Companion data file: `ar-mill-welding-data.jsonl`, 165 rows, one per producer, grade, thickness
band, restraint level and (for Cleveland-Cliffs) heat-input column. It parses as JSON Lines and
every row has the 19 requested keys.

## Summary

1. **SSAB Americas no longer publishes AR450F, and its AR500F table survives only as a copy.**
   SSAB Americas' abrasion-resistant page lists AR200, AR235 and AR400F only [A2]. No AR450F
   welding table was found. An unbranded AR500F data sheet, whose layout and wording match SSAB's
   AR400F sheet (inference), gives a minimum preheat of 60 °F up to 0.500 in and **350 °F from
   over 0.500 in to 1.25 in**, single plate, the same for SMAW, GMAW, SAW and FCAW, with no
   maximum interpass and no heat-input limit [A3, S host, one source]. AR400F stays at 60 °F to
   3/4 in and 210 °F over 3/4 in to 1.25 in [A1].
2. **Cleveland-Cliffs HARDWEAR is the only North American table that ties preheat to heat input.**
   Its September 2017 brochure tables preheat by combined thickness T1 + T2 + T3 against heat
   input columns of 30, 35, 40 and 45 kJ/in (and >45 for 400F), for SMAW with E7018, from a
   Y-groove (severe-restraint) test; maximum preheat and interpass 400 °F; GMAW with ER70S-3 may
   run 50 °F lower but not below 50 °F; if the plate beyond the weld is no more than half its
   thickness, that side counts as zero [A9, S host]. No SSAB Americas, Algoma, Nucor, Astralloy or
   CMC heat-input table was found.
3. **A typical hook-strip fillet falls below every published heat-input basis.** Lincoln's
   short-circuit fillet on 3/16 in plate runs 12.5-13.9 kJ/in and a 1/4 in spray fillet about
   28 kJ/in (R35-WP §4.1). Both are under Cliffs' lowest column (30 kJ/in, where its preheat is
   highest) and, after k = 0.8, under SSAB's 1.0 kJ/mm floor (13.9 × 0.8 = 11.1 kJ/in = 0.44 kJ/mm;
   28 × 0.8 = 22.4 kJ/in = 0.88 kJ/mm), where SSAB sends the user to WeldCalc [A5]. So the published
   tables do not cover the fabricator's weld directly (inference).
4. **On AR500 the published preheat meets the published ceiling, leaving no working window.**
   Astralloy AstraWear 500F asks for 400 °F at any combined thickness over 0.8 in, against a
   390-430 °F maximum interpass [A12, S host]. Algoma AlgoTuf 500 at high restraint asks for
   400 °F (combined over 0.75 in) but limits hot forming and stress relief to about 350 °F for
   about 20 minutes [A7]. HARDWEAR 500F needs 400 °F at 30 kJ/in from combined 2 in, equal to its
   400 °F maximum [A9]. GMAW's 50 °F reduction (Algoma, Cliffs) and SSAB's austenitic filler are
   the only published ways out.
5. **Two corrections to the earlier runs.** (a) Astralloy's own 2013 guide prints "Heat input
   should be limited to 3.94 – 11.81 kJ/in" [A12]; that is 10-30 divided by 2.54, so the unit
   error is in the guide, not introduced by R34 as R35-WP §5.2 assumed; the intended range is
   probably 25.4-76.2 kJ/in (inference). (b) The text-layer "210 °F" for "all thicknesses of
   AlgoTuf 500" in Algoma's brochure is the **gas-cutting** preheat [A7]; R35-WP's verification
   row quotes it as a welding figure. The welding table (an image, read here) does give 210 °F at
   combined thickness up to 1.50 in, low restraint, so R35-WP's worked figure stands.
6. **Nucor (Invincia, Brandenburg AR, NUHEAT) and CMC TruWEAR publish no preheat numbers.**
   NUHEAT's 2011-2012 sheets say only that interpass "should not exceed 400°F" [A11, S host]; CMC
   limits "Heating in fabrication" to 400 °F and makes TruWEAR only to 0.500 in [A13]; the Invincia
   page and Nucor's document hub carry no welding guidance [A10]. These need a written answer from
   the mill.
7. **For Hardox, a 1 in plate sits just past a step.** Hardox 450 needs no preheat to 25.0 mm
   (0.984 in) and 257 °F from 25.1 mm; 1 in is 25.4 mm. Hardox 500 needs none to 13.0 mm
   (0.512 in), so 1/2 in (12.7 mm) is free and 3/4 in needs 347 °F [A4]. Maximum interpass for
   both is 437 °F (225 °C) [A4][A5].

## 1. What each producer publishes

| Producer, grade | Thickness basis | Restraint | Process basis | Max interpass | Heat input | Source |
|---|---|---|---|---|---|---|
| SSAB Americas AR400F | "Thickness" (single plate, inference) | not stated | SMAW, GMAW, SAW, FCAW alike; H ≤ 5 ml/100 g | not stated | not stated | [A1] |
| SSAB Americas AR450F | not found | | | | | [A2] |
| AR500F (SSAB, inference) | "Thickness" (single plate, inference) | not stated | all four alike; "low-hydrogen" | not stated | not stated | [A3] S host |
| Hardox 450, 500 | single plate (thicker plate governs) | not stated | unalloyed/low-alloy filler | 437 °F (225 °C) | Table valid ≥ 1.7 kJ/mm; +25 °C at 1.0-1.69; WeldCalc < 1.0; max by chart | [A4][A5] |
| Algoma AlgoTuf 400F, 450F, 500 | combined t1 + t2 + t3 | low and high, both tabled | SMAW E7018, H8; GMAW −50 °F | not stated | not stated (no electroslag or electrogas) | [A7] |
| Cliffs HARDWEAR 400F, 450F, 500F (550F uses 500F) | combined T1 + T2 + T3; edge rule | Y-groove test (severe) | SMAW E7018; GMAW ER70S-3 −50 °F, ≥ 50 °F | 400 °F | columns 30-45 kJ/in | [A9] S host |
| Astralloy AstraWear 400F, 450F, 500F | combined | not stated | 500F table not process-specific | 390-430 °F (400F, 500F) | printed 3.94-11.81 kJ/in (see Summary 5) | [A12] S host |
| Nucor NUHEAT 400F, 450F, 500F | none | not stated | SMAW, GMAW, SAW, low-H | 400 °F | none | [A11] S host |
| Nucor Invincia; Nucor Brandenburg Q&T AR400-AR500 | none | | | none | none | [A10] |
| CMC TruWEAR AR400F, AR450F, AR500F (to 0.500 in) | none | | SMAW, SAW, GMAW, "low hydrogen conditions" | 400 °F heating limit (not labeled interpass) | none | [A13] |

### 1.1 SSAB Americas AR400F and AR500F

AR400F, web data sheet [A1]: "weldable by conventional electric arc welding processes, using a
maximum hydrogen potential of 5 ml/100g". Minimum preheat and interpass: up to 3/4 in 60 °F
(15 °C); over 3/4-1.25 in 210 °F (100 °C); over 1.25-2.00 in 300 °F (150 °C); the same for SMAW
(E7015-X, E7016-X, E7018-X), GMAW (ER70S-X), SAW (F7XX-EXXX-XX) and FCAW (E7XTX-X).

AR500F, unbranded one-page sheet (PDF created 2012-04-03, modified 2016-02-23) [A3, S host]:
"Minimum Preheat Temperature" up to 0.500 in (12.7 mm) 60 °F (15 °C); over 0.500-1.25 in
(12.7-31.8 mm) 350 °F (175 °C); SMAW E70XX, GMAW ER70S-X, SAW F7XX-EXXX-XX, FCAW E7XT-X. Typical
CEV 0.52 and CET 0.37 to 0.787 in; 0.63 and 0.43 over. Its headings, "Flatness tolerance ½ ASTM
A6" and the punch-radius sentence match SSAB's AR400F page word for word (inference that it is
SSAB's; the copy carries no producer name).

### 1.2 Algoma AlgoTuf (2025-09 brochure, tables read from the page images) [A7]

Combined thickness t1 + t2 + t3, T-joint sketch with t1 the upright and t2, t3 the base each side;
SMAW, E7018, H8, ambient 68 °F; "Preheat temperatures can be reduced by 50°F (28°C) for the GMAW
process"; "Higher preheat temperatures may be required when the weld metal hydrogen level is
greater than 8ml/100g ... or when higher joint restraint is present." Low / high restraint, °F:

| Combined (in) | AlgoTuf 400F | AlgoTuf 450F | AlgoTuf 500 |
|---|---|---|---|
| ≤ 0.75 | none / 120 | none / none | 120 / 255 |
| ≤ 1.50 | none / 120 | none / 210 | 210 / 400 |
| ≤ 2.25 | none / 120 | 210 / 255 | 255 / 400 |
| ≤ 3.00 | 255 / 300 | 300 / 350 | 300 / 400 |
| ≤ 4.00 | 255 / 300 | 300 / 300 | 300 / 400 (">3.00") |
| > 4.00 | 255 / 300 | 300 / 300 | |

Algoma rounds its conversions (50 °C printed as 120 °F, 100 °C as 210 °F, 200 °C as 400 °F). No
maximum interpass is stated. Heating limits for hot forming or stress relief: AlgoTuf 400F about
480 °F for about 10 minutes (over 1 in only), 450F the same (over 0.787 in only), AlgoTuf 500
about 350 °F for about 20 minutes [A7]. An older AlgoTuf 450F sheet prints 350 °F at high
restraint above 3 in where the 2025 brochure prints 300 °F [A8, S host, search excerpt]; it does
not affect the fabricator's thicknesses.

### 1.3 Cleveland-Cliffs HARDWEAR (Table 4, September 2017) [A9, S host]

The brochure was issued by ArcelorMittal USA before Cleveland-Cliffs bought the plate mills; no
Cleveland-Cliffs-hosted copy was found. Minimum preheat, °F, SMAW E7018, by combined thickness and
heat input (kJ/in):

| T1+T2+T3 (in) | 400F 30/35/40/45/>45 | 450F 30/35/40/45 | 500F and 550F 30/35/40/45 |
|---|---|---|---|
| 3/4 | 60 all | 60 all | 200 / 200 / 200 / 200 |
| 1 | 60 all | 60 all | 250 / 200 / 200 / 200 |
| 1-1/4 | 60 all | 60 all | 300 / 250 / 200 / 200 |
| 1-1/2 | 60 all | 200 / 200 / 60 / 60 | 350 / 300 / 250 / 200 |
| 2 | 60 all | 250 / 250 / 200 / 200 | 400 / 350 / 300 / 300 |
| 2-1/2 | 60 all | 300 / 300 / 250 / 250 | 400 / 350 / 300 / 300 |
| 3 | 200 / 200 / 200 / 60 / 60 | 350 / 350 / 300 / 300 | 400 / 400 / 350 / 350 |
| 4 | 250 / 250 / 250 / 200 / 200 | 400 / 400 / 350 / 350 | 400 all |

Notes as printed: "Maximum preheat and interpass temperatures should be 400°F to retain hardness
properties"; "35 KJ/inch represents approximately a 1/4 inch fillet weld (SMAW)"; E7018 kept at
250 °F +25 °F, at most four hours out; "For joints under less restrained conditions, some
fabricators have found lower preheat temperatures may be used"; "If L is Less Than or Equal to
1/2 T2, Consider T2 = 0", where the sketches show L as the plate beyond the weld face. The table
has no column below 30 kJ/in and no FCAW row. Heat input is printed without an efficiency factor,
the US arc-energy convention (inference); 30 kJ/in of GMAW arc energy is 30 × 0.8 / 25.4 =
0.94 kJ/mm on SSAB's basis.

### 1.4 Astralloy AstraWear (Product Guide, 2013) [A12, S host]

The guide calls Astralloy "a wholly-owned subsidiary of Nucor Corporation". Combined thickness:

- **AstraWear 500F**: no preheat below 0.4 in; 300 °F at 0.4-0.8 in; 400 °F over 0.8 in. "Heat
  input should be limited to 3.94 – 11.81 kJ/in with a maximum interpass temperature of 390° –
  430°F." Not to be heated above 392 °F for forming.
- **AstraWear 450F**: no preheat to combined 2 in; above that a chart by GMAW, SMAW and SAW whose
  values did not survive text extraction; it prints "79.44°F" and "≥129.44°F", which look like
  conversion errors (inference). Maximum interpass not found in the 450F text.
- **AstraWear 400F**: no preheat to combined 0.4 in; above that a chart ("light preheating
  165°F", "pre-post heating 210°F") not readable; interpass "between the preheating temperature
  and 390° – 430°F max".
- The chart heat inputs (3.9, 5.9, 7.9, 11.8 kJ/in) are 10, 15, 20 and 30 divided by 2.54, the
  same pattern as the printed limit (inference: the source was kJ/cm; × 2.54 gives 25.4, 38.1,
  50.8 and 76.2 kJ/in).
- Consumables listed by AWS class (A5.5 E70xx, A5.28 ER70S-x, A5.29 E7xT5-x, A5.23 F7P4-Exxx-A2),
  with French AFNOR classes beside them; no hydrogen class. Astralloy's own website did not answer
  (TLS failure), so whether AstraWear is still sold was not established.

### 1.5 SSAB Hardox, for comparison [A4][A5]

From SSAB's web table and the 2024 *Welding of Hardox* brochure, single plate thickness, the
thicker plate governing within one grade and the most demanding plate across grades:

| Grade | No preheat to | Then | Then | Max interpass |
|---|---|---|---|---|
| Hardox 450 | 25.0 mm (0.984 in) | 25.1-40.0 mm 257 °F (125 °C) | 40.1-160 mm 302 °F (150 °C) | 437 °F (225 °C) |
| Hardox 500 | 13.0 mm (0.512 in) | 13.1-30.0 mm 347 °F (175 °C) | 30.1-103 mm 392 °F (200 °C) | 437 °F |

- The tables hold at 1.7 kJ/mm (43.2 kJ/in) or more, heat input including k (0.8 for GMAW, FCAW
  and SMAW). At 1.0-1.69 kJ/mm (25.4-42.9 kJ/in) add 25 °C, which SSAB prints as "(77°F)"; the
  correct step is 45 °F. Below 1.0 kJ/mm, use WeldCalc. Add 25 °C in high humidity or below 5 °C
  (41 °F). Austenitic 307 or 309 filler allows 41-68 °F with no preheat [A5].
- Maximum heat input, chart for all Hardox, by single plate thickness, read from the chart: about
  1.0 kJ/mm (25 kJ/in) at 3/8 in, 1.3 (33) at 1/2 in, 1.9 (48) at 3/4 in, 2.3 (58) at 1 in,
  2.5 (63.5) from about 30 mm (1.18 in) [A5]. t8/5 below 3 s "might ... negatively affect the
  impact toughness" [A5].
- At 1.0-1.69 kJ/mm a Hardox 500 plate over 30 mm would need 200 + 25 = 225 °C (437 °F), which
  equals its maximum interpass (inference: no window).

### 1.6 WeldCalc-type tools

- **SSAB WeldCalc 3.0** (web, registration form) and the free WeldCalc app give "Recommended
  preheat and interpass temperatures", "Recommended minimum and maximum heat input" and machine
  settings from process, joint, grades and thicknesses; WeldCalc 3.0 is "especially preset for
  welding of the Strenx and Hardox grades", with Toolox and Armox addable [A6]. Nothing says it
  covers SSAB Americas' AR400F or AR500F; that was not tested (it needs an account).
- **No equivalent tool** was found from Algoma, Cleveland-Cliffs, Nucor, Astralloy or CMC.

## 2. Comparison: 3/16 in A36 strip fillet-welded to AR plate

**Joint and assumptions.** T-joint (or lap fillet) with the 3/16 in strip as T1 and the AR plate
continuing past the weld on both sides: combined thickness = 0.1875 + 2t (Algoma's sketch,
Cliffs' sketch, Astralloy's term; inference that a lap fillet counts the same way). Single plate
thickness (SSAB, Hardox) is t. Where a mill tables only points (Cliffs), the next higher row is
used (inference; interpolation gives lower values). Preheat is the AR side's figure: the A36 strip
needs none above 32 °F under D1.1 Category B (R35-WC §6.1), so the AR figure governs every row.
Cliffs values are SMAW at 30 kJ/in, its most demanding column, because the fabricator's fillets
run below it (Summary 3); the 45 kJ/in value follows in brackets. GMAW: subtract 50 °F for Algoma
and Cliffs (Cliffs not below 50 °F); no producer gives an FCAW adjustment. "None" means no
preheat above the producer's floor (SSAB and Cliffs print 60 °F).

| t (in) | Combined (in) | 3/8 | 1/2 | 3/4 | 1 | 1-1/4 |
|---|---|---|---|---|---|---|
| | 0.1875 + 2t | 0.94 | 1.19 | 1.69 | 2.19 | 2.69 |

### 2.1 AR400 class, °F

| t | SSAB AR400F | Algoma 400F low / high | Cliffs 400F 30 [45] | Astralloy 400F | Nucor, CMC | Lowest stated max interpass |
|---|---|---|---|---|---|---|
| 3/8 | 60 | none / 120 | 60 [60] | chart, not read | not published (CMC to 1/2 in only) | 390 (Astralloy lower bound); 400 Cliffs, NUHEAT, CMC |
| 1/2 | 60 | none / 120 | 60 [60] | chart, not read | not published | 390 |
| 3/4 | 60 | none / 120 | 60 [60] | chart, not read | not published | 390 |
| 1 | 210 | none / 120 | 60 [60] | chart, not read | not published | 390 |
| 1-1/4 | 210 | 255 / 300 | 200 [60] | chart, not read | not published | 390 |

### 2.2 AR450 class, °F, with Hardox 450

| t | SSAB AR450F | Algoma 450F low / high | Cliffs 450F 30 [45] | Astralloy 450F | Hardox 450 | Lowest stated max interpass (AR450) |
|---|---|---|---|---|---|---|
| 3/8 | not found | none / 210 | 60 [60] | none | none | 400 (Cliffs, NUHEAT; CMC heating limit) |
| 1/2 | not found | none / 210 | 60 [60] | none | none | 400 |
| 3/4 | not found | 210 / 255 | 250 [200] | none | none | 400 |
| 1 | not found | 210 / 255 | 300 [250] | chart, not read | 257 | 400 |
| 1-1/4 | not found | 300 / 350 | 350 [300] | chart, not read | 257 | 400 |

Hardox 450's maximum is 437 °F. At 1 in the Hardox figure applies because 25.4 mm exceeds 25.0 mm.

### 2.3 AR500 class, °F, with Hardox 500

| t | AR500F (SSAB, inference) | Algoma 500 low / high | Cliffs 500F 30 [45] | Astralloy 500F | Hardox 500 | Lowest stated max interpass (AR500) |
|---|---|---|---|---|---|---|
| 3/8 | 60 | 210 / 400 | 250 [200] | 400 | none | 390 (Astralloy); 350 if Algoma's heating limit is read as a cap (inference) |
| 1/2 | 60 | 210 / 400 | 300 [200] | 400 | none | 390 / 350 |
| 3/4 | 350 | 255 / 400 | 400 [300] | 400 | 347 | 390 / 350 |
| 1 | 350 | 255 / 400 | 400 [300] | 400 | 347 | 390 / 350 |
| 1-1/4 | 350 | 300 / 400 | 400 [350] | 400 | 392 | 390 / 350 |

Hardox 500's maximum is 437 °F. Read across a row, the spread is wide: at 1/2 in, from 60 °F
(SSAB AR500F) or none (Hardox 500) to 400 °F (Algoma high restraint, Astralloy).

### 2.4 Strip at the plate edge (Cliffs only)

If the strip sits at the edge so that the plate beyond the weld is no more than t/2, Cliffs
counts that side as zero and the combined thickness falls to 0.1875 + t. At 30 kJ/in this lowers
HARDWEAR 500F to 200 °F (3/8 and 1/2 in), 250 °F (3/4 in), 300 °F (1 in) and 350 °F (1-1/4 in),
and HARDWEAR 450F to 60 °F through 1 in and 200 °F at 1-1/4 in [A9]. No other producer gives this
rule.

## What this means for the fabricator

1. **Buy against a named producer and keep its sheet with the WPS.** The same nominal "AR500,
   1/2 in" needs anything from no preheat to 400 °F depending on whose plate it is (§2.3). Record
   the producer and grade from the mill test report on the traveler; an unbranded "AR500" has no
   published procedure basis.
2. **Ask Nucor, CMC and SSAB Americas in writing** for preheat, maximum interpass and heat-input
   limits for Invincia, Brandenburg AR, TruWEAR and AR450F/AR500F, by thickness basis and restraint.
   Until they answer, use the most demanding published figure for the class and thickness
   (inference).
3. **Qualify the hook-strip WPS at the heat input actually used.** Such small fillets
   (about 13-28 kJ/in arc energy) sit below Cliffs' lowest column and SSAB's 1.0 kJ/mm floor, so
   the tables are extrapolated. A PQR fillet macroetch and HAZ hardness check at the real
   parameters, on each producer's highest-preheat plate, is the evidence (inference; D1.1
   qualifies AR plate by test, R35-WC).
4. **For AR500 at 3/4 in and over, plan for GMAW or austenitic filler.** At 400 °F preheat and a
   390-400 °F ceiling there is no window on stick or flux-core. Algoma and Cliffs allow 50 °F less
   for GMAW; SSAB allows 307/309 with no preheat on Hardox. FlexTec 500X CV GMAW with ER70S-6 and
   Ar-CO2 fits the Cliffs note (ER70S-3 is printed; S-6 is an inference).
5. **Use a 400 °F interpass ceiling for every North American AR grade** (Cliffs, NUHEAT, CMC;
   Astralloy 390 °F), and 437 °F only for Hardox. For AlgoTuf 500, treat 350 °F as the cap
   (inference from its heating limit).
6. **Consider 25 mm Hardox 450 in place of 1 in** where the design allows: 25.0 mm needs no
   preheat, 25.4 mm needs 257 °F (inference from [A4]).
7. **Ignore Astralloy's printed kJ/in figures**; if AstraWear turns up, ask the supplier for the
   current guide.

## Not found or unverified

- **SSAB AR450F welding table**: not found. Yumpu and Scribd copies exist but were blocked or
  excluded; SSAB Americas' page no longer lists the grade.
- **SSAB AR500F**: read only from an unbranded distributor copy (2012-2016); producer by
  inference; current status unknown.
- **Nucor Invincia, Nucor Brandenburg Q&T AR**: no welding data on nucor.com; the Heavy Equipment
  Product Guide sits behind a form and was not read.
- **CMC TruWEAR**: no preheat or heat-input numbers in pages or PDFs.
- **Cleveland-Cliffs**: no current Cleveland-Cliffs-hosted HARDWEAR document found; the 2017
  ArcelorMittal USA brochure is read from a distributor's copy.
- **Astralloy**: 400F and 450F combined-thickness charts not readable; astralloy.com unreachable;
  2013 guide from a document-sharing site.
- **North American heat-input maximums**: none published by any mill read, apart from Astralloy's
  garbled range. SSAB's Hardox chart is the only maximum-heat-input curve.
- **WeldCalc coverage of SSAB Americas AR grades**: not tested (account needed).
- **Wayback Machine**: not reachable from this session, so archived SSAB AR450F/AR500F pages were
  not checked.
- Heat inputs for the fabricator's own parameters are Lincoln starting points from R35-WP §4.1,
  not measurements.

## Sources

All read 2026-12-05.

- [A1] SSAB Americas, *AR400F* web data sheet (undated).
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f
- [A2] SSAB Americas, *Abrasion resistant steels* (lists AR200, AR235, AR400F).
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels
- [A3] *AR500F Abrasion Resistant Steel Plate*, one-page data sheet, no producer name (PDF created
  2012-04-03, modified 2016-02-23) [S host].
  https://cumberlandrubber.com/AR500F%20Product%20Data%20Sheet.pdf
- [A4] SSAB, *Recommended interpass/preheating temperature* (web table, undated).
  https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- [A5] SSAB, *Welding of Hardox* (PDF created 2024-10-24), pages 5, 8-10.
  https://www.ssab.com/-/media/41dab0f44e084de1ad187e617bf38f79.ashx ; also 103-EN v4
  https://www.ssab.com/-/media/files/en/hardox/welding-guide-for-welding-hardox-wear-plate103en-v4-2023.pdf
- [A6] SSAB, *WeldCalc - The third generation* and *WeldCalc mobile app*.
  https://www.ssab.com/en/support/support-and-tools/calculators-and-tools/weldcalc ;
  https://www.ssab.com/en/support/support-and-tools/calculators-and-tools/weldcalc-mobile-app
- [A7] Algoma Steel, *Heat-Treated Steel Plate* (PDF created 2025-09-16), pages 3, 12, 14, 16.
  https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- [A8] Algoma, *AlgoTuf 450F* sheet (undated) [S host, search excerpt only].
  https://highstrengthplates.com/wp-content/uploads/2021/07/AlgoTuf-450F.pdf
- [A9] ArcelorMittal USA (now Cleveland-Cliffs), *HARDWEAR Plate: Premium abrasion-resistant
  steels*, September 2017, Table 4 [S host].
  https://highstrengthplates.com/wp-content/uploads/2021/07/hardwear-brochure.pdf
- [A10] Nucor, *Invincia*; *Plate* (Brandenburg Q&T capability); *Product Guides & Resources*.
  https://nucor.com/products/invincia/ ; https://nucor.com/products/plate/ ;
  https://nucor.com/resources/documents/
- [A11] Nucor, NUHEAT 400F (November 2011), 450F and 500F (September 2012) data sheets [S host].
  https://highstrengthplates.com/wp-content/uploads/2021/07/NUHEAT-400-Datasheet-2011-Nov.pdf ;
  .../NUHEAT-450-Datasheet-2012-Sept.pdf ; .../NUHEAT-500-Datasheet-2012-Sept-1.pdf
- [A12] Astralloy Steel Products, *Product Guide*, 2013 Edition (03/13), pages 13-14, 18, 21-22
  [S host]. copy of the Astralloy 2013 guide on a document-sharing site, read but not linked
- [A13] CMC Impact Metals, TruWEAR AR400F, AR450F, AR500F pages; AR500F PDF TD-CUS-414 rev
  11/13/2019. https://www.cmc.com/steel-products/impact-metals/truwear/ar400-plate ,
  .../ar450-plate , .../ar500-plate ;
  https://cmcproduction.blob.core.windows.net/media/cmcmetals/media/pdf/performance%20steel/truwear-500f-plate.pdf
- Earlier runs: R34-FE §4; R35-WP §4.1, §5.2; R35-WC §6.1 (paths at the top).
