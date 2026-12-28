# Verification: R34 North American producers (2026-12-04)

Research for a small US fabricator's engineering team on abrasion-resistant plate from North American mills: grades, fabrication data and where the steel is melted. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that team's lead; the
company's own grades and answers are kept privately. The data file the text names is merged, with
the other three R34 files' data, into `2026-12-04-R34-ar-plate-data.jsonl` (307 rows; its first
key, `dataset`, names the file each row came from). The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| Algoma makes AlgoTuf heat-treated AR plate at Sault Ste. Marie from its own steelmaking ("end-to-end manufacturing process from steelmaking through to heat treatment"), and asks for preheat in oxyfuel cutting of AlgoTuf 400F from 1.5 in, 450F from 0.63 in and all AlgoTuf 500 | verified (the hardness values in the data rows were not re-read) | [Algoma, Heat-Treated Steel Plate](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Abrasion-resistant plate from North American mills: grades, fabrication data and melt origin

Research date: 2026-12-04. Every source below was read on 2026-12-04 unless marked otherwise.
[S] marks a secondary host or a distributor page. Data file:
`north-american-producers.jsonl` (66 rows, one per producer grade and thickness band, validated as
JSON Lines).

This file extends the existing R33 research (`2026-12-04-R33-forming-and-welding.md` §2.1–2.2 and
Table A; `2026-12-04-R33-international-crossref.md` §1.2; `2026-12-04-R33-machine-practice.md`
§1.9 and §3.5). It does not repeat Hardox bending, welding or cutting values already summarized
there.

## Summary

1. **Only four North American producers publish full AR fabrication data: SSAB Americas, CMC,
   Algoma and Cleveland-Cliffs.** Cliffs' data is a 2017 ArcelorMittal USA brochure, still on a
   distributor's site. Nucor publishes grade names and size ranges only: Invincia, NuHeat, and
   Brandenburg's AR400, AR450 and AR500. JSW USA, Orion Steel (former EVRAZ North America),
   Ternium Mexico and AHMSA publish no AR plate grade.
2. **"F" means formable.** ArcelorMittal USA's HARDWEAR brochure says so in plain words: low
   sulfur (0.005 % max) plus calcium treatment for inclusion shape control "enhance the cold
   forming characteristics of the steels and thus the 'F' in the grade names, for formable".
   Algoma gives the same reasons for AlgoTuf 400F and 450F. CMC sells a 500 HBW plate as
   AR500F, yet its AR550, AR600 and AR650 carry no F.
3. **AR200, AR225 and AR235 are not quenched and tempered.** SSAB, Algoma, Nucor and
   ArcelorMittal USA describe them as as-rolled carbon-manganese steel made to chemistry only,
   with hardness typical and untested unless ordered. CMC's TruWEAR AR235F is the exception: it
   is "microalloyed" lower-carbon steel, and its sheet states no heat treatment.
4. **Bend rules differ more than hardness does, and two producers label direction oppositely.**
   For 1/2 in AR400-class plate with the bend line perpendicular to rolling, the minimum inside
   radius is:

   - CMC: 2.5t to 3t.
   - Hardwear and AlgoTuf: 3t.
   - SSAB: 4t.

   CMC calls a bend line *parallel* to rolling "transverse". SSAB and Algoma use the opposite
   convention. The data file normalizes this: its "transverse" column always means bend line
   perpendicular to rolling.
5. **Melt and slab origin is not uniform.** SSAB, Nucor, Algoma and Cliffs Coatesville melt and
   cast their own slabs. The following do not, or not always:

   - JSW Baytown and Oregon Steel Mills (former EVRAZ Portland) roll purchased slab. Portland
     took 65 % of its 2013 slabs from Russia.
   - Cliffs Coatesville rolls slabs "provided by conversion customers".
   - CMC's TruWEAR plate is heat-treated at Pell City, AL and Chicora, PA from plate melted at an
     unnamed mill.
   - Hardox thicker than 3 in sold in the US cannot come from SSAB's US mills.

   Only Nucor was found to print country of melt on its certificates.

## What the letters mean

### "F" in AR400F, AR450F and AR500F

- **Cleveland-Cliffs (ArcelorMittal USA) HARDWEAR brochure, September 2017** [S host]: "The sulfur
  content is reduced to a maximum of 0.005% and the steels are calcium treated for inclusion shape
  control. These factors enhance the cold forming characteristics of the steels and thus the 'F'
  in the grade names, for formable." Thicker 400F and all other grades are quenched and tempered;
  "Thinner HARDWEAR 400F plates may be untempered."
  https://highstrengthplates.com/wp-content/uploads/2021/07/hardwear-brochure.pdf
- **Algoma**: "AlgoTuf 400F is designed for improved formability, with low levels of carbon and
  sulphur, and is treated for inclusion shape control"; it "requires less preheat than the old
  Algoma 360, which it replaces." AlgoTuf 500 has no F and Algoma says forming it "is not
  recommended". https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- **SSAB AR400F**: "a good combination of abrasion resistance, formability, and weldability";
  supplied "in the quenched and tempered or as-quenched condition". Max S 0.010 %. Data sheet
  2017-04-19.
- **CMC** uses F on AR235F, AR400F, AR450F and AR500F; its brochure chart also labels AR550F,
  AR600F and AR650F, while the grade sheets and table drop the F. No CMC page defines the F.

What it means in practice: F is a producer's claim of low C, low S and inclusion control. It
names no bend radius. Each producer's radius table, not the letter, is the rule.

### AR200, AR225 and AR235

| Producer | Grade | Condition, in the producer's words | Hardness |
|---|---|---|---|
| SSAB Americas | AR200, AR235 | "carbon-manganese steel product ... produced to a specified chemical composition only" | 185–241 / 200–280 HBW typical |
| Algoma | AR200 (coil), AR225 (plate) | "As-Rolled (No Heat Treatment Performed)", "Carbon Steel", fine grain fully killed | 210 / 218–224 HB typical, not reported unless notified |
| Nucor Tuscaloosa | "AR 180-235, BHN-Chemistry Only" | plate from coil, chemistry only | none tested |
| ArcelorMittal USA (2015 guide) [S] | AR200, AR235 | "Carbon", killed, no heat treatment listed | "~ 200 Nom." / "~ 235 Nom." |
| CMC | TruWEAR AR235F | "lower carbon alternative (mild steel) ... Through microalloying" | 235 HBW nominal, 70 ksi yield, 100 ksi tensile typical |

Their hardness comes from medium carbon (SSAB C 0.40 max; Algoma AR225 C 0.30–0.45) in the
as-rolled condition, not from quenching. That is why SSAB asks 300–400 °F preheat and E90/E100
filler. The Q&T AR400F, by contrast, takes 60 °F to 3/4 in with E70 filler.

## Producer by producer

### SSAB Americas (Mobile, AL; Montpelier, IA)

Source pages: https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels
lists AR200, AR235 and AR400F only. Data sheets (downloaded 2026-12-04): AR200 2019-09-04, AR235
2019-09-04, AR400F 2017-04-19.

**AR400F** (0.188–2.00 in [4.78–50.8 mm], 72–120 in wide, 240–600 in long)

- Hardness: 360–444 HBW, ASTM A370 Brinell "on a milled or ground surface 0.020" to 0.118"
  (0.5 - 3.0 mm) below the plate surface".
- Typical properties on 3/4 in [19 mm] plate, transverse: 0.2 % yield 150 ksi, tensile 184 ksi
  ("not guaranteed"), elongation in 2 in 23 %, longitudinal CVN 25 ft-lb at −40 °F.
- Chemistry, ladle, % max:

  | C | Mn | P | S | Si | Ni | Cr | Mo | B |
  |---|---|---|---|---|---|---|---|---|
  | 0.18 | 1.70 | 0.025 | 0.010 | 0.80 | 0.50 | 1.00 | 0.50 | 0.005 |

- Typical CEV: 0.43 (0.188–0.750 in), 0.48 (0.751–1.249 in), 0.58 (1.250–2.00 in). CET is
  not published.
- Tolerances: thickness, width and length per ASTM A6; "Flatness tolerance ½ ASTM A6."
- Bending:

  | Thickness | R, bend axis perpendicular to rolling | R, parallel | W (both) |
  |---|---|---|---|
  | 0.1875–0.75 in [4.8–19 mm] | 4.0t | 5.0t | 14t |
  | >0.75–2.00 in [>19–50.8 mm] | 5.0t | 6.0t | 16t |

  Grind shear burrs, thermal-cut HAZ, and sharp corners of gas-cut or punched holes on or near
  the bend axis before forming.
- Welding: weld-deposit hydrogen 5 ml/100 g max. Minimum preheat and interpass for SMAW, GMAW,
  SAW and FCAW alike: 60 °F [15 °C] up to 3/4 in; 210 °F [100 °C] over 3/4 to 1.25 in; 300 °F
  [150 °C] over 1.25 to 2.00 in. Consumables: E7015-X, E7016-X, E7018-X; ER70S-X;
  F7XX-EXXX-XX; E7XTX-X.
- Not published: cutting preheat, machining data and a maximum service temperature.

**AR200 and AR235** (full bend and preheat tables in the data file)

- Chemistry max: C 0.40, Mn 1.50, P 0.025, S 0.010, Si 0.35. AR235 adds V 0.060.
- Typical CET/CEV: 0.50/0.60 for AR200 and 0.52/0.65 for AR235.
- Forms: mill plate 0.500–1.250 in (AR200) or 0.500–0.750 in (AR235); temper-leveled plate
  0.100–0.500 in (AR200) or 0.188–0.500 in (AR235); coil.
- Flatness: ASTM A6 standard below 0.500 in and half-standard above, for mill plate; half-standard
  or better for temper-leveled plate.
- Bending, perpendicular/parallel: R 3t/4.5t and W 10t/12t at 0.188–0.250 in; R 4t/6t and W
  11t/15t at >0.250–0.500 in; R 8t/10t and W 20t/22t above 0.500 in. Cold form at 68 °F (20 °C)
  minimum.
- Welding: preheat 300 °F [150 °C] at 0.188–0.500 in and 400 °F [200 °C; 205 °C on the AR235
  sheet] above. Filler: E10018/E9018 (AR235: E100XX/E90XX), ER90S-X, F9X-EXXX, E9XT X.
  "Slow-cooling after welding and a post-weld heat treatment at 1100°F (595°C) are suggested to
  minimize cold cracking."
- Cutting: "The hardened, heat-affected zones adjacent to the cut surfaces should be removed
  before any subsequent forming or welding operation."

### Hardox sold in the US (SSAB)

US data sheets: Hardox 400 "151us" 2023-08-15, Hardox 450 "168us" 2024-10-09, Hardox 500 "152us"
2023-08-16, from https://www.ssab.com/en-us/brands-and-products/hardox/product-program/400 (and
/450, /500). Hardness is per EN ISO 6506-1 on a milled surface 0.019–0.118 in below the surface,
with core hardness at least 90 % of the minimum.

