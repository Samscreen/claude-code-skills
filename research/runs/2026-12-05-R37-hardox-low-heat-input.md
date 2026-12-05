# Verification: R37 Hardox at low heat input (2026-12-05)

Research for a small US maker of replacement screen media on the preheat, cooling time and heat-input window SSAB's WeldCalc gives for a 3/16 in fillet joining a mild-steel strip to Hardox 400, 450 and 500. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R34 to R36, and "the
fabricator" in the text is the reader. Links to copies on document-sharing sites were removed
before filing; the text names each document. The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| WeldCalc says welding below its minimum heat-input line "can cause lack of fusion in the joint when performed with the conventional welding processes" | verified in the app's published script | [SSAB WeldCalc](https://weldcalc.ssab.com/) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Hook-strip fillet on Hardox at 0.5-0.9 kJ/mm: preheat, t8/5 and heat-input window (2026-12-05)

The question: what preheat, cooling time (t8/5) and heat-input window does SSAB give for a single
3/16 in (about 5 mm) fillet joining a 3/16 in A36 strip to Hardox 400, 450 and 500 plate of
3/8, 1/2, 3/4, 1 and 1-1/4 in, welded by GMAW or FCAW with H4 or H5 filler at about
0.5-0.9 kJ/mm (arc energy times k = 0.8)? R36-hook-weld-fatigue §5 (the file
`hook-weld-fatigue.md` beside this one) left this open, because SSAB's printed preheat table
holds only at 1.7 kJ/mm or more and sends anything below 1.0 kJ/mm to WeldCalc [W1].

How this was done. SSAB's WeldCalc web app opened with no account, sign-in or terms prompt
[WC1]. It was run for all 15 grade-and-thickness rows, and its plotted lines were read back
from the page. The app does all its arithmetic in one published script [WC2], so the
formulas and SSAB's grade data were read from that script, and a calculation built from them
was checked against the app's plotted lines (they matched to the pixel, §2.4). WeldCalc's
own help pages state what each line means [WC3][WC4]. No personal or company details were
entered anywhere; the only entries were steel grades, thicknesses and a sample A36 chemistry.

Sources were read on 2026-12-05, except those cited through the earlier research files, which
were read on 2026-12-04. [S] marks a secondary source, "(inference)" reasoning no source
states, "(one source)" a figure only one source gives, and "(calculation)" arithmetic done
here with SSAB's formulas rather than a figure SSAB prints.

## Summary

1. **WeldCalc is usable without an account.** Version 3.3.5 at https://weldcalc.ssab.com/
   opened straight to its pWPS page with no sign-in and no terms to accept [WC1]. SSAB links
   it from its calculators page [WC6]. Its grade data and formulas sit in the page's script,
   so every number below can be reproduced and checked [WC2].
2. **SSAB's real lower limit is t8/5 = 5 s, not 3 s, and it is about lack of fusion.**
   WeldCalc gives every Hardox 400, 450 and 500 row a minimum t8/5 of 5 s [WC1][WC2]. Its
   help says the "Min heat input" line is "based on conditions that welding is to be
   performed with t8/5 values of 5s or more", and that below it MAG, MMA, SAW and TIG "can
   cause lack of fusion". Going down to 3 s is "formally beyond our recommendations", and
   "t8/5 values below 3s can cause impact toughness values in the HAZ that are [l]owered"
   [WC3]. The brochure's "below 3 seconds" warning [W1] is the toughness floor; 5 s is the
   recommendation.
3. **At 0.5 kJ/mm no row meets 5 s at any preheat SSAB allows, except 3/8 in plate.** A lap
   fillet on plate 3/4 in or thicker needs about 177 °C (350 °F) preheat to reach 5 s at
   0.9 kJ/mm on WeldCalc's line. At 0.7 kJ/mm it needs 245 °C, above Hardox's 225 °C
   (437 °F) interpass maximum. At 0.5 kJ/mm it needs 312 °C [WC2] (calculation). On 1/2 in
   plate, 0.9 kJ/mm needs 79 °C (174 °F). On 3/8 in plate, the thin plate's
   two-dimensional heat flow gives 5 s at 0.77 kJ/mm with no preheat. So SSAB's window for
   this joint is about **0.8-0.9 kJ/mm**, the very top of what the 3/16 in strip takes
   (R36 §5.3), with preheat set by the 5 s line rather than by hydrogen.
