# Verification: R39 forming sheet metal from 10 to 22 gauge (2026-12-09)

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
# Forming sheet metal, 10 to 22 gauge (R39, 2026-12-09)

This covers press brake and folding (leaf) machine forming of 10 to 22 gauge sheet, about
0.135 in (3.4 mm) to 0.030 in (0.76 mm): bare cold-rolled (ASTM A1008) and hot-rolled (A1011)
steel, galvanized (A653 G60, G90), galvannealed, and 304 stainless. It adds to the
`plate-and-sheet-forming` module, R33 (`forming-and-welding`, `galvanized-sheet`,
`machine-practice`) and R38 (`galvanized-gauge`), which already hold the galvanized gauge
decimals, A653's coating bend table, the 575·t²/V tonnage rule, tooling styles and the test-strip
K-factor method. New here: stainless and aluminum gauges, die, radius, flange and force by gauge,
K-factor and bend deduction starting values, springback, hems, offsets, holes and reliefs, coating
and finish damage, folding machines and panel benders, and flatness. Every source was read on
2026-12-09. `[S]` marks a secondary source (distributor, job shop, magazine, or a handbook quoted
by a third party); "(inference)" marks a conclusion drawn here; "computed" marks arithmetic done
here; "Needs the standard" marks a value only a paid standard gives.

## 1. Gauge to decimal, by material

| Gauge | Bare steel (MSG), in (mm) | Galvanized (GSG), in | Stainless, US Standard Gauge, in [USC] | Stainless, service-center nominal, in [S-FC] | Aluminum (B&S), in [S-FC] |
|---|---|---|---|---|---|
| 10 | 0.1345 (3.42) | 0.1382 | 0.1406 | not found | 0.1019 |
| 11 | 0.1196 (3.04) | 0.1233 | 0.1250 | 0.1200 | 0.0907 |
| 12 | 0.1046 (2.66) | 0.1084 | 0.1094 | 0.1054 | 0.0808 |
| 14 | 0.0747 (1.90) | 0.0785 | 0.0781 | 0.0751 | 0.0641 |
| 16 | 0.0598 (1.52) | 0.0635 | 0.0625 | 0.0595 | 0.0508 |
| 18 | 0.0478 (1.21) | 0.0516 | 0.0500 | 0.0480 | 0.0403 |
| 20 | 0.0359 (0.91) | 0.0396 | 0.0375 | 0.0355 | 0.0320 |
| 22 | 0.0299 (0.76) | 0.0336 | 0.0312 | not found | 0.0253 |

- Bare and galvanized columns are from R33 §2 and R38 §1.
- The US Standard Gauge is the 1893 Act's table, still law: 16 ga is 0.0625 in at 2.5 lb/ft²
  [USC]. Mate's tooling catalog prints these fractions for stainless and B&S for aluminum [MA1].
- Service centers sell 16 ga stainless at 0.0595 in ±0.003 in [S-FC], so the two stainless
  conventions differ by the whole tolerance band. Ask which one the supplier ships and model the
  certificate decimal (inference). One chart credits a stainless gauge table to ASTM A480 [S-YC];
  nothing read confirms A480 has one.

## 2. Air bending by gauge: die, radius, flange and force

**Die.** Wilson Tool: V = 6t up to 0.105 in, 8t from 0.120 to 0.313 in [WT1]. Amada and Mate: 6t
from 0.5 to 2.5 mm (0.020 to 0.098 in), 8t above [AM2][MA1]. LVD: 8t, minimum 5t, maximum 12t
[LVD]. Mate also sizes V as 2 × punch radius + 2t, next larger die [MA1].

**Radius and flange.** Wilson: inside radius 0.167 V, minimum flange 0.72 V, for 60 ksi
(414 MPa) mild steel bent to 88° [WT1]. Wila: 0.15 V and an outside flange of 0.67 to 0.71 V [WI1].
LVD: flange = f × V, f = 0.77 at 90°, 1.10 at 60°, 2.00 at 30°, 0.63 at 120° [LVD].

The table uses Wilson's inch chart at Wilson's die rule [WT1]. G90 force is scaled by
(t_galv / t_bare)²; 304 by Wilson's ×1.5 for stainless and (t_ss / t_bare)² at the US Standard
Gauge decimal; the 304 radius is 0.21 V, from the 20 to 22% of V quoted for 304 [S-FAB2].

