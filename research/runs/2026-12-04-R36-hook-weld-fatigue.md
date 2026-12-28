# Verification: R36 hook-weld fatigue (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US maker of replacement screen media on fillet-welding a 3/16 in A36 hook strip to A36 or AR perforated plate on a vibrating screen: fatigue, stitch against continuous welds, weld size, preheat and heat input. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33, R34 and R35, and "the
fabricator" in the text is the reader. The company's own answers are kept privately. The receiving
session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| AWS D1.1:2000 prohibits intermittent fillet welds (clause 2.27.4, except stiffeners under 2.30.1) and fillets under 3/16 in (2.27.7) on cyclically loaded nontubular connections (Part C) | verified | [AWS D1.1:2000, incorporated by reference in federal regulation](https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf) |
| AISC 360-16 Appendix 3 fatigue thresholds: Category B 16 ksi, C 10 ksi, E 4.5 ksi, E' 2.6 ksi; base metal at the ends of intermittent fillets is Category E | not re-read here; the values are AISC's long-standing table | [AISC 360-16](https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Hook-strip welds on perforated plate: fatigue, preheat and heat input (2026-12-04)

The question: how should a 3/16 in A36 hook strip be fillet-welded to perforated plate of A36,
AR235, AR400, AR450, AR500 or Hardox, 3/8 to 1-1/4 in thick, so the joint survives a vibrating
screen deck, and what preheat and heat input does that thin-to-thick joint need?

Every source was read on 2026-12-04. Bracketed tags point to the Sources list. [S] marks a
secondary source, "(inference)" marks reasoning that no source states, and "(one source)" marks a
figure only one source gives. Earlier research is cited by file and section, never repeated:
R35-codes, R35-practice, R35-comparison, R34-FE, R33-SM and R33-FW, which are the six files the
brief lists under /home/user/claude-code-skills/research/runs/.

## Summary

1. **A hook strip on a screen passes the knee of every fatigue curve in a few weeks.** Screens run
   at 675-1050 rpm with 3.2-6.5 g [V1]-[V9], one stress cycle per turn, so 2 million cycles take
   32-49 running hours. The 10 million cycles where the IIW curves change slope take 160-250 hours,
   and a year of one shift is about 1e8 cycles (arithmetic from the rpm). So design for the
   threshold, the stress range a detail can take indefinitely, not for a finite life. AISC 360
   thresholds are 16 ksi for Category B, 10 ksi for C, 4.5 ksi for E and 2.6 ksi for E′ [F1].
   Every one of those categories is down at its threshold by 3-22 million cycles (arithmetic from
   [F1] Eq. A-3-1).
2. **The welds should be continuous. Stitch welds are the weakest choice the codes list.** AISC
   rates base metal at the ends of intermittent fillet segments as Category E (threshold 4.5 ksi),
   and continuous longitudinal fillets as Category B (16 ksi) [F1]. That is about 3.5 times the
   stress range at the threshold. AWS D1.1 prohibits intermittent fillet welds on cyclically
   loaded joints except on girder stiffeners [F3 2.27.4]. Its commentary says continuous welds
   cost "about the same" with semiautomatic equipment [F3 C2.30]. A structural code also bars
   intermittent fillets "in corrosive conditions or to resist fatigue loads" [F18].
3. **A harder plate gives the weld no extra fatigue strength.** The fatigue life of a welded
   joint is spent growing a crack from the weld toe. The growth rate does not depend on the
   steel's strength, so the design curves do not depend on the grade [F7][F8][F9][F10]. A Hardox
   500 hook-strip weld therefore has the fatigue strength of an A36 one. Toe treatment is what
   lets a high-strength steel gain: TIG dressing and burr grinding typically add 30 % to the FAT
   class [F10], and HFMI adds one more FAT step for every 200 MPa of yield above 355 MPa [F15].
4. **A 3/16 in fillet on a thick AR plate cools too fast unless the plate is preheated, and
   SSAB's preheat tables do not cover it.** A single small fillet puts roughly 0.4-0.8 kJ/mm into
   the plate (Lincoln's 3/16 in fillet procedure [R35-practice §4.1], times SSAB's k = 0.8 [W1]).
   SSAB's Hardox preheat tables hold only at 1.7 kJ/mm or more. They add 25 °C at 1.0-1.69 kJ/mm
   and send anything below 1.0 kJ/mm to its WeldCalc program [W1]. By SSAB's EN 1011-2 formula, a
   0.5 kJ/mm fillet on thick plate at 68 °F cools from 800 °C to 500 °C (t8/5) in about 1.8 s,
   below the 3 s SSAB warns hurts toughness [W1][F10] (arithmetic). Preheat the AR plate to the
   mill's value for the plate thickness: the thicker plate governs [W1][R34-FE §4.2]. Then
   confirm the value for the actual heat input in WeldCalc.
5. **The strip sets the weld-size limits and the plate sets the preheat.** D1.1 caps a fillet
   along the edge of material thinner than 1/4 in at the material's thickness, here 3/16 in
   [F3 2.4.5][F1 J2.2b]. D1.1 also sets 3/16 in as the minimum fillet for cyclically loaded
   structures [F3 Table 5.8][F20]. So the strip-edge fillet is exactly 3/16 in. D1.1 lets the
   thinner part (3/16 in, minimum 1/8 in) set the minimum size only for low-hydrogen processes. A
   non-low-hydrogen process would need a 5/16 in fillet, sized for the 1-1/4 in plate, which the
   strip cannot take [F3 Table 5.8]. Low hydrogen is therefore required by the geometry as well as
   by the AR steel.
6. **The hook weld's nominal stress range is small while the panel stays clamped. Failures come
   from local effects.** The panel's own inertia at ±5 g puts at most about ±0.1 ksi on the strip
   and weld throat (inference, §1.4). Bolt clamping may put a few ksi of mean stress on the strip
   (inference). Mean stress does not drive fatigue in an as-welded joint [F8]. Losing the clamp
   does: screen makers say loose, worn or short clamp rails lever on the hooks and break them
   [V13][V14][V15]. Hydrogen toe cracks, cold lap, unfilled craters, stitch ends and toes near
   plasma-cut holes are the other ways to reach the 2.6-4.5 ksi thresholds (inference from
   [F1][F6][F10]).
7. **Keep the weld toe away from plasma-cut holes.** The UK HSE classes put a weld toe within
   10 mm of a free edge one class lower: G instead of F, about 27 % less stress range at the knee
   [F6]. AISC rates even drilled open holes as Category D (7 ksi threshold) [F1]. Plasma cutting
   leaves a re-quenched rim 1-2 mm deep with a soft zone behind it, where cracks start
   [R34-FE §3.1]. No code gives a weld-to-hole distance. Leave at least 1 in of blank plate
   between the weld toe and the nearest hole edge (inference).
8. **Make the 48 h inspection routine for Q&T AR and Hardox joints.** SSAB says hydrogen cracks
   form after welding, below about 200 °C, and are "normally" looked for 16-48 h after welding
   [F10]. D1.1 bases acceptance on A514-class steel on inspection at least 48 h after welding
   [R35-practice §6.3].
9. **Toe treatment on these joints has limits.** On the AR-plate side, burr grinding or TIG
   dressing is practical with a DC TIG machine. SSAB says its steels "can be
   TIG-dressed without preheating" [F10]. On the strip side, grinding is barely possible: the
   minimum depth of 0.5 mm exceeds 7 % of 4.8 mm [F14][F10]. HFMI does not fit this joint. Its
   rules cover plate from 5 mm, call load-carrying lap joints "not considered suitable", and allow
   no credit above a stress ratio of 0.52 [F15]. D1.1 bans peening of the surface layer except as
   an engineer-approved repair method [F3 5.27, 8.4].

## 1. What the deck does to a hook strip

### 1.1 Speeds, strokes and accelerations (makers' own documents)

| Machine | Speed, rpm | Stroke | g | Source |
|---|---|---|---|---|
| Sandvik SL horizontal (linear) | 730-940 | 5-16 mm | not stated | [V1] |
| Sandvik SC inclined circular | 600-1100 | 5-13 (17) mm | up to 3.5 (4.5 with low bed) | [V2] [S] |
| Sandvik SK inclined | 780-900 | 7-12 mm | up to 3.5 | [V2] [S] |
| Sandvik LF / MSO | 730-940 | 4-16 mm | up to 5.0 | [V2] [S] |
| Astec MS horizontal | 675-875 | max 9/16-3/4 in | not stated | [V3] |
| Astec Valu-King incline (crowned frame, hooks both up) | 780-1050 | 1/4-7/16 in | not stated | [V4] |
| Metso TSE horizontal | 675-875 | 5/8-3/4 in, elliptical | 4.8-6.5 | [V5] |
| Terex ES horizontal | 675-875 (1000 with HSV) | max 3/4 in | not stated | [V6] |
| Metso *Crushing and Screening Handbook* (general) | 700-1000 | 1.5-5 mm amplitude | not stated | [V7] [S] |
| Tema Isenmann stroke gauge guide | not stated | not stated | horizontal 4.2-6; inclined 3.2-4.0 | [V9] |
| Triple/S Dynamics, *Screening Theory and Practice* | not stated | not stated | ±3.5-6 "or more"; normal ±4-6 | [V8] |
| Inclined stroke and speed chart (VSMA style) | 700 (1/2 in) to 3500 | 0.03-1/2 in | not stated | [V19] |

Peak acceleration in g is N² × S / 70,418, with N in rpm and S the total stroke in inches. That
is the circular-motion formula with g = 386.1 in/s². For example, 800 rpm with a 7/16 in stroke
gives 3.98 g [V10] [S]. The brief's 700-1200 rpm and 3-7 g bracket every maker's figure found.

### 1.2 How many cycles a panel sees

One revolution is one stress cycle at the drive frequency (inference: the exciter is a rotating
unbalance [V8]). Material impacts add irregular cycles on top.

| rpm | Cycles per hour | Hours to 2e6 | Hours to 1e7 (IIW knee) | Hours to 1e8 |
|---|---|---|---|---|
| 675 | 40,500 | 49 | 247 | 2,469 |
| 730 | 43,800 | 46 | 228 | 2,283 |
| 900 | 54,000 | 37 | 185 | 1,852 |
| 1050 | 63,000 | 32 | 159 | 1,587 |

Arithmetic. A panel that lasts a season on one shift sees 1e7 to 1e8 cycles. The weld lives as
long as the panel, so it must sit below its fatigue threshold, not merely last a target number
of cycles (inference).

### 1.3 What the hooks carry

- **The clamp.** Side tension pulls the hook out and down. A camber, or crown, gives the section
  "the down-and-out tensioning required to keep it in place" [V14]. Deister uses a swivel washer
  and hex nut "for heavy wire cloth or perforated plate with hook strips" [V11]. Plate sections
  "add rigidity to the vibrating frame" [V11]. Crowned plate is supplied by default with 1/2 in
  of crown for 3-4 ft wide screens, 3/4 in for 5 ft, and 1 in for 6 ft and wider [V18][R33-SM §1.5].
- **Bolt spacing and torque.** Major: bolts "should never be more than 12" or 305 mm apart"
  [V13]. One screening-plant maker gives 150-160 lb-ft for wire of 3/8 in and under and 180 lb-ft
  for 1/2 in and over, retorqued after the first 4 hours [V12]. Deister's general torque table
  gives 220 lb-ft for a 3/4 in Grade 5 bolt and 375 lb-ft for Grade 8 [V11].
- **The failure mode screen makers describe** is loss of clamp. A "worn clamp rail cannot pull
  hook of screening media adequately. This creates a lever effect", and "Screening media hook
  risks breakage" [V13]. Shiny hooks mean the section is "loose and moving back and forth" [V14].
  Under-tensioned meshes "will rattle ... and if allowed to continue, will fail prematurely"
  [V15] [S].
- **Hooks on perforated plate** are either formed from the plate edge or made as welded hook
  flanges [V16]. Steel angle welded on the screen edge is listed "for thicker screens. Common
  for heavy wire screens and perforated plate" [V17]. No standard covers hook profiles
  [R33-SM §4].

### 1.4 Order of magnitude of the stresses (inference, to be checked on a real panel)

Assumptions: 1 in plate with 40 % open area, so 24.5 lb/ft²; a 4 ft wide section; all of the
inertia of each half-width carried by the hook on that side, which is an upper bound because the
crown bars carry most of it; ±5 g; a 3/16 in strip; a 3/16 in fillet on each side of the lap,
each with a 0.133 in throat.

| Load | Per inch of hook | Strip stress | Weld throat shear | Comment |
|---|---|---|---|---|
| Panel inertia, ±5 g | ±20 lb (range 41) | range about 0.2 ksi | range about 0.15 ksi | far below every threshold in §2 |
| Bolt clamp, assuming a 3/4 in bolt at 150 lb-ft, nut factor 0.2 (12,000 lb), every 12 in | about 1,000 lb | about 5 ksi, mean | about 4 ksi, mean | as a mean stress it barely matters; welded joints already carry yield-level residual stress [F8] |
| Clamp lost and re-made every cycle (rattling) | up to about 1,000 lb | range up to about 5 ksi | range up to about 4 ksi | at or above the Category E and E′ thresholds (4.5 and 2.6 ksi) |

The bolt diameter and nut factor are assumptions; no screen maker read gave the bolt size or the
force. The point is the ratio: a clamped hook sees little stress range, and a loose hook can see
more than its threshold.

## 2. Fatigue of the hook-strip weld

### 2.1 Which details apply

A hook strip lapped onto the plate edge, pulled across the deck, has load-carrying fillets
transverse to the pull. The weld line runs along the flow, so a crack can start at three places
(inference from the joint geometry and [F1] 5.7):

- the toe on the AR plate, which cracks the panel;
- the toe on the strip, which cracks the hook off;
- the root, through the throat.

Stresses along the weld (plate bending between supports, parallel to the hook line) make it a
longitudinal fillet. Any start, stop or stitch end is then a weld termination.

### 2.2 AISC 360-16 Appendix 3 (AISC's own free PDF) [F1]

The allowable range is FSR = 1000 (Cf / n)^0.333 ≥ FTH in ksi. The appendix applies when cycles
exceed 20,000. Its resistances assume "suitable corrosion protection or ... mildly corrosive
atmospheres".

| Case | Detail | Category | Cf | FTH, ksi (MPa) | FSR at 2e6, ksi (arithmetic) | Cycles to reach FTH (arithmetic) |
|---|---|---|---|---|---|---|
| 3.1 | Continuous longitudinal fillet welds, base and weld metal | B | 12 | 16 (110) | 18.2 | 2.9e6 |
| 3.4 | Base metal at ends of longitudinal intermittent fillet weld segments | E | 1.1 | 4.5 (31) | 8.2 | 1.2e7 |
| 5.7 | Pair of transverse fillets on a tension-loaded plate, toe crack | C | 4.4 | 10 (69) | 13.0 | 4.4e6 |
| 5.7 | Same, root crack | C″ | Eq. A-3-5 | none | | |
| 5.8 | Toe of transverse fillets on tension-loaded plate | C | 4.4 | 10 (69) | 13.0 | 4.4e6 |
| 7.1 | Short attachment, a < 2 in / 2 in to 12b or 4 in / longer, b ≤ 0.8 in / longer, b > 0.8 in | C / D / E / E′ | 4.4 / 2.2 / 1.1 / 0.39 | 10 / 7 / 4.5 / 2.6 | 13.0 / 10.3 / 8.2 / 5.8 | 4.4e6 / 6.4e6 / 1.2e7 / 2.2e7 |
| 8.2 | Shear on throat of any fillet, continuous or intermittent | F | Eq. A-3-2 | 8 ksi floor | | |
| 1.5 | Drilled or reamed open hole | D | 2.2 | 7 (48) | 10.3 | 6.4e6 |
| 1.1 | Plain plate, flame-cut edge ≤ 1,000 μin | A | 25 | 24 (165) | | |

- The commentary to Appendix 3.5 says: "Continuous longitudinal fillet welds are stress category
  B; intermittent fillet welds are stress category E" [F1].
- **Root cracking.** RFIL = (0.06 + 0.72 w/tp) / tp^0.167 ≤ 1.0. With tp = 3/16 in and
  w = 3/16 in, RFIL = 1.03, so it is capped at 1.0 and the toe, Category C, governs. With 1/8 in
  fillets, RFIL = 0.71 and the root governs, with no threshold (arithmetic from Eq. A-3-5).
  Taking tp as the strip thickness in a lap is an inference. The point stands: fillets equal to
  the strip thickness move the crack from the root to the toe.
- AISC 360-22 revised several Appendix 3 cases, including hole-making methods for Cases 1.3 and
  2.1 [F2]; the 2022 table values were not read.

### 2.3 AWS D1.1 and D14.0

- **D1.1:2000**, the full text incorporated by reference [F3]. The 2020 and 2025 editions moved
  design to Clause 4 and Part C there; their fatigue values were not re-read
  (R35-codes §2.1 has the 2025 renumbering).

  | Clause | Rule |
  |---|---|
  | 2.27.4 | Cyclically loaded: "Intermittent fillet welds, except as provided in 2.30.1, are prohibited" |
  | 2.27.7 | Cyclically loaded: "Fillet weld sizes less than 3/16 in. (5 mm) shall be prohibited" |
  | 2.28 | Fillet welds on outstanding legs under cyclic stress "shall be returned around the side or end for a distance not less than two times the weld size or the width of the part, whichever is less" |
  | 2.30.1 | The one allowed intermittent case, stiffeners: each segment at least 1-1/2 in, a weld on each side, segments together at least 25 % of the joint length, clear spacing no more than 12 times the thinner part and never over 6 in |
  | 2.4.6 | Static: intermittent fillet at least 1-1/2 in (40 mm) long |
  | 2.16 | Static: intermittent spacing no more than 24 in |
  | Table 2.4 | Base metal at intermittent welds: Category C for transverse stiffeners, Category E for longitudinal stiffeners |
  | Commentary C2.27 | Prohibited joints "do not perform well under cyclic loading" |
  | Commentary C2.30 | "Continuous welds are preferable from a performance and maintenance standpoint. Semiautomatic and automatic fillet welding equipment can make continuous fillet welds for about the same labor and material costs as manual intermittent welds." |

- **AISC J2.2b**: an intermittent segment must be at least 4 times the weld size and at least
  1-1/2 in long [F1]. A lap must be at least 5 times the thinner part and at least 1 in. That is
  15/16 in for a 3/16 in strip, so 1 in governs. Lap joints that rely on transverse fillets must
  be welded along the end of both lapped parts [F1].
- **D14.0/D14.0M:2024**, the preview's contents only [F4]. Table 7.9 is "Fatigue Stress Design
  Parameters", Table 7.10 "Allowable Fatigue Stress Range", Table 7.6 "Minimum Single Pass Fillet
  Weld Size for Heat Input" and Table 7.7 "Minimum Size Double Fillet Welds to Develop Full Static
  Strength". Figures 7.15 and 7.16 are allowable stress-range curves, Figure 7.19 is a runout weld
  example, Figure 7.20 a wrap weld at flexible connections, and Figure 8.1 "Typical Microhardness
  Locations". Annex D is "Prohibited Joints and Welds—Cyclically Loaded". Clauses 10.11 (Peening)
  and 10.12 (Vibratory Weld Conditioning) exist. **The values need the standard.** D14.4:2019
  carried the same pair of fatigue tables as Tables 5.8 and 5.9 [F5]. That the D14 categories
  follow AISC's letters is an inference from the identical table titles.

### 2.4 IIW and Eurocode 3

- **IIW** values, as IACS Recommendation 56 reproduces them from IIW's 1996 document [F6]:

  | Detail | FAT, MPa at 2e6 |
  |---|---|
  | Transverse non-load-carrying attachment, as-welded fillet | 80 |
  | Same, attachment thicker than the main plate | 71 |
  | Same, toe ground | 100 |
  | Longitudinal fillet-welded gusset, l < 50 / 150 / 300 / > 300 mm | 80 / 71 / 63 / 50 |
  | Cruciform or T fillet, toe crack | 63 |
  | Continuous manual longitudinal fillet | 90 |
  | Continuous automatic double-sided longitudinal fillet, no stop/start | 100 |

  The IIW slope is m = 3. The current IIW knee is at 1e7 cycles, followed by m = 22 for constant
  amplitude and m = 5 (Haibach) for variable amplitude [F13][F12]; the 1996 text put the knee at
  5e6 [F6]. The stress range at 1e7 is 0.585 × FAT:

  | FAT | Range at 1e7, MPa (ksi) |
  |---|---|
  | 90 | 52.6 (7.6) |
  | 80 | 46.8 (6.8) |
  | 71 | 41.5 (6.0) |
  | 63 | 36.8 (5.3) |
  | 50 | 29.2 (4.2) |

  Arithmetic. The IIW intermittent-weld and lap-joint rows were seen only in unofficial copies
  and are not used here.

- **UK HSE (DEn) classes**, reproduced in IACS Rec. 56 [F6]. These are the only published rules
  found with an edge distance:

  | Detail | Class | Range at 2e6 | Range at 1e7 |
  |---|---|---|---|
  | Weld ends of attachments, edge distance ≥ 10 mm | F | 68 MPa | 39.8 MPa |
  | Same, on or within 10 mm of an edge | G | 49.9 MPa | 29.2 MPa |
  | Intermittent fillet welds | E | | |
  | Intermittent fillet welds next to cut-outs | F | | |

  Ranges are arithmetic from the K values in [F6].

- **EN 1993-1-9** has detail categories for intermittent longitudinal fillet welds (Table 8.2,
  detail 8), longitudinal attachments by length (Table 8.4, detail 1) and transverse attachments
  (Table 8.4, detail 6) [F21]. Its curves change to m = 5 after the constant-amplitude limit and
  cut off at 1e8 [F12]. The category numbers were seen only in unofficial copies, so they need
  the standard.

### 2.5 High-strength and AR steels

| Statement | Source |
|---|---|
| "fatigue strength does not increase with increase in material strength, rate of crack growth being largely insensitive to material tensile strength ... design curves for welded joints are independent of material tensile strength" | TWI [F7] |
| "There is thus no benefit to be gained by using high strength alloys if the design is fatigue limited" | TWI [F8] |
| "There is generally no impact on the fatigue resistance of welded joints from the parent material. The geometry of the weld alone determines the fatigue strength." | SSAB [F9] |
| "the fatigue strength of a welded joint in 'as welded' condition is the same, independent of the steel grade" | SSAB [F10] |
| Its design handbook sets the material factor jm = 1 for welded joints | SSAB [F11] [S] |
| "Differences in strength between the filler material and the parent material have no proven effect on the fatigue strength", which favors undermatched E70 filler on AR plate | SSAB [F10] |
| Small specimens: fatigue strength independent of steel strength. Large girders in 900 MPa steel came out lower than in SM570 | Anami & Miki 2001 [F17] |
| Unwelded Hardox 400 and 450 in rotating bending (R = -1, 1e7 cycles): fatigue limits 490 and 460 MPa, against 290 MPa for S355J2 | Ulewicz et al. [F22], one source |

The unwelded advantage in the last row is exactly what the weld removes. No published fatigue
test of a fillet weld on a Q&T abrasion-resistant plate was found.

**What it means for the stress range** (inference from the tables above):

| Design | Threshold or knee range | Comment |
|---|---|---|
| Continuous fillets, clean toes, Category B along the weld / C across it | 16 / 10 ksi | The hook weld can take several ksi of range indefinitely |
| A stitch-welded strip, Category E at every stitch end | 4.5 ksi | |
| A stitch-welded strip, Category E′ (attachment over 0.8 in) or HSE G (stitch end within 10 mm of a hole) | 2.6-4.2 ksi | |

Against §1.4, a clamped panel stays far below even E′. A rattling one can exceed E and E′ while
staying under B and C. The continuous weld is therefore the one that tolerates a loose panel.

## 3. Stitch against continuous

- **Every stitch end is a weld termination**, where the crack starts. AISC puts it "in connected
  material at start and stop locations of any weld" [F1 Case 3.4]. SSAB says starts and stops
  should be "placed on low stressed areas" or "grinded down", and shows starts and stops placed
  at the side of an attachment, not at its end [F10 Fig. 8.8]. EN 1993-1-9 background: with
  discontinuous welds "fatigue cracks will occur at the weld ends" [F21].
- **When continuous is required:** on any cyclically loaded joint under D1.1, except stiffeners
  [F3 2.27.4]. That includes a screen panel (inference: a screen panel is cyclically loaded by
  definition).
- **Minimum intermittent lengths**, if stitches are used anyway on a static detail such as a
  blank-out bar off the load path: D1.1 1-1/2 in (40 mm) [F3 2.4.6]; AISC 4 times the weld size
  and at least 1-1/2 in [F1 J2.2b(e)]. D14.0 values were not seen.
- **Corrosion and crevices.** An intermittent weld leaves the lap open between stitches. "Poor
  weld profile, lack of fusion and stitch welding can all lead to crevices and stress raisers"
  [F19]. Hong Kong's steel code: intermittent fillet welds "should not be used in corrosive
  conditions or to resist fatigue loads" [F18]. AISC's fatigue values assume corrosion protection
  or mild atmospheres [F1 3.1]. Corrosion pits "can accelerate the crack growth rate" [F9]. Wet
  screening adds the crevice and pack-rust problem (inference).
- **Distortion** is the usual reason for stitching. Get it instead by back-step or skip
  sequencing that ends in a continuous weld, close tack spacing, clamping and presetting [W1]
  [R35-practice §6.1].

## 4. Weld-toe improvement

| Method | Typical gain | Limits | Practical here? |
|---|---|---|---|
| Burr grinding | "typical increase in FAT of 30%" [F10]. IIW: factor 1.3 for details of FAT 90 or below, at most FAT 112 [F14] | Depth at least 0.5 mm, at most 2 mm or 7 % of t (5 % over 40 mm); tool diameter at least 0.25t [F14][F10]. Only toe cracks; can push the crack to the root [F14] | **AR side: yes.** Strip side: 7 % of 4.8 mm is 0.33 mm, under the 0.5 mm minimum, so no (arithmetic) |
| TIG dressing | 30 % on FAT [F10] | 12-17 V DC, torch 0.2-1.5 mm in front of the toe; start and stop in weld metal. "Steels from SSAB can be TIG-dressed without preheating" [F10] | Yes, with a DC TIG machine. The dressing pass makes a new HAZ in the AR plate (inference), so qualify it |
| Hammer and needle peening | IIW covers both [F15] | D1.1:2000 5.27 bans peening of the surface layer. It allows toe peening for tubular connections and as an engineer-approved repair (8.4) [F3]. Not for joints under dominant compression [F10] | Only as a written, approved repair (inference) |
| HFMI | +4 FAT classes for yield under 355 MPa, +1 per 200 MPa above, up to 8; studied to 1300 MPa yield [F15]. S700 cruciforms gained a factor of 1.59 against 1.35 for S355 [F16] | Plate 5-50 mm; load-carrying lap joints "not considered suitable"; no credit above R = 0.52 without testing [F15] | No. The strip is 4.8 mm, the joint is a load-carrying lap, and the clamp preload raises R (inference) |
| Weld profiling (whole face) | as grinding [F14] | [F14] | Not worth it on a 3/16 in fillet (inference) |

Improvement methods "should only be applied locally to the problem areas" [F10]. Here that means
weld terminations and the first few inches at each end of the strip (inference).

## 5. The thin-to-thick fillet: preheat, heat input, size and distortion

### 5.1 Preheat follows the thick plate

- SSAB: when plates of different thickness but the same grade are joined, "the thicker plate
  determines"; with different steels, "the plate requiring the highest preheating temperature
  determines" [W1]. A 3/16 in A36 strip on Hardox therefore takes the Hardox value for the
  Hardox thickness.
- D1.1 uses the thickest part at the point of welding and the higher of two base-metal
  requirements [R35-codes §2.3]. Producers' tables by grade and thickness are in R34-FE §4.2,
  with the North American envelope in R35-practice §6.2.
- **Combined thickness** gives a different picture. TWI: "a fillet weld is likely to have a
  greater risk than a butt weld in the same material thickness", because heat leaves through
  every member meeting at the joint [W2]. A fillet along the strip edge on 1-1/4 in plate has
  about 2 × 31.75 + 4.8 = 68 mm combined thickness (inference). Bisalloy's combined-thickness
  table gives Wear 400 125 °C (257 °F) at 50-100 mm, where SSAB's single-plate rule gives Hardox
  400 75 °C at 31.75 mm [R34-FE §4.3][W1]. Use the mill's method for the steel on the
  certificate [R35-practice §6.2].
- **The low-heat-input correction.** SSAB's tables assume 1.7 kJ/mm or more. Add 25 °C at
  1.0-1.69 kJ/mm, and below 1.0 kJ/mm "use SSAB's WeldCalc app". Add 25 °C more if the humidity
  is high or the steel is below 5 °C. The rules apply to tack welds and root runs too, and each
  tack should be at least 50 mm (2 in) long [W1].
- **Measuring** [W1][R35-practice §6.1]: preheat 75 mm (3 in) each side, measure on the thick
  plate, and wait 2 minutes per 25 mm (1 in) of thickness before reading.

### 5.2 Cooling time for a small fillet on thick plate

SSAB's formula 3.2, three-dimensional heat flow, from EN 1011-2 [F10]:
t8/5 = (6700 - 5 T0) × Q × (1/(500 - T0) - 1/(800 - T0)) × F3, with F3 = 0.67 for a single-run
fillet in a T-joint.

| Heat input Q (k included) | T0 20 °C (68 °F) | 60 °C (140 °F) | 100 °C (212 °F) | 150 °C (302 °F) | 175 °C (347 °F) |
|---|---|---|---|---|---|
| 0.5 kJ/mm (12.7 kJ/in) | 1.8 s | 2.0 s | 2.2 s | 2.6 s | 2.9 s |
| 0.65 kJ/mm (16.5 kJ/in) | 2.3 s | 2.6 s | 2.9 s | 3.4 s | 3.8 s |
| 0.8 kJ/mm (20.3 kJ/in) | 2.8 s | 3.2 s | 3.6 s | 4.2 s | 4.6 s |

Arithmetic. SSAB warns that t8/5 below 3 s "might ... negatively affect the impact toughness"
[W1]. Short cooling times also mean a harder HAZ, which raises the hydrogen-cracking risk [W2].
The cure is preheat together with a heat input near the top of what the strip tolerates, not a
bigger fillet, which the strip edge cannot take (inference).

### 5.3 Heat-input window

| Limit | Value | Basis |
|---|---|---|
| SSAB maximum for Hardox, by single plate thickness | about 0.95 kJ/mm at 3/8 in, 1.27 at 1/2 in, 2.0 at 3/4 in, 2.5 kJ/mm from about 30 mm [W1][R34-FE §4.5] | HAZ width, wear resistance and strength. Never binding here for plate 1/2 in and thicker, because the strip limits first (inference) |
| Distributor rule | ≤ 28 kJ/in under 0.375 in; ≤ 90 kJ/in overall [R34-FE §4.5] [S] | |
| Burn-through and undercut on the 3/16 in strip | Lincoln's 3/16 in horizontal fillet (GMAW-S) runs 12.5-13.9 kJ/in arc energy; spray fillets on 5/16 in plate run about 28 kJ/in [R35-practice §4.1] | **Upper end about 0.9 kJ/mm (23 kJ/in heat input, about 29 kJ/in arc energy)** (inference) |
| Lack of fusion on the thick plate | Short-circuit transfer: "danger of 'cold lapping' on thicker metals" [W4]; usable to about 0.20 in and prone to incomplete fusion [W5]; "not a good choice for thicker base materials" [W7]; not prequalified in D1.1 [F3 3.2.1] | **Lower end about 0.5 kJ/mm (13 kJ/in) with a spray-type mode**: pulsed GMAW, metal-cored or gas-shielded FCAW (inference) |

**An example machine.** The Flextec 500X has "basic pulse MIG capability" as standard,
but its synergic pulse modes need an ArcLink-capable feeder such as a Power Feed [W6]. Pulsed
spray is "more resistant to lack of fusion defects" than other GMAW modes [W5]. Measure pulsed
heat input with instantaneous energy or power, not volts times amps [R35-practice §5.1].

**Technique** (inference from common practice; no maker's source found for thin-to-thick):

- Point the wire at the thick plate.
- Let the puddle wash onto the strip edge.
- Use stringer beads, no weave.
- Keep fit-up tight: SSAB allows a root gap of 3 mm at most [W1]; Lincoln notes gaps force
  slowdowns that cause burn-through [W5 context].

### 5.4 Fillet size

| Rule | Value | Source |
|---|---|---|
| Maximum along the edge of material under 1/4 in | the material thickness, 3/16 in | [F3 2.4.5][F1 J2.2b(b)] |
| Minimum, low-hydrogen process (T = thinner part) | 1/8 in | [F3 Table 5.8][F20] |
| Minimum, cyclically loaded | 3/16 in | [F3 Table 5.8, 2.27.7][F20] |
| Minimum, non-low-hydrogen process (T = thicker part) | 1/4 in for over 1/2-3/4 in; 5/16 in over 3/4 in, single pass | [F3 Table 5.8] |
| D14.0 Table 7.6, "Minimum Single Pass Fillet Weld Size for Heat Input" | not read | [F4] |
| AISC J2.4 minimum (thinner part) | 1/8 in | [F1] |
| Root does not govern | RFIL = 1 when w = 3/16 in on a 3/16 in strip | §2.2 |

**Result: 3/16 in fillets.** The fillet at the edge of the plate onto the strip face can go to
1/4 in if the plate edge allows. It adds no fatigue strength at the strip-edge toe (inference).
Return the weld around the strip ends by at least twice the weld size [F3 2.28]. Start the run
2-4 in in from the plate corner, as SSAB places starts and stops 50-100 mm from corners [W1].
Fill every crater (inference).

### 5.5 Distortion

SSAB's list [W1]:

- the lowest heat input;
- the smallest cross-section;
- symmetric welds;
- preset or clamp;
- closer tacks;
- back-step or skip sequencing;
- weld from rigid areas to free ends.

A long, thin strip on a stiff plate bows the strip, not the plate (inference). Clamp it to the
plate along its length and preset the hook angle.

## 6. Plasma-cut holes near the weld

- **The edge.** On Hardox, plasma leaves a 2-5 mm HAZ. Its outer 1-2 mm is re-quenched harder
  than the plate, with a softer tempered zone behind it [R34-FE §3.1]. SSAB: cut-edge fatigue
  strength "is directly influenced by the quality of the cut" [F9].
- **The notch.** AISC: drilled or reamed open holes are Category D (threshold 7 ksi) [F1 Case
  1.5]. Reentrant corners at thermally cut openings are Category C if R ≥ 1 in and ground to
  bright metal, and E′ if R ≥ 3/8 in and not ground [F1 Case 1.3]. HSE: a weld toe within 10 mm
  of an edge drops from F to G [F6]. A hole edge is a free edge, so each hole within 10 mm of a
  weld toe is a G detail (inference).
- **Edge preparation at the weld.** SSAB: grind the thermal-cut oxide or nitride layer, up to
  0.2 mm, where weld metal will go [R35-practice §6.1]. AR edges cut by oxyfuel can crack late,
  48 h to weeks [R34-FE §3.4]. Plasma on plate under 50 mm needs no cutting preheat [R34-FE §3.2].
- **Minimum distance.** No code or mill gives one. Use the larger of:
  - HSE's 10 mm;
  - the plasma HAZ (2-5 mm) plus a weld HAZ of a few mm;
  - about one hole radius, where a hole's stress concentration has mostly decayed.

  In practice, **a blank margin of at least 1 in from the weld toe to the nearest hole edge**,
  and never a weld across or into a hole (inference). The industry practice of blanking out crown
  bar and impact areas [V17] shows that blank margins are routine.

## 7. Hydrogen cracking when the strip is thin

- **Where the risk sits.** It is in the AR plate's HAZ under the small fillet, which is
  fast-cooled (§5.2) and restrained by a thick plate (inference from [W2]). The A36 strip itself
  is low-risk: steels under CE 0.4 are "generally ... not susceptible" with low-hydrogen
  consumables [W2]. Weld metal picks up carbon from AR plate by dilution. TWI notes the risk
  rises when weld-metal carbon exceeds the parent's [W2]. That argues for the E70 undermatching
  filler, which SSAB also recommends at yield of 500 MPa (72 ksi) or less [R34-FE §4.6].
- **Hydrogen class.** SSAB asks for 5 ml/100 g or less [W1]. That means AWS H4 consumables for
  Q&T AR plate: ER70S-6 solid wire, E70C-6M H4 metal-cored, E71T-1C/M-H4 flux-cored, or E7018
  H4R [R35-practice §2.3][R33-FW §3.3]. H8 flux-cored wire exceeds SSAB's limit (inference from
  the class definitions).
- **AR235** is as-rolled high-carbon plate (CET 0.52). SSAB gives it a 300-400 °F preheat and
  suggests slow cooling or a 1100 °F PWHT [R34-FE §4.2, §4.7]. It is the most crack-prone grade
  here despite being the softest [R34-FE §4.1].
- **48 h.** SSAB: hydrogen cracks form "when the temperature in the joint drops below +200°C"
  and can "develop hours after welding", with detection "normally made 16-48 hours after the
  completion of welding" [F10]. D1.1 bases acceptance on A514-class steel on visual and NDT at
  least 48 h after welding. Steels of 690 MPa yield and above showed crack initiation delayed by
  more than 48 h [R35-practice §6.3].
- **Holding heat** two to four hours after welding helps hydrogen escape [W3]. Bisalloy names
  200 °C post-heating as a hydrogen dissolution treatment [R34-FE §4.6]. Hardox has an interpass
  maximum of 225 °C (437 °F), and North American AR mills cap heating at 400 °F
  [R34-FE §4.2, §4.7].

## 8. Recommendation table for the fabricator

Every row assumes the same joint and practice (inference, from §§2-7):

- **Joint:** a 3/16 in A36 strip lapped at least 1 in onto the plate [F1 J2.2b(f)], with two
  continuous 3/16 in fillets: one along the strip edge, one along the plate edge.
- **Ends:** returned by at least 2× the weld size [F3 2.28].
- **Margin:** at least 1 in of blank plate from each weld toe to a hole (§6).
- **Filler:** E70 class.
- **Heat input** (SSAB, k = 0.8): about 0.5-0.9 kJ/mm, which is 13-23 kJ/in, or about 16-29 kJ/in
  of D1.1 arc energy. Use pulsed, metal-cored or gas-shielded flux-cored transfer, not short
  circuit (§5.3).
- **Never stitch.**

Preheat is the minimum for the plate thickness from the mill on the certificate. Where the
certificate's mill publishes nothing, use the envelope value [R35-practice §6.2]. Values are °F.

| Plate | Thickness | Minimum preheat, °F | Max interpass | Hydrogen class | Inspection |
|---|---|---|---|---|---|
| A36 | 3/8-3/4 in | 32; 70 if the steel is below 32 [R35-codes §2.3] | none (D1.1 Cat. B) | low-hydrogen, H8 acceptable (D1.1) | VT 100 % with a fillet gauge (inference) |
| A36 | 7/8-1-1/4 in | 50 [R35-codes §2.3] | none | H8 | VT 100 % |
| AR235 | 3/8-1/2 in | 300 [R34-FE §4.2, SSAB] | not stated | H4 | VT 100 %; MT of toes at ≥ 48 h on first pieces and a sample; slow cool (inference; SSAB suggests slow cool or PWHT) |
| AR235 | 5/8-1 in | 400 [R34-FE §4.2] | not stated | H4 | same |
| AR235 | 1-1/4 in | 400 (AR200's value to 1.25 in; AR235 not tabled) (inference) | not stated | H4 | same |
| AR400 | 3/8-3/4 in | SSAB AR400F 60; envelope 60 [R34-FE §4.2][R35-practice §6.2] | 400 (NA mills) | H4 | VT 100 %; MT at ≥ 48 h on a sample (inference) |
| AR400 | 7/8-1-1/4 in | SSAB AR400F 210; envelope 300 | 400 | H4 | same |
| AR450 | 3/8-1/2 in | envelope 200 | 400 | H4 | same |
| AR450 | 5/8-3/4 in | envelope 250 | 400 | H4 | same |
| AR450 | 7/8-1-1/4 in | envelope 400 | 400 | H4 | same |
| AR500 | 3/8-1/2 in | envelope 300 | 400 | H4 | same; MT on every first article (inference) |
| AR500 | 5/8-1-1/4 in | envelope 400. With a 400 °F maximum the window is a single point: hold 375-400 °F and check (inference) | 400 | H4 | same |
| Hardox 400 | 3/8-3/4 in (≤ 20 mm) | none in table; table invalid below 1.0 kJ/mm, so run WeldCalc [W1] | 437 | H4 (≤ 5 ml/100 g) | VT 100 %; MT at ≥ 48 h on a sample [F10] |
| Hardox 400 | 1-1-1/4 in | 167 (75 °C) + WeldCalc | 437 | H4 | same |
| Hardox 450 | 3/8-3/4 in (≤ 25.0 mm) | none in table + WeldCalc | 437 | H4 | same |
| Hardox 450 | 1-1-1/4 in (25.4 mm is over 25.0) | 257 (125 °C) + WeldCalc | 437 | H4 | same |
| Hardox 500 | 3/8-1/2 in (≤ 13.0 mm) | none in table + WeldCalc | 437 | H4 | same |
| Hardox 500 | 5/8-1 in (13.1-30 mm) | 347 (175 °C) + WeldCalc | 437 | H4 | same |
| Hardox 500 | 1-1/4 in (31.75 mm) | 392 (200 °C) + WeldCalc | 437 | H4 | same |

Notes on the table:

- **Preheat sources.** The Hardox preheats are SSAB's single-plate table [W1][R34-FE §4.2]. Add
  77 °F as SSAB prints it (a 25 °C step) in high humidity or below 41 °F [W1]. WeldCalc was not
  run in this session. Until it is, the North American envelope for the same hardness is a
  cautious stand-in (inference).
- **Qualification.** Each base-metal pairing needs its own qualified WPS under D1.1, because AR
  plate is unlisted and a PQR covers only the steels tested [R35-codes §2.6]. Use a T-joint
  macroetch, and add a HAZ hardness traverse for AR (inference). D14.0's Figure 8.1 names
  microhardness locations [F4], and its qualification Method I allows prototype testing
  [R35-codes summary 5].

## What this means for the fabricator

1. Weld every hook strip continuously, both fillets, full length, ends returned. Stop stitching
   on any perforated-plate section. The codes treat stitch ends as the worst common detail, and
   continuous welds cost about the same with a wire feeder [F1][F3].
2. Size both fillets at 3/16 in and gauge them. Smaller leaves a root crack path, and larger is
   not allowed at the strip edge [F1][F3].
3. Preheat the plate, not the strip, to the mill's value for the plate's thickness. Measure on
   the plate, apply it to tacks too, and treat SSAB's "none" as provisional until WeldCalc
   confirms it for a 0.5-0.9 kJ/mm fillet [W1].
4. Weld with pulsed GMAW, metal-cored or gas-shielded flux-cored wire, aimed at the plate. Drop
   short-circuit transfer for this joint [W4][W5][W7]. For pulse, check that the boom feeders are
   ArcLink-capable [W6].
5. Use H4 consumables on all AR and Hardox plate [W1].
6. Lay out the perforation pattern with at least 1 in of blank plate between the weld toe and
   the first hole (inference, §6).
7. On AR and Hardox panels, do the final visual check, and magnetic-particle testing of the toes
   on first articles and a sample, no sooner than 48 hours after welding. Record the time
   [F10][R35-practice §6.3].
8. If hook welds crack in the field, look first at the customer's clamp rails, bolt spacing and
   crown contact [V13][V14]. Then look for weld terminations, cold lap and hydrogen toe cracks.
   If cracks still start at the AR-side toe, burr-grind or TIG-dress that toe [F10].
9. Put the joint on the drawing: weld symbol, size, "continuous, all around ends", minimum blank
   margin, preheat by grade and thickness, and "inspect ≥ 48 h" (inference).

## Not found or unverified

- **AWS D14.0:2024 Tables 7.6, 7.9 and 7.10, and Annex D.** Only the titles are confirmed from
  the preview [F4]. The values, and whether D14's minimum fillet for heat input is keyed to the
  thicker part, need the standard.
- **AWS D1.1:2025.** Clause 4 Part C fatigue tables and Table 7.7 wording were not re-read. The
  values here are from the 2000 edition [F3], which TWI's reproduction of a later edition matches
  for the minimum fillet table [F20].
- **EN 1993-1-9 category numbers, and IIW FAT values for intermittent and lap joints.** Seen only
  in unofficial copies, so not used.
- **Hook strips.** No published fatigue test of a hook strip, or of a fillet weld on a Q&T AR
  plate, was found.
- **Tension-bolt forces.** No screen maker read gave bolt diameter or clamp force. §1.4 is an
  estimate.
- **Weld-to-hole distance.** No mill, code or perforator rule was found for perforated plate;
  the HSE 10 mm edge rule is the nearest.
- **WeldCalc.** Not run, so the Hardox preheat for a 0.5-0.9 kJ/mm fillet is unknown.
- **Heat input for thin-to-thick fillets.** No maker's source was found for aiming the arc or
  for the window; it is inference from Lincoln's tables.
- **Other unread items:** the SSAB recommended maximum t8/5 values (they are in WeldCalc only
  [F10]) and IIW's improvement-method document itself (cited through [F14][F15]).

## Sources

All read 2026-12-04.

**Screens**

- [V1] Sandvik, *SL Horizontal Screen Range* technical specification.
  https://www.mining.sandvik/globalassets/products/stationary-crushers-and-screens/pdf/sl-horizontal-screens-technical-specification.pdf
- [V2] [S] Sandvik, *Optimizing your screening process* brochure, hosted by a distributor.
  https://www.lutze-group.com/fileadmin/user_upload/bs-pso/sandvik/brochure-sandvik-en-optimizing-your-screening-process.pdf
- [V3] Astec, *MS Screen* spec sheet, Rev. 11/21.
  https://astecindustries.com/wp-content/uploads/ms-horizontal-screen-spec-sheet-english.pdf
- [V4] Astec, *Valu-King Incline Screen* spec sheet, Rev. 9/21.
  https://astecindustries.com/wp-content/uploads/incline-screen-valu-king-spec-sheet-english.pdf
- [V5] Metso, *TSE Series screens*, press kit 2024-03-25.
  https://www.metso.com/globalassets/events/agg1-2024-press-kit/agg1-metso-tse-screen-press.pdf
- [V6] Terex, *Horizontal Screens ES Series* spec sheet.
  https://www.terex.com/docs/librariesprovider8/spec-sheets/simplicity/es-series-specification-sheet.pdf
- [V7] [S] Metso, *Crushing and Screening Handbook*, 5th ed., hosted by AusIMM.
  https://www.ausimm.com/globalassets/insights-and-resources/minerals-processing-toolbox/metso_handbook_fifth_ed.pdf
- [V8] J. F. Sullivan, Triple/S Dynamics, *Screening Theory and Practice* (2012).
  https://www.sssdynamics.com/wp-content/uploads/2018/01/screeningtheory.pdf
- [V9] Tema Isenmann, *Reading the Tema Isenmann Stroke Gauge* (2021).
  https://www.temaisenmann.com/assets/files/Photo_Gallery/TemaIsenmannStrokeGauge.pdf
- [V10] [S] G. Schlemmer, *Principles of Screening and Sizing*, the G-force formula.
  https://www.911metallurgist.com/wp-content/uploads/2016/01/Principles-of-Screening-and-Sizing.pdf ;
  VR Vibratory blog, 2020-07-09.
  https://www.vrvibratory.com/blog/factors-affecting-vibrating-screen-performance_b13
- [V11] Deister Machine, *General Screen Information* (tensioning systems, torque table).
  https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf
- [V12] Eagle Crusher, "The Tension with the Screen Cloths", 2023-04-25.
  https://eaglecrusher.com/the-tension-with-the-screen-cloths/
- [V13] Major, *Pocket Guide* 2307.
  https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf
- [V14] Haver & Boecker Niagara, "Broken Vibrating Screen Diagnoses", 2020-09-11.
  https://haverniagara.com/broken-screen-diagnoses/
- [V15] [S] Mogensen, *Installation Operation and Maintenance* manual, hosted by a dealer.
  https://www.stuartgroup.co.uk/media/generators/products/928/files/268020A-Instruction-Manual-for-Mogensen-Plant.pdf
- [V16] Cleveland Vibrator, "What You Need to Know About Screening Media – Part Deux", 2015-01-19.
  https://solutionsinmotion.clevelandvibrator.com/what-you-need-to-know-about-screening-media-part-deux/
- [V17] The Western Group, *Sizing Up Solutions* catalog (hook types 6 and 7).
  https://thewesterngroup.com/wp-content/uploads/2020/07/TWG_SizingUpSolutions_lores.pdf
- [V18] Metals Inc., catalog (hook flanges, default crown).
  https://www.metals-inc.com/metals-catalog.pdf
- [V19] Polydeck, *Orbits & Amplitudes* chart.
  https://polydeck.com/wp-content/uploads/2024/12/Orbits-and-Amplitudes-Chart.pdf

**Fatigue and codes**

- [F1] AISC, *ANSI/AISC 360-16 Specification for Structural Steel Buildings*, AISC's free PDF:
  J2.2b, Table J2.4, Appendix 3 (3.1, 3.3, Table A-3.1, Eqs. A-3-1, A-3-5, A-3-6) and
  Commentary 3.5. https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf
- [F2] AISC, *Comparison of ANSI/AISC 360-22 to ANSI/AISC 360-16*.
  https://www.aisc.org/media/myzl4doa/2022-to-2016-spec-comparison.pdf
- [F3] AWS, *D1.1:2000 Structural Welding Code—Steel*, full text incorporated by reference:
  2.4.5, 2.4.6, 2.16, 2.27, 2.28, 2.30.1, Table 2.4, 3.2.1, Table 5.8, 5.27, 8.4, Annex A,
  Commentary C2.27 and C2.30. https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf
- [F4] AWS, *D14.0/D14.0M:2024* preview (contents, lists of tables and figures).
  https://pubs.aws.org/Download_PDFS/D14.0-D14.0M-2024_PV.pdf
- [F5] AWS, *D14.4/D14.4M:2019* preview (list of tables).
  https://pubs.aws.org/Download_PDFS/D14_4_D14_4M_2019-PV.pdf
- [F6] IACS, *Recommendation 56, Fatigue Assessment of Ship Structures* (1999): HSE classes,
  DEn joint classification with edge distance, IIW 1996 FAT tables.
  https://iacs.s3.af-south-1.amazonaws.com/wp-content/uploads/2022/05/20100843/rec_56_pdf231.pdf
- [F7] S. J. Maddox, "Fatigue design rules for welded structures", *Progress in Structural
  Engineering and Materials* 2(1), 2000, TWI.
  https://www.twi-global.com/technical-knowledge/published-papers/fatigue-design-rules-for-welded-structures-january-2000
- [F8] TWI Job Knowledge 79, "Fatigue Testing – Part 2".
  https://www.twi-global.com/technical-knowledge/job-knowledge/fatigue-testing-part-2-079
- [F9] SSAB, "20 questions about fatigue".
  https://www.ssab.com/en/support/how-to-design/general-design/fatigue/20-questions
- [F10] SSAB, *Welding Handbook*, 2nd ed., chapters 3, 4 and 8.
  https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf
- [F11] [S] SSAB, *Design Handbook*, chapter 5, third-party-hosted copy.
  https://www.lasgroepzuidlimburg.nl/lezingen_2023/ssab_design_handbook.pdf ; SSAB handbook page
  https://www.ssab.com/en-gb/support/support-and-tools/steel-handbooks
- [F12] B. Fuštar, I. Lukačević, D. Dujmović, "Review of Fatigue Assessment Methods for Welded
  Steel Structures", *Advances in Civil Engineering* 2018. https://onlinelibrary.wiley.com/doi/10.1155/2018/3597356
- [F13] C. T. Ng, L. Susmel, *Fatigue & Fracture of Engineering Materials & Structures*, 2025
  (IIW knee at 1e7, k* = 22, k′ = 5). https://doi.org/10.1111/ffe.14571
- [F14] M. Braun, X. Wang, "A review of fatigue test data on weld toe grinding and weld
  profiling", *International Journal of Fatigue* 145 (2021), author preprint.
  https://engrxiv.org/preprint/download/2048/4097 (DOI 10.1016/j.ijfatigue.2020.106073)
- [F15] G. B. Marquis, Z. Barsoum, M. Leitner, "New developments and guideline updates for HFMI
  treatment", *Welding in the World*, 2025-01-22, open access.
  https://link.springer.com/article/10.1007/s40194-024-01882-7
- [F16] P. Brunnhofer et al., *Procedia Structural Integrity* 38 (2022) 477-489, copy hosted by a
  device maker. https://pitec.de/wp-content/uploads/2023/08/Aktuelles_Paper_HFMI.pdf
- [F17] K. Anami, C. Miki, "Fatigue strength of welded joints made of high-strength steels",
  *Progress in Structural Engineering and Materials* 3(1), 2001. https://onlinelibrary.wiley.com/doi/10.1002/pse.52
- [F18] Hong Kong Buildings Department, *Code of Practice for the Structural Use of Steel 2011*
  (2023 ed.), 9.2.5.1.7(d).
  https://www.bd.gov.hk/doc/en/resources/codes-and-references/code-and-design-manuals/suos2011/SUOS2011_section_09.pdf
- [F19] NPL, *Guides to Good Practice in Corrosion Control No. 11, Corrosion control checklist*.
  https://eprintspublications.npl.co.uk/8621/1/Corrosion%20Guide%20No%2011.pdf
- [F20] TWI FAQ, "How do you determine the minimum size of a fillet weld?" (D1.1 table reproduced).
  https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-you-determine-the-minimum-size-of-a-fillet-weld
- [F21] A. Nussbaumer, L. Borges, L. Davaine, *Fatigue Design of Steel and Composite Structures*
  (ECCS / Ernst & Sohn), Annex B, publisher's abstract page.
  https://doi.org/10.1002/9783433608791.app2
- [F22] R. Ulewicz, P. Szataniak, F. Nový, "Fatigue properties of wear resistant martensitic
  steel", METAL 2014. https://www.confer.cz/metal/2014/read/3106-fine-grained-steel-fatigue-properties.pdf

**Welding**

- [W1] SSAB, *Welding of Hardox wear plate*, 103-EN V4 2026.
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf
- [W2] TWI Job Knowledge 45, "Defects – Hydrogen Cracks in Steels – Identification".
  https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-identification-045
- [W3] TWI Job Knowledge 46, "Hydrogen Cracks in Steels – Prevention and Best Practice".
  https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-prevention-and-best-practice-046
- [W4] Lincoln Electric, "Pulsed MIG Welding".
  https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Process-and-Theory/Pulsed-MIG-Welding
- [W5] Lincoln Electric, *Gas Metal Arc Welding Guide*.
  https://ch-delivery.lincolnelectric.com/api/public/content/3966f03d7d874608a20d73baf0795626
- [W6] Lincoln Electric, *Flextec 500X* product sheet E5.108 (05/25).
  https://ch-delivery.lincolnelectric.com/api/public/content/775977ca81bb4250986e56f4f7988f33?v=5657c97b ;
  product page https://www.lincolnelectric.com/en/Products/le-na-flextec500x
- [W7] Miller Electric, "Which Welding Process Should I Use for Manufacturing?", 2024-02-27.
  https://www.millerwelds.com/en-US/resources/knowledge-hub/industrial-welding/pulsed-mig/which-welding-process-should-i-use-for-manufacturing

**Earlier research, cited by section**

/home/user/claude-code-skills/research/runs/:

- 2026-12-04-R35-welding-codes.md (R35-codes)
- 2026-12-04-R35-welding-practice.md (R35-practice)
- 2026-12-04-R35-comparison.md (R35-comparison)
- 2026-12-04-R34-fabrication-engineering.md (R34-FE)
- 2026-12-04-R33-screen-media.md (R33-SM)
- 2026-12-04-R33-forming-and-welding.md (R33-FW)
