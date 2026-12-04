# Verification: R33 galvanized sheet (2026-12-04)

Research for a small US fabricator's engineering team on galvanized sheet: A653 coating levels, gauge, forming, cutting, welding, repair. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| The current edition is A653/A653M-25a, covering hot-dip galvanized and galvannealed sheet | verified | [ASTM A653/A653M-25a](https://www.astm.org/a0653_a0653m-25a.html) |
| Indoor welding or cutting of zinc-coated metal needs the local exhaust of 1910.252(c)(3) | verified | [OSHA 29 CFR 1910.252(c)(6)(ii)](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.252) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Galvanized carbon sheet: specification, gauge, forming, cutting, welding and repair

Research for the CAD and shop-standards review. Read-only; nothing in any repository was changed.
All sources were read on 2026-12-04. Source IDs in brackets point to the list at the end; `[S…]`
marks a secondary source, and "not found" means no source in reach stated it. Numbers come from
a source unless a row is marked *computed*, in which case the arithmetic and its source factor
are given.

The owner, 2026-12-04: "we use a few different types of sheet metal, thickness wise, all carbon,
all galvanized", and "there are different galvanized levels".

## Summary (one page)

1. **Spec.** Pre-galvanized sheet is bought to **ASTM A653/A653M**. The current edition is
   **A653/A653M-25a** (ASTM catalog, last updated 2025-12-05) [P1]; general requirements are in
   **A924/A924M** [P1]. A full callout has four parts: the spec, the steel designation, the
   coating designation and the thickness, for example `ASTM A653 CS TYPE B, G90, 0.0635 IN`. If
   no CS type is ordered, **CS Type B** is furnished (2005 edition, 5.2.2.1) [P3].
2. **"Galvanized levels" are coating designations.** `G` plus a number is the **minimum
   triple-spot average, total of both sides, in hundredths of oz/ft²**: G90 = 0.90 oz/ft² over
   both sides, about 0.45 oz/ft² and 0.76 mil per side [P4][P23]. A653 Table 1 runs **G01 (no
   minimum), G30, G40, G60, G90, G100, G115, G140, G165, G185, G210, G235, G300, G360**, with the
   SI series **Z001 to Z1100** [P2]. Corrosion life is roughly linear in coating weight: G90
   lasts about 50% longer than G60 [P13][P16]. The full table is in section 1.2.
3. **Galvanized gauge is not bare-steel gauge.** Galvanized Sheet Gauge is the Manufacturers'
   Standard Gauge thickness plus about 0.0037 in [P4] (historically, plus 2.5 oz/ft² of weight
   [P40]): 16 ga is **0.0635 in** galvanized against **0.0598 in** bare. A653's ordered thickness
   **includes the coating** [P3]. So drawings should give decimal inches, and a galvanized gauge
   table is needed. SOLIDWORKS' stock "sample table - steel - english units" gives the bare
   values (10 ga = 0.1345) [S4]. A shipped galvanized table was not found.
4. **Bending.** A653's coating bend test (180°, no flaking) allows **0t for CS at G90 and lighter
   up to 0.079 in**, rising to 1t, 2t and 3t inside diameter as the coating gets heavier and the
   sheet thicker; structural grades need 1½t to 2½t [P3]. The suggested 90° minimum inside radii
   for SS grades are 1½t (Grade 33) and 2t (Grades 37 and 40) [P3]. Galvanneal (A-coatings)
   powders and is exempt from the coating bend test [P3][P6]. K-factor: none is published for
   galvanized, so measure it on the shop's brake.
5. **Cutting and welding fume.** Zinc oxide fume causes **metal fume fever** [P30][P38]. The OSHA
   PEL is **5 mg/m³ TWA (fume)**, and NIOSH adds a 10 mg/m³ STEL [P30]. **OSHA 1910.252(c)(6)(ii):
   indoors, welding *or cutting* zinc-coated metal must use local exhaust** under (c)(3) [P29].
   That covers the plasma tables as well as the welding booths. Z49.1:2021 5.5.3 likewise
   requires local exhaust or respiratory protection for zinc in confined spaces [P31].
6. **Welding.** AWS D19.0 calls for welding on zinc-free steel. The AGA says to grind the coating
   back **1 to 4 in** each side of the joint and on both sides of the work [P21]. Welding through
   the zinc gives sound mechanical properties but more spatter, porosity, fume and slower travel
   [P20][P21]. MIG with ordinary steel wire works; **silicon bronze (ERCuSi-A)** braze-welding
   with argon is the low-heat option for thin galvanized, with a 50 ksi minimum tensile strength
   against ER70S-6's 70 ksi [P36].
7. **Repair.** ASTM A780/A780M-20 lists three methods: zinc-based solder, zinc-rich paint (65 to
   69% or more than 92% zinc dust in the dry film) and zinc metallizing [P24][P25][P26]. Paint
   goes on 50% thicker than the surrounding coating, but not over 4.0 mils [P24]. A780 is written
   for batch hot-dip galvanized products [P26], so cite it on a drawing as the repair practice by
   agreement.
8. **Surface treatment matters as much as coating weight.** Mill chromate passivation resists
   white rust but **hurts paint adhesion and phosphating, and poisons spot-weld electrodes**
   [P8]. Oil is easy to clean off a paint line [P8]. Whether "chemically treated" and "oiled"
   are ordered belongs on the purchase order (A653 5.2.6 and 5.2.7) [P3], and ought to be
   known before anything is powder coated.
9. **Ask the owner** which coating designations are bought (G30? G60? G90? heavier?), the gauges
   and whether the supplier quotes galvanized or bare decimals, which suppliers, whether any of
   it is galvanneal, electrogalvanized or Galvalume, the surface treatment, how welds are
   repaired today, what fume extraction is on the welding stations and the plasma tables, and
   whether anything is sent out for batch galvanizing (section 7).

---

## 1. Specification and callout

### 1.1 The standards

