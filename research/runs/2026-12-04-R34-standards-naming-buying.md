# Verification: R34 standards, naming and buying (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on the standards behind abrasion-resistant plate worldwide, what the grade names mean, and how to buy and check it. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that team's lead; the
company's own grades and answers are kept privately. The data file the text names is merged, with
the other three R34 files' data, into `2026-12-04-R34-ar-plate-data.jsonl` (307 rows; its first
key, `dataset`, names the file each row came from). The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| MIL-DTL-46100 sets the surface hardness of high-hardness armor plate at HBW 477 to 534, the origin of "AR500" as a 477-534 window | partly: the window was read in Revision E Amendment 1; Revision F (2026-02-27) is now current and wasn't read | [MIL-DTL-46100E text](https://titussteel.com/wp-content/uploads/2025/01/46100E_spec.pdf), [ASSIST record](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=25177) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# AR plate: standards, naming, buying and origin (2026-12-04)

Research for a US fabricator that cuts, forms, rolls, welds and machines abrasion-resistant (AR)
plate from 3/16 in. to 5 in. thick. It extends three earlier reports and does not repeat them:
`2026-12-04-R33-forming-and-welding.md` §2.1 (SSAB AR200, AR235, AR400F and CMC TruWEAR data),
`2026-12-04-R33-international-crossref.md` §1.2 (brand hardness windows and test depths) and §2
(metric thickness steps, EN 10029 and EN 10051), and `2026-12-04-R33-machine-practice.md`.

Every source was read 2026-12-04. [P] marks a producer, standards body or government source;
[S] marks a distributor, trade press or other secondary page. Values are quoted as published.
"Not published" means the source does not give the value.

## Summary

1. **No ASTM, ASME, SAE, CSA, EN, ISO or JIS standard defines an AR grade.** China's
   GB/T 24186-2022 (NM300 to NM600) is the only national product standard found [P15]. US
   distributors say it plainly: "There are no specific ASTM specifications for abrasion resistant
   (AR) steel" [S1]. ASTM A6/A6M lists the product specifications it covers, and no AR grade is
   among them [P17]. Producers cite A6 only for tolerances. "AR400" names a hardness class, so a
   purchase order has to state the hardness window, the test method and depth, chemistry or CEV,
   tolerances, the certificate and the producer.
2. **The number in a name doesn't tell you the hardness window.** The same "AR500" is sold as
   477–534, 470–530, 470–540, 475–535, 460–550 or "450 min / 500 nominal" HBW [S1][S4][S5][S6][S7].
   The common 477–534 HBW AR500 range is the same as MIL-DTL-46100E's required surface hardness
   for high-hardness armor [P16]. AR500 isn't armor, though. The armor specification adds
   ballistic, Charpy, bend and CE requirements that no AR500 order carries.
3. **Correction to the earlier international cross-reference:** GB/T 24186-2022 requires the NM
   core (mid-thickness) hardness only when the buyer asks for it, by agreement. The standard sets a
   required surface hardness band but doesn't promise a core value unless one is ordered [S26],
   so "NM: core band stated in the standard" overstates it.
4. **Origin.** The rules that use "melted and manufactured" measure origin from the melt. FHWA's
   23 CFR 635.410 requires "all manufacturing processes"; 2 CFR 184.3 runs "from the initial
   melting stage"; DFARS 252.225-7009 says specialty metal "shall be melted or produced" in the
   US or a qualifying country [P22][P23][P24]. **DFARS 252.225-7012 doesn't cover steel**
   (checked 2026-12-04) [P25]. Under USMCA, a non-alloy plate rolled in North America from
   imported slab is originating, because 72.08 to 72.16 only needs "a change … from any heading
   outside that group". Boron-treated Q&T plate is "other alloy steel" (0.0008 % B or more), and
   its slab (7224) and plate (7225) sit in the same group (72.24 to 72.28). **So under USMCA's
   rule, rolling imported alloy slab into AR plate does not confer origin** [P26][P27]. A
   North-America-only buyer has to ask for the country of melt and pour on the certificate. A US
   mill's address proves nothing [S20].
5. **Section 232 in 2026:** Proclamation 11021 (April 2, 2026, effective April 6, 2026) puts
   Annex I-A steel articles at 50 % ad valorem. The UK rate is 25 % (UK-melted and poured), and
   10 % applies to goods made with US-melted steel. The June 1, 2026 proclamation left Annex I-A
   unchanged [P19][P20][S21]. I found no later action through 2026-12-04, but I didn't search
   beyond the October and November 2026 results.

---

## 1. Standards: what exists, and what each one covers for AR plate

### 1.1 Standards by body

| Body and document | Edition found | What it covers | Does it define an AR grade? |
|---|---|---|---|
| ASTM A6/A6M, general requirements for rolled structural steel plate | A6/A6M-24 on astm.org [P17]; one secondary page says A6/A6M-26 was current in September 2026 [S15] (not confirmed) | Tolerances on thickness, width, length and flatness, plus marking and test reports, for the product specifications listed in its scope: A36, A514, A572 and others | **No.** No AR grade appears in its scope list [P17]. AR producers invoke it for tolerances only: SSAB AR400F "Thickness, width, and length tolerances according to ASTM A6. Flatness tolerance ½ ASTM A6" [P1]; CMC TruWEAR AR400F "Flatness tolerances meet 1/2 of ASTM A6, Table 14" [P12] |
| ASTM A370, mechanical testing of steel products | A370-24 [P17] | Hardness is §16; tension, bend and impact tests are elsewhere | Test method only. SSAB AR plate states its hardness "according to ASTM A370" [P1] |
| ASTM E10, Brinell hardness | E10-23 [P17] | Brinell test method; portable machines that can be directly verified (§1.2) | Test method only. Brinell tests "are considered satisfactory for acceptance testing of commercial shipments" (§4.2), but "testing at a specific location on a part may not represent … the whole part" (§4.3) [P17] |
| ASTM E140, hardness conversion tables | E140-12b(2019)e1 on astm.org [P17] (no later edition seen) | Converts HRC, HV, HBW and other scales for non-austenitic steels (Table 1) | Conversion only. "Conversion from one hardness scale to another is only an approximate process" (§6.2) [P17] |
| ASME BPVC Section II | – | Pressure-vessel materials | No AR material found. The Fabricator: AR brands are "not classified or specified by ASTM, ASME, or SAE/AISI, or even listed in the common trade name section of the Unified Numbering System" [S2] |
| SAE | – | – | None found; SAE J417 (hardness conversions) exists but defines no plate grade |
| CSA G40.20/G40.21 | – | Canadian structural steels | None found. G40.21's grade list wasn't read, so this is unverified |
| EN 10029, tolerances on hot-rolled plate 3 mm and thicker | EN 10029:2010, listed as current; a CEN review enquiry ran to 2025-12-06 and a DIN draft is listed [S28][S29] | Thickness classes A, B, C, D and flatness "steel type L/H" | Tolerances only. Hardox thickness guarantee: "closer than those specified in EN 10029 (Class A)", except over 80 mm [P8] |
| EN 10051, tolerances on continuously hot-rolled sheet | The cross-reference report cites EN 10051:2024 | Thickness categories by yield strength | Tolerances only. Hardox hot-rolled sheet "conform[s] to 1/2 EN Category D" [P8] |
| EN 10163-2, surface condition of plate | Hardox 400 cites "EN 10163-2 Class A, Subclass 1" [P4] | Surface discontinuities and repair | Surface condition only |
| EN 10204, inspection documents | SSAB cites "SS-EN 10204:2004" [P8] | Types 3.1 and 3.2, among others | Certificate types only (see §5.4) |
| EN ISO 6506-1, Brinell | The cross-reference report cites it; Hardox data sheets use it [P4] | Brinell method | Test method only |
| ISO 18265, hardness conversion | ISO 18265:2013, "last reviewed and confirmed in 2024" (iso.org/standard/53810, search result) | Conversion tables for steels and others | Conversion only |
| JIS | – | – | None found. Japanese mills sell brands: Kobelco K-TEN AR [P14], JFE EVERHARD (cross-reference [P18]). The cross-reference report quotes JFE: EVERHARD is "non-structural" and "not specified and guaranteed by its tensile strength and elongation" |
| **GB/T 24186-2022**, high-strength abrasion-resistant plate, sheet and strip for construction machinery | Published 2022-10-14 per openstd.samr.gov.cn (std.samr.gov.cn says 2022-10-12); in force 2023-05-01; replaces GB/T 24186-2009 [P15] | Grades NM300, NM360, NM400, NM450, NM500, NM550 and NM600. Suffix D or E adds a low-temperature Charpy requirement. Plate to 120 mm, strip and cut sheet to 25.4 mm. Dimensions per GB/T 709-2019 [S26] | **Yes: the only national AR product standard found.** See §1.2 |
| MIL-DTL-46100E (MR) w/Amendment 1, 24 October 2008: armor plate, steel, wrought, high-hardness | Copy read [P16]. A 2019 revision may exist (a GlobalSpec listing, not checked against ASSIST) | Q&T high-hardness armor, 0.118 to 2.000 in. | An armor specification, not an AR one. See §1.3 |
| MIL-DTL-12560K (MR): armor plate, steel, wrought, homogeneous (RHA) | Revision K via a mirror [S17] | Combat-vehicle armor, 0.098 to 6.000 in. (Class 1) | Armor. Lower hardness, set by thickness; see §1.3 |
| Industry associations | – | – | No AISI, SMA or MSCI document defining AR grade names was found. The names are trade usage |

