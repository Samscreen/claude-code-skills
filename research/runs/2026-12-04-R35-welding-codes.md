# Verification: R35 welding codes (2026-12-04)

Research for a small US fabricator's engineering team on the welding codes for these steels: AWS D1.0 and D1.1, D14.0 and D14.6, filler specifications, ASME IX, ISO, EN 1011-2 and CSA. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). It extends R34. The company's own choices are kept
privately. Links to unofficial copies of standards were removed before filing: where a figure was
read from one, the text says so and names the standard, which is sold by its publisher. The data
file the text names is merged, with the other R35 files' data, into
`2026-12-04-R35-plate-and-welding-data.jsonl` (its first key, `dataset`, names the file each row
came from; each row keeps its own keys). The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| D1.0 (1941; revised 1946, 1963, 1966, 1969) was combined with D2.0 in 1972 to form D1.1 | verified, in D1.1's own foreword | as above |
| AWS D1.1/D1.1M:2025 is the 25th edition, with Amendment 1 of 2026-01-12, and removes the AWS A5.36 filler classifications | verified | [AWS, D1.1:2025-AMD1 preview](https://pubs.aws.org/Download_PDFS/D1.1-D1.1M-2025-AMD1_PV.pdf) |
| D1.1 qualifies steels it doesn't list by procedure test (clause 6.9, "Unlisted Steels Qualified by PQR"), and lists A514 among base metals requiring qualification (Table 6.10) | verified in the contents | as above |
| AWS D14.0/D14.0M:2024 combines and replaces D14.1, D14.3, D14.4 and D14.5; its scope names conveyors and allows other machinery by agreement of owner and manufacturer; it qualifies procedures by prototype testing, standard tests or prequalification | verified | [AWS, D14.0:2024 preview](https://pubs.aws.org/Download_PDFS/D14.0-D14.0M-2024_PV.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Welding codes for A36, A572 Grade 50, A514, AR plate and Hardox

Researched 2026-12-04 for a plate fabricator (screen media, wear parts, screen and crusher
components; plate 3/16 in to 6 in). Companion data file: `welding-codes.jsonl` (143 rows, dataset
`welding-codes`). Builds on, and does not repeat, R34 fabrication-engineering §4 (mill preheat,
CET, heat input, consumables for AR and Hardox) and R33 forming-and-welding §3 (Table B, filler by
pairing, hydrogen, gas). Every value here was read on 2026-12-04. [S] marks a secondary source;
"(inference)" marks a conclusion drawn here, not stated by a source.

## Summary

1. **AWS D1.0 is withdrawn by merger, not current.** D1.0 was the *Code for Welding in Building
   Construction* (designated 1941; revised 1946, 1963, 1966, 1969). In 1972 it was combined with
   D2.0 (bridges), designated D1.1 and retitled *Structural Welding Code*. What survives is D1.1's
   "statically loaded" provisions (D1.1:2025 foreword [C1]). No separate withdrawal notice was found.
2. **The current code is AWS D1.1/D1.1M:2025-AMD1**: 25th edition, ANSI-approved 2025-03-19,
   Amendment 1 dated 2026-01-12 (it changes only an undercut line in Table 8.1 and folds in errata),
   second printing February 2026 [C1]. The 2025 edition renumbered the tables you will be quoted:
   base metals **Table 5.6** (was 5.3), matching filler **Table 5.7** (was 5.4), preheat
   **Table 5.11** (was 5.8), steels needing qualification **Table 6.10** (was 6.9), electrode exposure
   **Table 7.1**, minimum fillet sizes **Table 7.7** [C1][C3]. It also removed every AWS A5.36 filler
   classification, because AWS withdrew A5.36 [C1][F1].
3. **Only A36 and A572 Gr 50 are prequalified.** Both take preheat Category B: 32 °F to 3/4 in,
   50 °F over 3/4 to 1-1/2 in, 150 °F over 1-1/2 to 2-1/2 in, 225 °F over 2-1/2 in, with 70 °F
   whenever the steel is below 32 °F ([C2] Table 3.2; unchanged in the 2025-edition chart [C5]).
   **A514 is code-approved but not prequalified**: every A514 WPS must be qualified by test, with
   matching E110 filler (E100 over 2-1/2 in), minimum preheat 50/125/175/225 °F by the same bands,
   and a *maximum* preheat and interpass of 400 °F to 1-1/2 in and 450 °F above [C2][C4].
4. **AR plate and Hardox are unlisted base metals under D1.1**, and their typical yield (about
   145 ksi) is past the 100 ksi above which D1.1 says it "is not intended to be used" [C2][M3].
   A D1.1 weld on them needs a WPS qualified by test, and the PQR qualifies **only the specific
   steel combination tested** (Hardox 450 to A36 does not cover Hardox 450 to A572) [C2]. A
   fillet-only procedure with prequalified consumables (E7018, ER70S-6) needs only a T-joint
   macroetch on 3 faces in each position [C2], which is cheap; groove-weld bend tests would strain
   the 400-500 HBW plate itself (inference).
5. **For machinery, AWS D14.0/D14.0M:2024 is the better-fitting code.** It "combines and replaces"
   D14.1 (cranes), D14.3 (earthmoving and material-handling equipment, conveyors named), D14.4
   (design of welded joints in machinery) and D14.5 (presses); it covers other machinery by
   agreement, places no restriction on process or procedure if qualified, and offers prototype
   testing (Method I) as a qualification route [K1]. **D14.6/D14.6M:2024** covers rotating elements
   and names crushers [K3]. Neither preview shows how they treat A514 or AR plate.

## 1. AWS D1.0

| Item | Finding | Source |
|---|---|---|
| Title | *Code for Welding in Building Construction* | [C1] foreword; [H1] |
| Lineage | Code 1 Part A, *Code for Fusion Welding and Gas Cutting in Building Construction* (1928), revised 1930 and 1937; designated D1.0 in 1941; revised 1946, 1963 (amended 1965), 1966 (amended 1967), 1969 | [C1] |
| Merger | "The code was combined with D2.0, Specifications for Welding Highway and Railway Bridges, in 1972, given the designation D1.1, and retitled AWS Structural Welding Code" | [C1] |
| What D1.1-72 superseded | D1.0-69 and D2.0-69 plus 1970 revisions [S] | [H1] |
| What survives | 1972-1988 D1.1 covered both buildings and bridges. In 1988 AWS published D1.5 (bridges), and D1.1 renamed "buildings" and "bridges" to **statically loaded** and **dynamically** (now cyclically) **loaded** structures | [C1] |
| Status | Withdrawn by supersession. Cite D1.1, never D1.0. A drawing or customer spec that still says "AWS D1.0" means D1.1 (inference) | [C1] |

## 2. AWS D1.1/D1.1M:2025-AMD1

### 2.1 Edition and structure

- Scope: "requirements for fabricating and erecting welded steel structures"; binding "when this
  code is stipulated in contract documents" [C1]. A shop that is not under contract to D1.1 can still
  adopt it as its own standard, but nothing obliges it to (inference).
- Eleven clauses: 1 General, 2 Normative References (new in 2025), 3 Terms (now defines matching,
  undermatching and overmatching filler), 4 Design, 5 Prequalification of WPSs, 6 Qualification,
  7 Fabrication, 8 Inspection, 9 Stud Welding, 10 Tubular, 11 Strengthening and Repair [C1][C3].
- Limitations (clause 1.4 in 2025; text read in the 2000 edition [C2], same wording reported for
  later editions [M3] [S]): not intended for steels with minimum specified yield over 100 ksi
  [690 MPa], steels under 1/8 in (use D1.3), pressure vessels or piping, or non-carbon/low-alloy
  base metals (use D1.6 for stainless).
- Revision cycle: five years since 2010, to match AISC 360 and the IBC [C1]. Next edition
  expected about 2030 (inference).

### 2.2 Base metals, groups and matching filler

| Steel | 2025 table | Group | Matching filler (2000 Table 3.1 list) | Source |
|---|---|---|---|---|
| A36, to 3/4 in [20 mm] | 5.6 | I | SMAW E60XX or E70XX (A5.1); SAW F6XX/F7XX (A5.17); GMAW ER70S-X, E70C-X (A5.18); FCAW E6XT-X, E7XT-X (A5.20) | [C2]; thickness split [S] [M4] |
| A36, over 3/4 in | 5.6 | II | E70 classes only (E7015/16/18/28, ER70S-X, E7XT-X) | [M4] [S] |
| A572 Gr 50 | 5.6 | II | E70 low-hydrogen classes as above | [C2] |
| A514, to 2-1/2 in (100 ksi) | 6.10 (qualification required) | not grouped | E11015/16/18-X, E11018M (A5.5); F11XX (A5.23); ER110S-XXX (A5.28); E11XTX-X (A5.29) | [C2] Annex M; [C4] |
| A514, over 2-1/2 in (90 ksi) | 6.10 | not grouped | E10015/16/18-X, E10018M; F10XX; ER100S-XXX; E10XTX-X | [C2] |
| AR235, AR400-AR500, Hardox | none | unlisted | none listed | absence from all three lists [C2] (inference for 2025) |

- The 2000 edition lists A36 in Group I with no thickness split; the split into Group I (to 3/4
  in) and Group II (over 3/4 in) appears in later editions per AISC and AWS forum readings [M4]
  [S]. The 2025 Table 5.6 rows were not read.
- 2025 adds Group V (A913 Gr 80 only, H4 electrodes only) [C5][C6].
- When a PQR uses an A514 to a Group I steel, it qualifies A514 to any Group I steel; to a
  Group II steel, to any Group I or II steel [C2] Table 4.7 (2025 Table 6.9).

### 2.3 Prequalified minimum preheat and interpass (Table 5.11)

Thickness of the thickest part at the point of welding. °F (°C).

| Category | Steels here | Process | 1/8-3/4 in | > 3/4-1-1/2 | > 1-1/2-2-1/2 | > 2-1/2 |
|---|---|---|---|---|---|---|
| A | A36 (not A572) | SMAW with non-low-hydrogen electrodes (E6010 etc.) | 32 (0) | 150 (65) | 225 (110) | 300 (150) |
| B | A36, A572 Gr 42 and 50, A992 | SMAW low-hydrogen, SAW, GMAW, FCAW | 32 (0) | 50 (10) | 150 (65) | 225 (110) |
| C | A572 Gr 60 and 65 | as B | 50 (10) | 150 (65) | 225 (110) | 300 (150) |
| D, E, F, G | A913, A710, A1066 (H8 or H4 electrodes) | as B | 32 °F at all thicknesses (D), or as published | | | |

Sources: 2000 Table 3.2 [C2]; ArcelorMittal's chart "Effective with the release of AWS D1.1
2025" gives A992 (Category B) as 32/50/150/225 °F and the 70 °F rule below 32 °F [C5]; categories
E-G [C6] [S], [C7].

Rules that go with the table [C2]:

- Mixed joint: "the minimum preheat ... shall be the highest of these minimum preheats."
- Below 32 °F base metal: preheat to at least 70 °F and hold it as interpass.
- No welding when the temperature in the immediate vicinity of the weld is below 0 °F.
- A calculated preheat (Annex B) lower than the table requires WPS qualification by test.

### 2.4 Annex B: alternative preheat methods

Annex B is normative in 2025 ("Guideline on Alternative Methods for Determining Preheat") [C1];
the method details below are from the 2000 text (Annex XI) [C2] and AWS's 2025 summary [C8].

| Method | When it applies | How it works |
|---|---|---|
| HAZ hardness control | Fillet welds only; Zone II steels; **"not applicable to quenched and tempered steels"** | CE = C + (Mn+Si)/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15 locates the steel on a C-vs-CE zone chart; a minimum heat input (hence a minimum single-pass fillet size) keeps HAZ under 350 HV, or 400 HV with low-hydrogen. Process factors: SAW 1, SMAW 1.50, GMAW/FCAW 1.25 |
| Hydrogen control | Zone I and III steels, all groove welds, and Q&T steels whose heat input is restricted | Pcm = C + Si/30 + Mn/20 + Cu/20 + Ni/60 + Cr/20 + Mo/15 + V/10 + **5B**; hydrogen level H1 (< 5 ml/100 g), H2 (< 10), H3 (uncontrolled); susceptibility index 12 Pcm + log10 H gives groups A-G; Table XI-2 gives preheat by restraint (low, medium, high) and thickness (< 3/8, 3/8-3/4, 3/4-1-1/2, 1-1/2-3, > 3 in), from < 65 °F to 320 °F |

- Boron counts five times its weight in Pcm. Most Q&T AR plate is boron steel, so Pcm, not CE
  (IIW), is the D1.1 route for it (inference; R34 §4.1 notes CE ignores boron).
- Table XI-1 stops at Pcm < 0.38.
- AWS D14.8M:2009 (identical to ISO/TR 17844:2004) adds CE, CET (EN 1011-2) and CEN methods; AWS
  recommends running all that apply [C8][K2].

### 2.5 A514 and other quenched-and-tempered steels

| Rule | Requirement | Source |
|---|---|---|
| Status | Listed in Table 6.10 (2025): "may be used, provided that WPS qualification ... is performed" with the listed filler and preheat; other filler or temperatures need the Engineer's approval and qualification | [C2] Annex M; [C8] |
| Minimum preheat, qualification | 50 °F (10 °C) to 3/4 in; 125 °F (50 °C) > 3/4-1-1/2; 175 °F (80 °C) > 1-1/2-2-1/2; 225 °F (110 °C) > 2-1/2 | [C2]; same in US Army TB 9-2510-242-40 Table 2 [C4] |
| Maximum preheat and interpass | 400 °F (200 °C) to 1-1/2 in incl.; 450 °F (230 °C) over | [C2][C4] |
| Heat input | Clause 7.7 (2025 title): "restricted in conjunction with the maximum preheat and interpass temperatures", counting simultaneous welding on both sides, "in conformance with the producer's recommendations". No number in the code | [C2][C1] |
| Gouging | Oxygen gouging of Q&T steel not permitted | [C2] |
| Electrodes | Below E100XX-X, except E7018M and E70XXH4R, bake 1 h at 700-800 °F before use on A514, even from sealed cans | [C2] 5.3.2.5 |
| PWHT | "not generally recommended"; may impair weld and HAZ toughness, risk of intergranular HAZ cracking | [C2] 5.8.3; ArcelorMittal A514 sheets agree |
| Weld metal for stress-relieved joints | V max 0.05 % | [C2] |

Producer figures for A514 (mill guides, recommendations, not code):

| Source | Basis | Minimum preheat | Max | Heat input |
|---|---|---|---|---|
| U.S. Steel, *How to Weld "T-1" Steels* (undated, USX era) [M5] | single plate, SMAW/SAW/GMAW/FCAW/GTAW | 50 °F to 1/2 in and > 1/2-1; 150 °F > 1-2; 200 °F > 2 in | 400 °F to 1-1/2, 450 °F above | calculator; example 47 kJ/in for 1/2 in at 300 °F |
| US Army TB 9-2510-242-40 Tables 3 and 4 [C4b] | single plate, by preheat | (code values above) | | max kJ/in for T-1 and Type C: 1/4 in 36 at 70 °F, 24 at 300 °F; 1/2 in 70 at 70 °F, 47 at 300 °F; 3/4 in 121 at 70 °F, 82 at 300 °F; 1 in 208 at 100 °F, 126 at 300 °F; 1-1/2 in 165 at 400 °F. Types B and C lower (1/2 in 47 at 70 °F, 32 at 300 °F) |
| Algoma, Algoma 100 (= A514 Gr S, CSA 100Q/QT) [M6] | combined thickness t1+t2+t3, H4 | low restraint: none to 2.25 in, 120 °F to 2.75, 210 °F to 4.00, 255 °F over; high: none to 1.50, 120 °F to 2.25, 210 °F to 2.75, 300 °F above | not stated | "used cautiously"; electrogas and electroslag "not suitable" |

- Table 3 of the Army bulletin is labelled kJ/m, but its 1/2 in at 300 °F value (47) equals the
  USS calculator's worked example in kJ/in, so the label is a typo (inference).
- Algoma: matching E110XX for structural welds; "In the case of fillet welds, E4918 (E7018)
  electrodes may be used provided that the welds are appropriately sized and electrodes are
  categorized as low hydrogen H4 designation" [M6].

### 2.6 AR plate and Hardox under D1.1: what qualification takes

- No D1.1 table lists them; the code's prequalified preheat does not apply (R34 §4.8; [C8]).
- WPS qualified per Clause 6 "and have the Engineer's approval" [C2] 4.7.3.
- The PQR qualifies "only the specific combination of steels listed in the PQR" [C2] Table 4.7
  (2025 Table 6.9). So one PQR per AR grade, per producer where chemistry differs (inference), per
  mating steel.
- Tests (2000 tables; 2025 Tables 6.2 and 6.4 titles confirmed):

  | Weld | Specimens | Thickness qualified |
  |---|---|---|
  | Fillet, T-test | 1 per position; macroetch 3 faces (single pass at max size, multipass at min size). A CJP groove plate (all-weld-metal tension + 2 side bends) only if the consumables are not prequalified and no WPS with them exists | unlimited |
  | CJP groove, 1/8-3/8 in | 2 reduced-section tension, 2 root bends, 2 face bends | 1/8 in to 2T |
  | CJP groove, 3/8-1 in | 2 tension, 4 side bends | 1/8 in to 2T |
  | CJP groove, 1 in and over | 2 tension, 4 side bends | 1/8 in to unlimited |

- Preheat in the PQR: take it from the mill (SSAB, Algoma, etc.) or calculate it by Annex B
  hydrogen control or D14.8M CET, then record it. Production preheat may not drop below the PQR's
  (2025 Clause 6 changed preheat wording from "should" to "shall" [C6] [S]).

### 2.7 Undermatching and mixed joints

- Matching: any filler in the same group. Undermatching: "Any filler metal listed for a lower
  strength group"; SMAW must be low-hydrogen [C2] 3.3. The 2025 edition revised 5.6.1 and added
  definitions; text not read [C1].
- Mixed groups: filler may match the higher-strength steel, "or (2) that which matches the lower
  strength base metal and produces a low-hydrogen deposit. Preheating shall be in conformance with
  the requirements applicable to the higher strength group" [C2] Table 3.1 note 1.
- For AR to A36, an E70 low-hydrogen filler matches A36 and undermatches the AR plate; that is
  also what SSAB recommends (filler yield at most 500 MPa, 72 ksi) (R34 §4.6).

### 2.8 Low-hydrogen electrode storage (Table 7.1)

2000 values [C2]; the 2025 table keeps its title [C1], values not re-read.

| Electrode | Column A, max hours exposed | Column B (if established by test) |
|---|---|---|
| E70XX (A5.1) | 4 | over 4 to 10 |
| E70XXR, E70XXHZR, E7018M | 9 | |
| E70XX-X (A5.5) | 4 | over 4 to 10 |
| E80XX-X | 2 | over 2 to 10 |
| E90XX-X | 1 | over 1 to 5 |
| E100XX-X, E110XX-X | 1/2 | over 1/2 to 4 |

Holding oven 250 °F minimum; redry A5.1 low-hydrogen at 500-800 °F for 2 h, A5.5 at 700-800 °F
for 1 h [C2]. Lincoln's practice (R33 §3.3): redry E7018 at 650-750 °F for 1 h.

### 2.9 Joint details for plate

- Prequalified CJP and PJP groove details are Figures 5.1 and 5.2; the 2025 edition replaced the
  drawings [C1]. Details not read.
- Minimum fillet sizes (Table 7.7; 2000 Table 5.8 values [C2]): T to 1/4 in, 1/8 in (single
  pass); over 1/4 to 1/2, 3/16 in; over 1/2 to 3/4, 1/4 in; over 3/4, 5/16 in. T is the thinner
  part with low-hydrogen processes, the thicker part otherwise. The purpose is enough heat to avoid
  cracking, not strength.
- Minimum PJP size (Table 5.8 in 2025; 2000 Table 3.4 values [C2]): 1/8-3/16 in 1/16; > 3/16-1/4
  1/8; > 1/4-1/2 3/16; > 1/2-3/4 1/4; > 3/4-1-1/2 5/16; > 1-1/2-2-1/4 3/8; > 2-1/4-6 1/2;
  > 6 in 5/8 in.

## 3. Other AWS codes

| Code | Current edition | Scope | Fits this shop? | What it says about these steels |
|---|---|---|---|---|
| D1.3/D1.3M | 2025, 7th ed., ANSI 2025-08-05 [K4] | structural sheet and strip "equal to or less than 3/16 in [5 mm]", HSS walls < 1/8 in; yield no greater than 80 ksi; arc spot and seam welds; galvanized allowed | only 3/16 in structural sheet | excludes A514 and AR (yield over 80 ksi) |
| AASHTO/AWS D1.5M/D1.5 | 2025, 9th ed. [K5] [S] | highway bridges; Clause 12 fracture control for nonredundant members; 2025 adds unlisted base metals, PWHT, SMAW limits | no | bridges use A709 grades, not A514 by that name; text not read |
| D1.8/D1.8M | 2025 (2021 historical) [K6] [S] | seismic supplement to D1.1 for demand-critical welds | no | |
| D14.0/D14.0M | 2024, 1st ed., ANSI 2023-10-03 [K1] | machinery and equipment: cranes; earthmoving, construction, agricultural and ground-based material handling incl. conveyors; presses; other machinery by agreement. Carbon, low-alloy and alloy steels | **yes, best fit** for screens, feeders, conveyors, crusher frames | qualification by Method I prototype, II standard tests, III prequalified (Table 8.1 weldability classification, Table 8.4 preheat). Table contents not read |
| D14.1, D14.3, D14.4, D14.5 | replaced by D14.0 [K1]; AWS's committee page still lists D14.3:2019 and D14.4:2019 as published and D14.1 as historical [K2] | | cite D14.0 for new work | |
| D14.6/D14.6M | 2024, 5th ed., ANSI 2024-05-23 [K3] | rotating elements: "crushers, fans, impellers ... gears, sheaves, drive trains ... flywheels, power transmission shafts" | yes, for crusher rotors and shafts | "no limitation is intended on the use of any base metal ... capable of being qualified"; qualification by B2.1 with exceptions |
| D14.8M | 2009 = ISO/TR 17844:2004 [K2] | cold-crack avoidance methods | reference | CE, CET, CEN and Annex B methods side by side |
| B2.1/B2.1M | 2026, 8th ed., ANSI 2025-12-15 [K7] | general procedure and performance qualification; base metals by M-number (Annex C) | yes, where no structural code is named | M-numbers not read |
| A2.4 | 2020 (R33) | welding symbols | yes | |
| A3.0M/A3.0 | not verified | terms and definitions | yes | |
| QC1 | 2016 with AMD1 [K8] [S] | AWS Certified Welding Inspector | for the inspector | |

## 4. Filler metal specifications and mapping

Editions from the AWS A5 committee page [F1].

| Spec | Edition | Classes used here | Use |
|---|---|---|---|
| A5.1/A5.1M | 2026 | E7018, E7018-1, E7018M, E7018 H4R | A36, A572-50; undermatch on AR, Hardox, A514 fillets |
| A5.5/A5.5M | 2026 | E8018-C3; E10018-M; E11018-M | E11018-M matches A514 to 2-1/2 in; E10018-M over |
| A5.18/A5.18M | 2025 | ER70S-6, ER70S-3; E70C-6M (metal-cored) | A36, A572-50; AR (solid wire meets 5 ml/100 g) |
| A5.20/A5.20M | 2025 | E71T-1C/1M, E70T-1, E71T-8 | A36, A572-50; on AR only H4 wires |
| A5.36/A5.36M | 2016, **withdrawn** | open classification | gone from D1.1:2025; CSA W48:23 keeps it in Canada [F2] |
| A5.28/A5.28M | 2026 | ER100S-1, ER110S-1 | A514 matching (GMAW) |
| A5.29/A5.29M | 2026 | E10XT/E11XT | A514 matching (FCAW) |
| A5.17/A5.17M | 2025 | F7A2-EM12K | A36, A572 (SAW) |
| A5.23/A5.23M | 2021 | F10/F11 low-alloy | A514 (SAW) |
| A5.4/A5.4M | 2012 (R2022) | E307, E309L | AR and Hardox without preheat; buffer under hardfacing |
| A5.9/A5.9M | 2022 | ER307, ER309L(Si) | same, GMAW/GTAW |
| A4.3 | 2025 | H2, H4, H8, H16 | HX = at most X ml diffusible hydrogen per 100 g deposit [F3] [S]; optional test in A5.1 and A5.5 [F2] |

| Base metal or pair | Matching | Undermatching or alternative | Hydrogen | Sources |
|---|---|---|---|---|
| A36, A572-50 | E7018, ER70S-6, E71T-1, F7 SAW | E6010 on A36 Group I only, Category A preheat | any designator under Category B | [C2] |
| A514 | E11018-M, ER110S-1, E11XT, F11 (E100 over 2-1/2 in) | E7018 H4R or E7018M for sized fillets (no baking) | H4 (Algoma) | [C2][M6] |
| AR235 | E9018/E10018, ER90S-X, E9XT-X (SSAB) | E7018 H4R, ER70S-6 ("lower strength electrodes are recommended") | low-hydrogen | R34 §4.6 |
| AR400-AR500, Hardox | not wanted | E7018 H4R, ER70S-6, H4 metal-cored or FCAW (filler yield ≤ 72 ksi); E307 first, E309 second, no preheat | ≤ 5 ml/100 g (SSAB); H8 accepted by Algoma with its table | R34 §4.6; [M6] |
| AR or Hardox to A36/A572 | E70 low-hydrogen (matches the A36 side) | 307/309 | as for the AR side | [C2] note 1; SSAB |
| A514 to A36/A572 | E70 low-hydrogen (matches lower side) | E11018-M | H4 or bake | [C2] note 1 |

## 5. Equivalent codes for reading anywhere

| Code | Edition | What it does | These steels |
|---|---|---|---|
| ASME BPVC Section IX | 2025 | P-numbers (QW/QB-422) for procedure qualification | SA-36 P-No. 1 Group 1 [S]; A572 Gr 50 P-No. 1 (group not verified); SA-514 P-No. 11B by grade (inference, not verified); AR plate and Hardox **unassigned**, qualified to themselves only (QW-424.1) [I1] [S] |
| ISO/TR 15608 | 2017 (bands read from 2013 sample) [I2] | material groups for ISO procedure qualification | A36 1.1 (ReH ≤ 275 MPa); A572-50 1.2 (275-360); A514 3.1 (Q&T, 360-690; highest thickness-dependent yield sets the subgroup); Q&T AR and Hardox group 3, subgroup undecidable because no yield is specified (inference); AR235 (C 0.40 %) likely 11.2 (0.35 < C ≤ 0.5) (inference) |
| ISO 15614-1 | 2017 + Amd 1:2019 | procedure qualification test (WPQR); level 1 (ASME-like) and level 2 | hardness limits not verified this session |
| ISO 3834 | part 2:2021 | quality requirements for fusion welding (2 comprehensive, 3 standard, 4 elementary) | R33 |
| EN 1011-2 | 2001 + A1:2003 | Annex C method B: CET = C + (Mn+Mo)/10 + (Cr+Cu)/20 + Ni/40; Tp = 697 CET + 160 tanh(d/35) + 62 HD^0.35 + (53 CET - 32) Q - 328 (°C) | valid CET 0.2-0.5, d 10-90 mm, HD 1-20, Q 0.5-4.0 kJ/mm, **C 0.05-0.32 %**, B ≤ 0.005 % [I3] [S]: covers Hardox and A514, not AR200/AR235 (C 0.40 %) (inference). Single-plate thickness, as SSAB uses |
| CSA W59 | W59:24, 11th ed. (W59-18 withdrawn) | Canadian equivalent of D1.1; H8 or lower for steels outside its Table 5.2 column 2 [F2] | Algoma calls A514 Gr S "700 QT under CSA W59" [M6] |
| CSA W47.1 | 2025, 8th ed. [I4] [S] | company certification (CWB) | |
| CSA W48 | 2023 | filler certification by reference to AWS A5 and ISO 14341 | keeps A5.36 [F2] |
| AS/NZS 1554.1 | 2014 + Amd 2:2017 [I5] [S] | structural welding, GP and SP weld categories | |
| AS/NZS 1554.4 | 2014 (status not confirmed) [I5] [S] | welding of high-strength Q&T steels (to 800 MPa yield in 1995 ed.) | the one code written for A514-class plate |

## 6. Compiled tables

### 6.1 By base metal and thickness band

Minimum preheat and interpass. "D1.1" values are code requirements (prequalified, or for A514 the
qualification-test minimum); mill values are recommendations. SSAB and USS use single-plate
thickness; Algoma uses combined thickness, mapped here to a T-joint of three equal plates
(combined = 3t, inference). Not directly comparable across those bases.

| Steel | Band (in) | D1.1 | Mill guide | Max interpass | Heat input | Filler | Code status |
|---|---|---|---|---|---|---|---|
| A36 | to 3/4 | 32 °F (Cat B); Cat A 32 | not needed | none in code | none in code | E7018, ER70S-6, E71T-1; E6010 (Cat A) | prequalified, Group I |
| A36 | 3/4-1-1/2 | 50 °F (Cat B); Cat A 150 | | | | E70 low-H | prequalified, Group II [S] |
| A36 | 1-1/2-2-1/2 | 150 °F; Cat A 225 | | | | E70 low-H | prequalified |
| A36 | > 2-1/2 | 225 °F; Cat A 300 | | | | E70 low-H | prequalified |
| A572-50 | to 3/4 / 3/4-1-1/2 / 1-1/2-2-1/2 / > 2-1/2 | 32 / 50 / 150 / 225 °F | not needed | none | none | E70 low-H | prequalified, Group II |
| A514 | to 3/4 | 50 °F (qualification) | USS 50 °F; Algoma 100: none (low restraint) | 400 °F | 1/4 in 36, 1/2 in 70 kJ/in max at 70 °F (T-1) | E11018-M, ER110S-1; E7018 H4R for fillets | qualify by test |
| A514 | 3/4-1-1/2 | 125 °F | USS 50 °F to 1 in, 150 °F over; Algoma 120-255 °F | 400 °F | 3/4 in 121, 1 in 208 (100 °F) kJ/in | as above | qualify |
| A514 | 1-1/2-2-1/2 | 175 °F | USS 150 °F to 2 in, 200 °F over; Algoma 255 °F | 450 °F | 1-1/2 in 165 kJ/in at 400 °F | as above | qualify |
| A514 | > 2-1/2 | 225 °F | USS 200 °F; Algoma 255 °F (to 2.75 in) | 450 °F | producer | E10018-M, ER100S-1 | qualify |
| AR235 (SSAB) | to 3/4 | not listed | 300 °F to 1/2 in; 400 °F over | not stated | not stated; slow cool; 1100 °F PWHT suggested | E70 low-H (lower strength recommended) | qualify |
| AR235 | 3/4-1 | not listed | 400 °F (max thickness 1.00 in) | | | | qualify |
| AR400 (SSAB AR400F; Algoma AlgoTuf 400F) | to 3/4 | not listed | SSAB 60 °F; Algoma none (low) / 120 °F (high) | not stated (Nucor NUHEAT 400 °F, CMC 400 °F heating limit, R34) | not stated | E7018 H4R, ER70S-6; 307/309 | qualify |
| AR400 | 3/4-1-1/2 | not listed | SSAB 210 °F to 1.25 in, 300 °F over; Algoma 255 / 300 °F | | | | qualify |
| AR400 | 1-1/2-2-1/2 | not listed | SSAB 300 °F to 2.00 in; Algoma 255 / 300 °F | | | | qualify |
| AR400 | > 2-1/2 | not listed | SSAB not made; Algoma 255 / 300 °F (to 2.75 in) | | | | qualify |
| AR450 (AlgoTuf 450F) | to 3/4 | not listed | none to 1/2 in; 210 °F (low) / 255 °F (high) to 3/4 | not stated | | E7018 H4R/H8, ER70S-6; 307/309 | qualify |
| AR450 | 3/4-1-1/2 / 1-1/2-2-1/2 | not listed | 300 °F (low); 300-350 °F (high) | | | | qualify |
| AR500 (AlgoTuf 500F, to 1.25 in) | to 3/4 | not listed | 120-255 °F (low); 255-400 °F (high) | not stated | | E7018 H4R; 307/309 | qualify |
| AR500 | 3/4-1-1/4 | not listed | 300 °F (low) / 400 °F (high) | | | | qualify |
| Hardox 400 | to 3/4 | not listed | none (to 20 mm) | 437 °F (225 °C) | max about 25 kJ/in at 0.39 in, 51 at 0.79 in, 63.5 from about 1.18 in (SSAB chart, all Hardox) | filler yield ≤ 72 ksi, H ≤ 5; 307 first, 309 second | qualify |
| Hardox 400 | 3/4-1-1/2 | not listed | none to 0.79 in; 167 °F over | 437 °F | as above | | qualify |
| Hardox 400 | 1-1/2-2-1/2 | not listed | 167 °F to 1.77; 212 °F to 1.97; 347 °F over | 437 °F | | | qualify |
| Hardox 400 | > 2-1/2 | not listed | 347 °F to 3.15; 392 °F to 3.94 in | 437 °F | | | qualify |
| Hardox 450 | to 3/4 / 3/4-1-1/2 / 1-1/2-2-1/2 / > 2-1/2 | not listed | none / none to 0.98 then 257 °F / 257 °F to 1.57 then 302 °F / 302 °F | 437 °F | as Hardox 400 | as Hardox 400 | qualify |
| Hardox 500 | to 3/4 / 3/4-1-1/2 / 1-1/2-2-1/2 / > 2-1/2 | not listed | none to 0.51 then 347 °F / 347 °F to 1.18 then 392 °F / 392 °F / 392 °F to 4.06 in | 437 °F | as Hardox 400 | as Hardox 400 | qualify |

Sources: D1.1 [C2][C5]; A514 [C2][C4][C4b][M5][M6]; SSAB AR235/AR400F and the
Hardox heat-input chart R34 §4.2, §4.5; Hardox preheat SSAB web table read again today [M1];
Algoma [M6]. SSAB's Hardox figures hold at 1.7 kJ/mm (43.2 kJ/in) and above; at 1.0-1.69 kJ/mm add
25 °C (45 °F); above 25 mm in double-V joints shift the root about 5 mm off centre (R34 §4.2).
Algoma figures assume SMAW with E7018 at 68 °F ambient; "Preheat temperatures can be reduced by
50°F (28°C) for the GMAW process" [M6].

### 6.2 Dissimilar joints

| Joint | Preheat | Max interpass | Filler | Code route | Sources |
|---|---|---|---|---|---|
| A514 to A36 or A572-50 | higher of A514 (50/125/175/225 °F) and Category B (32/50/150/225 °F), each at its own thickness | A514's 400/450 °F | E70 low-H matching the A36/A572 side, or E11018-M | qualify; PQR with A514 to a Group I steel covers A514 to any Group I steel | [C2] 3.5.1, Table 3.1 note 1, Table 4.7 |
| AR or Hardox to A36 or A572-50 | higher of the AR mill figure and D1.1 Category B, each at its own thickness (SSAB: "the plate requiring the highest preheating temperature determines") | AR producer's (Hardox 437 °F) | E70 low-H, H ≤ 5 for Hardox; or 307/309 with no preheat (not Hardox 600 or Extreme) | qualify; only the combination tested | R34 §4.4; [C2] |
| AR235 to A36 | 300-400 °F (AR235 governs) | not stated | E70 low-H acceptable | qualify | R34 §4.6 |

Worked examples (R34 §4.4): 1/2 in Hardox 400 liner on 1 in A36, 50 °F (A36 governs); 1 in Hardox
500 to 1 in A36, 347 °F; 2 in Hardox 450 to 2 in A36, 302 °F; 3/4 in AR235 to 3/4 in A36, 400 °F.
Added here: 1 in A514 to 1 in A36, 125 °F (A514's qualification minimum governs; A36 needs 50 °F),
not above 400 °F.

## 7. What this means for the shop

1. Name the code on every drawing. Structural frames in A36/A572: "Weld per AWS D1.1/D1.1M:2025".
   Machinery, screens, feeders, crusher frames: consider "AWS D14.0/D14.0M:2024". Rotating crusher
   parts: D14.6. Not "D1.0".
2. Write prequalified WPSs for A36 and A572-50 (Category B, E7018 / ER70S-6 / E71T-1).
3. Qualify, by test, one WPS per AR grade (and per producer if chemistry differs) per mating steel,
   fillet T-test macroetch first. Record the mill's preheat, H4/H5 filler, the max interpass (437 °F
   for Hardox) and the heat-input range.
4. Qualify A514 WPSs with E11018-M for groove welds and, separately, E7018 H4R for fillets; never
   exceed 400 °F (to 1-1/2 in) or 450 °F interpass; take heat input from the mill table.
5. Buy E7018 H4R (no extra baking on A514 and good for AR), and keep a holding oven at 250 °F
   minimum.

## Not found or unverified

- The 2025 rows of Tables 5.6, 5.7, 5.11, 6.10, 7.1 and 7.7 were not read; values come from the
  2000 edition (public under incorporation by reference) and the ArcelorMittal 2025-edition chart.
  The 2025 Clause 1.4 limitation text was not read.
- The reason D1.1 splits A36 at 3/4 in between Groups I and II, and the edition that introduced it.
- D14.0 Table 8.1 (weldability classification) and 8.4 (preheat) contents; whether D14.0 or D14.3
  lists A514 or AR plate; D14.3 Table 7.1/7.3 contents.
- ASME IX QW/QB-422 rows for A572 and SA-514 (P-11B group numbers); B2.1 M-numbers.
- ISO 15614-1 HAZ hardness limits; ISO/TR 15608:2017's own table (2013 bands used).
- AWS A3.0 current edition; QC1 newer than 2016-AMD1.
- D1.5:2025 and D1.8:2025 texts (publisher summaries only).
- A primary Lincoln or ESAB AR-plate filler guide (search found only general selection guides).
- The download URL of the U.S. Steel "T-1" booklet (a scanned copy was used; its values agree with
  the Army bulletin and D1.1 maximums).
- No separate AWS withdrawal notice for D1.0 (superseded by the 1972 merger per the D1.1 foreword).

## Sources

All read 2026-12-04.

- [C1] AWS, *D1.1/D1.1M:2025-AMD1 Structural Welding Code—Steel*, free preview (cover, foreword,
  summary of changes, amendment, contents, list of tables, clause 1.1). ANSI 2025-03-19; Amendment
  2026-01-12; second printing February 2026.
  https://pubs.aws.org/Download_PDFS/D1.1-D1.1M-2025-AMD1_PV.pdf ; AWS product page
  https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/
- [C2] AWS, *D1.1:2000 Structural Welding Code—Steel*, 17th ed., full text as incorporated by
  reference (Table 3.1, 3.2, 3.4, 4.2, 4.4, 4.7, 5.1, 5.8; clauses 1.1.1, 3.3, 3.5, 4.7, 5.3.2,
  5.7, 5.8.3, 5.12; Annex M; Annex XI). Superseded edition, used for values the 2025 preview does not
  show. https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf
- [C3] AWS, *D1.1/D1.1M:2020* list of tables (IHS copy, 2020-01-31).
  unofficial copy of AWS D1.1/D1.1M:2020 (list of tables), read but not linked
- [C4] US Army, TB 9-2510-242-40, Table 2 "Suggested Preheat and Interpass Temperatures for ASTM
  A514 Steels" (undated) [S: tpub mirror].
  https://miscpartsmanuals1.tpub.com/TB-9-2510-242-40/TB-9-2510-242-400062.htm
- [C4b] Same, Tables 3 and 4 heat input for T-1 steels.
  https://miscpartsmanuals1.tpub.com/TB-9-2510-242-40/TB-9-2510-242-400063.htm
- [C5] ArcelorMittal, *A913: Welding Made Easier*, "Effective with the release of AWS D1.1 2025"
  (PDF modified 2024-08-27).
  https://amiresources.arcelormittal.com/strapidata/uploads/A913_Welding_Preheats_aa7d635685.pdf
- [C6] clause5.io, *AWS D1.1:2025 Changes* [S]. https://clause5.io/welding/aws-d1-1-2025-changes/
- [C7] AWS *Welding Digest*, June 2025, "AWS D1.1 2025 Introduces a New Grade of Structural Steel for
  Prequalified Welding". https://www.aws.org/magazines-and-media/welding-digest/wd-june-2025-d11-new-grade/
- [C8] R. E. Shaw Jr., AWS *Welding Digest*, June 2025, "Alternative Methods for Determining Preheat
  and Interpass Temperatures".
  https://www.aws.org/magazines-and-media/welding-digest/wd-june-2025-preheat-and-interpass/
- [H1] Library catalog record for D1.1-72 [S]. https://folio.caval.edu.au/Record/c000169461/Description
- [K1] AWS, *D14.0/D14.0M:2024 Machinery and Equipment Welding Specification*, preview (ANSI
  2023-10-03). https://pubs.aws.org/Download_PDFS/D14.0-D14.0M-2024_PV.pdf ; also AWS *Welding Digest*
  July 2024. https://www.aws.org/magazines-and-media/welding-digest/wd-jul-24-up-close-with-the-aws-d14-committee
- [K2] AWS, D14 Committee page (published documents list).
  https://www.aws.org/about/get-involved/committees/d14-committee-on-machinery-and-equipment/
- [K3] AWS, *D14.6/D14.6M:2024*, preview (ANSI 2024-05-23).
  https://pubs.aws.org/Download_PDFS/D14.6-D14.6M-2024_PV.pdf
- [K4] AWS, *D1.3/D1.3M:2025*, preview (ANSI 2025-08-05).
  https://pubs.aws.org/Download_PDFS/D1.3-D1.3M-2025-PV.pdf
- [K5] AASHTO Journal and AWS store, D1.5M/D1.5:2025 [S].
  https://aashtojournal.transportation.org/new-joint-bridge-welding-code-edition-published/ ;
  https://pubs.aws.org/p/2269/aashtoaws-d15md152025-bridge-welding-code
- [K6] ANSI store, D1.8/D1.8M:2025 [S]. https://webstore.ansi.org/standards/aws/awsd18m2025
- [K7] AWS, *B2.1/B2.1M:2026*, preview (ANSI 2025-12-15).
  https://pubs.aws.org/Download_PDFS/B2.1-B2.1M-2026-Final%20Print_PV.pdf
- [K8] AWS store, QC1:2016-AMD1 [S].
  https://pubs.aws.org/p/1921/qc12016-amd1-standard-for-aws-certification-of-welding-inspectors
- [F1] AWS, A5 Committee on Filler Metals (published and historical documents).
  https://www.aws.org/standards/committee/a5-committee-on-filler-metals-and-allied-materials
- [F2] CWB, *CSA W48-23 Changes Summary* (2024-04-10). https://www.cwbgroup.org/document/290
- [F3] Lincoln Electric, "Added Low Hydrogen Designators" [S: search summary].
  https://prodcd.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Process-and-Theory/Added-Low-Hydrogen-Designators
- [M1] SSAB, *Recommended interpass/preheating temperature* (web table, undated).
  https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- [M2] SSAB, *Welding of Hardox*, 103-EN V4 2026 (via R34 [P2]).
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf
- [M3] AWS-hosted "1.2 Limitations" extract (undated) and AWS forum commentary [S].
  https://app.aws.org/mwf/attachments/30/59330/Limitations.pdf
- [M4] AWS forum and eng-tips threads on A36 Groups I and II [S].
  https://app.aws.org/forum/topic_show.pl?tid=30697 ;
  https://www.eng-tips.com/threads/e60-vs-e70-welding-electrodes.434181/
- [M5] U.S. Steel (USX), *How to Weld "T-1" Steels*, undated booklet, p. 16 "Suggested Minimum
  Preheat or Interpass Temperature" (scanned copy fetched by the A514 agent this session; URL not
  recorded).
- [M6] Algoma Steel, *Heat-Treated Steel Plate* brochure (PDF created 2025-09-16), pp. 8, 12, 14, 16.
  https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- [I1] clause5.io, *ASME IX P-Numbers* (cites Section IX:2025) [S].
  https://clause5.io/welding/asme-ix-p-numbers/
- [I2] ISO/TR 15608:2013 sample (Table 1), iTeh.
  https://cdn.standards.iteh.ai/samples/57925/85908f659cc64118a81bc2253ec6f2c3/ISO-TR-15608-2013.pdf ;
  2017 catalog https://standards.iteh.ai/catalog/standards/iso/586d8831-2332-4fc8-9d74-820bfb682c96/iso-tr-15608-2017
- [I3] Dillinger, welding calculator help (EN 1011-2 method B and validity) [S].
  https://service.dillinger.de/d/en/e-service/tools/welding/help/embed_index.shtml
- [I4] ANSI store, CSA W59:24 and W47.1:2025 [S]. https://webstore.ansi.org/standards/csa/csaw592024 ;
  https://webstore.ansi.org/standards/csa/csaw472025
- [I5] Standards Australia store and NZ codehub, AS/NZS 1554.1 and 1554.4 [S].
  https://store.standards.org.au/product/as-nzs-1554-1-2014-amd-2-2017 ;
  https://codehub.building.govt.nz/home/resources/1554-42014asnzs
- R33 and R34 files cited by section: /home/user/claude-code-skills/research/runs/2026-12-04-R33-forming-and-welding.md,
  2026-12-04-R33-welding-and-materials.md, 2026-12-04-R34-fabrication-engineering.md.