| Standard | What it covers | Edition found | Source |
|---|---|---|---|
| ASTM A653/A653M | Steel sheet, hot-dip zinc-coated (galvanized) or zinc-iron alloy-coated (galvannealed), coils and cut lengths | **A653/A653M-25a**, "Last Updated: Dec 05, 2025" (the -23 edition was withdrawn 2025-10-09 per BSI) | [P1] |
| ASTM A924/A924M | General requirements for hot-dip metallic-coated sheet, including the coating tests and thickness tolerances | Cited by A653 1.3. Edition not checked | [P1] |
| ASTM A879/A879M | Electrogalvanized sheet, coating stated **per surface** | A879/A879M-12(2017) on the ASTM page found | [P44] |
| ASTM A792/A792M | 55% Al-Zn (Galvalume), AZ designations | Not checked | [P4][P14] |
| ASTM A123/A123M | Hot-dip galvanizing of **fabricated** products (batch) | **A123/A123M-24** (approved 2024-05-01) | [P27] |
| ASTM A153/A153M | Batch galvanizing of hardware and small parts | Cited by A123 1.4 | [P27] |
| ASTM A780/A780M | Repair of damaged hot-dip galvanized coatings | **A780/A780M-20**; a revision (WK97721) is open | [P26] |
| EN 10346 | European continuously hot-dip coated flat steel (DX51D+Z275 and so on) | **EN 10346:2026** (October 2026; supersedes 2015; national adoption by April 2027) | [P41][P42] |
| JIS G 3302 | Japanese hot-dip zinc-coated sheet (SGCC and so on) | 2019 edition per an ANSI/JSA preview. Table not seen | [S7] |

The ASTM catalog page states that using AI on ASTM standards is prohibited [P1]. This report
read only the public catalog pages and previews, and summarizes them; no standard was bought or
processed. A653's own tables were read from three places: ANSI's free preview of the **2011**
edition [P2], and supplier-hosted copies of the **2000** and **2005** editions [P3], which are
unofficial and superseded. **None of the tables below was checked against A653-25a.** Buy the
current edition before relying on an exact value.

### 1.2 Hot-dip galvanized (G and Z) coating designations, A653 Table 1

Table 1 of the 2011 edition [P2] gives three minimums for each designation. The second column is
the triple-spot test (TST) average, total of both sides. The third is the TST minimum on one side,
which footnote A sets at no less than 40% of the single-spot requirement. The fourth is the
single-spot test (SST), total of both sides. The per-side thickness columns are **computed**:
mils use 1 oz/ft² = 0.00168 in total coating [P4], and µm use 7.14 g/m² = 1 µm (A653 8.1.2.2
in the 2005 edition [P3]). Halving assumes an even split, which footnote A says is not
guaranteed. US Steel quotes A653's factor as 1 oz/ft² = 1.7 mils [P16]. The G and Z values are
**not exact equivalents**: A653 1.5 says each system is used on its own [P2].

