# Verification: R34 branded grades and Hardox (2026-12-04)

Research for a small US fabricator's engineering team on branded abrasion-resistant grades worldwide, and whether Hardox differs from generic AR plate. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that team's lead; the
company's own grades and answers are kept privately. The data file the text names is merged, with
the other three R34 files' data, into `2026-12-04-R34-ar-plate-data.jsonl` (307 rows; its first
key, `dataset`, names the file each row came from). The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| Hardox 400 plate comes 2 to 130 mm thick, with guaranteed through-thickness hardness, and needs no preheat for welding up to 20 mm | verified | [SSAB, Hardox 400](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) |
| Hardox 400 plate bends to R/t 3.0 across and 4.0 along the rolling direction at 8 to under 20 mm, die opening 14t, and 4.0 / 5.0 / 16t at 20 to under 50 mm; the Hardox 450, 500 and 500 Tuf rows match too | verified, in both the bending brochure and the guarantee | [SSAB, Bending of Hardox wear plate (105, v3, 2024)](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf), [SSAB, Hardox Guarantees (155, v5, 2026)](https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf) |
| Hardox 400 plate under 8 mm bends to R/t 2.5 / 3.0 | partly: that is the 2026 guarantee (class D); the 2024 bending brochure recommends 3.0 / 3.5. The two rows carry both in their notes | as above |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Branded wear plate, and whether Hardox is "just AR400/AR500" (2026-12-04)

Research run for a US fabricator of screening media and wear parts. Every source was read on
2026-12-04. Producer documents are primary. Secondary pages are marked [S]. Numbers are quoted
as the producer prints them. Inch values are converted from millimeters (1 in = 25.4 mm) unless
the producer prints inches. The structured data is in `branded-grades.jsonl` in this folder:
120 rows, one per producer grade and thickness band.

This run extends, and does not repeat, `2026-12-04-R33-international-crossref.md` §1.2 (the
"how each brand states 400 and 500" table), `2026-12-04-R33-forming-and-welding.md` §2–3
(AR400F, AR450F and AR500 sources, Hardox bending and preheat) and
`2026-12-04-R33-machine-practice.md` §1.9 and §3.5 (cutting and rolling AR plate).

## The answer first

**Hardox is not a different kind of steel from AR400 or AR500, but it is not just a trade name
either.** Hardox 400, 450 and 500 are low-carbon, boron-bearing, quenched or quenched-and-tempered
martensitic plate. So are SSAB's own AR400F, Algoma's AlgoTuf, Dillinger's DILLIDUR and China's
NM grades. What SSAB sells under the name is a set of published guarantees that a generic AR400
or AR500 order does not carry:

1. **A narrower, located hardness window.** Hardox 400 is 370–430 HBW, measured 0.5–3 mm below
   the surface. A generic AR400F is typically 360–440 or 360–444 HBW. A Hardox 400 plate always
   satisfies an AR400 order. A generic AR400 plate at 362 HBW does not satisfy a Hardox 400 order.
2. **A core-hardness guarantee at every thickness.** Hardox's core is at least 90 % of the
   guaranteed minimum, up to 160 mm (6.3 in). Algoma, the main Canadian maker, warns that AlgoTuf
   400F "may" soften below 360 HBW in the core at 2.25 in and thicker.
3. **Guaranteed thickness, flatness and bend radius.** Hardox's plus thickness tolerance is about
   half of EN 10029 Class A. Its flatness is 3–4 mm per meter against EN 10029's 8–11 mm. Bend
   radii are a guarantee class, not a recommendation. Hardox's minus thickness tolerance is
   **larger** than ASTM A6's 0.01 in, so a Hardox plate may legally be thinner than an
   A6-tolerance plate.
4. **A published maximum carbon equivalent for each thickness band.** This makes the preheat
   predictable before the mill test report arrives.

**Where they are effectively interchangeable:** wear liners and wear parts under about
3/4 in (20 mm) that are cut, drilled and welded or bolted, but not bent to a tight radius, where
the hardness windows overlap. In that zone the data shows no property difference that a
fabricator can measure, and abrasive wear life tracks surface hardness.

**Where they are not interchangeable:**

- Parts bent near the minimum radius. Only Hardox, and few others, guarantees a radius.
- Plate thicker than about 2 in, where generic core hardness is not promised.
- Impact or structural duty. Only Hardox 500 Tuf, HiAce and HiTuf carry a *guaranteed* Charpy
  value. Hardox 400, 450 and 500 give typical values only, the same as most generic AR.
- Any drawing or customer that names Hardox.