| Grade | Plate thickness, in | HBW | Typical yield, ksi | Typical CVN, longitudinal | Bend class |
|---|---|---|---|---|---|
| Hardox 400 | 0.157–5.118 | 370–430 | 159 | 33 ft-lb at −40 °F | D |
| Hardox 450 | 0.126–3.150 / 3.151–4.055 / 4.056–6.299 | 425–475 / 410–475 / 390–475 | 181 | 37 ft-lb at −40 °F | E |
| Hardox 500 | 0.157–1.260 / 1.264–4.055 | 470–530 / 450–540 | 203 | 27 ft-lb at −40 °F | F |

Tolerances, chemistry and typical CET/CEV by band are in the data file. On every sheet,
properties "cannot be retained after exposure to temperatures in excess of 482ºF".

**Made in the US?**

- SSAB: Mobile "now produces a full spectrum of Hardox and Strenx grades" and is "qualified to
  produce the full range" (news 2017-03-06,
  https://www.ssab.com/en/news/2017/03/the-beast-and-the-beauty-in-the-us).
- SSAB's US mills roll plate only 3/16–3 in (*North American Plate Mills* brochure,
  https://www.ssab.com/-/media/files/en/americas/north-american-plate-mills_web.pdf, read through
  a search index; no date shown).
- So Hardox 400 to 5.118 in and Hardox 450 to 6.299 in cannot be wholly US-made above 3 in
  (inference).