| Designation | TST total, both sides | TST, one side | SST total, both sides | Approx. per side (computed) | SI pair: TST / one side / SST (g/m²) | Approx. per side, SI (computed) |
|---|---|---|---|---|---|---|
| G01 | no minimum | no minimum | no minimum | — | Z001: no minimum | — |
| G30 | 0.30 | 0.10 | 0.25 | 0.25 mil | Z90: 90 / 30 / 75 | 6.3 µm |
| G40 | 0.40 | 0.12 | 0.30 | 0.34 mil | Z120: 120 / 36 / 90 | 8.4 µm |
| G60 | 0.60 | 0.20 | 0.50 | 0.50 mil | Z180: 180 / 60 / 150 | 12.6 µm |
| **G90** | **0.90** | **0.32** | **0.80** | **0.76 mil** (matches the AGA's figure [P23]) | Z275: 275 / 94 / 235 | 19.3 µm |
| G100 | 1.00 | 0.36 | 0.90 | 0.84 mil | Z305: 305 / 110 / 275 | 21.4 µm |
| G115 | 1.15 | 0.40 | 1.00 | 0.97 mil | Z350: 350 / 120 / 300 | 24.5 µm |
| G140 | 1.40 | 0.48 | 1.20 | 1.18 mil | Z450: 450 / 154 / 385 | 31.5 µm |
| G165 | 1.65 | 0.56 | 1.40 | 1.39 mil | Z500: 500 / 170 / 425 | 35.0 µm |
| G185 | 1.85 | 0.64 | 1.60 | 1.55 mil | Z550: 550 / 190 / 475 | 38.5 µm |
| G210 | 2.10 | 0.72 | 1.80 | 1.76 mil | Z600: 600 / 204 / 510 | 42.0 µm |
| G235 | 2.35 | 0.80 | 2.00 | 1.97 mil | Z700: 700 / 238 / 595 | 49.0 µm |
| G300 | 3.00 | 1.04 | 2.60 | 2.52 mil | Z900: 900 / 316 / 790 | 63.0 µm |
| G360 | 3.60 | 1.28 | 3.20 | 3.02 mil | Z1100: 1100 / 390 / 975 | 77.0 µm |

Inch-pound values are in oz/ft². The pairs follow the rows of Table 1 [P2]; GalvInfo pairs
G90 with Z275 by the 305 g/m² per oz/ft² factor [P4].

Notes, with sources:

- **G100 and Z305** appear in the 2011 table [P2] but not in the 2005 copy [P3] or in
  GalvInfo's list of common designations (G30, G40, G60, G90, G115) [P4]. Whether -25a still
  lists them was not checked.
- **What is commonly bought:** G90 is the usual weight for bare outdoor use. G40 or G60 is
  usually enough indoors where it is dry [P13]. GalvInfo says the heavier designations (G165,
  G210) are "generally not available on thinner gauge sheet" [P4]. Cleveland-Cliffs lists G01
  through G235 [P17]; US Steel's construction bulletin lists G30 to G185 and notes that many
  producers offer heavier coatings [P16].
- **Actual coatings run heavy.** GalvInfo gives typical produced weights of 0.96 oz/ft² for G90
  and 0.66 for G60 [P5], and says actual coatings are about 5% thicker than the minimum [P4].
- **Single-side designations.** Under A653M Table S2.1 a coating can be ordered per surface, SI
  only, written for example 60G60G (60 to 110 g/m² on each side) or 90G60G for a differential
  coating [P4]. The 2005 edition defines "differentially coated" sheet as having a significantly
  lighter coating designation on one surface [P3].
- **Life is roughly linear in weight.** G60 lasts about twice as long as G30, and G90 about 50%
  longer than G60 [P13]. Footnote B of Table 1 says that a product described as "meets ASTM
  A653/A653M" should also state the coating designation [P2].

### 1.3 Galvanneal (A and ZF), electrogalvanized and Galvalume

**Galvanneal, A653 (A25, A40, A60; SI ZF75, ZF120, ZF180, and A01/ZF001 for no minimum).** In
the 2011 table, A25 is 0.25 / 0.08 / 0.20 oz/ft² (TST total / TST one side / SST total), A40 is
0.40 / 0.12 / 0.30, and A60 is 0.60 / 0.20 / 0.50 [P2].

- **How it's made:** galvanize reheated to 500 to 565 °C (935 to 1050 °F) so the coating alloys
  with the steel, giving about 90% zinc and 10% iron with **no free zinc**. It is a "low-lustre
  matte" gray [P6].
- **Welding and paint:** galvanneal spot-welds "very much like cold rolled sheet" and can be
  field painted "without the need for a primer", even when chromate passivated [P6].
- **Forming:** the coating is hard and brittle, so "coating cracks and powdering are always
  present to some degree" on bending. The maximum is **A60**, and many users specify A40 or
  less [P6]. A653's coating bend test does not apply to A or ZF coatings [P3].
- **Corrosion:** unpainted galvanneal shows reddish staining when wet [P6], and it "is rarely
  used in unpainted end uses" [P9].
- **Arc welding fume:** not found as a separate topic. Galvanneal is still about 90% zinc [P6],
  so the zinc-fume controls in section 5 apply (inference).

**Electrogalvanized, ASTM A879/A879M.** The zinc is plated on electrolytically and the surface is
smooth and spangle-free. It is coated on one or both surfaces, with equal or differential coating
masses [P44]. The designations are **per surface, minimum and maximum, single spot**, the reverse
of hot-dip [P4]:

- Inch-pound designations end in Z: 13Z13Z means 0.13 to 0.23 oz/ft² on each side.
- SI designations end in G: 40G40G means 40 to 70 g/m² on each side [P4]. MSCI's copy of the
  table gives 40G as 40 to 70, 60G as 60 to 90, and 98G as 98 to 140 g/m² [P19].
- Cleveland-Cliffs sells 20G/20G through 98G/98G, and quotes one-side or differential coatings
  on request [P18].
- The coatings are thin. A653's heaviest common sheet coating, G90, carries about 137.5 g/m² a
  side (computed from Z275), against 98 g/m² a side for the heaviest EG listed [P18]. In
  general, the thinner the coating, the less spatter when welding [P21].

**Galvalume (55% Al-Zn, ASTM A792/A792M, AZ50, AZ55, AZ60; SI AZM150 and up).** It is a
different product: about 55% aluminum, 43.5% zinc and 1.5% silicon [P14]. **AZ60 is not the same
thickness as G60**, because the alloy is less dense: 1.00 oz/ft² = 0.00320 in, against 0.00168
for zinc [P4]. Bare Galvalume must not touch wet concrete [P14]. **How to tell it apart:** the
mill certificate or coil tag names **A792 and an AZ designation**. No source was found for a
reliable visual test, so don't rely on appearance (inference).

### 1.4 Spangle and surface treatment

| Term | What it is | Effect on welding, painting and powder coating | Source |
|---|---|---|---|
| **Regular spangle** | Visible zinc crystal pattern. Solidification is uncontrolled, historically driven by lead and now by antimony | Spangle boundaries are depressed and hard to smooth, so they can show through paint. Large spangles can darken unevenly. Cleveland-Cliffs does not sell regular spangle | [P3][P7][P8][P17] |
| **Minimized spangle** | Grain pattern visible but small. "Normally produced in coating designations G90 [Z275] and lighter" | Smoother for painting | [P3][P17] |
| **Spangle-free** | Lead-free zinc; grains about 0.5 mm, invisible to the eye | Smoothest for paint, and skin-passes easily | [P3][P7] |
| **Extra smooth** (temper or skin passed) | Rolled flat after coating; also suppresses fluting and stretcher strain | Better paint finish. Cleveland-Cliffs says CS-B and FS-B "must be ordered as EXTRASMOOTH" to prevent fluting | [P3][P8][P17] |
| **Chemically treated (passivated)** | Chromate, trivalent or non-chrome film applied at the mill | Resists storage stain. **Decreases paint adhesion, "severely" interferes with phosphating, and poisons copper spot-weld electrodes.** "Cannot easily be removed." Galvanneal is the exception for field painting | [P8][P9] |
| **Oiled** | Rust-preventive oil | Protects against humidity but not bulk water. "Easily cleaned off at a paint line" | [P8] |
| **Phosphatized** | Zinc phosphate applied at the mill (sold as "Bonderized" or "PAINTGRIP") | Made for field painting. Phosphate is also the usual paint pretreatment | [P8][P17] |
| **Clear acrylic** ("anti-fingerprint") | Organic film applied at the mill | Resists handling marks and storage stain | [P12] |

A quick shop test for passivation: a drop of 5% hydrochloric acid "will 'fizz' on unpassivated
zinc surfaces but show little reaction on passivated zinc". A 15-minute condensing-humidity test
also works [P8].

**Powder coating.** The AGA's outgassing guidance (pre-bake per ASTM D7803, at 65 °F above the
cure temperature until the part reaches oven temperature) is written for **batch hot-dip
galvanized** steel, whose coating "is also known to retain air or moisture" [P28]. No source was
found for whether thin continuous sheet coatings outgas the same way. Ask the powder coater.
D7803 does not allow wash primers or acrylic pretreatment before powder [P28].

### 1.5 Pre-galvanized sheet versus galvanizing after fabrication

| | Pre-galvanized sheet (A653) | Batch galvanized after fabrication (A123; A153 for hardware) |
|---|---|---|
| Process | Coil run through molten zinc and air-wiped | Finished part dipped in a kettle |
| Coating | Nearly all free zinc ("eta layer"), very formable, less abrasion resistant | Zinc-iron alloy layers, metallurgically bonded |
| Typical thickness | G90 is about 0.76 mil (18 µm) per side | AGA comparison sheet, steel 1/16 in to under 1/8 in: 1.5 oz/ft² (65 µm) for structural shapes, 1.0 (45) for plate, 1.0 (45) for pipe and tube |
| Cut edges and welds | Bare after cutting and welding, so they need repair | Covered, "100% throughout, including edges" |
| Limits | — | A123 "does not apply to … steel sheet which is galvanized on specialized or continuous lines, or to steel less than 22 gage (0.0299 in.)". Thin steel can warp. The weld filler's silicon can thicken the coating on the weld. Overlapping gaps under 3/32 in should be seal-welded |

Sources: [P22][P23][P27][P20].

### 1.6 Metric equivalents

- **EN 10346:2026.** Written as steel name + coating + mass in g/m², both sides together, for
  example `DX51D+Z275`. Surface letters follow: finish N or M (minimized spangle), quality A, B
  or C, and treatment C, O, CO, P, PO or S. The standard's example is
  `DX53D+Z100–M–B–O` [P41]. ArcelorMittal maps DX51D+Z to A653 CS, DX52D to FS, DX53D to DDS and
  DX54D to EDDS, and gives Z275 as about 20 µm per side [P43].
