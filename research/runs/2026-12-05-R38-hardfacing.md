# Verification: R38 hardfacing and overlay (2026-12-05)

Research for a small US maker of replacement screen media on hardfacing, overlay plate and wear-part repair: processes, alloys, codes, testing and fume safety. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33 to R37, and "the
fabricator" in the text is the reader. The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| OSHA's permissible exposure limit for hexavalent chromium is 5 µg/m³ (29 CFR 1910.1026) | stated as R35 recorded it; not re-read here | [OSHA 1910.1026](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# R38: Hardfacing, overlay and wear-part repair

Research run R38, 2026-12-05. For a fabricator of screen media and wear liners that is weighing
hardfacing and chromium carbide overlay (CCO) work. Every figure carries its source tag. The
Sources section gives each tag's URL, all read 2026-12-05. [S] marks a secondary source or a
maker's document on a third party's server. "(inference)" marks this run's own reasoning.

Earlier runs this builds on, not repeated here:

- R35-welding-practice §2.1 (a hardfacing cap over a 307 or 309 buffer), §6.4 (hardfacing over
  Hardox, CCO joining, check cracks, the AWS 2024 tips) and §8 (fume limits).
- R35-comparison §1.1 and §1.4 (G65 values for A36, AR400 and AR500, and where hardness stops
  helping).
- R34-fabrication-engineering, the "Hardfacing over AR" bullet and §6 (Q&T AR softens from
  302-482 °F).
- R35-welding-codes §3 (the scope of D14.0 and D14.6).
- R36-hook-weld-fatigue (Flextec 500X pulse needs an ArcLink feeder).

## Summary

1. **The Flextec 500X runs the hardfacing processes a shop like this would use: open-arc
   (FCAW-S) and gas-shielded cored wire, metal-cored wire, stick hardfacing and air-carbon-arc
   gouging. It does not run submerged arc, strip, PTA or laser.** Lincoln lists its processes
   as CC-SMAW, CC-GTAW, CV-GMAW and GMAW-P, CV-FCAW-SS, CV-FCAW-GS and CAG, and says it "is
   suitable only for the processes listed" [L4]. The SAW-capable model is the Flextec 650X [L8].
   Open-arc chromium carbide wire runs at 240-420 A [L2], inside the 500X's 450 A at 100 % duty
   [L3]. **The limit is the boom feeder.** An LF-74 feeds cored wire only to 5/64 in [L7], and a
   Power Feed 84 lists cored wire at 0.035-5/64 in [L6]. A Flex Feed 84 feeds cored wire to
   0.120 in [L5]. 7/64 in hardfacing wire needs the right feeder and drive rolls.
2. **Pick the alloy family by the wear, not by hardness. The makers' guides agree on four
   families.**
   - Chromium carbide (about 55-64 HRC) for sliding abrasion with low to moderate impact.
   - Complex carbide (Nb, V, Mo, W or B added; about 60-70 HRC) for severe abrasion, often at heat.
   - Tungsten carbide in a steel or nickel matrix for extreme abrasion with little impact.
   - Martensitic (20-65 HRC) for metal-to-metal wear and build-up.
   - Austenitic manganese (about 18-28 HRC as welded, work-hardening to 40-55 HRC) for impact and
     gouging.

   Hobart puts "Sizing Screens" and "Grizzly Bars & Fingers" in the chromium carbide and
   manganese columns [H1]. Postle: two deposits at 58 HRC can "perform vastly different" [P1].
3. **CCO plate is a mild-steel plate with a weld-deposited chromium carbide layer, about 3.5-6 %
   carbon and 19-36 % chromium.** It ships with transverse "check cracks" by design. SSAB:
   these cracks "stop at the base metal and will not propagate further" [S3]. Cut it with plasma,
   laser, waterjet, arc gouge or abrasive saw, never oxy-fuel. Cut from the base side to avoid
   carbon pickup [S1]. Roll-form it across the beads, not along them and not in a press brake
   [S1][S2]. Join the backing with 70 or 80 ksi filler and cap the joint with hardfacing wire
   [S1].
   - US makers that say they make it in the USA: JADCO (Pennsylvania) [M1], Clifton Steel (Ohio)
     [M2], TASSCO and Alabama Hard Surfacing (Alabama) [M4][M6], St. Lawrence Steel's Ultra-Met
     [M5], Tricon [M7] and Logan (West Virginia) [M8].
   - Stocked in the US: SSAB Duroxite [S4] and Eutectic CastoDur Diamond Plate [C1].
   - Canadian: Trimay [M3]. Abreco is a different product: a cast white-iron laminate, not a weld
     overlay [M9][M10].
   - **No maker read states where its backing plate is melted.** A fabricator that buys only
     North American melted steel has to ask for the backing plate's mill certificate.
4. **No structural welding code governs surfacing.** Hardfacing qualification lives in AWS
   B2.1/B2.1M:2026, which has a clause 4.10 "Hardfacing Test Coupons and Acceptance Criteria"
   [A5], and in ASME Section IX QW-216 and QW-453 [S][A9].
   - D1.1:2000 contains no hardfacing or surfacing provisions [A6].
   - The tables of contents of D14.0:2024 and D14.6:2024 have no surfacing headings [A7][A8].
   - Consumables are classified by AWS A5.13/A5.13M:2024 (stick) and A5.21/A5.21M:2024 (bare and
     tubular wire and rods) [A2][A3], and in Europe by EN 14700:2022 [X1].
   - **Most open-arc hardfacing wires carry no AWS class.** Lincoln lists Lincore 60-O as
     "CLASSIFICATIONS: N/A" [L2]. Stoody's equivalence table leaves the AWS column empty and gives
     DIN 8555, EN 14700 and AS/NZS 2576 classes instead [E3].
5. **Chromium carbide fume carries hexavalent chromium. Open-arc wire is the worst case.**
   OSHA's Cr(VI) PEL is 5 µg/m³ (8 h TWA), and the standard applies unless objective data show a
   process cannot exceed 0.5 µg/m³ [O1]. In a CARB study of stainless electrodes, SMAW and FCAW
   run without shielding gas gave "an order of magnitude greater" Cr(VI) per unit of electrode.
   Shielding gas cut FCAW's Cr(VI) "by more than 90%" [O2]. SSAB names Cr(VI) as "the major toxic
   component" when welding *or cutting* CCO [S1], and sells a chromium-free boron-carbide
   open-arc wire [S6]. Manganese hardfacing alloys bring the manganese limits in R35-practice §8.
6. **Dilution decides the deposit, so layer count and heat input are procedure variables.**
   - Lincore 60-O lost 0.67 g in G65 after one layer and 0.20 g after two [L2].
   - Hobart lists dilution at 20-45 % for stick, flux-cored and metal-cored, 25-50 % for SAW and
     5-15 % for TIG [H1].
   - ESAB wants about 25 % of the deposit thickness as a transition layer [A1]. SSAB guarantees
     Duroxite's properties only down to 75 % of the overlay thickness [S3].
   - Chromium carbide is limited to 2-4 layers [L1][H1]. Austenitic manganese and build-up alloys
     can go in unlimited layers [L1][P1].
