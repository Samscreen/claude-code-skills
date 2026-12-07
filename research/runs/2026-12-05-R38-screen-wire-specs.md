# Verification: R38 screen wire specifications (2026-12-05)

Research for a small US maker of replacement screen media on the specifications behind woven, piano and shaped screen wire, and how to call the wire out on a drawing and in an ERP description. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33 to R37, and "the
fabricator" in the text is the reader. The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| ASTM E2016-22 is the current edition of the industrial woven wire cloth specification | verified at ASTM's store | [ASTM E2016-22](https://store.astm.org/e2016-22.html) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Screen wire: the specifications behind it, and how to call it out (R38, 2026-12-05)

Research for a small US maker of replacement screen media (woven wire, piano-wire and
self-cleaning screens among them), called here "the fabricator". It covers the wire, the cloth
standards, the weave types, and a drawing and ERP callout form with a source for each element.

Everything here was read on 2026-12-05. Source keys in brackets resolve in [Sources](#sources),
each with its URL. `[S]` marks a secondary source: a distributor, a spring maker quoting a
standard, or a reference book. A screen or wire maker's own page counts as primary for what it
says about its own product. "(inference)" marks a conclusion drawn here, not stated by a source.
**Needs the standard** marks a figure that is only in the paid text.

Earlier research this report builds on and does not repeat:

- **R33-SM**: `research/runs/2026-12-04-R33-screen-media.md`. §2.1 covers ISO 9044 tolerances and
  the E2016 scope, §2.3 the weave table, §2.4 the wire specifications, §3.1 self-cleaning types,
  and §4.3 how a section is ordered.
- **R33-FW**: `2026-12-04-R33-forming-and-welding.md`. §1.1 covers A227, A228, A229 and A313
  chemistry and tensile; §1.2 bend radius.
- **R33-WM**: `2026-12-04-R33-welding-and-materials.md` §6.1 covers the ISO 14315 aperture
  tolerances.
- **R34-SNB**: `2026-12-04-R34-standards-naming-buying.md` §6.2 gives the North American origin
  clause for a purchase order.
- **R36-WSH**: `2026-12-04-R36-wire-screen-hooks.md` §1 covers high-carbon screen wire grades and
  welding.

---

## Summary

1. **No ASTM or ISO standard governs "screen wire" as such.** The wire is bought to a general
   or spring-wire specification:
   - **ASTM A510/A510M-25** for plain high-carbon wire. It sets chemistry, dimensions and
     ordering, but **no tensile unless the order asks for one** [A510p][A510s].
   - **A229/A229M-24** for oil-tempered wire, in two tensile classes [A229s].
   - **A227/A227M-24** for hard-drawn spring wire, in two classes [A227s].
   - **A679/A679M-24** for high-tensile hard-drawn wire [A679s].
   - **A228/A228M-18(2024)e1** for music wire [A228s].
   - **A478-97(2019)** for stainless weaving wire, and **A580/A580M-23** for general stainless
     wire [A478s][A580s].
   - **ASTM A1066 is structural plate, not wire** [A1066s]. R33-SM §2.4 found the same.
2. **ASTM E2016-22 is still the current US cloth standard**, and its free preview defines the
   weaves [E2016p][E2016r]. It defines double crimp, intermediate crimp, lock crimp, flat top
   ("sometimes designated smooth top"), precrimp, triple shute, plain and twill weave, and space
   cloth. It sets wire tolerances (Table 6), mesh tolerances (Table 7), space-cloth opening
   tolerances (Table 8) and roll and delivery rules. The table values **need the standard**.
   Two of its rules shape any callout:
   - "Bolting," "Market" and "Mill" grade names "should not be specified without a wire
     diameter."
   - "the diameter measured after weaving only can be used as a guide."
3. **On the ISO side the order of a designation is fixed: aperture, wire diameter, wire
   material, then weave or crimp type** (ISO 4783-1, -2 and -3; ISO 2194) [I4783-1][I4783-2]
   [I4783-3][I2194]. ISO 4782:1987 sets wire diameters and tolerances. The tolerances run from
   about ±0.12 mm for steel wire of 20 to 25 mm down to about ±0.03 mm near 1 mm. Out-of-round
   may be at most half the tolerance, and a delivery unit must be "one length without any
   knots or any welded or soldered spots" [I4782p].
   - **DIN 4189-1 and DIN 4192-1 (both 1968) are withdrawn.** DIN ISO 4783-2 and DIN ISO 4783-3
     replace them [DIN4189][DIN4192].
   - Their "Form" letters live on only as trade usage, and makers use them inconsistently
     [HS][R33-SM §2.1].
4. **Tensile depends on the specification and the diameter, so a callout without one is
   open.** At 0.250 in:

   | Wire | Tensile at 0.250 in, ksi | Source |
   |---|---|---|
   | A227 Class I | 182 to 210 | [GibA227] |
   | A229 Class I | 185 to 210 | [GibA229-1] |
   | A229 Class II | 211 to 236 | [GibA229-2] |
   | A228 | 230 to 255 | [GibA228] |
   | A679, across its size range | 238 to 350 | [OSC][S] |
   | Haver's spring-steel screen wire | 1,000 to 2,000 MPa (145 to 290 ksi) | [HavAlloy] |

   Proprietary abrasion-resistant wires publish no tensile:
   - TY-GER (W.S. Tyler) [TylerAlloy]
   - Gator Wire (Buffalo Wire Works) [BWW]
   - OptimumWire (Major) [MajorWire]
   - XT (Durex) [Durex]
5. **The example callout is close but leaves four things open.** The example is "WOVEN WIRE
   CLOTH, ASTM E2016, 1.00 IN SQ OPENING, 0.250 IN WIRE, HIGH CARBON (AISI 1065), DOUBLE CRIMP".
   The open items:
   - The edition of each standard.
   - The wire's product specification and condition: hard-drawn to A510 with a stated minimum
     tensile, or oil-tempered to A229 with a class.
   - That a 1 in clear opening is "space cloth," which Table 8 of E2016 tolerances.
   - Origin and the mill certificate.

   The recommended form is in [section 6](#6-recommended-callouts). The 1.000 in x 0.250 in
   example works out to 64 percent open area and about 3.2 lb/ft² (E2016 and ISO 9044 formulas).
   W.S. Tyler lists that pairing as its "Medium" grade for a 1 in opening [Tyler p.11].

---

## 1. The wire specifications

### 1.1 What each specification covers

| Spec, current edition | Covers | What it fixes | What it leaves to the order | Source |
|---|---|---|---|---|
| ASTM A510/A510M-25 | General requirements for carbon and alloy steel wire rods and uncoated coarse round wire, 0.035 to 0.999 in (0.90 to 25 mm), in coils or straightened and cut | Definitions; Steel Wire Gauge table; product-analysis tolerances; diameter, out-of-round, cut-length and burr tolerances (Tables 5 to 8); grades by reference to Guide A1040 | Chemistry grade, mechanical properties, freedom from welds, certification: "The purchaser shall have the option to specify" them | [A510p][A510s][A510ed] |
| ASTM A853-19 | Carbon steel wire for general use, hard drawn or annealed | Tensile by order | | [A853s] |
| ASTM A229/A229M-24 | "two classes of commercial quality round and shaped quenched and tempered steel spring wire"; quality "lower than" A1000 or A230 | Chemistry, tensile by size and class, wrap test, surface, decarburization | Class, size | [A229s] |
| ASTM A227/A227M-24 | Two classes of cold-drawn spring wire "not subject to high stress or requiring high fatigue properties" | Chemistry, tensile, wrap | Class | [A227s] |
| ASTM A679/A679M-24 | High-tensile cold-drawn spring wire for "high static stresses or infrequent dynamic load"; fine pearlite; "not intended" to be metallic coated | Chemistry, tensile by diameter, wrap | | [A679s] |
| ASTM A228/A228M-18(2024)e1 | Music wire, two types, "uniform in mechanical properties" | Tensile, wrap, torsion | | [A228s] |
| ASTM A478-97(2019) | "commonly used types of round stainless steel wire intended especially for weaving and knitting"; annealed, bright annealed or cold drawn | Chemistry, mechanical properties, finish | | [A478s] |
| ASTM A580/A580M-23 | Stainless wire except free-machining types; round and "shape wire in coils only" | Chemistry, condition, tensile | | [A580s] |
| ASTM A555/A555M-16 | General requirements for stainless wire and rods, applying to A313, A478, A580 and others | | | [A555s] |
| ASTM A313/A313M-18(2025) | Stainless spring wire | | | R33-SM §2.4 |
| ASTM A641/A641M-19 | Zinc-coated carbon steel wire, soft, medium and hard temper, for general use; coating classes | | | [A641s] |
| ASTM A764-07(2026) | Metallic-coated hard-drawn carbon spring wire: Type A aluminum, Type B zinc, Type C zinc-aluminum-mischmetal, coated at size or drawn after coating | | | [A764s] |
| ISO 4782:1987, confirmed 2022 | Metal wire for industrial wire screens and woven cloth, 25 to 0.02 mm | R10/R20 diameters, tolerances, appearance, test report | Material, which is not specified | [I4782][I4782p] |

Points that matter for screen work:

- **A510 sets an order of precedence:** "the requirements in the purchase order, on the drawing,
  in the individual specification, and in this general specification shall prevail in the
  sequence named" [A510p §1.2]. A drawing note therefore outranks A510 itself.
- **A510 discourages gauge numbers.** "Since the many gauge systems in use may cause confusion,
  the purchaser is encouraged to specify wire diameters in inches, decimal parts, or metric
  equivalents" [A510p §3.1.1.1]. Screen catalogs still list an "Ind. W.C. Standard" gauge, which
  differs from the Steel Wire Gauge [MidW].
- **A510's ordering information:** quantity, material name, diameter, length if straightened and
  cut, chemical composition, packaging, and the "ASTM designation and date of issue." The options
  include "Mechanical property requirements" and "Freedom from welds made prior to or during wire
  drawing." Its typical order reads "uncoated carbon or alloy steel wire, 0.148 in. (9 ga.)
  diameter, grade 10080" [A510p §4.2].
- **Straightening changes the wire.** "The straightening operation may alter the mechanical
  properties of the wire, especially the tensile strength. The straightening operation may also
  induce changes in the diameter" [A510p §3.1.2.1]. This bears on piano wire bought in
  straightened and cut lengths.
- **A229 explicitly includes "shaped" wire** [A229s], and so does A580 [A580s]. Profile wire for
  shaped-wire or self-cleaning media can therefore be bought to a named specification.
  Suzuki-Garphyttan lists flat and shaped oil-tempered high-carbon wire 1.5 to 20 mm wide [SG].

### 1.2 High-carbon grades as screen makers sell them

| Grade | C, % | Mn, % | Who names it for screens | Source |
|---|---|---|---|---|
| 1055 | 0.50 to 0.60 | 0.60 to 0.90 | Phoenix, "most frequently used" with 1060 and 1070, to A510 | [Phx-HC][S] |
| 1060 | 0.55 to 0.65 | 0.60 to 0.90 | Phoenix | [Phx-HC][S] |
| 1065 | 0.60 to 0.70 | 0.60 to 0.90 | Universal Wire Cloth calls C1065 its "oil tempered" grade; SAE J403 chemistry | [UWC][S]; [SECO][S]; [CapSt1065][S] |
| 1070 | 0.65 to 0.75 | 0.60 to 0.90 | Phoenix | [Phx-HC][S]; [CapSt1070][S] |
| 1080 | 0.75 to 0.88 | 0.60 to 0.90 | Wire makers quote "SAE 1050 to 1095" for quarry screens | [CapSt1080][S]; [SG] |
| A229 oil tempered | 0.55 to 0.85 | 0.30 to 1.20 (Si 0.15 to 0.35) | Phoenix calls it "UNS K07001 Black Oil Tempered MB Spring Steel" | [Phx-OT][S]; [GibA229-1][S] |

- **"AISI 1065" is an old label.** The chemistry tables now sit in SAE J403. Mills and
  distributors write "SAE 1065 / UNS G10650", with A510 for the product [SinoSteel][S][SECO][S].
  A510 points to ASTM A1040 for harmonized grade compositions [A510p §6.1]. The callout below
  therefore uses "SAE 1065 (UNS G10650)".
- **Universal Wire Cloth's split is one maker's usage:** "C1008 (low carbon), C1045 (high
  carbon), and C1065 (oil tempered)" [UWC][S]. "High carbon" does not name a grade.

### 1.3 Tensile ranges by diameter

All values are from Gibbs data sheets, which say they reproduce the ASTM tables, in ksi
[GibA227][GibA228][GibA229-1][GibA229-2][S]. Gibbs adds that "The content in these data sheets is
provided primarily by third-party melting mills"; check against the standard before relying on a
value.

| Diameter, in | A227 Class I | A229 Class I | A229 Class II | A228 music |
|---|---|---|---|---|
| 0.062 (A228: 0.063) | 237 to 272 | 247 to 277 | 278 to 308 | 293 to 324 |
| 0.120 (A228: 0.121) | 210 to 241 | 220 to 250 | 251 to 281 | 263 to 290 |
| 0.192 | 192 to 221 | 195 to 220 | 221 to 246 | 241 to 267 |
| 0.250 | 182 to 210 | 185 to 210 | 211 to 236 | 230 to 255 |
| 0.375 | 167 to 193 | 180 to 205 | 206 to 231 | not in table |
| 0.500 | 156 to 180 | 170 to 195 | 196 to 221 | not in table |
| 0.625 | 147 to 170 | 165 to 190 | 191 to 216 | not in table |

- **A679:** C 0.65 to 1.00, Mn 0.20 to 1.30; minimum tensile 238 to 350 ksi across its size
  range; Rockwell C41 to 60. These are spring makers' summaries [OSC][OptSp][S]. The per-diameter
  table **needs the standard**. Sivaco makes an A679-based wire as a substitute for A229
  Class II [Sivaco].
- **Plain A510 high-carbon wire has no tensile requirement** unless the order sets one [A510p
  §4.2.8.2]. A trade figure of 180,000 to 250,000 psi for screen wire is in R36-WSH §1 [S].
- **Stainless cloth wire:** Haver lists 1.4301 (304) at 500 to 700 MPa and 1.4401 (316) at 550
  to 710 MPa. It rates spring steel "++" for tensile and hardness and "-" for fatigue and
  corrosion [HavAlloy].

### 1.4 Diameter tolerances by diameter

| Source | Range | Tolerance | Note |
|---|---|---|---|
| A228, per Gibbs [GibA228][S] | to 0.010 / 0.010 to 0.028 / 0.028 to 0.063 / 0.063 to 0.080 / 0.080 to 0.250 in | ±0.0002 / ±0.0003 / ±0.0004 / ±0.0005 / ±0.0010 in | |
| A227 and A229, per Gibbs [GibA227][GibA229-1][S] | 0.020 to 0.028 / 0.028 to 0.075 / 0.075 to 0.375 / 0.375 to 0.625 in | ±0.0008 / ±0.001 / ±0.002 / ±0.003 in | |
| A510 coarse round wire, Table 6 | in coils, and straightened and cut, in diameter bands | ± and out-of-round per band | **Needs the standard.** Only unofficial copies were found online; not used |
| A510 Tables 7 and 8 | cut length; burrs on straightened and cut wire | | **Needs the standard** |
| E2016-22 Table 6 | wire before weaving; carbon steel refers to A510, stainless to A555 | | **Needs the standard** [E2016p §5.1] |
| ISO 4782:1987 Table 1 [I4782p] | steel / stainless and non-ferrous: about 25 to 20 mm ±0.12 / ±0.08; about 18 to 12.5 mm ±0.10 / ±0.07; about 11 to 8 mm ±0.08 / ±0.06; about 7 to 5 mm ±0.07 / ±0.05; about 4.5 to 3.15 mm ±0.06 / ±0.04; about 2.8 to 2 mm ±0.05 / ±0.03; about 1.8 to 1.12 mm ±0.04 / ±0.02; near 1 mm ±0.03 / ±0.015 | Out-of-round at most half the tolerance | The preview's scan blurs the band boundaries; confirm a band before use. Steel at 6.3 mm is ±0.07 or ±0.08 mm, about ±0.003 in |

For comparison, Alloy Wire International, a nickel-alloy wire maker, quotes ±0.0020 in from
0.232 to 0.315 in [AWI]. It shows what a precision mill holds, not what screen wire gets.

### 1.5 Straightness

- **No straightness value was found in any public standard text or screen maker's page** for
  piano or harp wire.
- Wire mills sell "Special Straightness Tolerances" and "Special Cast & Helix Tolerances" as an
  extra service [Taub][BetaSt]. The default is therefore whatever the mill does, and a straightness
  the fabricator needs must be on the purchase order (inference).
- A510 tolerances cut length and burrs on straightened and cut wire, but not straightness, as far
  as the preview shows. The rest **needs the standard**.
- One wedge-wire maker gives panel straightness and flatness of 4.00 mm/m and a slot tolerance of
  ±0.050 mm [ProgWW]. That is a panel figure, not a wire figure.

### 1.6 Coatings and conditions

| Term | What it is | Spec to name | Source |
|---|---|---|---|
| Oil tempered | A heat treatment, not a coating: drawn, then "oil quenched and tempered" | A229, class | [A229s]; Major describes the process [MajorWire] |
| Hard drawn or direct drawn | Cold drawn from patented or as-rolled rod | A510 grade, plus a tensile; or A227 or A679 | [A510p][MajorWire] |
| Patented | Rod heat-treated before drawing | Customer specification; Major's OptimumWire | [MajorWire][AMLPC] |
| Galvanized | Zinc, "before or after" weaving | A641 (general, soft to hard temper); A764 Type B for spring-quality wire | [A641s][A764s][Phx-HC][S] |
| Tinned | "often used on mud grade screens" | | [Phx-HC][S] |
| Phosphate or lime coat, soluble oil | Drawing and rust-protection finishes from the mill | | [AMLPC][GibA228] |
| Bright, pickled | Stainless finishes | A478 | [A478s] |

Haver adds that spring-steel wire "cannot be cleaned" and has a rough surface that builds up
fines [HavAlloy].

### 1.7 North American wire sources (spot check, not a survey)

- **ArcelorMittal Long Products Canada** lists [AMLPC]:
  - A229 Classes 1 and 2, 0.080 to 0.500 in.
  - "Screen OT wire" to customer specification, 0.161 to 0.300 in.
  - High-carbon 1045 to 1087 "Screen Wire" to customer specification.
  - A228 and A227.
- **Nucor wire rod mills** roll grades 1006 to 1090 at their Nebraska mill [Nucor][S].
- **Charter Steel** makes rod and wire in Wisconsin and Ohio [Charter]. Its high-carbon screen
  grades were not checked.
- **Not checked:** Insteel, Keystone, Sumiden Wire, and Rolled Alloys (a nickel-alloy supplier,
  not a screen-wire source as far as this search found).
- For a North American melt requirement, adapt R34-SNB §6.2's clause from "slab" to "billet and
  rod." Gibbs' data comes "primarily by third-party melting mills" and states no origin [GibA227].

---

## 2. The cloth standards

### 2.1 ASTM E2016-22 (current; no newer edition found)

From the free preview [E2016p]; edition status from [E2016s][E2016r]:

- **Scope:** woven cloth "for general use including the separation of particles."
  - Excludes filter or Dutch weave, fourdrinier, galvanized hardware cloth, insect screening,
    spiral weave, test-sieve cloth and welded cloth.
  - Inch-pound units are the standard.
  - "Developed based on obsolete Federal RR-W-360A."
- **Mesh:** "the number of wires or openings per linear inch (25.4 mm), counted from the center
  of any wire to a point exactly 1 in. (25.4 mm) distant."
- **Space cloth:** "designated by the width of the open spaces between the inside faces of
  adjacent parallel wires, expressed in inches or the metric equivalent." A 1 in square opening
  is space cloth, toleranced by Table 8.
- **Width opening:** "distance between two parallel adjacent warp or shute wires, measured in the
  projected plane"; Opn = (1/M) − D.
- **Percent open area:** OA = (1 − M_w D_w)(1 − M_s D_s)(100).
- **Weight:** about 72πρMD² lb/ft² for square mesh, ρ = 0.2836 lb/in³ for plain steel, "without
  consideration for crimp."
- **Grades:** "Bolting Grade," "Market Grade" and "Mill Grade" designations "are often misused;
  and should not be specified without a wire diameter, as the designations have become
  non-standard."
- **Wire tolerance:** in Table 6, applied to wire **before** weaving; "the diameter measured after
  weaving only can be used as a guide of the original nominal diameter."
- **Mesh tolerance:** Table 7, warp and shute separately.
- **Space-cloth opening tolerance:** Table 8.
- **Blemishes:** Table 9 and Annex A1.
- **Defective opening:** Table 10. "For heavy double crimp meshes (less than 50 % open area), a
  negative tolerance is not applicable."
- **Delivery:**
  - Roll 100 ft ±10 ft, up to three pieces, none under 10 ft.
  - Quantity ±10 percent.
  - Width per Table 11.
  - Cloth "may be curled," which matters for flatness.
  - Squareness is "normally" expected.
  - "The depth of crimp generally differs between the warp and shute wires."

The numbers in Tables 6 to 11 **need the standard**. A full E2016 copy turned up on a company
site and was not used.

### 2.2 ISO 9044, 14315, 4783 and 2194; DIN

| Standard | Status (ISO page) | Use | Source |
|---|---|---|---|
| ISO 9044:2016 | Edition 3; confirmed 2021; at "close of review" (90.60) in the 2026 review | Woven cloth with square apertures up to 16 mm: tolerances Y, s0, X (R33-SM §2.1) | [I9044] |
| ISO 14315:1997 | Current | Pre-crimped and pressure-welded screens 1 to 125 mm. Aperture tolerance at 16 < w ≤ 31.5 mm: average ±3.5 %, maximum +8 %; wire after weaving "untoleranced" (R33-WM §6.1) | R33-WM |
| ISO 4783-1:1989 | Confirmed 2022 | Designation order: a) width of aperture w; b) diameter of wire d; c) material of wire; d) type of weave (4783-2) or type of crimp (4783-3). Open area A0 = 100 (w/(w+d))² | [I4783-1][I4783-1p] |
| ISO 4783-2:1989 | Confirmed 2022 | Preferred combinations, woven cloth 16 to 0.02 mm | [I4783-2] |
| ISO 4783-3:1981 | Confirmed 2023 | Preferred combinations, pre-crimped and pressure-welded screens 125 to 1 mm. Its Table 1 gives screen types and mass factor f | [I4783-3][I4783-3p] |
| ISO 2194:1991 | Current | Woven cloth "designated by the nominal size of the apertures w, the type of weave, and the nominal diameter d and the material of the wire"; R10 sizes preferred, then R20 and R40 | [I2194][I2194p] |
| DIN 4189-1:1968 | Withdrawn; replaced by DIN ISO 4783-2 (1995 and 1996) | | [DIN4189] |
| DIN 4192-1:1968, "woven, precrimped or welded wire cloth of high tensile steel, dimensions" | Replaced by DIN ISO 4783-3 (1995 and 1996) | | [DIN4192] |

