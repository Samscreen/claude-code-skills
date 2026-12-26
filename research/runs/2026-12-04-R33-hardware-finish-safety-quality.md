# Verification: R33 hardware finish safety quality (2026-12-04)

Research for a small US fabricator's engineering team on hardware, finishes, safety and quality control on fabrication drawings. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| ISO 9001:2026 was published on 16 September 2026 | verified | [ISO 9001:2026](https://www.iso.org/standard/88464.html) |
| ASTM F3125/F3125M-25 is current | contradicted, 2026-12-26: it's F3125/F3125M-26 | ASTM's store |
| Hydrogen embrittlement starts at 150 ksi | contradicted in part, 2026-12-26: that's a cautious line; the industry review puts the climb above 39 HRC | IFI's review paper |
| Balloon every dimension on each setup | contradicted, 2026-12-26: a first article is for a new or changed process, and isn't product acceptance | EN 9102:2024's preview |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Beyond geometry: hardware, finishes, safety and quality on a fabrication drawing

Research for a small US fabricator of plate, sheet and wire parts (inch units, ASME drawing
practice, no PDM, an ERP in the public cloud). It extends `standards-drawing.md` §9–10 and §16
(edges, threads, standard notes) and `standards-forming-welding.md` §3.6–3.8 (distortion, code
status, weld notes). Galvanized **sheet** coating levels (ASTM A653) are covered by another
report; this one covers galvanizing **after fabrication** only.

Every source was read on 2026-12-04. Each fact carries a source ID; the Sources section gives
each ID's URL. **[S]** marks a secondary source. Paywalled standards are cited by scope, edition
and date from the publisher's page; no clause text is invented.

---

## One-page summary

**Editions that changed recently, and matter here**

| Document | Current edition (read 2026-12-04) | What changed that a drawing or note should reflect |
|---|---|---|
| ISO 9001 | **ISO 9001:2026**, published 2026-09-16, sixth edition [Q1] [Q2] | Clause numbers 7.5 and 8.3 unchanged; "maintain/retain" became "available as documented information / available as evidence" [Q4] [Q5] [Q6 S]. Certificates to 2015 must transition by **2029-09-30** [Q3] |
| RCSC Specification | **June 5, 2025**, supersedes June 11, 2020 [R1] [R2] | **Calibrated wrench method withdrawn**; Group 144 bolts added; thermal-cut hole roughness (1,000 µin) moved into the Specification [R1] |
| ASME B1.1 | **B1.1-2024**, issued 2024-06-28, next edition 2029 [H1] | Includes UNJ (former B1.15); has a section on accommodating coating or plating [H1] |
| ASTM A123/A123M | **A123-24** [G1] | Material categories clarified (plate vs shapes), "one coating grade below" defined by Table 2 [G3] |
| ASTM A385/A385M | **A385-22** on ASTM's store [G5] | Steel chemistry (MTRs), thermally cut edges, vent-hole plugs [G6] |
| ASTM A967 / A380 | **A967-25**, **A380-25** [P4] [P5] | Both revised in 2025 |
| ASTM D7803 / D6386 | **D7803-25** (powder over HDG), **D6386-22** (paint over HDG) [G19] [G20] | Blast media guidance aligned with SSPC-SP 16 [G6] |
| ANSI Z49.1 | **Z49.1:2021** (no newer edition found) [O7] [O13] | — |
| NFPA 51B | **2024** edition [O12] | Fire-watch duration: see §3.6 (unverified detail) |

**Five findings that change practice**

1. **A plate that is hot-dip galvanized is a plate that has been tempered at about 840–850 °F.**
   Quenched-and-tempered AR plate loses hardness: Hardox 500 dropped about 220 HV (about 55%)
   in a published test [G21], and the existing welding report already caps AR heating at
   400 °F. Do not specify hot-dip galvanizing after fabrication on AR400 and harder parts unless
   the loss of hardness is accepted in writing.
2. **Self-clinching (PEM-type) hardware has hard limits.** The fastener must be harder than the
   sheet; standard steel types suit sheet up to HRB 80, and stainless sheet needs special
   hardened-stainless (A286 or 400-series) types, rated to HRB 88–92 [H8] [H9] [H10]. Install
   after plating or galvanizing, never after paint or powder [H8], and treat thick hot-dip
   galvanizing as both too hard and too brittle for clinching [H11].
3. **Galvanizing after fabrication is designed in, not added.** Vent and drain holes, a 3/32 in
   minimum gap or a seal weld with a sized vent for every lapped area over 16 in², and steel
   chemistry checked against silicon equivalent (Si + 2.5 P) all belong on the drawing or the
   purchase order [G7] [G8] [G13].