7. **The base metal sets the preheat, and the two common wear-part steels pull in opposite
   directions.**
   - Austenitic manganese (Hadfield) steel embrittles above 500 °F. Keep its interpass below
     500 °F and preheat only to take off the chill (Hobart: no more than 150 °F) [L1][H1].
   - Q&T AR plate loses hardness from 302-482 °F (R34-FE §6), and SSAB caps Hardox at 225 °C
     (437 °F). Some hardfacing wants more, so SSAB's answer is a 307 or 309 buffer (R35-practice
     §6.4).
   - Lincore 60-O asks for 200 °C (392 °F) preheat on low-alloy and high-carbon steel [L2]. On
     AR plate, that sits inside the softening range (inference).
8. **Test overlays with ASTM G65 Procedure A and Rockwell C hardness (ASTM E18, as SSAB tests
   Duroxite) [T1][S2].**
   - G65 requires results as volume loss in mm³ [T1]. Most maker sheets quote grams.
   - G65 ranks materials. It "should not be used to predict the exact resistance" in service [T1].
   - CCO in G65-A loses about 17-25 mm³ [C1]. R35-comparison put AR400 at about 172-190 mm³. That
     is about 7-10 times less loss for the overlay, though the figures come from different labs
     (inference).

## 1. Processes and what the shop's machine can run