**ISO 4783-3 Table 1, partly read** from the French preview [I4783-3p]. It closes part of a gap
R33-SM left open.

| Type | Construction (translated) | f |
|---|---|---|
| A | One crimp in each direction, warp and weft (double crimp) | 1.00 |
| next row | One crimp in the weft, double or multiple in the warp | 1.03 |
| next row | Double or multiple crimp in both directions | not legible |
| last row | "... forming a flat surface on one face" (flat top) | not legible |

The letters after A and the remaining factors were not legible. The mass formula is
ρA = d²ρf / (618.1 (w + d)), with ρ = 7,850 kg/m³ for plain or carbon steel and 7,800 for
stainless.

**DIN "Form" letters are not a reliable callout.**

- An Austrian maker sells "DIN 4192 Form A" square and rectangular mesh, "Form B" long mesh,
  "Form C" thin-wire grid and "Form E" wire grid [HS].
- The German letters cited in R33-SM §2.1 assign the letters differently.
- Both are trade usage of withdrawn standards (inference).

---

## 3. Weave types and how each is specified

Definitions are from E2016 [E2016p]. Use guidance is from makers [Tyler][Comp][Bank][BWW-FT]
[Durex][MajorWoven].

| Weave | E2016 definition | ISO 4783-3 type | When makers use it | What to state in the callout |
|---|---|---|---|---|
| Plain (plain crimp) | "warp wires and shute wires pass over one and under one wire in both directions" | (woven cloth, 4783-2) | Tyler: "Most specifications 10 mesh and finer"; coarse up to 3/4 in opening and 0.148 in wire possible | PLAIN WEAVE |
| Double crimp | "approximately equal corrugations in both the warp and shute wires to lock the wires in position" | A, f = 1.00 | Compass: "medium to heavy wire in relation to screen opening size"; Banker: plain crimp is "most common when Mesh to Diameter (MD) Ratios are 4:1 or less" | DOUBLE CRIMP |
| Intermediate crimp | "precrimped wire cloth with extra crimps or corrugations between the points or intersection"; "Sometimes designated intercrimp or multiple crimp" | probably the 1.03 row (inference) | Tyler: "twice as many crimps ... than does a standard double crimp"; used "where open area is important"; Banker designates I3, I5, I7 by intersection skip, "practical only at MD ratios of 6:1 or more" | INTERMEDIATE CRIMP, and the skip count if it matters |
| Lock crimp | "precrimped wire cloth with deep crimps at points of intersection to lock the wires securely in place" | | Compass: "light to medium wire in relation to screen opening size"; Banker: "practically any MD ratio of 4:1 and greater" | LOCK CRIMP |
| Flat top (smooth top) | "deep crimps, as in lock crimp, except that all crimps are on the underside of the cloth, leaving the top surface all in one plane" | the flat-surface row | Buffalo: from 5/8 in space up; "Pay Attention to Installation (Flat Side Up)"; abrasive feed | FLAT TOP, FLAT SIDE UP, shown on the drawing |
| Triple shute (long slot) | "three shute wires inserted adjacent to each other, often constructed in conformance with precrimp rectangular" | | Durex: long slot reduces "plugging and blinding"; Integrity offers 1, 1.5, 2, 3 and 4 in long openings [Integ] | Slot width x slot length, wire(s), TRIPLE SHUTE, **slot direction relative to the hooks** (Tyler "RA" right angle or "SP" parallel) |
| Rectangular (off-count) mesh | "different number of wires in the warp and shute, producing rectangular openings" | | Durex rectangular openings 0.028 to 3 in | Both openings, both wires, slot direction |
| Twill | "over two and under two wires in both directions" | (4783-2) | Fine cloth | TWILL |
| Precrimp | "both the warp and shute wires crimped before weaving" | | Tyler: "very accurate openings ... generally preferred for vibrating screen sections" | Implied by the crimp names above |

