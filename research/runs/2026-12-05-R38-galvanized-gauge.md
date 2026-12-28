# Verification: R38 galvanized sheet gauge (2026-12-05)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US maker of replacement screen media on galvanized sheet gauge, thickness, tolerance and bend radius for a SOLIDWORKS gauge table. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33 to R37, and "the
fabricator" in the text is the reader. The table the text names is filed as `2026-12-05-R38-galvanized-gauge-table.csv`. The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| Galvanized sheet gauge is the 1893 bare weight plus 2.5 oz/ft², "regardless of the weight of coating" | verified | [NBS Circular 391 (1931)](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular391.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Galvanized sheet gauge, tolerance and bend data for a SOLIDWORKS gauge table (R38)

Research for a fabricator's CAD and shop standards, 8 to 30 gauge, focused on 16, 18, 20 and 22
gauge. Every source was read on 2026-12-05; IDs in brackets point to the Sources list, which gives
each URL. `[S]` marks a secondary source, and "(inference)" or "computed" marks a value this report
worked out, with the working shown. The companion table is
`2026-12-05-R38-galvanized-gauge-table.csv`, beside this file.

This builds on R33 and does not repeat it: `2026-12-04-R33-galvanized-sheet.md` §1.2 (coating
designations), §2 (gauge against thickness) and §3 (forming), and
`2026-12-04-R33-solidworks-2026.md` decisions 19 and 20 (one gauge table per material, K-factor
from test bends). R33 found 16 ga galvanized = 0.0635 in against 0.0598 in bare; this report
confirms that from the 1931 federal source and extends it to every gauge from 8 to 30.

## Summary

1. **Galvanized Sheet Gauge (GSG) is a weight gauge, and its decimals come out exactly as weight
   ÷ 41.82 lb/ft² per inch.** The Bureau of Standards' Circular 391 (1931) defines each galvanized
   gauge as the 1893 US Standard Gage weight plus 2.5 oz/ft², "regardless of the weight of coating",
   and lists the weights for 8 to 34 gauge [P1]. Dividing those weights by the Manufacturers'
   Standard Gauge (MSG) basis of 41.82 lb/ft² per inch [S1][S2] reproduces the published galvanized
   decimals to four places, for example **16 ga = 2.656 ÷ 41.82 = 0.0635 in**, against 0.0598 in
   bare (computed). GalvInfo states the same rule as MSG plus 0.0037 in [P2].
2. **The focus gauges, galvanized against bare (computed from [P1]):** 16 ga 0.0635 / 0.0598,
   18 ga 0.0516 / 0.0478, 20 ga 0.0396 / 0.0359, 22 ga 0.0336 / 0.0299 in. Every gauge differs by
   0.0037 in, because the 2.5 oz/ft² allowance is the same at every gauge [P1].
3. **The gauge allowance is a historical coating, not today's.** 2.5 oz/ft² total is heavier than
   G235. A modern G90 coating adds about 0.0016 in in total, G60 about 0.0011 and G30 about 0.0006
   [P3]. So a sheet sold at the GSG decimal with G90 carries about 0.0021 in more steel than the
   bare gauge (16 ga: 0.0619 in of steel under the zinc, computed). A653 and A924 say the ordered
   thickness **includes the coating** [P4][P5].
4. **Mills sell decimals, not gauges.** Nucor publishes no gauge chart and sells "nominal or
   minimum decimal thickness" [P6]. U.S. Steel's galvanized is "typically ordered to a minimum
   thickness" [P7]; Wheeling-Nippon accepts minimum or nominal [P8]. Steel Dynamics (SDI) Butler
   produces "to coated min thickness" and aims 0.0025 in over the minimum at 16 ga [P9]. The gauge
   table should hold the decimal the supplier certifies, which may not be the GSG figure.
5. **Thickness tolerance: the A924 table values need the standard; one mill's own figures are
   public.** Since 2009 the 1 in edge-distance table is A924's default and the older 3/8 in table is
   a supplementary requirement [P10][P5]. Nucor refers buyers to A924 [P11]. SDI Butler's own
   tolerances, for cold-rolled-base galvanized up to 0.071 in, are **±0.003 in at 16 ga galv,
   ±0.0025 at 18 ga, ±0.002 at 20 and 22 ga** when ordered nominal, and twice that, all over, when
   ordered minimum [P9].
6. **Minimum bend radii.** A653's coating bend test (180°, no flaking) needs an inside **diameter**
   of 0t for CS and FS at G60 and lighter at any thickness, and at G90 and G115 through 0.079 in,
   rising to 1t over 0.079 in. Heavier coatings need 1t to 3t [R33 §3]; halve those for a radius.
   For a 90° brake bend, A653's suggested minimum inside radii govern structural grades: SS 33
   1½t, SS 37 and SS 40 2t, nothing given for SS 50 and 80 [R33 §3]. **Both tables were read by
   R33 from an unofficial copy of the 2005 edition, and no official copy was found today**: confirm
   them against A653-25a before they become a shop standard.
