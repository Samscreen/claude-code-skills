# Verification: R35 WPS template (2026-12-04)

Research for a small US fabricator's engineering team on a blank D1.1-style welding procedure specification with notes, and two examples marked as not qualified. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). It extends R34. The company's own choices are kept
privately. Links to unofficial copies of standards were removed before filing: where a figure was
read from one, the text says so and names the standard, which is sold by its publisher. The data
file the text names is merged, with the other R35 files' data, into
`2026-12-04-R35-plate-and-welding-data.jsonl` (its first key, `dataset`, names the file each row
came from; each row keeps its own keys). The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| D1.1 qualifies steels it doesn't list by procedure test (clause 6.9, "Unlisted Steels Qualified by PQR"), and lists A514 among base metals requiring qualification (Table 6.10) | verified in the contents | as above |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Welding procedure specification: template and two examples

A blank WPS in the layout of AWS D1.1 Annex E, Form E-1, with a note on every field, followed by
two filled examples. Written 2026-12-04. The fields follow the D1.1:2000 sample form, the newest
publicly readable text. The current edition is D1.1/D1.1M:2025, so check the form and clause
numbers against it before use. Evidence for every number is in `welding-practice.md` beside this
file, and in `welding-practice.jsonl`.

**Both examples are for illustration only. They are not qualified, not approved, and not for
production.** A real WPS needs the shop's own machines, wire and gas, and, for Example 2, a
passing PQR.

---

## Part A: blank WPS with field notes

### A1. Header

| Field | Entry | Note |
|---|---|---|
| WPS number | | One number per procedure; never reuse a number for a changed procedure. Raise the revision instead |
| Revision, date, by | | Every change to an essential variable (D1.1:2000 Table 4.5) needs a new or revised WPS, and for a qualified WPS a new PQR |
| Company | | The organization that qualified it. A PQR is not transferable to another company |
| Authorized by, date | | Signer accountable for the WPS (often the CWI or the engineer) |
| Code | | e.g. "AWS D1.1/D1.1M:2025", "AWS D14.x", or "shop procedure, no code". This decides which rules apply |
| Status | Prequalified / Qualified by test | Prequalified needs listed base metals, a prequalified process (SMAW, SAW, GMAW but not GMAW-S, FCAW), a prequalified joint, the code preheat and the code limits (D1.1:2000 3.1-3.7) |
| Supporting PQR number(s) | | "Prequalified" if none. Several PQRs may support one WPS |

### A2. Process

| Field | Entry | Note |
|---|---|---|
| Welding process(es) | | SMAW, GMAW, FCAW-G, FCAW-S, SAW or GTAW. Metal-cored wire is GMAW. GMAW-S counts as a separate process for qualification (D1.1:2000 Table 4.10) |
| Type | Manual / Semi-automatic / Machine / Automatic | Machine or automatic welding needs welding-operator qualification |
| Transfer mode (GMAW) | Short-circuit / Globular / Spray / Pulsed | Changing it is an essential variable (Table 4.5, item 14). GMAW-S is never prequalified |
| Waveform or program | | For pulsed or synergic machines: the power-source model and program number. Heat input is then by instantaneous energy or power (ISO/TR 18491 method B or C) |

### A3. Joint design

| Field | Entry | Note |
|---|---|---|
| Joint type | Butt / T / Corner / Lap / Edge | T and corner joints in thick plate carry a lamellar-tearing risk (TWI) |
| Weld type | CJP groove / PJP groove / Fillet / Plug | No plug or slot welds in Q&T steel (D1.1:2000 2.5.6) |
| Prequalified detail designation | | e.g. TC-U4b, B-U2. Only for a prequalified WPS |
| Single or double weld | | |
| Backing: yes or no; material | | Omitting backing that the PQR used is an essential variable |
| Root opening; root face; groove angle; radius (J or U) | | Tolerances of the prequalified detail. Hardox: root gap at most 3 mm (1/8 in) (SSAB) |
| Back gouging: yes or no; method | | Arc-air or grinding. **No oxygen gouging on Q&T steel** (A514, AR400 to AR500, Hardox) (D1.1:2000 5.7) |
| Fillet size range | | Minimum size by thickness (D1.1:2000 Table 5.8: 3/16 in for over 1/4 to 1/2 in; 1/4 in for over 1/2 to 3/4 in; 5/16 in over 3/4 in, thinner part, low-hydrogen). Maximum single-pass size by position and process (Table 3.7) |
| Sketch | | Show the joint, the pass sequence and dimensions |