### 1.2 GB/T 24186-2022 in detail

The grade name is NM plus the specified *surface* Brinell number, with D or E added where
low-temperature toughness is required (§4) [S26]. The required surface hardness, from Table 4 of
the copy read [S26]:

| Grade | Thickness | Surface hardness, HBW |
|---|---|---|
| NM300 | ≤80 mm / >80–120 mm | 270–330 / 270–340 |
| NM360 | ≤80 / >80–120 | 330–400 / 330–400 |
| NM400 | ≤80 / >80–120 | 370–430 / 360–440 |
| NM450 | ≤80 / >80–120 | 420–480 / 410–480 |
| NM500 | ≤70 / >70–100 | 470–540 / 450–540 |
| NM550 | ≤70 / >70–100 | 520–580 / 500–580 |
| NM600 | ≤60 | 570–640 |

Section 7.4.1 reads: "钢板和钢带的表面布氏硬度应符合表4的规定。当需方对截面中心布氏硬度有要求时，经供需双方协商可参照表4的要求执行". In translation: the surface hardness shall conform to Table 4; *when the purchaser requires
a mid-section hardness, it may by agreement follow Table 4*. Table 4 also has a core column
(for example 330–430 for NM400 in the band the cross-reference report quotes). The extracted copy
didn't make clear which thickness row each core value belongs to, so I haven't tabulated them.
**An NM400 order that wants a core value has to ask for it.**

### 1.3 Armor specifications, and why AR500 isn't one

MIL-DTL-46100E with Amendment 1 (24 October 2008) [P16]:

- **Scope:** "quenched and tempered high-hardness wrought steel armor plate … from 0.118 inches
  (3 mm) up to … 2.000 inches (50.8 mm)".
- **Classes:** Class 1 is liquid quenched and tempered; Class 2 is air quenched and
  tempered or autotempered.
- **Hardness (§3.2.5.1):** "The surface hardness of each plate … shall be within the range of
  HBW 477 - HBW 534. The diameters of Brinell hardness impressions on any individual plate shall
  not vary by more than 0.15 mm." Each plate is measured in two places, at each end of a
  diagonal; Class 2 plates in six places (§4.6.2.2).
- **Chemistry (Table I):** C 0.32 max, P 0.020, S 0.010, B 0.003, Cu 0.25, Ti 0.10. CE per
  ASTM A6/A6M, CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15. Class 1 CE "less than 0.80 wt%".
- **Charpy (Table II), at −40 °F ± 2 °F, standard specimens:** 12.0 ft-lb transverse (T-L) and
  14.0 ft-lb longitudinal (L-T), minimum average.
- **Bend test (Table III), transverse, 90°, inside radius:** 4T to 0.3125 in.; 6T over
  0.3125 to 0.500; 8T to 0.750; 10T to 1.000; 12T to 2.000. Required at 0.500 in. and under;
  for information above that.
- **Ballistic first-article tests** by thickness range (Table V).
- **No heating after the final heat treatment** unless the contract allows it (§3.2.3).
- **Tolerances:** flatness per ASTM A6/A6M "for hot rolled or thermally treated plates"
  (§3.2.8.3); thickness per its own Table IV (§3.2.8.2).
- **Marking:** painted identification about 6 in. from the edge, traced to lot and heat.
  Stamping is not allowed unless done hot before austenitizing (§3.2.9, §3.2.9.1).

MIL-DTL-12560K, rolled homogeneous armor, is softer. A mirror of revision K gives Class 1 Brinell
ranges by thickness, such as 360–410 HB for 0.098–0.249 in., 340–390 for 0.250–0.624 in. and
330–380 for 0.625–1.125 in. [S17]. These come from a non-official mirror; check them against
ASSIST before use.

**What this means for buying:** a plate sold as "AR500" at 477–534 HBW has the armor
specification's hardness window and nothing else from it. The ballistic, Charpy, bend, CE and
marking requirements are absent. "AR500" sold for shooting targets or "ballistic" use [S7] makes
no armor claim unless it is certified to MIL-DTL-46100 or a similar document.

### 1.4 Why "AR400" is a trade designation, and what the order must say instead

- **No standard behind the name.** The name refers to no standard and has no owner. Each mill
  sets its own hardness window and test depth (see the cross-reference report §1.2, and §2
  below). Distributors confirm: "Because these plates are made to a specific hardness range
  rather than to a specific ASTM grade, there is a wide range of chemistries" [S25]; "AR steels
  are usually tested for surface hardness only" [S1].
- **No standard chemistry report.** Trade-name producers "are not required to use any of the
  national standards for chemical content reporting". One AR400F mill test report combined
  elements (C/Ti, Mn/Sn, Cr/Pb), which made CEV impossible to calculate [S2] (2011, secondary).
- **No guaranteed strength.** SSAB AR235 is "produced to a specified chemical composition only"
  and "is not intended for structural applications" [P2]. SSAB AR400F tensile is "not
  guaranteed" [P1]. Distributors print "NOT INTENDED FOR STRUCTURAL USE" [S3][S6].

So a purchase order has to state these items. §7 gives the full template.