4. **Below 1.0 kJ/mm WeldCalc raises SSAB's preheat by 25-50 °C, and leaves "room
   temperature" rows alone.** Its "Min preheat SSAB" line is the table value from 1.7 kJ/mm
   up, plus 25 °C from 1.0 to 1.69 kJ/mm, then rising in a straight line to plus 50 °C at
   zero heat input [WC2], confirmed on the plotted line [WC1]. Where the table says room
   temperature (Hardox 400 to 20 mm, 450 to 25 mm, 500 to 13 mm), the line stays at room
   temperature at every heat input [WC2]. So 3/8-3/4 in Hardox 400 and 450 and 3/8-1/2 in
   Hardox 500 need no hydrogen preheat at 0.5-0.9 kJ/mm; their preheat comes only from the
   5 s line.
5. **Hardox 500 at 1-1/4 in has no window below 1.0 kJ/mm with H5 filler.** SSAB's line
   gives 237.5 °C at 0.5 kJ/mm and 227.5 °C at 0.9 kJ/mm, both above the 225 °C interpass
   maximum. With H4 filler it is 219 °C at 0.9 kJ/mm, a 6 °C band (calculation from [WC2]).
   SSAB's help says that where its own preheat is higher than the CET method's, "it is very
   likely that the minimum preheat temperatures according to the CET method are sufficient"
   [WC4]. The CET method with the typical CET of 0.41 gives 173-177 °C (calculation). Run it
   with the certificate's chemistry.
6. **Enter the filler's hydrogen level in WeldCalc, or it assumes 3 ml/100 g.** WeldCalc's
   default for "MAG/MIG, all types" is 3 ml/100 g, and it lowers SSAB's preheat by
   62 × (5^0.35 − HD^0.35): 17.8 °C at HD 3, 8.2 °C at HD 4, none at HD 5 [WC2]
   (calculation). A supervisor who leaves the default gets a preheat 18 °C lower than an H5
   wire earns.
7. **Enter the joint as WeldCalc's lap joint, and keep the A36 strip from setting the
   maximum.** The lap joint carries shape factors F2 0.67 and F3 0.70, "assessed value by
   SSAB" [WC1]. WeldCalc computes t8/5 for each parent metal at its own thickness. A
   4.8 mm A36 strip entered as "Other" with a modest t8/5 maximum draws a "Max heat input"
   line through the window: with 60 s entered, it fell to 0.85 kJ/mm at 200 °C [WC1]. The
   strip has no SSAB t8/5 limit, so enter the field's maximum (500 s) to keep it out
   (inference).

## 1. What SSAB publishes

### 1.1 The brochure (103-EN V4 2026) [W1]

Already summarized in R36 §5.1-5.3. The points used here, re-read 2026-12-05:

- **Heat input**: Q = k × U × I × 60 / (v × 1000) kJ/mm, with v in mm/min; for pulsed arc,
  Q = k × IE / (L × 1000) or k × IP × 60 / (v × 1000). k = 0.8 for MAG/GMAW (p. 5).
- **Preheat tables 4a and 4b** hold for 1.7 kJ/mm (43.2 kJ/in) or more. At 1.0-1.69 kJ/mm add
  25 °C. Below 1.0 kJ/mm "use SSAB's WeldCalc app". Add 25 °C more in high humidity or below
  5 °C (41 °F). The thicker plate decides; with different steels, the one needing the higher
  preheat decides. The values assume the joint air-cools (p. 9).
- **Table thresholds**, read from the chart at 300 dpi and matching WeldCalc's data [WC2]:
  Hardox 400 none to 20.0 mm, 75 °C from 20.1 mm; Hardox 450 none to 25.0 mm, 125 °C from
  25.1 mm; Hardox 500 none to 13.0 mm, 175 °C from 13.1 mm, 200 °C above 30 mm (p. 10).
  Maximum interpass 225 °C (437 °F) for all three (p. 9).
- **t8/5**: "A very low heat input might, however, negatively affect the impact toughness
  (t8/5 values below 3 seconds)" (p. 5). "Recommended maximum cooling times for different
  Hardox grades are available in SSAB's WeldCalc app" (p. 16).
- **Hydrogen**: 5 ml/100 g or less (p. 6, p. 18).
- **Austenitic filler**: AWS 307 or 309 consumables "allow welding at room temperatures of
  5-20 °C (41-68 °F) without preheating, except for Hardox 600 and Hardox Extreme" (p. 19).

### 1.2 The Welding Handbook [F10]

