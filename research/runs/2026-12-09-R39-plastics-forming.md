# Verification: R39 forming plastics, rigid PVC profiles first (2026-12-09)

Research for a small North American maker of replacement screen media and wear parts, called
"the fabricator" in the text. It ran 2026-12-09 in the owner's session, not from a claude.ai
prompt, and is filed here because the owner allowed the general research to be public
(`docs/decisions.md`, 2026-12-04). It builds on R33 to R38 and names where it found them wrong.
The receiving session swept it for document-sharing links, unofficial copies of standards and
company detail, and removed one link to a copy of a handbook.

| Claim | Status | Checked against (2026-12-09) |
|---|---|---|
| Everything | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Forming plastics, rigid PVC profiles first (R39, 2026-12-09)

For a fabricator planning a bend test for extruded rigid PVC (PVC-U) profiles and strips, such as screen-panel edging or seals, on a bending machine with stops and shims. It covers ASTM D1784 classes, cold-bending limits, hot bending, shrinkage and memory, springback, fixtures and measurement, and the test plan with its ASTM methods, then HDPE, UHMW-PE, polyurethane and polycarbonate. Earlier runs R33 to R38 cover steel forming only; no claim in them about plastics was found wrong. Their steel springback formulas (R33 machine-practice §3.5, R34 fabrication-engineering §1.3) do not carry over: plastic springback is viscoelastic and changes with time and temperature (§5).

**Source marking.** Unmarked sources are primary (maker's guide or data sheet, standards body's page or preview, peer-reviewed paper). **[S]** marks a secondary source (distributor, test lab, association). "(inference)" marks a conclusion drawn here; "Needs the standard" a figure only the paid text holds. All sources read 2026-12-09.

---

## 1. What "rigid PVC" means: ASTM D1784 cell classes

ASTM D1784 covers "rigid PVC and CPVC compounds intended for general purpose use in extruded or molded form". The current edition is **D1784-25** [ASTM-1784]. The class is built from base resin, notched Izod, tensile strength, tensile modulus and deflection temperature, plus a flammability requirement. Cell limits below are as reproduced by UL Prospector [S] and Uni-Bell [UB-cell]; needs the standard to confirm against D1784-25.

| Cell (digit) | Property | Cell limits, minimum (digit = value) |
|---|---|---|
| 1st | Base resin | 1 = PVC homopolymer, 2 = CPVC, 3 = PVC copolymer |
| 2nd | Notched Izod (D256) | 1 < 0.65 ft·lbf/in; 2 = 0.65 (34.7 J/m); 3 = 1.5 (80.1); 4 = 5.0 (266.9); 5 = 10 (533.8); 6 = 15 (800.7) |
| 3rd | Tensile strength | 2 = 5,000 psi (34.5 MPa); 3 = 6,000 (41.4); 4 = 7,000 (48.3); 5 = 8,000 (55.2) |
| 4th | Tensile modulus | 2 = 280,000 psi (1,930 MPa); 3 = 320,000; 4 = 360,000; 5 = 400,000 (2,758); 6 = 440,000 (3,034) |
| 5th | DTUL at 264 psi (1.82 MPa) | 2 = 131 °F (55 °C); 3 = 140 °F (60 °C); 4 = 158 °F (70 °C); 5 = 176 °F (80 °C) … up to 11 = 284 °F (140 °C) |

| Product | Class and typical values | Meaning for the bender | Source |
|---|---|---|---|
| Type I Grade 1 PVC (GEHR rod and sheet) | 12454; Izod 2.2 ft·lbf/in; HDT 158 °F (70 °C) | Lowest notched toughness class | [UB-cell] [GEHR] |
| Vycom Vintec II (high-impact sheet) | 16444; Izod 18 ft·lbf/in; HDT 176 °F (80 °C) | Impact-modified: tougher, more prone to whitening (§3) | [VYC-V2] [S] |
| CPVC (pipe) | 23447; HDT 212 °F (100 °C) | Forms hotter (§4) | [SPC] [S] |

**Profiles.** Building-profile compounds are classed under **ASTM D4216-22**, which adds linear expansion; it is "not applicable to finished building products" [ASTM-4216]. A cell class identifies the compound, not how a profile bends (inference).