### A4. Position

| Field | Entry | Note |
|---|---|---|
| Position of groove; position of fillet | 1G-4G; 1F-4F | The test position qualifies production positions (Table 4.1 for WPS; Table 4.8 for welders) |
| Vertical progression | Up / Down | A change is an essential variable |

### A5. Base metals

| Field | Entry | Note |
|---|---|---|
| Material specification, grade (member 1) | | Spec, grade and edition. For AR plate write the brand and producer (e.g. "SSAB AR400F", "Algoma AlgoTuf 400F"): the preheat table follows the brand |
| Material specification, grade (member 2) | | A change of base metal or combination is an essential variable (Table 4.5, item 30) |
| D1.1 group, preheat category | | e.g. A36 and A572-50: Group I or II, Category B. A514: code-approved, qualification required (Annex M in 2000; Table 6.9 in 2020 per [S]). AR: unlisted |
| Thickness range: groove; fillet | | Qualified range from the PQR thickness (Table 4.2: 1/8 in to 2T; unlimited if tested at 1 in or more) |
| Carbon equivalent (CET or CEV) from the mill certificate | | Optional, but needed for preheat by chemistry (D1.1 Annex B or XI; AWS D14.8M; SSAB WeldCalc; EN 1011-2) |

### A6. Filler metals

| Field | Entry | Note |
|---|---|---|
| AWS specification | | A5.1, A5.5, A5.18, A5.20, A5.28, A5.29, A5.17, A5.23, A5.4 or A5.9 |
| AWS classification | | Include the hydrogen designator (H4, H8, H16). An increase in strength, or any other classification change, is essential (Table 4.5, items 1 and 3); **a decrease in strength is not** (note 2) |
| Brand and product (informational) | | Not a code variable, but record it: parameters and hydrogen class differ by product |
| Diameter | | An increase is essential for SMAW, GMAW and FCAW (item 10) |
| Diffusible hydrogen limit | | e.g. "at most 5 ml/100 g" (SSAB for Hardox) or "H4" (Algoma for A514-class fillets) |
| Storage and baking | | Oven temperature, exposure limit (D1.1:2000 Table 5.1), and rebake temperature and count. A514: electrodes below E100 (except E7018M and E70XXH4R) baked 1 h at 700-800 °F before use (5.3.2.5) |
| Flux (SAW): class, new or recycled, drying | | Flux-electrode classification change is essential |

### A7. Shielding

| Field | Entry | Note |
|---|---|---|
| Gas composition | | e.g. "75 % Ar / 25 % CO₂". A change in nominal composition is essential (item 19). Spray transfer needs at most 18 % CO₂ (Lincoln). For a prequalified GMAW WPS, check D1.1:2020 Table 5.7 (not read this session) |
| Gas flow rate | cfh | A change beyond +25 % / -10 % (GMAW) is essential (item 20). SSAB rule of thumb: l/min ≈ nozzle ID in mm |
| Dew point | | Welding grade, -40 °F or lower (D1.1:2000 5.3.1.3) |
| Gas cup or nozzle size | | |

### A8. Electrical characteristics

| Field | Entry | Note |
|---|---|---|
| Current and polarity | AC / DCEP / DCEN / Pulsed | FCAW-S E71T-8 runs DCEN; GMAW, FCAW-G and MCAW run DCEP |
| Power source and program | | Needed for waveform-controlled welding |
| Tungsten type and size (GTAW) | | Change of type (AWS A5.12) is essential |

### A9. Technique

| Field | Entry | Note |
|---|---|---|
| Stringer or weave | | Weave raises heat input. Use stringers on A514 and AR plate (SSAB: lowest practical heat input) |
| Single or multi-pass (per side) | | A change of more than 25 % in the number of groove passes is essential (item 27), in proportion to groove area (note 6) |
| Number of electrodes; spacing; angle | | SAW and multi-wire |
| Contact tip to work distance (CTWD) | in | Lincoln: 3/8-1/2 in for GMAW-S; 5/8-1 in for spray and pulse; 3/4-1-1/4 in for FCAW-S |
| Travel and work angles | | |
| Peening | Not used / intermediate layers only | Never on the root or cap layer, or on base metal at the weld edges (D1.1:2000 5.27) |
| Interpass cleaning | | Slag removal, wire brush, grinding |
| Tack welds | | Same preheat as the weld. Hardox: at least 2 in (50 mm) long (SSAB) |
| Start and stop rules | | Hardox: 2-4 in from corners; run-off tabs at edges (SSAB) |
| Sequence and distortion control | | Back-step, skip, balanced sequence, presetting |