- Formulas 3.1 (2D) and 3.2 (3D) for t8/5 and Table 3.2's shape factors: single-run fillet on
  a corner joint F2 0.9-0.67, F3 0.67; on a T-joint F2 0.45-0.67, F3 0.67 (ch. 3).
- For Hardox, "recommended intervals t8/5 values exist ... The exact values can be found in the
  software WeldCalc" (ch. 3.3, ch. 5.3). The heat-input recommendations "are valid for the
  conventional welding processes MAG, MMA, SAW and TIG" (ch. 5.3).

### 1.3 WeldCalc 3.3.5 [WC1][WC2]

Hardox grade data, as the app shows it and as its script holds it:

| Grade | Thickness | Min preheat in table | t8/5 min | t8/5 max | Max interpass |
|---|---|---|---|---|---|
| Hardox 400 | 3/8, 1/2 in (7.1-16.0 mm) | RT | 5 s | 13 s | 225 °C |
| Hardox 400 | 3/4 in (16.1-20.0 mm) | RT | 5 s | 15 s | 225 °C |
| Hardox 400 | 1, 1-1/4 in (20.1-45.0 mm; t8/5 band 20.1-80 mm) | 75 °C | 5 s | 21 s | 225 °C |
| Hardox 450 | 3/8, 1/2 in | RT | 5 s | 13 s | 225 °C |
| Hardox 450 | 3/4 in | RT | 5 s | 15 s | 225 °C |
| Hardox 450 | 1, 1-1/4 in (25.1-40.0 mm) | 125 °C | 5 s | 19 s | 225 °C |
| Hardox 500 | 3/8, 1/2 in (to 13.0 mm) | RT | 5 s | 13 s | 225 °C |
| Hardox 500 | 3/4 in (13.1-21.0 mm) | 175 °C | 5 s | 24 s | 225 °C |
| Hardox 500 | 1 in (21.1-30.0 mm) | 175 °C | 5 s | 21 s | 225 °C |
| Hardox 500 | 1-1/4 in (above 30 mm) | 200 °C | 5 s | 24 s | 225 °C |

The t8/5 minimum, maximum and interpass values were read in the app's parent-metal dialog for
each of the 15 rows [WC1]. "RT" is stored as 20 °C [WC2].

Joint shape factors in WeldCalc's joint dialog [WC1]:

| WeldCalc joint | F2 | F3 |
|---|---|---|
| Fillets and T-joints, square preparation (three pictures) | 0.56 | 0.67 |
| **Lap joints, square preparation** | **0.67*** | **0.70*** |
| Corner joints, square preparation | 0.79 | 0.67 |

\* "Assessed value by SSAB" [WC1]. The hook strip lapped onto the plate is WeldCalc's lap
joint. A T-joint entry gives 4 % shorter t8/5 in 3D flow (F3 0.67), so slightly higher
preheat (calculation).

Welding method "MAG/MIG, all types" (GMAW/FCAW/MCAW): k = 0.8, default hydrogen content
3 ml/100 g, replaced by the consumable's "Max hydrogen content" when one is entered [WC2].
Pulsed passes can be entered by instantaneous energy or power [WC2][WC5].

## 2. WeldCalc's method, step by step

Every formula below is from WeldCalc's script [WC2], with its help pages for the meaning
[WC3][WC4]. Symbols: Q heat input in kJ/mm, T0 preheat in °C, d single plate thickness in mm,
HD weld-metal hydrogen in ml/100 g.

### 2.1 Cooling time

- Transition thickness: d_t = √[10^5 × (4300 − 4.3 T0) / (6700 − 5 T0) × Q × (1/(500 − T0) +
  1/(800 − T0))].
- Below d_t, two-dimensional flow: t8/5 = (4300 − 4.3 T0) × 10^5 × (Q² / d²) ×
  [1/(500 − T0)² − 1/(800 − T0)²] × F2.
- At or above d_t, three-dimensional flow: t8/5 = (6700 − 5 T0) × Q × [1/(500 − T0) −
  1/(800 − T0)] × F3.

These are SSAB's formulas 3.1 and 3.2 [F10] and EN 1011-2's [R36 §5.2]. WeldCalc evaluates
each parent metal at its own single plate thickness [WC2].

For this joint the plate's d_t is about 10-13 mm at 0.5-0.9 kJ/mm and room temperature
(calculation). So 3/8 in plate is in 2D flow, 1/2 in plate is in 3D at 0.5 and 0.7 kJ/mm and
2D at 0.9, and 3/4 in and thicker plate is in 3D throughout.

### 2.2 The four lines of the outer tolerance box [WC3]