**PVC-U in Europe.** Simona PVC-CAW: yield 58 MPa (8,400 psi), 4 % elongation at yield, modulus 3,300 MPa, notched Charpy 4 kJ/m², service 0 to +60 °C (32 to 140 °F); impact-modified PVC-MZ-COLOR 8 kJ/m², −20 to +60 °C [SIM-HB §4.3]. Röchling Trovidur: yield 45 MPa, notched 2 kJ/m², 0 to 60 °C [ROE-TRO].

## 2. Cold bending limits

### 2.1 The governing number is outer-fiber strain

Simona gives the surface-layer strain of a cold-bent wall as **ε_R (%) = 50 · s / r** (s = wall thickness, r = bending radius), and tabulates the "tolerable surface-layer strain" [SIM-HB §9.10]:

| Material | Tolerable strain, % | Minimum r = 50 s / ε | Source |
|---|---|---|---|
| PVC-U | 0.20 | **250 × thickness** | [SIM-HB] |
| CPVC | 0.10 | 500 × thickness | [SIM-HB] |
| PE-HD | 1.00 | 50 × thickness | [SIM-HB] |
| PP-H | 0.50 | 100 × thickness | [SIM-HB] |

Simona adds: "in tank construction virtually no cold bending is permissible" for PVC-U; keep the deformation rate "low and constant", since "Sudden deformations can generate spontaneous stress peaks, which can lead to fracture"; and stress is highest at forming, relaxing mostly in the first 100 hours, so avoid "additional loads after load application, e.g. impact load" [SIM-HB].

### 2.2 Other makers, compared

| Source | Product | Cold-bend minimum radius | Condition |
|---|---|---|---|
| Simona [SIM-HB] | PVC-U sheet | 250 t (0.2 %) | Held long-term (tanks) |
| Veka [VEKA] | VEKAPLAN PVC-U | **250 t** | Sheet "at least 18 °C" (64 °F) |
| Palram [PAL-CLR] | PALCLEAR solid PVC | **200 t** | "without damaging their mechanical performance" |
| pro-K [PROK] [S] | Compact sheet | 0.1 % strain (2 mm → 1 m), about **500 t** | Source sentence lacks its "not"; read as a limit |
| Kömmerling [KOEM] | PVC foam sheet | About 100 t | Foam only |
| Uni-Bell [UB-inst] | PVC pipe | 250 × OD | About 0.2 % strain, matching Simona (inference: OD / 2R = 1/500) |

**Worked radii at 250 t (inference, from Simona and Veka):**

| Thickness | 1/16 in (1.6 mm) | 1/8 in (3.2 mm) | 3/16 in (4.8 mm) | 1/4 in (6.4 mm) |
|---|---|---|---|---|
| Minimum cold radius | 15.6 in (397 mm) | 31.3 in (794 mm) | 46.9 in (1,191 mm) | 62.5 in (1,588 mm) |

These limits are for a strip **held curved** in service (edging sprung round a radius and fastened). A **permanent** cold set needs yield: with about 4 % elongation at yield [SIM-HB], the outer fiber yields near R ≈ t / (2 × 0.04) ≈ 12 t (inference). Between 250 t and 12 t the strip springs back almost fully; below it, it sets but may whiten, craze or crack (§3). **No PVC maker read here endorses cold brake-bending rigid PVC to a set**; brake bending appears only in the polycarbonate guides (§8.4).

### 2.3 Temperature sensitivity below 15 °C (59 °F)

| Evidence | Value | Source |
|---|---|---|
| Notched impact, PVC-MZ-COLOR | 8 kJ/m² at +20 °C (68 °F); 4 kJ/m² at −20 °C (−4 °F) | [SIM-MZ] |
| Rated service floor, PVC-CAW and Trovidur | 0 °C (32 °F) | [SIM-HB] [ROE-TRO] |
| Minimum sheet temperature for cold bending | 18 °C (64 °F) | [VEKA] |
| PVC pipe at 32 °F (0 °C) | 70 % to 90 % of its 73 °F (23 °C) impact strength | [UB-cold] |
| Some PVC grades | Impact at −20 °C about half that at +20 °C; transition "dependent on formulation" | [VIN] (pipe maker, citing ICI) |
| Vycom Celtec foam PVC | Die cuts fracture below 75 °F (24 °C) | [CELTEC] |

No source gives a hard 15 °C (59 °F) threshold; it sits between Veka's 18 °C and the 0 °C service floor (inference). Condition strips at a recorded temperature before every cold test (§7).

## 3. Stress whitening, crazing and notch sensitivity

