# Verification: R34 fabrication engineering (2026-12-04)

Research for a small US fabricator's engineering team on forming, rolling, machining, cutting and welding abrasion-resistant plate, by grade and thickness. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that team's lead; the
company's own grades and answers are kept privately. The data file the text names is merged, with
the other three R34 files' data, into `2026-12-04-R34-ar-plate-data.jsonl` (307 rows; its first
key, `dataset`, names the file each row came from). The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| Hardox 400 plate bends to R/t 3.0 across and 4.0 along the rolling direction at 8 to under 20 mm, die opening 14t, and 4.0 / 5.0 / 16t at 20 to under 50 mm; the Hardox 450, 500 and 500 Tuf rows match too | verified, in both the bending brochure and the guarantee | [SSAB, Bending of Hardox wear plate (105, v3, 2024)](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf), [SSAB, Hardox Guarantees (155, v5, 2026)](https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf) |
| Hardox 400 plate under 8 mm bends to R/t 2.5 / 3.0 | partly: that is the 2026 guarantee (class D); the 2024 bending brochure recommends 3.0 / 3.5. The two rows carry both in their notes | as above |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# AR plate fabrication engineering, by grade class and thickness band

Research run of 2026-12-04, for a US fabricator that cuts, forms, rolls, welds and machines
abrasion-resistant (AR) plate 3/16 in to 5 in (4.8 mm to 127 mm) thick. It extends, and does not
repeat, three earlier runs of the same date in `claude-code-skills/research/runs/`:
`2026-12-04-R33-forming-and-welding.md` (cited here as **R33-FW**),
`2026-12-04-R33-machine-practice.md` (**R33-MP**) and
`2026-12-04-R33-international-crossref.md` (**R33-XR**). Where this run confirms one of their
figures it says so in a word; where it corrects or adds, it gives the new source.

The machine-readable companion is `fabrication.jsonl` beside this file: 83 rows, one per producer
grade and thickness band, with the forming, cutting, welding and machining fields filled from the
sources below.

Every source was read on 2026-12-04. Source IDs in square brackets point to the list at the end,
which gives each URL and the document's own date or revision. **[S]** marks a secondary source:
a distributor, a third-party host of a producer's file, or independent research. **[chart]** marks
a value read from a colored chart rather than a printed number; its thickness boundary can be off
by one chart column. **Derived** marks arithmetic done here, not a producer's figure.

## Contents