| Line (WeldCalc label) | Rule | What WeldCalc says lies beyond it |
|---|---|---|
| Min heat input (blue) | Q for t8/5 = t8/5 min (5 s) | "can cause lack of fusion" with MAG, MMA, SAW, TIG |
| Max heat input (red) | Q for t8/5 = t8/5 max | "reduced mechanical properties in terms of static strength and toughness" |
| Min preheat SSAB (grey) or CET (yellow) | §2.3 | "risk of hydrogen cracks" |
| Max interpass temp. (turquoise) | 225 °C | reduced HAZ strength or toughness |

WeldCalc draws the two heat-input lines as straight lines between their values at 0 °C and
450 °C. For each metal it takes the smaller of the 2D and 3D heat inputs that give the target
t8/5. For the minimum it keeps the metal that needs more heat input; for the maximum, the one
that allows less [WC2].

The straight line is conservative against the exact curve. In 3D flow at 0.9 kJ/mm it asks for
177 °C where the exact formula gives 153 °C (calculation). The table in §3 gives both.

Minimum-heat-input line for t8/5 = 5 s with the lap joint (calculation from [WC2]; the 0 °C and
450 °C ends match the app's plotted lines [WC1]):

| Plate | Q at 0 °C | Slope, kJ/mm per °C | Q needed at 20 °C | at 100 °C | at 150 °C | at 200 °C |
|---|---|---|---|---|---|---|
| 3/8 in | 0.80 | −0.00159 | 0.77 | 0.64 | 0.56 | 0.48 |
| 1/2 in | 1.07 | −0.00217 | 1.03 | 0.85 | 0.75 | 0.64 |
| 3/4 in and over | 1.42 | −0.00295 | 1.36 | 1.13 | 0.98 | 0.83 |

### 2.3 Minimum preheat

**SSAB recommendation line** [WC2], read back from the app's plotted line [WC1]. Let T_table
be the table value for the plate thickness (§1.3), and a = 62 × (5^0.35 − HD^0.35), which is
17.8 °C at HD 3, 8.2 °C at HD 4 and 0 at HD 5.

- If T_table is room temperature: 20 °C at every heat input.
- Otherwise: T_table − a from 1.7 kJ/mm up; T_table − a + 25 from 1.0 to 1.69 kJ/mm; and
  T_table − a + 25 + 25 × (1 − Q) below 1.0 kJ/mm, reaching + 50 °C at Q = 0.

The first two steps match the brochure [W1]. The third is WeldCalc's own extension below
1.0 kJ/mm, which the brochure delegates to it. The hydrogen term is the CET formula's
62 HD^0.35 referenced to 5 ml/100 g, so an HD 5 wire gets the table value unchanged
(inference from the formula).

**CET method**, EN 1011-2, as WeldCalc states and codes it [WC4][WC2]:
T_p = 697 CET + 160 tanh(d/35) + 62 HD^0.35 + (53 CET − 32) Q − 328, with
CET = C + (Mn + Mo)/10 + (Cr + Cu)/20 + Ni/40. WeldCalc uses each metal's own thickness and
needs all six elements entered [WC1][WC2]. Its help gives the chemistry range the formula
applies to, C 0.05-0.32 % and Mn 0.5-1.9 % among others [WC4]. SSAB's help says its own
recommendations are "often lower" than the CET method's. Where they are higher, "it is very
likely that the minimum preheat temperatures according to the CET method are sufficient"
[WC4].

When an "Other" steel with chemistry is a parent metal, WeldCalc combines its CET line with
the SSAB line [WC2]. Typical CET by thickness is from SSAB's Hardox pages: Hardox 400 0.28
(8-20 mm), 0.29 (20.1-32 mm); Hardox 450 0.33 (5-9.9 mm), 0.36 (10-19.9 mm), 0.38
(20-39.9 mm); Hardox 500 0.37 (4-13 mm), 0.41 (13.1-39.9 mm) [R34-FE §4.1, P7]. The
certificate's analysis governs [W1].

### 2.4 Check against the live app

All 15 rows were built in WeldCalc 3.3.5 on 2026-12-05 with: Hardox at the row's thickness;
an "Other" A36 strip, 4.8 mm, t8/5 1-60 s, interpass 250 °C, chemistry C 0.20, Mn 0.90,
Cr 0.05, Cu 0.20, Ni 0.05, Mo 0.02 (an illustration, not a certificate); the lap joint; and
MAG/MIG at the default HD 3 [WC1]. In every row, the plotted "Min preheat SSAB", "Min heat
input" and "Max interpass temp." lines matched the calculation in §2.2 and §2.3. For example,
Hardox 500 at 31.8 mm gave 182.2 °C at 1.7 kJ/mm and above, 207.2 °C at 1.0-1.7 kJ/mm and
232.2 °C at zero heat input, which is 200 − 17.8, + 25 and + 50. The HD 4 and HD 5 values in
§3 come from the same code path but were not plotted: this session could not open the
consumable dialog where hydrogen content is set.

## 3. Results by grade and plate thickness

All results are calculations with SSAB's WeldCalc formulas and data [WC2] for a lap-joint
fillet (F2 0.67, F3 0.70), GMAW or FCAW, k = 0.8. "Min preheat" is WeldCalc's SSAB line for
an H5 wire (H4 in brackets). The t8/5 values are the exact formula at that preheat. "5 s"
and "3 s" compare with WeldCalc's minimum and the brochure's toughness warning; the maximums
of 13-24 s are met in every case (§1.3).

| Grade | Plate | Min preheat (SSAB line), 0.5 / 0.9 kJ/mm | t8/5 at 0.5 kJ/mm | t8/5 at 0.9 kJ/mm | Meets 5 s? | Preheat for 5 s at 0.9 kJ/mm: WeldCalc line (exact) | CET-method preheat, typical CET, H5, 0.5 / 0.9 kJ/mm |
|---|---|---|---|---|---|---|---|
| 400 | 3/8 | RT / RT | 2.1 s (2D) | 6.8 s (2D) | No at 0.5; yes at 0.9 | none (5 s reached at 0.77 kJ/mm, RT) | 10 / 3 °C |
| 400 | 1/2 | RT / RT | 1.9 s | 3.8 s (2D) | No; under 3 s at 0.5 | 79 °C, 174 °F (81 °C) | 23 / 16 °C |
| 400 | 3/4 | RT / RT | 1.9 s | 3.3 s | No; under 3 s at 0.5 | 177 °C, 350 °F (153 °C) | 47 / 40 °C |
| 400 | 1 | 113 °C (104) / 103 °C (94); 235 / 217 °F | 2.4 s | 4.2 s | No | 177 °C (153 °C) | 74 / 67 °C |
| 400 | 1-1/4 | 113 (104) / 103 (94) °C | 2.4 s | 4.2 s | No | 177 °C (153 °C) | 90 / 83 °C |
| 450 | 3/8 | RT / RT | 2.1 s | 6.8 s | No at 0.5; yes at 0.9 | none | 46 / 40 °C |
| 450 | 1/2 | RT / RT | 1.9 s | 3.8 s | No | 79 °C (81 °C) | 81 / 76 °C |
| 450 | 3/4 | RT / RT | 1.9 s | 3.3 s | No | 177 °C (153 °C) | 105 / 100 °C |
| 450 | 1 | 163 °C (154) / 153 °C (144); 325 / 307 °F | 2.9 s | 4.99 s | No, by 0.01 s at 0.9 | 177 °C (153 °C) | 139 / 134 °C |
| 450 | 1-1/4 | 163 (154) / 153 (144) °C | 2.9 s | 4.99 s | No, by 0.01 s at 0.9 | 177 °C (153 °C) | 155 / 150 °C |
| 500 | 3/8 | RT / RT | 2.1 s | 6.8 s | No at 0.5; yes at 0.9 | none | 75 / 70 °C |
| 500 | 1/2 | RT / RT | 1.9 s | 3.8 s | No | 79 °C (81 °C) | 88 / 83 °C |
| 500 | 3/4 | 213 °C (204) / 203 °C (194); 415 / 397 °F | 3.5 s | 6.1 s | At 0.9 only | 177 °C; SSAB line governs | 141 / 137 °C |
| 500 | 1 | 213 (204) / 203 (194) °C | 3.5 s | 6.1 s | At 0.9 only | 177 °C; SSAB line governs | 161 / 157 °C |
| 500 | 1-1/4 | 238 (229) / 228 (219) °C: **above the 225 °C maximum** | n/a at H5 | 6.7 s at 228 °C; 6.5 s at H4's 219 °C | No window at H5 | SSAB line governs | 177 / 173 °C |

Notes on the table:

- RT = room temperature, WeldCalc's 20 °C (68 °F). Remove chill and moisture as the brochure
  requires; add 25 °C in high humidity or below 5 °C [W1]. No WeldCalc input for humidity or
  ambient temperature was seen [WC1].
- "Min preheat" at 0.7 kJ/mm is the midpoint of the two values shown, since the line is
  straight there [WC2].
- For 3/8 in plate the CET method is just outside the 10 mm lower end that EN 1011-2 is
  usually quoted for. That range was not read this session.
- The CET column uses typical CET [R34-FE §4.1]. The certificate's CET can be higher or lower,
  and each 0.01 of CET moves the result about 7 °C (calculation from the formula).

### 3.1 Recommended heat-input window

This combines WeldCalc's outer tolerance box (H5, lap joint) with the strip's upper limit of
about 0.9 kJ/mm (23 kJ/in heat input, about 29 kJ/in arc energy) from R36 §5.3, which is an
inference from Lincoln's procedures. It is a calculation, not SSAB's figure: confirm each row
in WeldCalc (§4).

| Grade | Plate | Heat input (k = 0.8) | Preheat to hold | Why |
|---|---|---|---|---|
| 400, 450, 500 | 3/8 in | 0.8-0.9 kJ/mm (20-23 kJ/in) | RT, chill removed | 5 s needs 0.77 kJ/mm at 20 °C; no hydrogen preheat in SSAB's line |
| 400, 450, 500 | 1/2 in | 0.85-0.9 kJ/mm | at least 100 °C (212 °F) | 5 s needs 0.85 kJ/mm at 100 °C. The CET method with typical CET gives 76-88 °C for 450 and 500 |
| 400, 450 | 3/4, 1, 1-1/4 in | 0.85-0.9 kJ/mm | 200 °C (392 °F), held 195-220 °C | 5 s needs 0.83 kJ/mm at 200 °C on WeldCalc's line. SSAB's hydrogen line is lower (RT to 163 °C) |
| 500 | 3/4, 1 in | 0.85-0.9 kJ/mm | 205-225 °C (400-437 °F) | SSAB's line at H5 is 202.5-204 °C at 0.85-0.9 kJ/mm; interpass maximum 225 °C |
| 500 | 1-1/4 in | none below 1.0 kJ/mm at H5 | n/a | SSAB's line passes 225 °C below 1.0 kJ/mm; at H4 only 0.9 kJ/mm fits, at 219-225 °C |

**On Hardox 500 at 1-1/4 in**, three routes exist. None was tested here.

- Use the CET method with the certificate's CET. With typical CET it is 173 °C at 0.9 kJ/mm,
  and SSAB's help says CET is "very likely" sufficient where SSAB's figure is higher [WC4].
  Then the 5 s line (177 °C on WeldCalc's line) governs, giving about 180-220 °C at
  0.9 kJ/mm (calculation).
- Weld with an AWS 307 austenitic wire, which SSAB allows without hydrogen preheat on these
  grades [W1]. The 5 s lack-of-fusion line still applies, and a stainless fillet on a carbon
  strip changes the joint's qualification (inference).
- Raise the heat input above 1.0 kJ/mm, which the 3/16 in strip edge is unlikely to take
  (R36 §5.3, inference).

**What the window means in practice** (inference): SSAB's tools push this joint to the top of
the strip's range and to preheats of 175-225 °C on thick plate. The fabricator's low end,
0.5 kJ/mm, is in WeldCalc's lack-of-fusion zone on every plate. That agrees with R36 §5.3's
cold-lap concern about short-circuit transfer. A procedure qualified at 0.5-0.7 kJ/mm on
3/4 in plate or thicker would be "formally beyond" SSAB's recommendations [WC3]. The
fabricator would then have to show fusion and HAZ toughness itself: macroetch, hardness
traverse, and Charpy if the drawing calls for it.

## 4. What to enter in WeldCalc to confirm each row

Open https://weldcalc.ssab.com/ (version 3.3.5 on 2026-12-05) and use the **pWPS** tab, which
opens by default [WC1]. Entries, in the order the page asks for them:

1. **Parent metal 1**: HARDOX, then grade 400, 450 or 500. Thickness: type the plate in mm
   (9.5, 12.7, 19.1, 25.4 or 31.8) in both Min and Max. Check the dialog shows t8/5 min 5,
   t8/5 max per §1.3, interpass 225. For the CET method, open "Show Allyoing Content" (so
   spelled) and enter C, Mn, Cr, Cu, Ni and Mo from the plate's certificate.
2. **Parent metal 2**: OTHER. Name: "A36 hook strip". Thickness 4.8 mm, Min and Max. Cooling
   time t8/5 min: 1. Cooling time t8/5 max: **500**, the field's maximum [WC2], so the thin
   strip's two-dimensional t8/5 does not draw a false maximum-heat-input line (inference; §5).
   Interpass max: 250, which does not govern because the lower of the two is used [WC2]. Alloy
   content: C, Mn, Cr, Cu, Ni, Mo from the strip's mill test report. All six are required
   [WC1].
3. **Joint**: edit, then Lap joints, Square preparation (F2 0.67*, F3 0.70*), then Use.
4. **Welding method**: Add welding method, then MAG/MIG, all types. k shows 0.8. Set the
   consumable's **Max hydrogen content** to 4 for H4 or 5 for H5 wire. Left blank, WeldCalc
   uses 3 [WC2].
5. **Welding pass**: one pass. Enter current, voltage and travel speed for CV, or
   instantaneous energy or power for pulse [WC2][WC5], and the preheat. Measure pulsed input
   by IE or IP, as R36 §5.3 says.
6. **Tolerance box**: tick SSAB Recommendations, and CET Method if chemistry was entered. Read
   the Min heat input, Max heat input, Min preheat SSAB (and CET) and Max interpass lines. The
   working point must sit inside them [WC3]. Turn on the "Risk of Poor Penetration or Lack of
   Fusion" danger zone to see whether the point is below the 5 s line [WC1].

Expected readings, for a check against §3 (HD 5; WeldCalc's lines, not the exact curve):

| Row | Min preheat SSAB at 0.9 kJ/mm | Min heat input at 20 °C / at 200 °C | Max interpass |
|---|---|---|---|
| Any grade, 3/8 in | RT | 0.77 / 0.48 kJ/mm | 225 °C |
| Any grade, 1/2 in | RT | 1.03 / 0.64 kJ/mm | 225 °C |
| 400 or 450, 3/4 in | RT | 1.36 / 0.83 kJ/mm | 225 °C |
| 400, 1 or 1-1/4 in | 102.5 °C | 1.36 / 0.83 kJ/mm | 225 °C |
| 450, 1 or 1-1/4 in | 152.5 °C | 1.36 / 0.83 kJ/mm | 225 °C |
| 500, 3/4 or 1 in | 202.5 °C | 1.36 / 0.83 kJ/mm | 225 °C |
| 500, 1-1/4 in | 227.5 °C | 1.36 / 0.83 kJ/mm | 225 °C |

Units: the app's code supports metric and imperial display [WC2]. The switch (the gear icon,
by inference) was not tried. 0.5-0.9 kJ/mm is 12.7-22.9 kJ/in.

## 5. Things the method does not see

- **The strip's own t8/5.** WeldCalc applies the 2D formula to the 4.8 mm strip as if it were a
  plate on its own. At 0.9 kJ/mm that gives 27 s at room temperature (calculation). In the run
  in §2.4, a 60 s strip maximum drew the "Max heat input" line through 0.85 kJ/mm at 200 °C
  [WC1]. The strip is fused to a heat sink, so that figure is not physical (inference).
- **Combined thickness.** WeldCalc uses single plate thickness, as the brochure does [W1].
  R36 §5.1 notes that combined-thickness methods (Bisalloy) give higher preheat for fillets.
- **Weld size.** WeldCalc has no fillet-size input. It works from heat input and joint shape
  [WC1].
- **The strip's carbon.** An A36 strip at the top of its chemistry (CET about 0.37) gives
  46-54 °C by the CET method at 4.8 mm and 0.5-0.9 kJ/mm, H4-H5. At CET 0.31 it gives room
  temperature (calculation). Enter the mill test report's values.

## What this means for the fabricator

1. Use WeldCalc. It needs no account, and SSAB's printed table does not cover this joint
   [W1][WC1].
2. Plan the hook-strip fillet on Hardox at **0.85-0.9 kJ/mm**, about 21-23 kJ/in heat input or
   27-29 kJ/in arc energy, with pulsed GMAW, metal-cored or gas-shielded FCAW. 0.5-0.7 kJ/mm
   is below SSAB's 5 s line on every plate but 3/8 in. SSAB links that zone to lack of fusion
   [WC3].
3. Preheat by the table in §3.1, not by R36 §8's single-plate column. On 3/4 in and thicker
   Hardox 400 and 450, this means about 200 °C (390 °F) even where SSAB's hydrogen table says
   none. The reason is cooling time, not hydrogen. On 1/2 in, at least 100 °C (212 °F).
4. Hardox 500 at 3/4-1 in needs 205-225 °C, a tight band. Use a temperature-indicating crayon
   or contact thermometer at both ends of the range, and measure as R36 §5.1 says. Hardox 500
   at 1-1/4 in has no SSAB-table window at H5 below 1.0 kJ/mm. Run the CET method on the
   certificate, or ask SSAB TechSupport before quoting it.
5. Buy H4 wire where it helps: it lowers SSAB's line by 8 °C, and that is what makes Hardox 500
   at 1-1/4 in possible at all (calculation).
6. In WeldCalc, always enter the wire's hydrogen level, choose the lap joint, and enter the
   strip as "Other" with t8/5 max 500 s (§4).
7. Qualify one procedure per band, by test, under D1.1 (AR plate is unlisted; R35-codes §2.6).
   Include a T-joint or lap macroetch that shows root fusion into the plate at the chosen
   heat input. At the low end, a hardness traverse of the Hardox HAZ (inference).

## Not found or unverified

- **WeldCalc at HD 4 and HD 5.** The code path was read [WC2] and agrees with the HD 3 lines
  plotted for all 15 rows. The consumable dialog could not be opened in this session, so the
  H4 and H5 lines were not plotted.
- **SSAB's basis for the + 25 to + 50 °C extension below 1.0 kJ/mm.** It is in WeldCalc's code
  only. No SSAB text was found that states or explains it.
- **EN 1011-2's validity range for the CET method** (thickness, heat input). Needs the
  standard. WeldCalc's help gives only the chemistry range [WC4].
- **Whether SSAB applies the 5 s minimum to fillet welds on thick plate.** The help states it
  generally, for conventional processes [WC3]. No fillet-specific SSAB statement was found.
- **The strip's upper limit of about 0.9 kJ/mm** is R36's inference from Lincoln's tables, not
  a tested value.
- **SSAB TechSupport documents** (No. 60 and others) were not read.
- **Typical CET values** come from R34-FE's reading of SSAB's product pages on 2026-12-04 and
  were not re-read.

## Sources

**SSAB, read 2026-12-05 unless marked**

- [W1] SSAB, *Welding of Hardox wear plate*, 103-EN V4 2026 (PDF created 2026-10-30), pp. 5, 6,
  9, 10, 16, 18, 19; read 2026-12-04 for R36, re-read 2026-12-05.
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf
- [F10] SSAB, *Welding Handbook*, 2nd ed., ch. 3.3-3.4 (Table 3.2, formulas 3.1, 3.2) and
  ch. 5.3. https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf
- [WC1] SSAB, WeldCalc 3.3.5 web app, pWPS page, parent-metal, joint and welding-method dialogs
  and the tolerance-box chart, run for 15 cases. https://weldcalc.ssab.com/
- [WC2] SSAB, WeldCalc 3.3.5 application script (grade data: `minPreheat`, `t85MaxIntervall`,
  `coolingTime`; joint factors; welding methods; t8/5, CET and SSAB-preheat line functions).
  https://weldcalc.ssab.com/static/js/main.7d75bb39.js
- [WC3] SSAB, WeldCalc help, "The outer and inner tolerance boxes".
  https://weldcalc.ssab.com/?HelpOITolerancebox (also https://weldcalc.ssab.com/?HelpOutToleranceBox)
- [WC4] SSAB, WeldCalc help, "Minimizing the risk for hydrogen cracks".
  https://weldcalc.ssab.com/?HelpHydrogenRisk
- [WC5] SSAB, WeldCalc help, "The heat input". https://weldcalc.ssab.com/?HelpHeatInput
- [WC6] SSAB, *Calculators and tools*.
  https://www.ssab.com/en/support/support-and-tools/calculators-and-tools

**Earlier research, cited by file and section (read 2026-12-04)**

- R36: `hook-weld-fatigue.md`, beside this file, §5.1-5.3 and §8.
- R34-FE: /home/user/claude-code-skills/research/runs/2026-12-04-R34-fabrication-engineering.md
  §4.1 (typical CET, from [P7] SSAB Hardox product pages,
  https://www.ssab.com/en/brands-and-products/hardox/product-program/400 and /450, /500).
- R35-codes: /home/user/claude-code-skills/research/runs/2026-12-04-R35-welding-codes.md §2.6.

**Calculation**

- The script that reproduces WeldCalc's lines and the tables in §2-§3:
  /tmp/claude-0/-home-user/9994d247-3b88-572a-a387-3fa481897e43/scratchpad/hooks/calc/wc.py