| Gauge | Die V, in (× bare t) | IR, mild, in | Min. flange, in | Tons/ft, bare | Tons/ft, G90 (computed) | Tons/ft, 304 (computed) | IR, 304, in (computed) |
|---|---|---|---|---|---|---|---|
| 22 | 0.236 (7.9) | 0.039 | 0.165 | 2.5 (computed) | 3.1 | 4.1 | 0.050 |
| 20 | 0.250 (7.0) | 0.042 | 0.180 | 2.9 | 3.5 | 4.7 | 0.052 |
| 18 | 0.313 (6.5) | 0.052 | 0.225 | 4.0 | 4.6 | 6.6 | 0.066 |
| 16 | 0.375 (6.3) | 0.063 | 0.270 | 5.6 | 6.3 | 9.2 | 0.079 |
| 14 | 0.500 (6.7) | 0.084 | 0.360 | 6.0 | 6.6 | 9.8 | 0.105 |
| 12 | 0.625 (6.0) | 0.104 | 0.450 | 10.1 | 10.8 | 16.6 | 0.131 |
| 11 | 1.000 (8.4) | 0.167 | 0.720 | 7.2 | 7.7 | 11.8 | 0.210 |
| 10 | 1.000 (7.4) | 0.167 | 0.720 | 9.6 | 10.1 | 15.7 | 0.210 |

- 22 ga uses the 6 mm (0.236 in) V of Wilson's metric chart; its force scales that chart's 20 ga
  figure in the same die, 3.6 tons/ft, by t² (computed). 10 ga in a 1.125 in V: 8.4 tons/ft,
  IR 0.188 in, flange 0.810 in [WT1].
- Material factors: Wilson 0.5 soft aluminum, 1.0 heat-treated aluminum, 1.5 stainless, 2.75
  high-strength steel [WT1]; Wila 1.5 stainless [WI1]; LVD 0.9 for DC01 and DX51D+Z galvanized,
  1.0 S235, 1.35 for 304 and 316, 0.5 for 5754 aluminum [LVD].
- **Charts disagree by about 20%.** LVD's F = 1.42 × L × Rm × S² / (1000 × V) kN (mm, N/mm²)
  [LVD] gives 120 kN/m, 4.1 US tons/ft, for 1.5 mm in V12 at 450 N/mm² (computed); Mate's formula
  agrees [MA1]. Wilson's metric chart gives 5.0 tons/ft for 16 ga in V12 [WT1]. Rate brakes and
  tools on the higher figure; North American mild steel often reaches 80 ksi (550 MPa) tensile,
  above every chart's basis [S-MMFG] (inference).
- Smaller dies cost force: 20 ga in a 4 mm (0.157 in, 4.4t) V takes 5.4 tons/ft against 3.6 in
  6 mm [WT1]. The module's "never below 6t" (Mate) is the strictest rule of the four makers.

## 3. Minimum inside radius, by material

The die sets the air-bent radius; the material sets the floor. Take the larger.

| Material | Minimum inside radius | Source |
|---|---|---|
| A1008 CS Type B | 0t: "bent flat on itself without cracking", any direction | [CC1] |
| CS Type B, hot or cold rolled | Flat on itself "in any direction at room temperature" | [USS1] |
| A1011 SS and HSLAS | Appendix X1: 1t to 4t by grade, such as SS 50 2½t, HSLAS 50 Class 1 2t, Class 2 1½t, HSLAS-F 50 1t | Needs the standard; as quoted [S-AMS][S-SG] |
| A653 galvanized | Coating bend test and X1, by coating and grade | R33 §3, R38 §4 |
| Galvanneal | No coating bend test; powders at any radius | [GI3] |
| 304 annealed, press brake | 0.5t to 1.5t; ¼ hard 1t to 2t; ½ hard 2.5t to 4t; full hard 4t to 6t | [IMOA] |
| 304 annealed, 180° free bend | 0.5t, "independent of the rolling direction" | [IMOA] |
| Austenitic and ferritic stainless | R/t = 1 (duplex 2) | [OK] |
| Stainless | No inside radius sharper than the thickness | [BSSA] |

The stainless sources disagree (0.5t against 1t). A 6t die gives about 1.25t on 304 anyway
(computed), so it matters only for bottoming and hemming (inference).

## 4. K-factor and bend deduction starting values