- The US data sheets name no mill.

### Nucor

Sources: https://nucor.com/products/plate/ and https://nucor.com/products/invincia/. No AR data
sheet was found on the page or in Nucor's Document Hub (https://nucor.com/?p=5634).

- **Invincia** "is abrasion-resistant steel plate optimized for long-term wear, offered in 400,
  450 and 500 Brinell". It comes "in thicknesses from 3/16" through 6", widths from 72" through
  170" and lengths up to 580"".
  - **Conflict:** the Invincia page says "Quenched and tempered steel plate". The plate page says
    "quenched –and self-tempered (QST) steel plate". Ask Nucor which applies.
  - No hardness range, chemistry, bend, weld or toughness figures are published.
- **NuHeat 400F/450F/500F/550F** are listed under Hertford's quench-and-temper capability, at
  0.1875–0.3125 in on the thin-plate line and 0.375–2 in on the main line. The FAQ on the same
  page lists only "NuHeat 400, NuHeat 450 and NuHeat 500". No data sheet was found.
- **Brandenburg**: the Q&T line covers 3/16–12 in, 60–168 in wide and 120–580 in long. Its grade
  list includes "AR400, AR450, AR500". No data sheet was found.
- **Tuscaloosa**: cut-to-length plate (plate from coil), 0.1875–1.00 in, lists "AR 180-235,
  BHN-Chemistry Only".