7. **None of the five producers publishes a bend-radius table for galvanized sheet** in the
   documents read [P6][P7][P8][P9][P12]. GalvInfo says lead-free galvanize "will not even crack on
   the outside of a 'zero T' bend" [P3]. For parts **galvanized after fabrication**, the American
   Galvanizers Association (AGA) cites ASTM A143's minimum bend radius of **3t**, or a stress
   relief at 1,100 °F for one hour per inch [P13], and adds that steel under 1/8 in thick is unlikely
   to suffer strain-age embrittlement [P14].
8. **SOLIDWORKS gauge tables are Excel files in `install_dir\lang\<language>\Sheet Metal Gauge
   Tables`.** A simple table holds one K-factor and the units at the top, then gauge, thickness and
   semicolon-separated radii, with thickness and radii in ascending order [P15]. A combined
   gauge/bend table sets a K-factor, bend allowance or bend deduction per thickness, radius and
   angle [P16]. The shipped steel sample uses bare MSG values (10 ga = 0.1345 in) [S3]; no shipped
   galvanized table was found.
9. **K-factor:** SOLIDWORKS computes BA = π(R + KT)·A/180 [P17]. No source gives a galvanized
   value. Starting points are 0.4468, the average for an inside radius equal to the thickness
   (The Fabricator, from Machinery's Handbook) [S4], and 0.5 where nothing else is known (SOLIDWORKS
   blog) [S5]. The value belongs to the fabricator's brake and tooling, so measure it with test
   bends, per gauge, and keep it in the table.
10. **Model at the galvanized thickness.** For a 16 ga part with outside dimensions, modeling it
    at 0.0598 in instead of 0.0635 in makes each 90° bend's flat about 0.005 in long (computed,
    R = 0.0635 in, K = 0.44), or about 0.020 in on a four-bend part.

---

## 1. Gauge against decimal thickness

### 1.1 Where the numbers come from

| Quantity | Basis | Source |
|---|---|---|
| US Standard Gage (1893) | A weight gauge in oz/ft², set by Act of Congress. The thickness it printed assumed wrought iron at 40 lb/ft² per inch | [P1] |
| Galvanized Sheet Gauge | 1893 weight **plus 2.5 oz/ft²** for each gauge number, "a weight gage for finished sheet regardless of the weight of coating". Table 7 lists weights for gauges 8 to 34 | [P1] |
| Manufacturers' Standard Gauge (bare carbon sheet) | 1893 weight ÷ 41.82 lb/ft² per inch | A service center [S1], and AISI as quoted by a door makers' association [S2] |
| GSG decimal | Table 7 weight ÷ 41.82 (computed). Equals MSG + 0.0037 in, the 2.5 oz allowance expressed as steel | Computed; GalvInfo states the 0.0037 rule [P2] |