| Source | Value |
|---|---|
| PTC Creo, from Machinery's Handbook 28th ed. [PTC] | K 0.35 soft brass and copper; 0.41 hard brass, soft steel, aluminum; 0.45 hard copper, bronze, cold-rolled and spring steel |
| SOLIDWORKS sample bend-allowance table [S-SOLM] | K 0.4 for R ≤ 3T, 0.5 above |
| SOLIDWORKS help [SW3] | The sample's values "do not represent any actual bend allowance values" |
| Autodesk Inventor help [ADSK] | Each bend-table cell needs "measured sample pieces"; one file per material |
| DIN 6935, as quoted [S-SIN] | k = 0.65 + 0.5 log10(R/t), K = k/2: 0.325 at R = t, 0.40 at 2t, 0.50 from 5t. Needs the standard |
| R38 §5.3 | 0.44 near R = t, 0.5 from 3t |

Published K at R = t spans 0.325 to 0.45. On 16 ga in its 0.375 in die that moves the bend
deduction 0.011 in per 90° bend, twice the 0.005 in R38 found for modeling galvanized at the bare
decimal (computed).

**Starting bend deductions**, 90° air bend in the section 2 die, BD = 2(R + T) − (π/2)(R + KT)
(computed; BA formula [SW1]):

| Gauge | Bare, K 0.33 / 0.45, in | G90 at GSG decimal, K 0.33 / 0.45, in | 304 at USG decimal, K 0.40 / 0.45, in |
|---|---|---|---|
| 22 | 0.061 / 0.055 | 0.067 / 0.060 | 0.064 / 0.062 |
| 20 | 0.071 / 0.065 | 0.077 / 0.069 | 0.074 / 0.071 |
| 18 | 0.093 / 0.084 | 0.099 / 0.089 | 0.097 / 0.093 |
| 16 | 0.116 / 0.104 | 0.121 / 0.109 | 0.120 / 0.115 |
| 14 | 0.147 / 0.133 | 0.152 / 0.137 | 0.152 / 0.146 |
| 12 | 0.200 / 0.180 | 0.205 / 0.185 | 0.206 / 0.198 |
| 11 | 0.249 / 0.226 | 0.254 / 0.231 | 0.262 / 0.252 |
| 10 | 0.271 / 0.246 | 0.276 / 0.250 | 0.283 / 0.272 |

**Verifying** adds to the module's rule 9: Inventor interpolates between cells, so measure each
angle a part uses [ADSK]; measure the formed radius, which the die sets; keep separate rows per
stainless supplier and for bottomed bends (inference).

## 5. Springback by material

| Material | 90° air bend | Source |
|---|---|---|
| Mild and stainless steel | "usually around 2° to 4°"; Wila sells 86° and 80° dies for it | [WI5] |
| Mild steel | "Normal springback ... is 2° to 4°"; air-bend dies cut 30° to 85° | [CI] |
| At R = t | Cold-rolled 0.75° to 1.0°, hot-rolled 0.5° to 1.0°, 304 2° to 3°, soft aluminum 1.5° to 2° | [S-FAB1] |
| 300-series annealed, die radius 10t | Bend to 100.8° for 90° | [IMOA] |
| Between stainless grades | Proportional to (0.2 YS + UTS) / 2 | [IMOA] |
| Galvanized CS | As the base steel | R33 §3 |

- Springback grows with R/t and yield [WI5][IMOA], so a wide die adds it (inference).
- Angle precision: about ±45′ air bending, ±30′ bottoming, ±15′ coining. Use a die angle below
  the bend, 60° to 30° for 90° [MA1].
- LVD's angle laser corrects up to 12°; some mirror stainless and aluminum "may disrupt" it [LVD].
- A folding beam drives to angle on the sheet's outside, so thickness does not change the angle
  [RAS1]; springback still needs a correction per material (inference).

## 6. Hems: closed, open and teardrop

A press brake hem is a 30° prebend, then flattening [WI2][WI3].

| Hem | Force | Source |
|---|---|---|
| Teardrop, mild steel | 200 × t tons/ft: 16 ga 12.0, 14 ga 14.9, 10 ga 26.9 (computed) | [WT2] |
| Crushed, mild steel | 400 × t tons/ft: 22 ga 12.0, 18 ga 19.1, 16 ga 23.9, 14 ga 29.9, 12 ga 41.8, 10 ga 53.8 (computed) | [WT2] |
| Closed, 304 | 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0 mm: 35, 50, 60, 80, 95, 130, 180, 210, 280 t/m; 1.5 mm = 31.9 US tons/ft | [AM1] |
| Open, 304 | Same thicknesses: 15, 20, 25, 26, 38, 50, 90, 100, 140 t/m | [AM1] |
| Closed, mild steel | 0.6 to 2.6 mm: 23 to 90 t/m; 1.6 mm = 63 t/m (21.2 US tons/ft), near Wilson's 23.9 for 16 ga | [AM1]; pairing from page text, check the print |