The mesh-to-diameter ratio (MD) is pitch divided by wire diameter [Bank]. The 1.000 x 0.250 in
example has MD = 1.25 / 0.25 = 5. That puts it in the band where makers use both double and lock
crimp (inference from [Bank][Comp]). The callout should therefore name one.

---

## 4. Self-cleaning, harp and piano-wire screens

No ASTM, ISO, EN or DIN product standard covers them. R33-SM §3.1 found the same, and nothing new
turned up. What makers publish:

- **Wire.** Makers use spring steel, stainless and, for harp screens, "chromium steel (stainless)
  and chrome-nickel steel (acid-proof)" [Prog].
  - Major's tensioned FLEX-MAT comes in 304 stainless or OptimumWire, 0.047 to 0.362 in wire
    [MajorFMT].
  - Haver sells it in "High Carbon OptimumWire or ... stainless steel" [HavFM].
  - Durex Vibraspan comes as straight wire or intercrimp [DurexOv].
- **Opening.** Progress defines the working opening of wavy-wire types as "the diameter of the
  circle written into this opening" (inscribed circle) [Prog]. Major applies a stretch allowance
  to Series D and S at small openings, but straight-wire Series L and T "cannot be stretched"
  [MajorFAQ].
- **Type names.** Geha-Laverman labels its types "TYPE Q / D / Z (DIN 4185/3)": diamond square,
  triangle with straight wire, and zig-zag [Geha]. DIN 4185-3:2000 is terms and symbols only
  (R33-SM §3.1).