- **Astralloy** (Birmingham, AL; "a wholly-owned subsidiary of Nucor Corporation" in its 2013
  guide) sold AstraWear 400F, 450F and 500F. These are "water quenched and tempered", 360–444,
  430–480 and 470–530 BHN.
  - Source: the 2013 Product Guide on secondary hosts [S] (copy of the Astralloy 2013 guide on a document-sharing site, read but not linked;
    https://danco.co/wp-content/uploads/2019/07/Astralloy-Aceros-antidesgaste.pdf).
  - Bending, AstraWear 500F under 0.8 in: Ri 7t perpendicular and 9t parallel to grain; V-die 18t
    and 22t.
  - Cutting: no preheat at 0.16–1.6 in when the plate is at 60 °F or warmer.
  - Hot forming: "unsuitable for thermo-forming at temperatures above 392°F".
  - Machining: HSS-cobalt drilling tables, for example AstraWear 400F drilling at 20–40 ft/min.
  - The guide's welding text cites French AFNOR NF A81 consumable standards. That suggests it was
    adapted from a European producer's data. The producing mill is not named.
  - Current availability: not found.

### CMC Impact Metals (TruWEAR)

Sources: https://www.cmc.com/steel-products/impact-metals/truwear/ar400-plate (and /ar235-plate,
/ar450-plate, /ar500-plate, /ar550-plate, /ar600-plate, /ar650-plate, /ar400-flat-bar). Each page
carries a QMS number and revision: AR400F TD-CUS-415, AR450F TD-CUS-416, AR500F TD-CUS-414 and
the rest are dated 10/01/2023, except AR235F (TD-CUS-433, 12/14/2021). Brochure:
https://www.cmc.com/getContentAsset/59035733-3f7a-4155-9bdd-e74ac103dd4f/64579c50-7141-44a5-b6da-7e26dfd83189/TruWear_Overview_Brochure.pdf?language=en

**Common to all plate grades:**

- Size: up to 0.500 in thick, 60 in wide, 288 in long (144 in for AR600 and AR650).
- Thickness tolerance: "+/- 0.012” to nominal thickness".
- Flatness: "1/2 of ASTM A6, Table 14", and TruFLAT "1/4 ASTM A6 for 0.300” and thinner".
- Hardness: "Hardness tested on each plate, but not reported. 90% through hardness". The test
  reports, however, include "Brinell hardness value".
- Welding: "low hydrogen conditions", with no preheat figures.
- Heating limit: "must not exceed 400° F" for AR400F through AR550, and 300 °F for AR600 and
  AR650.
- No cutting or machining data is published.

| Grade | HBW | Typical yield / tensile, ksi | Typical CVN at −40 °F, long. / trans. | Chemistry max C / Mn / Cr / Ni / Mo | CEV / CET typ. |
|---|---|---|---|---|---|
| AR235F | 235 nominal | 70 / 100 | not published | see note | 0.58 / 0.40 (as printed) |
| AR400F | 370–430 | 175 / 190 | 37 / 25 ft-lb | 0.24 / 1.60 / 0.65 / 0.45 / 0.30 | 0.58 / 0.40 |
| AR450F | 425–475 | 181 / 215 | 37 / 25 ft-lb (20 ft-lb min long.) | same as AR400F | 0.58 / 0.40 |
| AR500F | 470–535 | 220 / 235 | 28 / 22 ft-lb | 0.33 / 1.20 / 0.70 / 0.80 / 0.45 | 0.61 / 0.42 |
| AR550 | 525–570 | 220 / 265 | 23 / 18 ft-lb | 0.35 / 1.20 / 0.75 / 0.80 / 0.55 | 0.67 / 0.48 |
| AR600 | 570–650 | 220 / 265 (as printed) | 23 / 18 ft-lb (as printed) | 0.47 / 1.00 / 0.70 / 2.50 / 0.50 | 0.84 / – |
| AR650 | 625–700 | 240 / 314 | 10 ft-lb | 0.51 / 1.00 / 0.70 / 2.50 / 0.87 | 1.00 / – |

**Bending.** CMC: "Transverse radius is the bend line parallel to rolling direction." In SSAB's
terms, CMC's "longitudinal" is the easy direction.

| Grade | Thickness | Bend line ⟂ rolling (CMC "longitudinal") | Bend line ∥ rolling (CMC "transverse") |
|---|---|---|---|
| AR235F | not stated | not stated | 2T |
| AR400F | ≤0.315 in / >0.315–0.500 in | 2.5T / 3T | 3T / 3.5T |
| AR450F | ≤0.315 in / >0.315–0.500 in | 3T / 3.5T | 3.5T / 4T |
| AR500F | ≤0.250 in | 3.5T | 4T ("larger" when thicker) |
| AR550 | ≤0.250 in / thicker | 4T / – | 4T / 6T |
| AR600, AR650 | – | "Please inquire" | "Please inquire" |