1. Hardness window, in HBW, with both limits.
2. Test method (ASTM E10, ASTM A370 or EN ISO 6506-1), test location (depth below the surface,
   milled or ground) and frequency (per heat and per tonnage, or per plate).
3. Through-hardness or core hardness, if needed. It's guaranteed by Hardox (≥90 % of the
   minimum) [P4], offered by Kobelco at extra charge [P14], and given only by agreement under
   GB/T 24186 [S26]. CMC states "90% through hardness" [P12].
4. Chemistry maximums, and the CEV or CET on the certificate with a cap.
5. Toughness, where it matters: Charpy at a stated temperature and orientation.
6. Flatness, for example ½ ASTM A6 [P1][P12] or the Hardox class [P8].
7. Thickness tolerance class: ASTM A6, EN 10029 class A or B, or the producer's guarantee.
8. Certification: EN 10204 3.1, or a mill test report showing heat, chemistry and the measured
   hardness.
9. Marking and traceability.
10. Approved producers, and the origin requirement (§6).

---

## 2. Naming families

A name tells you roughly where the hardness sits and nothing more. The JSONL file holds one row
per name.

| Name | What it usually means | Ranges found | Process | Sources |
|---|---|---|---|---|
| AR200 | C-Mn plate, ~200 HBW nominal, made to chemistry | SSAB: 185–241 typical | Not stated | [P3] (via forming report) |
| AR235 | C-Mn plate, ~235 HBW, untested unless ordered | SSAB: 200–280 typical; "tested only when specified" per ASTM A370. Chatham: "235 Typical (not tested)". EMJ: "approximately 235 in the as-rolled condition" | As-rolled [S1][S12]; SSAB doesn't state | [P2][S1][S12] |
| AR250 | – | **Not found** in any producer or distributor source | – | – |
| AR300 | ~300 HBW Q&T | Asteiron (UK distributor) "300 AR": 270–390 HBW. Kobelco K-TEN AR320C/AR320: 320–360 / 300–340 | Q&T (Asteiron calls it "martensitic hardenable") | [S24][P14] |
| AR321 / "T-1 321" | 321 HBW minimum | Chatham AR321: 321–363. Chapel "T-1 321": 321 min, "recommends that this grade not be used in any structural applications" | Q&T | [S1][S3] |
| AR360 / "T-1 360" | 360 HBW minimum | Chatham AR360: 360–444 (the same window as its AR400). EMJ AR360: 360 typical, water quenched 1600–1650 °F, tempered 700–1000 °F. Kobelco K-TEN AR360WA: 340–380 | Q&T | [S1][S12][P14] |
| AR400 | ~400 HBW Q&T, through-hardened (often) | SSAB AR400F: 360–444, ASTM A370, 0.5–3.0 mm below surface. CMC AR400F: 370–430. Chatham: 360–444. American Alloy: 400 (360 min) | Q&T | [P1][P12][S1][S10] |
| AR400F | "F" = formable [S7]. Low C and low S, lower CEV, through-hardness | SSAB: 360–444. Chatham "400 Formable": 360–444, "unlike traditional AR steels … has a through-thickness hardness" | Q&T | [P1][S1] |
| AR450 / AR450F | ~450 HBW Q&T | CMC AR450F: 425–475. Chapel AR450F: "typical Brinell Hardness range is 430-480". American Alloy: 450 (429 min). AMS: 420 min | Q&T | [S3][S10][S23]; forming report (CMC) |
| AR500 / AR500F | ~500 HBW Q&T | Chatham AR500 and "500 Formable": 477–534. Specialty Steel: 470–540 (also 475/535). Ameralloy: 470–530, also "450 min / 500 nominal". Clifton Tensalloy: 460–550, core 450 min. Universal: 460 min. CMC AR500F: 470–535 | Q&T | [S1][S4][S5][S6][S7]; forming report (CMC) |
| AR550 | ~550 HBW | Brand only: Hardox 550, 525–575 HBW, 8–65 mm. No generic range found | Q&T (brand) | [P6] |
| AR600 | ~600 HBW | AMS: "570-625 BHN". Hardox 600: 570–640 (6–51 mm), 550–640 (51.1–65 mm) | Q&T | [S23][P7] |
| "T-1" / "T1" | **ASTM A514** structural Q&T plate, 100 ksi minimum yield. Not an AR grade. T-1 is a trademark from US Steel, later held by ArcelorMittal USA [S27]; current owner not confirmed | EMJ: A514 grades B, C, F, H, Q, with 100 ksi yield, 110–130 ksi tensile and no hardness requirement | Q&T | [S12][S27] |
| "T-1 AR", "T-1 321/360" | AR-hardness plate under the T-1 brand, sold as wear plate, "not … structural" | Chapel: 321 min / 360 min | Q&T | [S3] |
| "QT", "Q&T" | Describes the heat treatment, not a grade | – | Q&T | – |
| "Brinell", "high Brinell", "400 BHN" | Trade shorthand for a hardness class | – | – | [S25] |
| NM400, NM450, NM500 | GB/T 24186-2022 grades | See §1.2 | Standard doesn't fix the process | [S26] |

**How the earlier research's "A514 vs AR" fits in:** the 2011 Fabricator article shows producer
data sheets labeled "ASTM A400 Brand X". No such ASTM standard exists, and "some material
producers attempt to tie AR to ASTM A514; however … this material does not fit the A514
specifications" [S2]. A drawing that says "T-1" gets A514 structural plate. A drawing that wants
wear plate must not say T-1.

**Hardness numbers in names compared with real ranges:**

- **A name's number is the nominal or the minimum, never the guaranteed minimum.** AR400 is
  commonly 360 min [S1][S10]. AR500 ranges from 450 min to 477 min [S1][S6][S7].
- **Above 500 HBW the windows diverge most:** 460 to 550 HBW across sellers of "AR500".
- **Some sellers' AR360 and AR400 are the same window** (360–444) [S1].

---

## 3. Hardness: testing, conversion and what the certificate must show

### 3.1 Test methods and where producers measure

- **Brinell, 10 mm tungsten carbide ball at 3000 kgf (HBW 10/3000).**
  - It is the acceptance test for AR plate.
  - E140 brackets Brinell values above about 634 HBW as outside the range E10 recommends [S13][S14].
  - That leaves AR600 near the top of the method's useful range: Hardox 600 runs to 640 [P7].
- **Depth below the surface is the variable that matters.** Decarburized skin reads soft. Where
  each producer measures:

  | Producer | Where measured |
  |---|---|
  | SSAB AR400F [P1] | 0.020–0.118 in. (0.5–3.0 mm) below the surface, milled or ground |
  | Hardox plate [P4] | 0.5–3 mm below the surface, milled |
  | Hardox sheet [P4] | 0.3–2 mm below the surface |
  | Kobelco [P14] | After "removing decarburized layer (around 1mm)", average of 3 points |
  | MIL-DTL-46100E [P16] | "Surface hardness", 2 places per plate |
  | Many US AR plates [S1] | "Surface hardness only" |

- **Frequency:**
  - Hardox: "At least one test specimen per heat and 40 tons". For Hardox 500, "The nominal
    thickness of supplied plates will not deviate more than +/- 15 mm from the thickness of the
    test specimen" [P5].
  - CMC TruWEAR AR400F: "Hardness tested on each plate, but not reported". Yet the same page
    says reports include the "Brinell hardness value" [P12]. Ask which value the report shows.