- [One-page summary](#one-page-summary)
- [Conventions used in every table](#conventions-used-in-every-table)
- [1. Press-brake forming](#1-press-brake-forming)
- [2. Plate rolling](#2-plate-rolling)
- [3. Cutting: oxyfuel, plasma, laser, waterjet](#3-cutting-oxyfuel-plasma-laser-waterjet)
- [4. Welding](#4-welding)
- [5. Machining](#5-machining)
- [6. Heat limits](#6-heat-limits)
- [7. Hardness testing and the mill certificate](#7-hardness-testing-and-the-mill-certificate)
- [8. What a shop like this should adopt](#8-what-a-shop-like-this-should-adopt)
- [9. Discrepancies and errors found in producers' documents](#9-discrepancies-and-errors-found-in-producers-documents)
- [10. Not found](#10-not-found)
- [Sources](#sources)

## One-page summary

- **The same "400" asks for different radii.** For 1/2 in plate with the bend line perpendicular
  to rolling, the minimum punch radius is 3.0t for Hardox 400, CMC TruWEAR AR400F, DILLIDUR 400,
  BISALLOY Wear 400 (12 mm) and NUHEAT 400F, 3.5t for JFE EVERHARD-C400 and 4.0t for SSAB Americas
  AR400F; below 5/16 in it drops to 2.5t (Hardox 400, CMC). The shop's bend standard has to be
  written per brand, or to the largest value of the brands it accepts. AR500 spreads wider: 3.5t
  (Hardox 500 and CMC AR500F, thin plate) to 7t (DILLIDUR 500).
- **Every producer that publishes a forming limit also publishes a heat limit, and all of them are
  low.** Q&T AR plate keeps its hardness only below 150 °C to 250 °C (302 °F to 482 °F), depending
  on the producer: Hardox, XAR, perdur, DILLIDUR 400 and BISALLOY Wear 250 °C (482 °F); CMC
  400 °F (204 °C); JFE 200 °C (392 °F); DILLIDUR 450 to 550 200 °C, DILLIDUR 600 180 °C (356 °F);
  Hardox 600 sheet 150 °C (302 °F). Hot forming, flame straightening, stress relief and hot-dip
  galvanizing (bath about 445 °C to 460 °C, 833 °F to 860 °F [S1]) all exceed every limit.
  Only the as-rolled AR200 and AR235 tolerate heat: SSAB suggests a 1100 °F (595 °C) post-weld
  heat treatment for them [P11].
- **Two incompatible preheat methods are in use, and they give different answers for the same
  joint.** SSAB, SSAB Americas, Dillinger and JFE key preheat to the single plate thickness;
  Bisalloy keys it to the combined thickness t1 + t2 + t3. For a 1/2 in AR400 liner fillet-welded
  to 1 in A36, the single-thickness rule gives no preheat on the AR side (A36 itself needs 50 °F
  under D1.1), while Bisalloy's combined-thickness table gives 125 °C (257 °F) for its own Wear
  400 (worked in §4.4). Use the method of the brand on the joint; never mix the two.
- **Delayed edge cracking from oxyfuel cutting is the controlling cutting risk from about 1-1/2 in
  up.** SSAB charts it (Hardox 400 highly sensitive from 70 mm, 2.76 in; Hardox 500 from 50 mm,
  1.97 in; Hardox 600 from 40 mm, 1.57 in) and every producer gives an oxyfuel preheat, postheat or
  slow-speed table (§3.3). Plasma with air or nitrogen and laser need no preheat; preheating them
  harms the edge [P4] [P20].
- **Small parts and screen plates are a special case.** Oxyfuel cuts closer than 200 mm (7.9 in)
  on 30 mm (1.18 in) and thicker plate can soften the whole part (SSAB, Dillinger). Dillinger
  names "screen plates, lamellae" and says to cool them rather than preheat them; SSAB recommends
  waterjet first, then laser or plasma [P4] [P20].

## Conventions used in every table

- **Bend direction.** Producers use "transverse" in opposite senses. In this report and in
  `fabrication.jsonl`, **perpendicular (perp.)** means the bend line is perpendicular to the
  rolling direction, the easier direction, and **parallel (par.)** means the bend line runs along
  the rolling direction. How each producer words it:

  | Producer | Producer's term for the easy direction | Producer's term for the hard direction |
  |---|---|---|
  | SSAB (Hardox) | "Transverse to rolling direction" (Fig. 1 shows the bend line across the rolling direction) [P1] | "Along rolling direction" |
  | SSAB Americas | "Bend Axis Perpendicular to Rolling Direction" [P11] | "Bend Axis Parallel to Rolling Direction" |
  | CMC | "Longitudinal" (CMC: "Transverse radius is the bend line parallel to rolling direction") [P12] | "Transverse" |
  | Nucor (NuHeat) | "bend line transverse to the rolling direction" [P14] | "bend line that is parallel" |
  | thyssenkrupp | "Bending line perpendicular to rolling direction" [P15] [P16] | "Bending line in rolling direction" |
  | Dillinger | "Transverse" (radii "lower transvers the rolling direction") [P19] | "Longitudinal" |
  | Bisalloy | "T: Transverse", bend axis "at right angles to the plate rolling direction" [P23] | "L: Longitudinal" |
  | JFE | "Perpendicular to rolling direction" (punch axis perpendicular, so the steel stretches along the rolling direction) [P25] | "Parallel to rolling direction" |

- **R/t** is the punch (former) radius over thickness unless a producer says inside radius. SSAB
  warns the finished inside radius can come out smaller than the punch radius [P1].
- **Thickness bands** follow each producer's own breaks. A shop band of 3/16-5/16 in corresponds
  to SSAB's "t < 8 mm"; 5/16-3/4 in to "8 ≤ t < 20 mm"; 3/4-2 in to "20 ≤ t < 50 mm".
- **Temperatures** are given as the producer printed them, with the other unit added.

## 1. Press-brake forming

### 1.1 Minimum punch radius and die opening, by grade class

Values are minimum R/t, perp. / par., and minimum die opening W/t. New in this run: Hardox 500
Tuf, DILLIDUR, BISALLOY v6, EVERHARD-C, perdur, NUHEAT and the current CMC values. Hardox 400,
450 and 500 and SSAB AR200, AR235 and AR400F confirm R33-FW Table A.

**AR200 and AR235 (as-rolled, 0.40 % C max)**

| Grade (producer) | Thickness | R/t perp. / par. | W/t perp. / par. | Source |
|---|---|---|---|---|
| AR200 (SSAB Americas) | 0.188-0.250 in (4.8-6.4 mm) | 3 / 4.5 | 10 / 12 | [P11] |
| AR200 | >0.250-0.500 in (6.4-12.7 mm) | 4 / 6 | 11 / 15 | [P11] |
| AR200 | >0.500-1.25 in (12.7-31.8 mm) | 8 / 10 | 20 / 22 | [P11] |
| AR235 (SSAB Americas) | same first two bands; >0.500-1.00 in (12.7-25.4 mm) | 3 / 4.5; 4 / 6; 8 / 10 | as AR200 | [P11] |
| TruWEAR AR235F (CMC), microalloyed, 0.24 % C max | to 0.500 in | not published / 2T | not published | [P12] |

SSAB: cold forming at 68 °F (20 °C) minimum, and remove the hardened HAZ of thermal-cut edges
before forming [P11].

**AR400 class**

| Grade (producer) | Thickness | R/t perp. / par. | W/t | Source |
|---|---|---|---|---|
| Hardox 400 (SSAB) | t < 8 mm (0.315 in) | 2.5 / 3.0 | 12 | [P1] [P6] |
| Hardox 400 | 8 ≤ t < 20 mm (0.315-0.787 in) | 3.0 / 4.0 | 14 | [P1] |
| Hardox 400 | 20 ≤ t < 50 mm (0.787-1.969 in) | 4.0 / 5.0 | 16 | [P1] |
| Hardox 400 | ≥ 50 mm | not published | not published | [P1] |
| AR400F (SSAB Americas) | 0.1875-0.75 in (4.8-19 mm) | 4.0 / 5.0 | 14 / 14 | [P11] |
| AR400F | >0.75-2.00 in (19-50.8 mm) | 5.0 / 6.0 | 16 / 16 | [P11] |
| TruWEAR AR400F (CMC) | ≤ 0.315 in (8 mm) | 2.5 / 3.0 | not published | [P12] |
| TruWEAR AR400F | >0.315-0.500 in | 3.0 / 3.5; "Larger bend radius recommended for thicker plates" | not published | [P12] |
| NUHEAT 400F (Nucor, 2011 sheet) [S] | 3/16-2 in | 3 / 4 | 14 | [P14] |
| perdur 400 (thyssenkrupp) | 4.0-8.0 mm | 5.0 / 3.5 as published (see §9) | W ≥ 2r + 5t | [P16] |
| DILLIDUR 400 (Dillinger) | t < 20 mm and t ≥ 20 mm | 3 / 4 | 10 / 12 | [P19] |
| BISALLOY Wear 400 (v6) | 5 mm; 6 mm; 8-12 mm | 2.5 / 3.0; 3.0 / 3.5; 3.0 / 4.0 | 12-16 | [P23] |
| BISALLOY Wear 400 | 16 mm; 20 mm; 25 mm | 3.5 / 4.5; 4.0 / 5.0; 4.5 / 5.0 | 12-16 | [P23] |
| BISALLOY Wear 400 | 32-50 mm | 4.5 / 5.0 | 12-16 | [P23] |
| EVERHARD-C400 (JFE) | 5-101.6 mm | 3.5 / 4.5 | not published | [P25] |

**AR450 class**

| Grade (producer) | Thickness | R/t perp. / par. | W/t | Source |
|---|---|---|---|---|
| Hardox 450 | t < 8 mm | 3.0 / 3.5 | 12 | [P1] |
| Hardox 450 | 8 ≤ t < 20 mm | 3.5 / 4.5 | 14 | [P1] |
| Hardox 450 | t ≥ 20 mm | 4.5 / 5.0 | 16 | [P1] |
| TruWEAR AR450F (CMC) | ≤ 0.315 in; >0.315-0.500 in | 3.0 / 3.5; 3.5 / 4.0 | not published | [P12] |
| NUHEAT 450F (2012 sheet) [S] | 3/16-2 in | 4 / 5 | 15 | [P14] |
| perdur 450 | 4.0-8.0 mm | 5.0 / 3.5 as published (see §9) | W ≥ 2r + 5t | [P16] |
| DILLIDUR 450 | t < 20 mm; t ≥ 20 mm | 3.5 / 4.5; 4.5 / 5 | 14 / 14 | [P19] |
| BISALLOY Wear 450 | 5; 6; 8; 10-12 mm | 3.0 / 3.5; 3.5 / 4.0; 3.5 / 4.0; 4.0 / 4.5 | 12-16 | [P23] |
| BISALLOY Wear 450 | 16; 20; 25; 32-50 mm | 4.0 / 4.5; 4.5 / 5.0; 4.5 / 5.0; 5.0 / 5.5 | 12-16 | [P23] |
| EVERHARD-C450 | 5-101.6 mm | 4.5 / 5.5 | not published | [P25] |

**AR500 class**

| Grade (producer) | Thickness | R/t perp. / par. | W/t | Source |
|---|---|---|---|---|
| Hardox 500 | t < 8 mm | 3.5 / 4.5 | 12 | [P1] |
| Hardox 500 | 8 ≤ t < 15 mm; 15 ≤ t < 20 mm | 4.0 / 4.5; 4.5 / 5.0 | 14 | [P1] |
| Hardox 500 | t ≥ 20 mm | 5.5 / 6.0 | 16 | [P1] |
| Hardox 500 Tuf | t < 8; 8 ≤ t < 20; t ≥ 20 mm | 3.0 / 3.5; 3.5 / 4.5; 4.5 / 5.0 | 12; 14; 16 | [P1] |
| TruWEAR AR500F (CMC) | ≤ 0.250 in (6.35 mm) | 3.5 / 4.0; thicker: "Larger bend radius" | not published | [P12] |
| NUHEAT 500F (2012 sheet) [S] | 3/16-2 in | 6 / 6 | 16 | [P14] |
| DILLIDUR 500 | all | 7 / 9 | 16 / 20 | [P19] |
| BISALLOY Wear 500 | 4-6 mm; 8-12 mm | 4.0 / 4.5; 4.5 / 5.0 | 14-18 | [P23] |
| BISALLOY Wear 500 | 16-20; 25; 32 mm | 5.5 / 6.0; 6.0 / 6.5; 6.5 / 7.0 | 14-18 | [P23] |
| EVERHARD-C500 | 5-101.6 mm | 5.5 / 6.5 | not published | [P25] |

Bisalloy: "For plate 16mm and above in Wear 500 grade, it is suggested bending be done in the
transverse direction only" [P23].

**AR550 and AR600**: no producer read publishes a radius. Hardox 550 and 600 "Please contact SSAB
Tech Support" [P1]; DILLIDUR 550 and 600 "Only with limitations, please contact Dillinger" [P19];
BISALLOY Wear 600 "Not generally recommended" [P23]; EVERHARD-C550 and C600 "Bending is not
recommended" [P25].

Conditions the tables assume:

- SSAB: one step to 90° after unloading, dies with rolls, normal friction (no lubrication),
  blast-cleaned and primed plate [P1].
- Bisalloy: plate at 20 °C to 100 °C (68 °F to 212 °F), single step to 90°; "When pressing is being
  done in a single pass operation, an increase in former radii of minimum 50% must be made"; remove
  the 1-2 mm flame-cut HAZ first [P23].
- JFE: radii from JIS Z 2248 bend tests on 150 mm wide, 12 mm thick pieces; "the effect of plate
  width appears when the width is 7-10 times the plate thickness or more" [P25].
- Dillinger: outer-fiber strain is 100 · t / (2r + t) % [P19].

### 1.2 Punch, die and machine

- **Die edge.** SSAB: die edges "as hard as or harder than the plate"; a simple way is hardened
  round rods in milled grooves. "The edge radius of the die should be at least half the plate
  thickness." [P1]
- **Air bend, never bottom.** SSAB: "When bending high-strength steel, bottoming the die is not
  recommended, as it can damage the steel and lead to cracking." [P9]
- **Die angle.** SSAB: "It is not possible to bend high-strength steel to a 90-degree angle using a
  die with a 90-degree opening due to springback." [P9]
- **Punch condition.** Cracks in bends "in many cases propagated from the compression side ...
  attributed to poor punch condition" [P1].
- **Stick-slip.** Lubricating the die edges or using rotating die edges avoids it and lowers force
  [P1]; thyssenkrupp: lubrication can cut bending force by up to 25 % [P17].
- **Speed.** Over 20 mm (0.787 in), reduce punch speed to limit strain heating [P1]; Bisalloy:
  "Reducing the lowering speed of the press can reduce the likelihood of cracking" [P23].
- **Plate stamp.** Hardox identity is stamped perpendicular to rolling; do not bend over it [P1].
  Dillinger: no hard stamp on the outer fiber [P19].
- **Rebending.** SSAB, JFE and Dillinger all say avoid rebending or "unbending" [P1] [P25] [P19].
- **Blast cleaning.** SSAB: excessive blast cleaning lowers bendability [P1]; Nippon Steel (ABREX)
  recommends blasting after bending (search excerpt, not read in full).
- **Minimum flange.** SSAB BendCalc calculates it; no number is printed [P9].

### 1.3 Springback

| Method (producer) | Rule | Source |
|---|---|---|
| SSAB rule of thumb, t < 10 mm (0.394 in), W ≈ 10-12t | springback in degrees ≈ tensile strength in MPa ÷ 100: Hardox 400 12.5°, 450 14°, 500 Tuf 16°, 500 16.5° | [P1] |
| SSAB BendCalc results, 90°, bend along rolling | Hardox 450: 14.8° at 5 mm, 16.6° at 10 mm, 16.5° at 15 mm; Hardox 500 Tuf: 16.0°, 19.0°, 18.9° | [P9] |
| JFE formula | Δθ = 5 · σB · R ÷ (E · t) · (180 − θon), E = 206,000 N/mm²; "In 90° bending ... of a steel plate with strength of 1000 MPa, springback is approximately 10°"; constant R/t means thickness has "virtually no effect" | [P25] |

**Derived** from the JFE formula for a 90° finished bend: Hardox 400 (1250 MPa) at R/t 3.0, 9.0°;
at R/t 4.0, 12.4°; Hardox 450 (1400 MPa) at R/t 3.5, 12.1°; Hardox 500 (1650 MPa) at R/t 4.0,
17.2°. These agree with SSAB's rule within about 3°. Trial bends remain the only reliable figure;
SSAB: "It is very difficult to accurately predict the springback" [P1].

### 1.4 Press force

**SSAB formula** [P1] [P9] (verified for 90° bends; peak load at a 120° opening angle):

P (metric tons) = b · t² · Rm ÷ [(W − Rd − Rp) · 9,800]

b bend length, t thickness, W die width, Rd die-entry radius, Rp punch radius, all mm; Rm tensile
strength, MPa. SSAB's typical Rm for force calculation, "not to be used for design": Hardox 400
1250 MPa (181 ksi), 450 1400 MPa (203 ksi), 500 Tuf 1600 MPa (232 ksi), 500 1650 MPa (239 ksi) [P1].

**JFE formula** [P25]: P (ton) = 1.7 × W · t² · σB ÷ (9865 · S), with W the width being bent and
S the die span, both mm. JFE adds a longer formula for large punch radii.

**Bisalloy ratio** [P23], force relative to mild steel AS3678 Grade 250 for the same geometry:
Wear 320 4.0P, Wear 400 5.0P, Wear 450 5.2P, Wear 500 and 500XT 6.4P.

**Check against SSAB's own software (derived).** SSAB's BendCalc gives 1380 kN/m for 10 mm Hardox
450 and 2070 kN/m for 15 mm, bent along rolling at the recommended tooling [P9]. The formula with
W = 14t, Rp = 4.5t, Rd = 0.5t gives 1557 kN/m and 2335 kN/m: about 13 % higher, so the formula is
conservative.

**Worked example (derived).** 1/2 in (12.7 mm) Hardox 400, bend line perpendicular to rolling,
10 ft (3,048 mm) long. Minimums from [P1]: Rp = 3.0t = 38.1 mm (1.5 in), W = 14t = 177.8 mm
(7.0 in), Rd = 0.5t = 6.35 mm (0.25 in), Rm = 1250 MPa.

- Per meter: 1000 × 12.7² × 1250 ÷ [(177.8 − 6.35 − 38.1) × 9,800] = 154 metric tons per meter,
  about 52 US tons per foot.
- For 10 ft: 154 × 3.048 = 470 metric tons, about **518 US tons**.
- For comparison, the mild-steel air-bend rule in R33-FW (575 × t² ÷ V × TS ÷ 60) gives 20.5 US
  tons per foot for 1/2 in A36 on a 7 in die, and 63 US tons per foot if scaled by AR400F's 184 ksi
  tensile. The rules are not interchangeable; use the producer's.
- The same plate as SSAB Americas AR400F needs Rp = 4.0t (2.0 in) and gives 173 metric tons per
  meter at 184 ksi (1269 MPa), about 58 US tons per foot: the larger radius raises the force here
  because the die opening stays at 14t while the free span between die edge and punch shrinks.

### 1.5 Edge preparation before forming

| Producer | Instruction | Source |
|---|---|---|
| SSAB (Hardox) | "Thermal cut and sheared edges should be deburred and rounded with a grinder." Grind scratches transverse to the bend line. If grinding is not possible, "the burred side should be positioned on the inner surface of the bend." | [P1] [P9] |
| SSAB Americas AR400F | Grind "shear burrs and heat-affected zones of thermal cut edges on or near the bend axis as well as sharp corners on edges and on gas cut or punched holes located on or adjacent to the bend axis" | [P11] |
| SSAB Americas AR200/AR235 | Remove "hardened heat-affected zones adjacent to the cut surfaces" before forming or welding | [P11] |
| Bisalloy | Remove the flame-cut hardened edge, "heat affected zone of 1-2mm"; round the edges of thick and high-hardness plate | [P23] |
| Dillinger | For 400 HBW and above, grind the hardened oxy-cut edge; round the edge on the outer fiber slightly | [P19] [P20] |
| JFE | R- or C-chamfer notches and burrs; a notch is harmless when the ground width-to-depth ratio is at least 10:1; if removal is hard, put the torch side of a gas cut or the rollover side of a shear on the outside of the bend | [P25] |
| thyssenkrupp | Edges hardened by shearing or thermal cutting "trimmed and deburred so they are notch-free"; avoid cut-outs in the bend zone | [P16] |

No producer gives a grinding depth for a plasma-cut edge. Bisalloy's 1-2 mm (0.04-0.08 in) for
flame-cut HAZ is the only depth published; SSAB's plasma HAZ of 2-5 mm (0.08-0.20 in) and laser
0.2-2 mm (0.008-0.08 in) bound the problem [P4].

### 1.6 Forming temperature and hot forming

- **Minimum plate temperature**: SSAB AR200/AR235 68 °F (20 °C) [P11]; NUHEAT 60 °F (16 °C)
  [P14]; Bisalloy 20 °C (68 °F) for the tabled radii, maximum 100 °C (212 °F) [P23]; JFE: below
  0 °C (32 °F) ambient, warm to about 20 °C (68 °F), never above 200 °C (392 °F) [P25].
- **Hot forming of Q&T grades**: not possible without losing the delivered properties.
  - Dillinger: DILLIDUR 400 to 600 "Hot forming without loss of hardness is not possible"; after
    re-hardening, "The original hardness and through thickness hardening produced in the mill can
    generally not be achieved again" [P19].
  - Bisalloy: "Hot forming is not recommended for BISALLOY Wear" [P23].
  - thyssenkrupp: perdur hot forming "generally not recommended" [P16]; XAR 400 to 600 need "a
    complete, new heat treatment" after hot forming at 850-1000 °C (2016, [S]-hosted) [P17].
  - SSAB: Hardox "is not intended for further heat treatment" [P7].
- **AR200 and AR235**: no hot-forming window published by SSAB; only the suggested 1100 °F
  (595 °C) post-weld heat treatment [P11].

## 2. Plate rolling

No AR producer read publishes a minimum roll diameter, a prebending rule or a rolling springback
table. What they do publish:

- **The bending radii govern rolling too.** Bisalloy's Table 8.a is "The minimum former radii for
  cold rolling or bending" [P23]. JFE's guidance covers "punch of press bending machine or axe of
  bending roll" [P25].
- **Three-roll spacing.** thyssenkrupp: recommended clearance W for three-roll bending machines
  is 2r + 5t (XAR 2016 [S]-hosted [P17]); for perdur, die width W ≥ 2r + 5t and support-roller
  clear width L ≥ 2r + 3t [P16].
- **A tested roll example.** JFE rolled 12 mm EVERHARD-C400LE, C450LE and C500LE over a 200 mm
  roll (R/t about 8.3, bend perpendicular to rolling): "No bending occurred when plate is bent to
  fit to the roll diameter", meaning no cracking [P25].
- **Temperature.** As for brake forming (§1.6). Warm rolling means at most 100 °C (212 °F) for
  Bisalloy [P23] and 200 °C (392 °F) for JFE [P25]; nothing hotter keeps the hardness.
- **Edge and direction.** Same as brake forming: grind cut edges, roll with the bend axis
  perpendicular to rolling where possible.

What a shop can work out (derived; see R33-MP §3.5 for the springback arithmetic):

- The smallest rolled inside radius is the producer's minimum R/t times t. For 1/2 in AR400 that
  is 1.25 in (Hardox, perp.) to 2.0 in (SSAB AR400F); no plate roll reaches that, so on rolls the
  machine, not the plate, limits curvature.
- The rolling force and the overbend grow with yield strength: AR400 at about 150-175 ksi
  typical yield needs four to five times the force of A36 at the same geometry, matching
  Bisalloy's 5.0P for brake forming [P23].
- Cracking risk in rolling comes from the same sources as in brake forming: unground thermal-cut
  edges, a bend axis parallel to rolling, cold plate and repeated reverse bending. JFE's
  "unbending" warning applies to rolling out of round and back [P25].

## 3. Cutting: oxyfuel, plasma, laser, waterjet

### 3.1 Process choice, kerf and HAZ

| Process | Kerf | HAZ width | Tolerance | Thickness range | Source |
|---|---|---|---|---|---|
| Oxyfuel (Hardox) | 2-5 mm (0.079-0.197 in) | 4-10 mm (0.157-0.394 in) | ±2.0 mm (0.079 in) | recommended minimum 10 mm (0.394 in); to 1000 mm | [P4] |
| Plasma (Hardox) | 2-6.5 mm (0.079-0.256 in) | 2-5 mm (0.079-0.197 in) | ±1.0 mm (0.039 in) | "main thickness ... below 50 mm (1.969")" | [P4] |
| Laser (Hardox) | < 1 mm (0.039 in) | 0.2-2 mm (0.008-0.079 in) | ±0.2 mm (0.008 in) | to about 30 mm (1.181 in) | [P4] |
| Oxyfuel / laser / plasma (DILLIDUR) | about 2-9 mm / < 1 mm / about 2-7 mm | not tabulated | not given | > 10 mm / to about 30 mm / to about 60 mm | [P20] |
| Flame / plasma / laser on 6 mm BISALLOY Wear 400 | 0.9 / 3.2 / 0.3 mm | 1.5 / 0.5 / 0.2 mm | not given | laser productive to 12 mm | [P23] |
| Abrasive waterjet | not given | none: "doesn't result in an HAZ" (SSAB); "no change in material structure" (Bisalloy, 8 mm Wear 500 at 40 mm/min, 1.6 in/min) | not given | any | [P4] [P23] |

SSAB's indicative choice by thickness: below 10 mm waterjet, plasma or laser; above 30 mm plasma,
oxyfuel or waterjet; above 50 mm oxyfuel or waterjet [P10]. Shearing and punching: SSAB limits
them to Hardox 400 and 450 up to 10 mm (0.394 in) [P4]; Bisalloy says Wear 400, 450, 500 "Not
Recommended" [P23].

**What the cut edge looks like.** SSAB: the outer 1-2 mm (0.039-0.079 in) is heated above
900 °C (1652 °F) and re-quenched, harder than the plate; behind it a tempered, softer zone
carries the tensile stress where hydrogen cracks start [P4]. Dillinger and JFE show the same
hard-then-soft profile [P20] [P26].

### 3.2 Preheat for plasma and laser

- SSAB: "There is no difference in plasma cutting Hardox wear steel compared to ordinary mild
  steel"; but thick plate cut with **oxygen** as plasma gas may need the oxyfuel preheat or
  postheat of Table 6 [P4].
- SSAB and Dillinger: preheat for laser and nitrogen plasma is "not recommended due to its
  negative effect on the cut edge quality" [P4]; laser "Preheating is instead detrimental" [P4].
- thyssenkrupp perdur (to 8 mm): "Preheating is not necessary in general, but the user should
  check this in individual cases when processing steels at temperatures below 15 °C" (59 °F) [P16].
- NUHEAT: laser, plasma and oxyfuel "provided that the minimum plate temperature is +60°F prior to
  cutting" [P14].

### 3.3 Oxyfuel preheat by grade and thickness

Minimum preheat; "none" means no preheat at room temperature. Producers' maximums are in the last
column; exceeding them softens the plate.

| Grade | Thickness → preheat | Max | Source |
|---|---|---|---|
| Hardox 400 | < 45 mm none; 45-59.9 mm 100 °C (212 °F); 60-80 mm 150 °C (302 °F); > 80 mm 175 °C (347 °F) | 225 °C (437 °F) | [P4] |
| Hardox 450 | < 40 mm none; 40-49.9 mm 100 °C; 50-69.9 mm 150 °C; ≥ 70 mm 175 °C | 225 °C | [P4] |
| Hardox 500 | < 25 mm none; 25-49.9 mm 100 °C; 50-59.9 mm 150 °C; ≥ 60 mm 175 °C | 225 °C | [P4] |
| Hardox 500 Tuf | ≤ 38.1 mm (1.5 in) none | 180 °C (356 °F) | [P4] |
| Hardox 550 | < 20 mm none; 20-51 mm 150 °C (302 °F); > 51 mm 175 °C | 200 °C (392 °F) | [P4] |
| Hardox 600 | < 12 mm none; 12-65 mm 170 °C (338 °F) | 180 °C (356 °F) | [P4] |
| DILLIDUR 400 [chart] | < 30 mm none; 75 °C (167 °F) from 30 mm; 100 °C (212 °F) to 100 mm; 150 °C (302 °F) 100-150 mm | 250 °C (482 °F) | [P20] |
| DILLIDUR 450 [chart] | 50 °C (122 °F) < 20 mm; 100 °C 20 to about 50 mm; 125 °C (257 °F) to 100 mm | 200 °C (392 °F) | [P20] |
| DILLIDUR 500 [chart] | 60 °C (140 °F) < 20 mm; 120 °C (248 °F) 20 to about 60 mm; 150 °C to 100 mm | 200 °C | [P20] |
| DILLIDUR 550 / 600 [chart] | 175 °C (347 °F) across the range | 200 °C / 180 °C | [P20] |
| BISALLOY Wear 400 | ≤ 25 mm 20 °C (68 °F); > 25-50 mm 75 °C (167 °F); > 50-70 mm 120 °C (248 °F); > 70-120 mm 150 °C (302 °F) | not stated (250 °C property limit) | [P23] |
| BISALLOY Wear 450 / 500XT | ≤ 25 mm 20 °C; > 25-50 mm 100 °C; > 50-70 mm 150 °C; > 70-100 mm 175 °C | as above | [P23] |
| BISALLOY Wear 500 | 8-20 mm 50 °C (122 °F); > 20-50 mm 100 °C; > 50-70 mm 150 °C; > 70-100 mm 175 °C | as above | [P23] |
| BISALLOY Wear 600 | 8-20 mm 100 °C; > 20-50 mm 150 °C | as above | [P23] |
| EVERHARD-C400 [chart] | 25 °C (77 °F) to 30 mm; 50 °C (122 °F) 30-50 mm; 75 °C (167 °F) 50-100 mm | 200 °C (392 °F) | [P26] |
| EVERHARD-C450 [chart] | 25 °C to 20 mm; 75 °C 20-50 mm; 100 °C (212 °F) 50-100 mm | 200 °C | [P26] |
| EVERHARD-C500 [chart] | 25 °C to 10 mm; 75 °C 10-20 mm; 125 °C (257 °F) 20-50 mm; 150 °C (302 °F) 50-100 mm | 200 °C | [P26] |
| EVERHARD-C550 / C600 [chart] | 175 °C (347 °F) | 200 °C | [P26] |
| XAR (2016, [S]-hosted) | steps from 75 °C (167 °F) to 200 °C (392 °F) by grade and thickness; the text extract of the chart was garbled, so values are not reproduced | 250 °C | [P17] |

How to preheat:

- SSAB: furnace best; lances kept moving; measure on the side opposite the heat; electric mats
  overnight to reach 150-200 °C (302-392 °F) [P4].
- Bisalloy: heat at least 75 mm (3 in) each side of the cut line, measure on the opposite surface
  75 mm from the line [P23].
- XAR: preheat the cutting zone over at least 100 mm (3.9 in) width; below +5 °C (41 °F), warm
  thinner plate "lukewarm" too [P17].
- Dillinger: workpiece not below 15 °C (59 °F); the whole component heated through [P20].

### 3.4 Delayed cracking, postheat and slow cooling

- **Timing.** SSAB: cracks appear "between 48 hours and up to several weeks after the cutting";
  first in the mid-thickness behind the cut, then to the surface as horizontal cracks "typically up
  to 5-10 cm (1.969-3.937")" [P4]. Dillinger also says 48 hours [P20] [P21].
- **Hydrogen.** SSAB: no cracking while the plate stays above about 200 °C (392 °F); below 100 °C
  (212 °F) hydrogen hardly diffuses, so holding above 100 °C for hours removes it [P4].
- **Susceptibility (SSAB Table 4, read from chart)** [P4]:

  | Grade | Insensitive | Less sensitive | More sensitive | Highly sensitive |
  |---|---|---|---|---|
  | Hardox 400 | 10-40 mm | 50-60 mm | — | 70-160 mm |
  | Hardox 450, HiAce | 10-30 mm | 40 mm | 50 mm | 60-160 mm |
  | Hardox 500 | 10-20 mm | 30 mm | 40 mm | 50-100 mm |
  | Hardox 550 | 10-15 mm | 20 mm | 30-40 mm | 50-100 mm |
  | Hardox 600 | 10-15 mm | 20 mm | 30 mm | 40-60 mm |

- **Part size.** SSAB Table 5: relative risk of one part cracking is 1, 10, 100, 1000 and 5000 for
  200 × 200 mm, 400 × 400, 800 × 800, 1600 × 1600 mm and larger parts (7.9, 15.7, 31.5, 63 in
  squares) [P4].
- **Geometry.** SSAB: avoid sharp inward corners, use smooth shapes, loop round outward corners,
  make a clean cut before stopping overnight; beveled edges crack more readily than square edges
  [P4]. Dillinger: radii ≥ 25 mm (1 in) for sharp contours; keep the part attached to the plate as
  long as possible [P20]. SSAB: never return plate to stock with sharp corners left, especially
  Hardox 550, 600 and Extreme [P4].
- **Postheat.**
  - SSAB: start within 60 minutes of the start of cutting. Furnace at least 5 minutes per mm of
    thickness (50 minutes for 10 mm), not above the Table 6 maximum. Torch: edge not above
    700 °C (1292 °F), preferably 300-500 °C (572-932 °F), "it should just start to glow (very dark
    red)" [P4].
  - JFE: same temperature as the preheat, never above 200 °C (392 °F) [P26].
  - Dillinger: postheat or hold at 150-200 °C (302-392 °F), especially above 75 mm (3 in) [P20].
- **Slow cooling.** SSAB and Dillinger: stack warm parts under an insulating blanket [P4] [P20].
  Bisalloy: "Do not quench cut plates" [P23].

### 3.5 Cutting speed

- **Slow oxyfuel as a substitute for preheat.** SSAB Table 7, maximum speed without preheat
  (mm/min; in/min = ÷ 25.4) [P4]:

  | Thickness | Hardox 400 | Hardox 450 | Hardox 500 | Hardox 550 | Hardox 600 |
  |---|---|---|---|---|---|
  | ≤ 12 mm | none | none | none | none | none |
  | 15 mm | none | none | none | none | 300 (11.8) |
  | 20 mm | none | none | none | none | 200 (7.9) |
  | 25 mm | none | none | 300 (11.8) | 270 (10.6) | 180 (7.1) |
  | 30 mm | none | none | 250 (9.8) | 230 (9.1) | 150 (5.9) |
  | 40 mm | none | 230 (9.1) | 200 (7.9) | 160 (6.3) | 130 (5.1) |
  | 50 mm | 210 (8.3) | 180 (7.1) | 150 (5.9) | 130 (5.1) | 110 (4.3) |
  | 60 mm | 200 (7.9) | 170 (6.7) | 140 (5.5) | preheat only | preheat only |
  | 80 mm | 180 (7.1) | 150 (5.9) | 130 (5.1) | — | — |
  | > 80 mm | preheat only | preheat only | preheat only | — | — |

  SSAB "strongly recommends using preheating instead of reduced cutting speed" and does not
  guarantee crack-free edges by slow cutting; use a smaller nozzle (25-50 mm instead of 50-100 mm
  for 50 mm plate) and lower oxygen pressure; not applicable to plasma [P4].
- Bisalloy: reduce oxy travel speed 30 % against plain carbon steel ("two thirds") [P23].
- JFE: maximum speeds without preheat in its Table 2, and "double cutting" as an alternative
  preheat [P26].
- **Effect on HAZ.** SSAB: at the same power, a slower speed gives a wider HAZ [P4]; Dillinger:
  "Reduced cutting speed (attention: wider HAZ)" [P20].

### 3.6 Small parts and softening

- SSAB: for oxyfuel on 30 mm (1.181 in) and thicker plate, "There is a risk of loss of hardness of
  the entire component, if the distance between two cuts is less than 200 mm (7.874")". Measure the
  part temperature after cutting against the Table 6 maximum. Best: waterjet; then laser or plasma
  [P4].
- SSAB: submerged or water-sprayed cutting prevents "global" softening, but a soft zone of about
  5-10 mm (0.197-0.394 in) still forms at the edge; preheat is then impossible, so use postheat or
  slow speed [P4].
- Dillinger: 200 mm usually prevents overheating at 30 mm and thicker; for "small components,
  screen plates, lamellae, knife edges" use laser or plasma and "additional cooling rather than
  preheating" [P20].
- JFE: if a small part would exceed 200 °C (392 °F), use plasma or laser, cut faster or change the
  cut order [P26].
- SSAB tempering curve (Figure 11, surface hardness after tempering, [chart]): Hardox 400 holds
  about 400 HBW to about 225 °C (437 °F), about 370 HBW at 300 °C (572 °F) and about 290 HBW at
  450 °C (842 °F); Hardox 500 falls from about 500 HBW at 200 °C to about 350 HBW at 450 °C;
  Hardox 600 from about 600 HBW at 150 °C to about 390 HBW at 450 °C [P4].

### 3.7 Minimum hole size and bridge

**Not published by any producer read** (SSAB, SSAB Americas, CMC, Nucor, thyssenkrupp, Dillinger,
Bisalloy, JFE). Related published facts:

- Bisalloy cold punching: not recommended for Wear 400 and above; Wear 320 to 6 mm (0.24 in) only
  [P23].
- Bisalloy: laser HAZ 0.05-0.15 mm; for forming operations near laser-cut features, ask Bisalloy
  [P23].
- R33-MP §1.3 holds the plasma-maker hole rules (Hypertherm True Hole: diameter about equal to
  thickness and larger).

For holes smaller than about the plate thickness, or bridges narrower than about the thickness in
AR plate, drilling (§5) avoids both the hard re-quenched rim and the heat build-up that softens a
narrow bridge; this is an inference from §3.1 and §3.6, not a producer rule.

## 4. Welding

### 4.1 Carbon equivalents by grade and thickness

CEV = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15; CET = C + (Mn + Mo)/10 + (Cr + Cu)/20 + Ni/40.
SSAB prefers CET for Hardox [P4]. AWS notes the CE (IIW) method of D14.8M "does not consider added
boron", and most Q&T AR plate is boron steel [P28].

| Grade | Typical CET (CEV) by thickness | Source |
|---|---|---|
| Hardox 400 | 4-7.9 mm 0.24 (0.39); 8-20 mm 0.28 (0.44); 20.1-32 mm 0.29 (0.48); 32.1-51 mm 0.31 (0.62); 51.1-80 mm 0.37 (0.77); 80.1-130 mm 0.41 (0.89) | [P7] |
| Hardox 450 | 3.2-4.9 mm 0.33 (0.46); 5-9.9 mm 0.33 (0.45); 10-19.9 mm 0.36 (0.48); 20-39.9 mm 0.38 (0.56); 40-80 mm 0.40 (0.71); 80.1-160 mm 0.39 (0.64) | [P7] |
| Hardox 500 | 4-13 mm 0.37 (0.51); 13.1-39.9 mm 0.41 (0.63); 40-103 mm 0.48 (0.86) | [P7] |
| Hardox 500 Tuf | 4-16 mm 0.36 (0.52); 16.1-25.4 mm 0.37 (0.53); 25.5-38.1 mm 0.40 (0.59) | [P7] |
| Hardox 550 | 8-31.9 mm 0.46 (0.67); 32-51 mm 0.49 (0.72); 51.1-65 mm 0.58 (0.79) | [P7] |
| Hardox 600 | 6-35 mm 0.55 (0.66); 35.1-65 mm 0.59 (0.85) | [P7] |
| SSAB AR200 / AR235 | CET 0.50 (CEV 0.60) / CET 0.52 (CEV 0.65) | [P11] |
| SSAB AR400F | CEV 0.43 to 0.750 in; 0.48 to 1.249 in; 0.58 to 2.00 in | [P11] |
| CMC AR235F, AR400F, AR450F / AR500F | CET 0.40 (CEV 0.58) / CET 0.42 (CEV 0.61), one value for all thicknesses to 0.500 in | [P12] |
| NUHEAT 400F (CE max) | 0.42 to 5/16 in; 0.46 to 3/4; 0.50 to 1.25; 0.59 to 2.00 in [S] | [P14] |
| perdur 400 / 450 | CET 0.26 (CE 0.37) / CET 0.30 (CE 0.42) typical, 4-8 mm | [P15] |
| DILLIDUR 400 | 10 mm 0.30 (0.45); 25 mm 0.32 (0.49); 40 mm 0.35 (0.56); 80-100 mm 0.36 (0.63) | [P18] |
| DILLIDUR 500 / 550 / 600 | 25 mm 0.39 (0.46) / 10 mm 0.46 (0.56) / 40 mm 0.51 (0.63) | [P18] |
| BISALLOY Wear 400 | 6-25 mm 0.26 (0.44); > 25-80 mm 0.32 (0.54); > 80-100 mm 0.34 (0.58) | [P23] |
| BISALLOY Wear 450 / 500 / 600 | 6-20 mm 0.30 (0.46), > 20-50 mm 0.36 (0.58), > 50-100 mm 0.40 (0.62) / 0.40 (0.62) / 0.52 (0.75) | [P23] |

The as-rolled AR200 and AR235 carry the highest carbon (0.40 % max) and the highest CET of any
grade here below Hardox 550, despite being the softest; that is why their preheat is the highest
at small thicknesses (§4.2).

### 4.2 Minimum preheat and interpass, single-plate-thickness method

The thicker plate of the joint governs; with different grades, the grade needing the higher
preheat governs (SSAB [P2], JFE [P24]). Applies to tack welds and root passes too (SSAB tacks at
least 50 mm, 2 in, long) [P2].

| Grade | Thickness → minimum preheat and interpass | Max interpass | Source |
|---|---|---|---|
| SSAB AR200 | 0.188-0.500 in 300 °F (150 °C); 0.500-1.250 in 400 °F (200 °C) | not stated | [P11] |
| SSAB AR235 | 0.188-0.500 in 300 °F (150 °C); 0.500-1.00 in 400 °F (205 °C) | not stated | [P11] |
| SSAB AR400F | to 3/4 in 60 °F (15 °C); > 3/4-1.25 in 210 °F (100 °C); > 1.25-2.00 in 300 °F (150 °C) | not stated | [P11] |
| Hardox 400 | to 20.0 mm none; 20.1-45.0 mm 75 °C (167 °F); 45.1-50.0 mm 100 °C (212 °F); 50.1-80.0 mm 175 °C (347 °F); 80.1-100 mm 200 °C (392 °F) | 225 °C (437 °F) | [P3] |
| Hardox 450 | to 25.0 mm none; 25.1-40.0 mm 125 °C (257 °F); 40.1-160 mm 150 °C (302 °F) | 225 °C | [P3] |
| Hardox 500 | to 13.0 mm none; 13.1-30.0 mm 175 °C (347 °F); 30.1-103 mm 200 °C (392 °F) | 225 °C | [P3] |
| Hardox 500 Tuf | to 16.0 mm none; 16.1-25.4 mm 75 °C; 25.5-35.0 mm 125 °C; 35.1-38.1 mm 150 °C | 225 °C | [P3] |
| Hardox 550 | 8.0-11.0 mm 125 °C (257 °F); 11.1-30.0 mm 175 °C; 30.1-65.0 mm 200 °C | 225 °C | [P3] |
| Hardox 600 | 3.0-10.0 mm 150 °C (302 °F); 10.1-30.0 mm 175 °C; above 30 mm "Only stainless steel consumables", preheat and interpass at least 100 °C [chart] | 225 °C | [P3] [P2] |
| DILLIDUR 400 (SMAW, Q 1.5 kJ/mm, HD 2 ml/100 g) [chart] | to 20 mm none shown; > 20-25 mm 50 °C; > 25-30 mm 75 °C; > 30-40 mm 100 °C; > 40-65 mm 125 °C; above 150 °C (302 °F) | grade maximum 250 °C | [P21] |
| DILLIDUR 450 [chart] | to 15 mm none; > 15-20 mm 50 °C; > 20-35 mm 100 °C; > 35-55 mm 130 °C (266 °F); above 150 °C | 200 °C | [P21] |
| DILLIDUR 500 [chart] | > 10-15 mm 60 °C; > 15-25 mm 100 °C; > 25-50 mm 160 °C (320 °F); > 50-70 mm 180 °C; > 70-100 mm 200 °C | 200 °C | [P21] |
| EVERHARD-C400 [chart] | SMAW/FCAW: 50 °C to 20 mm, 75 °C 20-30 mm, 100 °C 30-50 mm, > 125 °C to 101.6 mm; GMAW: room temperature to 30 mm, 50 °C to 50 mm, > 75 °C above | 200 °C limit | [P24] |
| EVERHARD-C450 [chart] | SMAW/FCAW: 75 °C to 20 mm, 125 °C to 50 mm, > 125 °C above; GMAW: room temperature to 20 mm, 75 °C to about 45 mm, 100 °C, then > 100 °C | 200 °C | [P24] |
| EVERHARD-C500 [chart] | SMAW/FCAW: 125 °C to 20 mm, 175 °C to about 40 mm, 175-200 °C above; GMAW: room temperature to about 10 mm, 75 °C to 20 mm, 125 °C to about 40 mm, > 150 °C from 50 mm | 200 °C | [P24] |
| NUHEAT 400F / 450F / 500F [S] | no table; "Interpass temperatures should not exceed 400°F" | 400 °F (204 °C) | [P14] |
| CMC TruWEAR | no table; "low hydrogen conditions" | 400 °F heating limit | [P12] |

Adjustments:

- **SSAB** [P2]: the tables assume heat input of 1.7 kJ/mm (43.2 kJ/in) or more. At 1.0-1.69 kJ/mm
  (25.4-42.9 kJ/in), add 25 °C (77 °F, as SSAB prints it; a 25 °C step is a 45 °F step). Below
  1.0 kJ/mm, use WeldCalc. In high humidity or below 5 °C (41 °F), add 25 °C. For plate thicker
  than 25 mm (0.984 in) in double-V joints, move the root pass about 5 mm (0.197 in) off the
  centerline.
- **Dillinger**: the chart is for SMAW at 1.5 kJ/mm and 2 ml/100 g; GMAW with lower-strength wire
  (under 2 ml/100 g) "preheating can often be dispensed with for the DILLIDUR 400 and DILLIDUR 450
  series"; calculate from the certificate chemistry with EN 1011-2 method B [P21].
- **JFE**: GMAW needs less preheat than SMAW or FCAW for the same plate (table above) [P24].
- **Measuring**: SSAB 75 mm (3 in) each side, wait 2 minutes per 25 mm (1 in) of thickness before
  reading [P2]; JFE A = 4t up to 50 mm, 75 mm above, back side if possible [P24]; Dillinger about
  100 mm or at least 4t each side [P21].

### 4.3 Combined-thickness method (Bisalloy)

Bisalloy keys preheat and heat input to the combined thickness t1 + t2 + t3 of the joint [P23]
(Table 7.a, °C; °F in brackets):

| Grade | < 30 mm | 30-40 mm | > 40-< 50 mm | 50-< 100 mm | ≥ 100 mm |
|---|---|---|---|---|---|
| Wear 320 / 400 | nil | 50 (122) | 75 (167) | 125 (257) | 150 (302) |
| Wear 450 / 500XT | nil (500XT: 50) | 75 (167) | 100 (212) | 150 (302) | 175 (347) |
| Wear 500 | 100 (212) | 150 (302) | 150 | 150 | 175 (347) |
| Wear 600 | 150 (302) | 150 | 150 | 175 (347) | 200 (392) |
| Max interpass, 60-450 grades | 150 | 150 | 175 | 200 | 220 (428) |
| Max interpass, 500 / 600 | 150 | 175 | 175 | 200 / 220 | 220 |

"Chill must be removed from plates prior to welding"; add 25 °C under rigid restraint or high
humidity [P23]. For Wear 450, "no preheat is required if austenitic stainless steel consumable is
used"; for Wear 600, austenitic filler needs "much lower" preheat [P23].

### 4.4 AR to A36 joints, worked

Rules: SSAB, "When different steel types are welded together, the plate requiring the highest
preheating temperature determines the required preheat and interpass temperatures" [P2]; JFE,
"Select the higher recommended preheating temperature" [P24]; D1.1 likewise takes the higher
base-metal requirement for mixed joints (R33-FW §3.2). The A36 figures below are D1.1 Table 5.8,
Category B (low-hydrogen), as tabulated in R33-FW Table B.

| Joint (derived examples) | AR side | A36 side | Use |
|---|---|---|---|
| 3/8 in SSAB AR400F to 3/8 in A36 | 60 °F (15 °C) [P11] | 32 °F (70 °F if steel below 32 °F) | 60 °F |
| 1/2 in Hardox 400 liner, fillet-welded to 1 in A36 | none (12.7 mm ≤ 20 mm) [P3] | 50 °F (> 3/4-1-1/2 in) | 50 °F |
| Same joint in BISALLOY Wear 400, combined thickness 25.4 + 25.4 + 12.7 = 63.5 mm | 125 °C (257 °F) [P23] | 50 °F | 257 °F |
| 1 in Hardox 500 to 1 in A36 butt | 175 °C (347 °F) [P3] | 50 °F | 347 °F |
| 2 in Hardox 450 to 2 in A36 | 150 °C (302 °F) [P3] | 150 °F (> 1-1/2-2-1/2 in) | 302 °F |
| 3/4 in AR235 to 3/4 in A36 | 400 °F (205 °C) [P11] | 32 °F | 400 °F |

The Bisalloy row is the same geometry as the Hardox row; the gap (none against 257 °F) comes from
the method, not the steel. Bisalloy's figure assumes its combined-thickness basis; SSAB's assumes
single thickness and at least 1.7 kJ/mm. The counting of t1, t2, t3 for a liner on a base plate
(base counted twice, liner once) follows the usual combined-thickness convention and Bisalloy's
T-joint sketch; Bisalloy does not show a lap or liner case.

### 4.5 Heat input limits and HAZ softening

- **SSAB, maximum for all Hardox** ([chart] [P2]): rising from about 0.25 kJ/mm (6 kJ/in) at
  2 mm, through about 1.0 kJ/mm (25 kJ/in) at 10 mm (0.394 in) and about 2.0 kJ/mm (51 kJ/in) at
  20 mm (0.787 in), to 2.5 kJ/mm (63.5 kJ/in) from about 30 mm (1.18 in) to 160 mm. SSAB also
  warns that t8/5 below 3 s hurts toughness [P2]. The minimum is not a number but the preheat
  adjustments in §4.2.
- **SSAB heat input formula** [P2]: Q = k · U · I · 60 ÷ (v · 1000) kJ/mm (kJ/in with v in in/min);
  k = 0.8 GMAW and SMAW, 1.0 SAW, 0.6 GTAW. AWS gives the same efficiency factors [P28].
- **Bisalloy, permissible heat input by combined thickness** [P23] (kJ/mm; × 25.4 for kJ/in):

  | Process | ≤ 40 mm | > 40-≤ 60 mm | > 60-≤ 100 mm | > 100 mm |
  |---|---|---|---|---|
  | MMAW (SMAW) | 1.25-2.5 | 1.25-3.5 | 1.5-4.5 | 1.5-5.0 |
  | GMAW | 1.0-2.5 | 1.0-3.5 | 1.5-4.5 | 1.5-5.0 |
  | FCAW | 0.8-2.5 | 0.8-3.5 | 1.5-4.5 | 1.5-5.0 |
  | SAW | 1.0-2.5 | 1.0-3.5 | 1.5-4.5 | 1.5-5.0 |

- **Industeel (ArcelorMittal) Relia**: "Heat input should be limited to 10-30 kJ/cm with maximum
  interpass temperature of 220 °C" (1.0-3.0 kJ/mm, 25-76 kJ/in; 428 °F); read from a search
  excerpt of the 06/2020 data sheet only [P29].
- **Why**: SSAB, "Excessive heat input increases the width of the heat affected zone (HAZ), which
  in turn impairs the mechanical properties as well as the wear resistance of the HAZ" [P2].
  thyssenkrupp: "softening cannot be avoided in the area of the heat-affected zone", but its width
  and minimum hardness depend on t8/5; perdur 450 hardness curves are shown for t8/5 of 5, 10 and
  20 s [P16]. Bisalloy: too slow cooling gives "a soft HAZ and thus a loss of tensile and fracture
  toughness properties"; too fast a hard, less ductile HAZ [P23].
- A distributor's rule [S2]: avoid heat input above 90 kJ/in (3.5 kJ/mm); below 0.375 in (9.5 mm),
  not above 28 kJ/in (1.1 kJ/mm).

### 4.6 Consumables, hydrogen and undermatching

- **Strength.** SSAB: unalloyed and low-alloyed consumables with yield at most 500 MPa (72 ksi) for
  all Hardox; up to 900 MPa (130 ksi) only for Hardox 400 and 450 at 0.7-6.0 mm [P2]. AWS classes
  SSAB lists: ER70X-X / ER80X-X (A5.28), E7XC-X / E8XC-X metal-cored, E7XT-X / E8XT-X flux-cored,
  E70X / E80X stick, F49X / F55X SAW, ER70X / ER80X GTAW [P2]. Bisalloy recommends lower-strength
  consumables "when design permits", for root runs, fillets and repairs, and gives no matching
  consumable at all for its Wear grades [P23]. thyssenkrupp: "there are often no requirements on
  the filler metal that correspond to the yield point of the basic material" [P16]. Dillinger:
  consumables "should be as soft as possible" [P21].
- **AR200 and AR235.** R33-FW flagged that SSAB lists only E90 and E100 classes. The pages also
  say: "When matching consumables are not required, lower strength electrodes are recommended"
  [P11]. That answers the flag: for a liner on A36, an E70 low-hydrogen filler is within SSAB's
  advice; the 300-400 °F preheat still applies.
- **Hydrogen.** SSAB: at most 5 ml H2 per 100 g weld metal for unalloyed and low-alloyed filler
  [P2]; SSAB AR400F the same [P11]. Dillinger: GMAW gives under 2 ml/100 g [P21]. Bisalloy:
  post-weld heating at 200 °C (392 °F) "as an effective hydrogen dissolution treatment
  particularly when consumables other than H5 or H10 are used" [P23]. R33-FW §3.3 holds the H8
  flux-cored caution.
- **Austenitic filler.** SSAB: AWS 307 first, 309 second; they "allow welding at room temperature
  between 5-20 °C (41-68 °F) without preheating, except for Hardox 600 and Hardox Extreme"; no
  hydrogen limit [P2]. Bisalloy lists 308L, 309L and 316L classes [P23]; thyssenkrupp G18 8 Mn
  [P16].
- **Hardfacing over AR.** SSAB: some hardfacing consumables need a preheat above the 225 °C
  interpass maximum, which "may reduce the hardness of the base plate"; use a 307 or 309 buffer
  layer [P2].
- **Shielding gas.** SSAB: 18-20 % CO2 in argon for manual GMAW; 8-10 % for robots; 100 % argon for
  GTAW; flow in l/min about equal to the nozzle bore in mm [P2].
- **Joint.** SSAB: root gap at most 3 mm (1/8 in); starts and stops 50-100 mm (2-4 in) from
  corners; thermal-cut oxide or nitride layer up to 0.2 mm (0.0079 in) is ground off [P2].
  Dillinger: tack welds at least 50 mm (2 in) [P21].

### 4.7 Post-weld heat treatment

- Hardox: only HiTuf and HiTemp may be stress relieved; others "should not use this method ...
  since this may impair the mechanical properties" [P2].
- Bisalloy: stress relief at 540-570 °C (1004-1058 °F) is for Structural grades only [P23].
- NUHEAT: "postweld heat treatment is not recommended if the original hardness levels are to be
  maintained" [P14]. CMC: post-weld stress relieving "must not exceed 400° F" [P12].
- SSAB AR200 and AR235: 1100 °F (595 °C) PWHT suggested to minimize cold cracking [P11].

### 4.8 Code status

AWS D1.1 prequalifies preheat only for listed steels; "Quenched and tempered steels and special
steels ... must be qualified by test" [P28]. AR plate has no ASTM specification (R33-XR §1.2), so
an AR weld procedure is not prequalified and must be qualified by test (inference from those two
facts). D1.1 Annex B (HAZ-hardness control for fillets, or hydrogen control) and AWS D14.8M (CE,
CET, CEN, Pcm) are the code-recognized ways to calculate preheat from chemistry [P28]; CET is the
method SSAB, Dillinger and thyssenkrupp use.

## 5. Machining

### 5.1 Drilling

**HSS-Co (8 % cobalt) drills.** SSAB: "Use HSS drills only when you have unstable machine
conditions. HSS drills are only suitable up to 500 Brinell" [P5]. Bisalloy: cobalt HSS for Wear
320, 400 and 450; carbide inserts only for Wear 500 and 600 [P23].

| Grade | Speed, m/min (sfm) | Feed, mm/rev (in/rev), by drill diameter | Source |
|---|---|---|---|
| Hardox 400 | 7-9 (23-30) | 0.11 (0.0043) at 10 mm; 0.16 at 15; 0.23 at 20; 0.29 at 25; 0.35 (0.0138) at 30 mm | [P5] |
| Hardox 450 | 5-7 (16-23) | 0.10; 0.15; 0.20; 0.25; 0.30 | [P5] |
| Hardox 500, 500 Tuf | 3-5 (10-16) | 0.08; 0.12; 0.16; 0.20; 0.24 | [P5] |
| BISALLOY Wear 400 | about 9 (30) | 0.05 at 5 mm; 0.10 at 10 mm; 0.16 at 15; 0.23 at 20; 0.30 at 25; 0.35 at 30 mm (285 rpm at 10 mm) | [P23] |
| BISALLOY Wear 450 | about 7 (23) | 0.05; 0.09; 0.15; 0.20; 0.25; 0.30 | [P23] |

Bisalloy drill point: 150° point and 5° lip clearance for Wear 400 and 450 [P23]. SSAB uses 8-12 %
coolant mix and says to disengage the feed for about a second just before breakthrough; under
8 mm (0.315 in), support the plate and prefer indexable drills [P5].

**Carbide.**

| Grade | Solid carbide (SSAB), m/min (sfm) | Exchangeable tip (SSAB) | Indexable (SSAB) | Insert drill (Bisalloy, ISCAR DR, 12-70 mm) | Source |
|---|---|---|---|---|---|
| AR400 class | 50-70 (164-230), fn 0.03-0.06 mm/rev at 3-5 mm to 0.16-0.21 at 15-20 mm | 50-70 | 60-120 (197-394) | 100-160 (328-525), 0.06-0.18 mm/rev | [P5] [P23] |
| AR450 class | 40-60 (131-197) | 40-60 | 50-90 (164-295) | 80-100 (262-328), 0.06-0.18 | [P5] [P23] |
| AR500 class | 35-50 (115-164) | 35-50 | 40-70 (131-230) | 70-90 (230-295), 0.06-0.14 | [P5] [P23] |
| Hardox 550 | 30-40 (98-131) | 30-40 | 35-55 | — | [P5] |
| AR600 class | 25-35 (82-115) | 25-35 | 30-50 | 50-70 (164-230), 0.06-0.12 | [P5] [P23] |

### 5.2 Countersinking, counterboring, tapping and thread milling

- **Counterbore with inserts and a revolving pilot** (SSAB, Granlund tools), feed 0.10-0.20 mm/rev
  for 18-60 mm diameters: Hardox 400 25-70 m/min (82-230 sfm); 450 20-50; 500 and 500 Tuf 15-45;
  550 12-40; 600 10-35 m/min. "REDUCE THE CUTTING DATA BY ABOUT 30% FOR COUNTERSINKING" [P5].
- **Bisalloy**: cobalt tools with a pilot for Wear 400 and 450 at 4-6 m/min (13-20 sfm), e.g.
  130 rpm and 0.05-0.2 mm/rev at 16 mm; carbide-insert tools for Wear 500 and 600 [P23].
- **Tapping**:

  | Grade | Speed, m/min (sfm) | Sizes | Source |
  |---|---|---|---|
  | Hardox 400 | 4-8 (13-26) | M6-M30 | [P5] |
  | Hardox 450 | 1-5 (3-16) | M6-M30 | [P5] |
  | Hardox 500, 500 Tuf | 1-3 (3-10) | M8-M30 | [P5] |
  | Hardox 550 and up | thread milling required | — | [P5] |
  | BISALLOY Wear 400 | 6-15 (20-49), Prototex Inox | M1.6-M36 | [P23] |
  | BISALLOY Wear 450 | 3 (10), Prototex Ni | M1.6-M24 | [P23] |
  | BISALLOY Wear 500 | 1.6 (5), Paradur H/C | M3-M12; thread-mill larger | [P23] |

  SSAB: four-flute coated taps to 500 HBW; if diameter is not critical, drill the tap hole 3 %
  larger to lengthen tap life; tap drill sizes M6 5.0-5.1 mm to M30 26.5-27.0 mm [P5].
- **Thread milling** (CNC, climb, two passes), m/min and fz mm/tooth: Hardox 400 60-80, 0.02-0.05;
  450 50-70, 0.02-0.05; 500 40-60, 0.02-0.05; 550 35-55, 0.02-0.04; 600 30-40, 0.01-0.03 [P5].

### 5.3 Milling and turning

- **Face milling, 45° or round inserts, grade P30** (m/min; fz 0.10-0.25 mm/tooth, 0.10-0.20 for
  550 and 600): Hardox 400 120-160 (394-525 sfm); 450 110-150; 500 100-140; 550 70-90; 600 50-70.
  In very stable setups, P10 inserts allow 80-100 % more speed [P5].
- **Solid carbide end mill, slotting** (ap ≤ 0.5D): Hardox 400 75-100 m/min; 450 70-95; 500
  45-70; 550 40-65; 600 30-40 [P5].
- **Advice** (SSAB): climb milling; width of cut 25 % or 75-80 % of cutter diameter; roll into the
  cut; dry with inserts; "The depth of cut with milling gas-cut edges should be at least 2 mm, to
  avoid the hard surface layer of the cut edge" [P5]. Bisalloy gives the same 2 mm (0.08 in) for
  turning or milling gas-cut edges [P23].
- **Turning** (tough carbide; P25 at 0.1-0.4-0.8 mm/rev): Hardox 400 and 450 130-90-70 m/min;
  Hardox 500 K20 100-80 m/min [P5]. Bisalloy (ISCAR, 25 mm bar): Wear 400 100-150 m/min; 450
  60-120; 500 40-80; 600 30-60; "High speed tools are not recommended" [P23].
- **thyssenkrupp perdur**: solid carbide or PVD-coated exchangeable-head drills, peck drilling,
  climb milling; cutting data from the tool maker [P16].
- CMC, Nucor, Dillinger and JFE machining data: not published in the documents read.

## 6. Heat limits

| Grade (producer) | Published limit | Wording | Source |
|---|---|---|---|
| Hardox 400, 450, 500, 500 Tuf, 550, 600 plate | 250 °C (482 °F) | "cannot be retained after exposure to temperatures in excess of 250ºC" | [P7] |
| Hardox 600 sheet | 150 °C (302 °F) | same sentence | [P7] |
| Hardox (welding) | interpass 225 °C (437 °F) max | Table 3 | [P2] |
| Hardox HiAce | "often retains ≥90% of the guaranteed minimum hardness ... up to 400 °C" (752 °F), not guaranteed | product page excerpt | [P7] |
| SSAB AR200, AR235 | 1100 °F (595 °C) PWHT suggested | as-rolled; no hardness limit stated | [P11] |
| SSAB AR400F | not published | — | [P11] |
| CMC TruWEAR AR400F, AR450F, AR500F | 400 °F (204 °C) | "Heating in fabrication (such as post-weld stress relieving) or in service must not exceed 400° F" | [P12] |
| NUHEAT 400F-500F [S] | interpass 400 °F (204 °C); PWHT not recommended | 2011-2012 sheets | [P14] |
| perdur 400, 450; XAR 400-600 | 250 °C (482 °F) | "must not be heated above 250 °C" | [P15] [P16] [P17] |
| DILLIDUR 400 / 450 / 500 / 550 / 600 | 250 / 200 / 200 / 200 / 180 °C (482 / 392 / 392 / 392 / 356 °F) | "Maximum temperatures" | [P19] [P21] |
| DILLIDUR 500 data sheet (10/2023, German) | about 150 °C (302 °F), briefly 200 °C, "without significant hardness loss" | search excerpt only | [P22] |
| BISALLOY Wear | 250 °C (482 °F) | "mechanical properties ... will reduce if the steel is heated above 250°C"; pressing or leveling preheat not above 200 °C | [P23] |
| JFE EVERHARD | 200 °C (392 °F) | "hardness of EVERHARD will decrease if the preheating or post-heating temperature exceeds 200°C even once" | [P26] |

What the limits mean:

- **Hot forming**: out for every Q&T grade (§1.6).
- **Flame straightening and heat curving**: out; AISC's 1,100-1,200 °F limits for structural steel
  (R33-FW §2.4) are far above every AR limit.
- **Stress relief**: out, except the as-rolled AR200 and AR235 (§4.7).
- **Preheat close to the limit**: Hardox 550 and 600 need 175-200 °C weld preheat against a 225 °C
  interpass maximum; DILLIDUR 550's 200 °C weld-preheat band equals its 200 °C maximum, and
  DILLIDUR 600's 180 °C preheat equals its 180 °C maximum, leaving no working window with
  ferritic filler [P21]. Use austenitic filler or the producer's calculator there.
- **Hot-dip galvanizing**: no AR producer read addresses it (Bisalloy covers Structural grades
  only, [P23]). Independent tests galvanized at 455 °C (851 °F) for 3 minutes measured Hardox 500
  at 202-230 HV10 in the softened surface zone and 316-339 HV10 in the core, against 378-415 HV10
  ungalvanized; hardness dropped about 220 HV (Hardox 500) and 240 HV (Hardox 600) [S1]. Treat
  galvanizing as destroying the wear grade; use paint, or galvanize only mild-steel parts.
- **Service**: the same limits apply in service (CMC says so explicitly) [P12]. For hot service,
  producers sell separate grades (Hardox HiTemp, HiAce; DILLIDUR 325 L and IMPACT to 500 °C
  (932 °F) [P19]).

## 7. Hardness testing and the mill certificate

### 7.1 Where each producer measures

| Producer | Method and location | Frequency | Source |
|---|---|---|---|
| SSAB Hardox | EN ISO 6506-1 Brinell, milled surface 0.5-3 mm (0.020-0.118 in) below surface; sheet 0.3-2 mm; core ≥ 90 % of guaranteed minimum | one per heat and 40 t; supplied thickness within ±15 mm of the test piece | [P7] |
| SSAB Hardox, < 2.5 mm | not tested; converted from tensile strength | — | [P7] [P8] |
| SSAB Americas | ASTM A370, milled or ground surface 0.020-0.118 in (0.5-3.0 mm) below surface | AR200/AR235 only if specified | [P11] |
| CMC | "Surface Hardness"; "Hardness tested on each plate, but not reported"; "90% through hardness" | per plate | [P12] |
| Nucor NUHEAT [S] | "through thickness Brinell hardness range"; location not stated | not stated | [P14] |
| thyssenkrupp perdur, XAR | DIN EN ISO 6506, about 1 mm below the surface | at least once per coil | [P15] |
| Dillinger | EN ISO 6506-1 or Leeb (EN ISO 16859-1), ground 0.5-2.0 mm below surface | per heat and 40 t | R33-XR (Dillinger data sheets) |
| Bisalloy | Brinell (AS1816) after grinding off decarburization; "Bisalloy physically tests every plate produced" with automated grinding and video measurement | every plate | [P23] |
| JFE EVERHARD | Brinell, average of 5 points, "after grinding about 0.5 mm from the surface" | not stated | [P27] |

### 7.2 Surface against mid-thickness, and preparing a test spot

- **Decarburization.** Bisalloy: Q&T plate has a decarburized skin that thickens with plate
  thickness; "Without removing the entire decarburised layer ... the results of the hardness test
  will be invalid." Minimum grinding depth: ≤ 6 mm plate 0.2 mm (0.008 in); > 6-10 mm 0.3 mm;
  > 10-20 mm 0.5 mm; > 20-50 mm 0.7 mm; > 50-80 mm 1.0 mm; > 80 mm 1.5 mm (0.06 in). Test at least
  75 mm (3 in) from any thermally cut surface [P23].
- **Core.** Hardox guarantees core hardness ≥ 90 % of the guaranteed minimum [P7]; CMC claims 90 %
  through hardness [P12]; XAR ≥ 90 % only to 35 mm (R33-XR). Most others do not guarantee the core.
- **Method.** Bisalloy: Brinell "strongly recommended"; above 450 HB "the standard says a tungsten
  carbide ball must be used" (HBW). Equotip (rebound) "is NOT recommended on quenched and tempered
  steel"; Poldi "displays very poor accuracy"; test temperature to 50 °C (122 °F) [P23]. Dillinger
  accepts Leeb on a ground surface [P18].

### 7.3 Conversions

- SSAB data sheet 2067 (2026-11-05) gives tensile strength, measured and guaranteed, for sheet
  2.0-2.49 mm, with the matching hardness: Hardox 400 Rm 1190-1390 MPa for 370-430 HBW; Hardox 450
  1390-1560 MPa for 425-475 HBW; HiAce 1390-1570 MPa; Hardox 500 1560-1740 MPa for 470-530 HBW;
  Hardox 500 Tuf 1540-1650 MPa for 475-505 HBW [P8].
- SSAB states Hardox Extreme in HRC (57-63) and the rest in HBW [P5].
- No producer read publishes a general HBW-HRC-HV conversion table. ASTM E140 and ISO 18265 are
  the conversion standards; they were not read here, so no converted values are given.

### 7.4 What the mill certificate shows

- **Chemistry for preheat.** SSAB: "The alloying elements are specified in the mill certificate of
  Hardox steel", and CET "should be calculated with the alloy content stated on the inspection
  certificate" [P2] [P4]. Dillinger: preheat calculation is based on "the actual chemical analysis
  shown on the corresponding certificate" [P21].
- **Hardness.** CMC test report: "product description, heat number, chemical analysis and Brinell
  hardness value" per production lot [P12]; Bisalloy certificate hardness "is measured in Brinell"
  [P23]; Dillinger EN 10204 3.1 (R33-XR). SSAB Guarantees: specify on the order whether special
  inspection and which inspection document are needed [P6].

## 8. What a shop like this should adopt

1. **Buy and record by brand and certificate, not by "AR400".** Each traveler names the producer,
   brand grade, heat number and certificate CET; fabrication limits are looked up per brand from
   `fabrication.jsonl`.
2. **Bend table**: for each stocked brand and thickness band, the producer's perp. and par. R/t
   and W/t; for unknown or mixed brands, use the largest value in §1.1 for the class (AR400: 4.0t
   perp. / 5.0t par. to 3/4 in, 5.0t / 6.0t above, from SSAB AR400F). Nest with bend lines
   perpendicular to rolling; mark rolling direction on drop parts.
3. **Edge rule before forming**: grind and round every thermal-cut or sheared edge and hole within
   the bend zone; for flame-cut edges remove at least 1-2 mm (Bisalloy); leave a ground notch
   width at least 10 times its depth (JFE). Forming plate at 68 °F (20 °C) or warmer.
4. **Force**: compute tonnage with the SSAB formula and the producer's tensile; it runs about 13 %
   above BendCalc, a useful margin.
5. **Cutting**: plasma or laser for AR to about 1-1/2 in without preheat; oxyfuel only with the
   producer's preheat (§3.3) or postheat within 60 minutes; slow-cool thick parts under blankets;
   inspect thick oxyfuel-cut AR500 and up again after 48 hours. Waterjet or drilling for small
   features and screen-plate patterns.
6. **Welding**: one WPS family per brand method: single-thickness (SSAB, Dillinger, JFE) or
   combined-thickness (Bisalloy). Low-hydrogen (H4 or H5 equivalent) filler of 70-80 ksi class;
   austenitic 307 or 309 where preheat cannot be reached; record heat input and keep it under the
   SSAB chart maximum for the thinner plate. Qualify by test; AR is not prequalified under D1.1.
7. **No heat on Q&T AR beyond the brand's limit**: no flame straightening, stress relief, hot
   forming or galvanizing. Where the brand is not fixed, a drawing note "Do not heat above 300 °F
   (150 °C) except as the qualified welding procedure requires" sits inside every published
   limit in §6, including Hardox 600 sheet (150 °C) and the DILLIDUR 500 data sheet's 150 °C.
8. **Machining**: carbide by default; HSS-Co only on AR400 and AR450 in a radial drill; thread-mill
   AR550 and up; mill thermal-cut edges at least 2 mm deep.
9. **Incoming hardness check**: Brinell (tungsten carbide ball) on a spot ground below the
   decarburized layer (§7.2), 3 in from any cut edge; no rebound testers for acceptance.

## 9. Discrepancies and errors found in producers' documents

- **thyssenkrupp perdur bend table** [P16]: r/t 5.0 for "Bending line perpendicular to rolling
  direction" and 3.5 for "Bending line in rolling direction". The same document says transverse
  forming is "somewhat more favorable", and the 2021 XAR sheet gave 3.0 perp. and 4.0 par. for the
  same 4-8 mm range [P17]. The columns look swapped; confirm with thyssenkrupp.
- **SSAB cutting brochure** [P4]: "heated to above 900°C (482°F)"; 900 °C is 1652 °F, which the
  next paragraph prints correctly. Its Table 2 is also titled "General features for oxy-fuel
  cutting" while listing plasma.
- **SSAB machining brochure** [P5]: shoulder-milling feed "0.015 – 0.35" mm/tooth for 3-6 mm
  cutters in HiAce, 500 and 500 Tuf, beside 0.01-0.035 for Hardox 550; 0.35 is very likely
  0.035.
- **SSAB Hardox 500 Tuf page** [P7]: "50 J / -40 °C 33 ft-lbs"; the Hardox 450 page prints
  "50 J ... 37 ft-lbs". 50 J is 37 ft-lb.
- **CMC AR235 page** [P12]: Si 0.015 and Cu 0.34, against Si 0.34 and Cu 0.25 on the AR400F page;
  an apparent column shift.
- **CMC hardness**: "Hardness tested on each plate, but not reported" beside "Test Reports ...
  include ... Brinell hardness value" per lot [P12].
- **R33-FW** gave CMC AR400F as 2.5t perp. / 3t par. to 0.315 in and 3t / 3.5t above; that
  agrees with the current pages once CMC's reversed terms are mapped. R33-FW listed CMC as
  "≤0.315 in / >0.315-0.500 in" for AR450F at 3t / 3.5t and 3.5t / 4t, which also agrees.
- **SSAB Welding of Hardox**: R33-FW cited V5 2024; SSAB's download page now serves
  "103 - EN - Welding Hardox wear plate - V4 - 2026" [P2]. The preheat and consumable content is
  unchanged in substance; the Hardox 600 stainless-consumable row now shows 75 °C and 100 °C
  steps [chart].

## 10. Not found

- **Minimum hole diameter and minimum bridge (web) for thermal cutting AR plate**: no producer.
- **Minimum roll diameter, prebend length and rolling springback for AR plate**: no producer.
- **Nucor Invincia data sheet**: the product page gives grades and sizes only; nothing on
  nucor.com's document hub. The NUHEAT sheets used are Nucor's but 2011-2012 and hosted by a
  distributor.
- **CMC preheat, die opening, cutting and machining data**: not on the TruWEAR pages.
- **SSAB AR400F maximum temperature, AR200/AR235 hot-forming limit**: not on the pages.
- **Bend radii for any AR550 or AR600**: every producer says contact them or do not bend.
- **Cleveland-Cliffs and Algoma AR plate**: not searched in this run (R33-FW also found none).
- **thyssenkrupp XAR heavy plate**: current thyssenkrupp program is perdur 4-8 mm sheet only; the
  XAR plate brochures used are 2016-2020 files on third-party hosts.
- **JFE machining data, flatness and thickness tolerances; Dillinger and Bisalloy tolerance
  tables**: not read.
- **HBW-HRC conversion values**: no producer table; ASTM E140 and ISO 18265 not read.
- **A producer statement on hot-dip galvanizing AR wear grades**: none; only independent research
  [S1].

## Sources

All read 2026-12-04. Dates are the document's own.

**Producers**

- [P1] SSAB, *Bending Hardox*, 105-En V3 2023 (file named v3-2024).
  https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf
- [P2] SSAB, *Welding of Hardox*, 103-EN V4 2026.
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf ;
  earlier 103-en V5 2024 compared: https://www.ssab.com/-/media/41dab0f44e084de1ad187e617bf38f79.ashx
- [P3] SSAB, *Recommended interpass/preheating temperature* (web table, undated).
  https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- [P4] SSAB, *Cutting Hardox wear plate*, 106-En V3 2025.
  https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf
- [P5] SSAB, *Machining recommendations for Hardox*, 104-en V2 2024.
  https://www.ssab.com/-/media/files/en/hardox/machining-of-hardox-wear-plate104env22024.pdf
- [P6] SSAB, *Hardox Guarantees*, 155-EN V5 2026.
  https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf
- [P7] SSAB, Hardox product pages (web, undated): 400, 450, 500, 500-tuf, 550, 600, hiace, at
  https://www.ssab.com/en/brands-and-products/hardox/product-program/400 (and /450, /500,
  /500-tuf, /550, /600, /hiace)
- [P8] SSAB, data sheet 2067en *Hardness conversion of thin Hardox wear sheet*, 2026-11-05.
  https://www.ssab.com/-/media/files/en/hardox/2067-en-hardness-conversion-of-thin-hardox-wear-sheet.pdf
- [P9] SSAB, press-brake pages (web, undated): springback, press force, edge and surface
  conditions, air bending, flange height, under
  https://www.ssab.com/en/support/how-to-process/how-to-bend/how-to-press-brake/
- [P10] SSAB, *How to cut* and *20 questions about cutting* (web, undated).
  https://www.ssab.com/en/support/how-to-process/how-to-cut ;
  https://www.ssab.com/en/support/how-to-process/how-to-cut/20-questions-about-cutting
- [P11] SSAB Americas, AR200, AR235 and AR400F pages (web, undated).
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/200 ,
  /235 , /400f
- [P12] CMC, TruWEAR AR235, AR400F, AR450F and AR500F pages (web, undated); AR400F PDF TD-CUS-415
  rev 10/01/2023; AR500F PDF TD-CUS-414 rev 11/13/2019.
  https://www.cmc.com/steel-products/impact-metals/truwear/ar235-plate , /ar400-plate ,
  /ar450-plate , /ar500-plate ;
  https://www.cmc.com/getmedia/65921eab-1f82-4cef-9b7f-c44a521436e4/TruWEAR-400F-Plate.pdf
- [P13] Nucor, *Invincia* (web, undated). https://nucor.com/products/invincia/ ; document hub
  https://nucor.com/resources/documents/
- [P14] Nucor, NUHEAT 400F (November 2011), 450F and 500F (September 2012) data sheets **[S:
  hosted by a distributor]**.
  https://highstrengthplates.com/wp-content/uploads/2021/07/NUHEAT-400-Datasheet-2011-Nov.pdf ;
  .../NUHEAT-450-Datasheet-2012-Sept.pdf ; .../NUHEAT-500-Datasheet-2012-Sept-1.pdf
- [P15] thyssenkrupp Steel, *Product information perdur*, December 12, 2024, version 1.
  https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/perdur_1/thyssenkrupp_perdur_product_information_steel_en.pdf
- [P16] thyssenkrupp Steel, *perdur: Notes on use and processing*, April 2025.
  https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/perdur_1/tk_steel_processing_recommendation_perdur_en.pdf
- [P17] thyssenkrupp Steel, *XAR wear-resistant steels: Processing recommendations* (2016) and
  *Product information XAR* (April 1, 2021) **[S: hosted by a third party]**, read from search
  excerpts. https://sutindoproject.com/wp-content/uploads/2021/12/verschleissfeste_staehle_verarbeitungsempfehlungen_xar_de_und_en.pdf ;
  https://sutindoproject.com/wp-content/uploads/2021/12/thyssenkrupp_xar_product_information_steel_en.pdf
- [P18] Dillinger, *DILLIDUR Properties*, 02/2024.
  https://en.dillinger.de/app/uploads/2024/02/Modul_properties_DILLIDUR_02_2024_neu.pdf
- [P19] Dillinger, *DILLIDUR Processing information: Forming*, 06/2022.
  https://en.dillinger.de/app/uploads/2024/02/Modul_forming_DILLIDUR_06_2022_neu.pdf
- [P20] Dillinger, *DILLIDUR Processing information: Cutting*, 03/2022.
  https://en.dillinger.de/app/uploads/2024/02/Modul_cutting_DILLIDUR_03_2022_neu.pdf
- [P21] Dillinger, *DILLIDUR Processing information: Welding*, 12/2022 (file dated 2025-04-07).
  https://en.dillinger.de/app/uploads/2024/02/Modul_welding_DILLIDUR_12_2022_neu.pdf
- [P22] Dillinger, *DILLIDUR 500* data sheet (German), 10/2023, read from a search excerpt only.
  https://www.dillinger.de/app/uploads/2024/06/DILLIDUR_500_10_2023_D.pdf
- [P23] Bisalloy Steels, *Technical Guide* update v6, file dated 2025-10-09.
  https://www.bisalloy.com/app/uploads/sites/8/2025/09/20251009_bisalloy-technical-guide-update-v6.pdf
- [P24] JFE Steel, *EVERHARD: Welding*, catalog coded 2503 (March 2025).
  https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-012.pdf
- [P25] JFE Steel, *EVERHARD: Bending*, 2503.
  https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-014.pdf
- [P26] JFE Steel, *EVERHARD: Thermal Cutting*, 2503.
  https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-018.pdf
- [P27] JFE Steel, *EVERHARD Abrasion-Resistant Steel Plate*, 2503.
  https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-004.pdf
- [P29] Industeel (ArcelorMittal), *Relia* data sheet, 06/2020, read from a search excerpt only.
  https://industeel.arcelormittal.com/wp-content/uploads/2021/05/DS-WR-RELIA-2020.pdf

**Standards body**

- [P28] AWS, *Welding Digest*, June 2025, "Alternative Methods for Determining Preheat and
  Interpass Temperatures" (R. E. Shaw Jr.). Cites D1.1 Table 5.8, Clause 5.7 and Annex B, and AWS
  D14.8M:2009. https://www.aws.org/magazines-and-media/welding-digest/wd-june-2025-preheat-and-interpass/
  D1.1 itself was not read.

**Secondary [S]**

- [S1] Šmak, M., Kubíček, J., Kala, J., Podaný, K., Vaněrek, J., "The Influence of Hot-Dip
  Galvanizing on the Mechanical Properties of High-Strength Steels", *Materials* 14(18):5219,
  2021-09-10, doi:10.3390/ma14185219. https://pmc.ncbi.nlm.nih.gov/articles/PMC8467660/
- [S2] High Strength Plates & Profiles (distributor), *Knowledge base & downloads*, undated.
  https://highstrengthplates.com/knowledge-base-downloads/
- Nippon Steel, *ABREX Guidelines for Bending* A111en_03_202507, read from a search excerpt only
  (producer, but not one of this run's named producers).
  https://www.nipponsteel.com/product/catalog_download/pdf/A111en.pdf