The Circular itself states steel as 40.80 lb/ft² per inch, not 41.82 [P1]. The 41.82 basis comes
from industry (AISI) practice [S1][S2]; it is the figure that reproduces both the bare and the
galvanized decimals in use today (computed check: 13 ga bare is 3.75 lb ÷ 41.82 = 0.0897 in, and
the method reproduces every galvanized value in R33 §2's service-center table, 8 to 28 ga).

GalvInfo adds the history: GSG carried "a relatively thick zinc coating of 1.25 oz/ft² on each
surface" from hand-dipped sheet; that coating "has not existed since the late 1950s", and gauge
numbers "were never regulated and did not refer to only one thickness" [P2].

### 1.2 The focus gauges

| Gauge | Galv. weight, lb/ft² [P1] | GSG galv., in (computed) | MSG bare, in (computed) | Steel under G60 (−0.0011), in | Steel under G90 (−0.0016), in |
|---|---|---|---|---|---|
| **16** | 2.656 | **0.0635** | 0.0598 | 0.0624 | 0.0619 |
| **18** | 2.156 | **0.0516** | 0.0478 | 0.0505 | 0.0500 |
| **20** | 1.656 | **0.0396** | 0.0359 | 0.0385 | 0.0380 |
| **22** | 1.406 | **0.0336** | 0.0299 | 0.0325 | 0.0320 |

The last two columns subtract GalvInfo's typical total coating thickness for G60 and G90 [P3]
(computed). They show that galvanized sheet sold at the GSG decimal is not bare-gauge steel with
zinc on it: at G90 the steel is about 0.002 in thicker than the bare gauge. All 23 gauges from 8 to
30 are in the CSV.

### 1.3 How the mills sell it

| Producer | What it says | Source |
|---|---|---|
| Nucor | No gauge chart; "we focus on the specific nominal or minimum decimal thickness of the sheet, not the gauge" | [P6] |
| U.S. Steel | Galvanized "(produced to ASTM A653 and A924) is sold on an actual weight basis and typically ordered to a minimum thickness"; its price book pairs each minimum with a nominal about 0.001 to 0.002 in higher (for example minimum 0.060 with nominal 0.062) | [P7] |
| Wheeling-Nippon | Orders "accepted to either a minimum or a nominal decimal thickness only"; "the thickness of the steel includes both the base steel and the coating" | [P8] |
| Steel Dynamics, Butler | "SDI produces to coated min thickness, not base metal thickness"; aim over minimum +0.0025 in for 0.0586 to 0.071 in | [P9] |
| ASTM A924 | Sheet "is produced to thickness requirements expressed to 0.001 in. … The thickness is the total of the base steel and the coating" (1.8) | [P5] |

**Availability of the heavy gauges (inference from capability lists).** 8 ga galvanized (0.1681
in) is above Cleveland-Cliffs' 0.134 in [P12], Wheeling-Nippon's 0.130 in [P8] and SDI's 0.160 in
hot-rolled-base maximum [P18]. ArcelorMittal's North American lines list 0.168 in [P19]. Gauges
over about 0.071 in come from hot-rolled-base galvanizing lines [P9][P18].

## 2. Coating designations G30 to G210 and their thickness

From ASTM's own catalog page for A653/A653M-09, Table 1 [P4]. The A653-25a page does not show the
table [P20], so the current edition was not checked. Thicknesses are **computed** with
Cleveland-Cliffs' factor, 1 oz/ft² = 0.0017 in [P12].

| Designation | SI pair | TST min., both sides, oz/ft² | TST min., one side, oz/ft² | Even split per side, mil (computed) | One-side minimum, mil (computed) | Typical produced, both sides, in [P3] |
|---|---|---|---|---|---|---|
| G30 | Z90 | 0.30 | 0.10 | 0.26 | 0.17 | 0.0006 |
| G40 | Z120 | 0.40 | 0.12 | 0.34 | 0.20 | — |
| G60 | Z180 | 0.60 | 0.20 | 0.51 | 0.34 | 0.0011 |
| **G90** | Z275 | **0.90** | 0.32 | **0.77** | 0.54 | **0.0016** |
| G100 | Z305 | 1.00 | 0.36 | 0.85 | 0.61 | — |
| G115 | Z350 | 1.15 | 0.40 | 0.98 | 0.68 | — |
| G140 | Z450 | 1.40 | 0.48 | 1.19 | 0.82 | — |
| G165 | Z500 | 1.65 | 0.56 | 1.40 | 0.95 | — |
| G185 | Z550 | 1.85 | 0.64 | 1.57 | 1.09 | 0.0036 |
| G210 | Z600 | 2.10 | 0.72 | 1.79 | 1.22 | — |

- Table 1's footnote A: the coating "is not always evenly divided between the two surfaces", but
  the one-side triple-spot minimum is at least 40% of the single-spot requirement [P4].
- GalvInfo: a G90 coating "contributes about 1.6 mils (0.0016 inches …)" in total, about 0.0008 in
  a side [P2]; produced G90 averages 0.96 oz/ft² [P3].
- **Availability.** SDI Butler lists G30 to G115 as standard, with G140 to G235 "on
  accumulation" [P9]. Wheeling-Nippon lists G30 to G185 [P8]. U.S. Steel prices G30 to G210 [P7].
  Nucor's reference guide lists coating ranges by mill, topping out between G100 and G235 [P21].
  GalvInfo says the heavy designations "are generally not available on thinner gauge sheet" [P2].

## 3. Thickness tolerance (ASTM A924)

- **Which table applies.** In November 2009 ASTM made the **1 in [25 mm] edge-distance** thickness
  tables the default in A924, and moved the 3/8 in [10 mm] tables to Supplementary Requirement S1
  [P10]. The A924-22 preview confirms that 9.2 puts the 3/8 in tables in S1 and that A653 says how
  to invoke them [P5]. ASTM expected the change to end requests for "one-half ASTM thickness
  tolerance" [P10]; GalvInfo explains that producers had sold to half-ASTM tolerances for years
  [P22].
- **The table values were not found in an official source.** A924's tables sit beyond the free
  preview [P5], and the full current edition is A924/A924M-26 [P23]. Nucor's price book says
  "Reference ASTM A924 (current revision) for ASTM's Thickness Tolerance tables" [P11]. The values
  need the standard.
- **Measuring.** Hand micrometers follow ASTM A1073/A1073M (A924-22 9.3) [P5].
- **One mill's own tolerances** (SDI Butler, cold-rolled-base galvanized, coated thickness) [P9]:

| Ordered thickness, in | Ordered nominal | Ordered minimum | Aim over minimum |
|---|---|---|---|
| Nominal 0.015–0.023; minimum 0.014–0.0215 | ±0.0015 | −0 / +0.003 | +0.0006 |
| Nominal 0.0231–0.043; minimum 0.0216–0.042 | ±0.002 | −0 / +0.004 | +0.001 to +0.0015 |
| Nominal 0.0431–0.061; minimum 0.0421–0.0585 | ±0.0025 | −0 / +0.005 | +0.002 |
| Nominal 0.0611–0.070; minimum 0.0586–0.071 | ±0.003 | −0 / +0.006 | +0.0025 |

So at the focus gauges (computed by mapping [P9] to the GSG decimals): **16 ga galv ±0.003 in,
18 ga ±0.0025, 20 and 22 ga ±0.002** nominal, doubled all-over when ordered minimum. Heavier gauges
(14 ga galv and up) are outside this sheet; use A924 or the mill's figure. Wheeling-Nippon quotes
tighter-than-ASTM tolerances only "on the basis of ability to produce" [P8].

## 4. Minimum inside bend radius

### 4.1 A653's coating bend test, as a radius

The test bends a coupon through 180° with no flaking on the outside, ignoring 0.25 in at the
edges; the table gives the inside **diameter** as a multiple of the coupon's (coated) thickness
[R33 §3]. Halved to a radius (computed):

| Coating | CS, FS, DDS, EDDS through 0.039 in (22 ga galv and lighter) | Over 0.039 through 0.079 in (14 to 20 ga galv) | Over 0.079 in (13 ga galv and heavier) |
|---|---|---|---|
| G01 to G60 | 0 | 0 | 0 |
| G90, G115 | 0 | 0 | **½t** |
| G140 | ½t | ½t | 1t |
| G165, G185, G210 | 1t | 1t | 1t |
| G235 | 1t | 1½t | 1½t |

Structural grades in the same table: SS 33 ¾t (1t from G140 up), SS 37 1t, SS 40 1¼t, all coatings
up to G210; SS 50 and SS 80 are "not subject to bend test requirements" [R33 §3].

- **Basis and caveat.** R33 transcribed these from unofficial copies of the 2000 and 2005
  editions. Today's search found the same values only on unofficial or trader copies, which this
  report does not use or link. Treat the table as unconfirmed until it is checked against
  A653/A653M-25a [P20].
- 20 ga galv (0.0396 in) sits on the 0.039 in boundary; for CS up to G115 the answer is 0t either
  way.
- Galvanneal (A and ZF coatings) has no coating bend test [R33 §1.3, §3].
- ASTM now publishes a separate method for this kind of test, **A1122/A1122M-22**, which bends
  coupons 180° around progressively more thicknesses (a t-bend rating) and leaves the limits to
  the product specification [P24]. Whether A653-25a now cites it was not checked.

### 4.2 A653's suggested radii for 90° shop bends

A653's Appendix X1 lists suggested minimum inside radii for 90° cold bending, assuming
"hard way" bends (bend axis parallel to rolling) [R33 §3]:

| Grade | Suggested minimum inside radius |
|---|---|
| SS 33 | 1½t |
| SS 37, SS 40 | 2t |
| SS 50 (all classes), SS 80 | not applicable (none given) |

The footnote warns that "bending capability may be limited by coating designation" [R33 §3]. For
SS grades these radii are larger than the coating-bend radii, so they govern. CS and FS have no X1
value; the coating bend test is the only A653 limit for them. Cleveland-Cliffs adds that its CS
Type B "can be bent flat on itself without cracking" in any direction [P12].

### 4.3 Producers and galvanizers

| Source | What it says on bending | Ref. |
|---|---|---|
| Nucor, U.S. Steel, Wheeling-Nippon, SDI, Cleveland-Cliffs | No galvanized bend-radius table in the documents read. U.S. Steel: galvanized "is easily brake-formed, roll-formed or stamped" | [P6][P7][P8][P9][P12][P25] |
| GalvInfo (International Zinc Association program) | Lead-free galvanize "will not even crack on the outside of a 'zero T' bend". Appliance makers form "bend radii as tight as zero t" with modified tooling and light, uniform coatings | [P3] |
| AGA, bending **before** batch galvanizing | ASTM A143 recommends a minimum bend radius of **3 times the section thickness**; tighter bends need stress relief at 1,100 °F for one hour per inch before galvanizing | [P13] |
| AGA, cold work | "Cold-worked steels less than 1/8" (3 mm) thick subsequently galvanized are unlikely to experience strain-age embrittlement" | [P14] |
| AGA, bending **after** galvanizing | Keep bend diameters as large as possible; cracking or crazing of the coating at a bend is normal and is repaired by A780 | [P26] |

Two limits bound the after-fabrication route: A123 does not cover continuous-line sheet or steel
thinner than 22 gauge [R33 §1.5]. So 3t matters for 8 to 11 ga parts sent out for batch
galvanizing (1/8 in and over, [P14]), and is a cautious default below that (inference).

### 4.4 What radius the brake will actually form

Air bending floats the radius at a share of the die opening: 15 to 17% for 60 ksi cold-rolled mild
steel, scaled by tensile strength [S6]. Cleveland-Cliffs' typical CS Type B tensile strength is
53 ksi [P12], which would give about 14% (computed). The CSV gives the V-die opening that floats a
1t radius at 16% (IR ÷ 0.16), for example **0.40 in for 16 ga galv** (computed); treat it as a
starting point for test bends, not a tooling choice.

## 5. Building the SOLIDWORKS gauge table

### 5.1 What SOLIDWORKS documents

| Item | Detail | Source |
|---|---|---|
| Types | **Simple**: "K-Factor, gauge values, gauge thicknesses, and available radii". **Gauge table/bend table combination**: bend allowance or deduction per gauge | [P15] |
| Combined table | "Associate a bend allowance, bend radius, or k-factor with any combination of thickness, bend radius, and material"; for each gauge, a range of radii and angles | [P16] |
| Where the samples are | `install_dir\lang\<language>\Sheet Metal Gauge Tables` (gauge tables) and `…\Sheetmetal Bend Tables\kfactor base bend table.xls` (K-factor bend table) | [P15][P17] |
| Format rules | Semicolon between values; **thickness and radii in ascending order** | [P15] |
| Overrides | K-factor, bend allowance and deduction can be changed per feature or per bend ("Custom Bend Allowance") | [P15] |
| One table per part | "Only one gauge table is allowed per multibody sheet metal part", set by the first body | [P27] |
| K-factor | BA = π(R + KT)·A/180, K = t/T; a gauge table can supply a material default K-factor | [P17] |
| Bend deduction | Measured from the virtual sharp; BD = 2 × outside setback − BA | [P28] |

Reseller detail on the sample file [S]: the stock `sample table - steel - english units.xlsx`
lists **bare MSG thicknesses (10 ga = 0.1345 in)**; the K-factor and units sit in the top-left
cells; the yellow header row must not be edited; radii go in one cell separated by "; " [S3]. The
"gauge thickness" header must keep its wording, and a blank row ends the list [S7]. SOLIDWORKS
ships two sample gauge tables, aluminum metric and steel inch [S8]. Since 2019 a material in the
materials database can carry its sheet metal table, so choosing the material picks the table
[P29].

### 5.2 Recommended structure for the fabricator

1. **One file per material and coating family**, for example `Galv G90 CS-B inch.xlsx` and
   `Galv G60 CS-B inch.xlsx`, as R33 proposed [R33 §7]. Copy the steel sample with Save As; never
   edit the read-only original.
2. **Thickness = the decimal the supplier certifies**, coated. Use the GSG value from the CSV only
   until the supplier's nominal is known (Summary item 4).
3. **Rows in ascending thickness**, which is descending gauge number: 22, 20, 18, 16 and so on.
   Keep plain gauge numbers as the sample does; whether text labels such as "16 GA GALV" work was
   not tested.
4. **Radii = what the brake forms**, from test bends, never below the A653 limit for the coating
   (Section 4.1) or, for SS grades, the X1 suggestion (Section 4.2).
5. **K-factor.** A simple table carries one K-factor for the whole file. To vary it by gauge or
   radius, use the combined gauge/bend table with K-factor as its type [P15][P16].
6. **Link the table to the material** in the materials database so the material choice selects it
   [P29], and keep the table names in step with ProNest material names and Epicor parts
   (R33 solidworks decisions 18 and 19).

An illustrative simple-table body (values from the CSV; radii are placeholders to be replaced by
test-bend results):

```
K-Factor: 0.44        Units: inches
Gauge No. | Gauge Thickness | Available bend radius
22        | 0.0336          | 0.034; 0.047; 0.063
20        | 0.0396          | 0.040; 0.063
18        | 0.0516          | 0.052; 0.063; 0.078
16        | 0.0635          | 0.064; 0.078; 0.094
```

Keep the sample's own header text exactly; the labels above stand in for it.

### 5.3 K-factor guidance

| Source | Value or rule | Status |
|---|---|---|
| SOLIDWORKS help | Defines K and BA; gives no recommended value | [P17] |
| SOLIDWORKS blog (written by a reseller) | "If you are not sure what to use, I would suggest using kfactor at 0.5", or subtract 2 thicknesses per 90° bend | [S5] |
| The Fabricator (S. Benson), citing Machinery's Handbook | 0.4468 is the average for an inside radius equal to the thickness; a generic chart runs from 0.50 down to 0.33; bottoming raises K by about 15% against air forming in one study | [S4] |
| Machinery's Handbook 90° bench-bend formulas, as tabulated by a third party | Soft steel L = 0.64T + 1.57R (K about 0.41); cold-rolled steel 0.71T + 1.57R (K about 0.45) | [S9] |
| Galvanized-specific K-factor | Not found anywhere | — |

The zinc is about 0.001 in a side or less at G90 and below [P3], so it should not move the neutral axis
measurably; the steel sets K (inference). The CSV uses **0.44 as a starting value** for an air bend
near 1t and 0.50 for 3t and over, both to be replaced by measured values.

**Measuring it.** Bend a strip of known flat length 90° on the production tooling, measure both
outside legs, and solve BD = (leg 1 + leg 2) − flat, then BA = 2 × (T + R) − BD and K = (BA ÷
(π/2) − R) ÷ T [P17][P28] (computed rearrangement). Do it per gauge, per coating family and per die,
because the floated radius follows the die opening [S6].

**Why the galvanized thickness matters (computed).** For 16 ga, R = 0.0635 in, K = 0.44, 90°:
BD = 0.1104 in at T = 0.0635 and 0.1055 in at T = 0.0598. A part with outside dimensions modeled at
the bare thickness gets a flat about **0.005 in too long per bend**.

## 6. The CSV

`galvanized-gauge-table.csv`, one row per gauge from 8 to 30, focus gauges flagged. Columns:

- galvanized weight [P1]; GSG and MSG decimals and their difference (computed from [P1] and the
  41.82 basis [S1][S2]); steel under G60 and G90 (computed from [P3]);
- SDI Butler tolerance, nominal and minimum ordering [P9], or "A924 (needs the standard)";
- A653 coating-bend thickness class and the minimum inside radius for CS/FS by coating group, in
  multiples of t [R33 §3, unconfirmed against -25a];
- A653 X1 radii for SS 33, 37 and 40 [R33 §3]; 3t for parts galvanized after fabrication [P13];
- suggested radii (1t CS up to G90, 1½t SS 33, 2t SS 37 and 40), rounded up to 0.001 in (proposal);
- the V-die opening for a 1t air bend at 16% [S6] (computed);
- K-factor starting values [S4][S5] (inference) and notes.

## What this means for the fabricator

1. **Build the galvanized gauge table from decimals, not gauge names.** For the focus gauges the
   fallback values are 0.0635, 0.0516, 0.0396 and 0.0336 in; replace each with the nominal the
   supplier certifies. Ask each supplier whether it orders and certifies to minimum or nominal
   thickness, because a minimum order runs about 0.002 to 0.003 in heavy on average [P9].
2. **Never use the stock SOLIDWORKS steel table for galvanized parts.** It holds bare MSG values
   [S3]; every galvanized part modeled from it is 0.0037 in thin at every gauge, and its flats run
   about 0.005 in long per 90° bend (computed, Section 5.3).
3. **One table per coating family,** because the minimum radius depends on the coating: at 16 ga
   CS, G60 and G90 allow 0t, G140 needs ½t and G165 to G210 need 1t (A653 coating bend test, Section
   4.1). In practice a 1t default for CS up to G90 has margin; SS 33 needs 1½t and SS 37 and 40 need
   2t.
4. **Measure K on the brake.** Start from 0.44 for bends near 1t, then replace it per gauge with
   test-bend values in a combined gauge/bend table if one K-factor per file is not accurate enough.
5. **Buy A653/A653M-25a and A924/A924M-26** before publishing the radius and tolerance columns as a
   standard. The radius tables rest on a 2005 transcription, and the A924 tolerance values were not
   available from any official source.
6. **Parts sent out for batch galvanizing** need 3t bends (A143), or stress relief, and parts
   thinner than 22 ga cannot be batch galvanized under A123 at all [P13][R33 §1.5].

## Not found or unverified

- **A653/A653M-25a Table 6 (coating bend) and Appendix X1**: no official copy or preview; values
  rest on R33's transcription of unofficial 2000 and 2005 copies.
- **A924 Tables 2 and S1 (thickness tolerance values)**: beyond the free preview; the current
  edition is -26 [P23].
- **The contents of `sample table - steel - english units.xlsx`** were not opened; its bare
  values come from a reseller's article [S3]. Dassault's help pages could not be fetched directly
  (403 or a script-only page); their text was read through a search service's copy [P15][P16][P17].
- **Whether gauge labels can be text** ("16 GA GALV") in a gauge table: not tested.
- **A galvanized-specific K-factor, springback or bend allowance**: no producer, standard or
  handbook gives one.
- **A producer bend-radius recommendation for galvanized sheet** from Nucor, SDI, Cleveland-Cliffs,
  Wheeling-Nippon or U.S. Steel: none in the documents read. U.S. Steel's designation bulletin
  holds its tables as images, which were not read [P25].
- **The 41.82 lb/ft²-per-inch MSG basis** rests on secondary sources [S1][S2]; the AISI document
  that defines it was not reached. The CSSBI gauge fact sheet GalvInfo cites returned an error.
- **Which gauge numbers the 1931 Circular printed in italics** (not in the simplified list) could
  not be read from the scan.
- **Whether A653-25a now cites A1122** for the coating bend test.

## Sources

All read 2026-12-05.

**Primary**

| ID | Source | URL |
|---|---|---|
| P1 | Bureau of Standards, Circular 391, Standard Thicknesses, Weights, and Tolerances of Sheet Metal, 1931 (Table 7, galvanized sheet gage; sheet steel at 40.80 lb/ft² per inch) | https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular391.pdf |
| P2 | GalvInfoNote 1.1 Rev 4.0, Understanding Coating Weight Designations (GSG = MSG + 0.0037 in; G90 about 1.6 mils total) | https://www.galvinfo.com/wp-content/uploads/sites/8/2021/01/GalvInfoNote-1-1-Rev-4-0.pdf |
| P3 | G. W. Dallin, GalvInfo Center, Galvanizing 2022 (Table 5 coating thickness; "zero T" bend) | https://www.galvinfo.com/wp-content/uploads/sites/8/2022/01/Galvanizing-2022.pdf |
| P4 | ASTM catalog, A653/A653M-09 (scope and Table 1) | https://store.astm.org/a0653_a0653m-09.html |
| P5 | ASTM A924/A924M-22, seller's preview pages (1.8, 9.1 to 9.3) | https://www.normsplash.com/Samples/ASTM/184421433/ASTM-A924-A924M-22-en.pdf |
| P6 | Nucor, Sheet products and FAQ | https://nucor.com/products/sheet/ |
| P7 | U.S. Steel, North American Flat Rolled Products price book, 2026-03-29 | https://www.ussteel.com/documents/40705/71638/NORTH+AMERICAN+FLAT+ROLLED+PRODUCTS+-+03292026.pdf/0a8f1e68-8f97-f93c-3414-2227e4d545c9?t=1769507188609 |
| P8 | Wheeling-Nippon Steel, Products and Prices Book, Rev. 30, 2026-05-22 (hosted by Steel Market Update); galvanized product page | https://www.steelmarketupdate.com/wp-content/uploads/sites/2/2026/05/Wheeling-Nippon-5.22.26.pdf · https://www.wheeling-nipponsteel.com/galvanized |
| P9 | Steel Dynamics Butler, Cold Roll Base Galvanized Product Capabilities | https://butler.steeldynamics.com/wp-content/uploads/2021/09/Butler-Cold-Rolled-Based-Galvanized-GalvannealedProduct-Capabilities.pdf |
| P10 | ASTM news, Steel Sheet Thickness Tolerances, 2016-07-26 | https://www.astm.org/news/steel-sheet-thickness-tolerances-ma10 |
| P11 | Nucor, Galvanized and Galvannealed price book, 2025-01-04 (hosted by Steel Market Update) | https://www.steelmarketupdate.com/wp-content/uploads/sites/2/2025/03/Nucor-1.4.2025.pdf |
| P12 | Cleveland-Cliffs, Hot-Dip Galvanized Steel product data, September 2024 | https://www.clevelandcliffs.com/_assets/_c488260830b06ad95775d9f6c7372311/clevelandcliffs/db/1190/10478/file/CLF_ProductData_HotDipGalvanized_92024.pdf |
| P13 | American Galvanizers Association, Bend Diameters (July 2021); Bending Before HDG (August 2019) | https://galvanizeit.org/design-and-fabrication/design-considerations/bend-diameters · https://galvanizeit.org/design-and-fabrication/fabrication-considerations/bending/bending-before-hdg |
| P14 | AGA, Cold Worked Steels (June 2020) | https://galvanizeit.org/design-and-fabrication/design-considerations/cold-worked-steels |
| P15 | SOLIDWORKS 2026 help, Sheet Metal Gauge Tables | https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_Sheet_Metal_Gauge_Tables.htm |
| P16 | SOLIDWORKS 2024 help, Sheet Metal Gauge/Bend Table | https://help.solidworks.com/2024/English/SolidWorks/Sldworks/c_sheet_metal_gauge_bend_table.htm |
| P17 | SOLIDWORKS 2026 help, K-Factor | https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_K_Factor.htm |
| P18 | Steel Dynamics Butler and Sinton product pages; SDI Product Guide 2026 | https://butler.steeldynamics.com/products/ · https://sinton.steeldynamics.com/wp-content/uploads/2026/05/Product-Guide-2026.pdf |
| P19 | ArcelorMittal North America, Galvanized | https://northamerica.arcelormittal.com/products/flat-products/galvanized |
| P20 | ASTM catalog, A653/A653M-25a (scope only) | https://store.astm.org/a0653_a0653m-25a.html |
| P21 | Nucor, Product Reference Guide (sheet capabilities) | https://nugentec.com/content/tds/Nucor_Complete_ProdRefGuide_150dpi.pdf |
| P22 | G. W. Dallin and R. F. Lynch, Why ASTM Standards?, GalvInfo, 2012 | https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/Why-ASTM-Standards-Paper-Rev.pdf |
| P23 | ASTM catalog, A924/A924M-25a page (version list shows -26 active) | https://store.astm.org/a0924_a0924m-25a.html |
| P24 | ASTM catalog, A1122/A1122M-22, bend testing of metallic-coated sheet | https://store.astm.org/a1122_a1122m-22.html |
| P25 | U.S. Steel technical bulletins: Hot-Dip Galvanized (HDG) Sheet Steel; ASTM Designations for Steel Properties | https://www.ussteel.com/documents/40705/43746/Hot-Dip+Galvanized+%28HDG%29+Sheet+Steel.pdf/cb498db0-3aae-8711-a651-7f86e557a1e1?t=1604476479292 · https://www.ussteel.com/documents/40705/43746/ASTM+Designations+for+Steel+Properties.pdf/16d9b302-fe21-fad7-0761-d2adb0b433d8?t=1604476477464 |
| P26 | AGA, Bending After HDG (December 2020); Bending (February 2018) | https://galvanizeit.org/design-and-fabrication/fabrication-considerations/bending/bending-after-hdg · https://galvanizeit.org/design-and-fabrication/fabrication-considerations/bending |
| P27 | SOLIDWORKS 2026 help, Controlling Gauge Table Settings | https://help.solidworks.com/2026/English/SolidWorks/sldworks/t_controlling_gauge_table_settings.htm |
| P28 | SOLIDWORKS 2026 help, Bend Allowance and Bend Deduction | https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_Bend_Allowance_and_Bend_Deduction.htm |
| P29 | SOLIDWORKS blog, SOLIDWORKS 2019 – Sheet Metal Materials, 2019-07-16 | https://blogs.solidworks.com/products/solidworks/solidworks-2019-sheet-metal-materials/ |
| R33 | This folder: `2026-12-04-R33-galvanized-sheet.md` §1.3, §1.5, §3, §7; `2026-12-04-R33-solidworks-2026.md` decisions 18 to 20 | `/home/user/claude-code-skills/research/runs/` |

**Secondary**

| ID | Source | URL |
|---|---|---|
| S1 | Superior Steel Supply, Steel Gauge Charts (MSG "based on a weight of 41.82 pounds per square foot per inch of thickness") | https://superiorsteelsupply.us/steel-gauge-chart/ |
| S2 | Clopay / DASMA, Steel Gauge vs. Decimal Thickness of Steel (quotes AISI's 41.82) | https://cdn.clopay.com/public/documents/steel%20gauge%20vs.pdf |
| S3 | CADimensions, How do I create gauge tables in SOLIDWORKS? | https://knowledge.cadimensions.com/knowledge/how-do-i-create-gauge-tables-in-solidworks |
| S4 | S. Benson, The Fabricator: Analyzing the k-factor in sheet metal bending (2018) and Part II; Predicting an air-formed radius … and k-factor research (2021-08-26) | https://www.thefabricator.com/thefabricator/article/bending/analyzing-the-k-factor-in-sheet-metal-bending · https://www.thefabricator.com/thefabricator/article/bending/analyzing-the-k-factor-in-sheet-metal-bending-part-ii · https://www.thefabricator.com/thefabricator/article/bending/predicting-an-air-formed-radius-on-the-press-brake-and-k-factor-research |
| S5 | SOLIDWORKS blog (Innova Systems), Understanding Bend Allowance Options in SOLIDWORKS, 2014-10-23 | https://blogs.solidworks.com/products/solidworks/understanding-bend-allowance-options-in-solidworks/ |
| S6 | S. Benson, The Fabricator, Air-formed bend radii … (2022-06-20) | https://www.thefabricator.com/thefabricator/article/bending/air-formed-bend-radii-magnetizing-press-brake-tools-and-more |
| S7 | TriMech, How to Create Custom Gauge & Bend Tables in SOLIDWORKS (video transcript) | https://www.youtube.com/watch?v=3VDGFBJio50 |
| S8 | E. Moss, Engineers Rule, Sheet Metal Improvements in SOLIDWORKS 2023 | https://www.engineersrule.com/sheet-metal-improvements-in-solidworks-2023/ |
| S9 | PrecisionSmith, Sheet Metal Bend Radius Chart (tabulates Machinery's Handbook 90° formulas and The Fabricator chart) | https://precisionsmith.com/guides/sheet-metal-bend-radius-chart/ |

Sources seen in search results and deliberately not used: copies of ASTM A653 and A924 hosted by
steel traders and service centers, which the brief rules out.