### A10. Preheat and interpass

| Field | Entry | Note |
|---|---|---|
| Minimum preheat | °F | Highest requirement of the two base metals at the thickness being welded (D1.1:2000 5.6; SSAB; JFE). State the basis: code table, producer's single-plate or combined-thickness table, or chemistry. A decrease of more than 25 °F from the PQR is essential |
| Minimum interpass | °F | Usually equal to the minimum preheat |
| Maximum interpass | °F | A514: 400 °F to 1-1/2 in, 450 °F above (D1.1 Annex M). Hardox: 437 °F. NA AR mills: 400 °F |
| Where and how measured | | At least the thickest part's thickness, but not less than 3 in, all directions (D1.1:2000 5.6). Hardox: 3 in each side. Wait 2 min per inch when heating and reading on the same side (SSAB; ISO 13916). Instrument: crayon, contact thermometer or IR (state which) |
| Ambient and humidity adjustment | | D1.1: steel below 32 °F is heated to at least 70 °F. SSAB: +25 °C (45 °F) below 41 °F or in high humidity |

### A11. Postweld

| Field | Entry | Note |
|---|---|---|
| PWHT temperature and time | None / °F, h | Addition or deletion is essential. **None on Q&T AR or Hardox** (except Hardox HiTuf); avoid on A514. AR200 and AR235: 1100 °F suggested by SSAB |
| Cooling | Air / slow | Q&T: air cool; "slow cooling is not desirable" (D1.1 commentary). As-rolled AR235: slow cool (SSAB) |
| Inspection | VT, MT, UT; hold time | A514 acceptance after 48 h (D1.1:2000 Table 6.1); same for AR and Hardox (inference) |

### A12. Welding procedure table (one line per pass or layer)

| Pass or layer | Process | Filler class | Diameter (in) | Current and polarity | Amps or WFS (in/min) | Volts | Travel (in/min) | Arc energy (kJ/in) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

Notes for the table:

- Amps and wire feed speed outside ±10 %, volts outside ±7 % (GMAW, FCAW, SAW), and travel
  outside the Table 4.5 limit are essential variables.
- Arc energy = A × V × 60 / (travel × 1000), with no efficiency factor (D1.1). For pulsed
  welding use IE / L or IP × 60 / travel.
- To compare with an SSAB or EN limit, multiply by k (0.8 GMAW, FCAW and SMAW; 1.0 SAW; 0.6
  GTAW).

---

## Part B, Example 1 (example only, not qualified): prequalified FCAW-G fillet, A572 Grade 50 to A36, 1/2 in

### B1. Header and process

| Field | Entry | Source and note |
|---|---|---|
| WPS number, revision | EX-1 rev 0 (example only) | |
| Code | AWS D1.1/D1.1M (verify against the 2025 edition) | |
| Status | **Prequalified** (intended; confirm against the current edition) | A36 and A572-50 are listed base metals; FCAW is a prequalified process (D1.1:2000 3.2.1, Table 3.1) |
| Supporting PQR | None (prequalified) | |
| Process, type | FCAW-G, semi-automatic | |

### B2. Joint, position and base metals

| Field | Entry | Source and note |
|---|---|---|
| Joint | T-joint, fillet weld, both sides as drawn; no backing; no gouging | Fillet welds need no prequalified groove detail |
| Fillet size | 5/16 in, single pass | At least the 3/16 in minimum for over 1/4 to 1/2 in (D1.1:2000 Table 5.8). Within the GMAW and FCAW single-pass horizontal maximum of 3/8 in (Table 3.7, scanned [read approximately]) |
| Position | 2F (horizontal) and 1F | |
| Base metal 1 | ASTM A572 Grade 50, 1/2 in | Category B preheat |
| Base metal 2 | ASTM A36, 1/2 in | Category B preheat |

### B3. Filler, shielding and electrical

| Field | Entry | Source and note |
|---|---|---|
| Filler | AWS A5.20 E71T-1M-H8 (e.g. Lincoln UltraCore 71A75 Dual or 71A85), 0.045 in | E70 class matches both members. H8 is acceptable for Category B steels |
| Shielding gas | 75 % Ar / 25 % CO₂, 40-50 cfh | The gas of the -1M classification. Lincoln flow 40-50 cfh |
| Current | DCEP, constant voltage | |
| CTWD | 1 in | Lincoln typical procedures |