4. **Stainless welding and cutting puts the shop under OSHA's chromium (VI) standard.** PEL
   5 µg/m³, action level 2.5 µg/m³, and medical surveillance at 30 days a year at or above the
   action level [O1]. Plasma cutting stainless also makes Cr(VI) [O9]. A drawing note can't fix
   exposure, but it can avoid needless hot work (for example "remove galvanizing 1–4 in from
   weld zone", "passivate per ASTM A967" instead of grinding).
5. **ISO 9001:2026 changed the words, not the work, for drawings.** Clauses 7.5 (documented
   information) and 8.3 (design) keep their numbers and are "no change" or "minor" [Q4]. A shop
   without PDM can meet them with a release folder, a revision log and the ERP's part revision
   approval, provided obsolete prints are controlled.

---

## 1. Hardware

### 1.1 Thread callouts

- **Standard.** ASME B1.1-2024, *Unified Inch Screw Threads (UN, UNR, and UNJ Thread Forms)*,
  revision of B1.1-2019, issued 2024-06-28, "effective 1 yr after the Date of Issuance", next
  edition scheduled 2029 [H1]. ASME lists it as on stabilized maintenance [H2]. Its contents
  include sections on thread classes, allowance and tolerance, **designation**, and "Dimensional
  Accommodation of Coating or Plating for 60-deg Threads" [H1]. Drawing representation stays
  with ASME Y14.6-2001 (R2025) (see `standards-drawing.md` §10).
- **Classes.** B1.1 shows tolerance diagrams with "Allowance" for classes 1A, 2A, 1B and 2B and
  without it for 3A and 3B [H1]. In practice: **2A/2B** is the default for commercial bolts,
  nuts and tapped holes; **3A/3B** is closer fit with no allowance, for precision parts. A 3A
  external thread has no room for plating or galvanizing (the allowance is what a coating uses).
- **Callout format (company practice, built on B1.1 designation):** size, threads per inch,
  series, class, then hand if left. Examples: `1/2-13 UNC-2B`, `1/4-20 UNC-2A`,
  `3/8-24 UNF-2B LH`.
- **Tapped holes.** Call the thread and its full-thread depth; give the drill depth only where
  the hole is blind and the depth matters. Example: `1/2-13 UNC-2B ↧ .75` with a separate
  `⌀.422 ↧ 1.00` only if needed. Through-tapped holes: `1/2-13 UNC-2B THRU`.
- **Tap drill.** Usually left to the shop, but the shop needs a chart. OSG's chart: "A minor
  diameter that provides a 55% to 65% thread is sufficient for most requirements", with higher
  percentages for thin sheet (75–85%) and lower for hard or tough material (55–65%), and the
  formula *drill = major − 0.01299 × %thread / TPI* [H5]. Common UNC drills at about 75%:

  | Thread | Tap drill | Thread | Tap drill |
  |---|---|---|---|
  | #10-24 | #25 (.1495) | 3/8-16 | 5/16 (.3125) |
  | 1/4-20 | #7 (.2010) | 1/2-13 | 27/64 (.4219) |
  | 5/16-18 | F (.2570) | 5/8-11 | 17/32 (.5312) |

  Values from OSG's 75% column and Guhring's chart [H5] [S-TAP]; 5/8-11 drill is common shop
  practice, not checked against a maker's chart.
- **Thin sheet.** A tapped hole in sheet under about 3 threads of engagement is weak; use a
  clinch nut, rivet nut or weld nut instead (company practice).
- **Galvanized parts.** Tapped holes in parts galvanized after fabrication fill with zinc. Either
  tap after galvanizing (and accept bare threads) or mask; say which on the drawing. Galvanized
  structural nuts are **overtapped** per ASTM A563 [R1, §2.8.1.1].

### 1.2 Clearance holes (ASME B18.2.8)

ASME B18.2.8-1999 (S2021) "covers the recommended clearance hole sizes for #0 through 1.5 in and
M1.6 through M100 metric fasteners ... in three classes of clearing using a close, normal, and
loose-fit category" [H3]. It is on stabilized maintenance [H3]. Values below are reproduced by
secondary sources [H4 S] and agree across three of them; check against the standard before
loading them into a template.

| Bolt | Close (drill, min hole) | Normal | Loose |
|---|---|---|---|
| #10 | #5, .206 | #2, .221 | B, .238 |
| 1/4 | 17/64, .266 | 9/32, .281 | 19/64, .297 |
| 5/16 | 21/64, .328 | 11/32, .344 | 23/64, .359 |
| 3/8 | 25/64, .391 | 13/32, .406 | 27/64, .422 |
| 1/2 | 17/32, .531 | 9/16, .562 | 39/64, .609 |
| 5/8 | 21/32, .656 | 11/16, .688 | 47/64, .734 |
| 3/4 | 25/32, .781 | 13/16, .812 | 29/32, .906 |
| 1 | 1-1/32, 1.031 | 1-3/32, 1.094 | 1-5/32, 1.156 |

- **Use:** normal by default; loose for galvanized bolts, weldments and patterns drilled in
  separate parts [H4 S].
- **Structural bolts are different.** RCSC's standard holes are 1/16 in over nominal up to 7/8 in
  bolts (for example 13/16 for 3/4 in) and 1/8 in over at 1 in and larger; "The fabricated hole
  dimension shall not exceed the nominal +1/32 in" [R1, Table 3.1]. Do not use B18.2.8 holes on
  an RCSC joint.
- **Plasma-cut holes.** RCSC 2025 permits "mechanically guided thermally cut holes ... in all
  statically loaded joints and in cyclically loaded slip-critical joints", with "surface
  roughness profile ... not [to] exceed 1,000 microinches as defined in ASME B46.1" and occasional
  gouges up to 1/16 in [R1, §3.3]. Freehand thermally cut holes usually need grinding to meet
  that [R1, Commentary to §3.3]. A plasma table's bolt holes can therefore be acceptable for
  structural joints if they meet roughness and size; small holes in thick plate may not.

### 1.3 Countersinks and counterbores

- **Angle depends on the fastener family.** ASME B18.6.3-2010 (inch machine screws) tabulates
  "82-deg" flat countersunk heads, plus a separate 100° series [H6]. Inch socket flat heads
  (ASME B18.3) are 82°; metric countersunk screws (ISO 10642, ISO 7046) are 90° [H7 S].
  **A vendor's metric drawing calling 90° must not be built with the shop's 82° tool.**
- **Callout** (Y14.5 symbols): `⌀.221 THRU, ⌵ ⌀.411 X 82°` for a #10 flat head [H7 S].
  Dimension the countersink by surface diameter and angle; it can be checked with a countersink
  gauge.
- **Thin sheet:** a machined countersink can leave too little material under the cone; check
  head height against thickness, or dimple, or use a self-clinching flush fastener.

### 1.4 Self-clinching fasteners (PEM-type)

**How they work.** The sheet cold-flows into the fastener's undercut; "the fastener must be
harder than the host sheet" [H8]. The panel "must be a ductile material softer than the
fastener" and must meet the minimum thickness of the part chosen; "generally .030”/0.76 mm or
.040”/1 mm is the minimum sheet thickness necessary" [H8].

**Maximum sheet hardness by fastener material** (PennEngineering handbook, 2025) [H8]:

| Fastener material | Sheet hardness limit |
|---|---|
| Aluminum | < HRB 50 / HB 89 |
| Unhardened steel | < HRB 60 / HB 107 |
| 300-series stainless | < HRB 70 / HB 125 |
| Hardened steel | < HRB 80 / HB 150 |
| Hardened stainless | < HRB 88 (92) / HB 183 (202) |

**Stainless sheet.**
- "Steel fasteners and 300 series stainless steel fasteners will not be hard enough, relative to
  the stainless steel sheet" [H10]. Use the stainless-sheet types: 400-series (A4, F4, SO4, and
  others) or precipitation-hardened A286 (SP nuts, FHP studs) [H9] [H10].
- PEM rates them for HRB 88, 90 or 92 maximum and maps them by UNS number; **304 and 304L
  (S30400, S30403) fall in the HRB 92 group** [H10].
- The SP nut is A286, "Passivated and/or Tested Per ASTM A380", for "stainless steel sheets as
  thin as .030”" [H12]. PEM's pages give its limit as HRB 90 / HB 185 [H12] and HRB 90 / HB 192
  [H9]; use HRB 90.
- 400-series types "should not be used if the end product: will be exposed to any appreciable
  corrosive presence; requires non-magnetic fasteners; will be exposed to any temperatures above
  300 ˚F" [H9].
- Panels "should be in the annealed condition" and fasteners "should not be installed adjacent
  to bends or other highly cold-worked areas" [H9]. Punching 300-series or laser-cutting a hole
  can harden the hole wall locally [H8]. **Whether plasma-cut holes in stainless clinch reliably
  was not found;** drill or punch clinch holes in stainless unless trials prove otherwise.

**Galvanized and coated sheet.**
- "Fasteners generally should be installed after plating, finishing or anodizing" [H8], but "Do
  not install self-clinching fasteners after paint or powder coating" [H8]. Powder "prevents full
  installation of the displacer"; the fastener clinches into the coating, not the metal [H11].
- "Thick hot dip galvanizing will likely exhibit some of both the hard panel and brittle plating
  issues" [H11]. For hot-dip galvanized-after-fabrication parts, mask the hole and an annular
  ring, or use another fastener [H11, Table I].
- Pre-galvanized sheet (continuous-line coating, much thinner than hot-dip batch coatings) is
  ordinary steel panel practice; with zinc-plated steel fasteners in zinc-plated panels "there are
  no galvanic corrosion concerns" [H13]. The handbook's rule for steel panels: "install plated
  fasteners after panel is plated. Otherwise install unplated fasteners into panel if entire
  assembly is going to then be plated" [H8].
- Hole size tolerance is tight: +.003/−.000 in for SP nuts [H9]. **A plasma-cut hole will not
  normally hold that;** punch, laser or drill clinch holes.

**Drawing callout (company practice):** call the manufacturer part number with its type, thread,
shank code and finish (for example `INSTALL SELF-CLINCHING NUT, PEM SP-0420-1 OR EQUIV, FROM
THIS SIDE`), the hole as `⌀.344 +.003/-.000`, and the installation side. Give the C/L-to-edge
minimum from the data sheet [H9].

### 1.5 Weld nuts, weld studs and rivet nuts

- **Weld studs (drawn arc).** AWS C5.4 gives "Recommended Minimum Base Metal Thickness" and a
  "Stud Design Ratio" [H16]. A stud supplier states "base metal thickness should be at least 1/3
  of the weld base diameter of the stud" for full strength (1/5 where strength is secondary) and
  that studs shorten about 1/8 in on welding up to 1/2 in diameter [H17 S]. AWS D1.1:2025 Clause 9
  governs structural stud welding and added type D studs in 2025 [H18]. AWS's 1972 *Welding
  Zinc-Coated Steel* has a section on arc stud welding galvanized studs and plate [H19]; a
  secondary summary of D1.1 says stud bases shall not be painted or galvanized before welding
  [S-D1.1 summary, not checked in the code text].
- **Weld nuts.** Not researched to a primary source this session; treat as a manufacturer's
  data-sheet item (projection or hex weld nut, thread class, whether threads are protected
  during galvanizing).
- **Rivet nuts.** Select by thread, **grip range**, hole size and body shape; "Allowance for
  coating the parent material should be made to avoid an undersized hole"; torque-to-turn rises
  from round to splined, hex and square bodies [H14]. Thin-sheet types work from 0.50 mm
  (0.020 in) and "can be installed in pre-coated or post-painted applications" [H15], which makes
  them the fallback where clinch nuts can't go in after finishing.

### 1.6 Structural bolting callouts (ASTM F3125, RCSC 2025)