- **Polyurethane strips** must sit on the machine's bar rails [HavFM][Prog]. Dimension them from
  the panel centerline (R33-SM §3.1).

So the callout must state:

- the opening and its definition (inscribed circle, or clear gap for straight wire);
- the wire diameter;
- the wire specification and class;
- the type (diamond, triangle, zig-zag, straight);
- the strip material, hardness and positions;
- the tension direction.

---

## 5. Worked numbers for the example (1.000 in square opening, 0.250 in wire)

| Quantity | Value | Method |
|---|---|---|
| Pitch | 1.250 in; 0.8 mesh | w + d; E2016 [E2016p] |
| Open area | 64 % | E2016 eq. 1, or ISO 4783-1 [E2016p][I4783-1p] |
| Weight, plain steel | 3.21 lb/ft² | 72πρMD² with ρ = 0.2836 [E2016p] |
| Weight, ISO | 16.1 kg/m², about 3.30 lb/ft² | ρA = 12.7 d²/(w+d), d and w in mm (R33-SM §2.1) |
| Catalog check | 3.26 lb/ft², 64.0 % | Universal Wire Cloth, 1 in space, 0.250 in HC [UWC-spec][S] |
| Tyler grade | "Medium (C)": 1 in with 0.250; Medium Heavy 0.3125; Heavy 0.375; Medium Light 0.207 | [Tyler p.11] |
| Opening tolerance, ISO 14315 | average ±3.5 % (±0.035 in); maximum single +8 % (+0.08 in) | R33-WM §6.1 |
| Opening tolerance, E2016 Table 8 (over 3/4 to 1 in) | **needs the standard** | [E2016p] |
| Maker claim | Major woven: "stringent wire opening of ±3%" | [MajorWoven] |
| Wire tolerance, A229 at 0.250 | ±0.002 in | [GibA229-1][S] |
| Tensile, 0.250 in | A229 Cl I 185 to 210 ksi; Cl II 211 to 236 ksi; A227 Cl I 182 to 210 ksi | §1.3 |

