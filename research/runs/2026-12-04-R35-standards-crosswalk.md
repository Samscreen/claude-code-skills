# Verification: R35 standards crosswalk (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on the same steels across ASTM, ASME, AISC, AWS, SAE, ISO, EN, JIS, GB/T, CSA, NMX and AS/NZS, with test bases, physical properties, hardness conversion and metallurgy. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). It extends R34. The company's own choices are kept
privately. Links to unofficial copies of standards were removed before filing: where a figure was
read from one, the text says so and names the standard, which is sold by its publisher. The data
file the text names is merged, with the other R35 files' data, into
`2026-12-04-R35-plate-and-welding-data.jsonl` (its first key, `dataset`, names the file each row
came from; each row keeps its own keys). The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| ASTM A36/A36M-19 is the current edition | verified: "Active", last updated 2019-07-04 | [ASTM store, A36](https://store.astm.org/a0036_a0036m-19.html) |
| ASTM A572/A572M-25 is the current edition | verified: "Active", last updated 2025-11-06 | [ASTM store, A572](https://store.astm.org/a0572_a0572m-25.html) |
| ASTM A514/A514M-22 is the current edition | verified: "Active", last updated 2022-09-29 | [ASTM store, A514](https://store.astm.org/a0514_a0514m-22.html) |
| AWS D1.1/D1.1M:2025 is the 25th edition, with Amendment 1 of 2026-01-12, and removes the AWS A5.36 filler classifications | verified | [AWS, D1.1:2025-AMD1 preview](https://pubs.aws.org/Download_PDFS/D1.1-D1.1M-2025-AMD1_PV.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Standards crosswalk and metallurgy: structural and AR plate, compared on one basis (2026-12-04)

## Summary

1. **Equal-looking numbers aren't measured the same way, so a table of minimums can't be read
   straight across.** Three differences matter most:
   - **Yield.** A36 and A572 specify a *yield point* (drop of the beam, top of the knee, or 0.5 %
     extension under load, ASTM A370 §14.1) [S4]. A514 specifies a *yield strength* by 0.2 % offset
     or 0.5 % extension under load [P4]. EN 10025 and GB/T 1591 specify the *upper yield strength*
     ReH, with Rp0.2 used when there is no distinct yield [S11][P31]. JIS specifies "yield point or
     proof stress" [P27]. On a steel with a sharp yield, ReH reads 10–30 MPa (1.5–4 ksi) above
     Rp0.2 on the same piece (one source, [S30]).
   - **Elongation gauge.** ASTM uses 8 in and 2 in; EN, GB/T and AS/NZS use 5.65√S0; JIS uses
     fixed pieces. By the Oliver formula (ISO 2566-1:2021) [P16], A36's 20 % in 8 in equals about
     26 % on 5.65√S0 at 3/8 in but about 22 % at 3/4 in and 19.5 % at 1-1/2 in. The conversion is
     not valid for quenched and tempered steel.
   - **Toughness.** In EN (JR/J0/J2/K2) and GB/T (B/C/D/E) the Charpy grade is part of the name.
     In ASTM A36, A572 and A514 it is absent unless ordered [P1][S1][P4].
2. **Yield falls with thickness in EN, GB/T, JIS and AS/NZS but hardly at all in ASTM, so a pairing
   holds only over a thickness range.**
   - **S355 against A572-50.** S355 drops from 355 MPa (51.5 ksi) at ≤16 mm to 315 MPa (45.7 ksi)
     at 80–100 mm [P19]. A572-50 holds 50 ksi to 4 in [P25]. S355 matches A572-50 only to about
     40 mm (1.6 in).
   - **SM490B is not the JIS match for A572-50.** At 325 MPa (47.1 ksi) it never reaches 50 ksi.
     SM490YB, at 365/355 MPa, is the match [P27].
   - **S690QL against A514.** S690QL's 770–940 MPa tensile range tops out at 136 ksi, above
     A514's 130 ksi cap [P21][P4].
   - **SHY685 against A514.** JIS SHY685's 685 MPa is 99.4 ksi, just under 100 ksi [S18].
3. **ASME and AWS each change the US picture.**
   - **ASME.** BPVC II-A carries SA-36 and SA-572, "identical with" A36/A36M-19 and
     A572/A572M-21e1 [S1][S2]. **It has no SA-514.** The Q&T plate in II-A is SA-517, the
     pressure-vessel grade, whose tensile minimum is 115 ksi, not A514's 110 [S5][S6].
   - **AWS D1.1.** It puts A36 ≤3/4 in in Group I and thicker A36 in Group II, with A572-50 in
     Group II. **A514 is not a prequalified base metal**: it sits in the "requires qualification"
     table (Table 6.9 in the 2020 edition, Table 6.10 in 2025), with minimum preheat of
     50/125/175/225 °F by thickness [S6][P11].
4. **Q&T plate is set by its tempering temperature. Heat that approaches it undoes the steel.**
   - **A514:** quenched from at least 1650 °F and tempered at **not less than 1150 °F (620 °C)**
     [P4]. AWS D1.1 caps heat straightening of Q&T steel at 1100 °F (600 °C), against 1200 °F
     (650 °C) for other steels [S8].
   - **Hardox:** properties "cannot be retained after exposure to temperatures in excess of 250 °C"
     (482 °F) [S23].
   - **Galvanizing:** zinc runs at 820–850 °F (438–454 °C) [P42]. That is harmless to A36 and
     A572, below A514's tempering temperature, and far above Hardox's limit (inference).
   - **Hydrogen embrittlement during galvanizing:** a concern above about 150 ksi tensile [P42].
     AR400 is about 200 ksi by hardness conversion (§5).
5. **Thick wear plate is a different steel from thin wear plate under the same name.**
   - **Hardox 400** has a typical CEV of 0.39–0.44 at 4–20 mm and 0.89 at 80–130 mm
     (R34 data file, fabrication rows). Thicker plate cools more slowly in the quench, so it needs
     more Cr, Mo, Ni and B to form martensite at mid-thickness [P47][P48].
   - **China's NM standard:** guarantees only surface hardness. A core value applies only "when
     the purchaser requires" it (R34 §1.2).
   - **Welding:** the same alloy that buys through-hardness raises cold-cracking risk. TWI recorded
     hydrogen cracks starting up to 64 h after welding in 100 ksi steel and recommends 72 h before
     inspection [P44].
6. **Even the elastic constants depend on whose code you design to.**

   | Source | E |
   |---|---|
   | AISC 360-22 | 29,000 ksi (200 GPa) |
   | ASME II-D Table TM-1, C ≤ 0.30 % at 70 °F | 29.5 × 10⁶ psi (203 GPa), as reproduced [S27] |
   | ASTM A370 Note 9, offset construction | 30,000 ksi (207 GPa) |
   | EN 1993-1-1 | 210 GPa (30,500 ksi) |

   The shear modulus G is 11,200 ksi (77.2 GPa) in AISC and 81 GPa (11,750 ksi) in EN 1993
   [P10][S4][S13]. Use the constant of the code you design to.
7. **Q&T alloy steels conduct heat about half as well as mild steel:** 26–32 W/m·K for SSAB's
   Q&T Toolox grades against 54 W/m·K for S355 [P40][P19]. Heat from a torch, arc or preheat stays
   local longer (inference).
8. **Mexico now makes its NMX structural standards mandatory.**
   - **The rule:** NOM-251-SE-2025 (DOF 13 Feb 2026) requires steel products sold for construction
     to conform to NMX-B-254 (the A36 equivalent) and NMX-B-284 (the A572 equivalent) [P35].
   - **Equivalence:** both NMX documents declare themselves "no equivalente" to international
     standards, though Mexican mills and designers pair them with ASTM [P36].
9. **Editions moved recently** [P2][P7][P50][P51][S18]:

   | Document | Current edition | Note |
   |---|---|---|
   | ASTM A572 | A572/A572M-25 | Not read; A572-21e1 was |
   | ASTM A370 | A370-26 | |
   | ASTM A6 | A6/A6M-26a | |
   | ASTM A514 | A514/A514M-22 | AISC 360-22 still cites 18e1 |
   | AWS D1.1 | D1.1:2025 | |
   | JIS G 3128 | 2025 | Now aligned to ISO 630-4 |
   | ISO 4950 (high-yield flat products) | withdrawn | ISO 630-4:2021 replaces it for Q&T plate |

   A36/A36M-19 is still current, with a revision (WK96961) under way [P52].
10. **No AR standard exists outside China.** This confirms R34 §1.1: ASTM, ASME, SAE, CSA, EN,
    ISO and JIS define no AR grade. GB/T 24186-2022 (NM300–NM600) is the only national AR product
    standard found, and it specifies surface hardness.


## About this report

Research for a small US fabricator's engineering team. It builds the cross-standard crosswalk for
five plate families and the metallurgy under all of them. Other briefs cover A36/A572-50, A514, and
wear, fabrication and cost in depth; this report doesn't repeat them.

- **Data file:** `standards-crosswalk.jsonl` beside this report, 109 rows, one per standard
  designation and thickness band. Each row carries the brief's keys plus `standards_body`,
  `designation`, `edition`, `test_basis`, `equivalent_to` and `equivalence_quality`.
- **Builds on:** `2026-12-04-R34-standards-naming-buying.md` §1.1–1.3 and §3.2 (AR standards,
  GB/T 24186, hardness), `2026-12-04-R33-international-crossref.md` §1.1–1.2 (first-pass
  structural and AR cross-reference) and `2026-12-04-R34-ar-plate-data.jsonl` (Hardox, AR235,
  AR400F rows). Where this report quotes them it says so.
- **Read date:** every source was read 2026-12-04. [P] is a standards body, producer or code; [S]
  is a distributor, a copy of a standard posted by a third party, trade press or a reference site.
  "(inference)" marks my own reasoning; "(one source)" marks a value seen once.
- **Units:** inch-pound first, SI beside. ksi = MPa ÷ 6.895; ft·lbf = J × 0.7376.

---

## 1. Who publishes what

### 1.1 The bodies and their documents

| Body | Documents relevant here | Edition found (read 2026-12-04) | What it does | Fabricator's takeaway |
|---|---|---|---|---|
| **ASTM International** | A36, A572, A514, A6 (general requirements), A370 (mechanical tests), E10 (Brinell), E18 (Rockwell), E140 (conversion), A385/A143/A384/A123 (galvanizing), G65 (dry-sand abrasion), A830/A829 (plate to chemistry), E527 (UNS) | A36/A36M-19; A572/A572M-25 (21e1 read); A514/A514M-22; A6/A6M-26a (24b in the Jan 2026 volume); A370-26; E10-23; E18-25; E140-12b(2019)e1; A385/A385M-22; A143/A143M-07(2020); A384/A384M-24; A123/A123M-24; G65-16(2021); A830/A830M-24; A829/A829M-25; A673/A673M-25; E527-23 [P2][P3][P7][P50] | Product and test specifications | The purchase-order language in the US. A6 governs tolerances, marking and test reporting for A36, A572 and A514 |
| **ASME** (BPVC Section II) | Part A: ferrous material specs (SA-); Part D: allowable stresses and physical properties | 2025 edition, issued 2025-07-01 [P8] | Adopts ASTM specs, sometimes with exceptions, for pressure equipment | SA-36 and SA-572 are identical with ASTM. No SA-514. See §1.2 |
| **ANSI** | none of its own | – | "ANSI is not a standards developer". It accredits about 240 developers' procedures and approves their documents as American National Standards [P9] | A standard titled "ANSI/xxx" was written by xxx. ANSI publishes no steel grade |
| **AISC** | ANSI/AISC 360-22 Specification for Structural Steel Buildings | 2022-08-01 [P10] | Design. Table A3.1 lists approved steels. Design uses the specified minimum Fy and Fu of the ASTM spec | Lists A36, A572 Types 1–3 (Type 5 excluded) and A514, with a note to consult the producer on preheat and heat-input limits |
| **AWS** | D1.1/D1.1M Structural Welding Code–Steel | 2025 (25th ed.), ANSI-approved 2025-03-19 [P11] | Welding. Base-metal groups, prequalified WPSs, preheat | A36 and A572-50 are prequalified; A514 isn't (§1.5) |
| **SAE / AISI** | SAE J403 (carbon steel chemistries), J404 (alloy), J1086 (UNS, with ASTM E527) | J403-2024 [P12]; J404 2009 revision [P13] | Chemistry-only designations (10xx, 15xx, 41xx, 43xx) | Not used for structural plate; see §1.6 |
| **ISO** | ISO 630-2, -4 and -6 (structural steels); ISO 6892-1 (tensile); ISO 148-1 (Charpy); ISO 6506/6507/6508 (Brinell/Vickers/Rockwell); ISO 18265 (conversion); ISO 2566-1 (elongation conversion) | 630-2:2021 [P15]; 630-4:2021 [P15]; 630-6:2023 (seismic-proof steels for buildings, grades SA235–SA440) [P15]; 6892-1:2019 [P17]; 2566-1:2021 (corrected 2022-06) [P16]; 18265:2013, confirmed 2024 (R34 §1.1). ISO 4950-1/-2/-3 all **withdrawn** [P15] | International product and test standards | Few US or European mills certify to ISO 630; it matters mainly as the root of JIS and GB/T (inference) |
| **CEN** | EN 10025-2 (non-alloy), -4 (TMCP), -6 (Q&T); EN 10029 (plate tolerances); EN 10204 (inspection documents); EN 10027-1/-2 (naming and numbers) | EN 10025-2:2019 [P18]; EN 10025-6:2019+A1:2022 (Industeel cites "EN 10025:2022") [P21]; EN 10029:2010 and EN 10204:2004 (R34 §1.1); EN 10027 editions not checked | European product standards | Read EN numbers by thickness band and quality letter (§2) |
| **DIN** (legacy) | DIN 17100: St 37-2, St 44-2, St 52-3 | withdrawn | Old German names | St 37-2 ≈ S235JR (1.0038); St 52-3 N = former name of S355J2 (1.0577) [S14][S32] |
| **JSA/JISC** (Japan) | JIS G 3101 (SS, general structure); G 3106 (SM, welded structure); G 3128 (SHY685 Q&T) | G 3101:2024 and G 3106:2024 [P27][P29]; G 3128:2021 read [S18], 2025 edition published 2025-12-22 [S36] | National standards | SS400 limits only P and S. SM grades have C/Mn limits and Charpy |
| **SAC** (China) | GB/T 700 (Q235); GB/T 1591 (Q355 and up); GB/T 16270 (Q&T, Q690); GB/T 24186 (NM wear plate) | GB/T 700-2006 [S20]; GB/T 1591-2018 [P31]; GB/T 16270-2009 [S21]; GB/T 24186-2022 (R34 §1.2) | National standards | "Q" plus upper yield in MPa plus a quality letter. Q345 became Q355 in 2018 when the index moved to upper yield (R33 §1.1) |
| **CSA** (Canada) | G40.20 (general requirements) / G40.21 (grades 260W–700QT) | G40.20-13/G40.21-13, reaffirmed 2023 [P22] | National standard. SI is the unit of record; "any attempt to intermingle the two systems of units … may result in nonconformance" | Type W: weldable, no Charpy. WT: Charpy category 1–5. Q/QT: quenched and tempered |
| **Mexico** | NMX-B-254-CANACERO-2008 (≈A36); NMX-B-284-CANACERO-2017 (≈A572); NOM-251-SE-2025 | as listed [P35] | National standards; the NOM makes them mandatory for construction steel | Mexican mills and design manuals work in ASTM terms [P36] |
| **Standards Australia / NZ** | AS/NZS 3678 (plate 250/300/350/400/450); AS/NZS 3597 (Q&T 700, e.g. Bisalloy 80) | AS/NZS 3678:2016 + Amdt 1 (2017) [P33]; AS/NZS 3597 edition not checked | National standards | Note only: no North American supply |

### 1.2 ASME Section II: what is adopted, and what Part D gives

- **Part A, structural steels** (2025 contents): SA-6, **SA-36**, SA-283, **SA-572**, SA-656,
  SA-1008, SA-1011, SA/CSA-G40.21, SA/EN 10025-2 and SA/IS 2062. There is **no SA-514** [P8].
- **Identity with ASTM:**
  - SA-36: "Identical with ASTM Specification A36/A36M-19" (2023 cover sheet) [S1].
  - SA-572: "Identical with ASTM Specification A572/A572M-21 ε1" [S2].
  - SA-517: "Identical with ASTM Specification A517/A517M-17 except for the addition of Footnote A
    to Boron in Table 1" (2023 and 2025 cover sheets) [S5].
  - From 2025, new or revised specs reprint the unedited ASTM text after an ASME cover sheet that
    carries any exceptions [P8].
- **SA-517 is not SA-514.** A517 is the pressure-vessel Q&T plate: 100 ksi yield to 2-1/2 in and
  90 ksi above, with tensile 115–135 ksi and 105–135 ksi. A514's tensile is 110–130 and
  100–130 ksi [S6][P4].
- **Part D tables.** Tables 1A/1B give allowable stresses; TM-1 the modulus; TE-1 thermal
  expansion; TCD conductivity and diffusivity; PRD Poisson's ratio and density [P8].
  - The full 2025 Part D wasn't read.
  - TM-1, carbon steels with C ≤ 0.30 % (1995 edition as reproduced in an NRC calculation [S27]):
    31.4 (−325 °F), 29.5 (70 °F), 28.8 (200 °F), 27.7 (400 °F), 26.7 (600 °F) and 24.2 (800 °F)
    × 10⁶ psi. A 2026 engineering calculation still cites 29.5 × 10⁶ psi from TM-1 [S27].
  - Poisson's ratio is 0.30 for all materials in PRD, per Bentley's ASME library notes [S28].

### 1.3 AISC 360-22

- **Approved plate specs** (Table A3.1(c)) [P10]:
  - A36; A283 Gr C/D; A529 Gr 50/55; A588; A709 (incl. HPS 100W); A1043; A1066.
  - A572 Grades 42–65, **Types 1, 2 or 3**. The Commentary says Type 5 "is not included due to
    potential problems associated with welding".
  - A514, with Note [b]: "For welded construction, the steel producer shall be contacted for
    recommendations on minimum and maximum preheat limits, and minimum and maximum heat input
    limits."
- **Constants:** E = 29,000 ksi (200,000 MPa); G = 11,200 ksi (77,200 MPa) [P10].
- **Fire design (Appendix 4):** thermal expansion is 7.8 × 10⁻⁶/°F above 150 °F. Table A-4.2.1
  keeps the yield retention factor at 1.00 to 750 °F, then 0.94 at 800 °F, 0.66 at 1000 °F and
  0.35 at 1200 °F. It applies only to steels with Fy ≤ 65 ksi, so **not to A514** [P10].
- AISC Manual Table 2-4 (preferred Fy/Fu by spec) was not read.

### 1.4 ANSI

ANSI does not write standards. It accredits developers' procedures and approves their documents
as American National Standards when ANSI's Essential Requirements are met (openness, balance,
consensus, due process). It also accredits the US technical advisory groups to ISO committees and,
through ANAB, conformity-assessment bodies [P9].

- **Carries the ANS designation:** AISC 360-22 and AWS D1.1:2025 [P10][P11].
- **Not found as ANS:** I found no evidence that A36, A572 or A514 is an ANS (not found). ANSI's
  webstore resells ASTM standards, and resale isn't approval.

### 1.5 AWS D1.1 base-metal groups

From the 2020 edition's tables, as reproduced [S6]. The 2025 edition renumbered them: Table 5.3
became 5.6 and Table 6.9 became 6.10 [P11][S7].

| Steel | D1.1 grouping | Consequence |
|---|---|---|
| A36 ≤ 3/4 in (20 mm) | Group I (Table 5.3/5.6) | Prequalified WPS possible |
| A36 > 3/4 in | Group II | Higher filler and preheat category |
| A572 Gr 50 | Group II | Prequalified |
| A572 Gr 60/65 | Group III | Prequalified, but qualification is specific to the steel |
| A514 ≤ 2-1/2 in | **Table 6.9/6.10: requires WPS qualification**; 100 ksi, 110–130 ksi; matching filler E110XX class | Not prequalified. Preheat: 50 °F (≤3/4 in), 125 °F (3/4–1-1/2), 175 °F (1-1/2–2-1/2), 225 °F (>2-1/2) |
| A514 > 2-1/2 in | Table 6.9/6.10: 90 ksi, 100–130 ksi; E100XX class | As above |

A PQR on Group I covers only Group I. A Group II PQR covers Groups I and II. A PQR on Group III,
Group IV or a Table 6.10 steel covers only the same specification, grade and yield [S7]. A secondary
blog that puts A514 in "Group IV" is wrong for the 2020 tables (Group IV there is A709 HPS 70W,
A913-70 and A1066-70) [S6].

### 1.6 SAE/AISI chemistry grades, and why plate isn't bought as SAE

- **SAE J403** lists chemistry ranges for carbon steels (10xx, 15xx). "Since AISI is no longer
  issuing steel grade designations, grades listed in this document are SAE grades" (J403-2024)
  [P12]. J404 covers alloy grades (41xx, 43xx) and says outright that it doesn't apply to
  structural shapes, which are "not normally furnished to alloy chemistries" [P13].
- **Why structural plate isn't an SAE grade:**
  - A36, A572 and A514 are *performance* specs: minimum strength, a ceiling on chemistry, A6
    tolerances and test reporting.
  - An SAE grade is a chemistry window with no mechanical guarantee.
  - Plate bought by SAE chemistry comes under **ASTM A830** (carbon, e.g. 1020, 1045, as-rolled
    "furnished to chemical composition requirements") or **A829** (alloy, e.g. 4140) [P2][S37].
- **UNS numbers (SAE J1086 / ASTM E527-23).** "A UNS number is not in itself a specification" [P14].

  | Grade | UNS | Source |
  |---|---|---|
  | A36 plate, by thickness band | K02599 (≤3/4 in), K02598 (3/4–1-1/2), K02597 (1-1/2–2-1/2), K02596 (2-1/2–4), K02595 (>4 in) | 2017 UNS handbook [S9] |
  | A36 shapes | K02600 (the number usually quoted for "A36") | [S9] |
  | A514 Gr B | K11630 | [S9] |
  | A514 Gr F | K11576 | [S9] |
  | A514 Gr H | K11646 | [S9] |
  | A514 Gr J | K11625 | [S9] |
  | A514 Gr M | K11683 | [S9] |
  | A572 Gr 50 | K02303 | one secondary source; not verified [S10] |
  | A514 Gr Q and S | not found | – |
  | AR plates | none ("not … listed in … the Unified Numbering System") | R34 §1.1 |

  The handbook's descriptions still carry the old P 0.04 / S 0.05.

### 1.7 EN naming, Werkstoff numbers and legacy names

- **EN 10027-1 names.**
  - S plus the minimum ReH in MPa for the thinnest band, then a toughness letter:
    - **JR:** 27 J at +20 °C.
    - **J0:** 27 J at 0 °C.
    - **J2:** 27 J at −20 °C.
    - **K2:** 40 J at −20 °C.
  - Q&T and fine-grain steels take Q, then L (−40 °C) or L1 (−60 °C), as in S690QL.
  - The delivery condition is written +AR, +N or +M [S11][S12][P21].
- **EN 10027-2 numbers:** S235JR 1.0038, S275JR 1.0044, S355JR 1.0045, S355J0 1.0553, S355J2
  1.0577 [P19], S690QL 1.8928 [P21]. 1.0xxx are non-alloy quality steels; 1.8xxx are alloy
  special steels (inference from the numbering pattern).
- **EN 10204** (2004) gives inspection document types 3.1 (manufacturer's inspection, validated by
  its own independent inspector) and 3.2 (adds a purchaser's or third-party inspector). See R34 §5.4.
- **EN 10029** (2010) sets plate tolerances: thickness classes A–D and flatness. See R33 §2.

### 1.8 Mexico

- **NMX-B-254-CANACERO-2008** (structural steel; DOF 2008-11-07) and **NMX-B-284-CANACERO-2017**
  (HSLA Mn-Nb-V; DOF 2017-06-27) are current.
  - NMX-B-284 has Class A grades 290/345/380/415/450 and cites ASTM A572/A572M-15 in its
    bibliography.
  - Both declare themselves "no equivalente" (NEQ) to any international standard [P35].
- **NOM-251-SE-2025** (DOF 2026-02-13) makes these NMX standards mandatory for steel products used
  in construction [P35].
- AHMSA's design manual tabulates B-254 = A36 (Fy 250 MPa, Fu 400–550) and B-284 = A572. It
  says that where no NMX exists, the ASTM spec is cited directly [P36].
- For a US buyer, a Mexican mill's certificate will normally name the ASTM spec. Check for the ASTM
  designation, not the NMX one (inference).

### 1.9 Australia and New Zealand (note only)

- **AS/NZS 3678:2016 Grade 250 and 350** are the as-rolled equivalents of A36 and A572-50. Yield
  is banded (§3).
- **AS/NZS 3597 Grade 700:** Bisalloy Structural 80 is made to it, with 0.2 % proof 690 MPa at
  6–65 mm, 790–930 MPa tensile, 18 % on a 50 mm gauge, and Charpy at −40 °C [P32].
- Not North American supply.

---

## 2. Why direct comparison misleads, and the conversions that exist

### 2.1 Yield

| System | What is reported | Notes |
|---|---|---|
| ASTM A36, A572 | **Yield point**: drop of the beam or halt of the pointer, top of the knee on an autographic curve, or total extension under load (0.5 %) | A370 §14.1 [S4]. A6 §10.2: yield strength by 0.2 % offset or 0.5 % EUL "unless otherwise stated in the material specification" [P49]. On a sharp-yielding steel the drop-of-beam value sits at the upper yield |
| ASTM A514 | **Yield strength**, 0.2 % offset or 0.5 % EUL | A514-22 Table 2 note A [P4]. Q&T steel yields continuously, so the offset defines it |
| EN 10025-2, GB/T 700/1591 | **ReH**, upper yield strength | GB/T 1591 allows Rp0.2 "when yielding is not distinct" [P31] |
| EN 10025-6 (Q&T) | ReH; in practice Rp0.2 | Q&T plate rarely shows a yield drop (inference; one secondary source [S38]) |
| JIS G 3101/3106/3128 | "Yield point or proof stress" | SHY685 is a proof stress [S18] |
| AS 3597 / Bisalloy | 0.2 % proof stress | [P32] |

**Rule of thumb, not a conversion.** No published formula converts ReH to Rp0.2:

- On a discontinuously yielding plate, a 0.2 % offset taken in the yield plateau reads near the
  lower yield, below ReH.
- One secondary source puts ReH 10–30 MPa above Rp0.2 for 235–355 MPa steels [S30].
- Instron reported offset values averaging 21 % below upper yield on one discontinuous material
  [S29] (one source).
- Strain rate also moves ReH. ISO 6892-1:2019 recommends strain-rate control (method A) [P17].

**What to do:** order by one method and write it on the PO ("yield point per A370" or "ReH per ISO
6892-1"). Never accept a substitute because its number is a few MPa higher.

### 2.2 Elongation

- **ASTM** reports elongation on fixed gauges: 8 in (200 mm) on a 1-1/2 in wide plate specimen,
  and 2 in (50 mm) on the same specimen or a 0.500 in round.
  - A36: 20 % in 8 in and 23 % in 2 in.
  - A572-50: 18 % and 21 %.
  - A514: 18 % in 2 in to 2-1/2 in.
  - Plates over 24 in wide are tested transverse with a 2-point reduction [S1][P25][P4].
- **EN, GB/T and AS/NZS** use the proportional gauge L0 = 5.65√S0 [S11][P31][P34].
- **JIS** uses test pieces No.1A (200 mm gauge), No.5 (50 mm) and No.4 (round) [P27][S18].

**ISO 2566-1:2021 (Oliver formula):** Ar = A × 2 × (√S0 / L0)^0.4, where A is the elongation on
5.65√S0 [P16].

- **Reliable for:** C, C-Mn, Mo and Cr-Mo steels at 300–700 MPa tensile, hot-rolled, normalized or
  annealed.
- **Not applicable to:** cold-reduced, **quenched and tempered**, or austenitic steels.
- **For acceptance:** "only by agreement between the customer and supplier". In a dispute, the
  specification's own gauge length governs.

Worked conversions (my arithmetic with the ISO formula; specimen 1-1/2 in wide by plate thickness):

| Plate | Factor 5.65√S0 → 8 in | A36 20 % in 8 in ≈ % on 5.65√S0 | A572-50 18 % in 8 in ≈ | Compare |
|---|---|---|---|---|
| 3/8 in (9.5 mm) | 0.776 | 25.8 | 23.2 | S235 26, S275 23, S355 22 |
| 3/4 in (19 mm) | 0.891 | 22.4 | 20.2 | as above |
| 1-1/2 in (38 mm) | 1.024 | 19.5 | 17.6 | S355 22 (16–40 mm) |

A 2 in elongation on a 0.500 in round (4d) converts by ISO Table 1's factor 1.093: 23 % on 4d ≈
21.0 % on 5.65√S0, and 21 % ≈ 19.2 % [P16]. So A36's elongation minimum is about the same as
S275's at 3/4 in. It is higher than S355's for thin plate and lower for thick (inference from the
table above). **None of this applies to A514, S690QL or AR plate.**

### 2.3 Charpy

| System | Charpy requirement | Conversion |
|---|---|---|
| ASTM A36 / A572 / A514 | None unless ordered as an A6 supplementary requirement (sampling per A673). A572 §1.2: "notch toughness requirements are to be negotiated" [S2] | 27 J = 19.9 ft·lbf; 34 J = 25.1; 40 J = 29.5; 47 J = 34.7 |
| EN 10025-2 | Built into the name: JR/J0/J2 27 J at +20/0/−20 °C; K2 40 J at −20 °C. Full-size 10 × 10 mm V-notch, longitudinal [S12] | |
| EN 10025-6 S690QL | Longitudinal 50 J at 0 °C, 40 J at −20 °C, 30 J at −40 °C; transverse 35/30/27 J [P21] | |
| GB/T 1591-2018 | Q355B 34 J longitudinal / 27 J transverse at +20 °C; C at 0 °C; D at −20 °C. Specimen 10 × 10 × 55 mm; ≥ 6 mm thick. A secondary guide reads Table 11 footnote a as limiting the printed Q355D values to plate over 250 mm; the copy I read did not settle it [P31][S19] | |
| GB/T 700 Q235B | 27 J at +20 °C longitudinal, ≥12 mm. May be waived under 25 mm by agreement [S20] | |
| JIS SM400B/SM490B/SM490YB | 27 J at 0 °C, rolling direction, > 12 mm (C grades 47 J) [P27] | |
| JIS SHY685 / 685NS | 47 J average, 27 J single, at −20 °C / −40 °C [S18] | |
| CSA G40.21 WT | Categories 1–4: 27 J at 0, −20, −30, −45 °C; category 5 by the purchaser [S16] | |
| AS/NZS 3678 L0 / L15 | 27 J average at 0 °C / −15 °C, longitudinal [P34] | |

**Comparing these:**

- A JR plate has passed a room-temperature check that A36 never gets.
- A J2 or CSA Cat 2 plate has passed a −4 °F check.
- Energy per specimen, orientation (longitudinal vs transverse), averaging rules and sub-size
  scaling all differ.
- If toughness matters, write the temperature, energy, orientation and specimen size on the order
  (A6 supplementary requirement plus A673 frequency) rather than relying on a grade letter from
  another system.

### 2.4 Chemistry and CEV

- **ASTM A36 and A572:** limit C, Mn, P, S and Si, with no CEV ceiling.
- **EN 10025-2:** caps CEV by thickness. S355: 0.45 (≤30 mm), 0.47 (30–150 mm), 0.49 (150–250)
  [P19].
- **EN 10025-6 S690QL:** CEV max 0.65 / 0.77 / 0.83 by band [P21].
- **JIS G 3128:** caps Ceq with its own formula, C + Mn/6 + Si/24 + Ni/40 + Cr/5 + Mo/4 + V/14
  [S18]. That isn't the IIW CEV, so the numbers aren't comparable.
- **JIS SS400:** limits only P and S, so it has no carbon ceiling at all [P27].
- **GB/T 700 Q235B:** allows P and S to 0.045 % against A36's 0.030 % (2019) [S20][S1].
- **Older A36 tables** (distributor sheets, the 2017 UNS handbook) still show P 0.04 / S 0.05. A
  certificate to A36-19 must meet 0.030/0.030 [S1][S9].

### 2.5 Equivalence grades used in the data file

| Grade | Meaning |
|---|---|
| **Close** | Strength within about 3 % of the US anchor in that thickness band, same yield concept, and no missing requirement the US spec has |
| **Near** | Strength similar, but the yield method, thickness banding, tensile cap, toughness or chemistry basis differs enough to need checking |
| **Not equivalent** | A material difference: yield below the anchor in every band, no chemistry control, a different heat-treated condition, or a hardness window that excludes the anchor |

---

## 3. Crosswalk tables by family

Minimum values unless marked. Yield in ksi [MPa]; the yield definition per §2.1. Full banding,
chemistry and sources are in the data file.

### 3.1 Mild structural (A36 class)

| Designation | Thickness band | Yield min | Tensile | Elongation (basis) | Charpy | Chemistry highlights | vs A36 |
|---|---|---|---|---|---|---|---|
| **ASTM A36/A36M-19** | to 8 in [200 mm] | 36 [250] (yield point) | 58–80 [400–550] | 20 % in 8 in; 23 % in 2 in | none unless ordered | C 0.25 (≤1-1/2 in) to 0.29 (>4 in); Mn 0.80–1.20 over 3/4 in; P/S 0.030; Si 0.40 or 0.15–0.40 over 1-1/2 in | anchor |
| ASTM A36 | > 8 in | 32 [220] | 58–80 | same | none | C 0.29 | anchor |
| ASME SA-36 | as A36 | as A36 | as A36 | as A36 | – | identical with A36-19 | close |
| CSA G40.21 300W (44W) | ≤ 2.5 in / > 2.5 in | 44 / 40 | 64–90 | 2 in & 8 in | WT categories | – | near (stronger) |
| EN S235JR/J0/J2 | ≤16 / 16–40 / 40–63 / 63–100 mm | 34.1 / 32.6 / 31.2 / 31.2 [235/225/215/215] (ReH) | 52.2–74.0 [360–510] | 26/26/25/24 % on 5.65√S0 (L) | 27 J at +20/0/−20 °C | C 0.17; Mn 1.40; CEV ≤ 0.35–0.38 | near (weaker over 16 mm) |
| EN S275JR/J0/J2 | ≤16 / 16–40 / 40–63 / 63–80 / 80–100 mm | 39.9 / 38.4 / 37.0 / 35.5 / 34.1 [275/265/255/245/235] | 59.5–81.2 [410–560] | 23 % (≤40 mm) | as above | C 0.21 (JR); CEV ≤ 0.40–0.42 | near (stronger thin, equal at 80–100 mm) |
| ISO 630-2 S235/S275 (SG250) | 3–400 mm | not read | – | – | B/C/D | – | near |
| JIS SS400 (G 3101:2024) | ≤16 / 16–40 / 40–100 / >100 mm | 35.5 / 34.1 / 31.2 / 29.7 [245/235/215/205] | 58.0–74.0 [400–510] | 17 % No.1A / 21 % / 23 % No.4 | **none** | **only P, S ≤ 0.050** | **not equivalent** (no C or Mn control) |
| JIS SM400B (G 3106:2024) | ≤16 / 16–40 / 40–100 mm | 35.5 / 34.1 / 31.2 | 58.0–74.0 | 18 / 22 / 24 % | 27 J at 0 °C | C 0.20; Mn 0.60–1.40 (2024) or 1.50 (2015) | near |
| GB/T 700 Q235B | ≤16 / 16–40 / 40–60 / 60–100 / 100–150 mm | 34.1 / 32.6 / 31.2 / 31.2 / 28.3 [235/225/215/215/195] (ReH) | 53.7–72.5 [370–500] | 26/26/25/24/22 %; plate transverse −2 | 27 J at +20 °C | C 0.20; Mn 1.40; P/S 0.045 | near |
| AS/NZS 3678 Grade 250 | ≤8 / 8–12 / 12–50 / 50–80 / 80–150 mm | 40.6 / 37.7 / 36.3 / 34.8 / 33.4 [280/260/250/240/230] | ≥ 59.5 [410] | 22 % on 5.65√S0 | L0 0 °C / L15 −15 °C, 27 J | – | close (8–50 mm) |
| NMX-B-254 | – | 36 [250] | 58–80 | – | – | NEQ; A36-based | close (inference) |
| DIN St 37-2 | – | – | – | – | – | withdrawn | ≈ S235JR |

### 3.2 HSLA 50 ksi (A572-50 class)

| Designation | Thickness band | Yield min | Tensile | Elongation | Charpy | Chemistry | vs A572-50 |
|---|---|---|---|---|---|---|---|
| **ASTM A572 Gr 50** (21e1 read; -25 current) | to 4 in | 50 [345] (yield point) | ≥ 65 [450], no max | 18 % in 8 in; 21 % in 2 in | negotiated | C 0.23; Mn 1.35 (to 1.60 by the C trade-off; 0.80 min over 3/8 in); P/S 0.030; Si 0.40 or 0.15–0.40 over 1-1/2 in; Nb/V/Ti/N Type 1, 2, 3 or 5 | anchor |
| ASME SA-572 | as A572 | – | – | – | – | identical with A572-21e1 | close |
| CSA 350W (50W) | ≤ 2.5 in / > 2.5 in | 50 / 46 | 65–95 | 20 % in 2 in; 17 % in 8 in (transverse) | WT Cat 1–4 | – | close ≤ 2.5 in; near above |
| EN S355JR/J0/J2/K2 | ≤16 / 16–40 / 40–63 / 63–80 / 80–100 / 100–150 mm | 51.5 / 50.0 / 48.6 / 47.1 / 45.7 / 42.8 (ReH) | 68.2–91.4 [470–630]; 65.3–87.0 over 100 mm | 22/22/21/20/20/18 % L; 20/20/19/18/18/18 % T | JR +20, J0 0, J2 −20 °C at 27 J; K2 40 J at −20 °C | J2: C 0.20 (≤40) / 0.22; Mn 1.60; Si 0.55; P/S 0.025; CEV ≤ 0.45/0.47 | close ≤ 40 mm; near above |
| JIS SM490B | ≤16 / 16–40 / 40–100 mm | **47.1** / 45.7 / 42.8 | 71.1–88.5 [490–610] | 17/21/23 % | 27 J at 0 °C | C 0.18; Mn 1.65 | **not equivalent** (below 50 ksi) |
| JIS SM490YB | ≤16 / 16–40 / 40–75 / 75–100 mm | 52.9 / 51.5 / 48.6 / 47.1 [365/355/335/325] | 71.1–88.5 | 15/19/21 % | 27 J at 0 °C | C 0.20; Mn 1.65 | close ≤ 40 mm |
| GB/T 1591 Q355B/C/D | ≤16 … 100–150 mm | 51.5 … 42.8 (as S355) | 68.2–91.4; 65.3–87.0 over 100 mm | 22/20 … 18/18 (L/T); plate is tested T | B +20, C 0, D −20 °C; 34 J L / 27 J T | not read | close ≤ 40 mm |
| AS/NZS 3678 Grade 350 | ≤12 / 12–20 / 20–80 / 80–150 mm | 52.2 / 50.8 / 49.3 / 47.9 | ≥ 65.3 [450] | 20 % | L0 / L15 | – | close to 20 mm; near above |
| NMX-B-284 Clase A 345 | – | 50 | 65 | – | – | A572-15-based | close (inference) |
| DIN St 52-3 | – | – | – | – | – | withdrawn | ≈ S355J2 |

### 3.3 Q&T 100 ksi structural (A514 class)

| Designation | Thickness band | Yield min | Tensile | Elongation | Charpy | Notes | vs A514 |
|---|---|---|---|---|---|---|---|
| **ASTM A514/A514M-22** | ≤ 3/4 in / 3/4–2-1/2 / 2-1/2–6 in | 100 / 100 / 90 [690/690/620] (0.2 % offset) | 110–130 / 110–130 / 100–130 | 18 / 18 / 16 % in 2 in; RA 40/50 % | none unless ordered | Q from ≥ 1650 °F, **T ≥ 1150 °F**; 235–293 HBW only to 3/4 in; Grades A, B (to 1-1/4 in), E, P, Q (to 6 in), F, S (to 2-1/2 in), H (to 2 in) | anchor |
| ASME SA-517 (= A517-17 + B footnote) | ≤ 2-1/2 / > 2-1/2 in | 100 / 90 | **115–135 / 105–135** | – | – | pressure-vessel grade; no SA-514 exists | near |
| CSA 700Q/700QT (100Q/QT) | ≤ 2.5 / > 2.5 in | 100 / 90 | 110–130 | 18 % in 2 in | QT by category | Algoma 100 certified to 700QT and A514 Gr S | close |
| EN S690Q/QL/QL1 (EN 10025-6:2019+A1:2022) | 3–50 / 50–100 / 100–150 mm | 100.1 / 94.3 / 91.4 [690/650/630] | 111.7–**136.3** / 110.2–134.9 / 103.0–130.5 | 14 % on 5.65√S0 | QL L 50/40/30 J at 0/−20/−40 °C; T 35/30/27 J | CEV max 0.65/0.77/0.83; C 0.20, Ni 2.0, Cr 1.50, Mo 0.70, B 0.005 | near (tensile cap above 130 ksi) |
| ISO 630-4 S690Q / SG700Q | 3–200 mm | not read | – | – | – | replaces withdrawn ISO 4950-3 | near |
| JIS SHY685/N/NS (G 3128:2021) | 6–50 / 50–100 mm | **99.4** / 96.5 [685/665] (proof) | 113.1–134.9 / 110.2–132.0 | 16 % No.5 or No.4 | 47 J at −20 °C (NS: −40 °C) | JIS Ceq ≤ 0.60 / 0.63 | near |
| GB/T 16270 Q690C/D/E/F | ≤ 50 mm | 100.1 [690] | 111.7–136.3 | 14 % | 0/−20/−40/−60 °C; energy not confirmed | Annex A maps D→S690Q, E→S690QL, F→S690QL1 | near |
| AS/NZS 3597 Gr 700 (Bisalloy 80) | 6–65 / 70–100 mm | 100.1 / 89.9 | 114.6–134.9 / 104.4–130.5 | 18 / 16 % on 50 mm | 40 J at −40 °C L (12–65 mm) | note only | near |

### 3.4 AR as-rolled (AR235 class)

| Designation | Hardness | Basis | Standard? | vs SSAB AR235 |
|---|---|---|---|---|
| SSAB AR235 (to 1 in) | 200–280 HBW typical, 235 nominal | chemistry-only product; Brinell 0.5–3 mm deep if specified; C 0.40, Mn 1.50, CEV ~0.65 | none | anchor |
| CMC TruWEAR AR235F (to 1/2 in) | 235 nominal | surface; "90 % through hardness"; C 0.24, Mn 1.60, CEV 0.58 | none | near |
| GB/T 24186 NM300 | 270–330 HBW (≤ 80 mm), 270–340 (80–120) | surface | yes (China) | not equivalent (harder, Q/QT route) |
| ASTM/EN/JIS/CSA/ISO | – | – | **no AR standard** | – |

### 3.5 AR quenched and tempered 400/450/500

| Designation | Guaranteed hardness | Where measured | Thickness | CEV typical | vs US anchor |
|---|---|---|---|---|---|
| SSAB AR400F | 360–444 HBW | A370, 0.5–3 mm deep | 3/16–2 in | 0.43 → 0.58 with thickness | AR400 anchor |
| Hardox 400 | 370–430 | ISO 6506-1, 0.5–3 mm; core ≥ 90 % of minimum | 4–130 mm | 0.39–0.44 (≤20 mm) → 0.89 (80–130 mm) | close (inside the AR400F window) |
| NM400 (GB/T 24186-2022) | 370–430 (≤ 80 mm), 360–440 (80–120) | **surface**; core only by agreement | to 120 mm | not read | near |
| JFE-EH400 | ≥ 401, no maximum | surface, average of 5 | 6–50 mm | – | not equivalent |
| Hardox 450 | 425–475 | 0.5–3 mm | 3.2–160 mm | 0.45 → 0.71 | close to NM450 |
| NM450 | 420–480 (≤80), 410–480 (80–120) | surface | to 120 mm | – | near |
| Generic AR500 | 477–534 (also sold as 470–530, 470–540, 460–550) | often surface only | – | – | AR500 anchor |
| Hardox 500 | 470–530 | 0.5–3 mm | 4–103 mm | 0.51 → 0.86 | near |
| NM500 | 470–540 (≤ 70 mm), 450–540 (70–100) | surface | to 100 mm | – | near |
| MIL-DTL-46100 | 477–534 | surface | 0.118–2 in | – | not equivalent (armor) |

Sources for §3.4–3.5: R34 §1.1–1.3, R33 §1.2, the R34 data file and SSAB's product program [P37].
The NM Charpy suffixes D and E add −20 and −40 °C tests (24 J ≤ 80 mm in a copy quoted by R33,
unverified).

---

## 4. Physical properties

Room-temperature values unless stated. They are typical or design values, not guarantees.

| Property | Mild and HSLA (A36, A572, S355) | Q&T alloy (A514 class, AR400–500) | Sources and notes |
|---|---|---|---|
| Density | 7.85 g/cm³ (0.284 lb/in³; 490 lb/ft³) | 7.85 g/cm³ | thyssenkrupp S355 sheet [P19]; Hardox 450 [S34] |
| Young's modulus E | Design: 29,000 ksi (200 GPa, AISC); ASME TM-1 29.5 × 10⁶ psi (203 GPa) at 70 °F for C ≤ 0.30 %; EN 1993-1-1 210 GPa; mill 210 GPa at 20 °C, 205 at 100 °C, 197 at 200 °C, 190 at 300 °C | ~210 GPa; differs from carbon steel by about 1 % (inference; ASME TM-1 gives 29.2 for Group A C-Mo vs 29.5) | [P10][S27][S13][P19][S34] |
| Shear modulus G | 11,200 ksi (77.2 GPa, AISC); 81 GPa (EN 1993-1-1) | ~80 GPa | [P10][S13] |
| Poisson's ratio | 0.30 | 0.30 | ASME PRD as summarized [S28]; EN 1993 |
| Thermal expansion, mean | 11.5 (20–100 °C), 12.1 (20–200), 12.9 (20–300) × 10⁻⁶/K = 6.4 / 6.7 / 7.2 × 10⁻⁶/°F; EN 1993 design 12 × 10⁻⁶/K; AISC fire design 7.8 × 10⁻⁶/°F above 150 °F | Q&T Toolox: 10.6–11.0 at 20 °C, 12.3–12.8 at 200 °C, 14.1–14.6 at 400 °C (× 10⁻⁶/K) | [P19][S13][P10][P40]. ASME TE-1 values not read |
| Thermal conductivity | 54 W/m·K (31 Btu/h·ft·°F) at 20 °C; EN 1993-1-2 53.3 | **26–32 W/m·K** (Toolox 33/44/46 at 20 °C); Hardox 450 38 W/m·K (one secondary source) | [P19][S13][P40][S34]. ASME TCD not read |
| Specific heat | 461 J/kg·K (0.110 Btu/lb·°F); EN 1993-1-2 440 at 20 °C; AISC App. 4 implies 0.11 Btu/lb·°F | ~470 J/kg·K (one secondary source) | [P19][S13][P10][S34] |
| Electrical resistivity | 0.15 µΩ·m (Ω·mm²/m) at 20 °C | ~0.24 µΩ·m (one secondary source) | [P19][S34] |
| Melting range | about 1420–1520 °C (2590–2770 °F) | Hardox 450: solidus 1460 °C, liquidus 1500 °C (secondary) | [S33][S34]; no primary found |

**Where Q&T grades differ:**

- **Heat flow.** Lower conductivity means a torch, arc or preheat torch builds local temperature
  faster and the heat spreads more slowly (inference from the conductivities).
- **Softening.** SSAB's rule: when cutting plate 30 mm or thicker with oxy-fuel, parts with cuts
  less than 200 mm (7.9 in) apart risk losing hardness through the whole piece [P38].
- **High-temperature strength.** Q&T keeps strength at temperature differently. Toolox 44 holds a
  1150 MPa Rp0.2 at 200 °C against 1300 at 20 °C [P40]. AISC's retention table is limited to
  Fy ≤ 65 ksi [P10].

---

## 5. Hardness conversion (non-austenitic steels)

**Caveats before using any of this:**

- **ASTM E140** §6.1–6.3: conversions are valid only for the materials stated and are "only an
  approximate process". Apply them "primarily to … specification limits" and avoid converting test
  data [P6].
- **E140 Table 1** assumes homogeneous material (R34 §3.2).
- **ASTM A370's tables** add approximate tensile strength, with the warning that steels "of
  various compositions and processing histories will deviate". Caution if they are "used for the
  acceptance or rejection of product" [S4].
- **ISO 18265:2013** (confirmed 2024) is the ISO counterpart (R34 §1.1). Its tables were not read.
- **Brinell's ceiling:** E10 brackets values above about 650 HBW (R34 §3.1).

Values below are from A370-19e1 Tables 2 and 3 (the same relationships as E140 Tables 1 and 2),
interpolated linearly by me between whole HRC or HRB numbers [S4].

| HBW (10/3000) | HRB | HRC | HV | Approx. tensile, ksi (MPa) | Where it falls |
|---|---|---|---|---|---|
| 150 | 80 | – | 150 | 72 (495) | soft A36 / S235 |
| 200 | 93 | – | 200 | 94 (650) | AR200, tempered HSLA |
| 235 | 99 | 21.7 | 235 (B scale) / 246 (C scale) | 114 (785) | AR235 nominal; bottom of A514's 235–293 |
| 300 | – | 31.9 | 317 | 145 (1000) | top of A514; NM300 |
| 360 | – | 38.8 | 380 | 176 (1210) | AR400F minimum |
| 400 | – | 43.0 | 423 | 201 (1390) | AR400 nominal |
| 450 | – | 47.6 | 479 | 235 (1620) | AR450 |
| 500 | – | 51.2 | 532 | 266 (1840) | AR500 |
| 550 | – | 54.4 | 584 | 296 (2040) | AR550 |
| 600 | – | 57.2 | 638 | 328 (2260) | AR600; near Brinell's upper limit |

- **Rule of thumb:** tensile in ksi ≈ HBW ÷ 2 across this range, and tensile in MPa ≈ 3.3–3.8 ×
  HBW (inference from the table). It doesn't hold for cold-worked material or for surfaces that
  differ from the core.
- **Surface readings:** a portable reading on mill skin reads low, because AR plate is guaranteed
  0.5–3 mm below the surface (R34 §3.1).

---

## 6. Metallurgy, plainly

### 6.1 Microstructures

| Family | As-delivered microstructure | Where its strength comes from |
|---|---|---|
| A36, Q235, S235/S275, SS400 | Ferrite (soft iron) plus pearlite (bands of iron carbide), hot-rolled | Carbon (pearlite fraction), Mn in solution, grain size |
| AR235 (as-rolled high C) | Ferrite-pearlite with more pearlite: C up to 0.40 % in SSAB AR235 | More carbon gives more pearlite and more hardness, at the cost of weldability (CEV ~0.65) |
| A572-50, S355, Q355, 350W | Fine-grained ferrite-pearlite, **microalloyed**: Nb, V and Ti carbonitrides refine the grain during rolling and add precipitation strength | Nb holds back recrystallization during rolling, so grains refine even at 925 °C finishing. V gives precipitation strengthening. Ti nitrides pin grains at high temperature [S26][P46] |
| A514, S690QL, SHY685, Q690, 700Q | **Tempered martensite or bainite**, quenched from ≥ 1650 °F and tempered ≥ 1150 °F (A514) | Martensite from the quench, toughened by tempering. Boron, Cr, Mo and Ni give hardenability [P4][P47] |
| AR400–AR500, Hardox, NM | Martensite (lath), as-quenched or lightly tempered (Hardox 450: "quenching martensite … with areas of tempered martensite") | Carbon level sets the hardness of the martensite; alloy sets how deep it forms [P48] |

### 6.2 What each element does

| Element | Role in these steels | Source |
|---|---|---|
| C | Main strengthener. Sets the hardness of martensite (AR grade level) and the pearlite fraction. The largest single driver of HAZ hardness and cold cracking | [P46][P47] |
| Mn | Ties up sulfur as MnS (avoids hot shortness); solid-solution strength (about 3 MPa per 0.1 %); adds hardenability | [P46] |
| Si | Deoxidizer (about 8 MPa per 0.1 % Si). Si between about 0.15–0.25 % with low P suits galvanizing (EN 10025-2 option) [P20]; outside it, zinc growth is uneven | [P46][P20] |
| Cr | Hardenability; carbides in tool and wear steels. Thick Hardox carries more | [P46][P48] |
| Mo | Strong hardenability; resists softening on tempering; prevents temper embrittlement (Hardox 450 keeps Mo above 0.20 % for this reason) | [P46][P48] |
| Ni | Hardenability and low-temperature toughness. A514 Grades P and Q (6 in) carry 1.20–1.50 % | [P46][P4] |
| B | "On a weight percent basis … the most powerful hardenability element": about 0.0005–0.003 % works. Needs Ti (or Al) to tie up nitrogen first. Above about 0.004 % it hurts toughness | [P46][S26] |
| Nb (Cb) | Grain refinement by holding back austenite recrystallization; precipitation strength. The "columbium" in A572's title | [S26][P46] |
| V | Precipitation strengthening (V carbonitrides) in HSLA plate; some hardenability | [P46] |
| Ti | Forms TiN to pin grains; protects boron. A514 allows Ti up to 0.06 % "to protect the boron additions" | [P46][P4] |
| Cu | Residual in scrap-based EAF steel. A36 and A572 allow a minimum 0.20 % only when "copper steel" is ordered (atmospheric corrosion). It raises CEV via (Cu + Ni)/15 | [S1][P46] |

### 6.3 Hardenability and through-hardness

- **How it works.** A plate quenches from both faces, and mid-thickness cools slowest. In Q&T
  plate, Goodall measured core cooling of 30–51 °C/s in 20 mm plate, 9–11 °C/s in 50 mm and
  4–5 °C/s in 75 mm. In that steel, any cooling slower than 21 °C/s (plates over about 33 mm)
  gave mixed martensite and bainite instead of full martensite [P47].
- **Why thick AR plate carries more alloy.** It needs extra Cr, Mo, Ni and B to push the
  transformation late enough for the core to still form martensite. Konat et al. explain the range
  in Hardox 450 chemistry the same way: "the need to obtain a homogeneous structure, as well as a
  similar level of hardness across the plate cross-section" [P48].
- **The evidence in the numbers.** Hardox 400's typical CEV rises from 0.39 (4–8 mm) to 0.89
  (80–130 mm) (R34 data file).
- **Where the hardness drop sits, and how each spec handles it.**
  - Where hardenability falls short, hardness drops toward mid-thickness.
  - **Hardox** guarantees the core at ≥ 90 % of the minimum.
  - **US AR plate** is often surface-only.
  - **GB/T 24186 NM** gives a core value only by agreement (R34 §1.2, R33 §1.2).
- **For a part machined or worn deep into thick plate,** order a core-hardness requirement
  (inference).

### 6.4 Carbon equivalents: what each predicts

| Formula | Expression | Use |
|---|---|---|
| IIW CEV | C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15 | Hardenability of the HAZ in C and C-Mn steels with roughly 0.15–0.30 % C. Used in EN 10025 limits and EN 1011-2 method A [P43][S24] |
| AWS CE | C + (Mn + Si)/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15 | D1.1 Annex B hardness-control method and zone chart [P45][S25] |
| Pcm (Ito–Bessyo) | C + Si/30 + (Mn + Cu + Cr)/20 + Ni/60 + Mo/15 + V/10 + 5B | Cold-cracking index for **low-carbon** steels. D1.1's method uses Pcm below 0.11 % C and CE at or above it [S24] |
| CET (EN 1011-2) | C + (Mn + Mo)/10 + (Cr + Cu)/20 + Ni/40 | Preheat to avoid hydrogen cracking (EN 1011-2 method B). Validity: CET 0.20–0.50, C 0.05–0.32 %, thickness 10–90 mm (as summarized [S25]). SSAB publishes CEV and CET for every Hardox and Strenx plate [P37] |
| CEN (Yurioka) | spans both regimes | CEN = 2Pcm − 0.092 for C ≤ 0.17 %; CEN = CE IIW + 0.012 for C ≥ 0.17 % [P43] |

**Plain reading:**

- CEV asks how hard the HAZ can get.
- Pcm and CET ask how likely the joint is to crack from hydrogen at a given preheat.
- Boron counts heavily in Pcm (×5) and not at all in CEV or CET. Boron-treated Q&T and AR plate
  can look better on CEV than it welds (inference from the formulas).
- AWS D14.8M (ISO/TR 17844) holds all four preheat methods side by side [P45].

### 6.5 Hydrogen cracking

- **The four conditions.** Cold cracking needs four things together: hydrogen, a susceptible
  (hard) microstructure, tensile stress, and a temperature near ambient [P44].
- **When the HAZ is at risk.** Risk is low below about 300 HV and significant above 350 HV
  [S39]. 350 HV is about 330 HBW, so every AR400–500 plate and most A514 HAZs start in the risk
  zone (inference from §5).
- **Why cracking is delayed.** Hydrogen diffuses toward high-stress points after welding [P44]:
  - C-Mn steel (≤ 450 MPa yield, ≤ 50 mm): the longest delay to crack initiation was 4.7 h at
    ≤ 2.4 kJ/mm SMAW.
  - **100 ksi (690 MPa) steel:** cracks started up to **64 h** after welding and grew to
    **140 h**. TWI recommends **72 h** before inspection.
- **Countermeasures** (preheat, low-hydrogen filler, controlled heat input) are in the
  fabrication brief.

### 6.6 Tempering, softening, and why heat undoes Q&T plate

- **The mechanism.** Tempering martensite rejects carbon into carbides, which then coarsen.
  Alloying elements slow this down, so alloy steels must be tempered hotter for the same hardness
  [S26]. Any later heating above the original tempering temperature continues the process, and
  the plate softens toward ferrite and carbides.
- **What "re-quench it" means.** Heating into the austenite range and cooling in air gives a
  different structure entirely. Re-hardening needs the mill's quench equipment and "makes the
  inspection documents invalid" [P41].

| Grade | Limit published | Source |
|---|---|---|
| A514 | Tempered at ≥ 1150 °F (620 °C), so 1150 °F is the floor, not the ceiling | [P4] |
| Q&T steel, heat straightening (D1.1) | ≤ 1100 °F (600 °C); other steels ≤ 1200 °F (650 °C); no accelerated cooling above 600 °F (315 °C) | [S8] (D1.1:2006 §8.5.5) |
| EN 10025-6 Q&T (S690QL) | Stress relief ≤ 30 K below the tempering temperature, normally 550–580 °C; flame straightening ≤ 600 °C for ≤ 10 min does no harm to S690QL/S960QL | [P41] |
| Strenx 700 PWHT | 550–580 °C | [P39] |
| Algoma 100 (A514 Gr S / 700QT) | About 1000 °F (535 °C) for about 20 min for hot forming or stress relief | [P24] |
| Hardox 400–600 | Properties lost above 250 °C (482 °F); Hardox Extreme 150 °C | [S23] |
| Hardox, maximum preheat | 225 °C for 400/450/500; 200 °C for 550; 180 °C for 600 | [P38] |
| EN 10025 (non-Q&T) stress relief | > 580 °C for > 1 h may degrade properties | [P41] |

**Applied to a small shop's processes** (all inference from the limits above):

- **Galvanizing (820–850 °F, 438–454 °C)** [P42]:
  - A36 and A572: no change.
  - A514: below its tempering temperature. AGA says to test parts heat-treated at or below
    galvanizing temperature, and AISC prohibits galvanizing A709 HPS 70W and HPS 100W [P42].
  - Hardox and AR400–500: well above their 250 °C limit, so expect a hardness loss.
- **Hydrogen embrittlement:** a concern above about 150 ksi tensile, and for 100–150 ksi steels
  with hard zones from welding or thermal cutting [P42].
- **Hot forming:** heats Q&T plate past its temper. Only the producer's procedure (e.g. Algoma's
  1000 °F, 20 min) keeps the certificate valid.
- **Flame straightening Q&T:** stay under 1100 °F (A514) or 600 °C (EN Q&T), measured with
  crayons or a thermocouple. For AR plate, any visible heat is past the 250 °C limit.
- **Thermal cutting:** leaves a re-quenched edge (about 1–2 mm, harder) backed by a tempered,
  softer band [P38].

---

## 7. What to put on a purchase order when crossing standards

- **Name one specification, its edition and the unit system.** ASTM, CSA and ASME all forbid
  mixing inch-pound and SI values [P1][P22].
- **State the yield method and the elongation gauge** if a non-US certificate is acceptable.
  Otherwise require the US spec's own test.
- **State Charpy explicitly:** temperature, energy, orientation, specimen size, and frequency
  (A673 H or P).
- **For thick EN, GB/T or JIS plate,** check the yield for the actual thickness band, not the
  grade name.
- **For AR plate:** Brinell window, test depth, core requirement if needed, CEV maximum, and the
  certificate type. See R34 §7.

---

## Not found or unverified

- **ASTM editions not read:** A572/A572M-25 (Nov 2025) and A6/A6M-26a. All A572 chemistry here is
  from an A572-21 copy.
- **A514 text:** A514-22 was read from a redline posted by a distributor [P4]; the supplementary
  requirements section was not reached.
- **ASME:** the 2025 Part A cover sheets for SA-36 and SA-572 (the 2023 sheets were read). Part D
  2025 tables TE-1, TCD and PRD values were not read, and TM-1 comes from a 1995 edition as
  reproduced. Whether ASME BPVC is itself an ANS: not checked.
- **AISC Manual** Table 2-4 (Fy/Fu by spec): not read.
- **AWS D1.1:2025** Tables 5.6 and 6.10: not read; groupings are from the 2020 edition. The
  current clause number for the heat-straightening limit: not found (2006 text read).
- **ISO tables not read:** ISO 630-2 and ISO 630-4. ISO 148-1, 6506-1, 6507-1 and 6508-1
  editions: not checked. ISO 18265 tables: not read.
- **EN 10025-2:2019 tables** were read only through mills' and distributors' reproductions. They
  disagree on P/S for JR (0.035 vs 0.040; flat vs long products, inference). EN 10025-6 Q and QL1
  Charpy values were not read. Werkstoff numbers 1.0114, 1.0117, 1.0143, 1.0145, 1.0596, 1.8931
  and 1.8988 are from memory, not checked. EN 10027-1/-2 editions: not checked.
- **JIS G 3106:2024:** Mn range for SM400B differs between sources (0.60–1.40 vs 0.60–1.50).
  JIS G 3128:2025 was not read. JIS Z 2241 test-piece dimensions were not verified.
- **GB/T 700:** the 60–100 mm yield for Q235 is 215 MPa in two secondary sources and 205 in one.
  GB/T 1591 chemistry and the Table 11 footnote reading for Q355D were not settled. GB/T 16270
  Charpy energies and thick-band yields were not confirmed. GB/T 24186 chemistry: not read.
- **CSA G40.21** tables: not read; values from SSAB, Leeco and Algoma.
- **NMX-B-254/284** texts: not read.
- **UNS** for A572-50 (K02303: one secondary source) and for A514 Grades Q and S: not found.
- **Physical properties of Q&T grades:** resistivity, specific heat and melting range are from one
  secondary source. No primary SSAB value was found for Hardox.
- **ReH vs Rp0.2:** no published conversion found. The 10–30 MPa figure is one secondary source.

---

## Sources

All read 2026-12-04.

**Standards bodies, codes and producers [P]**

- [P1] ASTM A36/A36M-19 page — https://www.astm.org/a0036_a0036m-19.html
- [P2] ASTM Annual Book Vol 01.04 contents, Jan 2026 (A36-19, A572-25, A514-22, A6-24b, A830-24, A829-25, A673-25) — https://webdesk.jsa.or.jp/link/annualbook/astm26_0104.pdf
- [P3] ASTM Vol 03.01 (E10-23, E18-25, E140-12b(2019)e1, E8-25, E23-25), 03.02 (G65-16(2021)), 01.06 (A385-22, A143-07(2020), A384-24, A123-24), 01.01 (E527-23) contents — https://webdesk.jsa.or.jp/link/annualbook/astm26_0301.pdf ; …astm26_0302.pdf ; …astm26_0106.pdf ; …astm26_0101.pdf
- [P4] ASTM A514/A514M-22 redline (with 18e1), distributor-posted copy — unofficial copy of ASTM A514/A514M, read but not linked
- [P6] ASTM E140 page — https://www.astm.org/e0140-12br19e01.html
- [P7] ASTM A370-26 store page — https://store.astm.org/a0370-26.html
- [P8] ASME BPVC II-A 2025 page — https://www.asme.org/codes-standards/find-codes-standards/bpvc-iia-bpvc-section-ii-materials-part-ferrous-materials-specifications ; contents as reproduced [S] — unofficial copy of ASME BPVC Section II Part A (2025), read but not linked
- [P9] ANSI roles and FAQ — https://www.ansi.org/about/roles ; https://www.ansi.org/standards-faqs
- [P10] ANSI/AISC 360-22 (copy hosted by a fabricator) — https://welovesteelconstruction.ssi-steel.com/wp-content/uploads/2024/08/Specification-AISC-360-22_Specification-for-Structural-Steel-Buildings.pdf
- [P11] AWS D1.1/D1.1M:2025 preview — https://pubs.aws.org/Download_PDFs/D1.1-D1.1M-2025WebPV.pdf
- [P12] SAE J403-2024 listing — https://webstore.ansi.org/standards/sae/sae4032024
- [P13] SAE J404 — https://saemobilus.sae.org/standards/j404_199102-chemical-compositions-sae-alloy-steels
- [P14] ASTM E527 — https://store.astm.org/standards/e527
- [P15] ISO 630-2:2021, 630-4:2021, 630-6:2023, TC 17/SC 3 list — https://www.iso.org/standard/73842.html ; https://www.iso.org/standard/73844.html ; https://www.iso.org/standard/81827.html ; https://www.iso.org/cms/%20render/live/es/sites/isoorg/contents/data/committee/04/63/46354/x/catalogue/p/0/u/1/w/0/d/0
- [P16] ISO 2566-1:2021 page and sample — https://www.iso.org/standard/81245.html ; https://cdn.standards.iteh.ai/samples/81245/c50c057c46b1413f8076ae26ad12ce51/ISO-2566-1-2021.pdf
- [P17] ISO 6892-1:2019 preview — https://webstore.ansi.org/preview-pages/ISO/preview_ISO+6892-1-2019.pdf
- [P18] BS EN 10025-2:2019 sample — https://www.normsplash.com/Samples/BSI/174496531/BS-EN-10025-2-2019-en.pdf
- [P19] thyssenkrupp Schulte, S355 data sheet (07.2017) — https://api-b2b.thyssenkrupp-schulte.de/medias/S355J2-1.0577-07.2017.pdf
- [P20] Stahlwerk Thüringen, EN 10025-2:2019 grades (2025) — https://www.stahlwerk-thueringen.de/wp-content/uploads/2025/07/Structural-steel-grades.pdf
- [P21] Industeel (ArcelorMittal), DoP S690QL rev 6, 2025-11-04 — https://industeel.arcelormittal.com/fichier/dopil_s690ql_1-8928-en-2/
- [P22] CSA G40.20-13/G40.21-13 (R2023) — https://store.csastandards.org/store/product/G40.20-13-G40.21-13/
- [P23] SSAB CSA 50W — https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/csa-g40-21-13/50w
- [P24] Algoma heat-treated plate (2025-09) — https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- [P25] SSAB A572 Grade 50 — https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/astm-a572/grade-50
- [P26] SSAB A514 Grade B — https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/astm-a514/grade-b
- [P27] China Steel (CSC) plate catalog 2025 (JIS G3101-24, G3106-24) — https://www.csc.com.tw/csc/pd/doc/spec_pl_e_2025.pdf ; Kobelco hot-rolled — https://www.kobelco.co.jp/english/products/steel-aluminum/sheet/pdf/netsuen_en_220420.pdf
- [P29] JSA, JIS G 3106:2024 preview — https://webdesk.jsa.or.jp/preview/pre_jis_g_03106_000_000_2024_e_ed10_ch.pdf
- [P31] GB/T 1591-2018 text (unofficial copy) — unofficial copy of GB/T 1591-2018, read but not linked
- [P32] Bisalloy Structural 80 data sheet (2020-08) — https://www.bisalloy.com/app/uploads/sites/3/2025/07/BISALLOY%C2%AE-STRUCTURAL-80-STEEL-1.pdf
- [P33] AS/NZS 3678:2016 preview — https://store.standards.org.au/reader/as-nzs-3678-2016?preview=1
- [P34] BlueScope XLERPLATE (AS/NZS 3678) — https://www.industry.gov.au/sites/default/files/adc/public-record/007-application-bluescopesteel-non-confidentialattachment-3.pdf
- [P35] CANACERO standards list; DOF NMX-B-284-2017; NOM-251-SE-2025; NMX-B-254 record — https://canacero.org.mx/normas/ ; https://diariooficial.gob.mx/nota_detalle.php?codigo=5488124&fecha=27%2F06%2F2017 ; https://diariooficial.segob.gob.mx/nota_detalle.php?codigo=5780066&fecha=13%2F02%2F1926 ; https://platiica.economia.gob.mx/normalizacion/nmx-b-254-canacero-2008/
- [P36] AHMSA design manual — https://www.ahmsa.com/assets/files/manuales/MANUAL_AHMSA_2.pdf
- [P37] SSAB product program 2023 (CEV/CET, typical Charpy) — https://www.ssab.com/-/media/files/en/hardox/813enusssab-product-program-hxsxtxmetricimperialv1020233.pdf
- [P38] SSAB, deformations and thermal effects in cutting — https://www.ssab.com/en/support/how-to-process/how-to-cut/manage-deformations-and-thermal-effects
- [P39] SSAB, 20 questions about welding — https://www.ssab.com/en/support/how-to-process/how-to-weld/welding/20-questions
- [P40] SSAB Toolox typical values (2026-10) — https://www.ssab.com/-/media/files/en/toolox/607entooloxtypical-valuesv3proof220261001.pdf
- [P41] Samuelsson (SSAB) and Schröter (Dillinger), high-performance steels chapter — https://en.dillinger.de/app/uploads/2024/03/20160215033108-dh_production_processes.pdf
- [P42] AGA bridge design guide; hydrogen embrittlement; design guide 2023 — https://galvanizeit.org/uploads/publications/HDG_Bridge_Design_Guide.pdf ; https://galvanizeit.org/knowledgebase/article/hydrogen-embrittlement ; https://galvanizeit.org/uploads/publications/Design-Guide-AGA-2023-reduced-size_2024-09-10-171216_zgwg.pdf
- [P43] TWI, carbon equivalent formulae — https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-the-various-carbon-equivalent-formulae-used-in-relation-to-hydrogen-cracking
- [P44] TWI (Pargeter), delay before hydrogen-crack inspection — https://www.twi-global.com/technical-knowledge/published-papers/evaluation-of-necessary-delay-before-inspection-for-hydrogen-cracks-may-2001
- [P45] AWS Welding Digest, June 2025 (preheat methods) — https://www.aws.org/magazines-and-media/welding-digest/2025/june/wd-june-2025-preheat-and-interpass/
- [P46] Wiley textbook excerpt, ch. 1, alloying elements — https://catalogimages.wiley.com/images/db/pdf/0471449903.excerpt.pdf
- [P47] Goodall, PhD thesis, Univ. of Birmingham (2019) — http://etheses.bham.ac.uk/id/eprint/9932/1/Goodall2020PhD.pdf
- [P48] Konat et al., Materials 14 (2021) 2850 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8198908/
- [P49] ASTM A6/A6M-19 sample (§10.2) — https://www.normsplash.com/Samples/ASTM/914528222/ASTM-A6-A6M-19-en.pdf
- [P50] ASTM A6/A6M-26a — https://store.astm.org/a0006_a0006m-26a.html
- [P51] ASTM A572/A572M-25 listing — https://webstore.ansi.org/standards/astm/astma572a572m25
- [P52] ASTM work item WK96961 (A36 revision) — https://store.astm.org/workitem-wk96961

**Secondary sources and third-party copies [S]**

- [S1] SA-36 (ASME II-A 2023) copy, A36-19 tables — unofficial copy of ASME SA-36 (BPVC Section II-A), read but not linked
- [S2] SA-572 copy — unofficial copy of ASME SA-572 (BPVC Section II-A), read but not linked ; A572-21 copy (distributor-posted, Tables 1–2), saved in the session folder as `dl/a572-21.pdf`
- [S4] ASTM A370-19e1 copy (Tables 2–3, §14) — unofficial copy of ASTM A370, read but not linked
- [S5] SA-517 copy — unofficial copy of ASME SA-517 (BPVC Section II-A), read but not linked
- [S6] AWS D1.1:2020 copy (Tables 5.3, 6.8, 6.9) — unofficial copy of AWS D1.1/D1.1M:2020, read but not linked ; unofficial copy of AWS D1.1/D1.1M:2020, read but not linked
- [S7] WPSAmerica D1.1 2020/2025 guide — http://www.wpsamerica.com/members/guides/AWS%20D1.1%20Guides.pdf
- [S8] AWS D1.1:2006 §8.5.5 (heat straightening) — https://app.aws.org/mwf/attachments/51/101551/img-609090239.pdf
- [S9] SAE HS-1086/ASTM DS56L (2017) UNS handbook excerpt — unofficial copy of SAE HS-1086 / ASTM DS56L, read but not linked
- [S10] steelstandart UNS lookup — https://steelstandart.com/number/
- [S11] Sangoi, EN 10025-2:2019 table — https://www.sangoi.com/en/prodotti/hot-rolled-structural-steels-part-2non-alloy-structural-steels/
- [S12] spawacz.waw.pl, S235–S355 properties — https://spawacz.waw.pl/en/reference-tables/s235-s355-steel-properties/
- [S13] Siderticino, S355J2 data sheet (rev 10/2026; EN 1993 constants) — https://siderticino.it/files/de/werkstoffdatenblatt-s355j2.pdf
- [S14] TP Bolzano, S355J2 (former St 52-3 N) — https://tpbolzano.cz/wp-content/uploads/2022/02/S355J2.pdf
- [S16] Altitube, CSA 350WT categories — https://www.altitube.com/en/products/csa/
- [S17] Leeco, CSA 100QT — https://www.leecosteel.com/quenched-tempered/csa-g4021-100qt-steel-plate
- [S18] JIS G 3128:2021 text — unofficial copy of JIS G 3128:2021, read but not linked
- [S19] MetalMate, Q355D — https://metalmate.ai/grades/q355d/
- [S20] GB/T 700-2006 English copy; MetalMate Q235B; mechtool table — unofficial copy of GB/T 700-2006, read but not linked ; https://metalmate.ai/grades/q235b/ ; https://www.mechtool.cn/metalmaterial/metalmaterial_structuralsteel.html
- [S21] GB/T 16270-2009 (ChineseStandard.net sample); Gnee Q690D — https://www.chinesestandard.net/PDF-EN/GBT16270-2009EN-P11P-H9212H-287821.pdf ; https://www.gneesteels.com/info/q690dhighstrengthsteelplat-46161593.html
- [S22] Consteel, AS 3678 / JIS table — https://consteel.com.sg/wp-content/uploads/2022/05/Consteel_Catalogue_PLATES_Plates.pdf
- [S23] Hardox sheet data sheets 2016 (heat-treatment statements), as compiled — https://www.italautocar.com/images/informazioni_tecniche/pdf/en/materials/high_strength_steel/hardox_en.pdf
- [S24] Yurioka, ISIJ International 41 (2001) 566 — https://doi.org/10.2355/isijinternational.41.566
- [S25] Engineering Bible, CE/Pcm/CET and EN 1011-2 validity — https://engineeringbible.com/mechanical/carbon-equivalent/
- [S26] Maalekian, effects of alloying elements on steels (TU Graz) — https://tugraz.elsevierpure.com/ws/portalfiles/portal/70192576/The_Effects_of_Alloying_Elements_on_Steels.pdf
- [S27] NRC calculation reproducing ASME II-D TM-1 (1995) — https://www.nrc.gov/docs/ML1718/ML17187A516.pdf ; Torus MEC-CAL-005 (TM-1 29.5) — https://usetorus.com/package/docs/MEC-CAL-005.pdf
- [S28] Bentley AutoPIPE ASME 2023 library (PRD Poisson 0.30) — https://docs.bentley.com/LiveContent/web/AutoPIPE-v2026/Help/en/Topics/Libraries/ASME2023.LIB_Standard_Materials.html
- [S29] Instron, upper yield calculations — https://www.instron.com/en/resources/blog/2013/september/upper-yield-calculations/
- [S30] Huaxia Steel, A370 vs ISO 6892-1 — https://www.huaxia-steel.com/news/astm-a370-vs-iso-6892-1-tensile-testing-carbon-steel.html
- [S32] GetGCode material equivalents (DIN names) — https://getgcode.com/en/tools/material-equivalents
- [S33] engineeringwiki materials table (S235 melting range) — https://engineeringwiki.org/materials/properties
- [S34] FabDigit, Hardox 450 properties — https://www.fabdigit.com/materials/steel-hardox-450/
- [S36] Accuris, JIS G 3128 (2025-12-22) — https://store.accuristech.com/standards/jsa-jis-g-3128?product_id=3065188
- [S37] SSAB ASTM A830 (as a producer page, cited for A830 scope) — https://www.ssab.com/en-us/brands-and-products/commercial-steel/chemistry/astm-a830
- [S38] Gnee, Q690D (Rp0.2 for Q&T) — https://www.gneesteels.com/info/q690dhighstrengthsteelplat-46161593.html
- [S39] CANDU/CANTEACH, weldability of structural steels (HAZ hardness thresholds) — https://canteach.candu.org/Content%20Library/20053430.pdf

**Earlier reports in this series** (in `/home/user/claude-code-skills/research/runs/`):
`2026-12-04-R34-standards-naming-buying.md`, `2026-12-04-R33-international-crossref.md`,
`2026-12-04-R34-ar-plate-data.jsonl`.