- **Current RCSC edition:** *Specification for Structural Joints Using High-Strength Bolts*,
  June 5, 2025, superseding June 11, 2020 [R1] [R2]. It references ASTM F3125/F3125M-25 [R1].
- **Bolt groups** [R1, Table 2.1]: Group 120 (F3125 Grade A325, F1852); Group 144 (F3125 Grade
  144, 144TC, F3148); Group 150 (F3125 Grade A490, F2280).
- **Joint types** [R1, §4]: the Engineer of Record "shall specify the joint type in the contract
  documents, if other than snug-tightened, as pretensioned or slip-critical." Snug-tight is "at
  least the tightness attained with either a few impacts of an impact wrench, resistance to a
  suitable nonimpacting wrench, or the full effort of an ironworker using an ordinary spud wrench"
  [R1, Glossary]. Pretensioned joints are required for significant load reversal, fatigue without
  reversal, Group 120 in tensile fatigue, and Group 144/150 in tension [R1, §4.2]. The commentary
  names "supports of running machinery and other sources of impact or stress reversal" [R1,
  Commentary to §4.2]. **Vibrating screening equipment is exactly that case.**
- **2025 changes** [R1, Preface]: contract-document section expanded; contractor responsibilities
  and bolting-personnel qualification added; Group 144 heavy hex and twist-off added; Group 144
  (except spline-end) may be galvanized; ASTM F3393 replaces F1136, F2833 and F3019; plain Group
  144 bolts may be reused; thermal-cut hole roughness moved into the Specification; **calibrated
  wrench method withdrawn**; torque wrench calibration for arbitration added.
- **Galvanized bolts:** hot-dip per ASTM F2329, nuts overtapped per A563; "Hot-dip galvanizing is
  not permitted for Group 150 heavy hex bolts" [R1, §2.8.1]. Galvanized faying surfaces are
  Class A for slip-critical design [R1, §3.2].
- **Torque.** RCSC 2025 withdrew the calibrated wrench method "because of the large variability
  of torque-to-tension relationship for seemingly similar bolts and conditions" [R1, Commentary
  §8.1]. Galvanizing "increases the friction ... as well as the variability of the
  torque-induced pretension" [R1, Commentary §2.8]. For structural joints, specify the joint type
  and let installation follow RCSC (turn-of-nut, twist-off, DTI or combined method); **do not put
  a single torque value on the drawing as the pretension method.** For non-structural fasteners a
  torque value from the fastener maker is acceptable, stated with lubrication condition.
- **Drawing note:** `BOLTS: ASTM F3125 GRADE A325, TYPE 1, HDG PER F2329, WITH A563 DH NUTS AND
  F436 WASHERS. JOINT TYPE: PRETENSIONED PER RCSC 2025.` (Washer and nut grades are typical
  companions; check against the Specification's Table 2.x for the chosen group.)

---

## 2. Finishes

### 2.1 Hot-dip galvanizing after fabrication

**Which specification.**
- **ASTM A123/A123M-24** covers fabricated products galvanized after fabrication [G1].
  Coating grades are minimums with "no maximum" [G2]. For **plate**, the minimum average grade
  is 45/65/75/75/75/100 µm across thickness bands from under 1/16 in to over 5/8 in; structural
  shapes reach grade 100 from 1/4 in [G2] [G3]. "One coating grade below" now means the next
  lower grade in Table 2 (for example 85 below 100) [G3]. A plate girder or an angle made from
  plate is "plate", not "structural shapes" [G3].
- **ASTM A153/A153M-23** covers hardware "centrifuged or otherwise handled to remove excess bath
  metal" [G4]. Bolts, nuts and small parts go here, not A123.
- **ASTM A385/A385M-22** is the design practice: similar chemistry and surface in one assembly,
  vent and drain holes, moving parts galvanized separately, legible markings, and a warning that
  cleaning "may alter the critical dimensions" [G5]. Its 2022 revision added MTR-based
  chemistry checks, methods to limit thick coatings, guidance for thermally cut edges, and
  vent-hole plugs [G6].
- Also cited by the AGA: **A384** (warpage and distortion) and **A143** (embrittlement) [G10]
  [G11]. Their current editions were not checked.

**Vent and drain holes** [G7] [G16].
- Vents at the highest point and drains at the lowest point "as mounted during the galvanizing
  process" [G7]. Ask the galvanizer how the part will hang before fixing hole positions.
- Gussets and stiffeners: crop corners at least 3/4 in, or a hole of at least 1/2 in "as close
  to the corners as possible" [G7].
- End plates on shapes: holes at least 1/2 in, or in the web within 1/4 in of the end plate [G7].
- Tubular handrail with five or more rails: vent holes "not less than 3/8 in." placed within
  0.5 in of the weld, two per intersection, 180° apart [G16].
- Trapped moisture "can create internal pressures greater than 3600 psi" [G8]. **A sealed hollow
  section is a pressure vessel in the kettle.** This is a galvanizer-safety item, not only quality.

**Overlapping surfaces** [G8] [G9].
- Zinc won't enter gaps under 3/32 in. Either keep a gap of at least 3/32 in (skip-weld with
  shims), or seal-weld and vent [G8] [G9].
- Vent holes for lapped areas, steel 1/2 in thick or less: none under 16 in²; 3/8 in for 16–64
  in²; 1/2 in for 64–400 in²; 3/4 in per further 400 in². Steel over 1/2 in: none up to 64 in²,
  then the same. An unwelded length (1, 2, 4 in) is the alternative [G8].
- **Wear liners bolted or plug-welded to frames and back-to-back plates are the common case in
  screening equipment.** Bolt liners after galvanizing where possible.

**Distortion** [G10] [G11] [G14].
- Plate 1/4 in or thinner is the most commonly distorted member; thin sheet welded to thick
  frames distorts most [G11].
- Keep thicknesses similar at joints; flange-to-web ratio under 3:1; balanced welding;
  symmetrical sections; temporary bracing [G10] [G11].
- Bend radius at least three times thickness "will promote optimum quality galvanized coating
  properties" [G14]; stress relieve tight bends per A143 [G11].
- Staggered welds on 1/8 in and lighter: centers closer than 4 in [G10].

**Steel chemistry and the Sandelin effect** [G12] [G13].
- Recommended for typical coatings: C < 0.25%, P < 0.04%, Mn < 1.3%, Si < 0.04% or 0.15–0.22%
  [G12]. **Silicon equivalent = Si + 2.5 × P**; 0.04–0.15% is the Sandelin range, with thicker,
  variable coatings [G13]. Above 0.22%: matte gray, rough, thick [G13].
- Appearance differs but "differences in appearance have no effect on the corrosion protection";
  thicker coatings may have "diminished adhesion" under impact [G12].
- Use the heat's MTR; mill reports from "some foreign steel producers are known to have
  inaccurate steel chemistry"; galvanize a test piece when in doubt [G13].
- Hydrogen embrittlement is a concern at about 150 ksi tensile and above [G12].

**AR and quenched-and-tempered plate: don't galvanize without accepting softening.**
- Bath temperatures "usually 840 degrees F (450 degrees C), may adversely affect the final
  properties of materials thermally treated to enhance strength" [G22].
- In a published test (455 °C bath), Hardox 500 lost about 220 HV and Hardox 600 about 240 HV,
  "approximately 55%"; the authors note the maker does not intend these steels "for further heat
  treatment, which may also include a hot-dip galvanizing process" [G21]. This is a peer-reviewed
  paper, not a mill statement; no SSAB or other mill text on galvanizing was read.
- Consistent with `standards-forming-welding.md` §2.4 and §3.6 (no heating of AR above 400 °F).

**Repair: ASTM A780/A780M-20.** Three methods: zinc-based solder, zinc-rich paint, and sprayed
zinc (metallizing). "The extent of repair shall be limited to an area mutually agreeable", and
the parties agree the method [G17]. A five-year revision is open as work item WK99555 [G18].

### 2.2 Duplex systems (paint or powder over galvanizing)

- **ASTM D6386-22** (liquid paint over HDG) and **D7803-25** (powder over HDG) [G19] [G20].
  Neither applies to continuously galvanized sheet; sheet goes to **D7396** [G20].