### B4. Parameters

| Field | Entry | Source and note |
|---|---|---|
| Wire feed speed | 450-500 in/min | Lincoln 71A75 Dual, 0.045 in, flat and horizontal |
| Amps (approx.) | 225-245 A | same |
| Volts | 25-31 V | same |
| Travel speed | 12-16 in/min | **Not from a source**: set by trial to give the 5/16 in leg, then record. The makers publish no travel speed |
| Arc energy | 21.1-38.0 kJ/in | Calculated: 225 × 25 × 60 / 16 / 1000 to 245 × 31 × 60 / 12 / 1000. No limit applies (no CVN, no heat-input clause for these steels) |

### B5. Preheat, technique and finish

| Field | Entry | Source and note |
|---|---|---|
| Preheat, minimum | None above 32 °F; heat to at least 70 °F if the steel is below 32 °F | D1.1:2000 Table 3.2, Category B, thickest part up to 3/4 in. Same values in D1.1:2025 per [S] (R33-FW §3.2) |
| Interpass | n/a (single pass) | |
| Technique | Stringer, single pass, drag angle per maker; remove slag | |
| PWHT | None | |
| Inspection | VT to D1.1 Table 6.1 (Table 8.1 in 2020), when cooled to ambient | |
| Welder qualification | FCAW, 2F or better (Table 4.8); plate thickness range covers 1/2 in (Table 4.9) | |

**Open question before this can be called prequalified:** D1.1:2020 added a shielding-gas table
(Table 5.7) for prequalified GMAW with A5.18 electrodes, and "additional requirements ... when
using shielding gases" (AWS 2020 preview). Its contents, and any equivalent FCAW rule, were not
read. Confirm that 75/25 with an E71T-1M wire satisfies the current edition's rule.

---

## Part C, Example 2 (example only, not qualified): AR400 to A36, 1/2 in fillet, requires qualification by test

### C1. Header and process

| Field | Entry | Source and note |
|---|---|---|
| WPS number, revision | EX-2 rev 0 (example only) | |
| Code | AWS D1.1/D1.1M, or AWS D14.x, or customer specification (decide per product; see the codes report) | AR plate is not a listed D1.1 base metal |
| Status | **Qualified by test**: PQR required, with the Engineer's approval of an unlisted base metal | D1.1:2000 4.7.3: unlisted base metals "shall be qualified ... and have the Engineer's approval". AR is unlisted (R34-FE §4.8) |
| Supporting PQR | To be welded: the same AR brand and producer as production, to A36 | A change of base-metal combination is essential (Table 4.5, item 30). Qualify each AR brand separately, or qualify the most demanding one and confirm the others' preheat tables are lower (inference) |
| Process, type | FCAW-G, semi-automatic | |

### C2. Joint, position and base metals

| Field | Entry | Source and note |
|---|---|---|
| Joint | T-joint (liner or deck plate to frame), fillet both sides; no backing | |
| Fillet size | 5/16 in, single pass | Large enough for the 1/4 in minimum where A36 thicker than 1/2 in is used (Table 5.8), and small enough to stay under the heat-input limit |
| Position | 2F and 1F | |
| Base metal 1 | AR400 (generic) **to be named by brand on the WPS**: e.g. SSAB AR400F, Algoma AlgoTuf 400F, Cliffs HARDWEAR 400F, or Hardox 400. 1/2 in | The preheat basis differs by brand (welding-practice.md §6.2) |
| Base metal 2 | ASTM A36, 1/2 in | |

### C3. Filler, shielding and electrical

| Field | Entry | Source and note |
|---|---|---|
| Filler | AWS A5.20 E71T-1M-JH4 (e.g. Lincoln UltraCore 360 M71), 0.045 in | Undermatching to the AR plate and matching A36. Yield at most 500 MPa (72 ksi), at most 5 ml H₂/100 g (SSAB 103-EN V4 2026, Table 5). H4 because SSAB's limit rules out H8 |
| Alternative filler for high restraint | ER307 (A5.9) by GMAW spray, 98 % Ar / 2 % O₂ | SSAB Table 6. Needs its own PQR. Hexavalent chromium controls apply (29 CFR 1910.1026) |
| Shielding gas | 80 % Ar / 20 % CO₂, 40-50 cfh | The gas of the maker's table for this wire. Within SSAB's 15-20 % CO₂ for FCAW |
| Current | DCEP | |
| CTWD | 3/4 in | Lincoln |