Wilson's crushed hem is 400 / 60 = 6.7 times its own vee-die air bend (computed), against the
"4 for hemming tools" in R33 machine-practice §2.5. Rate capacity on Wilson's figure (inference).

**Tool limits.** Wila flattening tools to 2 mm (0.079 in, about 14 ga), because of side forces;
its combined prebend-and-flatten set to 1.5 mm (0.059 in); special tools to 4 mm [WI2][WI3]. Mate
hemming dies 1, 1.5 or 2 mm [MA1]; spring-loaded dies 1 to 3 mm (0.039 to 0.118 in) [MA2]. Wilson's
#34 set: 18 ga or lighter; two-stage set: 16 ga cold-rolled maximum, dies 0.236 in for 20 ga,
0.315 in for 16 ga, 0.394 in for 14 ga [WT3]. LVD: 1.0 mm in an 8 mm hemming die needs a 9.7 mm
(0.38 in) flange, and the open-hem gap closes from 2.7 to 1.7 mm as force rises from 200 to
300 kN/m [LVD]. Wila: a hem always marks the sheet and "will always damage the foil"; a sheet
pushed out of the jaws needs a sharper prebend [WI3].

**Material limits (inference).** A closed hem is 180° at near-zero radius. It suits CS Type B
[CC1][USS1] and galvanized only where A653 allows 0t (CS, G90 and lighter, to 0.079 in; R38 §4.1).
Heavier coatings and gauges, A1011 SS and HSLAS above 1t, and 304 past IMOA's 0.5t take a
teardrop or open hem. Galvanneal takes an open hem and still powders [GI3].

## 7. Offsets and joggles

- Wila's largest standard offset insert has Z = 15 mm (0.59 in), about a V20, good to 3 mm
  (0.118 in) mild steel. A 90° offset needs Z of about 4t; one thickness is possible only at open
  angles [WI6].
- Wilson 90° offset sets run from 0.125 to 0.750 in; the offset "may vary as much as -.020"
  [0.5mm] after bending as all angles will be obtuse"; the HO1 horizontal offset makes offsets of
  about one thickness [WT2].
- Force: 150 × t tons/ft air formed, 300 to 600 × t bottomed [WT2]; 16 ga air formed 9.0 tons/ft
  (computed).

## 8. Flange length, holes, slots and reliefs

**Flange.** Besides section 2, Wila asks for at least 6t and more than half the V [WI4]. Schröder's
bottom beam gauges down to 10 mm (0.39 in) [SCH2]; a panel bender's first bend is at least 5t [PRI].

| Holes near a bend | Distance | Source |
|---|---|---|
| CONIC (tooling maker) | 1.5t + R, hole edge to inside of bend; plus 1.0 mm (0.04 in) for tight hole tolerances | [CON] |
| Job shops | 2t + R to 2.5t + R for holes; 4t + R for slots along the bend | [S-XOM][S-AMS2] |
| Too close | Relief hole or slot on the bend line; Wila RotaBend or Wilson's rotating V-Series dies | [CON][WI4][WT4] |

The sources measure from different references; dimension the reference on the drawing (inference).

**Bend relief.** SOLIDWORKS sets rectangular and obround reliefs at d = ratio × t, both width and
depth past the bend region, ratio 0.05 to 2.0; a tear relief is the minimum [SW2]. Job shops want
at least t wide and longer than the bend radius [S-XOM][S-AMS2]; a ratio of 1 meets that at R ≤ t
(inference). **Corner relief:** no primary source found; job shops stop both flanges about t short
of the corner or notch it square [S-XOM], and panel bender users notch every corner [S-EMSV].

## 9. Grain (rolling) direction

- CS Type B, hot or cold rolled, bends flat in any direction [CC1][USS1].
- A1011 and A1008 SS and HSLAS grades: bending with the bend line parallel to rolling is the harder
  way [S-AMS]; A653's X1 radii assume it (R33 §3).
- Annealed 304 takes a 0.5t 180° bend either way [IMOA]. On brushed finishes direction is about
  appearance: keep polish lines one way on visible faces (inference).

