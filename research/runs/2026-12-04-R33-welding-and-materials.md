# Verification: R33 welding and materials (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on weld symbols and codes, structural steel, material designations, thermal cutting, screening media. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| The 2025 RCSC specification withdraws the calibrated-wrench method | verified | [RCSC 2025 specification](https://boltcouncil.org/files/2025RCSCSpecification.pdf), dated 2025-06-05 |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Welding, structural, materials, cutting and product standards: US, ISO, EN/DIN, JIS

Research for the drawing standards review. Read-only; nothing in any repository was changed.
Researched and written 2026-12-04. Every source below was read on 2026-12-04 unless it says otherwise.

**How to read the citations.** *Primary* means the publisher's own catalog, abstract, free preview or free
download (iso.org, aws.org, astm.org, aisc.org, jsa.or.jp, din.de/dinmedia.de, the ANSI webstore's
publisher previews). *Secondary* means a trade body, a supplier, a training site or a search-engine summary; those
are marked **[secondary]** and should be checked against the standard before a drawing relies on them. Where a
figure comes from memory and no source was found, it says **[not verified]**. Where nothing was found, it says
**not found**. Standards are paywalled; tolerance values are quoted only where a free page shows them.

General drawing practice, dimensioning and GD&T (ASME Y14.5, ISO GPS) are another researcher's. This file
covers welding, structural steel, materials, thermal cutting and screening products.

---

## One-page summary