| Process | What it is | Typical dilution | Flextec 500X? | Notes | Sources |
|---|---|---|---|---|---|
| FCAW-S, open-arc cored wire | Self-shielded tubular wire, globular transfer, long stickout | 20-45 % (flux-cored) | **Yes**, CV-Innershield mode | The workhorse for chromium carbide. DC+. Stickout 3/4-1-1/8 in (0.045 in) to 1-1/2-2-3/4 in (7/64 in) | [L1][L4][H1] |
| FCAW-G and GMAW-C (gas-shielded flux-cored, metal-cored) | Hardfacing wire with Ar-CO₂ or Ar-O₂ gas | 20-45 % | **Yes**, CV mode | Smoother bead, less fume. Lincore 57-G hardness depends on the gas: 56-59 HRC in 75Ar/25CO₂, 59-61 in 98Ar/2O₂ | [L1][H1] |
| SMAW hardfacing electrodes | Coated hardfacing rods | 20-45 % | **Yes**, CC 15-500 A | All positions, small or remote jobs. 1-7 lb/h | [L1][L4][H1] |
| CAG (air-carbon-arc gouging) | Removing old hardfacing and cracks before rework | n/a | **Yes** | Lincoln and Hobart both require removing old deposits and cracks first | [L1][L4][H1] |
| SAW with wire | Granular flux. Flat position or rotated parts | 25-50 % | **No** (not listed). The Flextec 650X is SAW-capable | Lincoln's hardfacing SAW runs 250-800 A by diameter | [L1][L4][L8][H1] |
| SAW or ESW strip | 15-120 mm strip under flux | SAW about 18 %, ESW about 7 % (one maker's table) | **No** | Böhler: 600 A for 30 mm strip, 1,200 A for 60 mm (ESW). Needs a strip head and a large power source | [X2] |
| PTA (plasma transferred arc) | Powder fed into a plasma arc | About 5-7 % with tight heat-input control | **No** | Separate machine. Common for tungsten carbide in a nickel matrix. Outsource | [X3][S] |
| Laser cladding | Powder or hot wire melted by laser | Lowest of the arc processes (maker's claim) | **No** | Eutectic sells laser-clad plate, 60 % WC in nickel, 61-65 HRC, 10 mm³ in G65 | [C1][L1] |
| Fused or brazed cladding | Tungsten carbide cloth brazed in a furnace (Conforma Clad) | Not a weld | **No** | Kennametal states bond strength over 70,000 psi and porosity typically under 3 % | [K1] |

**Feeder fit for the boom station.** The Flextec 500X is rated 450 A, 38 V, 100 % and 500 A,
40 V, 60 % [L3][L4]. Open-arc hardfacing wire stays inside that. Lincore 60-O runs 240-350 A
at 1/16 in, 250-400 A at 5/64 in and 250-420 A at 7/64 in [L2].

| Feeder | Cored wire range | 7/64 in hardfacing? | Source |
|---|---|---|---|
| LF-74 (boom-mountable) | 0.030-5/64 in | No | [L7] |
| Power Feed 84 (boom models) | 0.035-5/64 in | A KP1505-7/64H "Hardfacing" drive-roll kit is listed with footnotes not read | [L5][L6] |
| Flex Feed 84 boom | 0.035-0.120 in | Yes | [L5] |

The guns also have to carry 350-420 A and hold a 1-1/2 in stickout (inference). Check the
station's guns before buying 7/64 in wire.

**Open-arc technique notes from the makers:**

- Stickout under 1/2 in causes porosity. Small wires run at 5/8-3/4 in, large wires at 3/4-1-1/4
  in [A1].
- Lincore 60-O wants stringer beads: "Weaving is not advised since wide weaves generally increase
  the check crack spacing which can result in deposit spalling" [L2].
- CV power is recommended, though CC can be used [L1].
- Open-arc and gas-shielded wire can be run vertically with horizontal stringers on a shelf, at
  the low end of the current range [H1].

## 2. Alloy families: hardness and the wear each suits

| Family | Typical deposit hardness | Best against | Weak against | Layers | Example products | Sources |
|---|---|---|---|---|---|---|
| Build-up (low-carbon, low-alloy martensitic) | Lincore 33: 14-38 HRC by layer. Wearshield BU: 15-28 HRC. Postle: 30-45 HRC | Restoring dimension and supporting hardfacing | Abrasion | Unlimited | Lincore 33, Lincore BU-G, Stoody Build-Up, Postalloy 27 and 2891-MCG | [L1][P1][E3] |
| Martensitic (tool-steel type) | 20-65 HRC (Postle). Lincore 55: 50-60 HRC. Lincore 102HC: 54-60 HRC | Metal-to-metal sliding and rolling. Moderate impact. Fair abrasion | Severe abrasion | Several (Lincore 55: two quoted) | Lincore 55, 40-O. Stoody 965. Postalloy 2898-MCG | [L1][H1][P1] |
| Austenitic manganese (Hadfield type, 11-20 % Mn) | As welded: Lincore M 18-28 HRC (work-hardened 30-48). Lincore 15CrMn 18-22 (40-50). Stoody Nicromang 235 BHN, work-hardens to 55 HRC | Heavy impact and gouging. Joining and building up manganese castings | Low-stress sliding abrasion without impact (it never work-hardens) | Unlimited. Can be flame cut | Lincore M, Lincore 15CrMn, Wearshield Mangjet, Stoody Nicromang, Postalloy 2850-FCO | [L1][H1][E3][P1] |
| Chromium carbide (high-chromium white iron, M7C3 primary carbides) | 55-64 HRC. Lincore 60-O: 55-60 HRC, 4.2 C / 25.4 Cr. Stoody 101HC: 56-64 HRC. WA HARDFACE HC-O: 58-64 HRC | Low-stress sliding abrasion. Earth, sand, ore, coal. Moderate impact at most | Heavy impact (spalls). Thin sections (cracks can run through) | 2-4 typical. Lincore 60-O: 2 | Lincore 60-O and 65-O, Wearshield 60, Stoody 100HC and 101HC, Postalloy 2834-MCO, WA HARDFACE HC-O and FC-O | [L1][L2][E1][E2][W1][W2][W3][P1] |
| Complex carbide (Cr carbide plus Nb, V, Mo, W or B) | About 60-70 HRC. Lincore 70-G: 60-70 HRC. WA HARDFACE CNV: 63-67 HRC, VN: 62-65 HRC. Castolin CDP 4666: 61-64 HRC. Duroxite 200: 60-65 HRC | Severe abrasion by fine hard particles, often at 600-750 °C | Impact | Usually 1-2 | Lincore 70-G, SHS 9700/9800 series, Postalloy 2836-MCO, WA HARDFACE CN, VN and CNV, Duroxite 200 and 300 wire | [L1][W1][C1][S3][P1] |
| Boron-carbide iron (chromium-free) | Duroxite Cr-free wire: 63-69 HRC (2 layers) | Sliding abrasion where Cr(VI) is the concern | Impact | 1-2 | Duroxite Cr-free wire, open-arc | [S6] |
| Tungsten carbide in a matrix | Matrix: steel 61-65 HRC, stainless 60-63 HRC, NiCrBSi 45-55 HRC. Carbides 2,000-2,800 HV | Extreme abrasion, erosion, cutting edges | Impact. Excess heat sinks the carbides | Usually 1 | WA STEELCARBW, STAINCARBW, NICARBW. Polymet NiBWC and NiCrBWC [S]. Castolin laser and fused plate | [W1][X4][C1] |
| Cobalt alloys (Stellite type) | 25-55 HRC | Abrasion and corrosion at high temperature | Cost | Several | Lincoln WT-1, WT-6 and WT-12. Postle cobalt rods | [L1][P1] |

**What the guides say about choosing:**

- **Hardness misleads across families.** Hobart's figure shows three materials at nearly the
  same Rockwell hardness:

  | Material | Scratch resistance relative to 1045 steel |
  |---|---|
  | Tool steel | 1-3/4 times |
  | Ni-Hard | 8 times |
  | Composite carbide surfacing | over 20 times |

  Hardness predicts wear only within one family [H1][P1]. ESAB: "The hardness of a hardfacing
  deposit is not the deciding wear-resistance factor" [A1].
- **Wear types decide** [H1]:
  - Low-stress scratching abrasion, which includes "screens", goes to carbide alloys,
    "particularly chrome-carbide".
  - High-stress grinding abrasion can favor tougher alloys such as austenitic manganese,
    martensitic irons, or small carbides (TiC) in a tough matrix.
  - Gouging abrasion places "a premium on toughness". Carbides work there only "when supported
    by a tough alloy – preferably austenitic manganese".
- **Lincoln's categories** [L1]:
  - Build Up.
  - Metal-to-Metal.
  - High Impact/Low Abrasion: austenitic manganese.
  - Impact and Abrasion: lower-carbon chromium carbide such as Lincore 50, at 34-37 HRC in one
    layer, 44-48 in two and 48-52 in three.
  - Severe Abrasion/Low Impact: high-carbon chromium carbide and complex carbide.

  Lincoln names "Screen" among the uses of Lincore 15CrMn (manganese) and of the severe-abrasion
  wires.
- **Hobart's application table** gives these for "Sizing Screens": Hardalloy 140 (overlay
  electrode), Tube-Alloy AP-O (austenitic build-up wire) and 240-O and 255-O/G (overlay wires).
  "Grizzly Bars & Fingers" get 140, AP-O and 255-O/G [H1].
- **Temperature limits:**
  - Iron-based deposits "see a significant hardness drop around 1000°F" [A1].
  - Many chromium carbide alloys hold their wear resistance to about 1,200 °F [H1].
  - Lincore 60-O is rated for use to 1,300 °F [L2]. Stoody 101HC to 900 °F [E1].

## 3. Chromium carbide overlay (CCO) plate

### 3.1 What it is

CCO is a bimetallic plate. A chromium-rich, carbon-rich alloy is weld-deposited on a mild-steel
(or Q&T) plate, usually by automatic FCAW or SAW, in one or two passes.

- **SSAB:** "The overlay surface is characterized by transverse (across the weld beads) cracks
  that form naturally to relieve residual stress ... The transverse cracks stop at the base
  metal and will not propagate further" [S3].
- **Duroxite overlay structure:** wear properties are guaranteed to 75 % of the overlay
  thickness. "The remaining 25% of overlay is the transition layer necessary to maintain good
  bonding to the base material" [S3].
- **Typical chemistry:**
  - Clifton: 4.2-5.8 % C, 28-32 % Cr [M2].
  - Ultra-Met Standard: 3.5-4.2 % C, 23-32 % Cr. Ultra-Met Abrasion: 4.5-6.0 % C, 32-36 % Cr [M5].
  - Prior run: JADCO's deposit at 25-30 % Cr (R35-practice §8).
- **Abreco is not CCO.** It is high-chromium white iron (ASTM A532 Class II, about 700 BHN)
  "diffusion bonded" or laminated to a mild-steel backing, cast in Canada, and profile-cut by
  waterjet [M9][M10]. It is the laminated-casting type, sometimes called Domite. It is not a
  weld overlay.
- **Arcoplate** is described in trade press as a bimetallic plate with a chromium-carbide-rich
  face of M7C3 carbides at 1,500-1,800 HV, about 60 % carbide, introduced to North America
  through Martin Engineering in 2016 [M12][S]. Its maker, process and melt origin were not
  verified.

### 3.2 Makers and products (North America)

| Maker or brand | Where made (as stated) | Overlay type | Stated hardness | G65 (as stated) | Sizes and thicknesses | Sources |
|---|---|---|---|---|---|---|
| JADCO CHROMEWELD 600 and others | Harmony, PA. "Most steel distributors buy foreign made CCO" | CCO. Complex (Nb, V). Nb Plus. W (with WC) | Not read here | Not read here | 1/8 on 1/8 to 1/2 on 1, 90 x 120 in (via distributor), A36 base | [M1][M13][S] |
| Clifton Steel Clif-Clad | Maple Heights, OH. "Manufactured in the U.S.A." | CCO, standard and severe-abrasion grades | About 600 BHN | Not given | From 1/4 in. Widths 48-90 in (96 special). Length 120 in. Overall to 1.5 in. Tolerance ±1/16 in (±3/64 tight) | [M2] |
| TASSCO COMP-C | Birmingham, AL. "Made in USA" | CCO by FCAW, 1 or 2 layers | 60 HRC | Not given | 3/8-1-1/2 in overall, 48 x 96 to 96 x 120 in. Bond penetration 1/32-3/32 in. Forming radius about 10x thickness, overlay inside. Plasma from the base side | [M4] |
| St. Lawrence Steel Ultra-Met | "North American facility". "Made in U.S.A." SAW process | CCO Standard, Abrasion and Impact | 56-62, 60-62 and 49-55 HRC | 0.195-0.235 g, 0.175 g and 0.510 g | 48 x 120 in. 3/8-1 in overall | [M5] |
| Alabama Hard Surfacing Super Wear Plate | Birmingham, AL | CCO on A-36 | Not given | Not given | 5x10 and 6x10 ft. 3/8-1 in | [M6] |
| Tricon Super-C and Super-E | "Manufactured in the USA", five plants | CCO | 600+ BHN. Super-E up to 800 HV | Super-E "up to 40% better than conventional CCO" | Super-E listed in metric sheet sizes | [M7] |
| Logan Diamond Back Clad | Huntington, WV, "in house" | CCO | 58-62 HRC | Not given | 3/8 on 3/8, 60 x 120 in | [M8] |
| HardSteel | Tuscaloosa, AL. "Made in the USA" | CCO | Not read | Not read | Plates and fabricated chutes | [M14][S] |
| SSAB Duroxite 100, 101, 200, 201, 300, 500 | US stock program. Plant not stated | 100: Cr-rich on mild steel. 101: on Hardox 450. 200/201: complex carbide. 300/500: borocarbide | 100: single pass 55-57 HRC, double pass 59-62 HRC. 200: 60-65 HRC. 300: 67-70 HRC | G65-A max: 100 0.18 g, 200 0.12 g, 300 0.10 g | US stock: 1/8 on 1/4 to 3/4 on 3/8. 4x8, 5x10, 6x10, 8x10 ft. Overlay ±10 % | [S3][S4][S5] |
| Eutectic (Castolin) CastoDur Diamond Plate | Menomonee Falls, WI and Québec offices. Plant not stated | 4624 CCO. 4666 complex. 4923 TiC. 395N "NanoAlloy". Fused WC. LC-8 laser WC | 4624: 58-61 HRC. 4666: 61-64 HRC. LC-8: 61-65 HRC | 4624 23 mm³. 4666 17 mm³. 395N 16 mm³. LC-8 10 mm³ | 4624: 5 x 10 ft base (4 x 9 ft welded area), 3/8 and 1/2 in | [C1][C2] |
| Trimay (UCC Environmental) | Edmonton, AB, with US presence | CCO T-157. Complex carbide | 58-62 HRC, 30 % carbide | "0.12/kg" (unit as printed, unclear) | From 3 mm on 3 mm | [M3] |
| Abreco (Canadian Wear Technologies) | Cobourg, ON foundry | Laminated white iron, not CCO | 700+ BHN (64 HRC) | Not read here (see R35-comparison W1 for Abreco's G65 sheet) | Plates, bars, buttons, chok bars | [M9][M10] |

"Made in USA" on these pages describes where the overlay is applied. **None of them states the
melt country of the backing plate** (inference from the pages read). SSAB's US stock program
says the plates are "available and stocked in the US market" and names no plant [S4]. For a
buy-North-American-melt rule, the purchase order has to require the backing plate's mill test
report, showing melted-and-manufactured, as R34's buying notes do for AR plate (inference).

### 3.3 Check cracks: normal and abnormal

| Pattern | Normal? | What it means | Sources |
|---|---|---|---|
| Transverse cracks across the bead, stopping at the fusion line | Yes | Stress relief on cooling. "Necessary to prevent spalling and do not weaken" the deposit | [H1][S3][L1] |
| Tight, regular spacing (Stoody 100HC and 101HC: 3/8-1/2 in) | Yes | Closer spacing on higher-carbon alloys. Stringer beads keep it tight | [E2][H1][L2] |
| Wide, irregular spacing from wide weaves | Risk | Lincoln: wide weaves "increase the check crack spacing which can result in deposit spalling" | [L2] |
| Longitudinal (along the bead) or underbead cracks | **No** | ESAB: "will lead to spalling" | [A1] |
| Centerline cracks | **No** | Concave bead (high height-to-width ratio). Use stringers and a slightly convex bead | [L1] |
| Cracks into a thin base | **No** | Hobart: "stress relief cracks can propagate through thin sections" | [H1] |

To avoid check cracks altogether, Lincoln gives a 1,200 °F preheat (guide) or 650 °C (60-O sheet)
[L1][L2]. That is a furnace job, not a shop option for AR plate (inference).

### 3.4 Cutting, forming and joining CCO

| Step | Maker guidance | Sources |
|---|---|---|
| Cutting method | Duroxite: "plasma, laser, water jet, arc gouge, and abrasive saw cutting. However, it cannot be cut by oxy-fuel." Castolin 4624: "easily cut by plasma or abrasive waterjet" | [S1][C2] |
| Cutting side | "Duroxite should be cut from the base metal side to avoid carbon contamination". Cutting from the overlay side flows overlay into the base, raising its carbon equivalent and the risk of cold cracking when welding. TASSCO: "base side into overlay" | [S1][M4] |
| Plasma speed (Duroxite, 3/8 on 3/8) | 40, 50, 65 and 95 in/min at 130, 200, 260 and 400 A. SSAB's table gives carbon steel at 165 in/min at 360 A | [S1] |
| Machining | Not machinable by conventional methods. Grind only. EDM for countersinks, or weld in pre-machined mild-steel inserts | [S1] |
| Forming | Roll bending, overlay usually inside. "Forming by a press brake is not recommended". "CANNOT be formed parallel to the welding bead direction" | [S1][S2] |
| Minimum radius, Duroxite 100 and 200, overlay in | 12 in (1/8 on 1/4 to 1/4 on 1/4), 14 in (1/4 on 3/8), 16 in (3/8 on 3/8), 28 in (1/2 on 1/2) | [S2] |
| Minimum radius, Duroxite 100 and 200, overlay out | 36-72 in | [S2] |
| Rule of thumb (TASSCO) | About 10x thickness, overlay inside | [M4] |
| Joining backing to backing | 480 MPa (70 ksi) or 560 MPa (80 ksi) consumables on the base. 7018 or 8018 on the backing side. Then gouge out the 1/4 in filler rod and fill the overlay gap with hardfacing wire | [S1] |
| Capping | Fill the gap between liners with hardfacing wire, or the edges spall. Duroxite 200 cap: two passes of 1/16 in wire | [S1] |
| Plug welds | Fill the base of the hole with 80 ksi wire, then cap with hardfacing wire | [S1] |
| Bead orientation in service | Abrasive flowing across the beads is best. 45° is optimum in theory. G65 samples are cut with the flow along the beads, the worst case | [S1] |
| Chipped corners after cutting | Weld thicker overlay back from the corner, thinner at the edge, then grind round | [S1] |
| Handling | Support on stiff beams the full length. Avoid three-point bending | [S1][S2] |

R35-practice §6.4 has the JADCO and HardSteel joining rules: 309 or the maker's wire on the
overlay, E7018 only at least 2 mm from it, and lifting lugs on the mild-steel side only.

## 4. Base-metal prep, buffer layers, preheat, layers and dilution

### 4.1 Preparation

- Remove rust, oil, paint and old hardfacing. Remove "badly cracked, deformed or work hardened
  surfaces" by grinding, machining or carbon-arc gouging [L1][H1].
- On manganese steel, remove 1/8 in of the fatigued, work-hardened surface [A1].
- Rebuild badly worn parts to within 3/16-3/8 in of size with build-up alloy before hardfacing
  [L1].
- Tell the steels apart with a magnet. Carbon and low-alloy steels are strongly magnetic.
  Austenitic manganese is not, though it becomes slightly magnetic when work-hardened [H1][L1].

### 4.2 Buffer and buttering layers

| Situation | Buffer | Why | Sources |
|---|---|---|---|
| Chromium carbide over carbon or low-alloy steel, crack-sensitive part | A layer of austenite first: type 309 stainless or high-alloy austenitic manganese (Lincore 15CrMn). Plain manganese (Mangjet, Lincore M) "may not provide enough alloy for austenite in a single layer over carbon or low alloy steel" | Stops cracks reaching the base and resists spalling | [L1] |
| Hardfacing over Hardox or other Q&T AR | 307 first, 309 second | Avoids a preheat above 225 °C that softens the base | R35-practice §6.4 |
| Very high-carbon steel (about 0.80 % C) or underbead cracking | Butter with E7018 or mild-steel SAW first | Minimizes underbead cracking | [L1] |
| Carbide alloy needing more thickness than 2 layers | Build up with Lincore 33, Wearshield BU30 or RepTec 126 | Carbide layers spall when thick | [L2] |
| Buffer under check-cracking carbide | "A tough manganese product". **Never** E7018 or E70S-6: "A soft mild steel buffer layer will collapse under the hardface layer" | Blunts cracks. Supports the hard layer | [P1] |
| Existing overlay, or repair of overlay | Two to three layers of 309L, then at least 600 °F preheat "independently of the base metal" | ESAB's rule for welding over an old overlay | [A1] |

Lincoln and Postle are not in conflict here. Lincoln's E7018 is a thin *buttering* layer on
crack-sensitive high-carbon steel. Postle's warning is about a soft *build-up or buffer*
carrying a hard layer under load (inference).

### 4.3 Preheat and interpass

| Base metal | Preheat | Interpass and cautions | Sources |
|---|---|---|---|
| Low carbon (to about 0.30 % C) | 70-300 °F. Heavy parts over 0.20 % C: 200-300 °F | At least room temperature, 70-100 °F | [L1] |
| Medium carbon (0.30-0.45 % C) | 300-500 °F | | [L1] |
| High carbon (over 0.45 % C) | 500-800 °F | Butter near 0.80 % C | [L1] |
| Low alloy | 100-500 °F. Up to 800 °F or butter above 0.35 % C | | [L1] |
| A36 plate at 4 in thick, low hydrogen | 250 °F (Lincoln's table) | Lower for thinner plate. Add 300 °F for non-low-hydrogen processes, which include most open-arc hardfacing wires (inference about which wires) | [L1] |
| A514 grades (Q&T) at 4 in thick | 300-550 °F by grade (Lincoln's table) | **Conflicts** with AR/Q&T tempering limits. Use a 307 or 309 buffer instead (R35-practice §6.4) | [L1] |
| Lincore 60-O on low alloy and high carbon | 200 °C (392 °F) | None needed on austenitic (stainless, manganese) bases | [L2] |
| Austenitic manganese (11-14 % Mn) | None for thin sections. 100-200 °F for massive parts (Lincoln). Only below 50 °F and no higher than 150 °F (Hobart). "Only to remove chill" (Lincoln table) | **Interpass below 500 °F (260 °C)**. Skip-weld small parts. Spreadarc SAW is not recommended | [L1][H1][A1] |
| Martensitic hardfacing deposits | 250-600 °F | Air-hardening deposit | [H1] |
| Cast iron | Heat-affected zone may crack even at 1,200-1,400 °F. "Often uneconomical" | | [L1] |

Preheat also raises dilution [H1]. Non-low-hydrogen stick electrodes (Wearshield 60, ABR, MM)
need 100-300 °F more preheat than Lincoln's other materials [L1].

### 4.4 Layers and dilution

- **Process dilution** (Hobart): oxy-fuel 0-5 %, TIG 5-15 %, covered electrode 20-45 %,
  flux-cored 20-45 %, metal-cored 20-45 %, submerged arc 25-50 % [H1].
- **What lowers dilution** (Hobart):
  - Faster travel.
  - Lower current.
  - DC− rather than DC+ ("Straight polarity (DC-) = Less dilution"). The open-arc wires in this
    report run DC+, however [L2].
  - Downhill rather than vertical-up.
  - Wider oscillation and more bead overlap.
  - More layers.
  - Longer electrode extension.
  - Lower preheat [H1].
- **Effect on wear:**
  - Lincore 60-O: one layer 50-55 HRC and 0.67 g G65 loss. Two layers 55-58 HRC and 0.20 g [L2].
  - Stoody 101HC single layer on mild steel: 4.0 C and 14 Cr. All-weld metal: 5.2 C and 19 Cr
    [E4].
  - Lincoln: one layer of Lincore 60-O or Wearshield 60 "will not be nearly as abrasion
    resistant (due to dilution) as a second layer" [L1].
- **Some dilution is needed.** ESAB says the transition "shall make up 25% of the weld
  thickness", and "too much heat input would compromise the desired primary carbide
  microstructure" [A1].
- **Layer limits:**

  | Deposit | Limit | Sources |
  |---|---|---|
  | Chromium carbide | Usually 2-4 layers | [L1][H1] |
  | Lincore 60-O | 2, "unless high travel speed is used to obtain very closely spaced check cracks" | [L2] |
  | Stoody 101HC on high-impact parts | 1 (Cigweld) | [E4] |
  | Build-up and austenitic manganese | Unlimited | [L1][P1] |
  | Adding to an existing sound layer thinner than 1/8 in | One more similar layer | [A1] |

## 5. Codes and specifications

| Document | Edition found | What it covers | Use for the fabricator | Sources |
|---|---|---|---|---|
| AWS A5.13/A5.13M | 2024 (2010 was the 5th edition) | Surfacing electrodes for SMAW. Classified by deposit chemistry, except tungsten carbide by "mesh range, quantity, and composition" of granules. Informative annex guide | Buying stick hardfacing by AWS class. Class names and hardness tables need the standard | [A2][A4] |
| AWS A5.21/A5.21M | 2024 (2011 superseded 2024-11-29 [S]) | Bare solid and tubular surfacing electrodes and rods. Solid by product chemistry, tubular by deposit chemistry, tubular WC rods by granules | Buying wire by AWS class, where one exists | [A3] |
| EN 14700 | 2022 (supersedes 2014). CEN, approved 2022-10-30 | Hardfacing consumables classified by all-weld-metal chemistry (covered electrodes, cored wires, rods, strips, powders) or product chemistry (solid) | Most maker data sheets for open-arc wire give the EN 14700 class (T Fe14, T Fe15, T Fe16, T Fe20 and others) | [X1][W1][E3] |
| ISO 14700 | Not verified (iso.org refused the request) | An ISO edition is cited in trade literature, but this run could not confirm its edition | Use EN 14700:2022 as the confirmed text | [X1] |
| AWS B2.1/B2.1M | 2026, 8th edition | Procedure and performance qualification, including clause 4.10 "Hardfacing Test Coupons and Acceptance Criteria", hardfacing thickness limits, chemical-analysis specimens and positions | The general standard to qualify a hardfacing WPS when a customer asks | [A5] |
| ASME Section IX QW-216 and QW-453 | Not read | Hard-facing weld metal overlay qualification. Practitioners describe sectioning transverse to the overlay, examining the faces, and chemistry where specified | Only if a customer's spec invokes ASME | [A9][S] |
| AWS D1.1 | 2000 edition read | "Requirements for fabricating and erecting welded steel structures". The only surfacing mention is the glossary definition of "layer" | Does not govern hardfacing. D1.1:2025 text not read | [A6] |
| AWS D14.0 and D14.6 | 2024 previews | Machinery and rotating elements. No surfacing heading in either table of contents | Joints on screens and frames, not the overlay. See R35-codes §3 | [A7][A8] |
| AWS hardfacing guidance | Welding Digest, Oct 2024, "25 Hardfacing Tips" (ESAB) | Practice tips: dilution, buffers, preheat, cracks, stickout | Practice, not a code | [A1] |

**The practical consequence.** Many hardfacing wires have no AWS class:

- Lincore 60-O: "CLASSIFICATIONS: N/A" [L2].
- Stoody's standards table leaves "AWS CLASS" blank for its open-arc and gas-shielded wires and
  gives DIN 8555, EN 14700 and AS/NZS 2576 classes instead. Examples: Stoody 101HC is
  MF 10-60-G, TZFe14 and 2360-B5/B7. Nicromang is TFe9 [E3].
- WA HARDFACE HC-O is EN 14700 T Fe15 [W2].

Hardfacing quality therefore rests on the maker's data sheet, a written procedure and in-house
tests, not on an AWS class (inference).

## 6. Testing

| Test | What it gives | Limits | Sources |
|---|---|---|---|
| ASTM G65-16(2021), dry sand/rubber wheel | Volume loss in mm³. Lower is better. Procedure A ranks "medium to extreme abrasion resistance". B is used when A exceeds 100 mm³. C is "for use on thin coatings". D is a lighter load. E is a short B | Ranks materials. "Should not be used to predict the exact resistance of a given material in a specific environment" | [T1] |
| G65 as makers report it | Lincoln, SSAB, St. Lawrence and Postle give **grams**. Castolin gives mm³ | Convert by deposit density before comparing. At about 7.4-7.8 g/cm³, 0.18 g is about 23-24 mm³ (inference) | [L2][S3][M5][C1][P1] |
| G65 sample orientation | SSAB cuts G65 samples with flow along the beads, the worst case | Ask a supplier which orientation was tested | [S1] |
| Rockwell C hardness | ASTM E18 on Duroxite. Lincoln: Rc "tends to correlate with tensile strength" | Not comparable across families. Check-cracked surfaces need a ground flat (inference) | [S2][L1][H1] |
| Chemistry | OES and XRF on Duroxite overlay. Light elements (C, B) "for reference only" | XRF cannot measure carbon reliably | [S2] |
| Visual | Transverse check cracks normal. Longitudinal or underbead cracks reject | | [A1][H1] |
| Procedure qualification | B2.1:2026 clause 4.10 or ASME IX QW-453 coupons: section, macro, hardness, chemistry | Only when a customer requires it | [A5][A9] |

**CCO against AR plate in G65-A** (from different labs, so indicative only):

- CCO 4624: 23 mm³. Complex 4666: 17 mm³. Laser WC: 10 mm³ [C1].
- AR400: 172-190 mm³. A36: about 290 mm³ (R35-comparison §1.1, from 2.250 g).

That puts CCO at roughly 1/7 to 1/8 of AR400's volume loss (inference). Makers' field claims
run 4-6 times AR life (Clifton, Ultra-Met, Trimay) [M2][M5][M3]. R35-comparison §1.1 warns that
G65 exaggerates field differences and that vendor field multipliers are not data.

## 7. Safety: hexavalent chromium and manganese

| Item | Requirement or finding | Sources |
|---|---|---|
| Cr(VI) scope | 29 CFR 1910.1026 applies unless objective data show the material or process "cannot release dusts, fumes, or mists of chromium (VI) in concentrations at or above 0.5 µg/m³" as an 8 h TWA | [O1] |
| PEL and action level | 5 µg/m³ PEL. Action level 2.5 µg/m³ (R35-practice §8) | [O1] |
| Exposure determination | Required for each exposed employee, by scheduled or performance-oriented monitoring. Periodic monitoring every 6 months at or above the action level, every 3 months above the PEL | [O1] |
| Controls | Engineering and work-practice controls to the PEL unless infeasible. Exception: a task above the PEL on fewer than 30 days a year. Regulated areas above the PEL. Respirators where controls fall short | [O1] |
| Medical surveillance | At or above the action level for 30 or more days a year | [O1] |
| Process effect | SMAW and FCAW run without shielding gas gave "an order of magnitude greater hexavalent chromium emission per unit of electrode consumed". Gas-shielded FCAW cut Cr(VI) "by more than 90%". The tests used mild and stainless electrodes, not hardfacing wire | [O2] |
| CCO cutting and welding | Duroxite: Cr(VI) is "the major toxic component" when "welding or cutting". Use exhaust ventilation, fume-extraction torches and respiratory protection | [S1][S5] |
| Chromium-free option | Duroxite Cr-free open-arc wire (boron carbides, 63-69 HRC): Cr(VI) "reduced or completely eliminated", depending on chromium in the substrate or existing deposit | [S6] |
| Manganese | Austenitic manganese wires (11-20 % Mn) and manganese bases. OSHA PEL ceiling 5 mg/m³. ACGIH TLV 0.02 mg/m³ respirable (R35-practice §8) | [H1] |
| Maker warnings | Lincoln: use a respirator "unless exposure assessments are below applicable exposure limits" | [L1] |

Open-arc chromium carbide wire is self-shielded flux-cored wire with 19-27 % chromium in the
deposit [L2][W1]. It combines both of CARB's high-emission conditions: no shielding gas and a
high chromium content. The 0.5 µg/m³ objective-data exemption is very unlikely to hold for it,
so plan on air monitoring (inference). Plasma cutting CCO plate is a Cr(VI) source too [S1].
The plasma table's fume capture, which ProNest does not control, should be checked against it
(inference).

## What this means for the fabricator

1. **The cheapest entry is CCO liners, not in-house hardfacing.** The shop already plasma-cuts,
   welds with a Flextec and makes wear liners.
   - Buying CCO plate and cutting liners needs no new process. Cut from the base side at reduced
     speed. Join with E7018 or ER70S-6 on the backing. Cap the seams with a matching open-arc
     wire [S1].
   - What changes:
     - ProNest cut charts for overlay plate (slower speeds, base side up) (inference).
     - Roll forming instead of the press brake for curved liners [S1][S2].
     - Cr(VI) monitoring for cutting and capping [O1][S1].
2. **Specify CCO by measurable terms.** Put these on every request for quote:
   - Overlay on base thickness, with tolerance (±10 % Duroxite, ±1/16 in Clifton) [S4][M2].
   - Surface hardness in HRC.
   - G65 Procedure A in **mm³**, with sample orientation [T1][S1].
   - Single or double pass.
   - Base grade, and the backing plate's mill test report showing North American melt. No maker
     read states its backing plate's origin.
3. **Orient the beads across the flow** on chutes and feed boxes [S1]. Never form along the
   beads.
4. **In-house hardfacing fits the Flextec 500X if the feeder fits the wire.**
   - Start with 1/16 in or 5/64 in open-arc chromium carbide wire. It feeds on LF-74 and Power
     Feed 84 boom feeders [L6][L7].
   - 7/64 in needs a Flex Feed 84 or a confirmed drive-roll kit [L5][L6].
   - Use a gun rated for 350-400 A with a long-stickout setup (inference).
   - Do not plan on SAW, strip, PTA or laser. Outsource tungsten carbide and laser-clad parts to
     makers such as Eutectic [C1] and Kennametal [K1].
5. **Thin screen media is the hard case.** Much perforated screen plate and many finger decks
   are 1/2 in or thinner (inference; R33-screen-media gives no thickness range).
   - Hobart warns that carbide check cracks can run through thin sections [H1]. Postle suggests
     a dot pattern on thin bases to limit distortion [P1].
   - Hardfacing finger tips, grizzly bars and feed lips (Hobart's "Grizzly Bars & Fingers" row
     [H1]) is a better fit than overlaying whole perforated panels (inference).
   - For thin full coverage, 1/8 on 1/4 in CCO plate is stocked [S4].
6. **On AR plate, buffer rather than preheat.**
   - A 307 or 309 buffer lets chromium carbide go on Hardox-class plate without exceeding 225 °C
     (R35-practice §6.4).
   - Lincore 60-O's 200 °C preheat for low-alloy steel [L2] sits in the AR softening range of
     302-482 °F (R34-FE §6) (inference).
7. **Manganese parts are a separate procedure.**
   - Keep the interpass under 500 °F, with no real preheat.
   - Use manganese build-up, and a 15CrMn or 309 layer before carbide [L1][H1].
   - Check the part with a magnet first [H1].
8. **Write procedures anyway.** No structural code requires a hardfacing WPS. B2.1:2026 clause
   4.10 is the off-the-shelf route when a customer asks [A5]. Record wire, layers, current,
   stickout, preheat, interpass, buffer and the check-crack pattern (inference).
9. **Plan Cr(VI) compliance before the first part.**
   - Do an initial exposure determination [O1].
   - Prefer gas-shielded or metal-cored chromium carbide wire where it fits the job [O2][L1].
   - Use fume extraction at the gun.
   - Consider chromium-free boron-carbide wire for in-house work [S6].

## Not found or unverified

- **Duraweld:** no CCO product by that name was found.
- **Arcoplate:** maker, process and North American distribution known only from 2016 trade
  press [M12][S]. Not verified on a maker's page.
- **Trimay:** no data sheet found. Its G65 figure "0.12/kg" has an unclear unit [M3].
- **JADCO CHROMEWELD:** hardness and G65 were not read on JADCO's own data sheet. R35-practice
  §6.4 has its joining rules.
- **Backing-plate melt country** for every CCO maker: not stated on any page read.
- **ISO 14700:** iso.org returned 403, and searches found only EN 14700:2022 and its national
  adoptions. The ISO edition and date are unverified.
- **A5.13 and A5.21:** the class designations (EFeCr, EFeMn, ECoCr, EWC and so on), hardness
  ranges and the 2024 changes need the standards. The publisher pages give scope only, and the
  ANSI preview stops before the tables.
- **D1.1:2025 and the full D14.0:2024:** not read. Only D1.1:2000 [A6] and the D14 previews'
  tables of contents [A7][A8] were checked for surfacing.
- **ASME IX QW-216 and QW-453:** text not read. Forum summaries only [A9][S].
- **The AWS Welding Handbook surfacing chapter:** not read.
- **Postle data sheets:** read only through a magazine reprint of Postle's FAQ [P1][S].
- **Polymet:** current catalog not found. Press releases only [X4][S].
- **Kennametal Conforma Clad:** hardness and thickness not found [K1].
- **Stoody's selection guide:** read on an ESAB-region server [E3][S]. ESAB's US selector
  returned 403.
- **Laser-cladding dilution:** no maker's figure. PTA's 5-7 % comes from a patent citing the
  *Welding Journal* [X3][S].
- **Measured Cr(VI) exposure for open-arc chromium carbide wire:** no study found. CARB's data
  are for stainless and mild-steel electrodes [O2].
- **The Power Feed 84's 7/64 in hardfacing drive-roll footnotes (2) and (3):** not read [L6].
- **North American labs offering G65 testing:** not searched.

## Sources

All read 2026-12-05.

**Lincoln Electric**

- [L1] Lincoln Electric, *Hardfacing Products and Guide*, C7.710 (PDF created 2021-07-15).
  https://ch-delivery.lincolnelectric.com/api/public/content/cb1103a79670484faf333bbd9245f540
- [L2] Lincoln Electric, Lincore 60-O product page.
  https://www.lincolnelectric.com/en/Products/lincore60o_fcaws (read through a search tool's
  extract, since a direct fetch returned 403). EU data sheet "Lincore 60-O-EN-17/11/22":
  https://ch-delivery.lincolnelectric.com/api/public/content/398aba9057204da69b4a5de5037038f3?v=56589772
- [L3] Lincoln Electric, *Flextec 500X*, Publication E5.108, 05/25.
  https://ch-delivery.lincolnelectric.com/api/public/content/775977ca81bb4250986e56f4f7988f33?v=5657c97b
- [L4] Lincoln Electric, *Flextec 500X Operator's Manual*, IM10500, May-19 [S host].
  https://assets.northerntool.com/products/995/documents/manuals/99589.pdf
- [L5] Lincoln Electric, *Flex Feed 74, Flex Feed 84, Power Feed 84*, E8.205, 05/18.
  https://ch-delivery.lincolnelectric.com/api/public/content/bc6a6c77fc574c3093a9ea13601aacf7?v=32379f74
- [L6] Lincoln Electric, *Power Feed 84 and Power Feed 84 Dual*, E8.268, 03/21.
  https://ch-delivery.lincolnelectric.com/api/public/content/e7a5b1a3fb3044a996125cb57bc4852e?v=cf916c69
- [L7] Lincoln Electric, *LF-74 Wire Feeder*, IM10253, Nov-17.
  https://ch-delivery.lincolnelectric.com/api/public/content/c85fc514fa80456fa17ca13020421d18?v=843a0d6b
- [L8] Lincoln Electric, *Industrial Construction Products* (PDF created 2026-02-27); the Flextec
  650X is "Submerged arc welding capable".
  https://ch-delivery.lincolnelectric.com/api/public/content/05e9feb09f404cadb703171f3862e238

**Hobart, ESAB and Stoody**

- [H1] Hobart Filler Metals, *Hardfacing Technical Welding Guide*, Rev 9/20.
  https://www.hobartbrothers.com/wp-content/uploads/2021/10/HOBART-Hardfacing-Tech-Guide.pdf
- [E1] ESAB, Stoody 101HC, 101HC-G, 101HC-O.
  https://esab.com/us/nam_en/products-solutions/product/filler-metals/hardfacing/gas-shielded-flux-cored-wires-fcaw-mcaw/stoody-101hc-101hc-g-101hc-o/
- [E2] ESAB, Stoody 100HC-O.
  https://www.esab.com/us/nam_en/products-solutions/product/filler-metals/hardfacing/self-shielded-flux-cored-wires-fcaw/stoody-100hc-o/
- [E3] Stoody, *Hardfacing & High Alloy Product Selection Guide*, 10202900 [S host].
  https://www.esabegypt.com/library/docs/stoody-hardfacing-catalog-10202900.pdf
- [E4] CIGWELD (an ESAB brand), Stoody 101 HC-G/O PDS V1-2024.
  https://www.cigweld.com.au/wp-content/uploads/STOODY-101-HC-G_O-PDS-V1-2024.pdf

**Postle, Welding Alloys and Polymet**

- [P1] Postle Industries FAQ, reprinted by *North American Mining* [S], 2021-04-29 and
  2021-06-10.
  https://northamericanmining.com/index.php/2021/04/29/frequently-asked-questions-about-hardface-welding/
  and
  https://northamericanmining.com/index.php/2021/06/10/hardface-welding-more-frequently-asked-questions/
- [W1] Welding Alloys Group, *Hardfacing Welding Consumables*.
  https://www.welding-alloys.com/library/hardfacing-welding-consumables/
- [W2] Welding Alloys Group, HARDFACE HC-O.
  https://www.welding-alloys.com/library/hardface-hc-o/
- [W3] Welding Alloys Group, HARDFACE FC-O technical data sheet.
  https://www.welding-alloys.com/wp-content/uploads/2022/01/HARDFACE-FC-O.pdf
- [X4] Polymet tungsten carbide wire press release [S].
  https://www.newswire.com/news/polymet-introduces-new-tungsten-carbide-hardfacing-wires-93208

**AWS and other codes**

- [A1] AWS *Welding Digest*, October 2024, "25 Hardfacing Tips: A Best Weld Overlay Practice"
  (G. Chouinard, ESAB).
  https://www.aws.org/magazines-and-media/welding-digest/2024/october/wd-oct-24-25-hardfacing-tips-a-best-weld-overlay-practice/
- [A2] AWS, A5.13/A5.13M:2024.
  https://pubs.aws.org/p/2243/a513a513m2024-specification-for-surfacing-electrodes-for-shielded-metal-arc-welding
- [A3] AWS, A5.21/A5.21M:2024.
  https://pubs.aws.org/p/2233/a521a521m2024-specification-for-bare-electrodes-and-rods-for-surfacing
  Supersession date [S]:
  https://shop.standards.ie/en-ie/standards/aws-a5-21-a5-21m-2024-167392_saig_aws_aws_3506302
- [A4] ANSI preview of AWS A5.13/A5.13M:2010.
  https://webstore.ansi.org/preview-pages/AWS/preview_AWS+A5.13+A5.13M-2010.pdf
- [A5] AWS B2.1/B2.1M:2026 official preview.
  https://pubs.aws.org/Download_PDFS/B2.1-B2.1M-2026-Final%20Print_PV.pdf
- [A6] AWS D1.1:2000, as incorporated by reference and posted by Public.Resource.Org (the copy
  R35-codes used).
  https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf
- [A7] AWS D14.0/D14.0M:2024 official preview.
  https://pubs.aws.org/Download_PDFS/D14.0-D14.0M-2024_PV.pdf
- [A8] AWS D14.6/D14.6M:2024 official preview.
  https://pubs.aws.org/Download_PDFS/D14.6-D14.6M-2024_PV.pdf
- [A9] Forum summaries of ASME IX QW-216 and QW-453 [S].
  https://app.aws.org/forum/topic_show.pl?tid=34531 and
  https://www.eng-tips.com/threads/hardfacing-welding-procedure-qualification-with-buttering-amp-qw-216-5.491152
- [X1] EN 14700:2022, CEN catalog entry.
  https://standards.iteh.ai/catalog/standards/cen/de77ad5b-7519-47ab-8dfa-b1d0cd6f46e1/en-14700-2022
  and SNV listing https://connect.snv.ch/en/sn-en-14700-2022
- [T1] ASTM G65-16(2021), store page.
  https://store.astm.org/g0065-16r21.html

**Strip, PTA and cladding**

- [X2] voestalpine Böhler Welding, *Strip Cladding*.
  https://www.voestalpine.com/welding/global-en/products/product-search/strip-cladding/
  Soudotape catalog [S host]:
  https://themptools.in/wp-content/uploads/2020/10/STRIPS-AND-FLUXES-FOR-ELECTROSLAG-AND-SUBMERGED-ARC-WELDING.pdf
- [X3] US Patent 8,828,312, "Dilution control in hardfacing severe service components" [S].
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8828312
- [K1] Kennametal, Conforma Clad cloth-based cladding.
  https://kennametal.com/us/en/products/conforma-clad-wear-resistant-coatings/cloth-based-cladding.html

**SSAB Duroxite**

- [S1] SSAB, *Duroxite Workshop*, 809-en V2-2025.
  https://www.ssab.com/-/media/files/en/duroxite/809enduroxite-workshopv22025.pdf?m=20250701091030
- [S2] SSAB, *Duroxite Guarantees*, 811-en V1-2025.
  https://www.ssab.com/-/media/files/en/duroxite/811enduroxite-guaranteesv12025.pdf?m=20251204131742
- [S3] SSAB, *Duroxite Brochure*, 800en 2024.
  https://www.ssab.com/-/media/files/en/duroxite/800en-duroxite-brochure-2024.pdf?m=20241213141812
- [S4] SSAB, *Duroxite Overlay US stock plate dimensional program*, 813-us v2-2026.
  https://www.ssab.com/-/media/files/en/duroxite/813-us-duroxite-overlay-us-stock-plate-dimensional-program-v2-2026.pdf?m=20261130072840
- [S5] SSAB, Duroxite 100 US.
  https://www.ssab.com/en-us/brands-and-products/duroxite/product-offer/plate/100-us
- [S6] SSAB, Duroxite Cr-free Wire.
  https://www.ssab.com/en-us/brands-and-products/duroxite/product-offer/duroxite-cr-zero-wire

**Eutectic Castolin**

- [C1] Eutectic Castolin, *CastoDur Diamond Plate* (USA), 05-2021.
  https://www.castolin.com/sites/default/files/products/docs/CDP-Wear-Plate-USA.pdf
- [C2] Eutectic Castolin, *CDP 4624* (US), 02/17.
  https://www.castolin.com/sites/default/files/epic_import/Brochures/6_documents_us/CDP-4624.pdf

**CCO and wear-plate makers**

- [M1] JADCO, "JADCO Delivers Straight Talk". https://jadcomfg.com/jadco-delivers-straight-talk
- [M2] Clifton Steel, Chromium Carbide Overlay Plate.
  https://www.cliftonsteel.com/steel-products/chromium-carbide-overlay-plate
- [M3] Trimay, Agriculture and Grain. https://trimay.com/agriculture-and-grain/
- [M4] TASSCO, COMP-C. https://www.tassco.com/products/comp-c/
- [M5] St. Lawrence Steel, Ultra-Met. https://www.stlawrencesteel.com/materials/ultra-met
- [M6] Alabama Hard Surfacing, Chromium Overlay Plate.
  https://chromiumcarbideoverlayplate.com/chromium-overlay-plate/
- [M7] Tricon Wear Solutions catalog. https://catalogs.triconwearsolutions.com/view/111988237
- [M8] Logan Corp, Wear Steel. https://logancorp.com/wear-steel/
- [M9] Canadian Wear Technologies, Abreco Wear Plate and Wear Materials.
  https://canadianweartech.com/wear-plate/ and https://canadianweartech.com/wear-materials/
- [M10] Soluroc, Abreco. https://soluroc.com/en/abreco/
- [M12] *Rock to Road*, "Martin Engineering introduces Arcoplate" [S].
  https://www.rocktoroad.com/martin-engineering-introduces-arcoplate-4539/
- [M13] Prairie States Industrial Supply, Chromium Carbide Overlay (JADCO CHROMEWELD
  distributor) [S]. https://prairiestatesind.com/product/chromium-carbide-overlay/
- [M14] HardSteel Wear Products, LinkedIn company page [S].
  https://linkedin.com/company/hardsteel-wear-products

**Regulators**

- [O1] OSHA, 29 CFR 1910.1026 Chromium (VI).
  https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026
- [O2] California Air Resources Board, Welding Emissions program page.
  https://ww2.arb.ca.gov/our-work/programs/welding-emissions/about
