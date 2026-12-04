# Verification: R33 international crossref (2026-12-04)

Research for a small US fabricator's engineering team on metric and international equivalents: grades, thicknesses, fasteners, units, machine standards. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| The EU Machinery Regulation 2023/1230 applies from 20 January 2027; the Official Journal text says 14 January, moved by a corrigendum, as the report notes | verified | [EU-OSHA](https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery), [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32023R1230) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Vendor and customer files from anywhere: a metric/imperial and international-standards cross-reference for a US fabricator

Research date: 2026-12-04. Every source was read on that date. Sources marked **[S]** are
secondary: a distributor, a blog, or a reseller's copy of a standard. The rest come from a
standards body, a regulator or the maker of the product. Paywalled standards are cited by their
scope, edition and date from the publisher's page. No clause text is invented.

This note builds on, and does not repeat:

- *standards-welding-materials.md* §4: current ASTM, EN and JIS editions, the A36/S275/SS400 rule
  of thumb, AR plate as a trade name, and the MSG gauge definition.
- *standards-forming-welding.md* §1.1 and §2.7: A227/A228/A229/A401/A313 strength, and EN 10270-1
  in outline.
- *standards-drawing.md* §5.3 and §16.4: decimal comma, projection, ISO 2768/22081, converting
  tolerance limits, and accepting an ISO drawing.
- *standards-welding-materials.md* §1.2 and §7.2: ISO 2553 system A and B, `a` and `z` fillet sizes.
- *autocad-lt.md* (INSUNITS setup) and *pronest.md* §13 (ProNest import units).
- The companion follow-up *standards-galvanized-sheet.md* (A653 Table 1, EN 10346:2026).

---

## One-page summary

1. **No cross-reference table is an approval.** Every pairing below is "nearest", for stated
   reasons: thickness-banded yield, upper vs lower yield, built-in toughness letters, different
   chemistry, gauge length and test location. ASTM A653 and CSA G40.21 both tell you not to mix
   inch and SI values in one order. Accept a substitute only against a mill certificate that
   shows the original drawing's numbers.
2. **Structural plate.** A36 (250 MPa) sits between S235JR/Q235B and S275JR/SS400. A572-50
   (345 MPa) sits just under S355/Q355/350W. Watch three things:
   - **Q345 became Q355 in GB/T 1591-2018**, because China moved from lower to upper yield.
     That raised the figure by 10 to 15 MPa for the same steel.
   - **SS400 has no Charpy requirement.** JIS limits only P and S.
   - **The EN JR/J0/J2 letter and the Chinese B/C/D letter are toughness grades**, not strength
     grades.
3. **"AR400" means four different things.**

   | Plate | Hardness | Where it is measured |
   |---|---|---|
   | Hardox 400, XAR 400, Dillidur 400, NM400 | 370 to 430 HBW | 0.5 to 3 mm or ~1 mm below the surface |
   | US AR400F | 360 to 444 HBW | 0.5 to 3 mm below the surface |
   | JFE-EH400 | 401 minimum | Average of 5 readings at the plate surface |
   | Creusabro 4800 | 350 to 420 HB | Work-hardens about 70 HB in service |

   Industeel says outright: "There exists no engineering standard for plates intended for wear
   resistant applications." China is the exception: GB/T 24186-2022 does standardize NM grades,
   with surface and core hardness and Charpy suffixes D and E.
4. **Stainless.**
   - 304 = 1.4301 = SUS304 = 06Cr19Ni10 (S30408), but EN caps carbon at 0.07 % against ASTM's
     0.08 %.
   - 316/316L: ASTM allows Mo 2.00 to 3.00 %, while 1.4401/1.4404 allow only 2.0 to 2.5 %.
     A "Mo 2.5 % min" requirement needs 1.4435 or 1.4436.
   - Chinese certificates may use the old names: 0Cr18Ni9 is 304, and 00Cr17Ni14Mo2 is 316L.
5. **Spring and music wire tensile bands do not line up.**
   - A227 Class I at 0.020 in. is 1951 to 2227 MPa. That straddles JIS SW-B and SW-C at 0.50 mm.
   - A228 at 0.020 in. is 2413 to 2668 MPa. That straddles SWP-A and SWP-B.
   - EN 10270-1 splits grades by static or dynamic duty (SL/SM/SH vs DM/DH).
   - Oil-tempered A229 and A401 map to EN 10270-2 (FD/TD/VD × C/CrV/SiCr), not to EN 10270-1.
   - Stainless spring wire is EN 10270-3: 1.4310 is the 302 type, with NS or HS tensile levels.
6. **Galvanized coating.**
   - G90 (0.90 oz/ft²) and A653M Z275 are the same minimum by conversion (1 oz/ft² = 305 g/m²).
   - EN 10346 writes the same number as `+Z275` and JIS G 3302 writes `Z27`. All three are total
     of both sides, triple-spot.
   - The single-spot minima differ slightly: G90 0.80 oz/ft² (≈244 g/m²), Z275 235 g/m², Z27
     234 g/m².
   - Base metal: DX51D ≈ CS ≈ SGCC. EN structural grades (S250GD and up) are not the same steps
     as A653 SS grades.
7. **Thickness.** European stock is round millimeters: 3, 4, 5, 6, 8, 10, 12 (or 12.5), 15, 20,
   25 and up. Every common US fraction differs by 1 to 5.5 % from its nearest metric plate.
   - 3/8 in. → 10 mm is +5 %, which changes weight, bend allowance, die choice and slot fits.
   - Gauge does not exist in metric.
   - EN 10029 class A tolerance (8 to 15 mm: −0.5/+0.9 mm) is asymmetric, unlike ASTM A6.
8. **Fasteners.**
   - Near pairs (1/4-20 vs M6, 3/8-16 vs M10, 1/2-13 vs M12) start by hand and then strip.
     Never mix them.
   - ISO 4032 changed four wrench sizes from DIN 934: M10 17 → 16 mm, M12 19 → 18, M14 22 → 21,
     M22 32 → 34. A European machine may carry both.
   - Class 8.8 ≈ SAE Grade 5 and 10.9 ≈ Grade 8 by strength only.
   - ASME B1.1-2024 and ISO 965-1:2026 (April 2026) are the current thread standards.
9. **Units in imported manuals.**
   - "1.250,5" is 1250.5.
   - 1 bar = 14.504 psi. A kgf/cm² gauge reads about 2 % under bar.
   - 1 N·m = 0.7376 lbf·ft.
   - Metric hp (PS/CV) = 0.986 hp.
   - 1 SCFH = 0.472 L/min, but the reference temperature (0 °C vs 60 or 70 °F) moves the figure
     another 5 to 8 %.
   - A preheat *difference* converts ×1.8 with no +32.
   - ISO filler classes start with yield in MPa/10 (G 42, E 42). AWS starts with tensile in ksi
     (ER70, E70).
10. **Imported machines.**
    - CE marking means nothing to OSHA. 29 CFR 1910.303(a) requires electrical equipment to be
      "approved", which in practice means an NRTL listing or a field evaluation.
    - NFPA 79-2024 differs from IEC 60204-1 in ways that need rework before shipment: SCCR on the
      nameplate, listed disconnects, 120 V AC control maximum, wire colors.
    - The EU Machinery Regulation (EU) 2023/1230 applies from **20 January 2027**. The Official
      Journal text said 14 January; a corrigendum moved it.
11. **DXF and STEP.**
    - A DXF carries `$INSUNITS` (group 70; 1 = inches, 4 = millimeters, 0 = unitless) and
      `$MEASUREMENT` (0 English, 1 metric). Unitless (0) is the classic 25.4× error.
    - STEP files carry their units: `SI_UNIT(.MILLI.,.METRE.)`, or `CONVERSION_BASED_UNIT('INCH')`
      defined as 25.4 mm. Trust the factor, not the label.
    - Keep every vendor original untouched, and convert a copy.

---

## 1. Material grade cross-reference

### 1.1 Structural plate

Minimum yield is given for the thinnest band unless noted. Values come from each maker's data
sheet or a copy of the standard (sources in the last column).

| System and grade | Min. yield, thin plate | Yield as thickness grows | Tensile | Built-in toughness | Source |
|---|---|---|---|---|---|
| ASTM A36 | 36 ksi [250 MPa] | single value over a wide range | 58 to 80 ksi | none unless ordered | [not re-read this session] |
| ASTM A572 Gr 50 | 50 ksi [345 MPa] | single value | 65 ksi min | "to be negotiated" | standards-welding-materials §4.1; [S11] |
| EN 10025-2 S235JR | 235 MPa ≤16 mm | 225 (16–40), 215 (40–100), 195 (100–150) | 360–510 | JR 27 J at +20 °C | [P61] |
| EN 10025-2 S275JR | 275 MPa ≤16 mm | 265, 255, 245, 235, 225 | 410–560 | JR +20, J0 0, J2 −20 °C, 27 J | [P61] |
| EN 10025-2 S355J2 | 355 MPa ≤16 mm | 345, 335, 325, 315, 295 | 470–630 | J2 27 J at −20 °C; K2 40 J at −20 °C | [P61][P62] |
| JIS G 3101 SS400 | 245 MPa ≤16 mm | 235 (16–40), 215 (40–100), 205 (>100) | 400–510 | **none**: only P ≤ 0.050 and S ≤ 0.050 are limited | [P63]; [S12] for the bands |
| GB/T 700 Q235B | 235 MPa ≤16 mm (upper yield) | 225, 215, 215, 195, 185 | 370–500 | A none; B +20; C 0; D −20 °C; 27 J | [S13][S14] |
| GB/T 1591-2018 Q355B | 355 MPa ≤16 mm (**upper** yield) | thickness-banded | – | B, C, D, E, F; C/D/E/F at 0/−20/−40/−60 °C | [P4] (unofficial translation) |
| CSA G40.21 44W (300W) | 44 ksi [300 MPa] to 2.5 in. | 40 ksi above 2.5 in. | 64–90 ksi (SSAB); 65–90 (Portland Bolt [S]) | W none; WT has Charpy categories | [P5][S15] |
| CSA G40.21 50W (350W) | 50 ksi [350 MPa] | 46 ksi above 2.5 in. [S] | 65–95 ksi [S] | as above | [S15] |
| AS/NZS 3678-250 | 280 MPa (5–8 mm) | 260 (8–12), 250 (12–50), 240, 230 | 410 min | 250L0: 27 J at 0 °C | [P7] |
| AS/NZS 3678-350 | 360 MPa (≤12 mm) | 350 (12–20), 340 (20–80), 330 (80–100) | 450 min | L0/L15 variants | [P8] |