- **A123 assigns responsibility:** surface smoothing is agreed between galvanizer and purchaser,
  and "cleaning, profiling and outgassing shall be in accordance with Practice D6386 ... and
  Practice D7803 ... and are the responsibility of the paint or powder coating applicator"
  [G6, quoting the 2015 revision; S-HDG quotes the same text].
- **Powder needs outgassing.** Gas trapped in the galvanized coating escapes during cure and
  causes pinholes and blisters unless removed by preheat [G19, §4.3].
- **Sweep blast per SSPC-SP 16;** removal of "up to 25 microns (1 mil) is acceptable" [G6
  quoting D6386-22 §5.4.1].
- **Do not quench or chromate-passivate** parts to be painted: tell the galvanizer at order time
  (company practice; D7803 notes surfaces "may have been treated" against wet storage stain
  [G19]).

### 2.3 Surface preparation grades

AMPP (formed from SSPC and NACE in 2021) maintains the joint standards [P1] [P3 S].

| AMPP / SSPC | NACE | ISO 8501-1 (approx.) | Meaning |
|---|---|---|---|
| SP 1 | — | — | Solvent cleaning; always first |
| SP 2 / SP 3 | — | St 2 / St 3 | Hand / power tool; tight mill scale may remain |
| SP 11 | — | none exact | Power tool to bare metal, 1 mil minimum profile |
| SP 7 | No. 4 | Sa 1 | Brush-off blast |
| SP 14 | No. 8 | — | Industrial blast |
| SP 6 | No. 3 | Sa 2 | Commercial blast; staining on up to 33% |
| SP 10 | No. 2 | Sa 2½ | Near-white; staining on up to 5% |
| SP 5 | No. 1 | Sa 3 | White metal |
| SP 16 | — | — | Brush-off blast of galvanized, stainless and non-ferrous |

Names from AMPP [P1]; percentages and ISO equivalents from secondary sources [P2 S] [P3 S]. ISO
8501-1:2007 defines grades by written description with photographs as examples [P2 S]. The ISO
grades are close counterparts, not identical: quote one system on a drawing.

**Mill scale.** Tight mill scale survives SP 2, SP 3 and SP 7 by definition [P3 S]. It is
cathodic to steel and pops off under paint; a painted part that must last needs SP 6 or SP 10, or
pickling before galvanizing (the galvanizer's acid cleaning removes it).

### 2.4 Paint and powder callouts

- Specify: surface prep grade, primer and topcoat (product or generic type), dry film thickness
  range per coat, color, and acceptance tests. DFT is measured per **ASTM D7091-22**, which
  points to **SSPC-PA 2** for measurement frequency, and "The governing specification is
  responsible for providing the user with the minimum and the maximum coating thickness" [P6].
- Adhesion: **ASTM D3359-23** tape test; Method A for coatings over 5 mils, Method B under 5 mils
  [P7].
- Masking: name surfaces to mask (threads, faying surfaces of slip-critical joints, clinch-nut
  holes, ground connections).

### 2.5 Stainless: pickling and passivation

- **ASTM A380/A380M-25** is the practice for "Cleaning, Descaling, Pickling, and Passivation of
  Stainless Steel Parts, Equipment, and Systems"; procedures are chosen "upon agreement between
  the supplier and the purchaser" [P5].
- **ASTM A967/A967M-25** is the specification: nitric, citric and electrochemical treatments,
  with tests A to G (water immersion, high humidity, salt spray, copper sulfate, potassium
  ferricyanide-nitric acid, damp cloth, boiling water) [P4]. It "makes no recommendations
  regarding the suitability of any grade, treatment, or acceptance criteria" [P4], so the drawing
  or PO must name the treatment and test.
- **Pickling vs passivation (company practice):** passivation removes free iron but does not
  remove weld heat tint; pickling (paste or bath) removes heat tint and the chromium-depleted
  layer. Welded stainless parts usually need pickling, then passivation.
- Carbon-steel contamination (shared wire brushes, grinding wheels, plasma slats, forks) is the
  usual cause of rust on stainless; A380 covers prevention of iron contamination [P5].

### 2.6 How to write finish notes, and a Finish property value list

**Rules (company practice):**
1. One finish note per part, naming the standard and grade, never only a color or a vendor name.
2. Galvanizing notes go with design features (vents, gaps) shown on the drawing, not only a note.
3. Duplex finishes name both layers and the prep standard.
4. AR and Q&T plate: no hot-dip galvanizing note unless an engineering approval is recorded.
5. Hardware finish is called on the hardware line of the BOM, not the part finish note.

**Proposed values for a `Finish` custom property** (a SOLIDWORKS drop-down and an ERP user field
can share this list; `standards-drawing.md` leaves finish to this report):

| Value | Means |
|---|---|
| `NONE - MILL` | As supplied; oiled or mill scale |
| `NONE - OIL` | Rust-preventive oil only |
| `PRIME - SP6` | SSPC-SP 6 blast + shop primer (name it in the note) |
| `PAINT - SYS-xx` | Shop paint system xx (a separate sheet lists prep, coats, DFT) |
| `POWDER - SP10` / `POWDER - PRETREAT` | Powder over blast, or over chemical pretreatment |
| `HDG - A123` | Hot-dip galvanize after fabrication |
| `HDG - A153` | Hardware, centrifuged |
| `DUPLEX - A123 + D6386` | HDG then liquid paint |
| `DUPLEX - A123 + D7803` | HDG then powder |
| `PRE-GALV - SHEET` | Pre-galvanized sheet, coating per material callout (A653 report) |
| `SS - PASSIVATE A967` | Name treatment and test in the note |
| `SS - PICKLE + PASSIVATE A380/A967` | Welded stainless |
| `SS - AS WELDED` | Heat tint accepted |

Each value maps to one standard note in §5.

---

## 3. Safety items that affect design and drawings

### 3.1 Hexavalent chromium (stainless welding and cutting)

- **29 CFR 1910.1026** applies "to occupational exposures to chromium (VI) in all forms and
  compounds in general industry" [O1].
  - PEL 5 µg/m³ (8-hour TWA); action level 2.5 µg/m³ [O1].
  - Exempt only where objective data show a material or process cannot release 0.5 µg/m³ "under
    any expected conditions of use" [O1].
  - Exposure determination by scheduled monitoring or a performance-oriented option [O1].
  - Regulated areas where exposure is or may be above the PEL [O1].
  - Medical surveillance for those at or above the action level "for 30 or more days a year" [O1].
- Chromium "is converted to its hexavalent state ... during the welding process" [O3]; stainless
  has 12–30% Cr, and exposures are higher than on carbon steel [O4]. OSHA names process
  substitution and local exhaust as the most effective controls; rotating workers is not allowed
  as a means of compliance [O2] [O4].
- **Plasma cutting stainless** can release "hexavalent chromium" among other gases [O9].

### 3.2 Manganese, zinc oxide and other fume

- **Manganese:** OSHA Table Z-1 ceiling 5 mg/m³ for both compounds and fume [O5]. "Prolonged
  exposure to manganese fume can cause Parkinson’s–like symptoms" [O3]. The lower ACGIH limits
  were not checked this session.
- **Zinc oxide fume:** PEL 5 mg/m³ [O5]; ACGIH TLV 2 mg/m³ TWA and 10 mg/m³ STEL [O8].
  Metal fume fever is "caused primarily by exposure to zinc oxide fume", most commonly "from
  welding, cutting, burning, or brazing galvanized steel"; symptoms start hours later and last 6
  to 24 hours, often after time away from work [O8].
- **Iron oxide fume** PEL 10 mg/m³; nickel metal and insoluble compounds 1 mg/m³ [O5].

### 3.3 Ventilation

- **29 CFR 1910.252(c)** [O6]:
  - Mechanical ventilation where a welder has less than 10,000 ft³ of space, or the ceiling is
    under 16 ft.
  - At least 2,000 cfm per welder.
  - Zinc-bearing base metals or coatings, indoors, fall under (c)(3) local exhaust or airline
    respirators.
  - Gas-shielded arc cutting of stainless "shall be done using mechanical ventilation".
  - The section still cites **ANSI Z49.1-1967**.
- **ANSI Z49.1:2021** (current, revises 2012) [O7] [O13]:
  - "Adequate ventilation shall be provided for all welding, cutting, brazing, and related
    operations."
  - Sampling inside the helmet per AWS F1.1.
  - "Local exhaust ventilation is preferred."
  - Zinc or copper work is handled like fluorine compounds (§5.5.3).
  - Grind or sand paint and primers off before welding [O7].
- **Plasma tables:** water tables give "very good fume control" and less warp on thin plate;
  downdraft tables need roughly 3,200–3,600 cfm for an entry-level 4 × 4 table at 100 A [O11].
  Hypertherm: "Remove all coatings and solvents from the metal before cutting. Use local exhaust
  ventilation" [O9].

### 3.4 Plasma noise

- Hypertherm: plasma cutting "can exceed acceptable noise levels"; use barriers, distance and
  hearing protection [O9].
- One measured case: 97 dBA at about 1 m when cutting 0.75 in mild steel with O2/air over a water
  table [O10].
- Hypertherm cites OSHA's requirement for a hearing conservation program at 85 dB, 8-hour TWA
  [O10]. Each table and process should be measured at the operator station.

### 3.5 AR plate

- Cutting and welding hazards from AR plate are mostly the same fume as carbon steel. The plates'
  higher alloy content means MTRs and SDSs should be read for Mn, Cr, Ni and Mo before setting
  exposure assumptions (company practice; no source sampled AR-plate fume specifically).
- Small AR parts thermally cut can soften through: "The smaller the part that is thermally cut,
  the greater the risk of the whole component being softened" [S-SSAB cutting, from search
  extract].