1. **Weld symbols: use AWS A2.4:2020.** It is the US standard (ASME publishes no weld-symbol standard of its
   own that this search found; ASME's welding document is BPVC Section IX, which qualifies procedures and welders
   for pressure equipment, not drawing symbols). ISO 2553:2019 holds two systems: **A** (solid line plus a
   dashed "identification line"; Europe, and Germany as DIN EN ISO 2553:2022-07) and **B** (one line, like AWS;
   Pacific Rim, and Japan's JIS Z 3021:2016). AWS A2.4:2020 itself carries an informative annex comparing ISO 2553
   and AWS symbols, including the fillet "a" and "z" modifiers. ISO 2553 is being revised (ISO/DIS 2553, edition
   6, ballot closed 2026-08-20).
2. **The three ways a foreign weld callout gets misread:** (a) on an ISO system A drawing the *dashed line*, not
   above/below, says "other side"; (b) an ISO fillet size prefixed **a** is the *throat*, so the leg is about
   1.41 times it, while **z** is the leg; AWS gives the leg with no prefix; (c) ISO intermittent welds give the
   gap between segments, AWS gives the center-to-center pitch.
3. **Weld quality: AWS D1.1/D1.1M:2025 (now with Amendment 1) for structural steel, D1.3/D1.3M:2025 for sheet,
   D1.6/D1.6M:2017 (Amendment 2021) for stainless.** The European system splits the same ground into ISO 5817:2023
   (quality levels B, C, D for the finished weld), ISO 3834-2/-3/-4:2021 (the shop's welding quality system), and
   EN 1090-2:2018+A1:2024 (execution classes EXC1 to EXC4 for structural components). JIS mirrors ISO (JIS Z 3400
   for ISO 3834; JIS Z 3420:2022 based on ISO 15607:2019).
4. **Weldment general tolerances: there is no US counterpart to ISO 13920:2023** (four tolerance classes for
   welded constructions). For building-type steel, AISC 303-22 Section 11 gives fabrication tolerances (for
   example 1/16 in. on members up to 30 ft). A small shop should put its own general tolerance in the title block.
5. **Structural steel: AISC 360-22 and AISC 303-22 (both free), RCSC 2025 for bolting.** Eurocode 3 is in
   transition to its second generation (EN 1993-1-1:2022, EN 1993-1-8:2024). Hole sizes and edge distances in
   this file are quoted from AISC 360-22.
6. **Materials: equivalents are approximate.** A36 ~ S275JR ~ SS400 and A572 Gr 50 ~ S355 are useful for
   reading, not for substitution: yield varies with thickness, toughness grades differ, and test methods differ.
   **AR400/AR500 are trade designations with no ASTM product specification**: specify the hardness range, the
   Brinell test and an approved product. Manganese castings: ASTM A128/A128M-19(2025), ISO 13521:2023, EN 10349.
7. **Gauge is not a thickness.** Call out decimal inches; give the gauge in parentheses only as a reference.
8. **Plasma cutting: ISO 9013:2017 (+Amd 1:2024) is the only standard that classifies thermal cut quality and
   tolerances.** The US adopted it once (AWS C4.6M:2006 (R2012), identical to the *2002* edition); there is no
   separate AWS plasma tolerance standard. Hypertherm rates X-Definition plasma at ISO 9013 range 2 to 3 and
   general tolerances of about +/-0.015 to 0.020 in.
9. **Screen media:** woven wire: ASTM E2016-22 (US, by mesh count or opening), ISO 9044:2016 (woven cloth),
   ISO 14315:1997 (pre-crimped and welded screens: the free preview shows its aperture tolerance table),
   ISO 4783-1/-2/-3 (preferred aperture/wire combinations), ISO 2194:1991 (nominal opening sizes). Perforated plate:
   ISO 7806:1983 (how to designate a perforation), ISO 10630:1994 (plate screens, low-carbon steel, up to
   12.5 mm), DIN 24041:2022-06, and the Industrial Perforators Association handbook (US trade practice; its
   tolerances are for punched perforation). Test sieves (ASTM E11-24, ISO 3310-1:2016, JIS Z 8801-1:2019) are
   lab instruments, not production screens. **No ISO, ASTM, CEMA or VSMA standard for polyurethane or rubber
   screen panels was found.** Urethane and rubber hardness: ASTM D2240-15(2021), ISO 48-4:2018.

### Comparison table

| Topic | US (our default) | ISO | Europe / Germany (EN, DIN) | Japan (JIS) |
|---|---|---|---|---|
| Weld symbols | AWS A2.4:2020 | ISO 2553:2019 (corr. 2021-09); DIS ed. 6 under ballot | DIN EN ISO 2553:2022-07 (system A in practice) | JIS Z 3021:2016 (system B; based on ISO 2553:2013 MOD) |
| Process designation | Letters in the tail (GMAW, FCAW...) | ISO 4063:2023 numbers (135, 136...) | EN ISO 4063:2023 | JIS uses ISO-style numbers [not verified] |
| Structural welding code | AWS D1.1/D1.1M:2025-AMD1 | none; ISO 5817 + ISO 3834 + ISO 15614 | EN 1090-2:2018+A1:2024 | JIS Z 3400:2013 (ISO 3834), JIS Z 3420:2022 (ISO 15607) |
| Sheet / stainless welding | AWS D1.3/D1.3M:2025; D1.6/D1.6M:2017 + AMD 2021 | same ISO set | same EN set | not found |
| Procedure and welder qualification | AWS B2.1/B2.1M:2026; D1.x own clauses; ASME BPVC IX 2025 (pressure work) | ISO 15614 series, ISO 9606-1 [editions not checked] | EN ISO 15614, EN ISO 9606-1 | JIS Z 3420 family |
| Weld imperfection acceptance | D1.1 inspection clause (statically / cyclically loaded) | ISO 5817:2023 levels B, C, D | EN ISO 5817; EN 1090-2 maps EXC to level | not found |
| General tolerances, weldments | none (AISC 303-22 Sec. 11 for building steel) | ISO 13920:2023, four classes | EN ISO 13920:2023 | not found |
| Structural design | AISC 360-22 (next edition expected 2027) | none | EN 1993 (2nd gen.: EN 1993-1-1:2022, -1-8:2024) | not covered (AIJ building standards) |
| Bolting | RCSC 2025; ASTM F3125/F3125M-26 | ISO 898-1:2013 property classes | EN 14399 [not checked] | JIS B 1186 [not checked] |
| Shapes | ASTM A6/A6M-26a; AISC Manual designations (W, C, L, HSS) | none | EN 10365:2017 (IPE, HEA/HEB, UPN) | JIS G 3192 [not checked] |
| Structural plate and shapes | ASTM A36/A36M-19, A572/A572M-25 | ISO 630-2:2021 | EN 10025-2:2019 (S235, S275, S355) | JIS G 3101:2024 (SS400...) |
| HSS / tube | ASTM A500/A500M-23 | none checked | EN 10219-1:2006 | JIS G 3466:2021 (STKR400, STKR490) |
| Sheet | ASTM A1011/A1011M-25 (HR), A1008/A1008M-26 (CR) | none checked | EN 10111, EN 10130 [not checked] | JIS G 3131, G 3141 [not checked] |
| Plate dimensional tolerances | ASTM A6 | none checked | EN 10029:2010 | JIS G 3193 [not checked] |
| Abrasion-resistant plate | none (trade names; hardness by ASTM E10) | none | none (trade names) | none found |
| Manganese steel castings | ASTM A128/A128M-19(2025) | ISO 13521:2023 | EN 10349:2009 | not found |
| White-iron wear castings | ASTM A532/A532M-10(2023) | not checked | not checked | not checked |
| Stainless plate/sheet | ASTM A240/A240M-26 | not checked | EN 10088-2 [not checked] | JIS G 4304/4305 [not checked] |
| Thermal cut quality | AWS C4.6M:2006(R2012) = ISO 9013:2002 IDT; AWS C4.1 (oxyfuel surfaces) | ISO 9013:2017 + Amd 1:2024 | DIN EN ISO 9013:2025-04 | JIS B 0417:1979 (gas-cut plate, 6 to 100 mm) |
| Woven wire cloth | ASTM E2016-22 | ISO 9044:2016; ISO 4783-1/-2; ISO 2194 | DIN ISO 9044 | JIS G 3555:2004 (+Amd 1:2011) |
| Pre-crimped / welded wire screens | none found (E2016 excludes welded cloth) | ISO 14315:1997; ISO 4783-3 | same | not found |
| Perforated plate | IPA handbook (trade practice) | ISO 7806:1983; ISO 10630:1994; ISO 2194 | DIN 24041:2022-06 | not found |
| Test sieves | ASTM E11-24 | ISO 3310-1:2016 (wire), -2 (plate) | same | JIS Z 8801-1:2019 (ISO 3310-1 MOD) |
| Elastomer hardness | ASTM D2240-15(2021) | ISO 48-4:2018 (replaced ISO 7619-1) | same | JIS K 6253-3 [not checked] |

---

## 1. Welding symbols and weld callouts

### 1.1 The standards

| Standard | Edition | What it covers | Source |
|---|---|---|---|
| AWS A2.4 | 2020, 8th edition, supersedes 2012; ANSI-approved 2020-01-09 | "a system for indicating welding, brazing, and nondestructive examination requirements", with conventions for "the location and extent of their application"; "Requirements not detailed on the symbol ... shall be provided or referenced elsewhere on the drawing." Clause 1.2: "This standard does not require units of measure." Annex F (informative): "ISO 2553 Welding Symbols", with Figure F1 "Comparison of ISO and AWS Welding Symbols" and F2 "Comparison of the Fillet Weld with the Modifier 'a' or 'z'". | AWS free preview, https://pubs.aws.org/Download_PDFS/2__A2_4_2020_PV.pdf; catalog https://pubs.aws.org/p/1999/aws-z491 |
| ISO 2553 | 2019, edition 5, corrected version 2021-09; stage 90.92 "to be revised" | "rules ... for symbolic representation of welded joints on technical drawings ... geometry, manufacture, quality and testing"; clauses marked "A" apply to the dual-reference-line system, "B" to the single-line system. Also "an alternative designation method ... specifying essential design information such as weld dimensions, quality level, etc. The joint preparation and welding process(es) are then determined by the production unit". | https://www.iso.org/standard/72740.html |
| ISO/DIS 2553 | edition 6, draft; DIS ballot closed 2026-08-20; "Will replace ISO 2553:2019"; new title "Symbols for welding — Welded joints" | same abstract as 2019 | https://www.iso.org/standard/90897.html |
| DIN EN ISO 2553 | 2022-07, current; adopts ISO 2553:2019 corrected 2021-09; replaces DIN EN ISO 2553:2019-12. A draft E DIN EN ISO 2553:2026-07 is announced. | German adoption | dinmedia.de listing via search, https://www.dinmedia.de/en/standard/din-en-iso-2553/352133940 [secondary: search summary of the DIN Media page] |
| JIS Z 3021 | 2016, current; erratum May 2021; "System B"; based on ISO 2553:2013 (MOD) | Japanese weld symbols | retailer listing https://shop.standards.ie/en-ie/standards/jis-z-3021-2016-623361_saig_jsa_jsa_1431847 [secondary]; JSA erratum https://webdesk.jsa.or.jp/pdf/errata/E202105/jis_z_03021_000_000_2016_cor_1_202105_e_ch.pdf |
| ISO 4063 | 2023, edition 5 | process reference numbers, "an aid in ... drawings, working papers and welding procedure specifications" | https://www.iso.org/standard/75108.html |

ISO's own summary of the two systems: system A "is based on ISO 2553:1992"; system B "is based upon standards
used by Pacific Rim countries" (ISO 2553:2019 preview, https://webstore.ansi.org/preview-pages/ISO/preview_ISO+2553-2019.pdf).
ISO's 2020 news item calls the two "systems from Europe and from Pacific Rim countries"
(https://www.iso.org/news/ref2471.html).

**ASME's role.** No ASME weld-symbol standard was found; the US drawing standard for weld symbols is AWS A2.4.
ASME's welding document is BPVC Section IX (2025 edition, published July 2025), "rules relating to the
qualification of welding, brazing, and fusing procedures as required by other BPVC Sections", plus welder and
operator qualification (https://www.asme.org/codes-standards/find-codes-standards/bpvc-ix-bpvc-section-ix-welding-brazing-fusing-qualifications;
2025 changes "mandatory for new qualifications on January 1, 2026" per a Welding Journal summary
[secondary], https://www.aws.org/magazines-and-media/welding-journal/wj-july-25-feature-05-sperko/). It matters
only if a customer asks for ASME pressure work.

### 1.2 Where they differ on a drawing

| Element | AWS A2.4 | ISO 2553 system A | ISO 2553 system B / JIS Z 3021 |
|---|---|---|---|
| Arrow side / other side | Symbol **below** the reference line = arrow side; **above** = other side | Symbol on the **solid** line = arrow side; on the **dashed identification line** = other side. The dashed line may be above or below; the dash is what matters. Omitted for symmetrical welds. | Single line, below = arrow side, above = other side (as AWS) |
| Fillet size | Leg length, no prefix, left of symbol | **z** = leg, **a** = design throat (a ~ 0.707 z for equal legs); "s" for deep-penetration effective throat | as ISO |
| Unequal-leg fillet | smaller leg first | not addressed; use a note | not checked |
| Intermittent welds | length - pitch (center to center) | n x l (e): number, length, **gap** between segments | not checked |
| Process | letters (SMAW, GMAW, FCAW, GTAW, PAW) in tail | ISO 4063 numbers (e.g. 135, 136, 141, 15) in tail | numbers [not verified for JIS] |
| Quality, WPS, NDE | tail, notes; NDE symbols in A2.4 | tail may carry ISO 5817 quality level, WPS, ISO 4063 process | not checked |
| Field weld, all-around | flag, circle at the arrow/reference junction | same symbols | same |
| Contour/finish | contour symbols; 2020 edition: a contour symbol without a finish method now "allows the contour ... to be achieved by any method" | supplementary symbols | not checked |

Sources: arrow/other side and a/z: AWS A2.4:2020 Annex F titles (primary, above); E. N. Gregory and A. A.
Armstrong, *Welding Symbols on Drawings* ("In the AWS system the weld symbol for a weld on the arrow side is
placed below the line"; "the AWS standard places the smaller dimension of an unequal leg length fillet weld first
whereas the ISO standard does not refer to unequal leg length fillet welds at all"; ISO numbers vs AWS letters,
"plasma arc welding is represented by the number 15 and the letters PAW")
https://dl.ojocv.gov.et/admin_/book/Welding%20Symbols%20on%20Drawings%20by%20E.%20N.%20Gregory%20and%20A.%20A.%20Armstrong.pdf
[secondary, book based on older editions]; Australian Welding Institute, "Welding symbols explained"
("Reading a8 as z8 puts a weld on the job at half the required throat") https://welding.org.au/standards/as-1101-3/
[secondary]; HSM University WLD-220 lesson 5 (intermittent welds written "as the number of segments, their length
and the gap between them, rather than length and center-to-center pitch")
https://hsmuniversity.org/ca/course/wld-220-drawings-and-weld-symbols/lesson-5-the-welding-symbol-reference-line-arrow-and-tail
[secondary; confirm against ISO 2553's intermittent-weld clause]. Contour change: AWS A2.4:2020 preview (primary).

**Conversion rule for a customer's ISO fillet:** a4 means a 4 mm throat, which is a leg of about 5.7 mm
(0.22 in.), so call it 1/4 in. leg, not 5/32 in.; z6 means a 6 mm leg (0.236 in.), so 1/4 in. Always round the
leg *up* to the next fraction, and ask when the drawing does not say A or B.

### 1.3 Showing welds in SOLIDWORKS and AutoCAD LT

- **SOLIDWORKS:** the Weld Symbol tool "supports ANSI, ISO, GOST, and JIS weld symbol libraries". A weld symbol is
  "created automatically" when you create a weld bead component in an assembly or add a fillet bead to a weldment
  structure; model weld symbols come into the drawing by inserting model items; drawing-only symbols can be added
  to a weld table with "Include drawing annotations"
  (https://my.solidworks.com/reader/onlinehelp/2021%252Fenglish%252Fsolidworks%252Fsldworks%252Fc_weld_symbols.htm/weld-symbols;
  https://my.solidworks.com/reader/onlinehelp/2021%252Fenglish%252Fsolidworks%252Fsldworks%252Ft_adding_weld_symbols_to_a_weld_table.htm/adding-drawing-symbols-to-weld-tables).
  These are 2021 help pages; the 2026 help pages exist (https://help.solidworks.com/2026/English/SolidWorks/sldworks/c_weld_symbols.htm)
  but load by script and could not be read. Which edition of AWS A2.4 the SOLIDWORKS 2026 ANSI library follows:
  **not found**. Practice: set the drawing's drafting standard to ANSI so the symbol library is AWS-style; use
  weld beads in weldment parts so the weld table and symbols stay linked to the model.
- **AutoCAD LT 2027:** Autodesk's support article lists the options as the sample `Welding.dwg` in DesignCenter,
  symbols made in AutoCAD Mechanical, or building "your own library of symbols" in AutoCAD or AutoCAD LT
  (https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/where-to-find-welding-symbols-for-autocad.html,
  dated 2023-10-08). LT has no parametric weld symbol command. The AutoCAD Mechanical toolset's `AMWELDSYM`
  supports "ANSI/AWS A2.4(2012)", ISO 2553:2019, DIN EN ISO 2553:2014 and others, and JIS Z 3021:2016 since its
  2022 release (https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Mechanical/files/GUID-F932CFCF-BFAC-4C13-B399-2B22E1A8718C.htm;
  https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Mechanical-WhatsNew/files/GUID-B1D557D0-68C0-40DA-9933-4E99B896D785.htm).
  Note it lists A2.4:2012, not 2020. Practice for LT: one block library of AWS A2.4:2020 symbols with attributes
  for size, length and pitch, kept with the company template.

---

## 2. Welding quality and procedure

### 2.1 The standards

| Standard | Edition | What it covers | Source |
|---|---|---|---|
| AWS D1.1/D1.1M | 2025, now published as "D1.1/D1.1M:2025-AMD1"; revises 2020 | "requirements for welding structural steel ... defines how welders and welding procedures are qualified, typical welding processes, and how welds are inspected and accepted" | https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/ |
| AWS D1.3/D1.3M | 2025, 7th edition (2018 now historical) | "welding sheet steel having a minimum specified yield point no greater than 80 ksi [550 MPa] ... low-carbon hot rolled and cold rolled sheet and strip steel with or without zinc coating"; clauses for design, prequalification, qualification, fabrication, inspection | https://pubs.aws.org/p/2316/d13d13m2025-structural-welding-code-sheet-steel |
| AWS D1.6/D1.6M | 2017 with Amendment 2021 (newest found; no 2024/2025 edition found) | stainless steel components "other than pressure vessels or pressure piping" | ANSI listing https://webstore.ansi.org/standards/aws/AWSD16M2017; ANSI blog https://blog.ansi.org/ansi/aws-d1-6-2017-stainless-steel-code-changes/ [secondary] |
| AWS B2.1/B2.1M | 2026, 8th edition; ANSI-approved 2025-12-15; revises 2021 | general welding procedure and performance qualification | https://blog.ansi.org/ansi/aws-b2-1-b2-1m-2026-welding-qualification/ [secondary]; preview https://pubs.aws.org/Download_PDFS/B2.1-B2.1M-2026-Final%20Print_PV.pdf |
| ISO 5817 | 2023, edition 4 | "quality levels of imperfections in fusion-welded joints ... steel, nickel, titanium"; thickness >= 0.5 mm; fully penetrated butt welds and all fillet welds; levels B, C, D, "B corresponds to the highest requirement"; fatigue guidance in Annex B; "The quality levels refer to production and good workmanship"; metallurgy not covered | https://www.iso.org/standard/80209.html |
| ISO 3834-2 | 2021, edition 3, confirmed 2026 | "comprehensive quality requirements for fusion welding ... both in workshops and at field installation sites"; part 3 standard, part 4 elementary, part 1 selection | https://www.iso.org/standard/81651.html |
| EN 1090-2 | 2018+A1:2024 | execution of steel structures; four execution classes EXC1 to EXC4 | BSI listing via search https://knowledge.bsigroup.com/products/execution-of-steel-structures-and-aluminium-structures-technical-requirements-for-steel-structures-2 [secondary summary] |
| ISO 13920 | 2023, edition 2 | general tolerances for welded constructions, "four tolerance classes, based on customary workshop accuracy"; independency principle of ISO 8015; drawings without individual tolerances "and without an adequate reference to general tolerances ... shall be deemed incomplete" | https://www.iso.org/standard/86032.html |
| JIS Z 3400 | 2013 | three levels of fusion-welding quality requirements, comparison to ISO in Annex JA | retailer listing https://shop.standards.ie/en-ie/standards/jis-z-3400-2013-633526_saig_jsa_jsa_1452928 [secondary] |
| JIS Z 3420 | 2022 (revised 2022-03-22) | "Specification and qualification of welding procedures for metallic materials — General rules", "prepared based on ISO 15607 : 2019" | JSA free preview https://webdesk.jsa.or.jp/preview/pre_jis_z_03420_000_000_2022_e_ed10_ch.pdf |

### 2.2 How EN 1090-2 ties the European pieces together [secondary]

| Execution class | ISO 3834 part | ISO 5817 level | Thermal cutting (older edition) |
|---|---|---|---|
| EXC1 | Part 4, elementary | D | "Free from significant irregularities" |
| EXC2 | Part 3, standard | C generally; D for undercut, overlap, stray arc, end crater pipe | ISO 9013 u range 4, Rz5 range 4 |
| EXC3 | Part 2, comprehensive | B | ISO 9013 u range 3, Rz5 range 3 |
| EXC4 | Part 2, comprehensive | B+ | (as EXC3) |

Sources: TWI Job Knowledge ("EXC1 ... ISO 3834 Part 4 ... EXC2 with ISO 3834 Part 3 ... EXC classes 3 and 4 with
ISO 3834 Part 2") https://www.twi-global.com/technical-knowledge/job-knowledge/structural-steel-ce-marking-and-iso-3834-120
[secondary]; EN 1090 white paper, April 2014, written against EN 1090-2:2008/2011 (quality levels and thermal
cutting rows) https://www.soudeurs.com/telechargements/478-EN_1090_White_paper17_119019.pdf [secondary, old
edition]. One summary says EXC2 applies when no class is named (https://ertas.engineering/en/resources/welded-assemblies-iso-5817-iso-3834-en-1090
[secondary]). Check every row against EN 1090-2:2018+A1:2024 before quoting it to a customer.

### 2.3 Where US and ISO practice differ

- **US codes bundle; ISO splits.** D1.1 holds design, prequalified joints, qualification, fabrication and
  inspection acceptance in one book. Europe uses one standard per job: ISO 5817 judges the weld, ISO 3834 judges
  the shop, ISO 15614/9606 qualify procedures and welders, EN 1090 decides which applies. A European drawing
  therefore names a **quality level** (for example "EN ISO 5817-C"), where a US drawing names a **code**
  ("AWS D1.1").
- **There is no exact equivalence** between D1.1 visual acceptance and an ISO 5817 level; none was found in any
  source. Treat "ISO 5817 C" as the ordinary industrial level and "B" as a cost increase that needs a reason.
- **General tolerances for weldments:** ISO 13920 exists; no US standard was found. The class letters commonly
  quoted (A to D for lengths and angles, E to H for straightness, flatness and parallelism) are **[not verified]**;
  the free ISO page does not show them.

### 2.4 What a small fabricator should put on drawings and in procedures

On the drawing (title block or general notes):
1. "Welding symbols per AWS A2.4:2020."
2. The governing code: "Weld per AWS D1.1/D1.1M:2025" for structural steel; "AWS D1.3/D1.3M:2025" for sheet;
   "AWS D1.6/D1.6M:2017" for stainless. Check D1.3's own clause 1 for the thickness limit before choosing it
   (the AWS page gives only the 80 ksi yield limit).
3. "Unless noted, fillet welds 3/16 in. continuous" (or the company's own default) and "Weld sizes are leg length."
4. Weld inspection: "Visual inspection per the code; NDE only where shown by NDE symbol."
5. A weldment general tolerance in the title block (proposal in section 7).

In procedures (outside the drawing): WPSs, qualified by D1.1 prequalification or by test (D1.1 or B2.1); welder
qualification records; a written visual inspection checklist. ISO 3834 certification is worth it only if
European customers ask for it.

---

## 3. Structural steel

### 3.1 The standards

| Standard | Edition | Notes | Source |
|---|---|---|---|
| ANSI/AISC 360 | 360-22, dated 2022-08-01, supersedes 360-16; free PDF at aisc.org/2022spec | next edition expected 2027 [secondary] | AISC press release https://www.aisc.org/pressreleases/press-releases/aisc-releases-new-version-of-specification-for-structural-steel-buildings-ansiaisc-360-222/; "next edition ... anticipated to be published as a 2027 edition" via search summary of structuremag.org [secondary] |
| ANSI/AISC 303 | 303-22, dated 2022-05-09; errata issued January 2025 and September 2026 | "Unless specific provisions to the contrary are contained in the contract documents, the existing trade practices ... are considered to be the standard custom and usage of the industry" | https://www.aisc.org/aisc/publications/current-standards/aisc-303/; errata https://www.aisc.org/aisc/publications/revisions-and-errata |
| RCSC Specification for Structural Joints Using High-Strength Bolts | **2025 edition** (supersedes 2020) | 2025 highlights include "Surface roughness limits for thermal-cut bolt holes moved from Commentary to the Specification" and "Calibrated wrench method withdrawn" | https://WWW.AISC.ORG/publications/steel-standards/rcsc/ |
| ASTM F3125/F3125M | F3125/F3125M-26, active, updated 2026-07-31 | consolidates A325, A325M, A490, A490M, F1852, F2280 | https://store.astm.org/f3125_f3125m-26.html (via search) |
| ASTM A6/A6M | A6/A6M-26a, active, updated 2026-04-27 | general requirements and mill tolerances for rolled shapes, plates, bars | https://store.astm.org/a0006_a0006m-26a.html |
| Eurocode 3 | EN 1993-1-1:2022 (published by CEN 2022-11-09); EN 1993-1-8:2024 (joints), supersedes 2005; first-generation Eurocodes to be withdrawn by BSI 2028-03-30 | 2nd generation | JRC workshop slides https://eurocodes.jrc.ec.europa.eu/sites/default/files/2025-08/20250603_2G_Eurocode3_JRC%2BWorkshop_final_website_0.pdf; search summary of BSI/DIN listings [secondary] |
| EN 10365 | 2017 (revision under way, FprEN 10365) | dimensions and masses of IPE, HE, UPN, UPE, PFC | DIN listing https://www.din.de/en/wdc-beuth:din21:256887762 |
| ISO 898-1 | 2013, confirmed 2025 | property classes of metric bolts (8.8, 10.9...) | https://www.iso.org/standard/60610.html (via search) |

### 3.2 Bolt holes, spacing and edge distance (AISC 360-22, quoted from the free standard)

Copy read: AISC 360-22 PDF as rehosted at
https://welovesteelconstruction.ssi-steel.com/wp-content/uploads/2024/08/Specification-AISC-360-22_Specification-for-Structural-Steel-Buildings.pdf
(the same document AISC gives away free at aisc.org/2022spec, which refused automated access).

| Bolt dia. (in.) | Standard hole | Oversize | Short slot | Long slot | Min. edge distance, standard hole |
|---|---|---|---|---|---|
| 1/2 | 9/16 | 5/8 | 9/16 x 11/16 | 9/16 x 1-1/4 | 3/4 |
| 5/8 | 11/16 | 13/16 | 11/16 x 7/8 | 11/16 x 1-9/16 | 7/8 |
| 3/4 | 13/16 | 15/16 | 13/16 x 1 | 13/16 x 1-7/8 | 1 |
| 7/8 | 15/16 | 1-1/16 | 15/16 x 1-1/8 | 15/16 x 2-3/16 | 1-1/8 |
| 1 | 1-1/8 | 1-1/4 | 1-1/8 x 1-5/16 | 1-1/8 x 2-1/2 | 1-1/4 |
| >= 1-1/8 | d + 1/8 | d + 5/16 | (d + 1/8) x (d + 3/8) | (d + 1/8) x 2.5d | 1-1/8: 1-1/2; 1-1/4: 1-5/8; over 1-1/4: 1-1/4 d |

(The PDF's text layer garbles stacked fractions; the values above were read from it and agree with the long-standing
AISC table. Check against the PDF before publishing a company table.)

- Spacing: "not be less than 2-2/3 times the nominal diameter"; "A distance ... of 3d is preferred."
- Edge distance note: "edge distances less than one bolt diameter are not permitted without approval from the
  engineer of record." Oversized and slotted holes add increment C2 (Table J3.5).
- RCSC allows a 1/32 in. tolerance on the maximum hole sizes (AISC Steel Solutions Center FAQ 5.1.1,
  https://www.aisc.org/aisc/solutions-center/engineering-faqs/5-connections/).
- Minimum fillet weld (Table J2.4), by thinner part: to 1/4 in. inclusive, 1/8; over 1/4 to 1/2, 3/16; over 1/2
  to 3/4, 1/4; over 3/4, 5/16. Maximum fillet along an edge: material thickness under 1/4 in.; thickness minus
  1/16 in. at 1/4 in. and over. Minimum length of a strength fillet: four times its size.
- Metric (Table J3.3M): M12 14 mm standard hole, M16 18, M20 22, M22 24, M24 27, M27 30, M30 33, >= M36 d + 3.

### 3.3 Fabrication tolerances (AISC 303-22 Section 11)

The 2022 Code moved all tolerances to a new Section 11. Quoted from the rehosted free PDF
(https://welovesteelconstruction.ssi-steel.com/wp-content/uploads/2024/08/Specification-AISC-303-22_Code-of-Standard-Practice-for-Steel-Buildings-and-Bridges.pdf):
"For members that have both ends finished ... for contact bearing, the variation in the overall length shall be
equal to or less than 1/32 in. (1 mm)"; other members up to 30 ft, 1/16 in. (2 mm); over 30 ft, 1/8 in. (3 mm).
Straightness: per the applicable ASTM standard unless the contract documents are tighter. These suit building
steel; they are a reasonable ceiling, not a floor, for screen-deck and machine frames.

### 3.4 Shapes and designations

| Shape | US (AISC Manual names; ASTM A6 dimensions) | Europe (EN 10365, EN 10056, EN 10210/10219) | Japan |
|---|---|---|---|
| Wide flange | W8x31 (nominal depth x lb/ft) | IPE 200, HEA 200, HEB 200 (depth mm) | H-200x200x8x12 (JIS G 3192 style) [not verified] |
| Channel | C6x10.5, MC6x18 | UPN 160, UPE 160, PFC | [ ]-150x75x6.5x10 [not verified] |
| Angle | L4x4x3/8 (legs x thickness, in.) | L100x100x10 (mm) | L-100x100x10 [not verified] |
| Tube | HSS4x4x1/4 (A500) | SHS/RHS 100x100x6.3 (EN 10219 cold formed, S355J2H) | STKR400 100x100x6 [not verified] |

US HSS wall thickness is nominal; the AISC design-thickness rule in 360-22 was not checked here. Note on EN
10219-1: newest edition confirmed is 2006 (Tata Steel cites "EN 10219-1&2:2006") [secondary,
https://tatasteeluk.com/sites/default/files/Hybox%20S355%20Datasheet_1.pdf].

---

## 4. Materials and their designations

### 4.1 Current editions (ASTM store unless noted)

| Spec | Edition found | Scope in brief | Source |
|---|---|---|---|
| ASTM A36/A36M | A36/A36M-19 (BSI lists it "Current", 2019-07-01) | carbon structural shapes, plates, bars | https://knowledge.bsigroup.com/products/standard-specification-for-carbon-structural-steel [secondary for currency] |
| ASTM A572/A572M | A572/A572M-25, active | "Grades 42 [290], 50 [345], 55 [380], 60 [415], and 65 [450]"; 42-55 for "riveted, bolted, or welded structures"; notch toughness negotiated | https://store.astm.org/a0572_a0572m-25.html |
| ASTM A500/A500M | A500/A500M-23, active | cold-formed welded and seamless round, square, rectangular tubing; welded tubing by ERW | https://store.astm.org/a0500_a0500m-23.html |
| ASTM A1011/A1011M | A1011/A1011M-25, active (2025-12-08) | hot-rolled sheet and strip: CS, DS, SS Grades 30 to 80, HSLAS, HSLAS-F, UHSS | https://store.astm.org/a1011_a1011m-25.html |
| ASTM A1008/A1008M | A1008/A1008M-26 is the newest edition on the store (status line not shown) | cold-rolled sheet: CS, DS, DDS, EDDS, SS grades, HSLAS, solution hardened, bake hardenable | https://store.astm.org/a1008_a1008m-26.html |
| ASTM A6/A6M | A6/A6M-26a, active | general requirements, tolerances | https://store.astm.org/a0006_a0006m-26a.html |
| ASTM A128/A128M | A128/A128M-19(2025) | "Hadfield austenitic manganese steel castings and alloy modifications ... suitably heat treated to achieve toughness and ductility ... Weld repairs shall be inspected to the same quality standards"; inch-pound and SI "regarded separately" | https://store.astm.org/a0128_a0128m-19r25.html |
| ASTM A532/A532M | A532/A532M-10(2023) | abrasion-resistant cast irons (white irons) | https://store.astm.org/a0532_a0532m-10r23.html (via search) |
| ASTM A240/A240M | A240/A240M-26 (ANSI "most recent"; DIN Media "current") | stainless plate, sheet, strip | https://webstore.ansi.org/standards/astm/astma240a240m26 [secondary for currency] |
| EN 10025-2 | 2019 | non-alloy structural steels S235, S275, S355... (JR, J0, J2, K2 toughness subgrades); excludes hollow sections | search summary of BSI/DIN listings, https://dinmedia.de/en/standard/din-en-10025-2/300863966 [secondary] |
| EN 10029 | 2010 | hot-rolled plate 3 to 400 mm, width >= 600 mm; thickness classes A, B, C, D chosen at order; flatness class N or S | https://knowledge.bsigroup.com/products/hot-rolled-steel-plates-3-mm-thick-or-above-tolerances-on-dimensions-and-shape [secondary summary] |
| JIS G 3101 | 2024 (revised 2024-02-20; replaces 2022) | "hot rolled steels used for general structures such as bridges, ships and rolling stock"; "prepared based on ISO 630-1 : 2021 ... and ISO 630-2 : 2021 ... with some modifications" | JSA free preview https://webdesk.jsa.or.jp/preview/pre_jis_g_03101_000_000_2024_e_ed10_ch.pdf |
| JIS G 3466 | 2021 | square and rectangular carbon steel tubes, STKR400, STKR490 | search summary of JSA preview [secondary] |
| ISO 13521 | 2023, edition 3 | "austenitic manganese cast steels for wear-resistant service ... maximum service life in applications where the surface of the casting is subject to impact" | https://www.iso.org/standard/84908.html |
| EN 10349 | 2009 (BS EN 10349:2009; DIN EN 10349:2010-02) | austenitic manganese steel castings | https://knowledge.bsigroup.com/products/steel-castings-austenitic-manganese-steel-castings [secondary] |

JIS G 3101 grades: Nippon Steel lists SS330, SS400, SS490, SS540 (https://www.nipponsteel.com/product/catalog_download/pdf/U001en.pdf
[secondary]); whether a newer edition added an SS275 grade: **not found** (the free preview stops before the grade
table).

### 4.2 Commonly cited equivalents, and why they are approximate

| US | EN 10025-2 | JIS | Min. yield, thin plate (for orientation) |
|---|---|---|---|
| A36 | S275JR (often cited); S235JR is lower | SS400 | A36 36 ksi (250 MPa) [not verified here]; S275 275 MPa [not verified]; SS400 245 N/mm2 up to 16 mm (2010 table) [secondary] |
| A572 Gr 50 | S355JR / S355J2 | SM490 (JIS G 3106) [not verified] | 50 ksi (345 MPa) per A572 grade name; S355 355 MPa [not verified] |
| A500 Gr C (tube) | S355J2H (EN 10219) | STKR490 [not verified] | |
| A1011 CS/SS | EN 10111 DD11 / S235 [not verified] | SPHC (JIS G 3131) [not verified] | |
| A1008 CS | EN 10130 DC01 [not verified] | SPCC (JIS G 3141) [not verified] | |
| A128 | EN 10349 grades | not found | |

Why "equivalent" is approximate (from the scopes read above):
- **Yield depends on thickness** in EN and JIS (the SS400 figure applies only up to 16 mm); ASTM grades state one
  minimum over a thickness range.
- **Toughness is part of the EN grade name** (JR, J0, J2 = Charpy at +20, 0, -20 C [not verified]); A36 and A572
  have no Charpy requirement unless ordered (A572 scope: "notch toughness requirements are to be negotiated").
- **Units and rounding:** ASTM A128 says inch-pound and SI values "are not exact equivalents; therefore, each system
  must be used independently". A572 Grade 50 is 345 MPa, S355 is 355 MPa.
- **Chemistry and process limits differ** (A572 requires Nb, V, Ti or N; A500 requires ERW for welded tube).
- **Tolerances come from different documents** (ASTM A6 vs EN 10029 thickness classes A to D).
- Rule: accept a substitute only with a mill certificate showing the drawing's required yield, tensile, toughness
  and chemistry. Steel Market / supplier cross-reference tables are not approval.

### 4.3 Abrasion-resistant plate

"AR400/AR500" are **trade designations, not standards**: one supplier says wear plate "is not produced to any
particular ASTM spec, but instead produced to minimum Brinell hardness requirements" and AR grades have no defined
chemistry, "the grade is determined based on hardness" (search summary of Leeco Steel and Kloeckner pages
[secondary], https://www.leecosteel.com/understanding-abrasion-resistant-steel-plate.html,
https://www.kloecknermetals.com/products/steel-plate/grades/ar400-ar400f/). Published ranges disagree: AR400
360-440 HBW (Wikipedia) or 360-444 (Steel Warehouse); AR500 460-544 (Wikipedia) or 477-534 (Kloeckner)
[all secondary]. Brinell testing is cited to ASTM E10 or A370 [secondary].

**Callout to use:** "Abrasion-resistant steel plate, 0.375 in., 360-440 HBW surface hardness per ASTM E10,
mill certificate required; Hardox 400 or approved equal" (brand only as an example; choose the company's own
approved list). For martensitic wear castings name the actual spec and grade (A532 class/type for white irons, or
the foundry's specification) and the hardness.

### 4.4 Gauge vs thickness

Manufacturers' Standard Gauge (MSG) is the table used for uncoated steel sheet and is derived from an assumed mass
of 41.82 lb per ft2 per inch; gauge numbers are non-linear and differ between metals and between tables (for
example 16 ga was 0.0625 in. in the 1893 US Standard Gauge but is 0.0598 in. in MSG) (Wikipedia "Sheet metal"
[secondary], https://www.wikipedia.org/wiki/Sheetmetal; NBS Letter Circular 24 on the 1893 gauge,
https://nvlpubs.nist.gov/nistpubs/Legacy/LC/nbslettercircular24.pdf). 10 ga MSG = 0.1345 in. **[not verified;
from memory]**. ASTM sheet specs order by decimal thickness. Metric practice is nominal mm with tolerances from
EN 10029 (plate) or the sheet tolerance standards; there is no gauge.

**Callout to use:** "0.1345 in. (10 ga)" with the decimal governing, or simply the decimal.

---

## 5. Thermal cutting

| Standard | Edition | What it says | Source |
|---|---|---|---|
| ISO 9013 | 2017, edition 3, confirmed 2022; Amendment 1:2024 | "geometrical product specifications and quality tolerances for the classification of thermal cuts ... oxyfuel flame cutting, plasma cutting and laser cutting ... plasma cuts from 0,5 mm to 150 mm"; applies only "if reference to this document is made in drawings"; "Flatness defects are not addressed" | https://www.iso.org/standard/60321.html |
| DIN EN ISO 9013 | 2025-04 (ISO 9013:2017 + Amd 1:2024) | German adoption; the amendment reportedly replaces roughness references (ISO 1302, ISO 4288 to ISO 21920) without changing tolerance values | MetronQ article https://metronq.com/en/blog/laser-cutting-tolerances-iso-9013 [secondary] |
| AWS C4.6M | 2006 (R2012) | "the U.S. national adoption of ISO 9013:2002" with national annexes on oxygen-cut surfaces | https://pubs.aws.org/p/1158/c46m2006r2012iso-90132002-idt-thermal-cutting-classification-of-thermal-cuts-geometric-product-specification-and-quality-tolerances |
| AWS C4.1 | 1977 (R2010) | criteria for describing oxygen-cut surfaces, with a plastic replica gauge | AWS C4 committee page https://www.aws.org/about/get-involved/committees/c4-committee-on-oxyfuel-gas-welding-and-cutting/ |
| JIS B 0417 | 1979 | general tolerances for gas-cut steel plate, 6 to 100 mm | retailer listing https://shop.standards.ie/en-ie/standards/jis-b-0417-1979-631992_saig_jsa_jsa_1449670 [secondary] |
| RCSC 2025 | 2025 | thermal-cut bolt-hole surface roughness limits now in the Specification | AISC RCSC page (above) |

No AWS or ANSI plasma-specific tolerance standard was found.

**ISO 9013 quality ranges [secondary: formulas from summaries, not the standard text].** a = cut thickness, mm.

| Range | Perpendicularity u (mm) | Rz5 (micrometres) |
|---|---|---|
| 1 | 0.05 + 0.003a | 10 + 0.6a |
| 2 | 0.15 + 0.007a | 40 + 0.8a |
| 3 | 0.4 + 0.01a | 70 + 1.2a |
| 4 | 0.8 + 0.02a | 110 + 1.8a |
| 5 | 1.2 + 0.035a | not defined |

Designation: three digits, u range, Rz5 range, tolerance class: "ISO 9013-231" means u range 2, Rz5 range 3,
tolerance class 1 (MetronQ and LaserSpecHub, https://www.laserspechub.com/guides/iso-9013-practical-guide
[secondary]). The dimensional tolerance tables for classes 1 and 2: **not found** in a free source.

**What Hypertherm says plasma achieves** (vendor claims): X-Definition plasma
"delivers ISO Range 2 cuts on material less than 10 mm (3/8") thick and Range 3 cut quality on thicker
material" (https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-vs-laser/); conventional
plasma is "primarily an ISO range 4 and 5 cutting technology and high definition is primarily a range 3 and 4"
(https://www.hypertherm.com/resources/more-resources/articles/x-definition-process-technologies-cause-step-change-improvements-in-mild-steel-performance/);
"Tolerances in the +/- 0.38 mm to 0.5 mm (+/- 0.015" to 0.020") range with average edge angularity of 2 to 3
degrees on steel less than 10 mm", 1 degree on 12 to 38 mm, assuming "a good quality cutting table"
(https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/); laser is the better
choice for "small holes (with a less than 1:1 thickness to diameter ratio)"
(https://www.hypertherm.com/resources/more-resources/articles/plasma-viable-alternative-to-laser/).

**What to put on plasma-cut parts and perforated plate:** see section 7. The numbers proposed there are a starting
point to confirm by measuring one's own table; the vendor's figures assume ideal motion and fresh
consumables.

---

## 6. Screening products

### 6.1 Woven wire, piano wire and shaped wire screens

| Standard | Edition | Scope | Source |
|---|---|---|---|
| ASTM E2016 | E2016-22 | "industrial woven wire cloth (also known as, wire mesh), for general use including the separation of particles"; tolerances for wire, mesh (double-crimp square mesh) and width of opening (space cloth); "the only Standard that covers wire cloth as specified and manufactured according to mesh count"; excludes "spiral weave wire cloth, testing sieve cloth, or welded wire cloth"; inch-pound units are the standard | https://store.astm.org/e2016-22.html |
| ISO 9044 | 2016, edition 3, confirmed 2021, under review again | square-aperture industrial woven wire cloth of steel, stainless or non-ferrous; "does not apply to woven wire cloth coated after weaving nor ... pre-crimped and welded wire screens which are covered in ISO 4783-3 and ISO 14315" | https://www.iso.org/standard/62411.html |
| ISO 14315 | 1997, confirmed 2022 | "pre-crimped or pressure-welded wire screens in accordance with ISO 4783-3, made of high tensile steel, stainless steel or other metal wires"; tolerances, blemishes, flatness, hook-strip screen dimensions | https://www.iso.org/standard/23703.html; free preview https://preview.sist.si/sist-preview/23703/421f832ec3c44b4480426fab01b57fda/ISO-14315-1997.pdf |
| ISO 4783-1/-2/-3 | -1:1989, -2:1989, -3:1981, all current | preferred aperture and wire diameter combinations; -2 for woven cloth 16 mm to 0.02 mm, designated "a) width of aperture, b) diameter of wire, c) material of wire, d) type of weave"; -3 for pre-crimped or pressure-welded screens 125 to 1 mm | https://www.iso.org/standard/10763.html; search summary for -1 and -3 [secondary] |
| ISO 2194 | 1991, confirmed 2023 | designation and nominal sizes of openings for woven cloth, perforated plate and electroformed sheet; R 10 principal sizes 1 to 125 mm | https://www.iso.org/standard/6995.html |
| JIS G 3555 | 2004 (+Amd 1:2011) | woven wire cloth | retailer listing [secondary] https://shop.standards.ie/en-ie/standards/jis-g-3555-2004-635300_saig_jsa_jsa_2895140 |
| DIN ISO 9044 | German adoption; DIN listings found, edition date not confirmed | | https://din.de/en/wdc-beuth:din21:257322804 |

**ISO 14315 tolerances on aperture width** (free preview, primary): average +/-Ys and maximum +Xs, by nominal
aperture w: 63 < w <= 125 mm, 2.5 % / 5 %; 31.5 < w <= 63, 3 % / 7 %; 16 < w <= 31.5, 3.5 % / 8 %;
8 < w <= 16, 4 % / 10 %; 4 < w <= 8, 5 % / 13 %; 2 < w <= 4, 5 % / 16 %; 1 <= w <= 2, 5 % / 20 %. Wire
diameter after weaving "is untoleranced". Flatness: "the absolute flatness of the screen cannot be guaranteed".
Screening surfaces without hook strips: +/-(1.5 + d) mm up to 300 mm, +/-(2 + d) to 1000, +/-(3 + d) to
2000, +/-(6 + d) to 4000, d = wire diameter. Major blemishes per 10 m2: 2 (largest apertures) to 10 (smallest).

**Piano wire and shaped (profile/wedge) wire screens:** no ISO or ASTM product standard for the screen was found.
The wire itself is specified to its own material standard (music wire, for example ASTM A228 [not checked];
ISO 4782 covers "metal wire for wire screens and industrial wire cloth", cited by ISO 14315, edition not checked).

**Test sieves are not production screens:** ASTM E11-24 (125 mm to 20 micrometres; compliance, inspection and
calibration grades) (https://store.astm.org/e0011-24.html via search; BSI listing [secondary]); ISO 3310-1:2016
(https://www.iso.org/standard/62410.html); JIS Z 8801-1:2019, which "corresponds to ISO 3310-1:2016 (MOD)"
(search summary of the APPIE list [secondary]). Quote them only when a customer orders a sieve or a lab check.

### 6.2 Perforated plate

| Standard | Edition | Scope | Source |
|---|---|---|---|
| ISO 7806 | 1983, confirmed 2022 | designation by "1: shape of the holes, 2. aperture size, 3. mutual arrangement of holes, 4. pitch, 5. orientation ... relative to the edges"; "regardless of the plate material" | https://www.iso.org/standard/14703.html |
| ISO 10630 | 1994, confirmed 2022 | technical requirements and test methods for perforated plate for industrial screening, flat or coiled; low carbon steel (ISO 7805-1/-2); round holes from 1 mm and square from 4 mm up to 125 mm (ISO 2194); plate up to 12.5 mm | https://www.iso.org/standard/18723.html |
| DIN 24041 | 2022-06, current; replaces 2021-06; "Lochplatte" renamed "Lochblech" | dimensions of round, square, slotted and hexagonal perforations; Annex A delivery conditions incl. perpendicularity; tolerances for steel up to 750 MPa and aluminum | DIN Media https://www.dinmedia.de/de/norm/din-24041/352913509 (via search summary) [secondary] |
| IPA Designers, Specifiers and Buyers Handbook of Perforated Metals | 1978 handbook, online edition (c) 1997-2001 | trade practices; "The industry Perforating Standards and Practices ... shall prevail unless specifically excluded or modified"; three qualities: Commercial, Superior, Special | https://www.iperf.org/perfhand.html; PDF https://www.iperf.org/IPRF_DES.pdf |

IPA points worth knowing (from the PDF, primary for IPA): flatness tables by gauge and width for Commercial and
Superior quality; camber "always expressed in 8 ft", 1/8 in. commercial up to 4 ft; minimum hole "should not be
less than the thickness of the material" for carbon steel; for stainless "drop at least one thickness gage thinner
than hole diameter". These are for **punched** perforation; plasma-cut perforated plate is a
thermal cut and falls under ISO 9013 for hole and edge quality.

Hole pattern: 60 degree staggered is the industry default (supplier pages [secondary], for example
https://www.mcnichols.com/resources/perforated-metal/getting-started). Open area for 60 degree staggered round
holes is about 90.7 d2/p2 percent (d = hole diameter, p = pitch) [secondary, Italian catalog].

### 6.3 Screen panels, wear parts, urethane and rubber

- **Vibrating screen media standards:** VSMA (Vibrating Screen Manufacturers Association) published a handbook
  under CIMA, copyright 1998; a forum post says VSMA disbanded [secondary, unverified]
  (https://bulk-online.com/en/node/69299). **No CEMA vibrating-screen or screen-media standard was found. No ISO,
  ASTM or EN standard for polyurethane or rubber screen panels was found.** The modular panel systems in the
  field are manufacturer systems, not standards.
- **Hardness:** ASTM D2240-15(2021), twelve durometer types (A, B, C, D, DO, E, M, O, OO, OOO, OOO-S, R); "no
  simple relationship exists between the measurements obtained with one type of durometer and those obtained with
  another"; "an empirical test intended primarily for control purposes" (https://store.astm.org/standards/d2240).
  ISO 48-4:2018 replaced ISO 7619-1 and uses scales A, D, AO, AM (https://www.iso.org/standard/74969.html). JIS
  K 6253-3 [not checked].
- **Fasteners:** inch structural bolts to ASTM F3125/F3125M-26 (Grades A325, A490, 144); general bolts to SAE J429
  or ASTM A307 [not checked]; metric to ISO 898-1:2013 property class (8.8, 10.9). A customer's "8.8" is not
  "Grade 5" by name; check proof and tensile loads [not verified].

---

## 7. What we should adopt

### 7.1 Defaults for a small shop's drawings

| Item | Default (US, inch) | Note to put on the drawing | Why |
|---|---|---|---|
| Weld symbols | AWS A2.4:2020 | "WELDING SYMBOLS PER AWS A2.4:2020. FILLET SIZES ARE LEG LENGTH." | US standard; both CAD tools support it (LT by blocks) |
| Welding code | D1.1 (plate and shapes), D1.3 (sheet), D1.6 (stainless) | "WELD PER AWS D1.1/D1.1M:2025 UNLESS NOTED." | One code reference carries qualification and acceptance |
| Default weld | company choice, for example 3/16 in. fillet, continuous, all contacting edges only where shown | "UNLESS NOTED, FILLET WELDS 3/16." | Keep at or above AISC Table J2.4 minimums for the thickness |
| Weld inspection | visual per the code | "VISUAL INSPECTION PER CODE. NDE ONLY WHERE SHOWN." | Avoid implying NDE |
| Weldment general tolerance | own title-block tolerance, for example +/-1/16 in. to 24 in., +/-1/8 in. over 24 in., angles +/-1 deg | in title block | No US weldment standard; AISC 303-22 Sec. 11 is the nearest reference (1/16 in. to 30 ft for building members) |
| Bolt holes in structural frames | AISC 360-22 Table J3.3 standard holes; edge distance per Table J3.4; spacing 3d | "HOLES 13/16 DIA FOR 3/4 BOLTS UNLESS NOTED." | Free, current, matches RCSC |
| Structural material | "ASTM A36" for plate and angle; "ASTM A572 GR 50" where strength matters; "ASTM A500 GR C" for HSS | e.g. "MATL: ASTM A572 GR 50" | Name the grade every time; A500 has grades B, C, D |
| Sheet | "ASTM A1011 CS TYPE B" (HR) or "ASTM A1008 CS TYPE B" (CR), decimal thickness | "0.1345 (10 GA)" | Gauge is a reference only |
| AR plate | hardness range, test, approved products | "360-440 HBW PER ASTM E10; HARDOX 400 OR APPROVED EQUAL" | AR400 is not a spec |
| Manganese castings | ASTM A128 grade named | "ASTM A128 GR B-x" (grade per foundry) | Grade sets chemistry |
| Plasma-cut profiles | ISO 9013 named, plus our own tolerance | "THERMALLY CUT EDGES: ISO 9013-442 MIN. GENERAL TOL. +/-0.03 ON CUT PROFILES" (proposal; the last digit is tolerance class 1 or 2) | u range 4 and Rz5 range 4 is the EN 1090 EXC2 level [secondary, older edition]; Hypertherm claims range 2-3 and +/-0.015-0.020 on a good table; confirm by measuring our parts before tightening |
| Plasma-cut holes | minimum hole dia. >= plate thickness; tolerance looser than profiles | "PLASMA-CUT HOLES +0.03/-0.00" (proposal) | Hypertherm: laser for holes under 1:1 |
| Perforated plate | designate per ISO 7806 order: shape, size, pattern, pitch, orientation; plus margins, thickness, material; IPA "Commercial quality" for flatness and camber unless stated | e.g. "1/2 RD ON 11/16 CTRS, 60 DEG STAGGERED, ROWS PARALLEL TO LONG SIDE, 0.25 A36 PLATE, 1 IN SOLID MARGINS" | Unambiguous; matches ISO and DIN designation order |
| Woven wire | ASTM E2016; state either mesh count and wire dia. or clear opening and wire dia., material, weave, crimp | e.g. "1.00 IN OPENING x 0.250 WIRE, AR WIRE, DOUBLE CRIMP, PER ASTM E2016" | E2016 is the US standard and covers mesh count |
| Pre-crimped screens to a metric order | ISO 14315 tolerances; ISO 4783-3 combinations | "APERTURE TOL. PER ISO 14315" | Only standard that covers them |
| Urethane / rubber | Shore A (or D) with tolerance, ASTM D2240 | "DUROMETER 90 +/-5 SHORE A PER ASTM D2240" | Name the scale; scales do not convert |
| Fasteners | grade and spec named | "3/4-10 ASTM F3125 GR A325" | |

The proposed plasma and weldment numbers are judgments for the company to confirm, not values from a standard.

### 7.2 Reading and converting a customer's ISO, DIN or JIS drawing

1. **Find the system first.** A dashed line beside the reference line means ISO 2553 system A; a single line on a
   JIS or Asian drawing is system B (reads like AWS). If neither the title block nor the notes say, ask.
2. **Fillet sizes:** "a" = throat: leg = a x 1.414; "z" = leg. Convert mm to in. and round the leg up.
3. **Intermittent welds:** ISO "n x l (e)": e is the gap; AWS pitch = l + e.
4. **Process numbers:** 111 = SMAW, 135 = GMAW (MAG), 136 = FCAW with active gas, 141 = GTAW, 12 = SAW
   **[not verified against ISO 4063:2023 text]**.
5. **Quality level:** "ISO 5817-C" is the usual industrial level; "B" costs more and needs NDE. There is no
   one-to-one map to D1.1; agree in writing which acceptance criteria apply.
6. **General tolerances:** "ISO 13920-BF" (or similar) means linear/angular class B and form class F
   **[class meanings not verified]**; "ISO 2768-mK" is general machining tolerance (other researcher's area).
   Buy ISO 13920 before quoting such a job.
7. **Cut edges:** "ISO 9013-xyz" gives u range, Rz5 range and tolerance class; check against what our table holds.
8. **Materials:** S235JR, S275JR, S355J2 (EN 10025-2); SS400 (JIS G 3101); STKR400 (JIS G 3466); 1.0577 is the
   EN material number for S355J2 [secondary]. Substitute an ASTM grade only with the customer's written
   approval and a mill certificate meeting the original grade's yield, toughness and chemistry.
9. **Perforated plate:** an ISO 7806 code or a DIN 24041 designation (e.g. "Rv" round staggered) gives hole
   shape, size, arrangement, pitch and orientation in that order; translate field by field.
10. **Woven wire:** ISO designates by aperture width, wire diameter, material, weave (ISO 4783-2); E2016 by mesh
    count or opening. Convert aperture and wire in mm to in.; do not convert mesh count from aperture without the
    wire diameter.

---

## Not found, or found only second-hand

- A free source for ISO 13920 class values and ISO 9013 dimensional tolerance tables.
- Any ISO, ASTM, EN, CEMA or VSMA standard for polyurethane or rubber screen panels, or for profile (wedge) wire
  screens.
- A newer AWS D1.6 edition than 2017 with the 2021 amendment.
- Which A2.4 edition SOLIDWORKS 2026's ANSI weld symbols follow.
- JIS standards for perforated plate, weldment general tolerances and stainless structural welding.
- EN 1090-2:2018+A1:2024's own text for the EXC-to-quality-level and cutting tables (the mapping above is from
  summaries of older editions).
- AISC 360-22 and AISC 303-22 were read from a third-party copy of AISC's free PDFs, because aisc.org refused
  automated access; download them from aisc.org/2022spec and aisc.org/2022code before relying on any number.

## Sources

All read 2026-12-04. Primary unless marked.

- AWS A2.4:2020 preview: https://pubs.aws.org/Download_PDFS/2__A2_4_2020_PV.pdf ; catalog https://pubs.aws.org/p/1999/aws-z491
- ISO 2553:2019: https://www.iso.org/standard/72740.html ; ISO/DIS 2553: https://www.iso.org/standard/90897.html ; ISO news: https://www.iso.org/news/ref2471.html ; preview https://webstore.ansi.org/preview-pages/ISO/preview_ISO+2553-2019.pdf
- DIN EN ISO 2553:2022-07: https://www.dinmedia.de/en/standard/din-en-iso-2553/352133940 [secondary summary]
- JIS Z 3021:2016: https://shop.standards.ie/en-ie/standards/jis-z-3021-2016-623361_saig_jsa_jsa_1431847 [secondary]
- ISO 4063:2023: https://www.iso.org/standard/75108.html
- ASME BPVC IX: https://www.asme.org/codes-standards/find-codes-standards/bpvc-ix-bpvc-section-ix-welding-brazing-fusing-qualifications
- AWS D1.1: https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/
- AWS D1.3: https://pubs.aws.org/p/2316/d13d13m2025-structural-welding-code-sheet-steel
- AWS D1.6: https://webstore.ansi.org/standards/aws/AWSD16M2017 [secondary]
- AWS B2.1: https://blog.ansi.org/ansi/aws-b2-1-b2-1m-2026-welding-qualification/ [secondary]
- AWS C4.6M: https://pubs.aws.org/p/1158/c46m2006r2012iso-90132002-idt-thermal-cutting-classification-of-thermal-cuts-geometric-product-specification-and-quality-tolerances ; AWS C4 committee: https://www.aws.org/about/get-involved/committees/c4-committee-on-oxyfuel-gas-welding-and-cutting/
- ISO 5817:2023: https://www.iso.org/standard/80209.html
- ISO 3834-2:2021: https://www.iso.org/standard/81651.html
- ISO 13920:2023: https://www.iso.org/standard/86032.html
- ISO 9013:2017: https://www.iso.org/standard/60321.html ; preview https://cdn.standards.iteh.ai/samples/60321/01316bd44f604ec8b38bcb3ff33d5557/ISO-9013-2017.pdf
- JIS Z 3420:2022 preview: https://webdesk.jsa.or.jp/preview/pre_jis_z_03420_000_000_2022_e_ed10_ch.pdf
- JIS G 3101:2024 preview: https://webdesk.jsa.or.jp/preview/pre_jis_g_03101_000_000_2024_e_ed10_ch.pdf
- AISC 303: https://www.aisc.org/aisc/publications/current-standards/aisc-303/ ; errata https://www.aisc.org/aisc/publications/revisions-and-errata ; RCSC: https://WWW.AISC.ORG/publications/steel-standards/rcsc/ ; FAQ https://www.aisc.org/aisc/solutions-center/engineering-faqs/5-connections/
- AISC 360-22 and 303-22 PDFs (third-party copies of the free AISC documents): https://welovesteelconstruction.ssi-steel.com/wp-content/uploads/2024/08/Specification-AISC-360-22_Specification-for-Structural-Steel-Buildings.pdf ; https://welovesteelconstruction.ssi-steel.com/wp-content/uploads/2024/08/Specification-AISC-303-22_Code-of-Standard-Practice-for-Steel-Buildings-and-Bridges.pdf
- ASTM: https://store.astm.org/a0572_a0572m-25.html ; https://store.astm.org/a1011_a1011m-25.html ; https://store.astm.org/a0500_a0500m-23.html ; https://store.astm.org/a1008_a1008m-26.html ; https://store.astm.org/a0006_a0006m-26a.html ; https://store.astm.org/a0128_a0128m-19r25.html ; https://store.astm.org/e2016-22.html ; https://store.astm.org/standards/d2240
- ISO screens: https://www.iso.org/standard/62411.html ; https://www.iso.org/standard/6995.html ; https://www.iso.org/standard/18723.html ; https://www.iso.org/standard/14703.html ; https://www.iso.org/standard/10763.html ; https://www.iso.org/standard/23703.html ; https://www.iso.org/standard/62410.html
- ISO 13521:2023: https://www.iso.org/standard/84908.html ; ISO 48-4:2018: https://www.iso.org/standard/74969.html
- IPA: https://www.iperf.org/perfhand.html ; https://www.iperf.org/IPRF_DES.pdf
- SOLIDWORKS help (2021): https://my.solidworks.com/reader/onlinehelp/2021%252Fenglish%252Fsolidworks%252Fsldworks%252Fc_weld_symbols.htm/weld-symbols
- Autodesk: https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/where-to-find-welding-symbols-for-autocad.html ; https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Mechanical/files/GUID-F932CFCF-BFAC-4C13-B399-2B22E1A8718C.htm
- Hypertherm: https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/ ; https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-vs-laser/
- Secondary: TWI https://www.twi-global.com/technical-knowledge/job-knowledge/structural-steel-ce-marking-and-iso-3834-120 ; EN 1090 white paper https://www.soudeurs.com/telechargements/478-EN_1090_White_paper17_119019.pdf ; Australian Welding Institute https://welding.org.au/standards/as-1101-3/ ; Gregory and Armstrong (book PDF, link above) ; MetronQ https://metronq.com/en/blog/laser-cutting-tolerances-iso-9013 ; LaserSpecHub https://www.laserspechub.com/guides/iso-9013-practical-guide