## 10. Galvanized and galvanneal: coating damage and tooling

- Galvanize galls: "care needs to be exercised to prevent flaking resulting from galling".
  Galvanneal powders: "coating cracks and powdering are always present to some degree" [GI3].
- Powdering "rises directly as the thickness increases". Galvanneal stops at A60; many users
  specify A40 or less, automotive about A30; iron over 12% powders "to the point of fouling forming
  dies" [GI3]. Cleveland-Cliffs: A40 and heavier "may not be suitable for higher-forming
  applications"; ship it oiled [CC2].
- "Zinc buildup on the punch and die can also change some forming parameters"; galled zinc on the
  tool ploughs the coating of later parts [CSM]. A shop forming G90 in a narrow V found galled zinc
  at the die line lifting under powder coat [S-FIN] (anecdotal).
- Fixes (inference): the widest V the part allows, large die shoulder radii, oiled coil, a drape
  (section 11), dies wiped each shift, and painted parts inspected along the die line.

## 11. Stainless: marring, film and iron

- **Film:** fabrication films are usually not UV rated, last "as little as 3 or as long as 9
  months", and pass moisture and chlorides; track film age and store dry [IMOA].
- **Iron:** dedicate tools to stainless, or clean rolls, presses and dies of carbon steel first;
  film protects; color-code tools [IMOA].
- **Mark-free tooling:** Wilson's urethane dies, pads and drapes (0.012 to 0.030 in), fabric drapes
  lasting 5 to 8 times longer, and rotating V-Series dies. Oversize the V when it holds a drape; the
  80A pad cuts force about 20% [WT2][WT4].
- **Force:** annealed stainless takes "50 to 60 per cent more power" than carbon steel; polish the
  dies [SSINA].

## 12. Folding machine, press brake and panel bender

RAS, a folding machine maker, compares them [RAS1][RAS2]:

| Factor | Folding machine | Press brake |
|---|---|---|
| Handling | Part lies on the table; one person handles large panels | Operator holds the part; large parts take two |
| Tools | One universal set; adjusts to thickness | Punches and dies per thickness and part |
| Angle | Unaffected by thickness | Thickness variation changes it |
| Surface | Little sliding; suits stainless and coated sheet | Scratches as the sheet slides into the V |
| Against | Higher price; limits on thick sheet and very small radii | Wins on thick, small or high-volume simple parts |

| Machine (rated in 400 N/mm², 58 ksi, steel) | Length × thickness | Source |
|---|---|---|
| Schröder PowerBend Universal | 2,000 mm × 4.0 mm (79 × 0.157 in); 3,200 × 3.0 (126 × 0.118); 4,000 × 2.5 (157 × 0.098) | [SCH2] |
| Schröder MAK 4 Evolution UD | 3,240 × 6.0; 4,040 × 5.0; 5,040 × 4.0 | [SCH1] |
| Thalmann THAKO | 2.0 or 3.0 mm, to 18.2 m (60 ft) | [THA] |
| CIDAN K15-25 / K15-30 | Steel 1.75 mm (15 ga) / 1.50 mm (16 ga); stainless at 600 N/mm² 1.10 mm (19 ga) / 0.90 mm (20 ga) | [CID] |
| Salvagnini P4 panel bender | 3.2 mm steel (410 N/mm²), 2.5 mm stainless (660 N/mm²), at ±90° | [SAL] |

- Stainless rates at about 60% of steel (computed from [CID]); capacity falls with length [SCH2].
  10 ga needs a 4 mm class folder (inference).
- The clamping beam's tool sets the radius: Schröder's standard sharp-nose blade is 30°, R 1.5 mm
  (0.059 in), to 145°, with radius tools R2 to R25 and goose-neck tools for boxes; the folding beam
  takes 10 to 50 mm blades and lowers for thickness and radius [SCH3]. A tinsmith blade with 12 mm
  clearance makes hems [SCH4].
- A panel bender's four universal tools (blades, counterblade, blankholder) cover 0.5 to 3.2 mm
  with no retooling, for flanges on every side [SAL].
- Which wins (inference): a folder for long, thin, wide or coated panels, short flanges and one-offs;
  the press brake for 10 to 12 ga, small parts, acute bends, offsets and special tools.

## 13. Flatness and oil canning

- Oil canning is elastic buckling in flat areas, from coil stress, slitting, forming and thermal
  movement; nobody can promise none [MCA][USS2].