**Nearest pairs, strength only:**

- A36 ↔ S235JR/S275JR, SS400, Q235B, 44W, AS 250.
- A572-50 ↔ S355JR/J2, Q355B, 50W/350W, AS 350.

**Why each equivalence is approximate**, beyond what *standards-welding-materials.md* §4.2
already lists:

- **Upper vs lower yield.** GB/T 1591-2018 "replace[d] the Q345 steel-grade" with Q355. It
  changed "the lower yield strength to the upper yield strength", raising the index by 10 to
  15 MPa [P4]. The same steel reads 345 or 355 depending on which yield is reported. An old
  Chinese drawing that says Q345 is asking for today's Q355. EN 10025 also uses ReH (upper
  yield) [P61].
- **Toughness is in the name, and is optional elsewhere.**
  - S275**JR** and Q235**B** both promise 27 J at +20 °C. A36 and SS400 promise nothing.
  - CSA 44**W** promises nothing; 44**WT** has a category [S15].
  - Ordering "S355" with no letter is incomplete, and so is "Q235" alone [S13].
- **Test direction and gauge length.** EN 10025-2 reports elongation on L0 = 5.65√S0 [P61].
  SSAB reports CSA plate in 2 in. and 8 in. gauge lengths, transverse [P5]. GB/T 1591 takes
  transverse specimens on plate ≥600 mm wide [P4]. The elongation percentages are not comparable
  across systems.
- **Two unit systems in one standard.** CSA G40.20/G40.21: "any attempt to intermingle the two
  systems of units on any specific purchase of material may result in nonconformance" [P6].
  ASTM A653 says each system "shall be used independently" [P28].
- **Cross-certification exists but is per heat.** Portland Bolt says US mills roll merchant bar
  to meet both A36 and 44W. Its own A36 rounds "cross certify to 44W" [S15]. Ask for a
  certificate that names both specifications; do not assume it.
- **SS400 vs A36.** SS400 is a tensile-defined grade with no carbon limit at all. Nippon Steel's
  table shows only P and S limits [P63]. The A36 pairing rests on similar yield, not on
  chemistry or weldability.

### 1.2 Abrasion-resistant plate: how each brand states "400" and "500"

| Brand and grade | Maker | Guaranteed hardness | Where and how measured | Thickness | Source |
|---|---|---|---|---|---|
| Hardox 400 | SSAB | 370–430 HBW | EN ISO 6506-1, milled surface 0.5–3 mm below surface; one test per heat and 40 t; core ≥90 % of guaranteed minimum | plate 4–130 mm; sheet 2–8 mm (not tested under 2.5 mm) | [P9] |
| Hardox 450 / 500 | SSAB | 425–475 / 470–530 HBW | as above | 0.8–160 / 2–103 mm | [P10] |
| Raex 400 / 450 / 500 | SSAB (Raex brand) | 360–440 / 420–500 / 470–540 HBW | EN ISO 6506-1, milled surface 0.3–3.0 mm below surface; value printed on certificate | 400: sheet 3–8, plate 6–80 mm | [P11][P12] |
| XAR 400 | thyssenkrupp | 370–430 HBW | ISO 6506, about 1 mm below surface; core ≥90 % of minimum up to 35 mm | 3–100 mm (spec 703, **June 2014**: old) | [P13] |
| XAR 450 / 500 | thyssenkrupp | 410–490 / 450–530 HB | "approx. 1 mm below the plate surface" | to 100 mm | distributor handbook [S16] |
| Dillidur 400 / 450 / 500 | Dillinger | 370–430 / 420–480 (≥8 mm; 420–510 under 8 mm) / 470–530 (≤30 mm), 450–530 (>30 mm) HBW | EN ISO 6506-1 **or Leeb (EN ISO 16859-1)** on a ground surface 0.5–2.0 mm below surface; once per heat and 40 t; EN 10204 3.1 certificate | 400: 6–150; 450: 6–100; 500: 8–100 mm | [P14][P15][P16] |
| Creusabro 4800 | Industeel (ArcelorMittal) | 350–420 HB guaranteed, 370 typical | not stated; **work-hardens about +70 HB in service** | 30–120 mm | [P17] |
| JFE-EH400 (EVERHARD) | JFE Steel | **401 HB minimum**, no upper limit | Brinell 3000 kgf, average of 5 values, **at the plate surface** | 6–50 mm | [P18] |
| JFE-EH500 / EH400LE | JFE Steel | 477 min / 410–490 HB | as above | 6–50 / 6–32 mm | [P18] |
| NM400 (GB/T 24186-2022) | Chinese mills | surface 370–430 HBW (≤80 mm), 360–440 (>80–120); core 330–430 | per the standard; D/E suffix adds Charpy at −20/−40 °C, 24 J ≤80 mm | to 120 mm | [S17] (copy of the standard) |
| NM450 / NM500 | Chinese mills | 420–480 (≤80) / 470–540 (≤70) HBW surface; core 375–480 / 420–540 | as above | to 120 / to 100 mm | [S17] |
| AR400F | SSAB Americas | 360–444 HBW | **ASTM A370**, milled or ground surface 0.020–0.118 in. (0.5–3.0 mm) below surface | 0.188–2.00 in. | [P20] |
| AR450F | US mills | not found | – | – | – |
| AR500 | US mills, generic | 477–534 HBW (distributor tables) | "usually tested for surface hardness only" | – | [S18][S19] |

**What this means:**

- **The number is a family name, not a specification.** A Hardox 400 plate at 372 HBW and a US
  AR400F plate at 362 HBW both conform, yet the second would fail a Hardox order. A JFE-EH400
  plate at 455 HB conforms to JFE but is above Hardox 400's range, which can matter for forming
  and cracking.
- **Test location differs:**
  - 0.5 to 3 mm below the surface: Hardox, AR400F.
  - 0.3 to 3 mm: Raex.
  - About 1 mm: XAR.
  - 0.5 to 2 mm: Dillidur.
  - The surface itself: JFE.

  Decarburized skin reads softer, so a surface reading and a sub-surface reading of the same
  plate can differ.
- **Through-hardness is promised differently:**
  - Hardox: core ≥90 % of the minimum.
  - XAR: ≥90 % only up to 35 mm, or the PREMIUM grade above that.
  - NM: core band stated in the standard.
  - Most US AR: surface only [S18].
- **Only China standardizes AR plate.** Industeel: "There exists no engineering standard for
  plates intended for wear resistant applications" [P17]. JFE: EVERHARD is "non-structural",
  specified by chemistry, surface Brinell and toughness, and "not specified and guaranteed by its
  tensile strength and elongation" [P18].
- **Hardness alone is not wear life.** Creusabro reaches its wear rating through alloying and work
  hardening, not delivered hardness [P17].

**Callout that survives a global supply chain** (extends *standards-welding-materials.md* §4.3):