- **JIS G 3302.** Grade SGCC is the common commercial grade. Its coating designations look like
  `Z27` (275 g/m² minimum triple-spot) rather than Z275 [S7]. The JIS table itself was not seen.
- **Not interchangeable.** A653 Z275 and EN Z275 share a number, but their test rules differ. No
  source was found that equates them; treat any equivalence as approximate.

### 1.7 How to call it out on a drawing

The 2005 edition's ordering list (5.2) [P3] includes:

- the product name;
- the designation and type: CS Types A, B or C, FS, DDS, EDDS, SS grade and so on;
- the A653 number and year;
- the coating designation;
- chemically treated or not, and oiled or not;
- minimized spangle, extra smooth or phosphatized, if required;
- the dimensions, with **thickness, minimum or nominal**, and which A924 thickness-tolerance
  table applies;
- certification, if required.

Two of its rules matter most for drawings. **"The thickness of the sheet includes both the base
metal and the coating"** (5.1); base-metal thickness can be ordered only as Supplementary
Requirement S1. And if no CS type is ordered, Type B is furnished [P3].

The standard's own example: "steel sheet, zinc-coated, commercial steel Type A, ASTM A 653,
Coating Designation G 115, chemically treated, oiled, minimum 0.040 by 34 by 117 in." [P3].

A recommended drawing material block (a proposal):

```
MATERIAL: STEEL SHEET, ZINC-COATED (GALVANIZED), ASTM A653, CS TYPE B, COATING G90
THICKNESS: 0.0635 IN NOMINAL (16 GA GALV), THICKNESS INCLUDES COATING
SURFACE: [CHEMICALLY TREATED | NOT CHEMICALLY TREATED], [OILED | DRY]   <- only if it matters
```

Put the edition year on purchase orders, where A653 asks for it, rather than on every drawing.
For a structural part, replace `CS TYPE B` with the grade, for example `SS GRADE 33` or
`SS GRADE 50 CLASS 1`.

**Reading a mill certificate or coil tag.** Look for the spec (A653, A879 or A792), the
designation (CS-B, SS Gr 33 and so on), the coating designation (G60, G90, A40, AZ55 and so on),
the treatment, and the thickness with whether it is minimum or nominal. Mills' abbreviations for
the treatment on tags were not found in any standard; ask the supplier for their key. The
certificate contents A924 requires were not checked. A653 makes "heat analysis and mechanical
property report" an ordering option ("if required") [P3], so a certificate has to be asked for on
the purchase order.

**In a part number or description** (a proposal for the Epicor raw-material parts): keep the
coating in the description, for example
`SHEET, GALV, A653 CS-B, G90, 16 GA GALV (0.0635), 48 X 120`. Give each coating its own
material part number (G60 and G90 are different parts), because Table 1 footnote B treats the
coating as part of the product, not a finish [P2].

## 2. Gauge versus thickness

**Primary basis.** Under the old Galvanized Sheet Gauge, the decimal equals the Manufacturers'
Standard Gauge "but with a 0.0037" allowance for a relatively thick zinc coating of 1.25 oz/ft²
on each surface". "Gauge numbers were never regulated and did not refer to only one thickness,
but instead to a range of thicknesses" [P4]. The 1931 Bureau of Standards circular defines the
galvanized gauge by weight: 2.5 oz/ft² is added to the weight of the same US Standard Gage
number, "regardless of the weight of coating" [P40]. **A gauge number therefore never says
which coating weight the sheet carries, and drawings should give decimal inches.**

The table below comes from service centers [S2][S6], cross-checked by the 0.0037 in rule above
[P4]. "Pub. range" is the range those service centers publish, not a figure from a standard; the
A924 tolerance tables were not read.

| Gauge | Bare (MSG), in | Galvanized (GSG), in | Galv. weight, lb/ft² | Pub. range, galv., in |
|---|---|---|---|---|
| 8 | 0.1644 | 0.1681 | 7.031 | 0.1591 to 0.1771 |
| 9 | 0.1495 | 0.1532 | 6.406 | 0.1442 to 0.1622 |
| 10 | 0.1345 | 0.1382 | 5.781 | 0.1292 to 0.1472 |
| 11 | 0.1196 | 0.1233 | 5.156 | 0.1143 to 0.1323 |
| 12 | 0.1046 | 0.1084 | 4.531 | 0.0994 to 0.1174 |
| 13 | 0.0897 | 0.0934 | 3.906 | 0.0854 to 0.1014 |
| 14 | 0.0747 | 0.0785 | 3.281 | 0.0705 to 0.0865 |
| 16 | 0.0598 | 0.0635 | 2.656 | 0.0575 to 0.0695 |
| 18 | 0.0478 | 0.0516 | 2.156 | 0.0466 to 0.0566 |
| 20 | 0.0359 | 0.0396 | 1.656 | 0.0356 to 0.0436 |
| 22 | 0.0299 | 0.0336 | 1.406 | 0.0296 to 0.0376 |
| 24 | 0.0239 | 0.0276 | 1.156 | 0.0236 to 0.0316 |
| 26 | 0.0179 | 0.0217 | 0.906 | 0.0187 to 0.0247 |
| 28 | 0.0149 | 0.0187 | 0.781 | 0.0157 to 0.0217 |

Three cautions:

- **One published chart gets this backwards.** A 2026 sales chart lists galvanized 16 ga as
  0.0561 in, thinner than bare [S3]. It contradicts GalvInfo [P4] and the NBS circular [P40];
  don't use it. Another chart rounds to three places (16 ga = 0.064) [S1].
- **Weight.** Galvanized sheet weighs slightly less than bare steel of the same total thickness.
  GalvInfo's formula is TW = t × 40.833 − CF, with CF = 0.0060 lb/ft² for G90 and 0.0041 for G60
  [P5].
- **SOLIDWORKS.** Gauge tables are Excel files in `…\lang\english\Sheet Metal Gauge Tables`, and
  the stock "sample table - steel - english units.xlsx" gives 10 ga = 0.1345 in [S4]: the bare
  value. A shipped galvanized table was **not found** (Dassault's help pages refused automated
  access on 2026-12-04). Build a company gauge table per coating family with the GSG decimals
  above, or better, with the supplier's actual nominal decimals, and the shop's radii and
  K-factor. The SOLIDWORKS research in this folder covers where tables live and the one-table
  rule (`solidworks.md`, item 19).