- **Thin sheet:** "Hardness test is not performed or guaranteed for Hardox® products with
  thicknesses < 2.5 mm"; values are converted from tensile strength [P5].
- **Portable testing at receiving:**
  - E10 §1.2 covers portable Brinell machines that can pass direct verification. Those verified
    only indirectly fall under E110 [P17].
  - Dillidur may be certified by Leeb hardness (EN ISO 16859-1), per the cross-reference report.
  - A portable reading on the mill skin will read low against a certificate value taken 0.5–3 mm
    down.

### 3.2 Conversion (ASTM E140 Table 1, non-austenitic steels)

Table values from secondary reproductions of E140 Table 1 [S13][S14], cross-checked between them.
E140 itself warns that conversion is "only an approximate process" and that converting test data
"be avoided whenever possible" (§6.2–6.3) [P17].

| HRC | HV | HBW 10/3000 | Where it falls |
|---|---|---|---|
| 20 | 238 | 226 | AR235 territory |
| 25 | 266 | 253 | |
| 30 | 302 | 286 | |
| 35 | 345 | 327 | AR321 lower end |
| 38 | 372 | 353 | |
| 40 | 392 | 371 | AR400 lower end (360–370) |
| 42 | 412 | 390 | |
| 43 | 423 | 400 | AR400 nominal |
| 44 | 434 | 409 | |
| 45 | 446 | 421 | AR450 lower end |
| 47 | 471 | 443 | AR400F upper end (444) |
| 48 | 484 | 455 | |
| 50 | 513 | 481 | AR500 lower end (477) |
| 52 | 544 | 512 | |
| 54 | 577 | 543 | AR500 upper end (534) |
| 55 | 595 | 560 | |
| 58 | 653 | 615 | AR600 territory |
| 60 | 697 | (654) | Bracketed: outside E10's recommended range |

The tables apply to homogeneous material. A converted HRC from a hand tester is an estimate, not
an acceptance value: E140 §6.3 recommends applying conversions "primarily to … specification
limits" [P17].

### 3.3 What the mill certificate must show for hardness

- **The measured HBW value per test,** with method, depth or location, and the heat and plate
  identity it represents. SSAB prints Raex values on the certificate (cross-reference report).
  CMC reports per production lot [P12].
- **Hardness tolerance is the window itself.** Producers publish no ± tolerance on a nominal.
  The one uniformity limit found is MIL-DTL-46100E: impression diameters on a plate may not vary
  by more than 0.15 mm [P16].

---

## 4. Product forms and sizes

**Plate versus sheet.** Producers split by production route, not by a fixed inch value:

| Producer | Sheet | Plate |
|---|---|---|
| Hardox [P4] | 2.0–8.0 mm, widths to 1650 mm (64.96 in.), lengths to 16000 mm | 4.0–130 mm, widths to 3350 mm (131.89 in.), lengths to 14630 mm (575.98 in.) |
| SSAB AR235 [P2] | Coil for conversion, tolerances per ASTM A568 under 0.230 in. and A635 for 0.230–1.00 in. | Mill plate per ASTM A6 |

The temper-leveled product (SSAB) is cut from coil.

**Producer size ranges:**

| Product | Thickness | Width | Length | Source |
|---|---|---|---|---|
| SSAB AR235, mill plate | 0.500–0.750 in. (12.7–19.0 mm) | 72–120 in. | 120–1020 in. | [P2] |
| SSAB AR235, temper-leveled | 0.188–0.500 in. (4.78–12.7 mm) | 48–96 in. | 72–720 in. | [P2] |
| SSAB AR400F | 0.188–2.00 in. (4.78–50.8 mm) | 72–120 in. | 240–600 in. | [P1] |
| SSAB Americas plate mills (all grades) | 3/16–3 in. | to 123 in. | to 1,100 in. | [P9] |
| Hardox 400 plate | 4.0–130 mm (5/32–5.12 in.) | to 3350 mm | to 14630 mm | [P4] |
| Hardox 500 plate | 4.0–103.0 mm | to 3350 mm | to 14630 mm | [P5] |
| Hardox 550 plate | 8.0–65 mm | to 2900 mm | to 14630 mm | [P6] |
| Hardox 600 plate | 6.0–65.0 mm; preferred 2000 × 4000 mm | to 2000 mm | to 14630 mm | [P7] |
| CMC TruWEAR AR400F | to 0.500 in. | to 60 in. | to 288 in. | [P12] |
| Nucor Invincia 400/450/500 | 3/16–6 in. | 72–170 in. | to 580 in. | [P13] |

**Service-center stock (North America, [S]):**

- **AR500 stock list** (one Michigan center) [S9]:
  - Thicknesses: 3/16, 1/4, 5/16, 3/8, 1/2, 5/8, 3/4, 7/8, 1, 1-1/8, 1-1/4, 1-1/2, 1-3/4 and
    2 in.
  - Sheet sizes: 48 × 96, 48 × 120, 96 × 144, 96 × 240 and 96 × 288 in.
  - Strips: 4 × 240 and 6 × 240 in. at 1/2 and 1 in.
  - Weight per square foot: 3/16 in. 7.660 lb/ft², 1/2 in. 20.420, 1 in. 40.840, 2 in. 81.680.
- **Other AR500 stock ranges:**

  | Seller | Thickness | Width × length |
  |---|---|---|
  | Clifton [S4] | 0.125–4 in. | 48–120 in. wide, 480 in. long |
  | Ameralloy [S6] | 3/16–2 in. | 48–96 in. × up to 480 in. |
  | Universal [S7] | 1/4–2 in. | 96 × 288 in. |
  | Tell Steel [S11] | 3/16–1-1/2 in. | 96 × 240 in. |
  | Specialty Steel [S5] | 1/4, 3/8, 1/2, 3/4, 1, 1-1/2 and 2 in. | 48 × 96 to 96 × 288 in. |

- **Other grades:**
  - AR400/AR450: 3/16–3 in. in 72, 96 and 120 in. widths [S10].
  - AR360: 1/4–1-1/2 in., widths to 84 in., lengths to 20 ft [S12] (2007).
- **Pattern:** stock above 2 in. thins out in AR500. 2 to 5 in. AR400 plate
  is a mill order (Nucor to 6 in., Hardox 400 to 130 mm) or a specialist stock. Stocked
  thicknesses of 2–5 in. AR400 weren't found on a primary source.

**Cut-to-size and flame-cut parts:**

- Many centers sell cut rectangles and burned shapes [S4][S9]. Cleveland-Cliffs sells FINELINE
  plate "as flat plate or cut to desired shape as a flamecut product" (search snippet of a
  Cleveland-Cliffs data sheet).
- A cut part loses the mill stamp (§5.1). Order part marking with the heat number and certificate
  from the cutter.

---

## 5. Buying and identification

### 5.1 Stenciling, stamping and marking

- **SSAB (Hardox Guarantees v5, 2026)** [P8]:
  - **Stamped above 5 mm:** "For thicknesses above 5 mm, the steel grade and product identity
    are stamped". At 5 mm and below, ink or white paint is used. "The steel grade and plate
    identity are always low-stressed stamped perpendicular to the rolling direction."
  - **Unstamped plates:** "the rolling direction is ink marked with arrows".
  - **Product identity:** heat number plus a serial number, for example "095150 - 555621". The
    stamp may be located by "two white-painted dots".
  - **Painted rows:** "a simplified steel grade designation and SSAB are painted" in rows over
    the surface.
  - **Primer:** "Hardox ® is primed with a red color unless otherwise agreed". A
    distributor-side check notes red primer "is the first thing you notice, and also the least
    conclusive" [S19].