- **Whitening** in impact-modified PVC is light scattered by **cavities in the rubber modifier particles**; crazing "did not significantly contribute" (BASF, 1977) [BRE]. Kaneka sorted PVC/MBS failures into ductile without whitening, ductile with whitening, and brittle without whitening, depending on strain rate and temperature [TAK]. Arkema: "A stress whitening resistant MBS will have limited impact performance" [ARK]. **A tougher strip is more likely to whiten, and whitening alone is not a crack** (inference).
- **Crazes** in brittle polymers are "cracks bridged by polymer fibrils" running across the load direction [ARK]. On unmodified Type I PVC, a craze is the first step toward a crack (inference).
- **Notch sensitivity.** Type I is in the lowest Izod class; PVC-CAW notched is 4 kJ/m² against 25 for PE 100 and 180 for PE 1000 [SIM-HB]. PC makers warn "the tiniest fissure may initiate cracks" at a bend [PALSUN] and ask for "notch-free edges" [LEXAN]; deburr PVC strips the same way (inference).
- **Hot bending too cold** does the same: it "will render the sheet fragile at the bend", and the stresses "can be detected only by polarized light" (clear sheet) [PAL-CLR].

## 4. Hot bending rigid PVC

### 4.1 Material temperatures by maker

| Maker / product | Bending or line bending | Hot forming / thermoforming | Upper limit | Source |
|---|---|---|---|---|
| Simona PVC-U | Bend, then "locked until the material has solidified" | Oven **110 to 140 °C (230 to 284 °F)**; vacuum 160 to 180 °C (320 to 356 °F) | Elongation at break has "a minimum at 135 °C" (275 °F) | [SIM-WI] |
| Kömmerling KömaDur (solid) | **120 to 140 °C (248 to 284 °F)** | 135 to 180 °C (275 to 356 °F) | Above 180 °C (356 °F) discoloration, then damage; never form at or below 90 °C (194 °F) | [KOEM] |
| pro-K [S] (German sheet makers' group) | Compact sheet 120 to 140 °C | 135 to 180 °C | 180 °C | [PROK] |
| Veka VEKAPLAN | — | — | Surface not above **180 °C** (356 °F) | [VEKA] |
| Palram PALCLEAR / PALOPAQUE | **95 to 105 °C (203 to 221 °F)** | Same | Colder: bend goes "fragile" | [PAL-CLR] |
| Simona CPVC | — | Oven 140 to 160 °C (284 to 320 °F) | — | [SIM-WI] |

The common band for solid PVC-U is **110 to 140 °C (230 to 284 °F)**; Palram's 95 to 105 °C is an outlier for its own clear grade (inference). Lubrizol's CPVC forming temperatures were not found; Corzan pages say only that sheet can be thermally bent [CORZ].

### 4.2 Heat time and heating method

| Rule | Value | Source |
|---|---|---|
| Strip heater, PVC sheet | **30 to 40 s per mm** (about 95 to 127 s per 1/8 in). Heat both sides above 4 mm (0.16 in) | [PAL-WEB] |
| Forced-air oven, PVC hot forming | **3 min × thickness in mm** (9.5 min per 1/8 in) | [SIM-WI] |
| Both-side heating | From 3 mm (Kömmerling, Simona, PALCLEAR) | [KOEM] [SIM-WI] [PAL-CLR] |
| Measure the sheet, not the heater | Contactless IR thermometer or "temperature measuring strips" | [SIM-WI] |

### 4.3 Radius, heated-zone width and leg length

| Rule | Value | Source |
|---|---|---|
| Minimum hot-bend radius | **2 t** (Simona; Palram for foam and PALIGHT); **2 to 3 t** (Kömmerling, Veka, pro-K); **3 t** for PALCLEAR | [SIM-WI] [KOEM] [VEKA] [PAL-CLR] |
| Heated-zone width | At least **5 t**. A wider heated zone gives a larger radius | [KOEM] [VEKA] [PAL-CLR] |
| Tighter bend | Narrow heat on the inside face, wide heat on the outside face | [PAL-WEB] |
| Leg length | Legs at least **20 t** do not warp. With shorter legs, heat the whole piece | [KOEM] [PROK] [PAL-WEB] |
| Long bend lines | Up to about 1 m (39 in) stays flat; longer goes concave; cool in a jig | [PAL-CLR] |
| Sharp corners in thick sheet | Mill an inside V-groove 1° wider than the bend (91° for 90°), then bend and bond (Kömmerling: foam sheet 8 mm and up) | [KOEM] [VEKA] |

### 4.4 Holding and cooling

Clamp at the angle "until it cools down and sets", avoiding "sudden drafts" [PAL-CLR]; fans or compressed air speed cooling [PAL-WEB] [SIM-WI]. Simona minimizes distortion with "slow cooling rate, low demoulding temperature (40 °C)" [SIM-WI], so a release temperature near **40 °C (104 °F)** at the bend is a sensible test variable (inference). **Fumes:** hot-form PVC "in a highly ventilated area" [PAL-CLR].

## 5. Shrinkage, memory and springback

- **Memory.** Extrusion orients the molecules; above the glass transition "the above memory effect is resumed" [SIM-HB §9.5], and orientation cannot be removed "by conventional annealing" [SIM-HB §9.4].
- **How much it shrinks.**

  | Product | Shrinkage when heated | Source |
  |---|---|---|
  | PVC sheet, thermoformed | 0.5 to 1 % along extrusion (male tool) | [SIM-WI] |
  | PVC sheet | About 0.5 % | [PROK] |
  | PVC-U profiles | EN 479: 100 °C (212 °F) for 60 min, marks 200 mm apart read to 0.1 mm, three specimens ≥ 250 mm. Window profiles ≤ 2.0 % (EN 12608-1, needs the standard; quoted by an association [S]) | [EN479] [UWDMA] |
  | Extruded PC sheet | 2 to 7 % in the machine direction, 0.5 % across | [TUF] |

  A strip heated only at the bend shortens and bows there, and an asymmetric profile twists (inference). **Run EN 479 on each profile lot before the trials**, so a high-reversion lot is not blamed on the process (inference).
- **Hot springback.** The angle opens on cooling: bend "a few degrees tighter … The desired angle may be reached after a few trials" [PAL-CLR]; the PC guides say the same [TUF] [PALSUN].
- **Cold springback** is elastic, then viscoelastic. PC makers wait "1-2 days" [LEXAN] or 24 to 48 h [PALSUN] and overbend 20 to 40° [PALSUN]. No PVC maker gives a figure (Gaps).

## 6. Fixtures and measurement

| Item | Practice | Source |
|---|---|---|
| Strip heater | PTFE-coat a metal contact heater against marking | [PAL-WEB] |
| Bending machine | "pivoted clamps, preferably equipped with a caliper" | [PAL-CLR] |
| Forming surface | Felt-covered fixture [TUF]; wood, not metal, which "may draw heat" [GAR] | [TUF] [GAR] |
| Radius block | Radius set by heated-zone width and block; at least 2 to 3 t | [KOEM] [PAL-WEB] |
| Stops and shims (inference) | Set the stop at target plus trial overbend; shim the stop, not the part; PTFE- or felt-faced clamp beam, clamped outside the heated zone; log every shim | — |
| Temperature | IR thermometer or temperature strips on the surface [SIM-WI]; check IR against a contact probe, as emissivity varies (inference) | [SIM-WI] |
| Angle (inference) | Digital bevel protractor on both legs at release, 1 h, 24 h and 7 days | — |
| Radius (inference) | Radius gauges or comparator on a cut section, at mid-length and both ends | — |
| Length change | Marks 200 mm (7.87 in) apart, read to 0.1 mm | [EN479] |

## 7. Designing the bend test plan

### 7.1 Variables

| Factor | Suggested levels (inference unless cited) | Why |
|---|---|---|
| Profile lot and cell class / grade (Type I vs impact-modified) | 2 lots, at least 1 grade | The compound sets toughness and whitening [BRE] [ARK] |
| Wall thickness | Each thickness made | Heat time and radius scale with t [PAL-WEB] |
| Process | Cold curving; hot line bend | Different failure modes |
| Material temperature (hot) | 110, 125, 140 °C (230, 257, 284 °F) | Simona and Kömmerling band. Avoid ≥ 180 °C [SIM-WI] [KOEM] |
| Heat time | 30, 35, 40 s/mm, one side or both | [PAL-WEB] |
| Radius block | 2 t, 3 t, 5 t | [SIM-WI] [KOEM] |
| Release temperature | 40 °C (104 °F) vs ambient | [SIM-WI] |
| Cooling | Still air vs compressed air | [PAL-CLR] [SIM-WI] |
| Strip temperature for cold tests | 23 °C (73 °F), 15 °C (59 °F), 0 °C (32 °F) | §2.3 |
| Edge finish | Sawn vs deburred | §3 |

Screen with a fractional two-level design, then confirm the chosen setting with a larger run (inference; R38 covers replicates and controls).

### 7.2 Conditioning and sample counts

- **Conditioning.** ASTM D618-21 [D618]; labs describe the usual condition as **40 h at 23 °C / 50 % RH** [DPL] [S] (needs the standard). PVC absorbs little water (0.5 % at saturation [GEHR]), so temperature history matters more (inference).
- **Flexural coupons.** D790-25 is three-point, valid "up to a maximum fiber strain of 5 %"; a material that neither breaks nor yields by then has no D790 strength, and four-point D6272 is suggested [D790]. A lab runs **five replicates**, Procedure A at 0.01 mm/mm/min [DPL] [S]. Cut coupons along and across extrusion [SIM-HB].
- **Shop bend strips** (inference): 5 per combination when screening, 30 at the chosen setting, 5 unbent controls per lot.

### 7.3 ASTM methods that apply

| Method | Edition read | Use in this plan | Source |
|---|---|---|---|
| D1784 | -25 | Cell class on the certificate | [ASTM-1784] |
| D790 | -25 | Flexural: as-received vs heated-and-cooled coupons | [D790] |
| D256 | -26 | Notched Izod; report failure type (C, H, P, NB); Method C under 27 J/m (0.5 ft·lbf/in) | [D256] |
| D4226 | -25 | Falling weight on profile **flat sections**: Procedure A energy to failure, B to *brittle* failure; valid "only to the flat section that has been tested" | [D4226] |
| EN 479 | 2018 | Heat reversion of the lot | [EN479] |

D4226 cannot test the bend itself: test the legs against unbent controls, and add a labelled shop drop test on bent parts at 0 °C (32 °F) (inference).

### 7.4 Pass and fail (to agree with the customer; inference unless cited)

1. No crack or craze at 10× outside the bend at 24 h, and again after the cold impact check.
2. Whitening: none on Type I; on impact-modified grades, rated on a photo scale and accepted only if bent-part impact matches controls [BRE] [ARK].
3. Angle in tolerance at 24 h, with no more than an agreed change by 7 days.
4. Inside radius at least 2 to 3 t hot [SIM-WI] [KOEM], 250 t for held cold curves [SIM-HB] [VEKA].
5. Length change and bow in tolerance [PAL-CLR].
6. D4226 Procedure B energy on the legs within an agreed margin of the controls.

## 8. Other plastics a screen-media maker forms

### 8.1 HDPE (PE-HD)

| Item | Value | Source |
|---|---|---|
| Cold-bend strain limit | 1.0 % → **r ≈ 50 t** | [SIM-HB] |
| Hot-forming temperature | Oven 125 to 150 °C (257 to 302 °F) [SIM-WI]. Röchling Polystone G thermoforming 285 to 300 °F (141 to 149 °C) [ROE-G] | |
| Heat time | Oven **6 min × mm** (about 19 min per 1/8 in) [SIM-WI]. Röchling "10 minutes per 1/8 in" (3.2 mm) [ROE-G]. **The two disagree by about 2×**: measure the core temperature | |
| Shrinkage | 2 to 3 % along extrusion; more for female forming | [SIM-WI] |
| Edge radius when formed | 2 to 3 t | [SIM-WI] |
| Expansion | 1.8 × 10⁻⁴ /K, about 15× steel | [SIM-HB] |

Unpigmented HDPE turns transparent at forming temperature, a visual check [SIM-WI].

### 8.2 UHMW-PE (PE 1000, TIVAR, Polystone M, Gar-Dur)

| Item | Value | Source |
|---|---|---|
| Above the melt | Thermoforms "only … to a limited extent" [SIM-WI], but does not flow: shape it above 265 °F (129 °C); below that "causes residual stress" [GAR] | [SIM-WI] [GAR] |
| Forming temperature | **280 to 300 °F (138 to 149 °C)**, when it turns translucent | [GAR] |
| Heating | Air-circulating oven or oil bath are the most uniform | [GAR] |
| Forms and cooling | Wood forms, not metal. "clamp the workpiece … until it is completely cooled". Cover thick parts with a blanket to cool slowly | [GAR] |
| Cold forming | Thin (under 1/8 in) sheet can be forced to large contours and fastened | [GAR] |
| Data (TIVAR 1000) | Melt 135 °C (275 °F); expansion 200 µm/m·K; service to 180 °F (82 °C) | [MCAM] |

### 8.3 Polyurethane

- **Cast (thermoset) PU** "cannot be melted and reformed" [GAL-TPU]; it takes its shape in the mould. Working range −40 to 160 °F (−40 to 70 °C); at 200 °F (93 °C) properties are about half; the bond to metal "weakens considerably above 160 °F" [GAL-DG]. Not brittle above −80 °F (−62 °C), stiffer below 0 °F (−18 °C) [GAL-TPU]. Bend it only elastically, by clamping or fastening (inference).
- **TPU** is extruded as profiles at 160 to 230 °C melt [COV-TPU] and decomposes from about 230 to 240 °C (446 to 464 °F) [BASF] [COV-TPU]. **No hot-bending figure for TPU was found** (Gaps).

### 8.4 Polycarbonate

| Item | Value | Source |
|---|---|---|
| Cold curving | **100 t** (Lexan, Tuffak); **150 t** (Makrolon sheet, Exolon manual); **200 t** (Palsun) | [LEXAN] [TUF] [EXO] [PALSUN] |
| Brake bending | Tuffak to 0.177 in (4.5 mm), up to 90°; thicker or FR grades strip-heat [TUF]. Palsun: overbend 20 to 40°, wait 24 to 48 h; bending lowers "mechanical properties, UV resistance, and chemical resistance" at the line [PALSUN] | |
| Hot line bending | Sheet **155 to 165 °C (311 to 329 °F)** [LEXAN] [PALSUN]; heater 340 to 365 °F (171 to 185 °C), about 30 s on the fixture [TUF]; minimum radius 3 t [PALSUN] | |
| Pre-drying | None for line bending to 4.5 mm [TUF]; for thermoforming 120 to 125 °C (248 to 257 °F), 7 h at 3 mm, 22 h at 6 mm [EXO] | |
| Thermoforming | Sheet 340 to 415 °F (171 to 213 °C), best 350 to 375 °F [TUF] | |
| Shrinkage | 2 to 7 % in the machine direction, 0.5 % across [TUF] | |
| Annealing | 250 °F (121 °C), 15 min per 0.125 in (3.1 mm), cooled slowly, fixtured [TUF] | |

## Issues and resolutions

| Issue | Cause | Fix | Source |
|---|---|---|---|
| Cold-curved strip cracks in service | Strain over 0.2 % | Radius ≥ 250 t; bend slowly; no impact after | [SIM-HB] [VEKA] |
| Strip snaps in a cold shop | Impact falls with temperature | Strips at 18 °C (64 °F) or warmer; impact-modified grade | [VEKA] [SIM-MZ] [UB-cold] |
| White band on a bend | Modifier cavitation | Larger radius or hot bend; judge by impact, not colour | [BRE] [TAK] [ARK] |
| Hot bend brittle | Bent too cold | Measure the surface; 110 to 140 °C | [PAL-CLR] [SIM-WI] [KOEM] |
| Discolored or rough bend | 180 °C (356 °F) or more | Lower heat; heat both sides | [KOEM] [VEKA] |
| Angle opens after release | Recovery on cooling | Trial overbend; hold to about 40 °C; measure at 24 h | [PAL-CLR] [SIM-WI] |
| Short leg warps | Leg under 20 t | Heat whole piece, or trim a longer leg | [KOEM] [PROK] |
| Profile shortens or twists | Orientation recovers above Tg | EN 479 per lot; even heat; allow length | [SIM-HB] [EN479] |
| Cracks start at the edge | Saw notches | Deburr edges (inference for PVC) | [PALSUN] [LEXAN] |
| Fumes | Decomposition | Hood; stay under 180 °C | [PAL-CLR] [KOEM] |
| UHMW bend stressed | Under 265 °F, or metal form | 280 to 300 °F on wood; clamp till cool | [GAR] |
| PC bubbles | Moisture | Dry at 120 to 125 °C above 4.5 mm | [TUF] [EXO] |

## Gaps

- **D1784-25 cell table; D790, D256 and D4226 specimen counts**: read through Prospector, Uni-Bell and labs. *Buy the standards.*
- **Bending guidance from a PVC profile extruder or the Vinyl Institute**: none found; all sources cover sheet, pipe or window profiles. *Ask the supplier for cell class, heat reversion and bending advice.*
- **Cold brake-bending rigid PVC to a set, and PVC springback figures**: no maker gives either. *Shop test (§7).*
- **Lubrizol's own CPVC forming temperatures**: not found (Simona's 140 to 160 °C used). *Ask Lubrizol.*
- **EN 12608-1:2026 heat-reversion limits**: association quote only. *Buy it if reversion becomes an acceptance test.*
- **TPU hot-bending temperatures; MCAM bending guidance for TIVAR**: not found. *Ask the maker of the grade.*
- **Whitening acceptance**: no standard limit. *Agree a photo scale tied to impact results.*