### C4. Parameters

| Field | Entry | Source and note |
|---|---|---|
| Wire feed speed | 354-413 in/min | Lincoln UltraCore 360 M71, 0.045 in |
| Amps (approx.) | 220-250 A | same |
| Volts | 24-28 V | same |
| Travel speed | 14-18 in/min | **Not from a source**: set by trial for the 5/16 in leg, then record |
| Arc energy | 17.6-30.0 kJ/in (14.1-24.0 kJ/in at k = 0.8, 0.55-0.94 kJ/mm) | Calculated |
| Heat-input limit | At most 40 kJ/in arc energy (32 kJ/in, 1.27 kJ/mm with k = 0.8) | SSAB maximum for Hardox at 12.7 mm [chart, read approximately]. No North American AR producer publishes a maximum for this thickness (welding-practice.md, Not found). Adopted as the shop limit (inference) |

### C5. Preheat and interpass

| Field | Entry | Source and note |
|---|---|---|
| Preheat, minimum | **125 °F (52 °C)**, over 3 in each side; applies to tacks too | Shop choice covering every value found for this geometry (combined thickness 1-1/2 in, any restraint). See the table below (inference from those values) |
| Interpass, minimum | 125 °F | Same as the preheat |
| Interpass, maximum | 400 °F (204 °C) | Cliffs, CMC and Nucor NUHEAT, the lowest North American value (R34 data). Hardox allows 437 °F (SSAB). Bisalloy would set 302 °F at this combined thickness (R34-FE §4.3, Australian) |
| Measurement | Contact thermometer on the side opposite the heat, or wait 2 min per inch; record where and when | |

Values the 125 °F preheat covers:

| Producer and basis | Value at this joint |
|---|---|
| SSAB AR400F, single plate | 60 °F |
| Cliffs HARDWEAR 400F, combined thickness | 60 °F |
| Algoma AlgoTuf 400F, combined thickness | none at low restraint; 120 °F at high restraint |
| Hardox 400 | Room temperature + 25 °C (about 113 °F, inference), because the heat input is below SSAB's 1.7 kJ/mm basis; WeldCalc below 1.0 kJ/mm |
| D1.1, A36 side | 32 °F |

### C6. Technique

| Field | Entry | Source and note |
|---|---|---|
| Joint preparation | Grind the thermal-cut oxide or nitride layer (up to 0.008 in) off the AR faying edge; remove primer near the joint | SSAB |
| Technique | Stringer; no weave; starts and stops at least 2-4 in from corners; tacks at least 2 in long at full preheat | SSAB |
| Back gouging and repairs | Arc-air or grinding only; no oxygen gouging | D1.1:2000 5.7 (Q&T) |
| Peening | None | D1.1:2000 5.27 |

### C7. Finish and inspection

| Field | Entry | Source and note |
|---|---|---|
| Cooling | Still air; no slow cooling and no PWHT | SSAB (Hardox); D1.1 commentary (Q&T); CMC |
| Inspection | VT, and MT of toes and ends, **not earlier than 48 h after welding**; record the hold time | Borrowed from D1.1's A514 rule (Table 6.1(5)) (inference) |

### C8. PQR tests for this WPS

| Item | Tests | Source and note |
|---|---|---|
| Fillet T-tests | Maximum single-pass size and minimum multi-pass size, in 2F (and 1F if used); macroetch of 3 faces each; VT | D1.1:2000 Table 4.4 |
| Added for AR (shop or customer requirement) | HAZ hardness traverse on the macro (AR side), to show HAZ softening and no hard zone | inference |
| If groove welds will be used | A separate CJP groove PQR: 2 reduced-section tension tests, plus 2 root and 2 face bends (T ≤ 3/8 in) or 4 side bends; RT or UT of the plate | Table 4.2 |
| Hold time | All test welds held 48 h before cutting and testing | inference |

### C9. Records

PQR with test results and the lab's report; mill certificate of the AR heat (CET or CEV);
consumable certificate and lot; preheat log; arc energy per pass; welder's WPQ (FCAW, 2F or
better).

Under D1.1, a welder's qualification is not tied to the base metal, so a welder qualified on A36
can weld this WPS (inference from D1.1:2000 Table 4.10).