**Errors on CMC's own sheets, to raise with CMC before relying on them:**

- The AR235F chemistry row reads Si 0.015 and Cu 0.34, which looks like a column shift.
- AR235F's CEV/CET/CEq are identical to AR400F's.
- The AR600 sheet says "(aim 550 HBW)" and repeats the AR550 strength and Charpy values, while
  the brochure gives 290 ksi tensile and 10 ft-lb.
- AR550 CEV is 0.70 in the brochure and 0.67 on the sheet.

**AR400 flat bar**: 0.250–1 in × 2–10 in, 360–440 HBW, CEV 0.61–0.64. Welding: avoid "Excessive
preheating (>350 °F)" and avoid "Slow cooling rates".

### Cleveland-Cliffs (former ArcelorMittal USA plate)

- Cliffs' 2025 *Plate Products & Prices* lists HARDWEAR® among its "ACTIVE PLATE PRODUCT
  TRADEMARKS" (effective 02/13/2025).
  https://d1io3yog0oux5.cloudfront.net/_f6b1442df1e98e4e24f1e1ffeafb1310/clevelandcliffs/files/pages/clevelandcliffs/db/1184/description/2025+Documents/CLF_Pricebook_PlatePrice_2025.pdf
- No Cliffs-hosted HARDWEAR data sheet was found. The only technical source is the ArcelorMittal
  USA brochure of September 2017 [S host]. Its figures:
  - Thickness: 400F, 450F and 500F 1/8–3 in (3–76 mm); 550F to 3/8 in.
  - Chemistry max: S .005 for all grades, B .0005/.005.

    | Grade | C | Mn | Si | Ni | Mo | Cr |
    |---|---|---|---|---|---|---|
    | 400F | .12/.16 | 1.55 | .35/.55 | 1.00 | .55 | .55 |
    | 450F | .20/.25 | 1.35 | .35/.55 | 1.00 | .65 | .55 |
    | 500F | .25/.31 | 0.95 | .35/.55 | 1.00 | .65 | .75 |
    | 550F | .31/.36 | 0.95 | .35/.55 | 1.00 | .65 | .75 |

  - Hardness: 360–444, 429–495, 460–544 and 510–590 HB, specified as "minimum surface hardness".
  - Mean CE over heats to 1 in: 0.47 (400F) and 0.56 (500F).
  - Typical transverse yield/tensile/elongation (1 in gauge): 400F 140.3/180.3 ksi/14.8 %;
    500F 187.2/247.7 ksi/11.1 %.
  - Bending, single stroke to 90° ("Bend Transverse to Rolling Direction" / "Bend Parallel"):
    - 400F, 1/8–3/4 in: R/t 3 and W/t 13.5 / R/t 4 and W/t 14.5.
    - 450F, 1/8–3/4 in: R/t 4 and W/t 14 / R/t 5 and W/t 15.
    - 500F, 1/8–1/2 in: R/t 6 and W/t 16 both ways.
    - 550F, 1/8–3/8 in: R/t 8 and W/t 20 / R/t 10 and W/t 20.
    - Forming is based on shop temperatures over +60 °F. Press load: P = 150·t²·L/W (400F) and
      200·t²·L/W (500F).
  - Thermal cutting: plate at least +60 °F. Preheat 300 °F for 400F and 450F over 2 in, and for
    500F over 1 in.
  - Welding preheat: by combined thickness and heat input (SMAW, E7018). 60 °F for 400F up to
    2-1/2 in combined. 500F needs 200–400 °F. GMAW with ER70S-3 may drop 50 °F. "Maximum preheat
    and interpass temperatures should be 400°F". Pre- or post-weld heat treatment above 400 °F
    is not to be applied.
  - Machining: milling at 45 % (400F) and 35 % (500F) of A572-50 speeds. Drilling, 0.4/0.8/1.2 in
    drills: 400F 250–450 rpm; 450F 200–300 rpm; 500F 150–250 rpm. 550F needs carbide.
- The 2015–2016 ArcelorMittal USA Plate Steel Specification Guide [S]
  (copy of a plate steel specification guide on a document-sharing site, read but not linked) also lists:
  - AR200 and AR235 (carbon, as-rolled, to 1 in).
  - MITTAL 400/450/500 (">3 to 4" in; 360/444, 429/495, 460/544 HB).
  - MITTAL 550 (">3/8 to 4" in; 514/600 HB).
  - T-1 abrasion-resistant grades 321/340/360 HB minimum.

  Their current availability under Cliffs was not confirmed.

### Algoma Steel (Sault Ste. Marie, Ontario)