- Remedies: tension-leveled coil, heavier gauge, narrower flats, ribs or cross-breaks, low gloss
  [S-MCN]; backer rods and a set-up roll former [USS2]; U.S. Steel's "buckle resistant" A653 [USS2].
- CS Type B ages into stretcher strain and fluting: roller level just before forming and use old
  stock first [USS1][CC3]. DS Type B does not age once temper rolled [CC3].
- Mill flatness tolerances are in A568 and A924. Needs the standard.

## Issues and resolutions

| Issue | Cause | Fix | Source |
|---|---|---|---|
| Flats off per bend | Wrong gauge chart; generic K | Certificate decimal; K from strips | §1, §4; [ADSK] |
| Outside of bend cracks | Radius under the floor; HSLA the hard way | Wider V or radius punch; bend across rolling | §3; [S-AMS] |
| Angle varies part to part | Thickness variation | Angle measurement, or a folder | [RAS1][LVD] |
| Flange drops into the V | Flange under 0.67 to 0.77 V | Smaller V, longer flange, RotaBend | [WI4][LVD] |
| Hole goes oval | Within 1.5t + R of the bend | Move it; relief slot; rotating die | [CON][WT4] |
| Tear at a bend end | No relief | Relief, ratio about 1 | [SW2] |
| Hem slips out of jaws | Open prebend; tool over capacity | Sharper prebend; right tool | [WI3] |
| Hem cracks | Closed hem on a grade needing over 0t | Teardrop or open hem | §6 |
| Zinc flakes; ridge under paint | Galling at die shoulders | Wider V, oiled coil, drape, clean dies | [GI3][S-FIN] |
| Gray powder in dies | Galvanneal: heavy coat or high iron | A40 or lighter, oiled, clean dies | [GI3][CC2] |
| Scratched stainless or coated face | Sliding over the V | Urethane, drape, rotating die, folder | [WT4][RAS1] |
| Rust spots on stainless | Iron from carbon steel tools | Dedicated or cleaned tools; film | [IMOA] |
| Film will not peel | UV or age | UV-rated film; track its age | [IMOA] |
| Stainless angle open | Springback | Acute die; overbend; first-part check | [WI5][S-FAB1] |
| Offset short | Obtuse angles | Allow -0.020 in; trial part | [WT2] |
| Wavy flat panels | Oil canning | Leveled coil, heavier gauge, ribs | [USS2][S-MCN] |
| Stretcher-strain lines | Aged CS Type B | Level before forming; DS Type B | [USS1][CC3] |

## Gaps

- **Paid standards:** A653-25a's coating bend table and X1, A1011 and A1008 X1, A568 and A924
  flatness. A653's values rest on unofficial copies (R33, R38); A1011's were seen only on an
  unofficial copy and secondary pages, which this report doesn't cite. Buy them.
- **Stainless gauge convention** each supplier ships: ask, and record the certificate decimal.
- **Amada's mild steel hemming table and Wila's flattening table** (catalog page 141): page text
  could not be paired reliably; read the printed pages or ask the makers.
- **K-factor for galvanized, galvanneal or 304** from any maker; **springback** for galvanized and
  heavy hot-rolled from a mill; **folding machine radius** for a given blade: not found. Test.
- **Corner relief** from a primary source: not found. **Jorns:** not read.
- **Zinc pickup rates and die cleaning intervals:** no data; log them in the shop.

## Sources

Primary (all read 2026-12-09):