- **ProNest.** Hypertherm's mild-steel cut charts list rows at bare-gauge decimals, for example
  0.036, 0.048, 0.060, 0.075, 0.105 and 0.135 in [P35]. A galvanized 16 ga part at 0.0635 in
  sits between rows. How ProNest maps a thickness with no row in the cut chart was **not
  verified**; test it before standardizing. The ProNest research in this folder (`pronest.md`,
  items 9 and 10) has the material-database rules: thickness must match exactly, and "grade"
  keeps unlike parts off one nest.

## 3. Forming

**Coating bend test, A653 Table 6.** The test is a 180° bend with no flaking on the outside,
ignoring 0.25 in at the edges. The values are the **ratio of inside bend *diameter* to
thickness**; the inside radius is half of it. They come from the unofficial 2005 copy [P3], match
the 2000 copy, and were **not checked against -25a**.

| Coating | CS, FS, DDS, EDDS through 0.039 in | Over 0.039 through 0.079 in | Over 0.079 in | SS 33 | SS 37 | SS 40 |
|---|---|---|---|---|---|---|
| G01 to G60 | 0 | 0 | 0 | 1½ | 2 | 2½ |
| G90, G115 | 0 | 0 | 1 | 1½ | 2 | 2½ |
| G140 | 1 | 1 | 2 | 2 | 2 | 2½ |
| G165, G185, G210 | 2 | 2 | 2 | 2 | 2 | 2½ |
| G235 | 2 | 3 | 3 | 3 | 3 | 3 |

- HSLAS values are given for G01 to G115 only.
- "SS Grades 50 and 80 … are not subject to bend test requirements."
- For heavier coatings, the user "should consult the producer" [P3].
- Coating bend tests do not apply to galvanneal [P3].

**Suggested minimum inside radius for 90° cold bending, A653 Appendix X1.1** (nonmandatory) [P3]:

- SS Grade 33: 1½t. Grades 37 and 40: 2t. Grade 50, all classes, and Grade 80: "not applicable".
- HSLAS 40 to 80: 2t to 4½t.
- The values assume "hard way" bending (bend axis parallel to the rolling direction), and the
  footnote warns that "bending capability may be limited by coating designation".

**Coating behavior.**

- Lead-free galvanize "will not even crack on the outside of a 'zero T' bend" [P9].
- The soft zinc can **gall and flake** in forming. Galvanneal **powders** under compression,
  more as the coating gets heavier [P6][P9].
- Thicker coatings are less adherent, "therefore, a thin coating is more desirable for
  applications involving high amounts of forming" [P16].
- **Aging:** CS and FS sheet can flute or show stretcher strain if kept longer than about 6
  months, sooner in hot storage, so use the oldest stock first [P12][P17].

**K-factor, bend allowance and springback.** No galvanized-specific values were found. The
coating is thin, about 0.76 mil a side at G90 [P23]. The bend should be modeled at the coated
thickness, because that is what A653 sells [P3]. Springback follows the base steel. Cleveland-
Cliffs gives typical CS Type B properties of 41 ksi yield and 53 ksi tensile [P17]; these are
typical values, not minimums, and A653 does not make CS properties mandatory [P3]. Take K-factor
and bend deduction from test bends on the shop's brake, per gauge and coating, and hold them in
the gauge tables.

## 4. Plasma cutting

- **Hypertherm on galvanized:** "Plasma also works on galvanized metal, just ensure there is
  ventilation when cutting zinc" [P33]. The safety manual lists "zinc (galvanized)" among metals
  that can release toxic fumes. It says to "remove all coatings … before cutting" and "use local
  exhaust ventilation", and makes air-quality testing the site owner's responsibility [P32].
- **Regulation:** OSHA 1910.252(c)(6)(ii) requires local exhaust under (c)(3) for indoor
  welding **or cutting** of zinc-coated metal [P29]. (c)(3) defines local exhaust as movable
  hoods that keep 100 ft/min at the arc (150 cfm at 4 to 6 in, up to 600 cfm at 10 to 12 in),
  or a fixed enclosure with a top and at least two sides. **Whether a downdraft table satisfies
  (c)(3) was not found**; that needs a safety professional or air sampling.
- **Downdraft sizing:** Hypertherm's blog gives "about 3,200 to 3,600 cubic feet per minute" for
  a 4 x 4 ft table at 100 A or less, and suggests zoned dampers for larger tables [P34].
- **Cut charts:** **no galvanized-specific Hypertherm cut chart or process note was found.** The
  quality guidance is to choose the chart by material type and thickness [P35]. Using the
  mild-steel chart for galvanized is common practice but **unsourced**; confirm with Hypertherm
  or the machine builder. See section 2 for how the thickness rows fall.
- **Edges:** no primary source on plasma edge quality or dross on galvanized was found.
  GalvInfo says thermal and saw cuts "absolutely" transfer no zinc to the edge (it names laser;
  plasma is presumably the same, an inference). Thin sheet's edges are protected by the zinc
  beside them, and sheet under 1 mm "can remain free of edge rust for the life of the
  component in most environments" [P10].

## 5. Welding

**Hazard and rules.**

- **Health effect:** zinc oxide fume causes metal fume fever, a temporary flu-like illness
  [P30][P38].
- **Exposure limits:** OSHA PEL 5 mg/m³ TWA (fume). NIOSH REL 5 mg/m³ TWA and 10 mg/m³ STEL
  [P30].
- **OSHA:** 1910.252(c)(6)(i) requires confined-space ventilation under (c)(4), and (ii) local
  exhaust indoors under (c)(3) [P29].
- **ANSI Z49.1:2021** (free from AWS): 5.5.3 treats zinc like fluorine compounds, so confined
  spaces need local exhaust or respiratory protection. Its commentary recommends grinding
  coatings to bare metal and protecting workers from the grinding dust [P31].
- **AGA:** with the zinc ground away from the joint, lead and zinc oxide stay below OSHA PELs.
  Welding through the zinc may exceed them in confined areas [P20].
- **Lincoln:** "it is always best to remove coatings from the base metal before welding or
  cutting" [P38]. With coated metals, zinc oxide comes from the weld pool as well as the wire.
  Flux-cored wire is usually the largest fume producer, and 100% CO2 makes more fume than
  argon blends [P37].

**Coating removal.** AWS D19.0 calls for welds on zinc-free steel, so grind back **1 to 4 in**
each side of the weld and on both sides of the work. Burning or pushing the zinc back also works
[P21]. The 1998 PCI article says 2 to 4 in (search result, not opened). The AGA's 2009 guide
adds that removing the zinc is "not an absolute requirement" for GMAW, SMAW or oxyacetylene
[P20].

**Process.**

- **GMAW (MIG) is "particularly suited" to thin material.** The zinc does not affect weld
  mechanical properties, but expect slower travel, higher heat input, shallower penetration
  (leave slightly wider butt gaps) and more spatter [P20][P21].