**For a North-America-only buyer:** SSAB makes Hardox in Mobile, Alabama. It is melted in an
electric arc furnace, cast and rolled in-line, and quenched there. SSAB does not publish which
grades and thicknesses each mill supplies. Hardox thicker than 3 in, Hardox sheet, and possibly
Hardox 500 Tuf are likely imported from Sweden or Finland. Nucor Invincia (USA) and Algoma
AlgoTuf (Canada) are North-American branded alternatives. See [Made in North America?](#made-in-north-america).

## Five findings worth acting on

1. **Hardox 400, 450 and 500 have no guaranteed toughness.** Their impact energy is "measured upon
   agreement" and the published figure is "typical" [B1–B3]. The grades with a guarantee are
   Hardox 500 Tuf (27 J transverse at −40 °C to 8 mm, at −20 °C above that), HiAce and HiTuf
   [B4][B9][B8]. Several rivals do guarantee toughness on their 400-class plate:
   - voestalpine durostat 400: 27 J at −40 °C, 5–50 mm [V1].
   - thyssenkrupp perdur 400: 27 J at −20 °C [T1].
   - JFE EVERHARD C400LE: ≥27 J at −40 °C [J1].
   - Nippon Steel ABREX 400LT: ≥27 J at −40 °C [N1].
   - China's NM400D and NM400E: 24 J [G1].
2. **thyssenkrupp XAR plate no longer exists.** The Duisburg-Hüttenheim heavy-plate mill rolled
   its last order on 2021-03-18 [T3]. What remains is cut-to-length sheet, 4–8 mm, now sold as
   perdur 400/450 [T1]. XAR 300, HT, 500, 600 and PREMIUM on old drawings must be substituted.
   Raex 300 is also gone from SSAB's Raex portfolio [R1].
3. **SSAB's own generic AR400F is less bendable on paper than Hardox 400.** For 8–19 mm, Hardox
   400 guarantees R/t 3.0 across the rolling direction [B11]. SSAB recommends 4.0t for AR400F in
   0.1875–0.75 in [B12]. Algoma, Raex, Dillinger, Salzgitter, voestalpine and CMC all publish
   about 3t for 400-class plate in that range, as recommendations rather than guarantees.
4. **Hardox's thickness guarantee is two-sided, and it differs from ASTM A6.** Take 1/2 in
   (12.7 mm) plate:
   - Hardox: −0.5/+0.4 mm (−0.020/+0.016 in) [B11].
   - EN 10029:2010 Class A: −0.5/+0.9 mm [E1].
   - ASTM A6: −0.01 in (0.25 mm) and +0.03 in (0.76 mm) for widths to 108 in [A1][S].

   Hardox is lighter on average than an A6 plate, but may be 0.020 in under nominal. A wear
   drawing that relies on an A6 minimum thickness should state the minus tolerance.
5. **Two producer documents contradict themselves or each other:**
   - JFE's catalog C1E-004-14 gives ≥21 J for EVERHARD-C500LE, while JFE's web page gives ≥27 J
     [J1][J2].
   - The DILLIDUR 450 data sheet prints "35 J at −40 °C (−4 °F)"; −40 °C is −40 °F [D3].

   Also, secondary tables of EN 10029 Class A still circulate the withdrawn 1991 values
   (for example −0.4/+0.8 mm at 3–5 mm) [S].

## How to read the tables and the data file

- **Bend direction is normalized.** "Across" (the JSONL's `transverse`) means the bend line
  runs perpendicular to the rolling direction, which is the easier direction. "Along" (the
  JSONL's `longitudinal`) means the bend line runs parallel to it. Producers word this
  differently, and each JSONL row's `note` quotes the producer's own wording:
  - SSAB: "Transverse to rolling direction" is the easier direction.
  - Bisalloy: "T = bend axis at right angles to rolling direction".
  - Algoma: "transverse ... across the grain".
  - Nippon Steel: "L-direction" = bending axis perpendicular to rolling.
  - CMC: "Transverse radius is the bend line **parallel** to rolling direction", the opposite.
- **Hardness** is the guaranteed window unless a row says typical. **Yield, tensile, Charpy** are
  typical unless marked GUARANTEED or minimum.
- **"Origin:"** in each JSONL `note` gives the country of melt and the class: North American,
  European or other.

## Made in North America?

Only three branded lines are stated, by the producer, to be melted and rolled in North America:
Hardox from SSAB Alabama, Nucor Invincia and NuHeat, and Algoma's AlgoTuf and AlgoWear.
Everything else is European or other.

| Brand | Country of melt (and rolling) | Class | Producer's own statement and caveats |
|---|---|---|---|
| **Hardox** (SSAB) | Sweden (Oxelösund), Finland, **USA (Mobile AL)** | **North American when the mill test report shows SSAB Alabama**; otherwise European | See the notes below the table |
| SSAB AR400F, AR200, AR235 (generic) | USA (SSAB Americas) | North American | Covered in R33 forming-and-welding §2.1; mill not stated per grade [B12] |
| **Nucor Invincia 400/450/500** | **USA** | North American | "Melted and manufactured in the USA", electric arc furnace, 3/16–6 in thick [U1]. Nucor also makes NuHeat 400F/450F/500F/550F quenched and tempered, 0.1875–2 in at Hertford County NC [U2]. No hardness window or data sheet published |
| **Algoma AlgoTuf 400F/450F/500, AlgoWear 400** | **Canada (Sault Ste. Marie, ON)** | North American | "End-to-end manufacturing process from steelmaking through to heat treatment" [L1]. Stock size 96 × 288 in through distributors [L2] |
| Cleveland-Cliffs HARDWEAR 400F/450F/500F | USA (mill not named) | North American (unverified) | Secondary list only [S1]; no Cleveland-Cliffs data sheet found |
| CMC TruWEAR AR400F/450F/500F | Processed at Pell City AL; melt not stated on the sheet | North American processing; melt to confirm | CMC sheet rev. 10/01/2023 [S2]; see R33 forming-and-welding §2.1 |
| Raex (SSAB) | Finland: "produced at the SSAB Plant in Raahe" [R2] | European | No North American stocking found |
| perdur (formerly XAR) | Germany (Duisburg coil), cut to length in Antwerp, Belgium [T2] | European | Sheet 4–8 mm only |
| DILLIDUR | Germany (Dillingen/Saar) [D1] | European | — |
| BRINAR | Germany (Salzgitter AG; Ilsenburg quench line) [Z1] | European | — |
| durostat | Austria (Linz; LD converter melt) [V1][V3] | European | — |
| Creusabro | France (data sheets name the Le Creusot plant as contact; melt shop not stated) [I1] | European | — |
| EVERHARD | Japan (works not named) [J1] | Other | — |
| ABREX | Japan (works not named) [N1] | Other | — |
| BISALLOY | Australia: quenched at Unanderra NSW; feed plate from basic oxygen steelmaking, mill not named [K1] | Other | — |
| NM360–NM600 (GB/T 24186) | China (e.g. NISCO Nanjing, HBIS) [G2][G3] | Other | — |

Notes on Hardox origin:

- SSAB's mill in Mobile was "qualified to produce the full range" of Hardox "based on the
  facility's equipment capabilities" (2017 press release) [B13].
- Hardox is "produced in Sweden, the USA and Finland" (2024) [B14].
- Genuine Hardox comes "directly from SSAB's mills in Sweden and the US" [B15].
- The Mobile and Montpelier plate mills roll 3/16–3 in plate, from 6 in slabs cast in-line
  after the electric arc furnace, with quench-and-temper lines at Mobile. That is SSAB's 2015
  brochure, an old document [B16].
- **So Hardox over 3 in (76 mm) is inferred to be Swedish**: Hardox 400 to 130 mm, 450 to
  160 mm, 500 to 103 mm, and HiTuf. Sheet under 3/16 in is inferred to be Nordic. Both are
  inferences, not SSAB statements.
- SSAB's 2025 Capital Markets Day lists an "ongoing investment in Mobile for a tempering line
  (supporting e.g. Hardox 500 Tuf)" [B17]. The 2025 press release puts the investment at
  $74 million, finishing in 2027 [B18]. The same deck claims "proven technical feasibility" of
  Hardox 500 Tuf and HiAce via the US electric arc furnace route. **The share of 500 Tuf now made
  in the US is not published.**

**How to buy North American Hardox:** order "Hardox [grade], melted and manufactured in the USA"
and require the mill test report to name SSAB Alabama as the place of melting and rolling. SSAB
publishes no per-grade origin, so this has to be confirmed per order with SSAB or the
distributor.

**Price and stocking signals found** (the only ones published):

- SSAB says the most common Hardox grades and sizes ship "in less than 48 hours" from SSAB mills
  or nearby SSAB stock [B1].
- SSAB's 2025 article gives a *relative* cost example, in unstated currency units: plate price
  3,800 for AR400, 4,400 for AR450 and 5,000 for Hardox 500 [B19]. It is marketing, not a price
  list.
- A Chinese seller quotes NM400/450/500 at 720–930 USD/t FOB Shanghai [S3]. Tariffs and freight
  are not included.
- No North American stocking program was found for Raex, DILLIDUR, Creusabro, EVERHARD, ABREX,
  BISALLOY, BRINAR or durostat.

## Grade by grade

Thickness is in mm with inches in brackets. The full chemistry, carbon equivalent, Charpy,
preheat and source for each band are in the JSONL.

### SSAB Hardox (Sweden, Finland, USA)

Hardness test for every grade except Extreme: EN ISO 6506-1, on a milled surface 0.5–3 mm
(0.020–0.118 in) below the surface for plate, or 0.3–2 mm for sheet. One test per heat and 40 t.
Sheet under 2.5 mm is not tested; its hardness is converted from tensile strength. Every grade
states "Minimum core hardness is 90 % of the guaranteed minimum hardness." Delivery is quenched,
or quenched and tempered [B1].

| Grade (data sheet, date) | Thickness, mm [in] | HBW guaranteed | Typical yield | Impact energy (Charpy V) | Max C | Bend class (plate) | Heat limit |
|---|---|---|---|---|---|---|---|
| 400 (151en, 2023-08-15) | sheet 2–8; plate 4–130 [0.157–5.118] | 370–430 | 1100 MPa (159 ksi) | 45 J at −40 °C typical | 0.32 | D, to <50 mm | 250 °C (482 °F) |
| 450 (168en, 2024-10-09) | CR sheet 0.8–2.1; sheet 2–8; plate 3.2–160 [0.126–6.299] | 425–475 to 80 mm; 410–475 to 103; 390–475 to 160 | 1250 MPa (181 ksi) | 50 J at −40 °C typical | 0.26 | E | 250 °C |
| 500 (152en, 2023-08-16) | sheet 2–7; plate 4–103 [0.157–4.055] | 470–530 to 32 mm; 450–540 to 103 | 1400 MPa (203 ksi) | 37 J at −40 °C typical | 0.30 (plate) | F | 250 °C |
| 500 Tuf (2069en, 2025-12-15) | sheet 2–7; plate 4–38.1 [0.157–1.500] | **475–505** | 1370 MPa (198 ksi) | **27 J guaranteed transverse** at −40 °C (3–8 mm) or −20 °C (8.1–38.1 mm) | 0.30 | E | 250 °C |
| 550 (169en, 2019-01-31) | 8–65 [0.315–2.559] | 525–575 | not published | 30 J at −40 °C typical | 0.44 | none | 250 °C |
| 600 (159en, 2026-06-16) | sheet 2.5–6; plate 6–65 | 570–640; 550–640 above 51 mm | not published | not published | 0.47 | none | 250 °C plate, 150 °C (302 °F) sheet |
| HiTuf (170en, 2018-06-25) | 40–160 [1.575–6.299] | 310–370 | 850 MPa (123 ksi) | **40 J at −40 °C guaranteed transverse** | 0.20 | none | 450 °C (842 °F) |
| HiAce (2070en, 2026-06-16) | sheet 3–6; plate 4–100 | 425–475 | 1250 MPa (181 ksi) | **27 J at −20 °C guaranteed transverse** (3–39.9 mm) | 0.26; Cr up to 5.10 | E | "Often retains ≥90 %" hardness to 400 °C (752 °F), not guaranteed |
| Extreme (171en, 2017-10-18) | 8–19 [0.315–0.748] | none; 57–63 HRC typical | not published | not published | 0.47 | none | 150 °C (302 °F) |

Other Hardox notes:

- HiTemp: its product URL now redirects to the HiAce page.
- Typical carbon equivalent rises with thickness: Hardox 400 plate goes from CET 0.24 (CEV 0.39)
  at 4–7.9 mm to CET 0.41 (CEV 0.89) at 80–130 mm. The page also states maximum values per band
  [B1].

#### Hardox bending guarantee

From *Hardox Guarantees* 155-en v5 2026 [B11]. The guarantee is a one-step 90° bend measured
after unloading, in dies with rolls, without lubrication. SSAB says it conforms to and exceeds
EN ISO 7438.

| Class | Product | Thickness | Punch R/t across rolling | Punch R/t along rolling | Die opening W/t |
|---|---|---|---|---|---|
| A | 400, 450, HiAce, 500 Tuf sheet | 2–<4 mm / 4–8 mm | 3.0 / 3.0 | 4.0 / 3.5 | 12 |
| B | 450 CR sheet | 0.8–<2.1 mm | 4.0 | 4.0 | 12 |
| C | 500 sheet | 2–7 mm | 3.5 | 4.0 | 12 |
| D | 400 plate | <8 / 8–<20 / 20–<50 mm | 2.5 / 3.0 / 4.0 | 3.0 / 4.0 / 5.0 | 12 / 14 / 16 |
| E | 450, 500 Tuf, HiTemp, HiAce plate | <8 / 8–<20 / ≥20 mm | 3.0 / 3.5 / 4.5 | 3.5 / 4.5 / 5.0 | 12 / 14 / 16 |
| F | 500 plate | <8 / 8–<15 / 15–<20 / ≥20 mm | 3.5 / 4.0 / 4.5 / 5.5 | 4.5 / 4.5 / 5.0 / 6.0 | 12 / 14 / 14 / 16 |

Note what is not covered:

- Hardox 400 plate of 50 mm and thicker has no bending guarantee.
- Hardox 550, 600, Extreme and HiTuf have no bend class.
- The die widths are "guidelines and may vary somewhat without affecting bending results".

### SSAB Raex (Finland)

From the Raex product pages and data sheets 2064en, 2065en and 2066en, all dated 2024-09-11
[R1][R2], and handout 4003 v3.1, 2024 [R3].

- **Hardness test:** EN ISO 6506-1 on a milled surface 0.3–3.0 mm below the surface. The value
  is printed on the certificate. **There is no core-hardness statement.**
- **Delivery:** "quenched".
- **Flatness:** "max 6 mm/m" for plate and sheet.
- **Thickness tolerance:** EN 10029 Class A for plate; EN 10051 Category A for sheet.
- **Toughness:** Charpy 30 J at −40 °C, typical, "not shown in material certificate".

| Grade | Thickness, mm | HBW | Typical yield / tensile | Bend R/t, across / along (t ≤ 20 mm) |
|---|---|---|---|---|
| Raex AR400 | sheet 3–8; plate 6–80 | 360–440 | 1100 / 1250–1300 MPa (159 / 181–189 ksi) | 3 / 4 (W 12 sheet, 14 plate) |
| Raex AR450 | sheet 3–8; plate 6–80 | 420–500 | 1200–1250 / 1450 MPa | sheet 3 / 4; plate 4 / 5 |
| Raex AR500 | sheet 3–7; plate 6–80 | 470–540 to 20 mm; 450–540 above | 1300–1400 / 1600–1650 MPa | sheet 3.5 / 4; plate 5 / 6 (W 14) |

Raex's data sheet uses "transverse" and "longitudinal" without defining them. Raex 300 has been
withdrawn: the page returns 404 and the portfolio lists only AR400, AR450 and AR500.

### thyssenkrupp XAR, now perdur (Germany)

- **Current product:** perdur 400 and perdur 450, cut-to-length sheet 4.0–8.0 mm, cut in
  Antwerp [T1][T2]. Guaranteed hardness 370–430 and 420–480 HBW, measured "approx. 1 mm below
  the sheet surface".
- **Guaranteed toughness:** KV minimum 27 J at −20 °C in the rolling direction.
- **Typical values:** perdur 400 has 1100 MPa yield, 1300 MPa tensile and 11 % elongation;
  perdur 450 has 1200 MPa, 1450 MPa and 10 %.
- **Bending** (XAR product information 2021-04-01 v0 [T4][S]):
  - XAR 400: r/t 3.0 with the bending line perpendicular to rolling, 4.0 parallel; die width 10/10.
  - XAR 450: r/t 4.0 / 4.5; die width 10/12.
  - "No preheating is required for welding or cutting." Do not heat above 250 °C.
- **Historical plate range** (2015 brochure [T5][S]):
  - XAR 300: normalized, 4–50 mm, ≥270 HBW.
  - XAR HT: 40–100 mm, 310–370 HBW.
  - XAR 400 and 450: 4–100 mm, 370–430 and 420–480 HBW.
  - XAR 400 PREMIUM, 450 PREMIUM and 500 PREMIUM: 40–100 mm, with core hardness and Charpy
    guaranteed.
  - XAR 400 W: for service up to 400 °C.
  - XAR 500: 4–100 mm, 470–530 HBW.
  - XAR 600: 4–50 mm, >550 HBW.
  - XAR 400's core hardness was ≥90 % of the minimum only to 35 mm (spec 703, 2014).
- **Status:** all the plate grades ended with the Hüttenheim closure in 2021 [T3].
- **Contradiction:** the 2021 sheet describes the product as "thermomechanically rolled with
  accelerated cooling"; the perdur page says "Quenched (Q)".

### Dillinger DILLIDUR (Germany)

From the properties module 02/2024 [D1], data sheets of 10/2023 to 09/2024 [D2–D6], and the
forming module 06/2022 [D7].

- **Hardness test:** Brinell to EN ISO 6506-1, **or Leeb to EN ISO 16859-1**, on a ground
  surface "in general 0.5–2.0 mm" below the surface. Once per heat and 40 t. EN 10204 3.1
  certificate.
- **Thickness tolerance:** EN 10029 Class A.
- **Core:** "Through-hardened version on request" for 400 and 500. No core guarantee is printed.
- **Product type:** "not intended for safety relevant components".

| Grade | Thickness, mm | HBW | Charpy (longitudinal, indicative unless stated) | Bend R/t across / along; W/t | "Without substantial drop in hardness" |
|---|---|---|---|---|---|
| IMPACT | 40–150 | 310–370 | **30 J at −40 °C minimum** at t/4 | 3 / 4; 9 / 12 | 500 °C (932 °F) |
| 325 L | 6–100 | ≥280 / ≥260 / ≥240 by thickness; 325 nominal | 20 J at −20 °C | 5 / 6; 14 / 16 | 500 °C |
| 400 | 6–150 | 370–430 | 40 J at −40 °C | 3 / 4; 10 / 12 | 200 °C (392 °F); 250 °C briefly |
| 450 | 6–100 | 420–510 (<8 mm); 420–480 | 35 J at −40 °C | 3.5 / 4.5 (<20 mm); 4.5 / 5 (≥20 mm); 14 | 200 °C |
| 500 | 8–100 | 470–530 (≤30 mm); 450–530 | 30 J at −40 °C | 7 / 9; 16 / 20 | 150 °C (302 °F); 200 °C briefly |
| 550 | 10–100 | 520–580 (≤51 mm); 500–580 | 25 J at −40 °C | "only with limitations" | 175 °C (347 °F) |
| 600 | 15–60 | 560–610 | 15 J at −40 °C | "only with limitations" | 175 °C |

DILLIDUR 500's bend radius of 7t across rolling is the most conservative of any 500-class
plate here. The "400V/500V" names do not appear in any current Dillinger document.

### Industeel Creusabro (France)

Industeel states: "There exists no engineering standard for plates intended for wear resistant
applications" [I1]. The concept differs from water-quenched martensitic plate:

- A mixed bainite-martensite structure with retained austenite (the TRIP effect) that
  work-hardens "about +70 HB" in service.
- Up to 450 °C (842 °F) service, and hot forming at 450–550 °C.

| Grade (data sheet) | Thickness, mm | Guaranteed HB | Typical values | Bend ri, across / along | Thermal cutting preheat |
|---|---|---|---|---|---|
| 4800 (11/2022) | 3–150 (sizes table); 30–120 (Charpy footnote) | 350–420 | 370 HB; 900/1200 MPa; 50 J at −40 °C | 3t / 4t; V ≥ 12t | 150 °C (302 °F) above 60 mm or plate below 10 °C |
| 8000 (12/2022) | plate 5–100; coil 3.17–6 | 430–500; **27 J at −20 °C guaranteed** (20–100 mm) | 470 HB; 1250/1630 MPa | 5t / 6t | 150 °C above 40 mm |
| Dual (04/2025) | 10–50 | none published; "≈ 450/490 HB typical" | 480 HB; 18 J at −20 °C | **100t cold** | 150 °C over 35 mm |

- Flatness is 5 mm/m for plate.
- Creusabro M (02/2025) is a 12–14 % manganese (Hadfield) plate at 180–240 HB, not a
  martensitic wear plate.

### JFE Steel EVERHARD (Japan)

From catalog C1E-004-14 (PDF dated 2025-02-28) [J1] and the product page [J2]. JFE states that
EVERHARD is "manufactured for non-structural application": chemistry, surface Brinell and
toughness are specified, and "Tensile strength and elongation ... are not specified and
guaranteed."

- **Hardness test:** Brinell (29.42 kN), average of 5 points, "after grinding about 0.5 mm from
  the surface". Once per heat and thickness.
- **Dimensions:** JIS G 3193.
- **Core:** "Core hardness could be guaranteed if customer would request" (LE grades).

| Grade | Thickness, mm | HBW guaranteed | Charpy guaranteed | Bend R/t perpendicular / parallel (C1E-014-04) |
|---|---|---|---|---|
| C340 | 38–160 | 340 ± 30 | — | 3.0 / 4.0 |
| C400 / C400LE | 5–101.6 | 400 ± 30 | LE: ≥27 J at −40 °C, 12 mm and up | 3.5 / 4.5 |
| C450 / C450LE | 5–101.6 / 5–80 | 450 ± 25; LE 410–475 above 50.8 mm | LE: ≥27 J at −40 °C | 4.5 / 5.5 |
| C500 / C500LE | 5–101.6 / 5–80 | 500 ± 40; LE 450–540 above 50.8 mm | LE: **≥21 J (catalog) or ≥27 J (web page)** | 5.5 / 6.5 |
| C550 | 6–32 | 550 ± 40 | — | "not recommended" |
| C600 | 6–25.4 | 600 ± 40 | — | "not recommended" |
| SP (titanium carbide) | 5–65 | ≥401 | — | 5.5 / 6.5 |

- The older EVERHARD-400 (401 HB minimum, no upper limit) "will continue to be available for
  ordering".
- When bending, preheat to about 20 °C if the shop is at 0 °C or below, but never above 200 °C
  (392 °F).

### Nippon Steel ABREX (Japan)

From data sheet A108en (2022) [N1], catalog A010ec_06_202509 [N2] and bending guide
A111en_03_202507 [N3].

- **Hardness test:** JIS Z 2243 after grinding off the decarburized layer, about 0.7 mm. Average
  of 3 points.
- **Core:** "increasing the thickness ... will lead to a slight decrease in the hardness of the
  central portion". No core guarantee.

| Grade | Thickness, mm | HBW | Charpy | Typical at 25 mm |
|---|---|---|---|---|
| ABREX 400 | 6 (4.5)–100 | 360–440 | — | 1025/1259 MPa; Pcm 0.27, CEV 0.49 |
| ABREX 400LT | 6 (4.5)–60 | 360–440 | **≥27 J at −40 °C** | 1035/1274 MPa at 19 mm |
| ABREX 450 | 6 (4.5)–50 | 410–490 | — | 1192/1469 MPa |
| ABREX 450LT | 6 (4.5)–50 | 410–490 | **≥27 J at −40 °C** | 1089/1465 MPa |
| ABREX 500 | 6 (4.5)–50 | 450–550 | — | 1373/1552 MPa |

- **Bending:** "L-direction" means the bending axis runs perpendicular to the rolling direction,
  and it is the recommended direction.
  - The only radius stated in text is ABREX 400: L-bend at 4.5t or more.
  - ABREX 450 and 500 L, and all C-direction values, can only be read off a bar chart: about 5t
    and 5.5t L, and about 5.5–6.5t C.
  - "ABREX 600 is not recommended to be bent."
- The 2025 catalog lists three standard grades and two high-toughness grades. ABREX 600 and
  500LT, which appear in a 2014 technical report, are not in it.

### Bisalloy (Australia)

From the wear data sheets (2020–2026) and Technical Guide V5, 2025-09-15 [K1][K2].

| Grade | Thickness, mm | HB | Typical | Charpy |
|---|---|---|---|---|
| Wear 320 | 5–100 | 320–360 | 970/1070 MPa | 35 J at −40 °C typical |
| Wear 400 | 6–100 | 370–430 | 1070/1320 MPa, 14 % | 35 J typical |
| Wear 450 | 6–100 | 425–475 | 1150/1400 MPa | 30 J typical |
| Wear 450 Plus | 6–100 (data sheet 8–100) | 425–475 (8–40 mm); 420–475 (>40 mm) | 1150/1400 MPa | **27 J at −40 °C transverse guaranteed**; core ≥90 % of the minimum |
| Wear 500 | 8–100 | 470–530 (8–40 mm); 450–530 (>40 mm) | 1400/1640 MPa | 25 J typical |
| Wear 500 Plus, 500XT | 6–100; 8–30 | 450–530; 470–520 | 1640 MPa tensile | — (data sheets not read) |

Bending, from Technical Guide Table 8.a (T = bend axis at right angles to the rolling direction):

| Grade | 6 mm | 8–12 mm | 16 mm | 20 mm | 25 mm | 32 mm |
|---|---|---|---|---|---|---|
| Wear 400, T / L | 3.0 / 3.5 | 3.0 / 4.0 | 3.5 / 4.5 | 4.0 / 5.0 | 4.5 / 5.0 | 4.5 / 5.0 |
| Wear 500, T / L | 4.0 / 4.5 | 4.5 / 5.0 | 5.5 / 6.0 | 5.5 / 6.0 | 6.0 / 6.5 | 6.5 / 7.0 |

- "R/t for wear Plus grades is 0.5 less."
- Single-pass pressing needs a radius at least 50 % larger.
- The table carries a warning to "confirm that they are using genuine BISALLOY steel".

### voestalpine durostat (Austria)

From the heavy-plate data sheet 01/2024 [V1], the cut-sheet data sheet 01/2024 [V2] and the
technical delivery conditions 01/2024 [V3].

| Grade | Heavy plate, mm | HB | Guaranteed Charpy, −40 °C longitudinal | Edging radius, transverse / longitudinal |
|---|---|---|---|---|
| durostat 400 | 5–120 | 360–440 | **27 J (5–50 mm)** | 3t / 4t |
| durostat 450 | 5–70 | 410–490 | **20 J (5–50 mm)** | 4t / 5t |
| durostat 500 | 8–50 | 460–540 | on request | 4t / 5t |

- Heavy plate is direct quenched or water quenched. Melting is by the LD (basic oxygen) process.
- Cut sheet: 2–8 mm. Bending 3t/4t for 400 and 450; 3.5t/4.5t for 500. Do not heat above 200 °C.
- toughcore variants: 400 (20–90 mm) and 450 (20–40 mm).

### Salzgitter BRINAR (Germany)

The brief asked about Salzgitter SECURE. **SECURE is Salzgitter's armor brand, not a wear
grade.** Salzgitter's wear brand is BRINAR, made by Ilsenburger Grobblech [Z1][Z2]:

- **Hardness test:** "milled surface, 0.5 mm to 3 mm below the surface". **Core ≥90 % of the
  stated minimum**, the same wording as Hardox.
- **Tolerances:** thickness EN 10029 Class A; flatness EN 10029 Class N, steel type H.

| Grade (sheet edition) | Max thickness, mm | HB | Typical at 20 mm | Bend r/t across / along (6–<8; 8–<18; 18–<50 mm) |
|---|---|---|---|---|
| BRINAR 400 (08/26) | 120 | 370–440 | 960/1200 MPa, 60 J at −20 °C | 2.5/3.0; 3.0/3.5; 4.0/4.5 |
| BRINAR 450 (08/26) | 100 | 420–480 | 1100/1350 MPa, 40 J | 3.0/3.5; 3.5/4.0; 4.5/5.0 |
| BRINAR 500 (08/26) | 80 | 470–540 (≤30 mm); 450–540 | 1300/1500 MPa, 30 J | 4.0/4.5; 4.5/5.0; 5.5/6.0 |
| BRINAR 600 (09/26) | 25 | 570–640 | — | 5.0/5.5; 5.5/6.0 |

BRINAR's tables say "Quer/Transverse" and "Längs/Longitudinal" without defining them against
the bend line.

### China: NM grades to GB/T 24186-2022

GB/T 24186-2022 was issued 2022-10-12, took effect 2023-05-01, and replaces the 2009 edition
[G1][S]. The copy read is a seller-hosted PDF with garbled fonts. The hardness and Charpy tables
are legible; the chemistry table is not.

| Grade | Thickness, mm | Surface HBW | Core HBW | Charpy (D: −20 °C; E: −40 °C) |
|---|---|---|---|---|
| NM360 | ≤80 / >80–120 | 330–400 / 330–400 | 295–400 / — | 24 J / 21 J |
| NM400 | ≤80 / >80–120 | 370–430 / 360–440 | 330–430 / — | 24 J / 21 J |
| NM450 | ≤80 / >80–120 | 420–480 / 410–480 | 375–480 / — | 24 J / 21 J |
| NM500 | ≤70 / >70–100 | 470–540 / 450–540 | 420–540 / — | 21 J (≤60), 18 J (>60–100) |

- NM550 and NM600 also exist.
- The standard's Table 6 lists tensile strength and elongation: NM400 1200 MPa and 10 %, NM500
  1350 MPa and 7 %. Whether these are minimums is not legible in the copy read.
- A typical producer, NISCO (Nanjing), makes NM360–NM600 in 4–100 mm [G2]. Its 2014 Chinese
  page gives NM400 at 380–430 HBW, ≥21 J at −20 °C and a D ≥ 3a cold bend, plus test results at
  20–50 mm of 399–412 HBW and 40–47 J at −20 °C [G3]. That page is old and the
  data are the mill's own.

### North-American branded lines

- **Nucor Invincia** [U1]: 400, 450 and 500 Brinell. Quenched and self-tempered. 3/16–6 in
  thick, 72–170 in wide, lengths to 580 in. "Superior surface quality and through hardness."
  **No hardness window, chemistry or bend data published.**
- **Algoma** [L1][L2]:
  - AlgoTuf 400F: 0.188–2.75 in, 360–440 HBW. "For thicknesses equal to or greater than 2.25"
    ... some softening in the core, below the 360 HBW minimum."
  - AlgoTuf 450F: 0.188–2.5 in, 410–477 HBW to 0.787 in, then 420–477 HBW.
  - AlgoTuf 500: 0.236–1.25 in, 477–545 HBW.
  - AlgoWear 400: 0.25–0.787 in, longitudinal Charpy certified.
  - Hardness is tested after removing 0.035–0.075 in (0.9–1.9 mm).
  - Bending: 3t across the grain to 0.787 in, 6t above, for 400F; 6t and 8t for 450F.

## Hardox against a generic AR400 or AR500, property by property

| Property | Hardox (SSAB data) | Generic AR400F / AR500 (best published data) | What is data and what is marketing |
|---|---|---|---|
| Chemistry and process | Low-carbon boron steel, quenched or quenched-and-tempered, grain refined. The maximum limits are broad (Hardox 400: C 0.32, Cr 2.50, Ni 1.50). **Maximum CET and CEV are published per thickness band** | SSAB AR400F: C 0.18 max, typical CEV only. CMC AR400F: C 0.24 max, CEV 0.58 typical. Algoma 400F: C 0.17–0.26 max by thickness | Same metallurgical family. The real difference is the published maximum carbon equivalent per band. "Lean chemistry" is SSAB's wording |
| Hardness window and location | 400: 370–430. 500: 470–530 to 32 mm. 500 Tuf: 475–505. All 0.5–3 mm below the surface, per heat and 40 t | AR400F: 360–444 (SSAB, ASTM A370, 0.5–3 mm) or 360–440 (Algoma, 0.9–1.9 mm). AR500: 477–545 (Algoma), 470–535 (CMC), 460–544 (Cliffs, [S]) | Data. Hardox is 60 HBW wide against 80–84 for generic AR400 |
| Through-hardness | Core ≥90 % of guaranteed minimum, all thicknesses to 160 mm | Algoma: core may soften at ≥2.25 in (400F and 450F) and above 1.25 in (500). SSAB AR400F: "through-hardened", no number. CMC: "90 % through hardness" claimed (to 0.5 in) | Data for Hardox. SSAB's 2025 chart of Hardox 500 against "a standard AR 500" at 75 mm has no numbers or method, so it is marketing [B19] |
| Toughness | 400, 450, 500, 550: typical only, "measured upon agreement". 500 Tuf, HiAce, HiTuf: guaranteed transverse | SSAB AR400F: 25 ft-lb at −40 °F typical. Algoma: typical, not certified, except AlgoWear 400 | **No toughness advantage on paper for Hardox 400, 450 or 500.** SSAB's "high toughness" wording is marketing for those grades |
| Thickness tolerance | 0.5 in: −0.020/+0.016 in. 1 in: −0.028/+0.031 in. 2 in: −0.035/+0.055 in. EN 10029 Class A above 80 mm. Thickness spread within one plate also guaranteed | SSAB AR400F: ASTM A6, which allows −0.01 in under, and over by width, e.g. +0.03 in at 1/2 in to 108 in wide, +0.06 in at 1–2 in, +0.09 in at 2–3 in | Data. Hardox is tighter on the plus side and **looser on the minus side** than A6 |
| Flatness | Class C: 7 mm/m (4–5 mm), 5 (5–6), **4 (6–20), 3 (20–130)**. Class D for 550, 600 and Extreme = EN 10029 steel type H | EN 10029 class N, steel type H: 10 mm/m at 8–25 mm, 9 at 25–40, 8 at 40 and up. SSAB AR400F: "½ ASTM A6" (A6 table not read). Raex 6, Creusabro 5 | Data |
| Bendability | Guarantee classes D, E, F, with test conditions (Hardox 400: 3.0t at 8–20 mm) | Recommendations: SSAB AR400F 4.0t; Algoma 400F 3t to 0.787 in; CMC 3T across rolling (>0.315 in); Raex, DILLIDUR, BRINAR and durostat 3t | The radius values are not unique; **the guarantee is**. "Sets Hardox apart from other AR steels" (Hardox 400 page) is overstated against these competitors |
| Traceability | Stamped or painted grade and plate identity; EN 10204 3.1 certificate; "only three ways to get genuine Hardox" | Mill test report per heat and lot | Brand protection. Useful against counterfeit or mislabeled plate |
| Hardox Wearparts network | "Thoroughly assessed" members; certified parts have "guaranteed traceability and authenticity". **Over 500 members in 90 countries** on one SSAB page; "+250 certified wear centers globally" on another [B20][B21] | None | A fabricator-certification and sales program. Criteria are not published. The two SSAB pages disagree on the count |
| Head-to-head wear claims | WearCalc: Hardox 450 gives +30–40 % life over Hardox 400; 500 Tuf gives +80–100 % [B1]. 2025 article: Hardox 500 gives about 2× the life of "AR 400" at 40 % lower daily cost [B19] | — | These compare **different hardness levels**, not Hardox against a generic plate of the same hardness. No independent same-hardness test was found |

### Thickness tolerance in figures

Millimeters, with inches in brackets. A6 is ASTM A6 Table 1, ordered to thickness, at widths to
84 in, in inch units.

| Nominal | Hardox guarantee [B11] | EN 10029:2010 Class A [E1] | ASTM A6 [A1][S] |
|---|---|---|---|
| 1/4 in (6.35) | −0.3 / +0.4 [−0.012 / +0.016]; within plate 0.5 | −0.4 / +0.8 | −0.01 / +0.03 in |
| 1/2 in (12.7) | −0.5 / +0.4 [−0.020 / +0.016]; 0.6 | −0.5 / +0.9 | −0.01 / +0.03 in |
| 1 in (25.4) | −0.7 / +0.8 [−0.028 / +0.031]; 0.7 | −0.7 / +1.3 | −0.01 / +0.06 in |
| 2 in (50.8) | −0.9 / +1.4 [−0.035 / +0.055]; 1.2 | −0.9 / +1.7 | −0.01 / +0.09 in |
| 4 in (101.6) | −1.1 / +2.1 (= EN 10029 Class A); 1.5 | −1.1 / +2.1 | −0.01 / +0.15 in |

The EN 10029:2010 values come from a BSI copy hosted by a third party [S]. The A6 values come
from A6/A6M-04a copies [S]; the current A6 edition was not read.

## Conclusion

**A branded plate differs from a generic AR400 or AR500 of the same nominal hardness in:**

1. A narrower, located hardness window.
2. A written core-hardness guarantee. This matters above about 2 in, where at least one North
   American generic producer says its core may fall below the minimum.
3. Guaranteed thickness, flatness and bend radius.
4. A published maximum carbon equivalent per thickness band.
5. For a few grades, guaranteed low-temperature toughness: Hardox 500 Tuf, HiAce and HiTuf;
   durostat 400; perdur; EVERHARD LE; ABREX LT; BISALLOY 450 Plus; Creusabro 8000.

**They are effectively interchangeable when:**

- the part is a liner or wear part under about 3/4 in (20 mm);
- it is bent no tighter than the generic producer's recommendation, or not bent;
- toughness is not specified;
- the order states the hardness window and test depth;
- the drawing does not name the brand.

The callout in R33 international-crossref §1.2 is the instrument for this. For a
North-American-only supply chain, add "melted and manufactured in the USA or Canada". Remember
that the 370–430 HBW window excludes Algoma's 360–440 and SSAB AR400F's 360–444 plates whenever
they land low.

**Branded plate, or a written equivalent requirement, is needed when:**

- bends are near the minimum radius;
- plate is over 2 in thick;
- flatness under 5 mm/m matters for fit-up of large screen decks or liners;
- the part takes impact or carries structural load (specify a guaranteed Charpy);
- the customer specifies the brand.

## Contradictions and discrepancies found

- **JFE EVERHARD-C500LE Charpy:** ≥21 J at −40 °C in catalog C1E-004-14, ≥27 J on web page b05
  [J1][J2].
- **DILLIDUR 450 data sheet:** "35 J at −40 °C (−4 °F)"; the Fahrenheit value is wrong [D3].
- **Hardox Wearparts count:** "more than 500 members across 90 countries" against "+250
  certified wear centers globally" [B20][B21].
- **XAR/perdur delivery condition:** "thermomechanically rolled with accelerated cooling" (2021
  sheet) against "Quenched (Q)" (perdur page) [T1][T4].
- **Creusabro 4800 thickness:** 3–150 mm in the sizes table, 30–120 mm in the property footnote
  [I1].
- **EN 10029 Class A values:** several secondary tables still show the 1991 values. The 2010
  edition is tighter on the plus side, for example +0.9 mm, not +1.2 mm, at 8–15 mm [E1][S].
- **Hardox HiTemp** is still listed in the 2026 guarantees brochure, but its product page
  redirects to HiAce.

## Not found or not published

- Per-grade or per-thickness origin of Hardox sold in North America, and the share of Hardox
  500 Tuf made in Mobile.
- A Nucor Invincia data sheet: hardness window, chemistry, bending, Charpy.
- A Cleveland-Cliffs HARDWEAR data sheet; only a secondary list was found.
- Melt location of CMC TruWEAR feed steel, and the JFE, Nippon Steel and Bisalloy feed mills.
- The current edition text of ASTM A6 (Table 1 and the flatness table for quenched plate). The
  A6 figures here are from the 2004 text, and its current flatness table was not read.
- Current EN 10029 status after 2010.
- The legible chemistry table of GB/T 24186-2022.
- Raex, Creusabro, EVERHARD, ABREX, BISALLOY, durostat and BRINAR thickness-tolerance or
  flatness guarantees beyond the standard named.
- durostat and BISALLOY hardness test depth.
- Any independent head-to-head wear test of Hardox against a generic plate of the same hardness.
- Hardox Wearparts certification criteria.
- Price lists. Only SSAB's relative example and one Chinese seller's FOB range were found.

## Sources

All read 2026-12-04.

**SSAB**

- [B1] Hardox 400: https://www.ssab.com/en/brands-and-products/hardox/product-program/400
  (data sheet 151en, 2023-08-15); US version
  https://www.ssab.com/en-us/brands-and-products/hardox/product-program/400
- [B2] Hardox 450: …/product-program/450 (168en, 2024-10-09)
- [B3] Hardox 500: …/product-program/500 (152en, 2023-08-16)
- [B4] Hardox 500 Tuf: …/product-program/500-tuf (2069en, 2025-12-15)
- [B5] Hardox 550: …/product-program/550 (169en, 2019-01-31)
- [B6] Hardox 600: …/product-program/600 (159en, 2026-06-16)
- [B7] Hardox Extreme: …/product-program/extreme (171en, 2017-10-18)
- [B8] Hardox HiTuf: …/product-program/hituf (170en, 2018-06-25)
- [B9] Hardox HiAce: …/product-program/hiace (2070en, 2026-06-16)
- [B10] *Welding of Hardox* 103en v5 2024:
  https://www.ssab.com/-/media/files/en/hardox/hardox-welding-103env52024.pdf
- [B11] *Hardox Guarantees* 155-en v5 2026 (PDF 2026-06-16):
  https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf ; inch
  version …/155--us--hardox-guarantees--v5--2026.pdf
- [B12] SSAB AR400F:
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f
- [B13] "The Beast and the Beauty in the U.S.", 2017-03-06:
  https://www.ssab.com/en/news/2017/03/the-beast-and-the-beauty-in-the-us
- [B14] Hardox 50 years, 2024-12-16:
  https://www.ssab.com/en-us/news/2024/12/hardox-the-hardest-and-toughest-wear-steel-celebrates-50-years-and-goes-emission-free
- [B15] Genuine Hardox: https://www.ssab.com/en-us/brands-and-products/hardox/genuine
- [B16] *SSAB Americas: North American Plate Mills* (PDF 2015-09-15):
  https://www.ssab.com/-/media/files/en/americas/north-american-plate-mills_web.pdf
- [B17] SSAB Capital Markets Day 2025-11-04:
  https://www.ssab.com/-/media/files/company/investors/capital-market-day-presentations/2025/ssab-presentations-cmd-2025_f.pdf
- [B18] $74 million Alabama Q&T investment, 2025-04-30:
  https://www.ssab.com/en-us/news/2025/04/ssab-announces-74-million-investment-to-expand-q-t-steel-production-capacity-at-alabama-facility
- [B19] "Hardox 500 unearths its wear savings", 2025-03-06:
  https://www.ssab.com/en-us/news/2025/03/hardox-500-unearths-its-wear-savings-for-stationary-equipment-in-quarries-and-mines
- [B20] Hardox Wearparts: https://www.ssab.com/en/brands-and-products/hardox/hardox-wearparts-centers
- [B21] https://www.ssab.com/en/services/hardox-wearparts ; memberships
  https://www.ssab.com/en/brands-and-products/hardox/hardox-memberships

**SSAB Raex**

- [R1] https://www.raexsteel.com/en/product-portfolio/abrasion-resistant-steel (and /raex-400,
  -450, -500)
- [R2] Raex data sheets 2064en, 2065en, 2066en (2024-09-11), via the "Download data sheet" API on
  each page
- [R3] Raex handout 4003 v3.1 2024:
  https://www.raexsteel.com/-/media/files/en/raex/4003en-raex-abrasion-resistant-steels-handout.pdf

**thyssenkrupp**

- [T1] perdur:
  https://www.thyssenkrupp-steel.com/en/products/cut-to-length-sheet-products/perdur/perdur.html
- [T2] Cut-to-length overview:
  https://www.thyssenkrupp-steel.com/en/products/cut-to-length-sheet-products/cut-to-length-sheets-overview.html
- [T3] "Last rolling shift in Hüttenheim", 2021-03-18:
  https://www.thyssenkrupp-steel.com/en/newsroom/press-releases/last-rolling-shift-in-huettenheim.html
- [T4] XAR product information 2021-04-01 v0 [S, distributor-hosted]:
  https://sutindoproject.com/wp-content/uploads/2021/12/thyssenkrupp_xar_product_information_steel_en.pdf
- [T5] XAR brochure 2015 [S, distributor-hosted]:
  https://www.mtladv.com/wp-content/uploads/2016/01/xarr_2015_en.pdf ; XAR 400 spec 703 (2014)
  [S]: https://adler.cl/wp-content/uploads/2022/09/xar_400_es.pdf

**Dillinger**

- [D1] Properties module 02/2024:
  https://en.dillinger.de/app/uploads/2024/02/Modul_properties_DILLIDUR_02_2024_neu.pdf
- [D2] DILLIDUR 400 (10/2023): https://en.dillinger.de/app/uploads/2024/06/DILLIDUR_400_10_2023_E.pdf
- [D3] DILLIDUR 450 (11/2023): …/DILLIDUR_450_11_2023_E.pdf
- [D4] DILLIDUR 500 (10/2023): …/DILLIDUR_500_10_2023_E.pdf ; 550 and 600 (10/2023); 325 L
  (01/2024)
- [D5] DILLIDUR IMPACT (09/2024):
  https://en.dillinger.de/app/uploads/2024/09/DILLIDUR_IMPACT_09_2024_E.pdf
- [D6] Welding module 12/2022: https://en.dillinger.de/app/uploads/2024/02/Modul_welding_DILLIDUR_12_2022_neu.pdf
- [D7] Forming module 06/2022: https://en.dillinger.de/app/uploads/2024/02/Modul_forming_DILLIDUR_06_2022_neu.pdf

**Industeel**

- [I1] Creusabro 4800 (11/2022) and 8000 (12/2022):
  https://industeel.arcelormittal.com/wp-content/uploads/2023/01/DS-WRS-Creusabro-4800-11-2022.pdf ;
  …/DS-WRS-Creusabro-8000-12-2022.pdf ; Dual (04/2025):
  https://industeel.arcelormittal.com/wp-content/uploads/2026/09/DS-CREUSABRO-DUAL-04-2025.pdf ;
  M (02/2025): …/2025/12/DS-WRS-CREUSABRO-M-2025-2.pdf ; product page
  https://industeel.arcelormittal.com/product/wear-resistant-steels/

**JFE Steel**

- [J1] EVERHARD catalog C1E-004-14: https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-004.pdf ;
  bending guideline C1E-014-04: …/c1e-014.pdf
- [J2] https://www.jfe-steel.co.jp/en/products/plate/b05.html

**Nippon Steel**

- [N1] ABREX data sheet A108en: https://www.nipponsteel.com/product/catalog_download/pdf/A108en.pdf
- [N2] A010ec_06_202509:
  https://www.nipponsteel.com/product/catalog_download/__icsFiles/afieldfile/2025/10/06/A010ec.pdf
- [N3] Bending guide A111en_03_202507: https://www.nipponsteel.com/product/catalog_download/pdf/A111en.pdf

**Bisalloy**

- [K1] Technical Guide V5 2025-09-15:
  https://www.bisalloy.com/app/uploads/sites/6/2024/02/20250915-Bisalloy-Technical-Guide-Update-V5.pdf
- [K2] Wear data sheets (PDF 2026-05-14):
  https://www.bisalloy.com/app/uploads/sites/6/2026/05/BISALLOY-Wear-Steel-Datasheets.pdf ;
  product page https://www.bisalloy.com/australia/product/bisalloy-wear-steel/

**voestalpine**

- [V1] durostat heavy plate 01/2024:
  https://www.voestalpine.com/durostat/en/content/download/4491/file/Data-sheet-durostat-voestalpine-EN-020124.pdf
- [V2] Cut sheets 01/2024:
  https://www.voestalpine.com/durostat/en/content/download/4713/file/Datenblatt-durostat-400-450-500_voestalpine_EN_250124.pdf
- [V3] Technical delivery conditions 01/2024:
  https://www.voestalpine.com/durostat/en/content/download/4449/file/TLB-durostat-voestalpine-DE-020124.pdf

**Salzgitter**

- [Z1] BRINAR: https://www.ilsenburger-grobblech.de/en/portfolio/our-brands/brinar.html ; sheets
  …/Werkstoffblaetter/260817_BRINAR_400_short.pdf (450, 500 likewise; 600: 260929_BRINAR_600_short.pdf)
- [Z2] Processing instructions 11/26: …/Werkstoffblaetter/260205_Verarbeitungshinweise_BRINAR.pdf ;
  SECURE as armor:
  https://www.salzgitter-ag.com/en/newsroom/press-releases/details/secure-protection-steels-20106.html

**China**

- [G1] GB/T 24186-2022 copy [S]:
  https://www.chinasteelplates.com/uploads/39961/files/GBT-24186-2022-NM500-NM450-NM400.pdf
  (read with the Exa fetch tool; a direct download returned 403)
- [G2] NISCO: https://www.njsteel.com.cn/En/Products/ShowContent?ccId=7f387a7b-0b21-437e-adaa-f7d9dbc3e7de
- [G3] NISCO 2014 page: https://www.600282.net/Home/SearchListDetails/49aa2900-d80e-4c5a-8f93-0c47c8ffb851

**North America**

- [U1] Nucor Invincia: https://nucor.com/products/invincia/
- [U2] Nucor plate capabilities: https://nucor.com/products/plate/
- [L1] Algoma heat-treated plate (PDF 2025-09-16):
  https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- [L2] Algoma plate brochure December 2024:
  https://www.algoma.com/wp-content/uploads/2025/03/Plate-Product-Brochure-December-2024.pdf

**Standards and secondary sources**

- [E1] BS EN 10029:2010 [S, third-party copy]:
  https://www.narsei.com/wp-content/uploads/2023/12/BS-EN-10029-2010-Hot-rolled-steel-plates-3-mm-thick-or-above-%E2%80%93-Tolerances-on-dimensions-and-shape.pdf
- [A1] ASTM A6/A6M-04a [S]:
  https://www.junjiangtower.com/uploads/file/standard-specification-for-general-requirements-for-rolled-structural-steel-bars,plates-shapes-and-sheet-piling-a6m-2004.pdf ;
  also https://www.regencysteelasia.com/wp-content/uploads/2026/09/ASTM-A-6_A-6M.pdf [S]
- [S1] HSPP trade names: https://highstrengthplates.com/trade-names/
- [S2] CMC TruWEAR AR400F (rev. 10/01/2023):
  https://www.cmc.com/getmedia/65921eab-1f82-4cef-9b7f-c44a521436e4/TruWEAR-400F-Plate.pdf
- [S3] Baohui Steel NM400/450/500: https://www.baohuisteel.com/steel-products/nm400-nm450-nm500