## Sources

All read 2026-12-09.


- [ASTM-1784] ASTM D1784-25: https://store.astm.org/d1784-25.html
- [ASTM-4216] ASTM D4216-22: https://store.astm.org/d4216-22.html
- [D4226] ASTM D4226-25: https://store.astm.org/d4226-25.html
- [D256] ASTM D256-26: https://store.astm.org/d0256-26.html
- [D790] ASTM D790-25: https://store.astm.org/standards/d790
- [D618] ASTM D618-21: https://store.astm.org/standards/d618/
- [DPL] [S] Applus+ DatapointLabs, ASTM D790 testing: https://www.datapointlabs.com/CommonStandards/ASTM_D790
- UL Prospector [S], PVC cell classification D1784: https://plastics.ulprospector.com/properties/ASTMD1784
- [UB-cell] Uni-Bell, PVC Pipe Materials: Cell-Class Explained (2016): https://www.uni-bell.org/Portals/0/ResourceFile/pvc-pipe-materials-cell-class-explained.pdf
- [UB-inst] Uni-Bell, Installation Guide for Gasketed-Joint PVC Pressure Pipe: https://uni-bell.org/Portals/0/ResourceFile/installation-guide-for-gasketed-joint-pvc-pressure-pipe.pdf
- [UB-cold] Uni-Bell, Cold Weather: No Practical Effect on PVC Pipe (2013): https://www.uni-bell.org/portals/0/ResourceFile/cold-weather-no-practical-effect-on-pvc-pipe-installation-and-use.pdf
- [VIN] Vinidex, PVC pipes in low temperature applications (VX-TN-4P): https://www.vinidex.com.au/resources/technical-resources/technical-notes/pvc-pipes-in-low-temperature-applications-vx-tn-4p/
- [GEHR] GEHR, PVC Type I technical data sheet (R 03/29/2022): https://www.gehrplastics.com/wp-content/uploads/2024/04/PVC-Type-I-GEHR-Technical-Data-Sheet-R-03-29-2022.pdf
- [VYC-V2] [S] Vycom Vintec II data sheet, distributor-hosted: https://offers.hppi.com/hubfs/Material%20Data%20Sheets/PVC-Data-Sheet.pdf
- [SPC] [S] JM Eagle industrial catalog (2021), PVC and CPVC properties: https://www.southernpipe.com/ASSETS/DOCUMENTS/CMS/EN/PCPV8010_Catalog.pdf
- [SIM-HB] Simona, technical.Handbook (§4.1 to 4.3, 5.2.3, 9.4 to 9.6, 9.10): https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Technische_Informationen/technical.Handbook_SIMONA_Plastics.pdf
- [SIM-WI] Simona, work.info Thermoforming, Hot-Forming, Bending (06/2018): https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Verarbeitungshinweise/work.info_Thermoforming__Hot-Forming__Bending.pdf
- [SIM-MZ] Simona, PVC-MZ-COLOR product information: https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Produktinformationen/Halbzeuge_und_Fertigteile/SIMONA_PVC-MZ-COLOR_-_High_impact_strength_and_excellent_thermoforming_properties.pdf
- [ROE-TRO] Röchling, Trovidur PVC-U white data sheet (release 2025-05-05): https://www.roechling.com/fileadmin/assets/Technical%20Data%20Sheet%20Trovidur%C2%AE%20PVC-U%20white%20591337%20EN.pdf
- [ROE-G] Röchling, Polystone G and P brochure (2/2017): https://www.roechling.com/fileadmin/downloads/Roechling_Industrial/Brochures/EN/Polystone/Rochling_Polystone_G_and_P.pdf
- [KOEM] Kömmerling, PVC-U sheets in use (processing guidelines): https://www.komasheets.com/cms16/files/Koemmerling-PVC-U-sheets-in-use-brochure-24211700600826-web.pdf?download=1
- [VEKA] [S] Veka, VEKAPLAN processing guidelines (09/2023), distributor-hosted: https://shop.igepa.be/media/16/e5/ca/1710894867/H-602-5127-1_VEKAPLAN-PROCESSING-GUIDELINES_EN__092023.pdf
- [PROK] [S] pro-K, Technisches Merkblatt Verarbeitungsempfehlungen für PVC-Platten (January 2016): https://www.pro-kunststoff.de/assets/Merkbl%C3%A4tter%20und%20Co/PVC%20Verarbeitungsempfehlungen-f%C3%BCr-PVC-Platten-Januar-2016.pdf
- [PAL-WEB] Palram, PALCLEAR product page (heat and cold bending FAQ; downloads list): https://www.palram.com/product/palclear-pvc-flat-sheets/
- [PAL-CLR] Palram, PALCLEAR and PALOPAQUE Fabrication Guide (En), revision 03.2026, from the downloads on [PAL-WEB]
- [CELTEC] Plaskolite Vycom, Celtec user manual (2023): https://plaskolite.com/docs/default-source/fab/fab053_vyc_celtec.pdf
- [CORZ] Lubrizol, Corzan CPVC ducting specification: https://www.corzan.com/en-us/specification/ducting-specification
- [EN479] EN 479:2018 preview, SIST: https://preview.sist.si/sist-preview/61636/9532b68fd2624b72ba22878c9b17236f/SIST-EN-479-2018.pdf
- [UWDMA] [S] uPVC Window and Door Manufacturers Association (India), webinar on uPVC profiles (2020): https://www.uwdmaindia.org/wp-content/uploads/2020/06/webinar-upvc-profiles.pdf
- [BRE] Breuer, Haaf, Stabenow, "Stress whitening and yielding mechanism of rubber-modified PVC", J. Macromol. Sci. B (1977): https://doi.org/10.1080/00222347708212908 (abstract, 2026-12-09)
- [TAK] Takaki et al., "Fracture behavior of PVC/MBS polymer blends", Polym. Eng. Sci. (1994): https://doi.org/10.1002/pen.760340810 (abstract, 2026-12-09)
- [ARK] Arkema, SPE PVC101 workshop, acrylic impact modifiers (2021): https://www.4spe.org/files/events/Webinars/SPE-Workshop-Acrylic-Impact-Modifiers-for-PVC-Inoubli-July-2021.pdf
- [GAR] Garland Manufacturing, Gar-Dur UHMW heat forming: https://garlandmfg.com/uhmw-plastics/heatformingparts/
- [MCAM] Mitsubishi Chemical Advanced Materials, TIVAR 1000 colors data sheet (2023): https://www.mcam.com/mam/datasheets/PE-TIVAR%C2%AE%201000%20UHMW-PE%20colors_en_US.pdf
- [GAL-TPU] Gallagher Corporation, Thermoplastic Urethane vs Thermoset Urethane (2017): https://gallaghercorp.com/white-papers/thermoplastic-urethane/
- [GAL-DG] Gallagher Corporation, Design and Application Guide: https://gallaghercorp.com/wp-content/uploads/2017/06/Gallagher-knowledge-center-6-6-17.pdf
- [COV-TPU] Covestro, Processing of TPU by Extrusion and Special Processes: https://solutions.covestro.com/-/media/covestro/solution-center/brands/downloads/imported/1557310989.pdf
- [BASF] BASF, Elastollan processing recommendations: https://download.basf.com/p1/8a8081c57fd4b609017fd648bf3150e4/en/Elastollan%3Csup%3E%C2%AE%3Csup%3E_-_Thermoplastic_Polyurethane_Elastomers_(TPU)_-_Processing_Recommendations_Brochure_English.pdf
- [TUF] Plaskolite, TUFFAK polycarbonate fabrication guide: https://plaskolite.com/docs/default-source/fab/fab015%5Ftuf%5Fen.pdf
- [LEXAN] Polyvantis, LEXAN Sheet Processing, Forming and Fabricating Guide (2025): https://www.polyvantis.com/files/polyvantis-content/dokumente/LEXAN%E2%84%A2%20SHEET%20%28technical%20guides%29/LEXAN%E2%84%A2%20Sheet%20-%20Processing%2C%20Forming%20and%20Fabricating%20Guide%202025.pdf
- [EXO] Exolon Group, Makrolon sheet technical manual: https://www.exolongroup.com/index.php/fuseaction/download/lrn_file/mf0261_e_170828.pdf
- [PALSUN] [S] Palram, PALSUN technical guide, distributor-hosted: https://www.perspex.co.uk/Perspex/media/General/technical-library/PDFs/Polycarbonate-Fabrication-Guide.pdf