- [USC] 15 U.S.C. 206, standard gauge for sheet iron and steel, https://www.law.cornell.edu/uscode/text/15/206
- [WT1] Wilson Tool, Air Bending Force Chart B332F, https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_nato3mt2690hp60koahd5hem62/Air-Bend-Force-Chart-B332F-Mar2019.pdf
- [WT2] Wilson Tool, WT-Style tooling B352C (2026), https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_vadirm3aq155l0r68l1dteo72g/B352C_WT_Feb2026_NP.pdf
- [WT3] Wilson Tool, American Planed B360C (2026), https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_iktvfmtkup0k3b88v20094h66n/American%20Planed_B360C_Feb2026.pdf
- [WT4] Wilson Tool, Mark-Free Bending B314F, https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_cliebvb5dh6uja9bggsdls6u3n/Mark-Free%20Bending_B314F_Apr2025.pdf
- [WI1] Wila, Catalog USA p. 140, air bending chart, https://catalog.wilatooling.com/WILA-Catalog-USA/140/
- [WI2] Wila, Catalog USA p. 104, flattening tools, https://catalog.wilatooling.com/WILA-Catalog-USA/104/
- [WI3] Wila, Hemming, https://www.wilatooling.com/en-us/applications/hemming/
- [WI4] Wila, Bending short flanges, https://www.wilatooling.com/en-us/applications/bending-short-flanges/
- [WI5] Wila, Tool angle, https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/tool-angle/
- [WI6] Wila, Offset bending, https://www.wilatooling.com/en-us/applications/offset-bending-z-bending/
- [MA1] Mate, Trumpf-Wila style tooling LIT01198, https://www.mate.com/wp-content/uploads/2016/03/LIT01198_PB_Trumpf-Wila_2016_PN_Rev_A_SPA.pdf
- [MA2] Mate, Spring loaded hemming tools, https://www.mate.com/spring-loaded-hemming-tools/
- [AM1] Amada, Tooling Catalogue 2023 p. 162, https://online.flippingbook.com/view/795609261/162/
- [AM2] Amada, Product Handbook p. 240, https://online.flippingbook.com/view/772006724/240/
- [LVD] LVD, Tooling Essentials, https://www.lvdgroup.com/sites/default/files/uploads/downloads/tooling_essentials_en_nl_fr_de_1.cleaned.pdf
- [CI] Cincinnati, Press brake capacities, https://wwwassets.e-ci.com/PDF/Products/press-brake-capacities-brochure.pdf
- [CON] CONIC, Technical Guidance vol. 14, https://www.conic.co.jp/en/tech/press_brake/pdf/pb_vol14.pdf
- [SW1] SOLIDWORKS 2026 help, K-Factor, https://help.solidworks.com/2026/english/SolidWorks/Sldworks/c_K_Factor.htm
- [SW2] SOLIDWORKS 2026 help, Auto Reliefs, https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_Auto_Reliefs.htm
- [SW3] SOLIDWORKS 2021 help, Bend Table, https://my.solidworks.com/reader/onlinehelp/2021%252Fenglish%252Fsolidworks%252Fsldworks%252Fc_bend_table_overview.htm/bend-table
- [PTC] PTC Creo help, About Bend Tables, https://support.ptc.com/help/creo/creo_pma/r12/usascii/sheetmetal/sheetmetaldesign/About_Bend_Tables.html
- [ADSK] Autodesk Inventor 2025 help, bend tables, https://help.autodesk.com/cloudhelp/2025/ENU/Inventor-Help/files/GUID-27FD9757-5B40-4528-B361-D9BDFDB2EA4D.htm
- [CC1] Cleveland-Cliffs, Cold-Rolled product data (2024), https://www.clevelandcliffs.com/_assets/_986b77cbd5fa024fe96852fcb3a6acb0/clevelandcliffs/db/1190/10473/file/CLF_ProductData_Cold+Rolled_62024.pdf
- [CC2] Cleveland-Cliffs, Hot-Dip Galvannealed product data (2022), https://www.clevelandcliffs.com/_assets/_b503eb80bb1c3054f740b0f048aed257/clevelandcliffs/db/1190/10479/file/CLF_ProductData_Hot-Dipped-Galvannealed_012022.pdf
- [CC3] Cleveland-Cliffs, Steel price book effective 2027-01-01, https://www.clevelandcliffs.com/_assets/_bc70fc87a8efeba330507ff2cb5f19a2/clevelandcliffs/db/1184/10287/description/Cleveland-Cliffs_Steel_Price_Book_effective_1.1.2027_rev._10.22.2026.pdf
- [USS1] U.S. Steel, Mild steels, https://www.ussteel.com/customers/products/mild-steels
- [USS2] U.S. Steel, Buckle Resistant Steel bulletin, https://www.ussteel.com/documents/40705/43746/Buckle+Resistant+Steel.pdf/8ef405f3-9360-ea31-1ce1-f67935df21e6
- [GI3] GalvInfoNote 1.3, Galvanneal: differences from galvanize, https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_3.pdf
- [CSM] Colorado School of Mines, thesis T-3733, friction and formability of galvanized sheet, https://repository.mines.edu/server/api/core/bitstreams/96e47f69-4af9-4e91-bf48-4fe0eca37af3/content
- [OK] Outokumpu, Forming, https://www.outokumpu.com/en/expertise/stainless-basics/forming
- [IMOA] IMOA, Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2020), https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf
- [SSINA] SSINA, Stainless Steel Fabrication, https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf
- [BSSA] BSSA, Forming techniques for stainless steel (1): bending, https://bssa.org.uk/bssa_articles/forming-techniques-for-stainless-steel-1-bending-2/
- [RAS1] RAS, Folding vs press brake bending, https://ras-systems.com/products/folding-machines/comparison-metal-folding-press-brake-bending/
- [RAS2] RAS, FAQ, https://www.ras-online.de/en/know-how/faq/
- [SCH1] Schröder, Industrial sector brochure, https://www.schroedergroup.eu/wp-content/uploads/pdf/Prospekte_EN/Motormaschinen_Industrie_EN_web.pdf
- [SCH2] Schröder, PowerBend Universal brochure (dealer-hosted), https://muncholm.dk/media/jy2hjuoh/brochure-schroeder-svingbukker-powerbend-universal.pdf
- [SCH3] Schröder, MAK II/3 brochure (2009, auction-hosted), https://res.cloudinary.com/bidlogix/raw/upload/fl_attachment/v1548948792/bdx/MAKII_MAK3_DE_EN_ydniuu.pdf
- [SCH4] Schröder, PowerBend Architectural, https://www.schroedergroup.eu/wp-content/uploads/pdf/Prospekte_EN/PBA_EN_Mail.pdf
- [THA] Thalmann, catalog (dealer-hosted), https://www.roofing-tools.com/Files/62062/thalmann-catalogue.pdf
- [CID] CIDAN, Folding machines (magazine-hosted), https://www.roofingcontractor.com/ext/resources/images/directories/roofing_resource/2017/c/1721386/CIDAN_Folders_ss1.pdf
- [SAL] Salvagnini, P4 panel bender, https://www.salvagninigroup.com/en-US/products/panel-benders/P4
- [PRI] Prima Power, panel benders (dealer-hosted), https://imts.com.au/wp-content/uploads/2020/05/Prima-Power-panel-benders.pdf
- [MCA] Metal Construction Association, Oil canning, https://www.metalconstruction.org/index.php/online-education/oil-canning-in-metal-roof-and-metal-wall-systems

