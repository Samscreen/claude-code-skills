# Verification: R37 fatigue tests of welds on AR plate (2026-12-05)

Research for a small US maker of replacement screen media on measured fatigue data for fillet welds on quenched and tempered wear and high-strength steels, cut holes and edges, and weld-to-hole and weld-to-edge rules. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R34 to R36, and "the
fabricator" in the text is the reader. Links to copies on document-sharing sites were removed
before filing; the text names each document. The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| DNV-RP-C203 (2011) requires "Weld termination more than 10 mm from plate edge" for its fillet-welded lap-joint details | verified | [DNV-RP-C203, October 2011](https://rules.dnv.com/docs/pdf/DNVPM/codes/docs/2011-10/RP-C203.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Fatigue tests of fillet welds on Q&T wear and high-strength steels, and weld-to-hole and weld-to-edge distances (2026-12-05)

The question: what measured fatigue data exist for fillet-welded joints and attachments on
quenched-and-tempered (Q&T) wear plate (Hardox, AR400/450/500) and, as a proxy, on Q&T structural
steel (S690QL, S960QL, A514, Strenx, Weldox), and what do codes and tests say about the distance
from a weld toe to a hole or a thermally cut edge? This run fills the gap left by
`2026-12-04-R36-hook-weld-fatigue.md` (cited as R36), which found no tests on AR plate and inferred
a margin of at least 1 in from the weld toe to the nearest hole (R36 §6).

All sources were read on 2026-12-05 (the brief is dated 2026-12-04; this session ran a day later).
Numbers are converted at 6.895 MPa per ksi. "FAT" is the stress range in MPa that a detail survives
for 2 million cycles; design values are characteristic (about 97.7 % survival), test values marked
"mean" are 50 % survival. [S] marks a secondary source, "(inference)" marks reasoning, and
"(one source)" marks a single source.

## Summary

1. **Still no published S-N test of a fillet-welded attachment on AR400/450/500 or Hardox was
   found.** The only welded-Hardox fatigue test found is a machined hourglass specimen cut across a
   6 mm Hardox 450 butt weld, which removes the weld toe and so says nothing about a fillet toe
   [T1]. The proxy data are good, though: US bridge tests on A514 (100 ksi Q&T) beams with
   fillet-welded cover plates, stiffeners and attachments found that "the type of steel did not
   significantly affect the fatigue strength" [T2][T3], and recent Finnish tests on 8 mm S1100 put
   as-welded transverse attachments at mean FAT 134 (R = 0.1) and 92 (R = 0.5) [T4]. As-welded,
   an AR-plate toe should be designed like an A36 toe.
2. **The codes do give distances, and the one that fits a hook strip is DNV's lap joint.**
   DNV-RP-C203 rates a "fillet welded overlap joint" F1 (FAT 63, 5.3 ksi at 10 million cycles) for
   a crack in the main plate and W1 (FAT 45, 3.8 ksi) for a crack in the lapped plate. Both require
   a "weld termination more than 10 mm from plate edge" [C1]. The UK HSE classes, as reproduced
   by ABS, IACS and DNV, drop any attachment toe or weld end "on or within 10 mm of the edges or
   corners" to Class G (FAT 50, 4.2 ksi) [C2][C3][C1].
3. **The only weld-to-hole rule found scales with the hole, not with a fixed inch.** SSAB's Design
   Handbook: "Holes close to a weld are considered to exert an effect if the distance between the
   edge of the hole and the weld is smaller than the diameter of the hole. In such case the effect
   of the hole is taken into consideration by increasing the nominal stress by 50%." It cites an
   internal SSAB report, *Inverkan av ett hål nära svets* (2012) [C4][S]. DNV says the same in
   general terms: evaluate the hole's stress at the weld from its stress-distribution chart [C1].
   R36's 1 in margin therefore meets SSAB's rule only for holes up to 1 in across. For larger
   openings, use at least one hole diameter (inference).
4. **Plasma-cut holes are themselves a weak detail, on every steel grade.** A meta-analysis behind
   the new EN 1993-1-9 gives FAT 50 (m = 3, net section) for punched or thermally cut holes,
   against FAT 90 (m = 5) for drilled ones [T5]. Tests on S355M to S890Q with laser-cut holes
   (R = 0.1) gave test FATs of 60 to 113 MPa and a proposed design class of FAT 56 for all grades
   [T6]. On 5 mm S700MC and S960MC, plasma holes lasted about as long as drilled ones, and cracks
   started at plasma "blobs" [T7]. A perforated AR panel's holes are about as fatigue-sensitive as
   its hook weld (inference).
5. **Toe treatment pays on Q&T plate, but less when the load has a high mean.** HFMI gains one
   FAT class per 200 MPa of yield above 355 MPa (228 tests, R = 0.1) [T8]. On S1100, TIG dressing
   raised the FAT about 1.5 times at R = 0.1, and HFMI about 2 times [T4]. DNV credits grinding or
   TIG dressing with 3.5 times the life above 350 MPa yield, but only 0.01 fy (2.5 for A36) below it
   [C1]. SSAB allows no gain from peening above R = 0.4 without tests [C4][S]. A side-tensioned hook
   carries a static pull, so its R is probably high, which erodes these gains (inference).

---

## 1. Fatigue tests on fillet welds in Q&T wear and high-strength steel

### 1.1 Wear plate (Hardox, AR400-500)

| Test | Steel, thickness | Specimen | Conditions | Result | Source |
|---|---|---|---|---|---|
| Silva et al. 2022, *Materials* 15:7118 | Hardox 450, 6 mm, 3-pass MAG butt weld (V-groove) | Hourglass (U-notch) specimen per ASTM E468, weld at the waist | R = 0.1, 10 Hz | Basquin fit σ = 7792 N^-0.23 (max stress); "fatigue limit" 298 MPa; run-out at 255 MPa max stress, 2.79 million cycles | [T1] |
| Chang et al. 2015, *Trans. KSME A* 39(3) | Hardox and ATOS60 | Overlap and T-joints | not read (Korean abstract only) | Force-life (F-N) curves turned into S-N curves by a notch-factor method | [T9], abstract only |
| Ulewicz, Szataniak, Nový 2014 | Hardox 400 and 450, **unwelded** | Rotating bending | R = -1, 40 Hz | Fatigue limits 490 and 460 MPa; S355J2 290 MPa | R36 [F22] |

What these mean:

- The Hardox 450 specimen was machined to an hourglass with the weld at the waist, so it tests weld
  metal, not a weld toe. Its 298 MPa is a maximum stress at R = 0.1 (range about 268 MPa), not
  a FAT class (inference from the method [T1]). It cannot be compared with any code curve.
- No test of a fillet-welded attachment, stiffener or lap joint on Hardox, Raex, XAR or AR400-500
  was found in Welding in the World, Int. J. Fatigue, J. Constr. Steel Res., *Materials*, *Metals*,
  or the LUT, Aalto and KTH repositories searched. Wrocław papers on welded Hardox 400, 450 and 500
  cover hardness, wear and ballistics, not fatigue [T10].

### 1.2 Q&T structural steel as the proxy

| Test | Steel | Specimen | Conditions | Result | Source |
|---|---|---|---|---|---|
| NCHRP Report 102 (Fisher et al., Lehigh, 1970) | A36, A441, **A514** (36-100 ksi yield) | 374 beams, 204 with fillet-welded cover plates | Constant amplitude; stress range and minimum stress varied | "for purposes of design, this study has shown that the fatigue strength of a given welded detail is independent of the strength of steel". A514 cover-plated beams lived slightly longer at high stress ranges, "too small for consideration in the design" | [T2] |
| NCHRP Report 147 (Fisher et al., 1974) | A441, some A514 | 157 beams and girders with welded stiffeners and attachments | as above | "The type of steel did not significantly affect the fatigue strength." | [T3] |
| Pirinen 2019, LUT MSc thesis | Strenx 1100 Plus, 8 mm | Robot GMAW; non-load-carrying T (NLCT), load-carrying X (LCX), longitudinal gusset (LG) | Constant amplitude, R = 0.1 and 0.5; 33 specimens | **Mean** nominal FAT, m = 3: NLCT as-welded 134 (R 0.1) / 92 (R 0.5); LG 79 / 73; LCX root 53 / 46. NLCT TIG-dressed (m = 4) 181 / 172; HiFIT-treated (m = 5) 292 / 204 | [T4] |
| Tong et al. 2021, *Engineering Mechanics* 38(12) | Q550D | Non-load-carrying transverse fillet attachment, 22 specimens | R = 0.1 (from the load table) | Mean minus 2 sd: 114 MPa at 2 million cycles, slope 4.1; 27-68 % above code curves (EC3 detail 80) | [T11] (one source) |
| Leitner 2017, as summarized by Pirinen | S960 | Butt, T-joints, longitudinal stiffeners | R = 0.1 | Optimizing weld parameters raised T-joints 30 %; HFMI raised longitudinal stiffeners 2.46 times | [T4] [S] |
| Anami and Miki 2001 | up to 900 MPa steel | small specimens and large girders | | Small specimens independent of steel strength; large 900 MPa girders lower than SM570 | R36 [F17] |

What the proxy says:

- **As-welded, steel strength does not help.** The US A514 tests, the largest data set on a Q&T
  steel with fillet-welded attachments, found no design-worthy difference from A36 [T2][T3].
  This matches SSAB and TWI as quoted in R36 §2.5.
- **High-strength results can sit above the code, but the gain is not reliable.** Pirinen's mean
  NLCT value of 134 MPa, divided by the 1.37 that the thesis uses to turn mean into characteristic,
  is about 98 MPa, above the IIW FAT 80 for this detail (arithmetic from [T4]). His longitudinal
  gussets, at a mean of 79 MPa (about 58 MPa characteristic), fell below the IIW FAT 71
  (arithmetic; gusset length not checked). The Chinese Q550D attachments beat EC3 [T11], but this
  is one source.
- **A high mean stress hurts high-strength joints.** Moving S1100 from R = 0.1 to R = 0.5 cut the
  as-welded FAT about 30 % [T4]. The codes' "as-welded joints ignore mean stress" assumption rests on
  the joint already carrying yield-level residual stress, so a test at R = 0.1 can flatter a joint
  (inference from [T4] and R36 §2).
- **The load-carrying root is the weak spot.** Pirinen's load-carrying fillet cruciforms failed at
  the root at a mean of 53 MPa (R 0.1) [T4]. The hook-strip lap is load-carrying, so its throat must
  be checked as well as its toe (R36 §5.4).

### 1.3 Toe treatment on Q&T steel

| Method | Measured or codified gain | Conditions and limits | Source |
|---|---|---|---|
| HFMI | Proposed FAT for transverse welds: 125 (fy ≤ 355), 140 (355-550), 160 (550-750), 180 (750-950), m = 5, against as-welded FAT 80, m = 3. One FAT class (about 12.5 %) per 200 MPa of yield | 228 results, R = 0.1, axial loading, 5-30 mm plate, fy 260-969 MPa. "Special cautions" for high R or variable amplitude | [T8] |
| HFMI and TIG on S1100 | HiFIT about 2 times the as-welded FAT at both R; TIG about 1.5 times at R = 0.1 and 1.9 times at R = 0.5 | 8 mm, R = 0.1 and 0.5 | [T4] |
| Grinding, TIG dressing (DNV) | Life factor 3.5 for fy > 350 MPa; 0.01 fy for fy < 350 MPa (2.5 for A36); best class claimable C1 or C | | [C1] Table 7-1 |
| Hammer peening (DNV) | Life factor 4.0 for fy > 350 MPa; 0.011 fy below | "if the fabricator is without experience ... perform fatigue testing" | [C1] Table 7-1 |
| TIG or grinding (SSAB) | +2 FAT steps, at most FAT 112 | | [C4] [S] |
| Peening (SSAB) | +3 FAT steps, at most FAT 125 when fy > 350; reduced as R rises: up to 3 steps at R ≤ 0.15, 2 at 0.15-0.28, 1 (FAT 90 and lower) at 0.28-0.4, none above 0.4 without tests | | [C4] [S] |

Other independent findings: a re-analysis of published HFMI data found the *improvement factor*
falls as yield rises for cruciforms and longitudinal attachments, because the as-welded baseline
does not rise [T12]. Yildirim's review of more than 1500 HFMI and TIG data points discusses the
influence of material strength, residual stress, toe profile and loading [T13] (abstract only).

## 2. Thermally cut edges and holes

### 2.1 Straight cut edges

| Test | Steel, thickness | Conditions | Result | Source |
|---|---|---|---|---|
| Diekhoff et al. 2020, *Weld. World* 64 (CC BY) | S355M and **S690Q**, 8 mm; oxyfuel, plasma, laser, waterjet | R = 0.1, dog-bone 38 mm wide, run-out 5 million, ≥ 10 per series, 150+ specimens | Mean range at 2 million (P50): plasma S355M 239 MPa, S690Q 232; oxyfuel S355M 264, S690Q 216; laser S690Q 179, 209 at reduced speed; waterjet S690Q 449. "All tested series exceed the FAT100 class and can be classified in FAT125." "No increase was observed using S690Q compared with S355M" for oxyfuel | [T14] |
| Diekhoff et al. 2019, *Weld. World* 63 | 355-960 MPa yield, 8 and 20 mm | R = 0.1 | "No positive impact was observed for increasing tensile strength"; rougher, harder edges somewhat lower | [T15] |
| Lipiäinen et al. 2021, *Int. J. Fatigue* (CC BY) | S420, S700, **S960**, 6 mm; plus earlier S690 12 mm and S1100 8 mm | R = 0.1 (some 0.4), 50 mm and 20 mm wide specimens | Proposed design FATs: all thermal methods as-cut FAT 150 (m = 3, fy 350-1100); laser, plasma or waterjet with chamfered corners FAT 200 (m = 5, fy 350-700), and FAT 225 (m = 5) when Rz5 < 60 µm and fy 890-1100; shot peened FAT 225 (m = 5) | [T16] |
| KTH thesis, cut edges | S700 and **S960** | R = 0.1, run-out 5 million | S960 plasma: mean 291 MPa, characteristic 264 MPa (natural slope 5.57) | [T17] (one source) |
| SSAB Design Handbook, Table 5.17 | design table | | Machine thermally cut, corners removed, no cracks: FAT 125 (m = 3); without cracks or sharp notches: 100; uninspected, notches ≤ 0.5 mm: 80. Plasma-cut hot-rolled strip by quality: FAT 150-170 (m = 5) | [C4] [S] |

What it means:

- A clean machine-plasma edge is a far better detail than any fillet weld toe. FAT 125-150 sits
  well above the weld's 50-80 (from the tables above). An edge spoils a weld only by sitting close
  enough to raise the toe's stress or to collect undercut and spatter (see §3).
- Higher yield does not buy a better cut edge either; S690Q equaled or trailed S355M [T14][T15].

### 2.2 Holes

| Source | Steels | Holes | Conditions | Result |
|---|---|---|---|---|
| Maljaars and Euler 2021, *Int. J. Fatigue* 151:106355 (meta-analysis; author's institution copy) | many | drilled, punched, thermally cut | data corrected to R = 0.5 | Proposed and "implemented in the new revision of European standard EN 1993-1-9": drilled or reamed FAT 90 (m = 5, net section); **punched or thermally cut FAT 50 (m = 3, net section)**. Oxyfuel, plasma and laser "appear to give a similar fatigue performance" [T5] |
| Cicero et al. 2016, *Int. J. Fatigue* 87:50-58; 2017, *J. Constr. Steel Res.* 128:74-83 | S355M, S460M, **S690Q, S890Q**; 15 and 25 mm | oxyfuel, plasma, laser | 150 specimens, R = 0.1 | EC3 and BS 7608 classes for thermally cut holes; "For laser-cut holes within the plates thinner than 25 mm, Class F has been proposed". BS 7608 covers only drilled or reamed holes, Class D, with the hole centre at least 1.5 hole diameters from the plate edge [T6] |
| Cicero et al. 2017 (conference, UC repository) | same four steels | laser | 40 specimens, R = 0.1, run-out 10 million | Test FAT: S355M 60, S460M 92, S690Q 96, S890Q 113; proposed design FAT 56 for all grades, against EC3 FAT 90 for drilled [T6] |
| Jiménez-Peña et al. 2020, *Metals* 10:318 (CC BY) | S700MC, **S960MC**, 5 mm | 18 mm holes, centre 1.5 d from edge: punched, drilled, waterjet, plasma, laser | R = 0.1, 25 Hz, 300 MPa range, 3 per condition | Punched worst; plasma ≈ drilled; waterjet better; laser best (run-outs). Plasma cracks started "predominantly at plasma-blob locations". "The higher yield strength ... did not lead to a higher fatigue life" [T7] |
| AISC 360-16, Table A-3.1 Case 1.5 | | drilled or reamed open holes | | Category D, threshold 7 ksi [C5] |

## 3. What the codes actually say about distance

| Code (edition read) | Rule, as written | Applies to |
|---|---|---|
| **DNV-RP-C203, Oct. 2011** (DNV's own file) | Table A-8, detail 3: "Fillet welded overlap joint. Crack in main plate", category F1, "Weld termination more than 10 mm from plate edge." Detail 4: "Crack in overlapping plate", W1, same requirement, with weld shear checked by detail 7. Table A-7: longitudinal and transverse attachments, "Edge distance ≥ 10 mm ... For edge distance < 10 mm the detail category shall be downgraded with one S-N curve"; shear connectors E at ≥ 10 mm, G below. §3.1.4: "Where there is one stress raiser close to another detail ... the interaction ... should be considered. An example of this is a welded connection in a vicinity of a hole. Then the increase in stress at the considered detail due to the hole can be evaluated from Figure 3-3" (stress against x/r from 1 to 4). §2.3: near a hole, σlocal = SCF × σnominal | Lap joints (the hook strip), attachments, welds near holes [C1] |
| **ABS Fatigue Guide for Offshore Structures, June 2020**, App. 1 (adapted from UK HSE) | 4.1: attachments F (length ≤ 150 mm) or F2 (> 150 mm), "with edge distance ≥ 10 mm". 4.2: "Parent metal ... at the toes or the ends of butt or fillet welded attachments on or within 10 mm of the edges or corners of a stressed member, and regardless of the shape of the attachment": **G**. 5.2: load-carrying fillet welds transverse to stress: F2 at edge distance ≥ 10 mm, G below. 5.3: "ends of load-carrying fillet welds ... parallel to the direction of applied stress, with the weld end on plate edge": G. The reason: "to limit the possibility of local stress concentrations occurring at unwelded edges as a result, for example, of undercut, weld spatter, or accidental overweave in manual fillet welding". Edge distance "refers to distance from a free (i.e., unwelded) edge" | Attachments and lap welds near any free edge [C2] |
| **IACS Rec. 56 (1999)** | Same DEn classes: F/F2 at d ≥ 10 mm, G within 10 mm; load-carrying transverse fillets F2/G; intermittent fillets E, F "adjacent to cut-outs"; IIW gussets welded on a plate edge FAT 50/45/40 by length | Ship details [C3] (already in R36 §2.4) |
| **SSAB Design Handbook, ed. 1** [S] | Hole within one hole diameter of a weld: +50 % nominal stress (internal SSAB report N1.95LB.12.0305, 2012). Lap joint detail 84 (FAT 50/50): "Weld ends more than 10 mm from main plate edge." Open holes: "If 1.5d < c < 3d, FAT is reduced by one step" (c = distance to the edge, from the figure). Two interacting welds: lowest FAT down one step; more than two: two steps | Q&T plate design [C4] |
| **SSAB, Welding of Hardox (103-EN V4 2026)** | For hydrogen cracking, not fatigue: "Place weld starts and stops preferably at least 50-100 mm (2"-4") from a corner"; "When welding to the edge of plates, a runoff weld tab would be beneficial" | Hardox welding [C6] |
| **AISC 360-16**, App. 3 | No weld-to-hole or weld-to-edge distance. Thermally cut edges under tensile stress range: roughness ≤ 1000 µin. (25 µm). Re-entrant corners: C if R ≥ 1 in. and ground bright, E′ if R ≥ 3/8 in. not ground. Short attachments by length: C, D, E or E′ | [C5] |
| **AWS D1.1:2000**, Table 2.4 and 5.15.4.3 | No edge or hole distance in the fatigue table. Thermal-cut roughness ≤ 1000 µin. up to 4 in. thick; freehand thermal cutting on cyclically loaded structures "only where approved by the Engineer" | [C7] |
| AWS D1.1:2025 Clause 4 Part C; D14.0:2024 Tables 7.9-7.10 | Not read; no preview found. That they carry no distance rule is an inference from D1.1:2000 and AISC | needs the standard |
| EN 1993-1-9, IIW 2016, BS 7608:2014 | Not read (paywalled); BS 7608 Class D holes quoted via [T6] | needs the standard |

**How big the hole's effect is.** Kirsch's solution for a round hole in a wide plate in tension
gives the stress beside the hole, across the load, as σ/σ0 = 1 + a²/(2r²) + 3a⁴/(2r⁴), with a the
hole radius and r the distance from its centre (arithmetic; DNV's Figure 3-3 plots this kind of
curve [C1]):

| Gap from hole edge to weld toe | Stress multiplier at the toe |
|---|---|
| 1/8 d | 1.93 |
| 1/4 d | 1.52 |
| 1/2 d | 1.22 |
| 3/4 d | 1.12 |
| 1 d | 1.07 |
| 1.5 d | 1.04 |

SSAB's +50 % inside one diameter is therefore conservative from a gap of about d/4 outward, and the
hole's field adds 7 % or less at one diameter (arithmetic). A toe lying along the load line from the
hole, rather than beside it, sits in the hole's low-stress shadow (inference). A perforated plate
is a field of holes, not one hole, so the first row's effect is a lower bound (inference).

**Test data on a weld toe at a set distance from a hole: not found.** The nearest tests are
aerospace hole-near-fillet-radius work, where a hole touching the radius gave almost no interaction
(Ktf ≤ 1.01) and one drilled through the radius gave 1.15 [T18], and Japanese tests of toes cracking
from a plate edge (above FAT 71 nominal for a load-carrying attachment [T19]; hot-spot FAT 90 over
264 results [T20]).

## 4. Comparable numbers in one table

| Detail | FAT at 2 million (MPa / ksi) | Range at 10 million (MPa / ksi) | Source |
|---|---|---|---|
| DNV F1: lap joint, crack in main plate, weld end > 10 mm from edge | 63 / 9.1 | 36.8 / 5.3 | [C1] |
| DNV F3 | 56 / 8.1 | 32.8 / 4.8 | [C1] |
| DNV or HSE G: within 10 mm of an edge, or weld end on the edge | 50 / 7.3 | 29.2 / 4.2 | [C1][C2] |
| DNV W1: lap joint, crack in the lapped plate (strip) | 45 / 6.5 | 26.3 / 3.8 | [C1] |
| Thermally cut hole, net section (new EN 1993-1-9, m = 3) | 50 / 7.3 | | [T5] |
| Drilled hole, net section (m = 5) | 90 / 13.1 | | [T5] |
| Machine thermally cut edge, no cracks | 100-150 | | [C4][T16] |
| S1100 transverse attachment, as-welded, **mean**, R = 0.1 / 0.5 | 134 / 92 | | [T4] |
| S1100 transverse attachment, TIG-dressed, **mean**, R = 0.1 / 0.5 | 181 / 172 (m = 4) | | [T4] |

DNV ranges at 10 million are DNV's own; FAT values are computed from DNV's log a1 with m = 3
(arithmetic).

## What this means for the fabricator

For a 3/16 in A36 hook strip lapped onto AR or Hardox perforated plate, on a side-tensioned deck:

1. **Design the AR-side toe as if the plate were A36.** Nothing measured shows a gain from
   hardness at an as-welded fillet toe [T2][T3][T4]. The hook-strip joint is a load-carrying
   lap, so DNV's F1 (main plate) and W1 (strip) are the closest classes. Keep the stress range
   at the weld under about 5 ksi on the plate and 3.8 ksi on the strip for unlimited life [C1].
2. **Stop the strip welds 3/8 in (10 mm) or more short of the panel's end edges,** and keep the
   plate-side toe 3/8 in or more from any free plate edge where the hook design allows. DNV's lap
   detail requires the termination more than 10 mm from the plate edge, and ABS rates a weld end
   on a plate edge as Class G [C1][C2]. Start and stop on the strip, not on the plate corner
   (inference). The cost is an unwelded strip end where rust can start, so seal or paint it
   (inference; R36 §3 on crevices).
3. **Set the toe-to-hole margin at the larger of 1 in and one hole diameter (or slot width).**
   SSAB counts a hole within one diameter of a weld and adds 50 % to the stress [C4]. At one
   diameter, the hole adds about 7 % (arithmetic). R36's 1 in meets this only for openings of 1 in or
   less. For a 2 in opening, leave 2 in of blank plate (inference). Where the pattern cannot give
   that, raise the design stress by 50 % or drop the toe one class (inference from [C4][C1]).
4. **Expect the plasma-cut holes to be as weak as the weld.** Thermally cut holes are FAT 50
   (net section) in the new EN 1993-1-9 basis, close to the hook weld's 45-63 [T5][C1]. The
   steel grade does not help them either [T6][T7]. Keep plasma dross and "blobs" off the hook
   rows: grind or deburr the first row of holes beside the hook strip if cracks appear there
   (inference from [T7]).
5. **Weld over clean, plasma-cut edges.** Keep the AR edge roughness within AISC's 1000 µin. and
   grind away oxide where weld metal lands (R36 §6). Never run a fillet onto a cut edge or around a
   hole (inference from [C2]'s note on undercut at unwelded edges).
6. **TIG-dress the AR-side toe only where a crack has shown up, and do not count on the full
   gain.** DNV allows 3.5 times the life on the AR side and only 2.5 times on A36. SSAB caps
   TIG-dressed welds at FAT 112, and its peening credit falls to nothing above R = 0.4 [C1][C4].
   A tensioned hook carries a steady pull with vibration on top, which raises R (inference). HFMI
   stays ruled out for the 3/16 in strip (R36 §4).
7. **If a test is wanted,** the gap is a cheap one to fill: a handful of 3/16 in A36 strips
   lap-welded to 1/2 in AR400 and to A36, cycled in tension at R = 0.1 and at a high R such as
   0.5, with one series carrying a plasma-cut hole 1/2 d and 1 d from the toe. That would answer
   both open questions in this report (inference).

## Not found or unverified

- **Any nominal-stress S-N test of a fillet-welded attachment or lap joint on Hardox, Raex, XAR
  or AR400-500.** Not found in the journals and repositories listed in §1.1. The Korean
  Hardox/ATOS60 overlap and T-joint study [T9] may contain such data; only its abstract was seen.
- **Any test of a weld toe at a measured distance from a hole.** Not found. SSAB's rule rests on
  an internal 2012 report that is not public [C4].
- **DNV-RP-C203 editions after October 2011** (the current edition needs a free DNV login); the
  2011 wording was read. Whether later editions changed the 10 mm lap-joint rule is unverified.
- **EN 1993-1-9 (2005 and the new edition), IIW 2016 Recommendations, BS 7608:2014, AWS
  D1.1:2025 and D14.0:2024 fatigue tables.** Not read; publisher previews do not include the
  detail tables. The FAT 50/90 hole classes come from the paper that states they went into the new
  EN 1993-1-9 [T5], not from the standard.
- **Lipiäinen et al. 2021 DOI.** Not recorded; the paper was read from the University of Oulu
  repository copy marked CC BY.
- **SSAB Design Handbook:** read from a third-party-hosted copy (SSAB supplies it on request), so
  marked [S]. Its marking says "No distribution".
- **The hook's stress ratio** on a tensioned deck has not been measured (R36 §1.4).

## Sources

All read 2026-12-05.

**Tests**

- [T1] A. P. Silva et al., "Hardox 450 Weld in Microstructural and Mechanical Approaches after
  Welding at Micro-Jet Cooling", *Materials* 15 (2022) 7118, CC BY.
  https://doi.org/10.3390/ma15207118 ; PMC copy https://pmc.ncbi.nlm.nih.gov/articles/PMC9607236/
- [T2] J. W. Fisher, K. H. Frank, M. A. Hirt, B. M. McNamee, *Effect of Weldments on the Fatigue
  Strength of Steel Beams*, NCHRP Report 102, Highway Research Board, 1970.
  https://onlinepubs.trb.org/Onlinepubs/nchrp/nchrp_rpt_102.pdf
- [T3] J. W. Fisher et al., *Fatigue Strength of Steel Beams with Welded Stiffeners and
  Attachments*, NCHRP Report 147, 1974. https://onlinepubs.trb.org/Onlinepubs/nchrp/nchrp_rpt_147.pdf ;
  digest https://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rrd_44.pdf
- [T4] H. Pirinen, *Fatigue strength of welded joints made of S1100 structural steel*, MSc
  thesis, LUT University, 2019. https://lutpub.lut.fi/handle/10024/159220
- [T5] J. Maljaars, M. Euler, "Fatigue S-N curves of bolts and bolted connections for application
  in civil engineering structures", *Int. J. Fatigue* 151 (2021) 106355, CC BY, TNO copy.
  https://doi.org/10.1016/j.ijfatigue.2021.106355 ;
  https://publications.tno.nl/publication/34638475/EJQche/maljaars-2021-fatigue.pdf
- [T6] S. Cicero et al., "Definition and validation of Eurocode 3 FAT classes for structural
  steels containing oxy-fuel, plasma and laser cut holes", *Int. J. Fatigue* 87 (2016) 50-58,
  https://doi.org/10.1016/j.ijfatigue.2016.01.012 (abstract via
  https://research.polsl.pl/en/publications/definition-and-validation-of-eurocode-3-fat-classes-for-structura/);
  "Fatigue behaviour and BS7608 fatigue classes of steels with thermally cut holes", *J. Constr.
  Steel Res.* 128 (2017) 74-83, https://doi.org/10.1016/j.jcsr.2016.08.012 (publisher's abstract
  page https://www.sciencedirect.com/science/article/abs/pii/S0143974X1630253X); "Propuesta de
  curva S-N de diseño para chapas de acero estructural con agujeros cortados por láser", 2017,
  University of Cantabria repository https://hdl.handle.net/10902/12902
- [T7] C. Jiménez-Peña et al., "Failure Mechanisms of Mechanically and Thermally Produced Holes in
  High-Strength Low-Alloy Steel Plates Subjected to Fatigue Loading", *Metals* 10 (2020) 318,
  CC BY. https://doi.org/10.3390/met10030318
- [T8] H. C. Yildirim, G. B. Marquis, "Fatigue strength improvement factors for high strength
  steel welded joints treated by high frequency mechanical impact", *Int. J. Fatigue* 44 (2012).
  https://www.sciencedirect.com/science/article/abs/pii/S0142112312001648 ; authors' submitted
  version copy of an HFMI presentation on a document-sharing site, read but not linked
- [T9] H. S. Chang, S. W. Yoo, J. Park, "Study on Fatigue Characteristics of High-Strength Steel
  Welds", *Trans. KSME A* 39(3) (2015) 319. https://doi.org/10.3795/ksme-a.2015.39.3.319
  (abstract only)
- [T10] S. Frydman, Ł. Konat, G. Pękalski, "Structure and hardness changes in welded joints of
  Hardox steels", *Arch. Civ. Mech. Eng.* (2008).
  https://link.springer.com/article/10.1016/S1644-9665(12)60118-6 (abstract)
- [T11] L. Tong et al., "Experimental study on fatigue strength of welded joints of high strength
  steel Q550D", *Engineering Mechanics* 38(12) (2021).
  https://doi.org/10.6052/j.issn.1000-4750.2021.05.0364
- [T12] B. J. Mecséri, B. Kövesdi, "On the Fatigue Strength Improvement Factor for High Frequency
  Mechanical Impact Treatment Method", *Periodica Polytechnica Civ. Eng.* (2020).
  https://pp.bme.hu/ci/article/download/15074/8744
- [T13] H. C. Yildirim, "Recent results on fatigue strength improvement of high-strength steel
  welded joints", *Int. J. Fatigue* 101 (2017) 408-420.
  https://doi.org/10.1016/j.ijfatigue.2016.10.026 (abstract)
- [T14] P. Diekhoff, J. Hensel, T. Nitschke-Pagel, K. Dilger, "Investigation on fatigue strength
  of cut edges produced by various cutting methods for high-strength steels", *Welding in the
  World* 64 (2020), CC BY. https://doi.org/10.1007/s40194-020-00853-y
- [T15] P. Diekhoff et al., "Fatigue strength of thermal cut edges—influence of ISO 9013 quality
  groups", *Welding in the World* 63 (2019). https://doi.org/10.1007/s40194-018-00697-7 (abstract)
- [T16] K. Lipiäinen, A. Kaijalainen, A. Ahola, T. Björk, "Fatigue strength assessment of cut
  edges considering material strength and cutting quality", *Int. J. Fatigue* (2021), CC BY,
  University of Oulu repository.
  https://oulurepo.oulu.fi/server/api/core/bitstreams/f65e9375-1555-446e-b322-e8d40a8f4cea/content
- [T17] *Fatigue assessment of cut edges in high strength steel - Influence of surface quality*,
  MSc thesis, KTH. https://kth.diva-portal.org/smash/get/diva2:936239/FULLTEXT01.pdf
- [T18] R. H. Falen, *Effect of stress concentrations on fatigue of composite and metallic
  structures*, MSc thesis, Missouri S&T.
  https://scholarsmine.mst.edu/cgi/viewcontent.cgi?article=8254&context=masters_theses
- [T19] T. Hanji, K. Tateishi, N. Rabsel, M. Shimizu, "Structural hot-spot stress approach for toe
  cracking from plate edge of load-carrying welded attachment", *Welding in the World* 68 (2024)
  1201-1209. https://doi.org/10.1007/s40194-024-01724-6 (abstract)
- [T20] T. Hanji et al., "Hot-spot stress fatigue strength curves for weld toe on plate edges",
  *Welding in the World* 70 (2025), CC BY. https://doi.org/10.1007/s40194-025-02244-7

**Codes and manufacturers**

- [C1] DNV, *DNV-RP-C203 Fatigue Design of Offshore Steel Structures*, October 2011: §2.3, §3.1.4
  and Figure 3-3, Table 2-1, Table 7-1, Tables A-3, A-7, A-8.
  https://rules.dnv.com/docs/pdf/DNVPM/codes/docs/2011-10/RP-C203.pdf ; current edition page
  https://www.dnv.com/energy/standards-guidelines/dnv-rp-c203-fatigue-design-of-offshore-steel-structures/
- [C2] ABS, *Guide for Fatigue Assessment of Offshore Structures*, June 2020, Section 3 Table 1
  and Appendix 1. https://ww2.eagle.org/content/dam/eagle/rules-and-guides/current/offshore/115_fatigueassessmentofoffshorestructures/offshore-fatigue-guide-jun20.pdf
- [C3] IACS, *Recommendation 56, Fatigue Assessment of Ship Structures* (1999).
  https://iacs.s3.af-south-1.amazonaws.com/wp-content/uploads/2022/05/20100843/rec_56_pdf231.pdf
- [C4] [S] SSAB, *Design Handbook*, ed. 1 (2017), chapter 5 ("Special cases", "Improvement
  techniques", Table 5.17, lap joint details 83-84, reference [5.53]), third-party-hosted copy.
  https://www.lasgroepzuidlimburg.nl/lezingen_2023/ssab_design_handbook.pdf ; SSAB's handbook page
  https://www.ssab.com/en-gb/support/support-and-tools/steel-handbooks
- [C5] AISC, *ANSI/AISC 360-16*, Appendix 3 §3.5 and Table A-3.1 Sections 1 and 7.
  https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf
- [C6] SSAB, *Welding of Hardox wear plate*, 103-EN V4 2026.
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf ;
  SSAB *Welding Handbook* ed. 2, §4 (starts and stops 50-100 mm from corners).
  https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf
- [C7] AWS, *D1.1:2000 Structural Welding Code—Steel*, Table 2.4 and 5.15.4.3, incorporated by
  reference. https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf
- SSAB, "20 questions about fatigue" (no weld-to-hole distance stated).
  https://www.ssab.com/en/support/how-to-design/general-design/fatigue/20-questions

**Earlier runs**

- R36: `/home/user/claude-code-skills/research/runs/2026-12-04-R36-hook-weld-fatigue.md`
  (§1.4 stresses, §2 code classes, §4 toe treatment, §5.4 weld size, §6 plasma holes).