Sources: *Heat-Treated Steel Plate* brochure (PDF created 2025-09-16),
https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf. Plate Grades
(December 12, 2024) lists "Algoma AR225, Algotuf 400F, Algotuf 450F, Algotuf 500". The web page
adds AlgoWear 400, for which no data was found.

**Common to the AlgoTuf grades:**

- Quench: "rapidly quenched by water sprayed under high pressure over the full top and bottom
  surface ... at over 40,000 gallons per minute"; "virtually scale-free".
- Hardness is tested "after the removal of 0.035"-0.075" (0.9mm-1.9mm) from the plate surface",
  per heat, per 40 tons, per ±0.591 in.
- Flatness: "Nearly all grades ... supplied to 1/2 ASTM A6 flatness tolerances."
- Tested to CSA G40.20/G40.21 and/or ASTM A6.
- Width to 154 in (0.875–1.75 in thick); length to 960 in.

| Grade | Thickness | HBW | Typ. tensile / yield / elong. (transverse) | Typ. CVNL at −40 °F | Bend, axis transverse to rolling (parallel) | Hot-form / stress-relief limit |
|---|---|---|---|---|---|---|
| AlgoTuf 400F | 0.188–2.75 in (5–70 mm) | 360–440; may soften in the core at ≥2.25 in | 175 ksi / 145 ksi / 15 % | 35 ft-lb (47 J) ≤1.0 in; 15 ft-lb (20 J) above | 3t (4t) to 0.787 in; 6t above | ~480 °F (250 °C) ~10 min, only over 1 in |
| AlgoTuf 450F | 0.188–2.5 in (5–65 mm) | 410–477 to 0.787 in; 420–477 to <2.25 in | 200 ksi / NA / 14 % | 30 ft-lb (40 J) ≤0.787 in; 15 ft-lb above | 6t to 0.787 in; 8t above | ~480 °F ~10 min, only over 0.787 in |
| AlgoTuf 500 | 0.236–1.25 in (6–31.75 mm) | 477–545 | 225 ksi / NA / 14 % | 20 ft-lb (27 J) | "not recommended"; if essential ≥10t to 0.787 in | ~350 °F (175 °C) ~20 min |

- **Chemistry, heat analysis, % max:**
  - AlgoTuf 400F: C 0.17, 0.17, 0.20 and 0.26 across its four bands; Mn 1.50; Si 0.45; Cr up to
    0.60; Mo up to 0.45; B 0.003.
  - AlgoTuf 450F: C 0.21, 0.23 and 0.26.
  - AlgoTuf 500: C 0.33, Cr 0.70, Ni 0.70, Mo 0.35.
- **Dearden-O'Neill CE, aim and maximum:**
  - 400F: 0.38/0.43, 0.41/0.46, 0.49/0.55 and 0.57/0.63 by band.
  - 450F: 0.44/0.49, 0.48/0.53 and 0.57/0.63.
  - 500: 0.61/0.66.
- **Preheat and interpass** (SMAW E7018, H8, by combined thickness t1+t2+t3, low restraint / high
  restraint):
  - 400F: none / 120 °F (50 °C) to 2.25 in; 255 °F (125 °C) / 300 °F (150 °C) above.
  - 450F: none / none to 0.75 in; none / 210 °F to 1.50 in; 210 °F / 255 °F to 2.25 in;
    300 °F / 350 °F to 3 in; 300 °F / 300 °F above.
  - 500: 120 °F / 255 °F to 0.75 in; 210 °F / 400 °F to 1.50 in; 255 °F / 400 °F to 2.25 in;
    300 °F / 400 °F above.
  - GMAW is 50 °F (28 °C) lower. No electroslag or electrogas.
- **Thermal cutting:** at least room temperature. Preheat 210 °F (100 °C) for 400F at 1.5 in
  (38 mm) and up, 450F at 0.63 in (16 mm) and up, and all AlgoTuf 500. "Plasma-arc cutting is
  ideal". Grind or machine the hardened edge before forming, dynamic loading or restrained
  welding. AlgoTuf grades are not to be sheared or punched.
- **Machining:**
  - Milling, HSS-cobalt / carbide: 400F speed 30 / 250–450 (unit not printed on the table) with
    feed 0.004 / 0.004–0.014 in/tooth; 450F speed 15; 500 carbide 130–150.
  - Drilling, HSS-cobalt surface speed: 25 ft/min (400F) and 15 ft/min (450F).
  - AlgoTuf 500 "is rarely machined".