---

## 6. Recommended callouts

### 6.1 Element by element

| # | Element | Write | Why, with source |
|---|---|---|---|
| 1 | Noun | WOVEN WIRE CLOTH (or SCREEN SECTION, WOVEN) | ERP sorting (inference) |
| 2 | Cloth standard and edition | ASTM E2016-22 (US), or ISO 9044:2016 (up to 16 mm), or ISO 14315:1997 (pre-crimped, 1 to 125 mm) | E2016 is the only US mesh-count standard [E2016s]; A510 asks for "designation and date of issue" [A510p §4.2.7] |
| 3 | Opening | 1.000 IN SQUARE OPENING (SPACE CLOTH), decimals; or N MESH for fine cloth | E2016 defines space cloth and mesh [E2016p] |
| 4 | Wire diameter | 0.250 IN DIA, decimal, never gauge | [A510p §3.1.1.1][E2016p §5.1][I4782p] |
| 5 | Wire material and specification | Hard drawn: HIGH-CARBON STEEL, SAE 1065 (UNS G10650), ASTM A510/A510M-25, HARD DRAWN, MIN TENSILE ___ KSI. Oil tempered: OIL TEMPERED, ASTM A229/A229M-24 CLASS I (or II). Stainless: TYPE 304, ASTM A478-97(2019) | A510 has no tensile unless ordered [A510p §4.2.8.2]; A229 has classes [A229s]; A478 is the weaving-wire specification [A478s]. Tyler: "Where no specific type is specified, it is assumed that Type 300 is acceptable" [Tyler p.9] |
| 6 | Weave or crimp | DOUBLE CRIMP, LOCK CRIMP, FLAT TOP (FLAT SIDE UP), INTERMEDIATE CRIMP, TRIPLE SHUTE | E2016 §3.2.17 [E2016p]; flat side up [BWW-FT] |
| 7 | Slot direction (slots only) | SLOTS PARALLEL TO HOOKS (SP) or AT RIGHT ANGLE (RA) | [Tyler p.12] |
| 8 | Tolerances | OPENING AND WIRE TOLERANCES PER ASTM E2016-22 (or ISO 14315 / ISO 9044); WIRE DIA CHECKED BEFORE WEAVING (MILL CERT) | E2016 §5.1 [E2016p] |
| 9 | Reference values | OPEN AREA 64% REF; WT 3.2 LB/FT² REF | §5 |
| 10 | Finish or coating | e.g. GALVANIZED AFTER WEAVING; or BRIGHT, UNCOATED | §1.6 |
| 11 | Origin and certificate | WIRE ROD MELTED AND ROLLED, AND WIRE DRAWN, IN USA, CANADA OR MEXICO; MILL TEST REPORT WITH HEAT CHEMISTRY AND TENSILE REQUIRED | R34-SNB §6.2, adapted |
| 12 | Fabricated section only | OCW or ICW, length along flow, hook type and angle, crown, strip positions | R33-SM §4.3 |