- **MIL-DTL-46100E:** painted marking 6 in. from the edge; no cold stamping [P16].
- **Distributor color codes are house codes, not a standard.** EMJ paints AR235 "Gray and
  Orange", AR360 "Brown", and A514 "Blue and Brown" [S12] (2007). Another center's codes will
  differ. **A paint color on a rack is a local convention. It isn't evidence of grade.**

### 5.2 Telling grades apart in a rack

There is no reliable visual way. In practice:

1. Read the stamp or stencil and its heat and plate ID. Match it to the certificate: grade,
   thickness, ID and hardness [S19].
2. Keep the heat number on every remnant: paint-stick it on before the original marking is cut
   away.
3. A portable hardness check (§3.1) separates 235 from 400 from 500 class, but the surface
   reading runs low.
4. Never infer grade from primer color, scale or the rolling-direction arrow.

### 5.3 Heat numbers and traceability

- **Heat number:** one melt (ladle). Chemistry is reported per heat.
- **Plate or serial number:** identifies the individual plate. Hardness is tested per heat and
  tonnage [P4], or per plate [P12][P16].
- **Traceability for a small shop:** require the plate ID on the certificate. On cut parts, have
  the heat number transferred to each part, or to a tag on a bundle with the certificate.
  The solsider note on genuine Hardox makes the same point: after cutting, "the origin is proven
  by the documents and by the marking applied to the parts by whoever cuts them" [S19].

### 5.4 Certification

- **EN 10204:2004 type 3.1** [P8]: "declares that the products delivered conform to the
  requirements of the purchase agreement. The results of testing are shown for the products that
  will be delivered or on inspection batches … validated by an inspection representative who is
  authorized by the manufacturer and who is independent of the production department". Type 3.2
  adds the purchaser's or a third party's inspector.
- **US mill test reports.** For AR plate an MTR answers only to what the order asked for. Ask for:
  - full heat chemistry, every element including B, in separate columns (not combined [S2]);
  - the CEV formula and value;
  - measured HBW with location;
  - the plate ID;
  - country of melt and pour, and of rolling (§6).
- **Typical certificates are not certificates.** Some end users "will not accept typical
  material test reports" [S2]. Require heat-specific values.
- **Counterfeit or relabeled brand plate.** "Hardox is a registered trademark … Make sure that
  when you are being offered Hardox, that it is the genuine article … Ask to see a mill
  certificate" [S18] (2016).

### 5.5 Tariffs: Section 232 in 2026, and domestic versus imported supply

- **Proclamation 11021**, "Strengthening Actions Taken To Adjust Imports of Aluminum, Steel, and
  Copper Into the United States", April 2, 2026 (Federal Register April 9, 2026) [P19]:
  - **Rate:** Annex I-A steel articles pay "50 percent, unless a lower rate of duty applies".
  - **Reduced rates:** "25 percent for United Kingdom products" (steel "melted and poured in the
    United Kingdom"), and a 10 % rate for products made with US-melted-and-poured steel.
  - **Effective** for goods entered "on or after 12:01 a.m. eastern daylight time on April 6,
    2026".
  - **Basis:** the fact sheet says articles "made entirely or almost entirely of … steel … will
    pay a flat 50% on their full value", and derivatives 25 % [P20].
- **June 1, 2026 proclamation (11032):**
  - Created Annex I-C (mobile industrial equipment) with tiered 25/15/10 % rates through
    December 31, 2027.
  - Lowered the "composed entirely" US-content threshold from 95 % to 85 %.
  - "made no changes to Annex I-A" [S21].
- **Not verified:** whether Annex I-A lists HTS 7225.40 (alloy hot-rolled plate, not in coils)
  and 7208. The annex was image-only in the text read. Earlier Section 232 actions covered
  chapter 72 flat-rolled steel, but confirm the listing for the HTS number on the entry.
- **Not found:** any 2026 Canada or Mexico exemption in the clauses read. Confirm with a customs
  broker before assuming North American imports enter duty-free.
- **Import licensing.** Steel import licenses (SIMA, 19 CFR 360) must name the country where the
  steel was melted and poured, effective October 13, 2020 (85 FR 56162). 19 CFR 360.103(c) notes
  this is "customarily" on mill certificates (search summary of the regulation) [P28].
- **Domestic supply that melts in the US:**
  - SSAB Mobile, AL and Montpelier, IA are EAF melt shops with casters. Mobile has the Q&T line
    [P9][P10].
  - SSAB's US plate-mill brochure lists "AR200, AR235, AR400F" [P9].
  - Since 2017 Mobile has been qualified to make "the full range" of Hardox and Strenx [P11]. A
    $74 million tempering expansion at SSAB Alabama is due in 2027 [P11b].
  - Nucor Invincia is "melted and manufactured in the USA" [P13].
  - CMC's TruWEAR page states no origin [P12].
- **US plate rolled from imported slab exists.** JSW Steel USA's Baytown, TX plate mill
  "traditionally used imported semi-finished slabs" and has been shifting to slab from its
  Mingo Junction, OH melt shop [S22]. It's named only as an example of the route, not as an AR
  source.

---

## 6. Origin: buying only North American steel, slab included

The owner's rule is North American steel only, including the slab. "Made in USA" on a label, a
US mill's name, or a US service center's address doesn't prove that. PennDOT's inspection guide:
"Steel provided by a company with a domestic address does not guarantee that it is domestic"
[S20]. The certificate has to say where the steel was melted and poured.

### 6.1 What each rule means by origin

| Rule | Text | What it requires | Applies to a shop's AR plate? |
|---|---|---|---|
| **FHWA Buy America, 23 CFR 635.410(b)(1)(ii)** | "all manufacturing processes, including application of a coating, for these materials must occur in the United States" [P23] | US only (not Canada or Mexico), every process from the melt. State DOTs write it as "melted and manufactured in the U.S.A." [S20] | Only on federal-aid highway work. Minimal-use exception: "0.1 percent of the total contract cost or $2,500, whichever is greater" (b)(4) [P23] |
| **Build America, Buy America (BABA), 2 CFR 184.3** | Iron or steel products: "all manufacturing processes, from the initial melting stage … through the application of coatings, occurred in the United States" [P22] | US only, from the melt | Federal financial-assistance infrastructure projects |
| **DFARS 252.225-7009, specialty metals (JAN 2023 clause; page shows DFARS Change 5/7/2026)** | Specialty metals "shall be melted or produced in the United States, its outlying areas, or a qualifying country" [P24] | Melt location, in the US or a "qualifying country". The qualifying-country list (DFARS 225.003) wasn't read, so whether Canada or Mexico is on it is unverified. 2 % minimal-content exception (c)(6) | DoD end items. Steel counts as a "specialty metal" if its alloy content exceeds Mn 1.65 %, Si 0.60 % or Cu 0.60 %, or if it contains more than 0.25 % of Al, Cr, Co, Mo, Ni, Nb, Ti, W or V [P24]. **Many AR400 and AR500 plates qualify:** SSAB AR400F allows Cr to 1.00 % and Mn to 1.70 % [P1]; Hardox 400 allows Cr to 2.50 % [P4]. Whether a given heat qualifies depends on its actual analysis on the certificate |
| **DFARS 252.225-7012, Preference for Certain Domestic Commodities (APR 2022)** | Covers food, clothing, tents, fibers, wool and similar items [P25] | – | **Does not cover steel or specialty metals.** The coordinator's prompt grouped it with -7009; it isn't relevant to plate |
| **USMCA rules of origin** (Chapter 4, Annex 4-B) | 72.08–72.16: "A change to heading 72.08 through 72.16 from any heading outside that group". 72.24–72.28: "A change to heading 72.24 through 72.28 from any heading outside that group" [P26] | Tariff shift. **Non-alloy** plate (7208) hot-rolled in North America from imported slab (7207) originates. **Other alloy** plate (7225) from imported alloy slab (7224) does not: both are in the 72.24–72.28 group | Matters when the plate crosses a USMCA border, and as a definition of "North American" |
| **HTS chapter 72 note 1(f), "other alloy steel"** | Includes steel with "0.0008 percent or more of boron", "0.3 percent or more of chromium" or "1.65 percent or more of manganese" [P27] | Classification | Boron-treated Q&T AR plate (Hardox 400 B ≤0.004 %, SSAB AR400F B ≤0.005 %) will usually be "other alloy steel" if its actual B is at least 0.0008 %. A C-Mn AR235 (C ≤0.40, Mn ≤1.50, V ≤0.060) may classify as non-alloy (7208) [P2]. Classification is by actual analysis; a broker decides |
| **Section 232 rates** | "melted and poured" decides the UK 25 % and US 10 % rates [P19] | Melt location | Affects price of imported plate |
| **SIMA import license** | Country of "melt and pour" required on the license [P28] | Melt location, recorded | Data source only |

**Consequences:**

- **Rolling isn't melting.** A plate rolled in the US from Brazilian, Russian or Asian slab fails
  FHWA, BABA and the owner's rule. For alloy AR plate it doesn't originate under USMCA's tariff
  shift either. For non-alloy plate it does originate under USMCA, so **USMCA origin is not a
  sufficient test for the owner's rule**.
- **The owner's rule is stricter than USMCA and looser than FHWA and BABA.** It allows Canada and
  Mexico, but needs the melt in North America. The order must say so in its own words (§6.2).
- **The USMCA protocol (2020) adds a "melted and poured" test for steel bought by automakers**
  from seven years after entry into force: "Such processes include the initial melting and mixing
  and continues through the coating stage" [P26b]. This shows the drafters' own definition of the
  term. It applies only to automotive steel purchases.

### 6.2 How to state it on the purchase order

> **Origin:** Steel shall be melted and poured (cast into slab) in the United States, Canada or
> Mexico, and rolled and heat-treated in the United States, Canada or Mexico. Plate rolled from
> slab melted outside these three countries is not acceptable. The mill certificate shall state
> the country of melt and pour, and the country of rolling and heat treatment, for each heat. A
> supplier's letter is not a substitute.

When a federal-aid or BABA job is involved, replace the clause with "melted and manufactured in
the U.S.A., all manufacturing processes from the initial melting stage through coating in the
United States", and require the statement on the MTR [S20][S21].

### 6.3 How to verify it on the certificate

- **EN 10204 3.1:**
  - The standard's list of certificate content (manufacturer, order, grade, dimensions, results,
    date [P8]) doesn't include country of melt. So the order must ask for it.
  - Check that the manufacturer named is the melting mill, or that both melt shop and rolling
    mill are shown.
  - A certificate from a rolling-only mill names that mill.