> Abrasion-resistant steel plate, 3/8 in. (9.5 mm), 360–440 HBW per ASTM E10 or EN ISO 6506-1,
> measured 0.5–3 mm below the surface, EN 10204 3.1 certificate or mill test report showing the
> hardness. Approved: [the shop's list]. Equivalent grades only with written approval.

Pick the HBW window deliberately. 370–430 accepts Hardox, XAR, Dillidur and NM400. 360–444
also accepts US AR400F and Raex. Neither window accepts JFE-EH400 unless an upper limit is
waived.

### 1.3 Stainless

| AISI / UNS | EN 10088 name (number) | JIS | GB/T 20878 new name (old name, ISC) | Difference that matters |
|---|---|---|---|---|
| 304 / S30400 | X5CrNi18-10 (1.4301) | SUS304 | 06Cr19Ni10 (0Cr18Ni9, S30408) | C ≤0.08 (ASTM) vs ≤0.07 (EN): EN stock meets ASTM; not always the reverse |
| 304L / S30403 | X2CrNi18-9 (1.4307); older X2CrNi19-11 (1.4306) | SUS304L | 022Cr19Ni10 (00Cr19Ni10, S30403) | ASTM Ni 8–12; 1.4307 Ni 8–10.5; 1.4306 Ni 10–12 |
| 316 / S31600 | X5CrNiMo17-12-2 (1.4401) | SUS316 | 06Cr17Ni12Mo2 (0Cr17Ni12Mo2) | **Mo 2.00–3.00 (ASTM) vs 2.0–2.5 (EN)**; Cr 16–18 vs 16.5–18.5 |
| 316L / S31603 | X2CrNiMo17-12-2 (1.4404); high-Mo X2CrNiMo18-14-3 (1.4435) | SUS316L | 022Cr17Ni12Mo2 (00Cr17Ni14Mo2, S31603) | "316L, Mo ≥2.5 %" needs 1.4435 (or 1.4436 for 316) |
| 302 (spring) | X10CrNi18-8 (1.4310) | SUS302 [not checked] | – | the EN spring-wire grade (EN 10270-3) |

Sources: Outokumpu (EN, ASTM, UNS, JIS, and superseded GB names) [P22]; composition bands and
naming rules [S20]; ISC codes [S21]; 1.4310 composition [P24].

**Why approximate:**

- **EN and ASTM composition bands overlap but are not equal** (table above). Dual-certified
  1.4301/304 or 1.4404/316L stock settles it on one certificate. A single-system certificate may
  not [S20].
- **Chinese mill certificates may print either naming system.** New names (GB/T 20878-2007) lead
  with carbon ×100 (06 = 0.06 %). Old names (GB/T 1220-1992) lead with carbon ×10 (0Cr18Ni9)
  [S20].
- **Cross-reference tables carry errors.** One tool maker's material table lists 304 against
  W.-Nr. 1.4350 and 316L against 1.4435 [S22]. Check the number against EN 10088 or the
  certificate, never against a single chart.
- **JIS splits by product form.** SUS304 bar is JIS G 4303; sheet and plate are JIS G 4304/4305
  [not checked this session]; spring wire is a separate standard (see 1.4).

### 1.4 Spring and music wire

| US (ASTM) | Europe | Japan | Legacy German | Notes |
|---|---|---|---|---|
| A227 Class I (hard-drawn MB) | EN 10270-1 SL or SM | JIS G 3521 SW-A / SW-B | DIN 17223-1 Grade A/B | Carbon bands: A227 0.45–0.85 %; SW 0.24–0.86 %; EN 10270-1 SL/SM/SH 0.35–1.00 % [S23] |
| A227 Class II | EN 10270-1 SM or SH | SW-B / SW-C | Grade B/C | Gibbs and Wermke both list A227 against "10270-1" without a grade [P25][S24] |
| A228 (music) | EN 10270-1 DM or DH (dynamic) | JIS G 3522 SWP-A / SWP-B | Grade D (Hongduk [S23]); Gibbs's table is ambiguous | A228 C 0.70–1.00 %; SWP 0.60–0.95 %; EN DM/DH 0.45–1.00 % [S23] |
| A229 (oil-tempered) | **EN 10270-2** FDC / TDC / VDC (static / medium fatigue / high fatigue) | JIS G 3560 SWO [not checked] | DIN 17223-2 [not checked] | EN 10270-2 diameters 0.50–17.00 (FD), 0.50–10.00 (TD, VD) [P26] |
| A401 (chrome-silicon) | EN 10270-2 FDSiCr / TDSiCr / VDSiCr | JIS G 3560 SWOSC [not checked] | – | [P26] |
| A313 302 / 304 / 316 | **EN 10270-3** 1.4310 (NS or HS), 1.4301, 1.4401 | JIS G 4314 [not checked] | – | EN 10270-3 covers wire up to 10.00 mm; order as "EN 10270-3 – 1.4310-NS – 2,50" [P24] |

Current JIS editions: JIS G 3521:2018 (hard-drawn) and JIS G 3522:2014 (piano wire), from the
JSA 2024 handbook contents [P23]. DIN 17223 is superseded by EN 10270. The withdrawal date was
not found.

**Tensile bands do not line up** (worked example at 0.020 in. ≈ 0.50 mm):

| Wire | Tensile, MPa | Source |
|---|---|---|
| A227 Class I, 0.020 in. | 283–323 ksi = **1951–2227** | Gibbs, in standards-forming-welding §1.1 |
| JIS SW-B / SW-C, 0.50 mm | 1910–2210 / 2210–2500 | [S23][S25] |
| A228, 0.020 in. | 350–387 ksi = **2413–2668** | as above |
| JIS SWP-A / SWP-B, 0.50 mm | 2300–2550 / 2550–2790 | [S23] |
| EN 10270-3 1.4310 NS / HS, 0.40–0.50 mm | 2050–2360 / 2200–2530 | [P24] |

So A227 Class I covers the top of SW-B, and A228 covers both SWP grades. A Japanese "SWP-B"
callout is met only by the upper part of A228's band. Order to the drawing's grade, or get the
designer to accept the certificate's measured tensile.

**Diameter.** Metric wire comes in mm steps (0.50, 0.55, 0.60 … [S25]). A 0.035 in. (0.889 mm)
music wire becomes 0.90 mm, which is +1.2 %. Spring rate goes with d⁴, so that is about +5 %.
In a woven or piano-wire screen it also shifts the opening. Do not round silently.

### 1.5 Galvanized sheet

Coating (all are minimum triple-spot, total of both sides):

| ASTM A653 (inch) | ASTM A653M (SI) | EN 10346 | JIS G 3302 | Single-spot minimum |
|---|---|---|---|---|
| G40 (0.40 oz/ft²) | Z120 | Z100 or Z140 (no Z120 in the list [S27]) | Z12 (120 g/m²) | A653 0.30 oz/ft²; Z120 90 g/m²; Z12 102 g/m² |
| G60 (0.60) | Z180 | Z200 nearest [S27] | Z18 (180) | 0.50 oz/ft²; 150; 153 |
| G90 (0.90) | Z275 | +Z275 | Z27 (275) | 0.80 oz/ft² (≈244 g/m²); 235; 234 |
| G115 (1.15) | Z350 | +Z350 | Z35 (350) | 1.00 oz/ft²; 300; 298 |

Sources: A653 Table 1 (2009 edition on the ASTM store; the current edition is A653/A653M-25 per
ANSI) [P27][P28]; G90 = Z275 by the 305 g/m² per oz/ft² factor [P29]; JIS G 3302 table
[P31][S26]; EN list [S27].

Base metal (nearest; ArcelorMittal's own mapping for EN to ASTM [P30]):

| ASTM A653 | EN 10346 | JIS G 3302 | Note |
|---|---|---|---|
| CS (Type A, B, C) | DX51D+Z | SGCC | DX51D: Rm 270–500 MPa, A80 ≥22 %, no yield requirement [P32] |
| FS | DX52D | SGCD1 [not checked] | |
| DDS / EDDS | DX53D / DX54D | SGCD2/3 [not checked] | |
| SS Grade 230 (33) | S250GD | SGC340? [not checked] | EN number = minimum Rp0.2 in MPa: S250GD 250, S280GD 280, S350GD 350 [P32] |
| SS Grade 255 (37) | S280GD | | ArcelorMittal maps S280GD to SS 255 [P30] |
| SS Grade 340 Class 4 (50) | S350GD | | [P30] |

**Why approximate:**

- **The EN structural grade is always a little stronger than the A653 grade ArcelorMittal pairs
  it with** (250 vs 230 MPa). The mapping is "nearest", not "equal".
- **The coating numbers match, but sampling and per-side rules differ.** A653 has a one-side
  triple-spot minimum (G90: 0.32 oz/ft² per side) [P27]. JIS asks for at least 40 % of the
  single-spot total on either side [S26].
- **Thickness.** Whether a nominal metric coated thickness includes the zinc (EN 10143) was not
  confirmed this session (see *Not found*). US galvanized gauge does include it (galvanized
  10 ga = 0.1382 in. vs 0.1345 in. bare) [S28].
- **EN 10346 has a 2026 edition** that supersedes 2015, with national adoption by April 2027.
  See the companion galvanized note.

---

## 2. Thickness and gauge: what a metric mill supplies against a US call-out

European stock plate is round millimeters. One Belgian stockist lists 2, 2.5, 3, 4, 5, 6, 8, 10,
12, 15, 20, 25, 30, 40 and 50 mm in S235JR [S29]. Another source lists stocked mild steel at 3, 4,
5, 6, 8, 10 and 12.5 mm [S30]. Wear plate follows the same steps: XAR 400 is rolled in 3, 4, 5, 6,
8, 10, 12, 15, 16, 20, 22, 25, 30, 35, 40, 45, 50, 55, 60, 70, 75, 80, 90 and 100 mm [S16].

| US call-out | in. → mm | Nearest metric | Difference | Practical effect |
|---|---|---|---|---|
| 3/16 | 4.763 | 5 | +5.0 % | 7 ga (4.55 mm) is closer, but is sheet |
| 1/4 | 6.350 | 6 | −5.5 % | lighter, less stiff; check bend radius tables |
| 5/16 | 7.938 | 8 | +0.8 % | effectively the same |
| 3/8 | 9.525 | 10 | +5.0 % | heavier; slots and tabs made for 3/8 will not take 10 mm |
| 1/2 | 12.700 | 12 (or 12.5) | −5.5 % (−1.6 %) | 12.5 mm is not stocked everywhere |
| 5/8 | 15.875 | 15 or 16 | −5.5 % / +0.8 % | 16 mm is a wear-plate size; 15 mm is common in S235 |
| 3/4 | 19.050 | 20 | +5.0 % | |
| 1 | 25.400 | 25 | −1.6 % | |
| 1-1/4 | 31.750 | 30 | −5.5 % | 32 mm is uncommon |
| 1-1/2 | 38.100 | 40 | +5.0 % | |
| 2 | 50.800 | 50 | −1.6 % | |
| 3 | 76.200 | 75 or 80 | −1.6 % / +5.0 % | |
| 4 | 101.600 | 100 | −1.6 % | |
| 5 | 127.000 | 130 (Hardox to 130 mm [P9]) | +2.4 % | |

| Gauge (MSG, bare) | in. → mm | Nearest metric sheet | Galvanized gauge |
|---|---|---|---|
| 7 | 0.1793 → 4.55 | 4.5 or 5 | none standard [S28] |
| 10 | 0.1345 → 3.42 | 3.5 (less common) or 3 / 4 | 0.1382 → 3.51 |
| 11 | 0.1196 → 3.04 | 3 | 0.1233 → 3.13 |
| 12 | 0.1046 → 2.66 | 2.5 | 0.1084 → 2.75 |
| 14 | 0.0747 → 1.90 | 2 | 0.0785 → 1.99 |
| 16 | 0.0598 → 1.52 | 1.5 | 0.0635 → 1.61 |
| 18 | 0.0478 → 1.21 | 1.2 / 1.25 | 0.0516 → 1.31 |
| 20 | 0.0359 → 0.91 | 0.9 / 1.0 | 0.0396 → 1.01 |

Gauge values: [S28] [S31]. The MSG basis is 41.82 lb/ft² per inch [S28]. This now confirms
the 10 ga = 0.1345 in. figure that *standards-welding-materials.md* §4.4 marked "from memory".

**Tolerances differ too.**

- EN 10029 (plate ≥3 mm) defaults to class A when none is ordered: −0.3/+0.7 mm on 3–5 mm,
  −0.5/+0.9 mm on 8–15 mm [S30]. A "10 mm" plate can arrive anywhere from 9.5 to 10.9 mm.
- EN 10051:2024 (sheet cut from wide strip, ≤25 mm) uses ± categories A to D by yield strength.
  For example, category A (Re ≤300 MPa) at 4–5 mm and up to 1200 mm wide is ±0.24 mm [P33].
- When a fit or a weight depends on real thickness, name the class on the order.

**What a foreign vendor can supply against a US drawing.** A European or Asian mill rolls these
steps and nothing between them. A drawing that says 3/8 in. AR400 gets 10 mm Hardox 400 from
European stock, or 9.5 mm only from a mill order. SSAB's US AR400F starts at 0.188 in. [P20] and
Hardox at 4 mm [P9]. If the part is ours and the vendor is supplying it, either:

- accept the metric step in writing, and re-check the flat pattern, die opening, nest thickness
  and weight; or
- pay for imported inch plate.

---

## 3. Fasteners and threads

**Standards now current:**

- **ASME B1.1-2024** replaces 2019. Issued 2024-06-28 and "effective 1 yr after" issue. It
  carries UN, UNR and UNJ forms, and classes 1A/2A/3A for external and 1B/2B/3B for internal
  threads [P36].
- **ISO 965-1:2026** (edition 5, April 2026) replaces 2013. It is the tolerance system for ISO
  metric threads to ISO 261 [P35]. The common default is **6H/6g**, nut/bolt "medium" quality.
  6g carries an allowance, like 2A [ISO 965-1:2013 preview contents, P35].
- **ISO 273:1979** (clearance holes, fine/medium/coarse series, M1 to M150) was confirmed again
  in 2024 [P34].

**Near pairs that must never be mixed:**

| Inch (UNC) | Major Ø, mm | Pitch, mm | Look-alike metric | Pitch, mm | Inch hex wrench (ASME B18.2.1) | ISO wrench (DIN, if different) |
|---|---|---|---|---|---|---|
| 1/4-20 | 6.35 | 1.270 | M6 | 1.00 | 7/16 | 10 |
| 5/16-18 | 7.94 | 1.411 | M8 | 1.25 | 1/2 | 13 |
| 3/8-16 | 9.53 | 1.588 | M10 | 1.50 | 9/16 | **16 (DIN 17)** |
| 1/2-13 | 12.70 | 1.954 | M12 | 1.75 | 3/4 | **18 (DIN 19)** |
| 5/8-11 | 15.88 | 2.309 | M16 | 2.00 | 15/16 | 24 |
| 3/4-10 | 19.05 | 2.540 | M20 | 2.50 | 1-1/8 | 30 |
| 1-8 | 25.40 | 3.175 | M24 | 3.00 | 1-1/2 | 36 |

Sources: inch wrench sizes [S32]; ISO 4032 wrench sizes and the four DIN 934 differences (M10,
M12, M14, M22 → 16, 18, 21, 34 mm, against DIN 934's 17, 19, 22, 32) [S33][S34]; DIN 934:1987
itself notes the deviation from ISO 272 for those four sizes [P37]. Pitches are 25.4/TPI.

M10 at 1.5 mm and 3/8-16 at 1.588 mm are close enough to start by hand and far enough to strip
under load. Mixed hardware is the usual cause of "the bolt was loose" on imported machines.

**Tap drill and clearance holes:**

| Metric coarse | Tap drill, mm | ISO 273 clearance fine / medium / coarse, mm | | Inch UNC | Tap drill (≈75 %) | Decimal, in. |
|---|---|---|---|---|---|---|
| M3 × 0.5 | 2.5 | 3.2 / 3.4 / 3.6 | | 1/4-20 | #7 | 0.2010 |
| M4 × 0.7 | 3.3 | 4.3 / 4.5 / 4.8 | | 5/16-18 | F | 0.2570 |
| M5 × 0.8 | 4.2 | 5.3 / 5.5 / 5.8 | | 3/8-16 | 5/16 | 0.3125 |
| M6 × 1 | 5.0 | 6.4 / 6.6 / 7.0 | | 7/16-14 | U | 0.3680 |
| M8 × 1.25 | 6.8 | 8.4 / 9.0 / 10.0 | | 1/2-13 | 27/64 | 0.4219 |
| M10 × 1.5 | 8.5 | 10.5 / 11.0 / 12.0 | | 5/8-11 | 17/32 | 0.5312 |
| M12 × 1.75 | 10.2 | 13.0 / 13.5 / 14.5 | | 3/4-10 | 21/32 | 0.6562 |
| M16 × 2 | 14.0 | 17.0 / 17.5 / 18.5 | | 1-8 | 7/8 | 0.8750 |
| M20 × 2.5 | 17.5 | 21.0 / 22.0 / 24.0 | | | | |
| M24 × 3 | 21.0 | 25.0 / 26.0 / 28.0 | | | | |

Sources: metric tap drills = nominal minus pitch, rounded to a stocked drill [S35][S36]; ISO 273
series [S36]; inch tap drills from Starrett's catalog [P38]. One fastener supplier prints M12
medium/free as 14/15 mm [S37], which disagrees with the ISO 273 values above. ISO 273 is two
pages; buy it rather than trust a chart.

**Recognizing a metric hole on a converted drawing.** Holes at 0.260, 0.354, 0.433, 0.531 or
0.689 in. are 6.6, 9, 11, 13.5 and 17.5 mm: ISO 273 medium clearance for M6, M8, M10, M12
and M16.

**Hex keys for socket head cap screws (ISO 4762, formerly DIN 912):**

| Screw | Key |
|---|---|
| M3 | 2.5 mm |
| M4 | 3 |
| M5 | 4 |
| M6 | 5 |
| M8 | 6 |
| M10 | 8 |
| M12 | 10 |
| M16 | 14 |
| M20 | 17 |
| M24 | 19 |

[P39][S38]. Inch socket head cap screws: 1/4 → 3/16, 5/16 → 1/4, 3/8 → 5/16, 1/2 → 3/8,
5/8 → 1/2, 3/4 → 5/8 [S39].

**Strength classes, minimums:**

| Metric (ISO 898-1) | Rm / Rp0.2 / proof, MPa | Inch | Tensile / yield / proof |
|---|---|---|---|
| 8.8, ≤M16 | 800 / 640 / 580 | SAE J429 Grade 5, 1/4–1 in. | 120 / 92 / 85 ksi (827 / 634 / 586 MPa) |
| 8.8, >M16 | 830 / 660 / 600 | Grade 5, 1–1-1/2 in. | 105 / 81 / 74 ksi |
| 10.9 | 1040 / 940 / 830 | SAE J429 Grade 8 | 150 / 130 / 120 ksi (1034 / 896 / 827 MPa) |
| 12.9 | 1220 / 1100 / 970 | ASTM F3125 Gr A325 / A490 | see *standards-welding-materials.md* §3 |

Sources: [S40][S41]; Fastenal's ISO 898-1 load table (M10 8.8 proof 33.6 kN, 10.9 proof
48.1 kN) [P40].

- The head shows the class number, for example "8.8". SAE grades use radial lines: three for
  Grade 5, six for Grade 8 [S40].
- Strength is close; threads, heads, nuts and holes are not. Changing systems means changing
  the bolt, the nut and usually the hole [S40][S41].

**Reading and ordering replacement hardware on a European or Chinese machine:**

1. **Read the parts list for the standard number, not the description.** Common equivalents:

   | DIN | ISO | Part | Note |
   |---|---|---|---|
   | DIN 912 | ISO 4762 | socket head cap screw | fine thread moved to ISO 12474 [S38] |
   | DIN 934 | ISO 4032 | hex nut | wrench sizes changed; ISO 4032:2023 covers M5–M39 in its main table [S34] |
   | DIN 933 / 931 | ISO 4017 / 4014 | hex bolt | not re-read this session |
   | DIN 125 | ISO 7089 | washer | not re-read this session |
   | DIN 7991 | ISO 10642 | flat socket countersunk | not re-read this session |

   Chinese GB/T numbers (GB/T 70.1, 5783, 6170) are commonly cited as identical to ISO 4762,
   4017 and 4032. Not verified.
2. **Write pitch on every metric order.** "M12" means M12 × 1.75. M12 × 1.25 and M12 × 1.5 are
   fine threads, and ISO 4032 is coarse-only. Fine-thread nuts are ISO 8673 [S34].
3. **Match the strength class and the nut class**, and for stainless the ISO 3506 class (A2-70,
   A4-80). "A2" is a fastener class, not a steel grade [S20].
4. **Keep a metric tool set** at any machine from abroad: 16 and 17 mm, 18 and 19 mm, 21 and
   22 mm, 32 and 34 mm, because the machine may carry DIN and ISO hardware side by side.
5. **Hydraulic and pneumatic fittings** (BSPP, BSPT, metric 24° cone) are another system again.
   They were not researched here (see *Not found*).

---

## 4. Units and conventions in imported manuals and files

### 4.1 Numbers and units

| You see | It means | Convert | Trap |
|---|---|---|---|
| `12,5` / `1.250,5` / `1 250,5` | 12.5 / 1250.5 / 1250.5 | – | In German and most European texts the period groups thousands. A spreadsheet in US locale reads `1.250` as 1.25. |
| MPa, N/mm² | the same unit | 1 MPa = 145.04 psi; 1 ksi = 6.894757 MPa | – |
| bar, bar(g) / barg | gauge pressure | 1 bar = 100 kPa = 14.504 psi | bar(a) is absolute: subtract about 1 bar for gauge |
| kgf/cm² (older Asian gauges) | 98.0665 kPa | = 0.9807 bar = 14.22 psi | about 2 % less than a bar |
| N·m | torque | 1 N·m = 0.7376 lbf·ft = 8.851 lbf·in | kgf·m = 9.80665 N·m on older Japanese and Chinese sheets |
| kW | power | 1 kW = 1.341 hp | PS / CV / ch (metric hp) = 735.5 W = 0.986 hp |
| L/min (gas) | volume flow | 1 SCFH = 0.4719 L/min; 1 L/min = 2.119 ft³/h | Reference conditions differ: European "normal" liters are at 0 °C, US standard cubic feet at 60 °F or 70 °F. At equal pressure, 70 °F vs 0 °C is ×1.077. A flowmeter is calibrated for one gas. |
| °C (preheat, interpass) | temperature | °F = 1.8 × °C + 32 | A **difference** (preheat rise, ΔT) is ×1.8 only: 50 °C rise = 90 °F rise, not 122 °F |
| J (Charpy) | impact energy | 1 ft·lbf = 1.3558 J; 27 J = 19.9 ft·lbf | −20 °C = −4 °F; −40 is the same in both |
| A, A5, A80 (%) | elongation on 5.65√S0, or 80 mm | – | Not comparable with "% in 2 in." or "in 8 in." [P61][P5] |
| HBW / HB / HV / HRC | hardness | conversions are approximate | Brinell scale and test location matter (see 1.2) |

Exact factors from NIST SP 811 Appendix B: lbf·ft → N·m 1.355818; lbf·in → N·m 0.1129848;
psi → kPa 6.894757; hp (550 ft·lbf/s) → W 745.6999; metric hp → W 735.4988; kgf·m → N·m 9.80665;
ft³ → m³ 0.02831685 [P41]. The 1.077 reference-condition ratio is (70 °F = 294.26 K) / 273.15 K,
an ideal-gas estimate. Which reference each gas supplier and flowmeter uses was not checked.

### 4.2 Drawing conventions (pointers, plus what is new)

- **Paper, projection, decimal comma, ISO 2768 vs ISO 22081, envelope vs independency, and
  converting toleranced limits:** see *standards-drawing.md* §2, §4, §5.3, §6 and §16.4.
- **ISO 286 fits** (for example H7/g6): ISO 286-1:2010 was confirmed again in June 2026 and
  remains current. It defines the code system, "basic hole" and "basic shaft" [P42]. Look the
  limits up in ISO 286-2 or a table, then convert the **limits** to inches, not the nominal
  (*standards-drawing.md* §16.4 item 7). A US drawing has no equivalent shorthand. Write the
  converted limits.

### 4.3 Weld symbols (pointer)

*standards-welding-materials.md* §1.2 and §7.2 cover:

- the ISO 2553 dashed identification line (system A);
- `a` (throat) vs `z` (leg), with leg ≈ 1.414 a;
- intermittent n × l (e);
- ISO 4063 process numbers.

Nothing to add, except that Chinese drawings use GB/T 324. Its relation to ISO 2553 was not
checked this session.

### 4.4 Filler metals: AWS against ISO

| AWS | ISO, "A" system (yield-based, Europe) | Example product that carries both | Source |
|---|---|---|---|
| A5.18 ER70S-6 | ISO 14341-A **G 42 4 M21 3Si1** (in CO₂: G 42 4 C1 3Si1 or G 38 2 C1 3Si1) | voestalpine Böhler EMK 6, Q S-6 | [P43][P44] |
| A5.18 ER70S-6 (higher Si/Mn) | ISO 14341-A G 46 5 M21 4Si1 | Böhler EMK 8 | [P44] |
| A5.1 E7018 (H4R) | ISO 2560-A **E 42 4 B 42 H5**; ISO 2560-B E49 18 AP H5 | Lincoln Basic 7018; ESAB Fortrex 7018 | [P45][P46][P47] |
| A5.20 E71T-1C / -1M | ISO 17632-A T 46 2 P C1 1 H5 / T 46 4 P M21 1 H5, or T 42 0 P C1 1 H10 (another product) | Böhler diamondspark 52 RC; Böhler Q 71 RC DG | [P47] |
| A5.9 ER308LSi | ISO 14343-A G 19 9 L Si | various | [S42] |
| A5.9 ER309LSi | ISO 14343-A G 23 12 L Si | ESAB OK Autrod 309LSi | [P48] |
| A5.9 ER316LSi | ISO 14343-A G 19 12 3 L Si | various | [S42] |

**How to read the ISO "A" code.** In G 42 4 M21 3Si1:

| Part | Meaning |
|---|---|
| G | solid wire |
| 42 | 420 MPa minimum *yield* |
| 4 | 47 J at −40 °C |
| M21 | the gas used to classify it |
| 3Si1 | wire chemistry |

- Lincoln's data sheet shows "4" means 47 J at −40 °C: EN ISO minimum 47 J at −40 °C for
  E 42 4 B 42 H5 [P45].
- AWS E70/ER70 means 70 ksi *tensile*. The same Lincoln sheet lists AWS minimum yield 400 MPa
  against ISO 420 MPa, and tensile ≥490 against 500–640 [P45].
- The ISO "B" system (for example E4918) is tensile-based like AWS [P47].
- **One AWS class maps to several ISO classes**, because the ISO code also states toughness,
  gas and hydrogen. ER70S-6 wires are classified G 42 3, G 42 4, G 46 4 or G 46 5 [P44].
  Specify the ISO class the drawing gives, or ask.

### 4.5 Shielding gases: ISO 14175 against trade names

ISO 14175:2008 is still current. It was confirmed in 2023 and replaced EN 439 [P49][S43].

| ISO 14175 | Composition, % by volume | US trade name |
|---|---|---|
| I1 | Ar 100 | argon |
| I3 | Ar + He | Ar/He mixes |
| M12 | Ar + 0.5–5 CO₂ | 98/2 Ar/CO₂ (stainless GMAW) |
| M13 | Ar + 0.5–3 O₂ | 98/2 Ar/O₂ |
| M14 | Ar + 0.5–5 CO₂ + 0.5–3 O₂ | tri-mix |
| M20 | Ar + 5–15 CO₂ | 90/10 ("C10") |
| M21 | Ar + 15–25 CO₂ | 75/25 ("C25"), 80/20, 82/18 |
| M24 | Ar + 5–15 CO₂ + 0.5–3 O₂ | |
| C1 | CO₂ 100 | straight CO₂ |
| R1 | Ar + 0.5–15 H₂ | Ar/H₂ |

Sources: ranges [S43][S44]; BOC's own product list maps 80/20 Ar/CO₂ to M21 and 100 % Ar to I1
[P50]. The two secondary tables disagree on M20's lower bound (0.5 % or 5 % CO₂); read it from
the standard. The full designation is written, for example, `ISO 14175 – M21 – ArC – 18`, which
means 18 % CO₂ [S44].

---

## 5. Machine safety and electrical standards in imported machine documentation

| You will see | What it is | Current edition (publisher) | US counterpart |
|---|---|---|---|
| CE mark, EC/EU Declaration of Conformity citing 2006/42/EC | EU Machinery Directive | applies until the Regulation takes over | none: "The CE mark is unrelated to the requirements for product safety in the United States" (OSHA) [P51] |
| Regulation (EU) 2023/1230 | EU Machinery Regulation, directly applicable | adopted 2023-06-14; **applies 20 January 2027**; machinery placed on the market before then follows 2006/42/EC [P1]. The Official Journal text says 14 January 2027 [P2]; the Commission notes a corrigendum to the dates [P1]. | – |
| EN ISO 12100 | risk assessment and risk reduction (type A) | ISO 12100:2010, confirmed 2022; "Expected to be replaced by ISO/DIS 12100.3 within the coming months" [P52] | ANSI B11.0-2023 (type A) [P53] |
| EN 60204-1 / IEC 60204-1 | electrical equipment of machines, up to 1000 V AC | IEC 60204-1:2016+AMD1:2021 (edition 6.1), stability date 2027 [P54] | **NFPA 79-2024** [P55]; **UL 508A** for the control panel (edition not checked) |
| EN 12622 | hydraulic press brakes | BS EN 12622:2009+A1:2013 [P56] | **ANSI B11.3-2022**, power press brakes [P53][P57] |
| EN ISO 17916 | thermal cutting machines (plasma, oxy-fuel; gantry, cantilever, table) | ISO 17916:2016, confirmed 2026. Excludes "electrical requirements for plasma power supplies" and laser radiation [P58]. | **ANSI Z49.1:2021** (welding and cutting safety; excludes equipment design) [P59] |

**Where an IEC 60204-1 panel stops conforming to NFPA 79**, per a compliance consultant [S45]
and a wire-color study [S46]:

- **SCCR.** NFPA 79 puts the short-circuit current rating on the machine nameplate, and the
  available fault current at the supply must not exceed it. IEC 60204-1 puts it in the
  documentation. IEC 60204-1 itself lists UL 508A Supplement SB as the US method for short-circuit
  ratings [P54].
- **Disconnect.** NFPA 79 permits listed device types only. The common IEC 60947-3 switch-
  disconnector is not one of them [S45].
- **Control voltage.** NFPA 79 caps AC control circuits at 120 V, with narrow exceptions. A
  European 230 V control circuit is rebuilt: transformer, coils, valves and lamps [S45].
- **Grounding.** NFPA 79 requires a wire-type equipment grounding conductor and does not accept
  the backplate or DIN rail as the path [S45].
- **Wire colors.**
  - Protective conductor: NFPA 79 green, or green with yellow stripes, green predominant;
    IEC green-and-yellow.
  - Grounded AC conductor: NFPA 79 white or gray; IEC blue.
  - Circuits live with the main disconnect off: orange.
  - The NFPA committee rejected allowing blue for the grounded conductor in 2021 [S46].
- **Arc-flash warning** to ANSI Z535.4 is required by NFPA 79, with no IEC equivalent [S45].

**What the law requires in the US.** 29 CFR 1910.303(a): "conductors and equipment … shall be
acceptable only if approved, as defined in § 1910.399" [P60].

- In practice, "approved" means certified by an OSHA-recognized NRTL (UL, CSA, Intertek and
  others) to a **US** test standard.
- The two alternatives are inspection by the local electrical authority, or test data kept by
  the employer for custom equipment [P51].
- OSHA told a Canadian panel builder that CSA approval to a *Canadian* standard was not enough.
  The equipment had to be certified to the US standard, UL 508 [P66].
- OSHA's authority is over the employer, not the seller [P51]. The shop, not the importer,
  carries the citation.

**Before installing an imported machine:**

1. **In the quote, ask for**:
   - an NRTL listing of the machine, or at least of the control panel (UL 508A);
   - NFPA 79 compliance;
   - an SCCR on the nameplate;
   - 120 V AC control;
   - US supply voltage and 60 Hz;
   - English manuals and schematics;
   - a US-standard plug or disconnect.

   NFPA 79 permits IEC-style schematics "by agreement between builder and user" [S45], so put
   that in writing if you accept it.
2. **Supply.** Check the nameplate voltage and frequency against the shop's service. A motor
   built for 50 Hz runs about 20 % faster on 60 Hz (synchronous speed = 120 f / poles), so
   spindle, pump and fan speeds change. Get the builder's written statement that the machine is
   rated for the US supply. Do not rely on a transformer and hope.
3. **Inspection.** If there is no NRTL mark, budget for a field evaluation by an NRTL, and ask
   the local electrical inspector before the machine arrives. The National Electrical Code's
   industrial machinery article (Article 670) applies to the installation. Its 2026 text was not
   read.
4. **Guarding and procedures.**
   - Press brakes: compare the European safeguarding (light curtains, EN 12622) against ANSI
     B11.3-2022.
   - Plasma tables: compare ISO 17916 against Z49.1 fume, noise and open-circuit-voltage
     guidance. Plasma can reach 400 V DC open circuit (Z49.1, E11.2.3.1) [P59].
   - Write the lockout points into the shop's energy-control procedure.
5. **Keep the EU Declaration of Conformity and the risk assessment.** They are evidence of design
   intent, and the risk assessment is useful for training. They do not substitute for OSHA
   approval.

---

## 6. DXF, DWG and STEP files from metric sources

**Detecting units in a DXF.** The HEADER section stores each variable as group 9 (the name)
followed by its value [P67]:

| Variable | Group | Values |
|---|---|---|
| `$INSUNITS` | 70 | 0 unitless, 1 inches, 2 feet, 4 millimeters, 5 centimeters, 6 meters … 21–24 US survey units |
| `$MEASUREMENT` | 70 | 0 English, 1 metric |
| `$LUNITS`, `$LUPREC` | 70 | display format and precision only |

- `$INSUNITS` is officially "default drawing units for AutoCAD DesignCenter blocks", so it
  scales inserts [P67].
- `$MEASUREMENT` chooses the imperial or metric hatch and linetype files [P67][S47].
- The two are independent. A file can say `$INSUNITS 4` with `$MEASUREMENT 0` [S47].
- **The coordinates themselves carry no unit.**

Quick check without CAD:

```bash
grep -A2 '\$INSUNITS' part.dxf      # prints the name, " 70", and the code
grep -A2 '\$MEASUREMENT' part.dxf
```

In Python with `ezdxf` (`doc.header.get("$INSUNITS", 0)`). A file with no `$INSUNITS` entry
(older R12-style DXF) is unitless.

**Rules for an incoming DXF or DWG:**

| Header says | Do this |
|---|---|
| `$INSUNITS = 4` | Import as millimeters. In ProNest, set File units to Millimeter for that import only, or convert first (*pronest.md* §13). |
| `$INSUNITS = 1` | Import as inches. |
| `$INSUNITS = 0` or missing | **Measure a known feature before trusting any scale.** A plate dimension that is a round number in mm (1500.000, 12.000, a 6.6 or 11.0 hole) is metric. One that is a fraction or 0.0625-step decimal is inch. |

- Scaling is exactly ×25.4 (inch → mm) or ×(1/25.4) = 0.0393700787 (mm → inch). Never 0.03937
  rounded: on a 3 m plate that alone is about 0.0015 in. short.
- Scale around 0,0 so the origin does not move.
- In AutoCAD LT, see *autocad-lt.md* (INSUNITS 1 for our own drawings; a metric DWG inserted as
  a block auto-scales only if both files carry INSUNITS).

**STEP.** A STEP file declares its length unit in the representation context:

- Millimeters: `SI_UNIT(.MILLI.,.METRE.)`.
- Inches: `CONVERSION_BASED_UNIT('INCH', …)`, whose factor is `LENGTH_MEASURE_WITH_UNIT(25.4, mm)`.
- "The string 'INCH' is a label. What makes it an inch is the 25.4" [S48].

A STEP import therefore normally arrives at the right size. Check one known dimension anyway.
The part document's display units are a separate setting from the geometry's size. How
SOLIDWORKS 2026 chooses them on import was not checked.

**Keep the metric original:**

1. Save the vendor's file unchanged in a read-only *vendor original* folder, with its date and
   source. Never re-save it from CAD.
2. Convert a copy. Name it so the units are visible, for example `<part>_IN.dxf`.
3. Add a note on our drawing or nest: "Converted from <file>, millimeters, ×1/25.4. Vendor
   original governs."
4. When the vendor revises the part, compare against their new original, not against our
   converted copy.
5. Mark any inch dimension derived from a metric drawing "REFERENCE"
   (*standards-drawing.md* §16.4 item 7).

---

## What a shop like this should adopt

1. **A one-page "foreign grade" acceptance rule.** Substitute a foreign grade only when the mill
   certificate (EN 10204 3.1 or MTR) shows yield in the right thickness band, toughness if the
   drawing needs it, and chemistry. Never accept on a cross-reference table alone. Make the
   upper vs lower yield point (Q345/Q355) explicit.
2. **AR plate called by HBW window, test depth and test standard**, not by "AR400". Keep an
   approved-brand list per window (370–430 or 360–444), and decide whether JFE-type "401 minimum"
   plate is acceptable.
3. **Stainless orders that name both systems** ("304/1.4301 dual-certified") and state Mo ≥2.5 %
   when 316/316L corrosion margin matters.
4. **Wire orders that name the grade and the tensile range**, never "music wire" or "spring wire"
   alone. A metric diameter is a design change, not a substitution.
5. **Galvanized orders written in one system:** "A653 CS Type B G90", or "EN 10346 DX51D+Z275",
   never a mix.
6. **A metric thickness table** beside the ProNest material list and the SOLIDWORKS gauge
   tables, so a metric job is quoted and nested at its real thickness.
7. **A metric fastener kit and a labeled bin per imported machine**, with the parts list's
   DIN/ISO numbers, pitch, class and wrench size, including both 16/17 and 18/19 mm.
8. **A pre-purchase checklist for imported machines:** NRTL listing or field-evaluation budget,
   NFPA 79, SCCR, 120 V control, US voltage and 60 Hz, English documentation, and inspector
   contacted before delivery.
9. **A DXF/STEP intake step:** read `$INSUNITS`, measure one known feature, archive the original,
   convert a copy, and note the conversion.
10. **A units card at the welding and maintenance stations:** bar/psi, N·m/lbf·ft, kW/hp,
    L/min/SCFH with the reference-condition warning, °C/°F with the ΔT rule, ISO 14175 gas codes,
    and the ISO vs AWS filler reading rule.

## Questions this raises for the owner

1. Which foreign material grades have customers actually specified in the past two years?
   Answer from Epicor Kinetic part and quote records, searched for "S355", "Q235", "SS400", "NM"
   and "1.4".
2. When a customer drawing calls a metric plate thickness, does the shop quote the metric step or
   the nearest inch plate, and who approves it? Answer from the quoting engineer and past
   customer correspondence.
3. Which AR brands are on the shop's approved list today, and does it accept JFE-type minimum-only
   hardness or US AR400F's 360–444 window? Answer from purchasing records and supplier mill
   certificates on file.
4. Do customers abroad order screens in metric wire diameters or apertures? If so, which wire
   standards (EN 10270-1/-3, JIS G 3521/3522) appear on their drawings? Answer from customer
   drawings in the engineering files.
5. Which imported machines does the shop run? Does each carry an NRTL mark, and is it on a 50 Hz
   or 60 Hz design? Answer from the machine nameplates and purchase files.
6. Is there a metric tool set and hardware stock for each imported machine, including both DIN
   and ISO wrench sizes? Answer from maintenance.
7. Does ProNest's material library include metric thicknesses with their own cut charts, or are
   metric jobs nested at the nearest inch thickness? Answer from ProNest's material and
   thickness list.
8. Where are vendor original files kept today, and has a part ever been cut at 25.4× or 1/25.4
   scale? Answer from the engineers and from the nest and scrap records.
9. Is any planned machine purchase landing in Europe-sourced documentation after 20 January
   2027, when declarations will cite Regulation (EU) 2023/1230 instead of 2006/42/EC? Answer
   from capital purchase plans.

## Not found or unverified

- A36's minimum yield and tensile (36 ksi; 58–80 ksi) were not re-read from ASTM this session.
- GB/T 1591-2018: the Q355B Charpy temperature (+20 °C) and the thickness-banded yields beyond
  ≤16 mm were not read. Only an unofficial translation was available.
- CSA 44W tensile: SSAB says 64–90 ksi and Portland Bolt says 65–90 ksi. Not reconciled.
- AR450F hardness range (US mills); Nucor NuHeat and Invincia hardness ranges.
- Raex plate thickness: the product page says sheet 3–8 and plate 6–80 mm; the 2024 handout
  says 2–80 mm. Not reconciled.
- JIS G 3560 (oil-tempered), JIS G 4314 (stainless spring wire) and the JIS stainless sheet and
  plate standard numbers were not checked.
- DIN 17223 withdrawal date. The DIN 17223-1 grade letter Gibbs gives for music wire could not be
  parsed.
- Whether EN 10143 / EN 10346 nominal thickness includes the zinc coating.
- The EN 10346 coating list (Z100, Z140, Z200 …) comes from a distributor, not the standard's
  table. JIS SGCD and SGC grade mapping to A653 FS/DDS/SS was not checked.
- The current UL 508A edition. NEC (NFPA 70) 2026 Article 670 text.
- ISO 14175 M20 lower bound (0.5 or 5 % CO₂): secondary sources disagree.
- GB/T 324 (Chinese weld symbols) against ISO 2553. GB/T fastener-to-ISO identity.
- DIN 933/931/125/7991 to ISO mapping was not re-read.
- Hydraulic and pneumatic fitting systems (BSPP/BSPT, ISO 8434-1 24° cone, JIC, NPT) on
  imported machines: not researched.
- How SOLIDWORKS 2026 sets document units on STEP import.
- Gas supplier and flowmeter reference conditions (60 °F vs 70 °F vs 0 °C).
- The Machinery Regulation date: the EUR-Lex consolidated text was not opened to confirm the
  corrigendum's wording. The Commission and EU-OSHA both say 20 January 2027 [P1][P3].

## Sources

All read 2026-12-04.

**Primary** (standards bodies, regulators, makers; some hosted by a third party, noted):

- [P1] European Commission, Machinery: https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en
- [P2] Regulation (EU) 2023/1230, EUR-Lex: https://eur-lex.europa.eu/eli/reg/2023/1230/oj/eng
- [P3] EU-OSHA, Regulation 2023/1230: https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery
- [P4] GB/T 1591-2018, English translation by a reseller (unofficial), hosted by a university library: https://sutlib2.sut.ac.th/sut_contents/H176055.pdf
- [P5] SSAB, CSA 44W: https://www.ssab.com/en-ca/brands-and-products/commercial-steel/structural-steel/csa-g40-21-13/44w
- [P6] ANSI webstore, CSA G40.20-13/G40.21-13 (R2023): https://webstore.ansi.org/standards/csa/csag4020201321r2023
- [P7] BlueScope XLERPLATE 250 (Sept 2026): https://cdn.dcs.bluescope.com.au/download/250-xlerplate-steel-datasheet
- [P8] BlueScope XLERPLATE 350 (Sept 2026): https://cdn.dcs.bluescope.com.au/download/350-xlerplate-steel-datasheet
- [P9] SSAB, Hardox 400: https://www.ssab.com/en/brands-and-products/hardox/product-program/400
- [P10] SSAB, Hardox product program: https://www.ssab.com/en-us/brands-and-products/hardox/product-program
- [P11] Raex AR400: https://www.raexsteel.com/en/product-portfolio/abrasion-resistant-steel/raex-400
- [P12] Raex handout 4003 (2024): https://www.raexsteel.com/-/media/files/en/raex/4003en-raex-abrasion-resistant-steels-handout.pdf?m=20240701073048
- [P13] thyssenkrupp XAR 400 material specification 703 (June 2014, Spanish), hosted by a distributor: https://adler.cl/wp-content/uploads/2022/09/xar_400_es.pdf
- [P14] Dillinger, DILLIDUR properties (02/2024): https://en.dillinger.de/app/uploads/2024/02/Modul_properties_DILLIDUR_02_2024_neu.pdf
- [P15] DILLIDUR 450 data sheet (11/2023): https://en.dillinger.de/app/uploads/2024/06/DILLIDUR_450_11_2023_E.pdf
- [P16] DILLIDUR 500 data sheet (10/2023): https://en.dillinger.de/app/uploads/2024/06/DILLIDUR_500_10_2023_E.pdf
- [P17] Industeel, Creusabro 4800 (11/2022): https://industeel.arcelormittal.com/wp-content/uploads/2023/01/DS-WRS-Creusabro-4800-11-2022.pdf
- [P18] JFE EVERHARD catalog (hosted by a distributor): https://www.totalsteel.com.au/assets/files/brochures/jfe-eh-catalogue.pdf ; JFE Technical Report No. 11: https://www.jfe-steel.co.jp/en/research/report/011/pdf/011-06.pdf
- [P20] SSAB, AR400F: https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f
- [P21] Nucor plate: https://nucor.com/products/plate/
- [P22] Outokumpu, Steel grades, properties and global standards: https://www.outokumpu.com/-/media/from-sharepoint/documents/product/outokumpu-steel-grades-properties-global-standards.pdf
- [P23] JSA handbook 2024 contents (JIS G 3521:2018, G 3522:2014): https://webdesk.jsa.or.jp/link/lib/eng_hb2024/index/313746.pdf
- [P24] SIST EN 10270-3:2012 preview: https://preview.sist.si/sist-preview/30610/fa0cca4f41ba4e95956d0de6c0b9a63f/SIST-EN-10270-3-2012.pdf
- [P25] Gibbs Wire, specification cross-reference: https://www.gibbswire.com/pdf/specification-cross-reference.pdf
- [P26] SIST EN 10270-2:2012 preview: https://cdn.standards.iteh.ai/samples/30609/561a799621ad44bc94b2c93da73393b4/SIST-EN-10270-2-2012.pdf
- [P27] ASTM A653/A653M-09 (Table 1): https://store.astm.org/a0653_a0653m-09.html
- [P28] ASTM A653/A653M-23 (superseded by -25 per ANSI): https://store.astm.org/a0653_a0653m-23.html ; https://webstore.ansi.org/standards/astm/astma653a653m23
- [P29] GalvInfo Center, GalvInfoNote 1.1 rev 4.0: https://www.galvinfo.com/wp-content/uploads/sites/8/2021/01/GalvInfoNote-1-1-Rev-4-0.pdf
- [P30] ArcelorMittal, catalog E20 (hot-dip galvanized): https://industry.arcelormittal.com/catalogue/E20/EN
- [P31] Nippon Steel, U023en (JIS G 3302 excerpt): https://www.nipponsteel.com/product/catalog_download/pdf/U023en.pdf
- [P32] EN 10346:2015 (public record copy, Australian government): https://www.industry.gov.au/sites/default/files/adc/public-record/558_-_non-confidential_attachemnt_1_-_en10346-2015.pdf
- [P33] SIST EN 10051:2024 preview: https://cdn.standards.iteh.ai/samples/73783/a87527b3fa36497fb790813ebdbd2c28/SIST-EN-10051-2024.pdf
- [P34] ISO 273:1979: https://www.iso.org/standard/4183.html
- [P35] ISO 965-1:2026: https://www.iso.org/standard/87889.html ; ISO 965-1:2013 preview: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+965-1-2013.pdf
- [P36] ASME B1.1-2024: https://www.asme.org/codes-standards/find-codes-standards/b1-1-unified-inch-screw-threads-un-unr-thread-form ; front matter: https://www.asme.org/wwwasmeorg/media/codes-standards/find-codes/c-t_b1_1_2024.pdf
- [P37] DIN 934:1987 (hosted copy): https://www.plaraditaly.it/sites/default/files/download/DIN934.pdf
- [P38] Starrett catalog, tap drill table: https://www.starrett.com/dms/flipbooks/Cat-33/inc/html/582.html
- [P39] Brighton-Best, metric socket head cap screws (ISO 4762): https://www.brightonbest.com/download/pds/PDS_Metric_Socket_Hex_Head_Cap_Screws.pdf
- [P40] Fastenal, torque-tension ISO 898-1: https://crafter.fastenal.com/static-assets/pdfs/technical-resources/Torque-Tension-Relationship-for-Metric-Fasteners-Property-Class-4.6-8.8-10.9-12.9.pdf
- [P41] NIST SP 811 Appendix B.8/B.9: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8
- [P42] ISO 286-1:2010: https://www.iso.org/standard/45975.html
- [P43] voestalpine Böhler Q S-6 (ER70S-6): https://weldingshop.voestalpine.com/US/en_US/documents/download/UERTIELDlkhMRVIgUVM2X1VTLnBkZnxPbmxpbmV8dm9lc3RQcm9kdWN0Q2F0YWxvZzAyNTA=
- [P44] voestalpine Böhler solid wires: https://www.voestalpine.com/welding/global-en/products/product-search/solid-wires/
- [P45] Lincoln Electric, Basic 7018: https://ch-delivery.lincolnelectric.com/api/public/content/ca8a19838277409e8bbbb44c40e13760?v=3b2bf3a5
- [P46] ESAB, Fortrex 7018: https://www.esab.com/gb/eur_en/products-solutions/product/filler-metals/mild-steel/stick-electrodes-smaw/fortrex-7018/
- [P47] voestalpine, welding consumables manual (Colombia, 2024): https://www.voestalpine.com/highperformancemetals/colombia/app/uploads/sites/268/2024/08/Manual-Consumibles-Soldadura-COL-2024NP.pdf
- [P48] ESAB, OK Autrod 309LSi: https://esab.com/us/nam_en/products-solutions/product/filler-metals/stainless-steel/mig-wires-tig-rods-gmaw-gtaw/ok-autrod-309lsi/
- [P49] ISO 14175:2008: https://www.iso.org/standard/39569.html
- [P50] BOC (Linde), shielding gas brochure: https://static.prd.echannel.linde.com/wcsstore/IE_BOC_Industrial_Ntl_Store/pdf/downloads/shielding-gas-brochure410_80125.pdf
- [P51] OSHA, NRTL program FAQ: https://www.osha.gov/nationally-recognized-testing-laboratory-program/frequently-asked-questions
- [P52] ISO 12100:2010: https://www.iso.org/standard/12100
- [P53] B11 Standards, current standards: https://www.b11standards.org/current-standards
- [P54] IEC 60204-1:2016+AMD1:2021 CSV: https://webstore.iec.ch/en/publication/71256 ; consolidated preview: https://elstandard.se/documents/preview/2780601
- [P55] NFPA 79: https://www.nfpa.org/codes-and-standards/nfpa-79-standard-development/79
- [P56] BSI, BS EN 12622:2009+A1:2013: https://knowledge.bsigroup.com/products/safety-of-machine-tools-hydraulic-press-brakes
- [P57] B11 scopes (B11.3-2022): https://www.b11standards.org/b11scopes
- [P58] ISO 17916:2016: https://www.iso.org/standard/60991.html
- [P59] AWS, ANSI Z49.1:2021 (free download): https://pubs.aws.org/content/free_downloads/AWS-Z49-2021.pdf
- [P60] eCFR, 29 CFR 1910.303: https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-S/subject-group-ECFR63ab49e215d9639/section-1910.303
- [P66] OSHA interpretation, 2004-05-11: https://www.osha.gov/laws-regs/standardinterpretations/2004-05-11-1
- [P67] Autodesk, DXF HEADER section group codes (2026): https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DXF/files/GUID-A85E8E67-27CD-4C59-BE61-4DC9FADBE74A.htm
- [P61] ArcelorMittal, EN 10025-2:2019 mechanical properties: https://constructalia.arcelormittal.com/files/TABLE_2--4a1f0f9ee9cee8d2be6aedc3dbd3e4e0.pdf
- [P62] voestalpine, hot-rolled strip range (March 2025): https://www.voestalpine.com/stahl/en/content/download/18949/file/Hot-rolled-steel-strip-voestalpine-EN-130325.pdf
- [P63] Nippon Steel, U001en hot-rolled sheets (JIS G 3101): https://www.nipponsteel.com/product/catalog_download/__icsFiles/afieldfile/2025/09/11/U001en.pdf


**Secondary [S]:**

- [S11] Haskins Steel, ASTM vs CSA comparison: https://haskinssteel.com/wp-content/uploads/2024/05/ProductBook_ResourcesOnly.pdf
- [S12] H2ABC, SS400 to JIS G 3101-2024: https://www.h2abc.com/material/detail.php?mid=azhlNWIxMzU4MTI%3D
- [S13] steelstandart.com, Q235: https://steelstandart.com/grade/q235/
- [S14] MetalMate, Q235B: https://metalmate.ai/grades/q235b/
- [S15] Portland Bolt, CSA G40.21: https://www.portlandbolt.com/technical/specifications/csa-g40-21/
- [S16] Jacob-Bek / thyssenkrupp distributor handbook (XAR): https://www.jacob-bek.de/_legacy/UCPthyssenkruppBAMXJacobBek/assets.files/pdf/produkte/stahl-flachprodukte/werkstoffhandbuch-stahl-flachprodukte.pdf
- [S17] GB/T 24186-2022, copy hosted by a seller: https://www.chinasteelplates.com/uploads/39961/files/GBT-24186-2022-NM500-NM450-NM400.pdf ; seller summary: https://sinometalzg.com/nm400-nm450-nm500-wear-resistant-steel-plate/
- [S18] Chatham Steel, AR plate: https://www.chathamsteel.com/tables/plates-sheets/abrasion-resistant-steel-plate.pdf
- [S19] Kloeckner Metals, AR plate: https://www.kloecknermetals.com/products/steel-plate/abrasion-resistant-steel-plate/
- [S20] Ekinsun, stainless grade equivalents: https://www.ekinsun.com/materials/stainless-steel-grade-equivalents/
- [S21] Wuxi Jinie, GB/ISC comparison table: https://www.wxjnjs.com/metal-comparison-table
- [S22] Mitsubishi Materials, material cross-reference (stainless): https://www.mitsubishicarbide.net/contents/mmus/enus/html/product/technical_information/information/material_4.html
- [S23] Hongduk / KIS spring wire catalog (hosted by a distributor): https://sapacciai.com/wp-content/uploads/2024/12/KIS-CATALOGO-2019-Spring-Wire-High-carbon-Hongduk.pdf
- [S24] Wermke Spring, cross-reference: https://www.wermkespring.com/spring-wire-specification-cross-reference-table/
- [S25] Asada, JIS G 3521 hard-drawn wire: https://www.asada-metal.co.jp/products/hard-drawn-steel-wires
- [S26] Sekidou Kouhan, JIS G 3302:2022 coating table: https://www.sekidou-kouhan.com/kouzai-zukan/g/sgh340.html
- [S27] mesteel, zinc coating mass: https://mesteel.com/product-info/carbon-steel/hot-dip-galvanized/zinc-coating-mass
- [S28] Fabora, sheet metal gauge chart: https://www.faboraplatform.com/resources/sheet-metal-gauge-chart
- [S29] IJzermagazijn, steel plates: https://www.ijzermagazijn.be/en/products/structural-steel/steel-plates
- [S30] iteraio, standard stock sizes: https://iteraio.com/en/standard-stock-sizes/
- [S31] Continental Steel & Tube, gauge chart: https://www.continentalsteel.com/wp-content/uploads/continental-steel-gauge-and-weight-chart-tabloid-1.pdf
- [S32] Component Solutions Group, hex cap screw chart: https://www.componentsolutionsgroup.com/bolt-size-chart/
- [S33] HBS Fasteners, DIN 934 / ISO 4032: https://hbsfasteners.nl/standards/din-934-iso-4032
- [S34] HexFastener, DIN 934 vs ISO 4032: https://hexfastener.com/blogs/resources/din-934-vs-iso-4032
- [S35] ARNELL, metric tap drill chart: https://b2b.arnell.de/en/lp/tap-drill-size-chart-metric
- [S36] e-utilio, metric threads: https://e-utilio.ro/en/reference/metric-threads-drill-sizes/
- [S37] Optimas, tapping and clearance sizes: https://optimas.com/technical-resources/tapping-sizes/
- [S38] datumcalc, ISO 4762 dimensions: https://datumcalc.com/socket-head-cap-screw-dimensions/
- [S39] SizePlate, shop wall set: https://sizeplate.com/shop-wall-set/
- [S40] FlowUtil, bolt property class chart: https://flowutil.com/tables-charts/bolt-property-class-chart
- [S41] Turn2Engineering, bolt grade chart: https://turn2engineering.com/charts-and-tables/bolt-grade-chart
- [S42] Novametal, stainless welding wire: https://novametalgroup.com/novametal-products/stainless-steel-welding/
- [S43] Energas, ISO 14175 gases: https://www.energas.co.uk/applications-and-industries/welding/iso14175-compliant-welding-gases
- [S44] DURUM, gases to DIN EN ISO 14175: https://durmat.com/en/faq-help-information/schutzgase-nach-din-en-iso-14175/
- [S45] Advolo, NFPA 79 vs EN 60204-1 (2026-10-21): https://www.advolocorp.com/en/us-compliance/nfpa-79/
- [S46] LADX, control panel wire colors (2026-10-12): https://ladx.ai/resources/control-panel-wire-colour-codes
- [S47] Autodesk Community, units in DXF: https://forums.autodesk.com/t5/autocad-forum/units-settings-within-dxf-files/m-p/7417774
- [S48] *Inside the STEP File*, chapter 6 (contexts and units): https://jchultarsky.github.io/step-book/chapters/06-contexts-units.html