### 6.2 Templates

**Drawing note, woven cloth, US:**

```
WOVEN WIRE CLOTH PER ASTM E2016-22:
1.000 IN SQUARE OPENING (SPACE CLOTH) x 0.250 IN DIA WIRE, DOUBLE CRIMP.
WIRE: HIGH-CARBON STEEL SAE 1065 (UNS G10650) PER ASTM A510/A510M-25,
HARD DRAWN, MIN TENSILE ___ KSI [or: OIL TEMPERED PER ASTM A229/A229M-24 CLASS I].
OPENING AND WIRE TOLERANCES PER ASTM E2016-22. OPEN AREA 64% REF. WT 3.2 LB/FT2 REF.
WIRE ROD MELTED AND ROLLED, WIRE DRAWN, IN USA/CANADA/MEXICO. MTR REQUIRED.
```

**Drawing note, metric customer** (ISO 4783 order: aperture, wire, material, type):

```
WIRE SCREEN ISO 14315 - w 25 x d 6.3 - SPRING STEEL WIRE (or 1.4301) - TYPE A (DOUBLE CRIMP)
```

**ERP part descriptions.** Put the noun first, keep the field order fixed, use decimal inches,
and use one abbreviation set (inference). R33-epicor-engineering found PartDescription is long
text, so length is not the limit; consistency is.

```
CLOTH, WOVEN, 1.000 SQ OPG x .250 WIRE, HC SAE1065 A510, DBL CRIMP, ROLL
CLOTH, WOVEN, 1.000 SQ OPG x .250 WIRE, OT A229 CL1, DBL CRIMP, ROLL
CLOTH, WOVEN, .500 x 2.000 SLOT x .148 WIRE, OT A229 CL1, TRIPLE SHUTE, ROLL
WIRE, HC STEEL, .250 DIA, SAE1065, A510, HARD DRAWN, COIL
WIRE, SPRING, .192 DIA, OIL TEMPERED, A229 CL1, STR & CUT 72.00
SCREEN SECTION, WOVEN, 1.000 SQ x .250 OT A229, DBL CRIMP, 48.00 OCW x 96.00, SIDE TENS
SCREEN SECTION, SELF-CLEAN DIAMOND, .250 OPG (INSCR) x .120 OT A229, PU STRIPS, 48.00 OCW x 96.00
```

Keeping opening, wire, material and weave also as separate part attributes or UD fields, and
building the description from them, would stop two spellings of the same cloth (inference).

---

## What this means for the fabricator

1. **Rewrite the example before it reaches a drawing template.**
   - Add the edition of each standard.
   - Replace "AISI 1065" with "SAE 1065 (UNS G10650) per ASTM A510/A510M-25" and a minimum
     tensile, or switch to A229 with a class.
   - Say "space cloth," and make all values decimal.
2. **Decide what "high carbon" and "oil tempered" mean in-house, and write it once.**
   - Two suppliers can ship 1045 and 1065 under the same words [UWC].
   - A229 gives a tensile window per diameter. Plain A510 wire gives none unless ordered.
3. **Ask each wire supplier for the specification it actually certifies to.** For the
   proprietary wires (TY-GER, Gator Wire, OptimumWire, XT, NIA), ask for a typical tensile and
   hardness, since none is published.
4. **Put straightness on the purchase order for piano and harp wire.** No standard default was
   found, and A510 says straightening can change both tensile and diameter.
5. **For stainless cloth, name the type and A478.** An unspecified "stainless" may arrive as any
   300-series type [Tyler].
6. **Measure wire on incoming coils or rely on the mill certificate, not on woven cloth.**
   E2016 treats a diameter measured after weaving as a guide only.
7. **For metric customers, use the ISO order w x d, material, type**, and cite ISO 14315 above
   16 mm or ISO 9044 below. Do not use DIN 4189 or 4192 Form letters.
8. **Buy E2016-22 and A510/A510M-25** (about $109 and $72 at ASTM [E2016s][A510ed]) so the
   tolerance tables can go into the drawing template.

---

## Not found or unverified

- **Needs the standard:**
  - A510 Tables 5 to 8 (diameter, out-of-round, cut length and burr tolerances).
  - E2016-22 Tables 2 to 11 (normal ranges, wire, mesh, space-cloth opening, blemishes,
    defective opening and roll width tolerances).
  - The A679 tensile table and A478 property tables.
  - The tensile tables of A227, A228 and A229 as ASTM prints them. The values above are from
    distributor data sheets.
- **Unofficial full copies** of A510 and E2016 appeared in search results (company sites and a
  document site). They were not used.
- **ISO 4782 tolerance bands:** the preview's scan blurs which diameters share a tolerance;
  the values in §1.4 are approximate.
- **ISO 4783-3 Table 1:** type letters after A, and factors for the multiple-crimp and flat-top
  rows, were not legible.