- **US MTR to ASTM A6:**
  - A6 governs MTR content only for the product specifications it lists, and AR plate isn't one
    of them (§1.1).
  - Whether A6/A6M-24 requires the country of melt on test reports was **not verified**; the
    standard is paywalled.
  - State DOTs require the statement by their own specifications, not by A6 [S20][S21].
  - Ask for "Melted in: [country] / Rolled in: [country]" on each heat line.
- **Distributor paperwork:**
  - A service center's cert of conformance has to attach the producing mill's certificate.
  - On processed material (cut parts, leveled coil) both the mill and the processor must be named.
  - PennDOT's coil checklist requires "Both the mill and processor must be identified on the
    test report" [S20].
- **Spot checks:** match the heat number on the plate to the heat on the certificate. If the
  certificate names a rolling mill known to buy slab, ask for the slab supplier's certificate.

---

## 7. Purchase specification template

The bracketed values are the shop's choices. Each line gives its basis. Values not chosen by a
source are left for the shop; this report doesn't invent them.

### 7.1 Lines common to all three classes

| # | Line | Basis |
|---|---|---|
| C1 | Product: hot-rolled steel plate, wear-resistant, [thickness] in. ([mm]), [width] × [length] in., or to drawing [no.] | – |
| C2 | Dimensional tolerances per ASTM A6/A6M [edition]; thickness under-tolerance 0.01 in. (0.3 mm), over-tolerance per the A6 table, measured 3/8–3/4 in. from the longitudinal edge [S15][S16]. Or: [EN 10029 Class __] or [producer's thickness guarantee] | [P1][P12][P8] |
| C3 | Flatness: ½ ASTM A6 [or producer class, e.g. Hardox Class C] | [P1][P12][P8] |
| C4 | Surface: free of injurious defects; [EN 10163-2 Class A, subclass 1] if specified | [P4] |
| C5 | Certificate: EN 10204 type 3.1, or a heat-specific mill test report showing: heat number and plate ID; full heat analysis, every element in its own column including B; CEV with formula; measured hardness with method and test location; heat-treatment condition; tensile and Charpy results where ordered. "Typical" values not accepted | [P8][S2] |
| C6 | Marking: each plate stamped (low-stress) or stenciled with producer, grade, heat number and plate ID, traceable to the certificate; rolling direction shown where not stamped | [P8] |
| C7 | **Origin:** melted and poured, rolled and heat-treated in the United States, Canada or Mexico; country of melt and pour, and of rolling, on the certificate for each heat (§6.2) | Owner's rule; [P26][P27] |
| C8 | Approved producers: [list]. Substitution, including another producer's "equivalent", only with written approval | §1.4 |
| C9 | No heating above [producer's limit] after final heat treatment; no hot straightening | [P16] §3.2.3 (armor analogue); producer guides |
| C10 | Cut parts: heat number transferred to each part or bundle tag; cutter's certificate references the mill certificate | [S19][S20] |

### 7.2 AR235 class (as-rolled C-Mn wear plate)

| # | Line | Basis |
|---|---|---|
| A1 | Grade: AR235, made to chemistry, not structural | [P2] |
| A2 | Chemistry, ladle, max %: C 0.40, Mn 1.50, P 0.025, S 0.010, Si 0.35, V 0.060 (SSAB AR235) [or the approved producer's] | [P2] |
| A3 | Hardness: nominal 235 HBW; **if a window is needed, order it** (e.g. 200–280 HBW, SSAB's typical range) and require testing per ASTM A370 on [n] plates per heat. SSAB tests "only when specified" | [P2][S1] |
| A4 | CEV reported (SSAB typical CEV 0.65, CET 0.52) | [P2] |
| A5 | Form: temper-leveled 0.188–0.500 in. or mill plate 0.500–0.750 in. (SSAB) | [P2] |

### 7.3 AR400 class (Q&T, ~400 HBW)

| # | Line | Basis |
|---|---|---|
| B1 | Grade: Q&T abrasion-resistant plate, 400 HBW class [AR400F / Hardox 400 / Invincia 400 / other approved] | [P1][P4][P13] |
| B2 | Hardness: **[360–444] HBW** (accepts SSAB AR400F, Raex 400 and NM400 to 80 mm) or **[370–430] HBW** (accepts Hardox 400, XAR 400, Dillidur 400, NM400 to 80 mm and CMC AR400F; excludes 444-top plate) | [P1][P4][P12][S26]; cross-reference §1.2 |
| B3 | Test: Brinell HBW 10/3000 per ASTM E10 / A370 or EN ISO 6506-1, on a milled or ground surface 0.5–3.0 mm (0.020–0.118 in.) below the plate surface; at least one test per heat and [40 t], test-specimen thickness within [±15 mm] of the plates supplied; value reported | [P1][P4][P5] |
| B4 | Through-hardness: [core ≥90 % of the minimum guaranteed hardness] where the part relies on core hardness (thick liners, machined pockets). Name the test location (mid-thickness) | [P4][P12][P14] |
| B5 | Chemistry max (example SSAB AR400F): C 0.18, Mn 1.70, P 0.025, S 0.010, Si 0.80, Ni 0.50, Cr 1.00, Mo 0.50, B 0.005. Other approved producers: their published maximums | [P1] |
| B6 | CEV (IIW) reported per heat; cap [shop value]. Published typicals for context: SSAB AR400F 0.43 (≤0.750 in.), 0.48 (0.751–1.249 in.), 0.58 (1.250–2.00 in.); CMC 0.58; Hardox 400 max CEV 0.41–0.92 by thickness | [P1][P12][P4] |
| B7 | Toughness, if required: Charpy V at [−40 °F], [longitudinal/transverse], [ft-lb] min average. For context: SSAB AR400F typical 25 ft-lb longitudinal at −40 °F (3/4 in.); CMC 37 ft-lb L / 25 ft-lb T at −40 °F "only when specified" | [P1][P12] |
| B8 | Thickness 2–5 in.: name the producer and its range (Invincia to 6 in.; Hardox 400 to 130 mm). SSAB AR400F stops at 2.00 in.; CMC TruWEAR at 0.500 in. | [P1][P4][P12][P13] |

### 7.4 AR500 class (Q&T, ~500 HBW)

| # | Line | Basis |
|---|---|---|
| D1 | Grade: Q&T abrasion-resistant plate, 500 HBW class [Hardox 500 / Invincia 500 / AR500F of approved producer]. Not armor; not for ballistic use unless certified to [MIL-DTL-46100] | [P5][P13][P16] |
| D2 | Hardness: **[470–530] HBW** to 32 mm (Hardox 500; 450–540 over 32.1 mm) or **[477–534] HBW** (common US range). Reject "450 min / 500 nominal" or open-top offers unless accepted | [P5][S1][S6] |
| D3 | Test: as B3 | [P5] |
| D4 | Through-hardness: as B4 (Hardox ≥90 % of min; one US seller "core hardness 450 min BHN") | [P5][S4] |
| D5 | Chemistry max: the approved producer's published limits. For context, one seller's AR500: C 0.30, Mn 1.15, Si 0.60, P 0.015, S 0.005, Cr 0.65, B 0.0005–0.005 | [S5] |
| D6 | CEV reported per heat; cap [shop value]. Context: Hardox 500 typical CEV 0.51–0.86 by thickness; CMC AR500F 0.61 | forming report |
| D7 | Toughness, if required: as B7 | – |
| D8 | Thickness tolerance: tighter of ASTM A6 or producer guarantee; flatness ½ A6 or Hardox Class C | [P8][P12] |

---

## 8. Corrections and additions to the earlier R33 reports

- **International cross-reference §1.2, "NM: core band stated in the standard":** the core value
  applies only when the buyer asks, by agreement (GB/T 24186-2022 §7.4.1) [S26]. The NM table
  there is otherwise consistent with Table 4 above. That report's source was [S17], a copy of
  the standard; mine is a different copy [S26]. The official record [P15] confirms edition and
  dates only.
- **Forming report §2.1, "AR450F: yes, it exists":** confirmed, with more sellers' ranges (§2).
- **Glossary MAT-ar500 "distributor tables give about 477 to 534":** that range equals
  MIL-DTL-46100E's armor surface-hardness window [P16].

## 9. Not found or not verified

- **Not found:**
  - Any producer or distributor definition of **AR250**.
  - A generic (non-brand) **AR550** range.
  - A primary data sheet for **Nucor Invincia** with test location, chemistry or tolerances; the
    page lists only 400/450/500 Brinell, 3/16–6 in., 72–170 in. wide and to 580 in. long [P13].
  - **Cleveland-Cliffs** and **Algoma** AR data sheets.
  - Current ownership of the **T-1** trademark.
- **Not verified:**
  - **ASTM A6/A6M** current edition (-24 seen, -26 claimed [S15]), and whether its test-report
    clause requires country of melt.
  - **CSA G40.21**'s grade list.
  - **Section 232 Annex I-A** listing of HTS 7225.40 and 7208.
  - The treatment of **Canadian and Mexican plate** under Proclamation 11021.
  - The **DFARS qualifying-country** list.
  - **MIL-DTL-12560K** hardness table (mirror only).
  - Whether a **2019 MIL-DTL-46100 revision** supersedes E Amendment 1.
- **Not found:** whether **EN 10029:2010**'s 2021–2025 review produced a new edition.

---

## Sources

All read 2026-12-04.

**[P] Producer, standards body and government sources:**

- [P1] SSAB AR400F, https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f (no sheet date shown)
- [P2] SSAB AR235, https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235
- [P3] SSAB AR200, https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/200 (values as recorded in the R33 forming report)
- [P4] Hardox 400, https://www.ssab.com/en/brands-and-products/hardox/product-program/400
- [P5] Hardox 500, https://www.ssab.com/en/brands-and-products/hardox/product-program/500
- [P6] Hardox 550, https://www.ssab.com/en/brands-and-products/hardox/product-program/550
- [P7] Hardox 600, https://www.ssab.com/en/brands-and-products/hardox/product-program/600
- [P8] SSAB, *Hardox Guarantees*, 155-EN v5 2026, https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf (US edition: …/155--us--hardox-guarantees--v5--2026.pdf)
- [P9] SSAB Americas, *North American Plate Mills*, https://www.ssab.com/-/media/files/en/americas/north-american-plate-mills_web.pdf (undated)
- [P10] SSAB main production sites, https://www.ssab.com/en/company/about-ssab/business-areas/main-production-sites
- [P11] SSAB press release, 2017-03-06, https://www.ssab.com/en/news/2017/03/the-beast-and-the-beauty-in-the-us
- [P11b] SSAB press release, 2025-04-30, https://www.ssab.com/en-us/news/2025/04/ssab-announces-74-million-investment-to-expand-q-t-steel-production-capacity-at-alabama-facility
- [P12] CMC TruWEAR AR400F, https://www.cmc.com/en-us/what-we-do/america/performance-steel/truwear-ar400f-plate
- [P13] Nucor Invincia, https://nucor.com/invincia
- [P14] Kobelco, *K-TEN AR series*, May 2015 lineup, https://www.kobelco.co.jp/english/products/download/steel-aluminum/pdf/K-TEN_ARseries.pdf
- [P15] GB/T 24186-2022 official records:
  - https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=BBA59170C00C990DC5874F17574C833D
  - https://std.samr.gov.cn/gb/search/gbDetailed?id=EB58F4DA9202B2A2E05397BE0A0A7D33
- [P16] MIL-DTL-46100E (MR) w/Amendment 1, 24 October 2008, Distribution A. Copy hosted by a distributor: https://titussteel.com/wp-content/uploads/2025/01/46100E_spec.pdf
- [P17] astm.org pages:
  - E140-12b(2019)e1: https://www.astm.org/e0140-12br19e01.html
  - E10-23: https://www.astm.org/e0010-23.html
  - A6/A6M-24: https://www.astm.org/a0006_a0006m-24.html
  - A370-24: https://www.astm.org/a0370-24.html
- [P19] Proclamation 11021, 91 FR (April 9, 2026), https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm
- [P20] White House fact sheet, April 2, 2026, https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/
- [P22] 2 CFR 184.3, https://www.law.cornell.edu/cfr/text/2/184.3
- [P23] 23 CFR 635.410, https://www.law.cornell.edu/cfr/text/23/635.410 (eCFR redirected to a bot check)
- [P24] DFARS 252.225-7009 (JAN 2023), https://www.acquisition.gov/dfars/252.225-7009-restriction-acquisition-certain-articles-containing-specialty-metals.
- [P25] DFARS 252.225-7012 (APR 2022), https://www.acquisition.gov/dfars/252.225-7012-preference-certain-domestic-commodities.
- [P26] USMCA Chapter 4, Annex 4-B, https://ustr.gov/sites/default/files/files/agreements/FTA/USMCA/Text/04-Rules-of-Origin.pdf
- [P26b] USMCA Protocol of Amendment, https://ustr.gov/sites/default/files/files/agreements/FTA/USMCA/Protocol-of-Amendments-to-the-United-States-Mexico-Canada-Agreement.pdf (search excerpt)
- [P27] US Census Schedule B 2026, Chapter 72 notes, https://www.census.gov/foreign-trade/schedules/b/2026/c72.pdf (mirrors HTS chapter 72 note 1(f))
- [P28] SIMA melt-and-pour rule, 85 FR 56162 (September 11, 2020), https://www.govinfo.gov/content/pkg/FR-2020-09-11/pdf/2020-19753.pdf; 19 CFR 360.103 (search summaries; full text not opened)

**[S] Secondary sources:**

- [S1] Chatham Steel, AR plate table, https://www.chathamsteel.com/tables/plates-sheets/abrasion-resistant-steel-plate.pdf
- [S2] R. C. Smith, "What is abrasion-resistant material?", *The Fabricator*, 2011-07-21, https://www.thefabricator.com/thefabricator/article/metalsmaterials/what-is-abrasion-resistant-materialr
- [S3] Chapel Steel:
  - AR450F: https://chapelsteel.com/ar450.html
  - T-1 321/360: https://chapelsteel.com/t-1-321-t-1-360.html
- [S4] Clifton Steel, Tensalloy AR500, https://www.cliftonsteel.com/steel-products/wear-impact-resistant-steel/ar500-steel
- [S5] Specialty Steel AR500, https://www.specialtysteel.com/product/ar500-plate/
- [S6] Ameralloy AR500, https://ameralloy.com/product/ar500-steel-plate/
- [S7] Universal Steel America AR500, https://www.universalsteelamerica.com/ar500-plate/
- [S8] Trinity Products AR500F, https://trinityproducts.com/ar500f/
- [S9] Jacklin Steel plate stock list (2026), https://jacklinsteel.com/material-sales/plate-2/
- [S10] American Alloy Steel AR400/450/500, https://www.aasteel.com/ar-400-500/
- [S11] Tell Steel AR500, https://www.tellsteel.com/carbon-steel/hot-rolled-sheet-plate/plate/abrasive-resistance-ar/ar-500
- [S12] EMJ Blue Book, Section F (2007), https://emjmetals.com/pdfs/blue-book/High_Strength_Low_Alloy_Steel_-_Heat_Treated_Construction_Alloy_Steel_-_Abrasion_Resisting_Steels.pdf
- [S13] Eklavya Techno Solutions, E140 table (updated 2026-09-21), https://www.eklavyatech.com/knowledge-hardness-conversion-hrc-hb-hv-tensile-astm-e140.html
- [S14] KasperCalc, E140 chart (2026-11-06), https://kaspercalc.com/posters/rockwell-c-hardness-conversion-chart-steel-letter.pdf
- [S15] Steel Plate Weight Calculator, "ASTM A6 … thickness tolerance" (2026-10-01), https://steelplateweightcalculator.com/blog/astm-a6-steel-plate-thickness-tolerance/
- [S16] ASTM A6 tables reproduced, https://www.regencysteelasia.com/wp-content/uploads/2026/09/ASTM-A-6_A-6M.pdf
- [S17] MIL-DTL-12560K mirror: https://platesheetstripfoilironsteel.emilspec.com/MIL-DTL-12560/page2.html, plus a search summary of page 8
- [S18] Hub-4, "HARDOX – only by SSAB" (2016-03-07), https://hub-4.com/news/hardox-only-by-ssab
- [S19] Solsider, "Genuine Hardox: matching the plate ID to the 3.1 certificate" (2026-11-18), https://solsider.com/en/news/genuine-hardox-marking-certificate/
- [S20] PennDOT Publication 135 (2019), https://www.pa.gov/content/dam/copapwp-pagov/en/penndot/documents/public/pubsforms/publications/pub%20135.pdf
- [S21] Holland & Knight, June 2026, https://www.hklaw.com/en/insights/publications/2026/06/annexed-opportunity-proclamation-provides; also Intsel/Bushwick MTR note (2026-10-10), https://www.bushwickmetals.com/mill-test-report-mtr/
- [S22] Argus and Fastmarkets reporting on JSW Steel USA slab sourcing:
  - https://www.argusmedia.com/en/news-and-insights/latest-market-news/2002168-jsw-texas-plate-pipe-output-up-utilization-low
  - https://www.fastmarkets.com/?p=129741
- [S23] AMS Resources, AR plate, https://amsresources.com/ar-plate-abrasion-resistant-plate/
- [S24] Asteiron "300 AR", http://www.totalpipingsolutions.com/300_ar.html
- [S25] Paragon Steel plate products (2024), https://www.paragonsteel.com/wp-content/uploads/2024/05/PS_Carbon_Plate_Products.pdf
- [S26] GB/T 24186-2022 text copies:
  - https://www.duodown.com/biaozhun/2004135.html
  - http://www.shigate.cn/china/206.html
- [S27] A514 and T-1 references:
  - Olympic Steel, https://www.olysteel.com/t1-vs-a514-vs-ar400
  - AGA, https://galvanizeit.org/knowledgebase/article/ar400-steel-and-t-1-steel (search snippets)
- [S28] DIN Media draft listing, https://www.dinmedia.de/en/draft-standard/din-en-10029/3138630 (search result)
- [S29] iTeh EN 10029:2010, https://standards.iteh.ai/catalog/standards/cen/d2531cf9-1a0c-4a80-afa8-135043d46f7c/en-10029-2010 (search result)