- **Spatter** is proportional to coating thickness, so heavier coatings spatter more. An
  anti-spatter compound helps [P21].
- **Shielding gas: the AGA disagrees with itself.** Its 2009 guide says 100% CO2 is acceptable,
  with no advantage to costlier mixes [P20]. Its 2024 page says argon-CO2 gives a more stable
  arc and smoother welds [P21].
- **Filler:** no source required anything special for galvanized; the AGA says filler choice is
  "less critical" after galvanizing [P20]. Lincoln describes ER70S-6 as best for mill scale,
  with high deoxidizers [P35a, see source list], and notes that ER70S-6 carries more manganese
  than ER70S-3, which matters for fume compliance [P37]. A self-shielded E71T-11 recommendation
  appears only in secondary or forum sources [S5]. Lincoln sells a galvanized-specific process
  (Metalshield Z wire with the Rapid Z AC waveform on a compatible Power Wave) aimed at porosity
  [P39]; its equipment needs were not checked.
- **Silicon bronze (ERCuSi-A, AWS A5.7) braze welding.** Melts below the steel and preserves
  more coating. DC+ with argon. 50 ksi minimum tensile, against 70 ksi for ER70S-2 and ER70S-6.
  Lincoln demonstrates it with TIG; welding TIG through the zinc contaminates the tungsten
  [P36]. The MIG settings for it here come only from a secondary source [S5].
- **Porosity and fatigue:** porosity cannot always be avoided. Where welds carry fatigue load,
  oversize them. ILZRO studies found tensile, bend, impact, fracture toughness and fatigue
  properties of welds on galvanized steel equivalent to those on bare steel [P20].

**Galvanized to bare A36.** When only one member is coated, the same rules apply to that member.
No separate source.

**Coating repair after welding (ASTM A780/A780M-20)** [P24][P25][P26]:

- **Zinc-based solder:** preheat to about 600 °F (315 °C). Maximum 4 mils.
- **Zinc-rich paint:** 65 to 69% or more than 92% zinc dust in the dry film. Prepare to
  SSPC-SP10, or SP11 in the field. Apply 50% thicker than the surrounding coating, not over
  4.0 mils.
- **Metallizing:** 99.5% zinc, at least the A123 thickness for the material category. Needs
  equipment and ventilation.

A780's scope is products "fabricated prior to hot-dip galvanizing" [P26]. No source was found
that applies it formally to A653 sheet, so on drawings use it as the named practice "by
agreement". The AGA rates zinc-rich paint easiest to apply and metallizing best overall [P24].
For thin sheet with a G90 surround, 50% more than about 0.76 mil is about 1.1 mil (computed).
The AGA's separate 2.0 mil minimum for one application [P24] would govern.

## 6. Galvanic contact, painting and storage

- **Other metals:** zinc corrodes faster when coupled to most common metals. In atmospheric
  tests it ran up to 5 times the free rate in rural air and 3 times in marine air [P10].
  - In GalvInfo's table (µm/yr; rural, urban, marine): zinc alone 0.5, 2.4, 1.3; coupled to
    stainless 1.1, 1.8, 2.0; to mild steel 3.0, 3.3, 3.9; to copper 2.2, 2.0, 3.2 [P10].
  - Zinc and aluminum are "galvanically compatible" in the atmosphere. Copper is the worst case,
    even by water dripping off it [P10].
  - For stainless hardware on galvanized parts outdoors, isolating them is a common practice
    but **no isolation rule was found in these sources**.
- **Painting galvanized sheet:** the surface must be clean and "water break-free". Phosphoric
  acid or zinc phosphate pretreatment is recommended. Wood paints with oil binders peel on zinc;
  acrylics are common [P15].
  - Passivated galvanize is hard to paint, while galvanneal paints well [P6][P8].
  - Iron phosphate is common ahead of powder coating [P8].
  - For powder coating over batch-galvanized parts, see section 1.4 [P28].
- **Storage (white rust):** keep the sheet dry and use it within about two months. Store indoors,
  ideally climate-controlled; don't wrap it tightly in plastic; separate wet sheets at once.
  Outdoors, keep bundles at least 12 in off the ground, sloped, with spacers [P11].
  - Passivation reduces storage stain but does not prevent it if the sheet stays wet [P11].
  - Unpassivated galvanize darkens quickly outdoors under dew [P12].
  - Fingerprints stain bare zinc permanently; gloves or an acrylic-treated sheet prevent it
    [P12].

## 7. What we should adopt

| Topic | Adopt (proposal) | Basis |
|---|---|---|
| Material callout | `STEEL SHEET, ZINC-COATED, ASTM A653, CS TYPE B, COATING Gxx, t.tttt IN NOMINAL, THICKNESS INCLUDES COATING`; SS grade in place of CS-B where strength matters; edition year on POs | [P1][P2][P3] |
| Coating levels | One material part per coating (G60, G90 and so on) and per thickness; the coating in the part description | [P2] Table 1 note B |
| Gauge to thickness | Decimal inches on every drawing; gauge only in parentheses, as "GA GALV". A company galvanized gauge table built from the supplier's stated nominal decimals (GSG values in section 2 as a fallback). Never the stock steel table | [P4][P40][S2][S4] |
| SOLIDWORKS | One gauge table per material family ("Galv G90", "Galv G60"); thickness = coated thickness; radii and K-factor from shop test bends | [P3] 5.1; `solidworks.md` items 19 and 20 |
| Bend radius defaults | CS up to G90: inside radius at least 1t, or the smallest the tooling makes if larger (A653 allows 0t to ½t, so 1t is a margin, not a requirement). SS 33: 1½t. SS 37 and 40: 2t. Galvanneal: as large as practical | [P3] Table 6 and X1.1 |
| Plasma | Treat galvanized as zinc-bearing cutting under 1910.252(c)(6)(ii): local exhaust that meets (c)(3), confirmed by air sampling. Confirm with Hypertherm which cut chart to use for galvanized, and test how ProNest handles galvanized decimals | [P29][P32][P35] |
| Welding | Grind the zinc back 1 to 4 in each side, both faces, before fusion welding. Local exhaust at every station that welds galvanized. Silicon-bronze braze welding allowed for thin, non-structural galvanized joints where 50 ksi is enough | [P21][P29][P31][P36] |
| Repair note (drawings) | `REPAIR ALL WELDS, BURNS AND CUT EDGES WHERE SPECIFIED WITH ZINC-RICH PAINT PER ASTM A780/A780M (65-69% OR >92% ZINC IN DRY FILM), 2.0 MIL MIN DRY FILM` (proposal; confirm the method the shop uses) | [P24][P25][P26] |
| Storage | Indoors, dry, first in first out, gloves for exposed finished parts | [P11][P12] |
| Paint or powder | Order not-chemically-treated, or phosphatized, sheet for parts to be painted, or tell the coater the sheet is passivated | [P8] |