- **Straightness** for piano or harp wire: no standard or maker value found.
- **Proprietary abrasion-resistant wires** (TY-GER, Gator Wire, OptimumWire, Durex XT, Haver
  NIA): no tensile, hardness or chemistry published. Haver gives NIA only as spring steel
  1.0586, 1,000 to 2,000 MPa [HavAlloy].
- **North American mills:** Insteel, Keystone, Sumiden Wire and Charter Steel's high-carbon
  screen-wire offerings were not checked. Rolled Alloys was not checked and is unlikely to be
  relevant.
- **ISO 9044:2016** is at "close of review" in the 2026 cycle. Whether it will be confirmed or
  revised is not known.
- **The callout templates** are a recommendation built from the sources, not a published industry
  format.

---

## Sources

All read 2026-12-05. `[S]` = secondary.

- [A510p] ASTM A510/A510M-20 official preview (iTeh catalog sample; scope, §3 terms, §4 ordering, Table 1 gauge, §6.1 grades): https://standards.iteh.ai/catalog/standards/astm/db3eb4c1-470b-464e-a28b-59abcf54605a/astm-a510-a510m-20
- [A510s] ASTM A510/A510M store page (abstract): https://store.astm.org/a0510_a0510m-20.html
- [A510ed] A510/A510M-25 current (BSI 2025-06-01; ASTM store page lists $72): https://store.astm.org/a0510_a0510m-25.html ; https://knowledge.bsigroup.com/products/standard-specification-for-general-requirements-for-wire-rods-and-coarse-round-wire-carbon-steel-and-alloy-steel-2
- [A229s] ASTM A229/A229M-24 store page: https://store.astm.org/a0229_a0229m-24.html
- [A227s] ASTM A227/A227M-24 store page: https://store.astm.org/a0227_a0227m-24.html
- [A228s] ASTM A228/A228M-18(2024)e1 store page: https://store.astm.org/a0228_a0228m-18r24e01.html
- [A679s] ASTM A679/A679M-24 store page: https://store.astm.org/a0679_a0679m-24.html
- [A580s] ASTM A580/A580M-23 store page: https://store.astm.org/a0580_a0580m-23.html
- [A478s] ASTM A478-97(2019) store page: https://store.astm.org/a0478-97r19.html
- [A555s] ASTM A555/A555M-16 store page: https://store.astm.org/a0555_a0555m-16.html
- [A641s] ASTM A641/A641M-19 store page: https://store.astm.org/a0641_a0641m-19.html
- [A764s] ASTM A764-07(2026) store listing and scope [S, search summary]: https://store.astm.org/a0764-07r26.html
- [A853s] ASTM A853-19 store page: https://store.astm.org/a0853-19.html
- [A1066s] ASTM A1066/A1066M-22 store page: https://store.astm.org/a1066_a1066m-22.html
- [E2016p] ASTM E2016-22 official preview (iTeh catalog sample): https://standards.iteh.ai/catalog/standards/astm/9f46d50a-b8ec-4da2-afc9-eca5c2516d00/astm-e2016-22
- [E2016s] ASTM E2016-22 store page ($109): https://store.astm.org/e2016-22.html
- [E2016r] ANSI "Most recent" E2016-22 [S]: https://webstore.ansi.org/standards/astm/astme201622
- [I9044] ISO 9044:2016 catalog page: https://www.iso.org/standard/62411.html
- [I4783-1] ISO 4783-1 catalog page: https://www.iso.org/contents/data/standard/01/07/10761.html
- [I4783-1p] ISO 4783-1:1989 preview (iTeh): https://cdn.standards.iteh.ai/samples/10761/2127b2f8451b4f07b0aacd67b80bcced/ISO-4783-1-1989.pdf
- [I4783-2] ISO 4783-2:1989 catalog page: https://www.iso.org/standard/10763.html
- [I4783-3] ISO 4783-3:1981 catalog page: https://www.iso.org/standard/10764.html
- [I4783-3p] ISO 4783-3:1981 previews (SIST, French; iTeh SIST, English): https://preview.sist.si/sist-preview/10764/07b862b9c7ec49939290c1340f27ac2a/ISO-4783-3-1981.pdf ; https://cdn.standards.iteh.ai/samples/10764/a86a75194e304ba7801c4b39227a08f8/SIST-ISO-4783-3-1999.pdf
- [I4782] ISO 4782:1987 catalog page: https://www.iso.org/standard/10759.html
- [I4782p] ISO 4782:1987 preview (SIST): https://preview.sist.si/sist-preview/10759/a869ebe16acf49809e8d125d9c13d025/ISO-4782-1987.pdf
- [I2194] ISO 2194:1991 catalog page: https://www.iso.org/standard/6995.html
- [I2194p] ISO 2194:1991 preview (iTeh): https://cdn.standards.iteh.ai/samples/iso/iso-2194-1991/87e832a13b9a4a51a0ad769b05913606/iso-2194-1991.pdf
- [DIN4189] DIN 4189-1:1968 (withdrawn): https://www.dinmedia.de/en/standard/din-4189-1/1864827
- [DIN4192] DIN 4192-1:1968 (replaced): https://www.dinmedia.de/de/norm/din-4192-1/1863953
- [HS] Hutter & Schrantz, "Langmasche DIN 4192 Form B" product list: http://www.industriesiebe.at/industriesiebe/de/Drahtgewebe/langmasche-din-4192-form-b.php
- [GibA227] Gibbs, Hard Drawn MB Spring Wire Class I data sheet [S]: https://www.gibbswire.com/wp-content/uploads/2023/03/Gibbs-Datasheet-Wire-11-Hard-Drawn-MB.pdf
- [GibA228] Gibbs, Phosphate Coated Music Wire data sheet [S]: https://www.gibbswire.com/assets/PMW%20-phos%20coated%20music%20wire.pdf
- [GibA229-1] Gibbs, Oil Tempered MB Class I data sheet [S]: https://www.gibbswire.com/wp-content/uploads/2025/08/Gibbs-Datasheet-Wire-14-Oil-Tempered-MB.pdf
- [GibA229-2] Gibbs, Oil Tempered MB Class II data sheet [S]: https://www.gibbswire.com/wp-content/uploads/2025/08/Gibbs-Datasheet-Wire-15-Oil-Tempered-MB-II.pdf
- [OSC] Oshkosh Coil Spring, spring wire grade reference, rev. Oct 2026 [S]: https://www.oshkoshcoilspring.com/_files/ugd/ead8ea_8faf2417657b48a39b7e1cd07bef36d0.pdf
- [OptSp] Optimum Spring, High Tensile Hard Drawn A679 [S]: https://optimumspring.com/technical_resources/materials/carbon_steels/high_tensile_hard_drawn_679_spring_wire.aspx
- [Sivaco] Sivaco, Torsion Pro tech sheet: https://sivaco.com/wp-content/uploads/2024/05/sivaco-torsion-pro-tech-sheet.pdf
- [AWI] Alloy Wire International technical brochure: https://www.alloywire.us.com/wp-content/uploads/2025/07/AWI-Technical-Brochure.pdf
- [Phx-HC] Phoenix Wire Cloth, High Carbon Steel Wire Mesh [S]: https://phoenixwirecloth.com/high-carbon-steel-wire-mesh/
- [Phx-OT] Phoenix Wire Cloth, Oil Tempered Steel Wire Mesh [S]: https://phoenixwirecloth.com/oil-tempered-steel-wire-mesh/
- [UWC] Universal Wire Cloth, technical data sheets [S]: https://www.universalwirecloth.com/wp-content/uploads/2022/03/Technical-Data-Sheets-Updated1.pdf
- [UWC-spec] Universal Wire Cloth, specifications list [S]: https://www.universalwirecloth.com/all-specifications/
- [SECO] SECO/WARWICK Heat Treating Data Book, citing ASM Handbook Vol. 1 Table 12 [S]: https://www.secowarwick.com/wp-content/uploads/2017/03/HeatTreatingDataEBook.2011.pdf
- [SinoSteel] SAE 1065 wire rod page, SAE J403 and A510/A510M-25 [S]: https://sinosteelsd.com/sae-1065-wire-rod/
- [CapSt1065], [CapSt1070], [CapSt1080] Capital Steel grade pages [S]: https://capitalsteel.net/products/1065-hot-rolled-wire-rod ; https://capitalsteel.net/products/1070-hot-rolled-wire-rod ; https://capitalsteel.net/products/1080-hot-rolled-wire-rod
- [SG] Suzuki-Garphyttan, High carbon wire: https://www.suzuki-garphyttan.com/wire-products/high-carbon/
- [AMLPC] ArcelorMittal Long Products Canada brochure, Aug 2024, pp. 30-31: https://online.flippingbook.com/view/923617654/30-31/
- [Nucor] Nucor Product Reference Guide (via distributor host) [S]: https://nugentec.com/content/tds/Nucor_Complete_ProdRefGuide_150dpi.pdf
- [Charter] Charter Steel SBQ product guide: https://sbq.chartersteel.com/wp-content/uploads/2024/11/SBQ_Product_Guide.pdf
- [Taub] Taubensee Steel & Wire, Bright Basic and high-carbon wire: https://www.taubensee.com/products/bright-basic-industrial-quality/ ; https://www.taubensee.com/product-category/high-carbon-wire/
- [BetaSt] Beta Steel, High Carbon Wire: https://www.betasteel.com/products/high-carbon-steel-wire.html
- [Tyler] W.S. Tyler Wire Cloth Handbook (pp. 6-12): https://oh.haverboecker.com/wp-content/uploads/2024/05/WSTyler-WIre-Cloth-Handbook.pdf
- [TylerAlloy] W.S. Tyler, screen section alloy selection (2024-08-23): https://blog.wstyler.com/woven-wire/screen-section-alloy
- [HavAlloy] Haver & Boecker, "The right alloy" (07-2026): https://www.haverboecker.com/fileadmin/HaverBoecker/DieDrahtweber/03_documents/01_pdf/Industriesiebe/Industriesiebe-Werkstoffe_07-2026_en.pdf ; industrial wire screens brochure: https://www.haverboecker.com/fileadmin/HaverBoecker/DieDrahtweber/03_documents/01_pdf/Industriesiebe/Industriesiebe-Broschuere_en.pdf
- [HavFM] Haver & Boecker, FLEX-MAT vibrating wire screens: https://www.haverboecker.com/en/products/wire-mesh-products/industrial-wire-screens/flex-matr-vibrating-wire-screens/
- [MajorWire] Major, FLEX-MAT high-vibrating wire screens (wire processes): https://www.majorflexmat.com/product/flex-mat-high-vibrating-wire-screens/ ; "What's in a Wire?" (2023): https://www.majorflexmat.com/whats-in-a-wire/
- [MajorWoven] Major, Woven Screen: https://www.majorflexmat.com/product/woven-screens/
- [MajorFMT] Major, Tensioned Series sales sheet (2026): https://www.majorflexmat.com/wp-content/uploads/2026/10/MAJOR_FMT_SALESHEET_en.pdf
- [MajorFAQ] Major, technical FAQ: https://www.majorflexmat.com/en-resources/technical-information/
- [BWW] Buffalo Wire Works, Woven Wire and Wire Screening Media: https://www.buffalowire.com/product-families/woven-wire ; https://www.buffalowire.com/categories/wire-screening-media
- [BWW-FT] Buffalo Wire Works, Flat Top: https://www.buffalowire.com/product-families/flat-top
- [Durex] Durex Products, Woven Wire Screens: https://durexproducts.com/products/screen-media/woven-wire-screens/
- [DurexOv] Durex Products, screen media overview (2026): https://durexproducts.com/wp-content/uploads/2026/08/Durex-Products-Screen-Media-Overview.pdf
- [Comp] Compass Wire, Wire Cloth Weave Styles: https://www.compasswire.com/specs-and-resources/wire-cloth-weave-styles/
- [Bank] Banker Wire, Woven Wire Basics: https://bankerwire.com/industrial-woven-wire-mesh/woven-wire-basics/
- [Integ] Integrity Woven Wire, Mesh Types: https://integritywovenwire.com/mesh-types/
- [MidW] Midwestern Industries, Wire Cloth Book (how to order; gauge note) [S]: https://midwesternind.com/pdf/Wire-Cloth-Book.pdf
- [Prog] Progress Eco, Harp and Piano screens (2022): https://progress-screens.com/wp-content/uploads/progress-harp-piano-screens-en-eco-sa-012022.pdf
- [ProgWW] Progress Eco, Wedge wire screens (2022): https://progress-screens.com/wp-content/uploads/progress-wedge-wire-screens-tubes-en-eco-sa-012022-1.pdf
- [Geha] Geha-Laverman, Screen systems: https://www.geha-laverman.com/en/product-range/screen-systems/
- Earlier research in this repository: R33-SM, R33-FW, R33-WM, R34-SNB, R36-WSH and R33-epicor-engineering, under `research/runs/`, as named at the top.