- Preheat and hydrogen control: see `standards-forming-welding.md` §3.2–3.3.

### 3.6 Hot work (fire)

- **OSHA 1910.252(a)** [O6]:
  - Relocate combustibles "at least 35 feet" where practicable.
  - Fire watch where combustibles are within 35 ft.
  - "A fire watch shall be maintained for at least a half hour after completion."
  - Precautions "preferably in the form of a written permit".
- **NFPA 51B-2024** is current [O12]. Several secondary sources report a one-hour fire watch since
  the 2019 edition, with up to three more hours of fire monitoring at the permit authorizer's
  discretion [S-51B]. **Not verified in the text**; NFPA offers free read access at
  nfpa.org/51B.

### 3.7 What drawing and WPS notes can do

Drawings don't control exposure, but they can remove avoidable hazards:

| Situation | Note | Source |
|---|---|---|
| Welding to galvanized parts | `REMOVE GALVANIZING 1 IN MIN EACH SIDE OF WELD, BOTH SIDES. REPAIR PER ASTM A780 AFTER WELDING.` | AWS D19.0 via AGA: remove zinc "at least 1-4 (2.5-10 cm) from either side ... and on both sides" [G15] |
| Weldments to be galvanized | Weld before galvanizing; show vents | [G7] [G8] |
| Stainless weldments | `PICKLE AND PASSIVATE PER ASTM A380 / A967 ...` instead of heavy grinding of heat tint | [P4] [P5] |
| Painted parts to be welded later | `MASK WELD ZONES 2 IN` | Z49.1 E5.1 advises removing paint before welding [O7] |
| Sealed hollow sections | `VENT HOLES REQUIRED, SEE VIEW x` | [G8] |
| AR parts | `DO NOT GALVANIZE. DO NOT HEAT ABOVE 400 °F.` | [G21]; existing welding report |

WPS or shop procedure notes: fume extraction required for stainless and galvanized; Cr(VI)
exposure assessment on file; hot-work permit for work outside the weld bays.

---

## 4. Quality and document control for a small shop

### 4.1 ISO 9001 status

- **ISO 9001:2026 was published 2026-09-16**, sixth edition, 36 pages, ISO/TC 176/SC 2; ISO
  9001:2015 and its 2024 amendment are withdrawn [Q1] [Q2].
- **Transition** (ISO/TC 176 news) [Q3]:
  - Accreditation bodies ready by 2027-03-31.
  - From 2028-03-31, new certifications only to 2026.
  - 2015 certificates must transition by **2029-09-30**.