Secondary `[S]` (all read 2026-12-09):

- [S-FC] FieldCharts, Sheet metal gauge chart (citing Alro, Ryerson, NBS LC 24), https://fieldcharts.com/metal-and-pipe/sheet-metal-gauge-chart/
- [S-YC] YC Prime Precision, gauge chart, https://www.ycprimeprecision.com/sheet-metal-gauge-chart/
- [S-FAB1] S. Benson, The Fabricator, springback (2014), https://www.thefabricator.com/thefabricator/article/bending/bending-basics-the-hows-and-whys-of-springback-and-springforward
- [S-FAB2] S. Benson, bending sharp (2021, Amada-hosted), https://www.amada.com/america/TEXT%20FILES/When_there_is_no_choice_but_to_bend_sharp.pdf
- [S-MMFG] MachineMFG, Amada air bending chart, https://www.machinemfg.com/air-bending-force-chart/
- [S-AMS] American Steel & Aluminum, ASTM A1011, https://americansteelandaluminum.com/resources/materials/astm-a1011/
- [S-AMS2] American Steel & Aluminum, flange and hole rules, https://americansteelandaluminum.com/resources/fabrication/minimum-flange-length-hole-to-bend-distance/
- [S-SG] Steel sheet and coil selection guide, https://assets.ctfassets.net/1gpzyfuu47ax/z6h5UZdIBhritX6nZiGks/39f0150ed058a6259600b98ece83538b/SelectionGuideSteelSheetCoil.pdf
- [S-SIN] Sinbo, K-factor and DIN 6935, https://www.sinbo-machining.com/wiki/reference/k-factor-bend-allowance/
- [S-SOLM] SOLIDMANIA, SOLIDWORKS bend tables (2019), https://solidmania.com/abc-tabeli-zgiec-arkuszu-blachy-solidworks/
- [S-XOM] Xometry, Sheet metal design guide, https://cdn2.hubspot.net/hubfs/340051/Design_Guides/Xometry_DesignGuide_SheetMetal.pdf
- [S-EMSV] EMSV Fabrication, design guide, https://emsvfab.com/design-guide
- [S-MCN] Metal Construction News, Oil canning controls (2020, quoting NRCA), https://www.metalconstructionnews.com/articles/oil-canning-controls/
- [S-FIN] finishing.com, Galvannealed versus galvanized, https://www.finishing.com/344/20.shtml