**Questions for the owner.**

1. Which coating designations are bought today (G30, G40, G60, G90, G115 or heavier), and for
   which parts? Is any of it galvanneal ("paint-grip"), electrogalvanized or Galvalume?
2. Which gauges, and does the supplier invoice in galvanized-gauge decimals, bare-gauge decimals,
   or a minimum thickness? A sample mill certificate or coil tag per supplier would settle it.
3. Who are the suppliers, and do certificates come with each shipment?
4. Is the sheet bought chemically treated (passivated), oiled, or both? Is any of it painted or
   powder coated afterwards, and by whom?
5. Is any steel commercial (CS) as opposed to structural (SS grade), and do any parts rely on a
   minimum yield strength?
6. How are welds on galvanized repaired today: cold-galv spray, zinc-rich paint, nothing? Which
   product, and to what thickness?
7. What fume extraction is on each plasma table (downdraft cfm, water, filters) and at the
   welding stations? Has air sampling been done for zinc oxide?
8. Is anything sent out for batch galvanizing (A123) after fabrication? If so, note the 22-gage
   minimum and the distortion risk, and drop the pre-galvanized callout for those parts.
9. Do the press brake's test bends exist per gauge? Those give the K-factor for the gauge tables.

---

## Sources

All read 2026-12-04.

**Standards, regulation and makers' data (primary)**

| ID | Source | URL |
|---|---|---|
| P1 | ASTM catalog, A653/A653M-25a (scope; "Last Updated: Dec 05, 2025"); BSI listing for -23 (withdrawn 2025-10-09) | https://store.astm.org/a0653_a0653m-25a.html · https://knowledge.bsigroup.com/products/standard-specification-for-steel-sheet-zinc-coated-galvanized-or-zinc-iron-alloy-coated-galvannealed-by-the-hot-dip-process-2 |
| P2 | ANSI Webstore free preview, ASTM A653/A653M-11, Table 1 and footnotes (historical edition) | https://webstore.ansi.org/standards/astm/astma653a653m11 |
| P3 | **Unofficial supplier-hosted copy** of ASTM A653/A653M-05 (ordering information 5.1 and 5.2, definitions, 8.3 coating bend test, Table 6, X1.1), consistent with a 2000-edition copy. Superseded; treat as secondary | https://www.tjxysteel.com/download/ASTM-A653.pdf · https://www.cosasteel.com/wp-content/uploads/2020/11/astm-a653_.pdf |
| P4 | GalvInfoNote 1.1, Rev 4.0, Dec 2020, Understanding Coating Weight Designations | https://www.galvinfo.com/wp-content/uploads/sites/8/2021/01/GalvInfoNote-1-1-Rev-4-0.pdf |
| P5 | GalvInfoNote 1.10, Rev 1.1, Dec 2017, Useful Galvanized Sheet Metrics (coating factors) | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_10.pdf |
| P6 | GalvInfoNote 1.3, Rev 1.4, Sep 2018, Galvanneal: Differences from Galvanize | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_3.pdf |
| P7 | GalvInfoNote 2.6, Rev 2.1, Dec 2017, The Spangle on Hot-Dip Galvanized Steel Sheet | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_2_6.pdf |
| P8 | G. W. Dallin (GalvInfo), Control and Treatment of Hot-Dip Galvanize Surfaces, 2005 | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/SurfaceTreatments_Galv_Assoc_2005.pdf |
| P9 | G. W. Dallin (GalvInfo), Galvanizing 2022 | https://www.galvinfo.com/wp-content/uploads/sites/8/2022/01/Galvanizing-2022.pdf |
| P10 | GalvInfoNote 3.6, Rev 1.1, Dec 2017, Galvanic/Bimetallic Corrosion | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote-3-6.pdf |
| P11 | GalvInfoNote 6.1, Rev 1.0, Dec 2017, Shipping and Storing | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote-6-1.pdf |
| P12 | GalvInfoNote 6.3, Rev 1.0, Dec 2017, Manufacturing Products | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote-6-3.pdf |
| P13 | GalvInfoNote 1.6, Rev 1.2, Dec 2017, Selecting Coating Thickness | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_6.pdf |
| P14 | GalvInfoNote 1.4, Rev 1.2, Dec 2017, 55% Al-Zn Coated Sheet | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_4.pdf |
| P15 | GalvInfoNote 2.11, Preparing Galvanize for Field Painting (read in search extract) | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_2_11.pdf |
| P16 | U.S. Steel technical bulletin, ASTM Coating Weight Designation of Coated Sheet Steel for Construction (undated) | https://www.ussteel.com/documents/40705/43746/ASTM+Coating+Weight+Designations+of+Coated+Sheet+St.pdf |
| P17 | Cleveland-Cliffs, Hot-Dip Galvanized Steel product data (CS-B and FS-B carbon, surfaces, coating list) | https://www.clevelandcliffs.com/_assets/_58665102d99290596ab89de0cd093188/clevelandcliffs/db/1190/10478/file/CLF_ProductData_HotDipGalvanized_92024.pdf |
| P18 | Cleveland-Cliffs, Electrogalvanized Steel product data, January 2022 | https://www.clevelandcliffs.com/_assets/_02dfac7ae7cfce5c3a98a8b24db46cee/clevelandcliffs/db/1190/10475/file/CLF_ProductData_ElectrogalvanizedSteel_12022.pdf |
| P19 | Metals Service Center Institute, Electro-Galvanized Steel Part 3 (A879 table) | https://www.msci.org/topic/electro-galvanized-steel-part-3/ |
| P20 | American Galvanizers Association, Welding and Hot-Dip Galvanizing, 2009 | https://galvanizeit.org/uploads/publications/Welding_and_Hot-Dip_Galvanizing.pdf |
| P21 | AGA, Welding Galvanized Steel (last updated May 2024) | https://galvanizeit.org/design-and-fabrication/fabrication-considerations/welding/welding-galvanized-steel |
| P22 | AGA and GalvInfo, General Hot-Dip Galvanizing vs. Continuous Sheet Galvanizing (undated) | https://galvanizeit.org/uploads/publications/Hot-Dip_Galvanizing_vs_Continuous_Sheet_Galvanizing.pdf |
| P23 | AGA knowledge base, ASTM A123 and G90 Specifications, 2013 | https://galvanizeit.org/knowledgebase/article/astm-a123-and-g90-specifications |
| P24 | AGA, Repairing HDG Steel (last updated October 2023); Zinc-Rich Paint (inspection course) | https://galvanizeit.org/specification-and-inspection/repairing-hdg-steel · https://galvanizeit.org/inspection-course/repair/zinc-rich-paint |
| P25 | AGA knowledge base, ASTM A780 Zinc Dust in Paint, 2010 | https://galvanizeit.org/knowledgebase/article/astm-a780-zinc-dust-in-paint |
| P26 | ASTM catalog, A780/A780M-20 (scope); work item WK97721 | https://store.astm.org/a0780_a0780m-20.html · https://www.astm.org/membership-participation/technical-committees/workitems/workitem-wk97721 |
| P27 | ASTM catalog, A123/A123M-24 (scope 1.3: excludes continuous sheet and under 22 gage) | https://store.astm.org/a0123%5Fa0123m-24.html |
| P28 | AGA, Difference Between ASTM D6386 and D7803 (2012); Properly Specifying Powder Coatings Over Galvanized Steel (2026-09-18) | https://galvanizeit.org/knowledgebase/article/difference-between-astm-d6386-and-astm-d7803 · https://galvanizeit.org/about-aga/news/article/proper-powder-coating-specification-over-hdg |
| P29 | OSHA 29 CFR 1910.252, Welding, Cutting and Brazing: general requirements ((c)(2), (c)(3), (c)(4), (c)(6)) | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.252 |
| P30 | NIOSH Pocket Guide, Zinc oxide (REL, PEL, symptoms) | https://www.cdc.gov/niosh/npg/npgd0675.html |
| P31 | ANSI Z49.1:2021, Safety in Welding, Cutting, and Allied Processes (AWS free PDF; catalog page) | https://pubs.aws.org/content/free_downloads/AWS-Z49-2021.pdf · https://pubs.aws.org/p/2072/z4912021-safety-in-welding-cutting-and-allied-processes |
| P32 | Hypertherm, Safety and Compliance Manual 806690, Rev 9, July 2023 (toxic fumes) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104686 |
| P33 | Hypertherm, Understanding Plasma Attributes | https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/ |
| P34 | Hypertherm blog, Water or downdraft fume control, 2018-12-19 | https://www.hypertherm.com/resources/more-resources/blogs/fume-control/ |
| P35 | Hypertherm cut charts (HYP117416, mild steel air/air 50 A rows); How to improve plasma cut quality (HYP105860) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP117416 · https://xnet.hypertherm.com/Xnet/library/download/?file=HYP105860 |
| P35a | Lincoln Electric, Gas Metal Arc Welding Guide (ER70S-6 description) | https://ch-delivery.lincolnelectric.com/api/public/content/3966f03d7d874608a20d73baf0795626?v=f6ebcd4e |
| P36 | Lincoln Electric, Arc Magazine, Master Class (silicon bronze), 2016-07-01 | https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Arc-Magazine/Issues/2016-Summer_Issue-Landing-Page/Magazine-Article---Summer16---Master-Class |
| P37 | Lincoln Electric, Controlling Welding Fumes | https://www.lincolnelectric.com/en/welding-and-cutting-resource-center/process-and-theory/controlling-welding-fumes |
| P38 | Lincoln Electric, Arc Welding Safety Guide | https://ch-delivery.lincolnelectric.com/api/public/content/ArcWeldingSafety?v=a4cf115e |
| P39 | Lincoln Electric, Rapid Z Galvanized Welding process guide TE12.022, 08/16 | https://ch-delivery.lincolnelectric.com/api/public/content/f2cfb28efbf449f5b04b332046a40213?v=d5d45786 |
| P40 | Bureau of Standards Circular 391, Standard Thicknesses, Weights, and Tolerances of Sheet Metal, 1931 | https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular391.pdf |
| P41 | EN 10346:2026 preview (SIST/iTeh): scope, designation, ordering example | https://cdn.standards.iteh.ai/sist-preview/sist/sist-en-10346-2026/51f53cadc4f04b1b9c72f6bbd0cd66fc/sist-en-10346-2026.pdf |
| P42 | BS EN 10346:2026 catalog (published 2026-10-15; replaces 2015) | https://www.buystandardsonline.co.uk/acatalog/BS_EN_10346_2026.html |
| P43 | ArcelorMittal Industry catalog E20, Hot dip galvanised steels (last update 2026-02-03) | https://industry.arcelormittal.com/catalogue/E20/EN |
| P44 | ASTM catalog, A879/A879M-12(2017) (scope) | https://www.astm.org/a0879_a0879m-12r17.html |