- **Changes** [Q5, from the standard's own foreword]: core terms in clause 3; quality culture and
  ethical behavior; risks separated from opportunities; strengthened change management;
  expanded Annex A; Annex B removed.
- **For drawings:** UKAS rates 7.5.1, 7.5.2, 7.5.3, 8.3.1, 8.3.3, 8.3.4 and 8.3.6 as "No change",
  and 8.3.2 and 8.3.5 as "Minor" [Q4]. 8.3.5 outputs must now also include information "needed
  for their intended purpose, including safe and proper provision" [S-ADV]. The verbs changed:
  "maintain" → "shall be available as documented information", and "retain" → "available as
  evidence of"; existing systems stay valid [Q6 S] [S-GD].

### 4.2 What 7.5 and 8.3 ask of drawings (and how to meet them without PDM)

| Requirement (7.5 / 8.3, both editions) | Without PDM: file server + ERP |
|---|---|
| Identification and description (title, number, revision, date, author) [Q6 S] | Title block with part number = file name, revision per Y14.35-2025 (no blank initial revision; `standards-drawing.md` §13), drawn/checked/approved names and dates |
| Review and approval for suitability [Q6 S] | Checker signs or initials the PDF; approval date in the revision block |
| Available at point of use [Q6 S] | Released PDFs in one read-only `Released` folder (see `workflow-best-practices.md` Level 1) and attached to the ERP part revision |
| Protected from unintended alteration [Q6 S] | Released folder read-only to all but the release role; live CAD separate |
| Control of changes, revision status identified [Q6 S] | A revision log (spreadsheet or ERP ECO) with reason, approver, date; Y14.35 revision history block |
| Obsolete information prevented from unintended use [Q6 S] | Superseded PDFs moved to `Superseded` with a stamp; ERP part revision set not-approved |
| External documents (customer drawings, standards) controlled [Q6 S] | Customer prints stored by customer, number and revision; standards list with editions |
| Design changes: review, authorization, actions (8.3.6) [S-VG] | ECO record per change; ERP Engineering Workbench check-in captures "Description of Changes" [Q8 S] |

- **ERP side.** The Engineering Workbench handles "full revision updating and control, check-out
  procedures, security, engineering change orders" [Q9].
- A part revision is checked out to an ECO group, is "Not Approved" while open, and becomes
  "Approved" at check-in with a description of changes [Q8 S, an older Epicor user guide hosted
  by a third party; check against the current release's help].
- **Design scope.** A job shop building only to customer prints may have little 8.3 design. This
  shop does design (custom variants), so 8.3 applies.

### 4.3 Release and approval; controlled vs uncontrolled prints

Company practice, built on 7.5.3:
- **States:** Work in progress → Checked → Released → Superseded. Only Released PDFs leave
  engineering.
- **Controlled print:** a print issued to a station on a list, collected and replaced at each
  revision. **Uncontrolled print:** anything else, stamped or footered `UNCONTROLLED WHEN
  PRINTED - VERIFY REVISION IN ERP` with the print date.
- A drawing footer field showing the print date and the released revision makes a stale print
  obvious on the floor.
- The traveler or job packet lists drawing number and revision. The ERP job's part revision is
  the check: if the print's revision doesn't match the job, stop.

### 4.4 Inspection records

- **First article** (first part of a new revision, new nest, or new setup): every dimension on
  the drawing, ballooned, recorded with measured value and gauge ID. AS9102 is the aerospace form
  and a useful model; it is not required here.
- **In-process:** the characteristics that matter (hole position, bend angle, flatness, weld
  size) at a stated frequency, recorded on the traveler or in the ERP.
- **ISO 9001 needs evidence** of conformity (8.1) and release (8.6), with traceability to the
  person authorizing release [Q6 S].
- **ERP.** Nonconformance entry, Inspection Processing, DMR (Discrepant Material Report) and
  Corrective Action exist in the quality module [Q8 S]. Whether this ERP license includes them is
  a question for the owner.

### 4.5 Measuring tools

- ISO 9001 7.1.5 needs evidence of "fitness for purpose of monitoring and measuring resources"
  and, where no traceable standard exists, the basis used for calibration or verification
  [Q6 S].
- **Practice:**
  - A gauge list with ID, location, interval and due date.
  - Calibration against traceable standards (a gauge-block set, a calibrated height gauge),
    outside calibration for the masters.
  - A label on each tool.
  - A rule for what happens to parts measured with a tool later found out of calibration.
- Coating thickness gauges have their own verification steps in **ASTM D7091** [P6].

### 4.6 Nonconformance and deviation

- 8.7 needs records of the nonconformity, actions taken, concessions obtained, and "the identity
  of the authority deciding the action" [Q6 S].
- **Deviation (before the fact) vs concession or waiver (after the fact):** both recorded,
  approved by engineering, and, where the customer's requirement is affected, by the customer.
- The ERP DMR disposition (accept, rework, reject) with a reason code covers the record [Q8 S].

### 4.7 ASME Y14 tie-ins

- **ASME Y14.100-2017** "establishes the essential requirements and reference documents
  applicable to engineering drawings and associated lists", to be used with Y14.24, Y14.34,
  Y14.35 and Y14.41; ASME lists it as on stabilized maintenance [Q7]. Citing it dated on the
  drawing template is safe.
- **ASME Y14.35-2025** (revisions): covered in `standards-drawing.md` §13. Two points matter here:
  - No blank initial revision.
  - A PDM system's database revision scheme "need not match" the scheme on the product
    definition (`standards-drawing.md` §13). By extension (this report's inference, not the
    standard's words), an ERP revision field can differ from the drawing revision if the mapping
    is recorded.

---

## 5. Standard note library

These build on `standards-drawing.md` §16.2 (Y14.5, units, projection, surface texture, edges)
and add hardware, finish, galvanizing and inspection. Placeholders in angle brackets. Each note
is one line in a SOLIDWORKS note library or AutoCAD LT block.

### 5.1 General (every drawing)

| ID | Note | Options | Source |
|---|---|---|---|
| G1 | `INTERPRET DRAWING PER ASME Y14.100-2017. DIMENSIONING AND TOLERANCING PER ASME Y14.5-2018.` | — | [Q7]; `standards-drawing.md` §16.2 |
| G2 | `UNLESS OTHERWISE SPECIFIED, DIMENSIONS ARE IN INCHES.` | Add mm reference for export | `standards-drawing.md` §16.2 |
| G3 | `DO NOT SCALE DRAWING.` | — | Company practice (no standard text read) |
| G4 | `REMOVE ALL BURRS AND SHARP EDGES.` / `BREAK EDGES .010-.030.` | Plasma-cut: `CUT EDGES: AS CUT, DROSS REMOVED.` | `standards-drawing.md` §9 |
| G5 | `UNCONTROLLED WHEN PRINTED. VERIFY REVISION BEFORE USE.` | Footer, with print date field | §4.3 |

### 5.2 Hardware

| ID | Note | Source |
|---|---|---|
| H1 | `THREADS PER ASME B1.1, CLASS 2A/2B UNLESS NOTED.` | [H1] |
| H2 | `CLEARANCE HOLES PER ASME B18.2.8 NORMAL FIT UNLESS NOTED.` | [H3] |
| H3 | `INSTALL <PEM P/N> OR EQUIV FROM <SIDE> PER MANUFACTURER. INSTALL AFTER <PLATING/GALV>; NOT AFTER PAINT OR POWDER.` | [H8] |
| H4 | `STAINLESS SHEET: USE SELF-CLINCHING HARDWARE RATED FOR STAINLESS (A286 OR 400 SERIES). DRILL OR PUNCH HOLES; DO NOT PLASMA CUT.` | [H9] [H10]; second sentence is company practice |
| H5 | `BOLTING: ASTM F3125 GR <A325/A490>, <PLAIN/HDG PER F2329>, JOINT TYPE <SNUG-TIGHT/PRETENSIONED/SLIP-CRITICAL> PER RCSC SPECIFICATION 2025.` | [R1] |
| H6 | `TAP AFTER GALVANIZING.` or `MASK THREADS FOR GALVANIZING.` | B1.1 §7 on coating accommodation [H1]; company practice |

### 5.3 Weld (adds to `standards-forming-welding.md` §3.8)

| ID | Note | Source |
|---|---|---|
| W1 | `WELD PER <AWS D1.1:2025 / SHOP PROCEDURE SP-xx>. WELD SYMBOLS PER AWS A2.4.` | Existing welding reports |
| W2 | `REMOVE GALVANIZING 1 IN MIN EACH SIDE OF WELD ZONE, BOTH SIDES, BEFORE WELDING. REPAIR PER ASTM A780.` | [G15] [G17] |
| W3 | `STAINLESS: USE STAINLESS-ONLY BRUSHES AND WHEELS.` | A380 iron contamination [P5] |

### 5.4 Finish and galvanize

| ID | Note | Source |
|---|---|---|
| F1 | `FINISH: NONE.` | — |
| F2 | `HOT-DIP GALVANIZE AFTER FABRICATION PER ASTM A123/A123M. DESIGN PER ASTM A385. VENT AND DRAIN HOLES AS SHOWN; DO NOT PLUG.` | [G1] [G5] [G7] |
| F3 | `HARDWARE: HOT-DIP GALVANIZE PER ASTM A153/A153M.` | [G4] |
| F4 | `GALVANIZE REPAIR PER ASTM A780, <ZINC-RICH PAINT / SOLDER / METALLIZE>.` | [G17] |
| F5 | `DUPLEX: HDG PER A123, THEN <PAINT PER D6386 / POWDER PER D7803>. NO QUENCH OR CHROMATE AFTER GALVANIZING.` | [G19] [G20] |
| F6 | `SURFACE PREP SSPC-SP <6/10>. PRIMER <PRODUCT>, <x-y> MILS DFT PER SSPC-PA 2.` | [P1] [P6] |
| F7 | `STAINLESS: <PICKLE AND> PASSIVATE PER ASTM A967, <NITRIC/CITRIC> TREATMENT, VERIFY BY PRACTICE <A-G>.` | [P4] [P5] |
| F8 | `AR PLATE: DO NOT HOT-DIP GALVANIZE. DO NOT HEAT ABOVE 400 °F.` | [G21]; welding report |

### 5.5 Inspection

| ID | Note | Source |
|---|---|---|
| I1 | `FIRST ARTICLE INSPECTION REQUIRED AT EACH NEW REVISION. RECORD ALL DIMENSIONS.` | §4.4 |
| I2 | `CRITICAL CHARACTERISTICS MARKED ◇ TO BE RECORDED ON TRAVELER.` | Company practice |

---

## What a shop like this should adopt

1. **A hardware table in the drawing templates:** tap drills (OSG 75%), B18.2.8 clearance
   (normal), RCSC structural holes, and 82°/90° countersink rule, kept as one controlled sheet.
2. **A self-clinching rule:** fastener type by sheet material (steel S/CLS; stainless SP/FH4 or
   A286), holes punched, drilled or laser-cut to +.003/−.000 in, install after
   plating/galvanizing, never after powder.
3. **A galvanizing design checklist** used before any A123 part is released: vents, drains,
   lapped areas (with the vent table), similar thicknesses, chemistry from the MTR, no AR or Q&T
   plate, galvanizer consulted on hang points.
4. **The `Finish` value list in §2.6** as a SOLIDWORKS custom property drop-down, mapped one-to-one
   to the ERP field and to notes F1–F8.
5. **Bolting notes that name the RCSC 2025 joint type,** with pretensioned joints for vibrating
   equipment, and no single torque value as the pretension method.
6. **A chromium (VI) exposure determination** for stainless welding and plasma cutting, kept on
   file and refreshed when processes change [O1]; fume extraction at stainless and galvanized
   welding; a written hot-work permit outside the weld bays.
7. **A one-page document-control procedure** that maps ISO 9001:2026 7.5 and 8.3 to the release
   folder, the revision log and the ERP part revision approval, plus a gauge list and an
   NCR/deviation form (or the ERP's DMR and Corrective Action, if licensed).
8. **Update the QMS wording** (maintain/retain → available/evidence) at the next review if the
   shop is certified; plan the 2026 transition audit before 2029-09-30.

---

## Questions this raises for the owner

1. Is the company ISO 9001 certified, and if so, when is its transition audit to ISO 9001:2026?
   *(Certificate and certification body's audit schedule.)*
2. Which parts are hot-dip galvanized after fabrication, and does any of them include AR plate?
   *(Purchase orders to the galvanizer; ERP part routings with an outside galvanizing operation.)*
3. Which galvanizer is used, and what are its hang-point and maximum kettle-size limits?
   *(The galvanizer's quote sheet or website; purchasing.)*
4. Are self-clinching fasteners installed in stainless or galvanized parts today, and how are
   their holes made? *(Shop floor; nest programs in the nesting software; hardware on ERP BOMs.)*
5. Do any products use structural bolted joints (frames, supports for vibrating equipment), and
   is a joint type specified? *(Assembly drawings; customer specifications.)*
6. Has an exposure assessment for chromium (VI), manganese and zinc fume been done, and when?
   *(Safety records; insurance loss-control reports; the industrial hygienist's report if one
   exists.)*
7. Which plasma table has which fume control (water or downdraft), and has noise been measured
   at each operator station? *(Maintenance records; the table manufacturers' manuals.)*
8. Does the ERP license include the quality assurance module (Nonconformance, Inspection
   Processing, DMR, Corrective Action)? *(The ERP's module list under system administration, or
   the account manager.)*
9. Who approves a drawing for release, and who approves a deviation? *(Org chart; any existing
   quality manual.)*
10. Are measuring tools on a calibration list today? *(QC area; any calibration certificates.)*
11. Is stainless work pickled and passivated in-house or sent out, and to which treatment?
    *(Outside-process POs; shop chemicals list.)*

---

## Not found or unverified

- **NFPA 51B-2024 fire-watch duration** and the 2024 reduction provision: secondary sources only.
- **ASTM A384, A143, D7396, F2329, A563, F436** current editions: not checked.
- **ISO 8501-1** current edition beyond 2007; SSPC/AMPP current dates for each SP: secondary only.
- **ASME B18.2.8 table values:** taken from three agreeing secondary reproductions, not the
  standard.
- **ACGIH manganese TLVs** and any OSHA rulemaking on manganese: not checked.
- **Plasma-cut holes for self-clinching fasteners in stainless:** no maker statement found.
- **Weld nut** primary data (projection weld nut standards, galvanizing after welding): not
  researched.
- **AWS D1.1:2025 Clause 9 text on coated stud bases:** from a secondary summary only.
- **A mill statement (SSAB or other)** that hot-dip galvanizing is not allowed on its AR plate:
  not read; the hardness loss comes from a published test [G21].
- **Galvanizing perforated plate after fabrication** (hole bridging, minimum hole size): not found
  in AGA pages read.
- **Whether ISO 9001:2026 changed 4.3 applicability or 7.1.5** in substance: UKAS gap table rows
  for those clauses were not in the extract read.
- **Current Epicor Kinetic help** for quality and Engineering Workbench: only an older Epicor user
  guide (third-party hosted) and Epicor's product page were read.

---

## Sources

All read 2026-12-04.

### Hardware

| ID | Source | URL |
|---|---|---|
| H1 | ASME B1.1-2024 front matter and contents (ASME) | https://www.asme.org/wwwasmeorg/media/codes-standards/find-codes/c-t_b1_1_2024.pdf |
| H2 | ASME, B1.1 product page | https://www.asme.org/codes-standards/find-codes-standards/b1-1-unified-inch-screw-threads-un-unr-thread-form |
| H3 | ASME, B18.2.8 product page | https://www.asme.org/codes-standards/find-codes-standards/b18-2-8-clearance-holes-bolts-screws-studs |
| H4 [S] | Clearance hole tables reproducing B18.2.8 (three agreeing) | https://www.dispersetech.com/blog/post/clearance-hole-chart.html ; https://www.indfastpro.com/products/screws/clearance-hole-chart-inch-asme-b18-2-8/ ; https://tabelic.com/drills-holes/clearance-hole-chart/ |
| H5 | OSG USA, *Tapping Guide Vol. 3*, tap drill sizes (2024) | https://res.cloudinary.com/osg-usa-inc/image/upload/v1717093846/Literature/03%20-%20Charts%20and%20Guides/OSG_-_Chart_-_Tap_Drill_Size_and_Pitch_Diameter_Limit_-_Vol_3_-_2024_-_IA.pdf |
| S-TAP | Guhring, UNC/UNF tap drill sizes | https://guhring.com/media/support/Tapping-Tap-Drill-Sizes-UNC-UNF.pdf |
| H6 | ASME B18.6.3-2010 front matter (ASME) | https://files.asme.org/Catalog/Codes/PrintBook/28994.pdf |
| H7 [S] | Eugene Fastener, countersink guide 82° vs 90° | https://www.eugenefast.com/home/page/resources/flat-head-socket-screw-countersink-guide |
| H8 | PennEngineering, *Self Clinching Fastener Handbook* (2025) | https://www.pemnet.com/wp-content/uploads/sites/2/2025/10/Handbook-10-13-25.pdf |
| H9 | PennEngineering, *Fasteners for Use in Stainless Steel Sheets* data sheet | https://www.pemnet.com/wp-content/uploads/sites/2/2022/06/ssdata.pdf |
| H10 | PennEngineering tech sheet, stainless steel sheets (2019) | https://www.pemnet.com/wp-content/uploads/sites/2/2022/06/Stainless_Steel_Sheets.pdf |
| H11 | PennEngineering tech sheet, surface finishing sheet-metal assemblies (2019) | https://www.pemnet.com/wp-content/uploads/sites/2/2022/06/Surface_Finish.pdf |
| H12 | PennEngineering catalog, SP-M3-1 | https://catalog.pemnet.com/en-us/item/ts-all-for-installing-into-stainless-steel-type-sp/ls-clss-cla-sp-self-clinching-nuts-types-sp-metric/sp-m3-1 |
| H13 | PennEngineering tech sheet, fastener finish (2019) | https://www.pemnet.com/wp-content/uploads/sites/2/2022/06/Fastener_Finish.pdf |
| H14 | Stanley Engineered Fastening, POP Avdel rivet nuts catalog (2018) | https://www.stanleyengineeredfastening.com/-/media/Web/SEF/Resources/Docs/Avdel/KC-SEF214-Rivet-Nuts-Catalogue_ENGLISH_Jan-2018-Screen-file_1.pdf |
| H15 | Stanley Engineered Fastening, Avdel Thin Sheet Nutsert | https://www.stanleyengineeredfastening.com/en/fasteners/rivet-nuts/avdel-thin-sheet-nutsert |
| H16 | AWS C5.4-93 preview, *Recommended Practices for Stud Welding* | https://pubs.aws.org/Download_PDFS/C5.4-93errataPV.pdf |
| H17 [S] | Cutlass Fasteners, arc stud welding | https://www.cutlass-studwelding.com/technical/arc-stud-welding/ |
| H18 | AWS D1.1/D1.1M:2025 preview | https://pubs.aws.org/Download_PDFS/D1.1-D1.1M-2025WebPV.pdf |
| H19 | AWS D19.0-72 preview, *Welding Zinc-Coated Steel* | https://pubs.aws.org/Download_PDFS/WZC-D19.0-72PV.pdf |
| S-D1.1 summary [S] | Supplier summary of D1.1:2025 Clause 9 | https://www.sinostoneltd.com/wp-content/uploads/2026/03/stud-welding-aws-d1-1-guide-sinostoneltd.pdf |
| R1 | RCSC, *Specification for Structural Joints Using High-Strength Bolts*, June 5, 2025 | https://boltcouncil.org/files/2025RCSCSpecification.pdf |
| R2 | RCSC documents page | https://boltcouncil.org/documents.html |

### Finishes

| ID | Source | URL |
|---|---|---|
| G1 | ASTM store, A123/A123M-24 | https://store.astm.org/a0123_a0123m-24.html |
| G2 | AGA, Overview of ASTM A123/A123M | https://galvanizeit.org/knowledgebase/article/astm-a123-a123m |
| G3 | AGA, 2024 revision of ASTM A123 | https://galvanizeit.org/knowledgebase/article/2024-revision-of-astm-a123 |
| G4 | ASTM store, A153/A153M-23 | https://store.astm.org/a0153_a0153m-23.html |
| G5 | ASTM store, A385/A385M-22 | https://store.astm.org/a0385_a0385m-22.html |
| G6 | AGA, HDG industry specification updates (2025) | https://galvanizeit.org/knowledgebase/article/hdg-industry-specification-updates |
| G7 | AGA, Venting and drainage | https://galvanizeit.org/design-and-fabrication/design-considerations/venting-and-drainage |
| G8 | AGA, Overlapped surfaces | https://galvanizeit.org/design-and-fabrication/fabrication-considerations/overlapped-surfaces1 |
| G9 | AGA, Intermittent welding prior to HDG (2026) | https://galvanizeit.org/knowledgebase/article/intermittent-welding-prior-to-hdg |
| G10 | AGA, Distortion and warping | https://galvanizeit.org/design-and-fabrication/design-considerations/distortion-and-warping |
| G11 | AGA, *Design of Products to be Hot-Dip Galvanized After Fabrication* (2023) | https://galvanizeit.org/uploads/publications/Design_of_Products_to_be_Hot-Dip_Galvanized_After_Fabrication.pdf |
| G12 | AGA, Steel selection | https://galvanizeit.org/design-and-fabrication/design-considerations/steel-selection |
| G13 | AGA, Evaluating steel chemistry prior to galvanizing | https://galvanizeit.org/knowledgebase/article/evaluating-steel-chemistry-prior-to-galvanizing |
| G14 | AGA, Bend diameters | https://galvanizeit.org/design-and-fabrication/design-considerations/bend-diameters |
| G15 | AGA, Welding galvanized steel | https://galvanizeit.org/design-and-fabrication/fabrication-considerations/welding/welding-galvanized-steel |
| G16 | AGA, Vent/drain holes for tubular articles | https://galvanizeit.org/knowledgebase/article/vent-drain-holes-for-tubular-articles-with-many-parallel-components |
| G17 | ASTM store, A780/A780M-20 | https://store.astm.org/a0780_a0780m-20.html |
| G18 | ASTM work item WK99555 (A780 revision) | https://www.astm.org/membership-participation/technical-committees/workitems/workitem-wk99555 |
| G19 | ASTM store, D7803-25 | https://store.astm.org/d7803-25.html |
| G20 | ASTM store, D6386-22 | https://store.astm.org/d6386-22.html |
| G21 | Šmak et al., "The Influence of Hot-Dip Galvanizing on the Mechanical Properties of High-Strength Steels", *Materials* 14(18):5219 (2021), peer-reviewed | https://www.mdpi.com/1996-1944/14/18/5219 |
| G22 | AASHTO/NSBA S8.3-2022 Hot-Dip Galvanizing Specification (via AISC) | https://www.aisc.org/media/a5rfybzm/s83-2022-hot-dip-galvanizing-specification.pdf |
| S-HDG [S] | Article quoting A123 §6.2/6.4 responsibility text | https://www.hotdipgalvanizing.com/technical-resources/surface-preparation-responsibilities-painting-powder-coating-hdg |
| S-SSAB | SSAB, *Thermal Cutting of Hardox and Strenx* (search extract only) | https://www.ssab.com/en/-/media/files/en/general-multibrand/ssab-cutting-of-hardox-and-strenx-v2-2016.pdf |
| P1 | AMPP, SC 05 Surface Preparation | https://www.ampp.org/standards/sc-05-surface-preparation |
| P2 [S] | Australasian Corrosion Association, steel surface preparation standards (2023) | https://www.corrosion.com.au/steel-surface-preparation-standards/ |
| P3 [S] | MontiPower, SSPC surface preparation guide (2026) | https://montipower.com/blogs/insights/surface-preparation-standards-complete-guide |
| P4 | ASTM store, A967/A967M-25 | https://store.astm.org/a0967_a0967m-25.html |
| P5 | ANSI webstore, ASTM A380/A380M-25 | https://webstore.ansi.org/standards/astm/astma380a380m25 |
| P6 | ASTM store, D7091-22 | https://store.astm.org/d7091-22.html |
| P7 | ASTM store, D3359-23 | https://store.astm.org/standards/d3359/ |

### Safety

| ID | Source | URL |
|---|---|---|
| O1 | OSHA, 29 CFR 1910.1026 Chromium (VI) | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026 |
| O2 | OSHA 3373, *Hexavalent Chromium* | https://www.osha.gov/sites/default/files/publications/OSHA-3373-HEXAVALENT-CHROMIUM.pdf |
| O3 | OSHA FS-3647, *Controlling Hazardous Fume and Gases during Welding* (2013) | https://www.osha.gov/sites/default/files/publications/OSHA%5FFS-3647%5FWELDING.pdf |
| O4 | OSHA CPL 02-02-074 | https://www.osha.gov/sites/default/files/enforcement/directives/CPL_02-02-074.pdf |
| O5 | OSHA, 29 CFR 1910.1000 Table Z-1 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1000TABLEZ1 |
| O6 | OSHA, 29 CFR 1910.252 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.252 |
| O7 | AWS, ANSI Z49.1:2021 (free download) | https://pubs.aws.org/content/free_downloads/AWS-Z49-2021.pdf |
| O8 | AWS Safety and Health Fact Sheet No. 25, *Metal Fume Fever* (November 2025) | https://aws-p-001-delivery.sitecorecontenthub.cloud/api/public/content/Fact-Sheet-No.25 |
| O9 | Hypertherm, *Safety and Compliance Manual* 806690 rev 9 (July 2023) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104686 |
| O10 | Hypertherm, HSD130 acoustic noise measurements | https://www.hypertherm.com/Download?fileId=HYP106546&zip=False |
| O11 | Hypertherm blog, water or downdraft fume control (2018) | https://www.hypertherm.com/resources/more-resources/blogs/fume-control/ |
| O12 | ANSI webstore, NFPA 51B-2024 | https://webstore.ansi.org/standards/nfpa/nfpa51b2024 |
| O13 | ANSI webstore, ANSI Z49.1:2021 | https://webstore.ansi.org/standards/aws/ansiz492021 |
| S-51B [S] | Secondary summaries of NFPA 51B fire watch | https://fastfirewatchguards.com/education-and-research/nfpa-standards/nfpa-51b-hot-work/ |

### Quality

| ID | Source | URL |
|---|---|---|
| Q1 | ISO, ISO 9001:2026 page | https://www.iso.org/standard/9001 |
| Q2 | ISO news, 2026-09-16 | https://www.iso.org/news/2026/09/ISO9001-2026 |
| Q3 | ISO/TC 176 news, transition guidance (2026-09-23) | https://committee.iso.org/sites/tc176/home/news/content-left-area/news-and-updates/news.html |
| Q4 | UKAS, high-level gap analysis 2015 vs 2026 (September 2026) | https://www.ukas.com/wp-content/uploads/2026/09/2026.09.16-Technical-Bulletin-QMS-ISO-9001-transition-Gap-analysis.pdf |
| Q5 | ANSI preview of DS/EN ISO 9001:2026 (foreword, contents) | https://webstore.ansi.org/preview-pages/DS/preview_M395360CURES.pdf |
| Q6 [S] | Vanguard, ISO 9001 7.5 Documented information | https://www.iso9001help.co.uk/7.5-Documented-Information.html |
| S-VG [S] | Vanguard, ISO 9001 8.3.6 | https://www.iso9001help.co.uk/8.3.6-Design-and-Development-Changes.html |
| S-ADV [S] | Advisera, ISO 9001:2015 vs 2026 | https://advisera.com/articles/iso-9001-2015-vs-9001-2026-main-differences/ |
| S-GD [S] | Governance Docs, ISO 9001:2026 changes | https://governancedocs.com/iso-9001-2026-changes/ |
| Q7 | ASME, Y14.100 product page | https://www.asme.org/codes-standards/find-codes-standards/y14-100-engineering-drawing-practices |
| Q8 [S] | Epicor ERP Application User Guide part 2 (10.0.700, third-party hosted) | https://www.ssh.com.mx/ftp_fiel/EPICOR%20Manuales/EpicorApplication_UserGuide_Part2of2_100700.pdf |
| Q9 | Epicor, Kinetic product data management page | https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/product-data-management/ |