- **AR200 coil and AR225 plate** (December 12, 2024):
  - As-rolled carbon steel. AR200 C 0.30–0.41, Mn 1.00–1.50; AR225 C 0.30–0.45, Mn 1.10–1.65.
  - Typical CE: 0.57 and 0.63.
  - Gas-cut with the surface preheated to 260 °C (500 °F).
  - AR225 welding: E90XX/E100XX, weld-metal V ≤0.05 %, preheat 300 °F to 0.5 in and 400 °F
    above.
  - Cold form above 20 °C (68 °F), or hot form at 815 °C (1,500 °F).

### JSW Steel USA, Orion Steel (former EVRAZ North America), Ternium, AHMSA

- **JSW USA Baytown**: the Plate Product List (rev. 4.30.2024) has no AR grade.
  https://jswsteel.us/wp-content/uploads/2024/04/Plate-grade-product-list-FINAL-4.30.2024.pdf
- **Orion Steel**: EVRAZ North America's sites now trade as Oregon Steel Mills (Portland) and
  InterPro Pipe and Steel (Regina), under Orion Steel (https://www.orionsteel.com/).
  - Oregon Steel Mills offers "Discrete Plate: as-rolled, Q&T, normalized, armor", 0.187–8 in,
    "over 500 grades", but publishes no AR grade (https://www.oregonsteelmills.com/).
  - InterPro lists OCTG, line pipe and hot-rolled coil (https://www.interprosteel.com/).
- **Ternium Mexico**: the hot-rolled sheet runs 1.5–15.875 mm, with no AR grade
  (https://mx.ternium.com/media/zoblotg1/ficha-tecnica-rolado-caliente.pdf). Ternium Argentina
  launched a 550 HB "Solución Antidesgaste" in 2024; it is South American.
- **AHMSA**: idled and in bankruptcy proceedings. Creditors were inspecting the plant in late 2026
  [S: https://www.steelorbis.com/steel-news/latest-news/ahmsa-creditors-evaluate-financing-and-restart-plan-for-idled-steel-operations-1492834.htm].

## Cross-producer comparison (AR400 class, 1/2 in plate)

| | SSAB AR400F | CMC AR400F | HARDWEAR 400F | AlgoTuf 400F | Hardox 400 |
|---|---|---|---|---|---|
| HBW | 360–444 | 370–430 | 360–444 | 360–440 | 370–430 |
| Measured | 0.5–3.0 mm below surface | "surface", not reported | surface | after removing 0.9–1.9 mm | 0.5–3 mm below surface (0.019–0.118 in) |
| C max | 0.18 | 0.24 | 0.16 | 0.17 | 0.32 |
| R/t, bend line ⟂ rolling / ∥ | 4.0 / 5.0 | 3 / 3.5 | 3 / 4 | 3 / 4 | class D (see R33 Table A) |
| W/t | 14 | not published | 13.5 / 14.5 | not published | see R33 Table A |
| Weld preheat at 1/2 in | 60 °F | none published | 60 °F (combined ≤2-1/2 in) | none to combined 2.25 in (low restraint) | see R33 §3.2 |
| Heat limit | not published | 400 °F | 400 °F | 480 °F only over 1 in | 482 °F |

## Melt and slab origin

For a buyer who wants steel melted and cast in North America, the table gives, for each mill,
where its plate is melted and cast, where the slab comes from, and whether its certificates show
the country of melt.

| Producer and mill | Melt and cast | Slab source | Country of melt on certificate | Source |
|---|---|---|---|---|
| SSAB Americas: Mobile, AL and Montpelier, IA | Own EAF ("Scrap-based steel production in electric arc furnace"), own continuous slab caster, Steckel mill; Q&T at Mobile | Own melt shop | Not found | https://www.ssab.com/en/company/about-ssab/business-areas/main-production-sites ; North American Plate Mills brochure |
| SSAB Hardox (US data sheets) | Mobile, AL, or an SSAB Nordic mill: the sheet does not say | Own melt shops (Nordic mills are blast furnace based, SSAB Annual Report 2014) | Not found | Hardox data sheets; SSAB news 2017-03-06 |
| Nucor: Brandenburg KY, Hertford County (Cofield) NC, Tuscaloosa AL | "three domestic electric arc furnace (EAF) plate steel mills"; Invincia "melted and manufactured in the USA" | Own melt shops | **Yes.** A Tuscaloosa certificate marks heats "melted and Manufactured in the U.S.A." [S sample: https://supstlmtr.com/PO/P0251892/892_5639142499.pdf]. Other Nucor mills print "Melt Country of Origin" | https://nucor.com/products/plate/ |
| Astralloy (Nucor subsidiary, 2013) | Not stated | Not stated; the guide may adapt a European producer's data | Not found | 2013 guide [S] |
| CMC Impact Metals: Pell City AL and Chicora PA heat-treat plants | "Melted and manufactured in the United States", mill not named | Heat treater. Impact Metals "works closely with our Alabama mini mill and other steel mills" (10-K, FY2019). CMC rolls no wide plate itself, so the plate comes from another US mill (inference) | Not stated on spec sheets | https://www.cmc.com/steel-products/impact-metals/truwear ; https://www.sec.gov/Archives/edgar/data/22444/000002244419000042/cmc-8312019x10xk.htm |
| Cleveland-Cliffs: Coatesville PA | Own EAF, bottom-poured ingot and slab caster | Own melt shop. **FLAG:** also rolls "slabs provided by conversion customers" | Not found | https://www.clevelandcliffs.com/operations/steelmaking/coatesville ; Coatesville fact sheet (11.2026) |
| Cleveland-Cliffs: Burns Harbor IN plate | Integrated BF/BOF (Burns Harbor 5.1 Mt) | Cliffs slabs. The 2015 guide named Burns Harbor, Indiana Harbor, Cleveland and Riverdale melt shops; Riverdale and Conshohocken were closed in 2025 | Not found | Cliffs 2025 annual report; 2015 guide [S] |
| Algoma: Sault Ste. Marie ON (Canada) | Own EAF since 2025-07; all liquid steel from EAF since shortly after 2025-12-31; blast furnace No. 7 halted 2026-01-18 | Own melt shop | Not found | https://ir.algoma.com/static-files/50204b0e-fd80-4758-a114-7acfe4d9985a |
| JSW USA: Baytown TX plate mill | No melt shop at Baytown; EAF at Mingo Junction OH | **FLAG: purchased slab.** "Slab Procurement for the Baytown operations"; the 2024 plan to insource "American-made steel slabs" from Mingo Junction. Slab countries not stated in sources read. No AR grade | Not found | https://jswsteel.us/baytown/ ; https://jswsteel.us/wp-content/uploads/2024/06/JSW-USA-SelectUSA2024-Press-Release-6.24.2024-1.pdf |
| Oregon Steel Mills (former EVRAZ Portland) | No melt shop since 2003 | **FLAG: purchased slab.** 2013: 65 % from NTMK (Russia), 32 % third parties, 3 % EVRAZ Regina. Today "Rolling slab from Electric Arc Furnace (EAF) technology", mill unnamed. No AR grade | Not found | https://www.sec.gov/Archives/edgar/data/1618717/000119312514425477/d786505df1a.htm ; https://www.oregon.gov/deq/aq/Documents/haze-EVRAZ-FFA.pdf |
| InterPro (former EVRAZ Regina) SK | Two EAFs, ladle furnace, slab caster, Steckel mill | Own melt shop | Not found | EVRAZ Annual Report 2021 |

**Plate mills known to roll purchased or imported slab:**

- JSW Baytown.
- Oregon Steel Mills (historically Russian slab).
- Cliffs Coatesville, for conversion customers.

Neither JSW Baytown nor Oregon Steel Mills publishes an AR grade, so the risk falls mainly on
generic "AR400" or "AR500" plate a distributor sources from them. CMC TruWEAR's plate mill is
unnamed.

**What to put on a purchase order:**

- Name the producing mill.
- Require "melted and manufactured in [USA/Canada]" on the mill certificate.
- Reject any certificate that shows only the rolling or heat-treating plant.

## Not found or unverified

- Hardness ranges, chemistry, bend, weld and cutting data for Nucor Invincia, NuHeat and
  Brandenburg AR grades.
- Whether Invincia is Q&T or QST: Nucor's two pages disagree.
- A current Cliffs-hosted HARDWEAR data sheet, and current HARDWEAR production sites after the
  2025 Conshohocken closure.
- Data for Algoma AlgoWear 400.
- CET for SSAB AR400F.
- Thermal-cutting preheat for SSAB AR400F and CMC grades.
- Machining data for SSAB and CMC.
- A maximum service temperature for SSAB AR200, AR235 and AR400F.
- Die-opening (W/t) figures from CMC and Algoma.
- Which SSAB US mill rolls each commercial AR grade.
- Whether SSAB, CMC, Cliffs, Algoma or JSW print country of melt on certificates.
- JSW Baytown's slab countries.
- Oregon Steel Mills' current slab sources.
- The producing mill and current availability of Astralloy AstraWear.
- Any AR grade from Ternium Mexico or AHMSA.
- The SSAB North American Plate Mills brochure was read through a search index: its host,
  websitecdn.ssab.com, could not be reached from this session.

## Method notes

- Metric thicknesses in the data file are the producer's where given; otherwise converted at
  25.4 mm/in.
- Bend columns are normalized: "transverse" means bend line perpendicular to rolling direction.
  Each row's note restates the producer's own wording.
- Values in quotation marks are quoted verbatim. Units are as printed.