**Secondary sources**

| ID | Source | URL |
|---|---|---|
| S1 | Continental Steel & Tube, Gauge and Weight Chart (2016) | https://www.continentalsteel.com/wp-content/uploads/continental-steel-gauge-and-weight-chart-tabloid-1.pdf |
| S2 | Arlington Metals, galvanized gauge chart | https://arlingtonmetals.com/wp-content/uploads/2021/05/galvanized.pdf |
| S3 | Metal Master Sales, Sheet Metal Gauge Chart, Rev. 2026-06 (galvanized column contradicts P4 and P40; do not use) | https://www.metalmaster.com/sheet-metal-gauge-chart.pdf |
| S4 | CADimensions, How do I create gauge tables in SOLIDWORKS? | https://knowledge.cadimensions.com/knowledge/how-do-i-create-gauge-tables-in-solidworks |
| S5 | Welders Supply, Galvanized Steel Welding Settings, 2025-09-15 (MIG, flux-core and Si-bronze numbers; unverified) | https://welders-supply.com/welding-materials/galvanized-steel/galvanized-steel-welding-settings/ |
| S6 | Superior Steel Supply, Steel Gauge Charts (galvanized nominal and range) | https://superiorsteelsupply.us/steel-gauge-chart/ |
| S7 | Web-search summary of Nippon Steel and JFE tables for JIS G 3302 Z27, and the ANSI/JSA preview of JIS G 3302:2019 (table not seen) | https://webstore.ansi.org/preview-pages/JIS/preview_jis_g_03302_000_000_2019_e_ed10_ch.pdf |

**Not reached:**

- Dassault SOLIDWORKS help pages: "Access Denied" or 403 for automated reads on 2026-12-04.
- The CSSBI Steel Sheet Facts 10 gauge fact sheet (503).
- ASTM A924 and AWS D19.0 texts (paid).
- Miller and ESAB galvanized guidance: only forum posts were found, and they were not used.
