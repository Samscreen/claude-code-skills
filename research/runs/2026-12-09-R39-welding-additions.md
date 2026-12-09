# Verification: R39 welding spring wire, 304 spring wire and tool steel, thick AR plate, and cut edges (2026-12-09)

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
# Welding spring wire, tool steel and thick AR plate, and welding thermally cut AR edges (R39, 2026-12-09)

This run adds to R33-R38 and the `welding-procedures` module, which already cover A36, A572-50,
A514, AR400-AR500 and Hardox in general, AR mill tables to about 2 in, the hook-strip fillet on
Hardox, and why high-carbon screen wire cracks under an arc (R36 §2). It covers only what was
missing: (1) music wire (A228), A313 304 spring wire, welds across stressed wire, and what spring
and wire makers do instead; (2) repair and build-up of A2, D2, O1, S7, H13 and 4140-class prehard
tooling from the tool-steel makers; (3) SSAB's full thick-plate table, 1.25-5 in (32-127 mm), its
interpass and heat-input limits, and the grades that take only austenitic filler; (4) how far to
grind a plasma-cut or oxyfuel-cut AR edge before welding.

**Source marking.** Unmarked sources are primary (maker's data sheet, guide or page; a standard
body; a government agency). [S] marks a secondary source; [S host] a maker's document hosted by
someone else. "(inference)" marks a conclusion drawn here. "Needs the standard" marks a value only
in a paid standard. Every source was read on 2026-12-09.

## 1. Welding near or onto spring wire

### 1.1 Can it be welded?

| Wire | Strength from | What a weld does | Verdict | Source |
|---|---|---|---|---|
| A228 music wire, C 0.70-1.00 % | Cold drawing, 230-399 ksi (R33-FW) | Martensite and lost temper. Sumitomo: piano, hard-drawn and oil-tempered wires are "susceptible to quenching cracks"; when "heat-treated after welding, the welded sections are often affected by welding heat and are reduced in strength" | Not where it carries load | [SEI], R36 §2 |
| A227 hard-drawn, A229 oil-tempered | Drawing, or quench and temper | Same | Same | [SEI], R36 §2 |
| A313 Type 304, spring temper | Cold drawing only, 130-325 ksi (R33-FW) | No martensite, but the HAZ anneals: "a cold worked material does not retain its strength upon annealing or welding" [IMOA]. Annealed 304: 75 ksi (515 MPa) minimum tensile [ATI] | Weldable; the weld zone is no longer spring wire | [IMOA] [ATI] |

The SCI/IMOA design manual takes a cold-worked stainless HAZ "as the ultimate strength of the
annealed parent material" [SCI]. So a weld on A313 304 wire keeps roughly a quarter to a half of
the drawn strength at the HAZ (inference).

### 1.2 Why a weld across stressed wire fails

- **Wire standards forbid welds in finished drawn wire.** ASTM A416 strand allows welds only
  "prior to or at the size of the last thermal treatment"; "There shall be no welds in the wire
  after it has been drawn through the first die", apart from stranding-line butt welds, one per
  150 ft (45 m) (quoted in [NYSDOT]). Caltrans: "Under no circumstances should welding of joints
  in strands or wires be allowed in the field", and arc welding near prestressing steel needs
  case-by-case approval [Caltrans]. ASTM A821 hard-drawn wire, C 0.50-0.85 % (screen-wire
  chemistry), requires no welds or joints in the finished wire (clause 4.4; needs the standard)
  [A821].
- **Spring makers refuse.** Tokai Spring: "Generally, spring makers do not weld the springs"; if
  unavoidable, weld "only on the part where no load is generated" [Tokai]. Fusehatsu: welded
  springs "harden due to the heat effect and cause cracks", and even a brazed joint on 3.5 mm 60C
  wire "hardens and breaks easily" [Fusehatsu]. Eaton Detroit Spring: "You shouldn't even weld
  near your springs"; spatter makes "a 'stress riser'" [Eaton].
- **A weld is a fatigue detail.** AISC 360-22 Table A-3.1 thresholds: plain base metal
  (Category A) 24 ksi (170 MPa); a short fillet-welded attachment under 2 in (Category C) 10 ksi
  (69 MPa); plug welds and intermittent-fillet ends (Category E) 4.5 ksi (31 MPa) [AISC]. These are
  structural-steel tables; none for wire was found. Spring wire works at a large share of its
  150-400 ksi tensile, so a weld on the working span is far outmatched (inference), the wire-scale
  form of module fact `weld-fatigue-grade`.
- **The HAZ is where it breaks.** Even Sumitomo's bainitic wire, built to be welded, broke "at a
  heat-affected zone 0.2 mm to 0.5 mm distant from the welded seam" [SEI].

### 1.3 Resistance welding, 304 to carbon steel, and what makers do instead

- **Resistance and spot welding:** R36 §2.4 holds the published practice (Bison's preheat, weld
  and held post-heat to pearlite; Pan and Watt's post-heat schedule; the Zwickau temper pulses;
  Haver & Boecker's spot welds on the shroud sheet). New here: Sumitomo names the industry's way
  round it, "adhesive joining and brazing, or to increase the number of parts, instead of welding"
  [SEI]; SSAB lists spring steels among "steels that are difficult to weld" that 307 or 309 can
  join [SSAB-HB]. No spot-weld schedule for A227, A228 or A229 was found.
- **304 wire to carbon steel takes 309L.** Hobart: "when joining 304L stainless steel to mild
  steel, the most commonly recommended filler metal is 309L"; limit heat input to limit dilution
  [Hobart-SS]. "Never use 308 to join austenitic stainless steel to plain carbon or low alloy
  steel": below about 17Cr/7Ni it cracks. 312 (over 25 FN) resists cracking better than 309L
  (7-12 FN) but is avoided above 800 °F service [Hobart-DM]. Lincoln: 309L "would give the best
  results" [Lincoln-SS]; ESAB agrees [ESAB-309]. Weld 304 without preheat at low heat input; its
  carbides form at 800-1600 °F (427-871 °C) [Lincoln-SSG].
- **Austenitic filler doesn't rescue high-carbon wire.** Hobart, on hardenable members: in
  restrained joints "the heat-affected zones ... would be prone to hydrogen-related cracking"
  [Hobart-DM]. The wire's own HAZ still forms martensite under 309L or 312 (inference).
- **Instead of welding wire,** hook makers use a sheet shroud, a wire-formed hook, or welds in the
  hook body off the working span (R36 §1).

## 2. Welding tool steels for repair and build-up

### 2.1 Makers' preheat and post-weld treatment

°F with °C as printed. "Maintain" is the minimum held during welding.

| Grade (maker's name) | Condition | Preheat / maintain | Post-weld | Source |
|---|---|---|---|---|
| **O1** (Uddeholm Arne) | Annealed or hardened | 440 ± 50 °F (225 ± 25 °C) | Hardened: temper 50 °F (25 °C) below last temper, 2 h, never below 390 °F. Annealed: soft anneal, or 1380 °F (750 °C) 2 h | [U-Arne] |
| O1 (Böhler K460, 1.2510) | Hardened | 390-480 °F (200-250 °C) | Slow cool, furnace or blanket | [BW140] |
| **A2** (Uddeholm Rigor) | Either | 480 ± 50 °F (250 ± 25 °C) | As O1 | [U-Rigor] |
| A2 (Crucible Airkool; Swiss Steel 2363 the same) | Annealed | 700-900 °F (370-480 °C), maintain 700 °F | Reanneal, or 1400 °F (760 °C) 6 h | [Cru-A2] [S host] [SS-A2] |
| A2 (same) | Hardened | 25-50 °F below original temper, 300 °F (150 °C) minimum | Cool to 150 °F, temper 25 °F below | [Cru-A2] [SS-A2] |
| A2 (Böhler K305) | Hardened | 300 °F (150 °C) "fast repair", 1-2 layers; 390-480 °F build-up | If required 932 °F (500 °C) 4 h | [BW140] |
| **D2** (Uddeholm Sverker 21) | Either | 480 ± 50 °F (250 ± 25 °C) | As O1 | [U-Sv21] |
| D2 (Crucible Airdi 150; Swiss Steel 2379 the same) | Annealed | 700-900 °F (370-485 °C), maintain 700 °F | Reanneal, or 1425 °F (775 °C) 6 h | [Cru-D2] [SS-D2] |
| D2 (same) | Hardened | 25-50 °F below temper, 350 °F (175 °C) minimum | Cool to 150 °F, temper 25 °F below, 350 °F minimum | [Cru-D2] [SS-D2] |
| D2 (Böhler K110, 1.2379) | Hardened | 300 °F fast repair, 1-2 layers; 840-930 °F (450-500 °C) build-up | As K305 | [BW140] |
| **S7** (Crucible; Swiss Steel 2357 the same) | Annealed | 400-600 °F (205-315 °C), maintain 400 °F | Reanneal, or 1400 °F 6 h | [Cru-S7] [S host] [SS-S7] |
| S7 (same) | Hardened | 25-50 °F below temper, 350 °F minimum | Cool to 150 °F, temper 25-50 °F below | [Cru-S7] [SS-S7] |
| **H13** (Uddeholm Orvar Supreme) | Either | 625 ± 50 °F (330 ± 25 °C) | Temper 50 °F below last temper, 2 h | [U-Orvar] |
| H13 (Crucible Nu-Die V) | Either | 800-1000 °F (425-540 °C), maintain 700 °F | Retemper 25-50 °F below original, 1000 °F minimum | [Cru-H13] [S host] |
| H13 (Swiss Steel 2344) | Annealed 1000 °F; hardened 800-1000 °F | Maintain above 600 °F | Reanneal; or temper 25 °F below, 2 h minimum | [SS-H13] |
| H13 (Böhler W302) | Annealed 660-750 °F (350-400 °C); hardened 750-840 °F (400-450 °C) | — | Soft anneal 1560 °F; or stress relieve 45 °F below last temper, 2 h | [BW140] |
| **4140-class prehard brake-die steel**, 28-34 HRC (Swiss Steel 2312) | Prehardened | 600-700 °F, maintain 600 °F | Blanket-cool to 100-150 °F; post-heat 1000 °F, 1 h per inch of weld depth + 1 h; "Exceeding 1050°F could result in the loss of hardness" | [SS-BD] |
| Prehard 290-330 HB holder steel (Uddeholm Holdax) | Prehardened | 440 ± 50 °F (edition 10, 2025); 300-390 °F (edition 7) | Stress relieve large repairs 1020 °F (550 °C) | [U-Weld10] [U-Weld7] |
| **4130/4140**, general (Hobart) | Annealed or normalized preferred | Under 3/16 in none; 3/16-1/2 in 300-400 °F; 1/2-1 in 400-500 °F; over 1 in 600-800 °F | Bake-out 400-500 °F, 30-60 min per inch; stress relief 1050-1250 °F | [Hobart-41] |

**Hardened D2: three approaches (inference from the table).** Crucible and Swiss Steel stay
25-50 °F under the temper and keep hardness. Uddeholm preheats to 480 °F regardless, to stay
90-180 °F (50-100 °C) above the weld metal's martensite start: "The hardness drop must be accepted"
[U-Weld10]. Böhler splits it: 300 °F for one or two layers, 840-930 °F for build-up. Find the
die's tempering temperature first: a D2 die tempered at 400 °F softens under a 480 °F preheat; one
tempered at 1000 °F does not.

**Prehard 4140 (inference).** Lincoln's 4140/4340 stress relief of 1200 °F (650 °C), with cooling
under 150 °F/h to 200 °F [Lincoln-41] [S], runs past a prehard's temper; Swiss Steel caps the
post-heat at 1000-1050 °F [SS-BD]. Hobart: "anything over 25 Rc is difficult to weld" [Hobart-41].

### 2.2 Interpass, cooling and procedure

- **Interpass:** Uddeholm caps it at 270 °F (150 °C) above preheat, else "distortion, soft zones
  in and around or cracking"; cool 35-70 °F/h (20-40 °C/h) for 2 h, then air below 160 °F (70 °C)
  [U-Arne] [U-Weld10]. Böhler: 10-20 °C/h for 2 h, then 50 °C/h; short stringers of about 2 in
  (50-60 mm), hammered at once [BW140]. Crucible and Swiss Steel state only a minimum (maximum not
  found).
- **Finish hot:** "Partially welding, letting the tool cool down and then preheating later on to
  finish the job, is not to be recommended" [U-Weld10].
- **Procedure** [U-Weld10]: grind the crack to a 60° groove; penetrant-check; preheat the whole
  tool; first two layers small (2.5 mm electrode or TIG at 90 A maximum); at least two runs;
  temper at once.
- **Polarity:** Uddeholm: the TIG tungsten "is always connected to the negative terminal". Swiss
  Steel's brake-die sheet prints "TIG with D.C. positive polarity" [SS-BD], probably an error
  (inference).

### 2.3 Filler: matching electrodes against 312, 309 and nickel

| Choice | Use | Limits | Source |
|---|---|---|---|
| Matching tool-steel filler (Uddeholm Caldie, Calmax, QRO 90, Dievar; UTP 73 G2, 67S; Crucible "air hardening tool steel filler" for A2/D2, S7 or hot-work filler for S7, H11/H13 filler for H13) | Working surface; anything re-hardened or polished | Full preheat; 48-64 HRC as deposited | [U-Weld10] [Cru-D2] [Cru-S7] |
| Low-alloy "4140 or 4150 filler" | S7 "small repairs or welds away from the working surface" | Won't match face hardness | [Cru-S7] |
| E312 / ER312 (EN ISO "E 29 9 R") | Soft buffer, then hard cap; joints. Uddeholm edition 7: E312 on O1 and A2, about 300 HB | Lincoln: "Applications should be limited to 800°F (420°C)"; its 312 pages list "Tool Steels" | [U-Weld7] [Lincoln-312] |
| ERNiCrMo-3 | Buffer, listed with ER312 for A2, D2 and H13 | — | [U-Rigor] [U-Orvar] |
| Böhler soft deposits, about 220 HB or 180 HB, footnoted "Joint welding or buffer layer" | Initial layers "for a thick build up", then "finishing layers which give suitable hardness" | — | [BW140] |
| 309L | Tool-steel insert to mild-steel holder | Less crack-resistant than 312; suits service above 800 °F | [Hobart-DM] |

A 312 buffer under an H13 repair retempered at 1000 °F or more [Cru-H13] passes Lincoln's 800 °F
limit, although Uddeholm lists ER312 for Orvar (inference): prefer a nickel or matching buffer
there and ask the filler maker. Uddeholm marks Elmax and the Vanadis grades "Welding should
generally be avoided" [U-Weld10]; none of the five AISI grades is on such a list.

## 3. Thick AR and Hardox, 1.25 to 5 in

### 3.1 SSAB's thick-plate preheat, single plate thickness

Minimum preheat with unalloyed or low-alloy filler at 1.7 kJ/mm (43.2 kJ/in) or more, k included
[SSAB-web] [SSAB-W]. "Out" means outside SSAB's table.

| Grade | 1.25 in (31.8 mm) | 1.5 in (38.1) | 2 in (50.8) | 3 in (76.2) | 4 in (101.6) | 5 in (127) | Range | Max interpass |
|---|---|---|---|---|---|---|---|---|
| Hardox 400 | 167 °F (75 °C) | 167 | 347 (175 °C, from 50.1 mm) | 347 | out | out | to 100 mm | 437 °F (225 °C) |
| Hardox 450 | 257 (125 °C) | 257 | 302 (150 °C) | 302 | 302 | 302 | to 160 mm | 437 |
| Hardox 500 | 392 (200 °C) | 392 | 392 | 392 | 392 | out | to 103 mm | 437 |
| Hardox 500 Tuf | 257 | 302 (150 °C) | out | out | out | out | to 38.1 mm | 437 |
| Hardox 550 | 392 | 392 | 392 | out | out | out | to 65 mm | 437 |
| Hardox 600, low-alloy filler | out | out | out | out | out | out | 3-30 mm only | 437 |
| Hardox 600, austenitic filler | 212 (100 °C) | 212 | 212 | out | out | out | to 65 mm | 437 |
| Hardox HiAce | 302 (150 °C) | 347 | 347 | 392 | out | out | to 100 mm | 437 |
| Hardox HiTuf | out (from 40 mm) | out | 212 (100 °C) | 257 (125 °C) | 257 | 257 | 40-160 mm | 572 °F (300 °C); about 752 °F via WeldCalc |
| Hardox Extreme | austenitic only | — | — | — | — | — | 12-19 mm | 212 °F (100 °C); preheat also 100 °C |

Adjustments: add 25 °C (45 °F) at 1.0-1.69 kJ/mm, in high humidity, below 41 °F (5 °C) [SSAB-W],
and for "joints with very high levels of restraint" [SSAB-HB]; below 1.0 kJ/mm use WeldCalc (R37).
The thicker plate, or the grade needing the most preheat, governs [SSAB-W]. Only HiTuf "can be
stress relieved"; on other Hardox PWHT "may impair the mechanical properties" [SSAB-W].

### 3.2 Where thick plate leaves no window, and grades limited to austenitic filler

- **Hardox 500 and 550 from 30.1 mm (1.19 in):** at 1.0-1.69 kJ/mm or in a restrained joint, the
  preheat becomes 200 + 25 = 225 °C, equal to the 225 °C maximum interpass (inference). Weld at
  1.7 kJ/mm or more, use 307 or 309 (no preheat on these grades), or ask SSAB, as its handbook
  says when adjustments pass the maximum [SSAB-HB]. R37 §1.5 found this for 500; this adds 550 and
  restraint.
- **Hardox 600 over 30 mm** appears only in the austenitic table: treat it as austenitic-only
  (inference). The web table gives none to 10 mm and 100 °C at 10.1-65 mm [SSAB-web]; the 2026
  brochure's chart shows a 75 °C step before 100 °C [SSAB-W]. Use 100 °C until SSAB confirms.
- **Hardox Extreme:** austenitic filler only, exactly 100 °C preheat and interpass, and listed only
  to 19 mm (3/4 in).

### 3.3 Heat-input window for thick Hardox

| Limit | SSAB basis (k included) | GMAW/FCAW/SMAW arc energy (÷ 0.8) | SAW (k 1.0) | Source |
|---|---|---|---|---|
| Floor (below it, WeldCalc) | 1.0 kJ/mm = 25.4 kJ/in | 31.8 kJ/in | 25.4 kJ/in | [SSAB-W] |
| Tables hold without +25 °C | 1.7 kJ/mm = 43.2 kJ/in | 54.0 kJ/in | 43.2 kJ/in | [SSAB-W] |
| Maximum, 30 mm (1.18 in) and up | about 2.5 kJ/mm = 63.5 kJ/in | about 79.4 kJ/in | 63.5 kJ/in | R37 §1.5 |

So thick Hardox runs at about 54-79 kJ/in of GMAW arc energy: spray or pulsed stringers, or SAW
(inference). Only Cliffs HARDWEAR publishes North American heat-input columns (R37).

### 3.4 North American AR beyond 2 in

| Producer | Thick-plate guidance | Source |
|---|---|---|
| SSAB Americas AR400F | 300 °F (150 °C) to 2.00 in; nothing thicker | R37 §1.1 |
| Algoma AlgoTuf | Combined over 4 in: 400F 255/300 °F (low/high restraint); 450F 300/300; AlgoTuf 500 300/400 °F over 3 in combined | R37 §1.2 |
| Cleveland-Cliffs HARDWEAR | Combined 4 in at 30 kJ/in: 400F 250 °F; 450F and 500F 400 °F against a 400 °F maximum | R37 §1.3 |
| Nucor, CMC | No preheat numbers | R37 |

Two 2 in plates in a T-joint make 6 in combined, past every combined-thickness table (inference).
Thick North American AR needs the mill's written answer, or a CE calculation qualified by test
(module rule 4).

### 3.5 Hydrogen and buttering on thick plate

- **Hydrogen:** 5 ml/100 g or less with unalloyed or low-alloy filler; joint free of rust, oil and
  frost; root gap at most 3 mm (1/8 in); starts and stops 2-4 in (50-100 mm) from corners; on
  double-V joints over 25 mm, shift the root about 5 mm off center [SSAB-W]. SSAB sets no hydrogen
  limit for austenitic filler, which "dissolves hydrogen to a larger extent" [SSAB-HB]. Inspect
  16-48 h after welding (module fact `weld-crack-delay`).
- **Bake-out:** none found from SSAB, Algoma, Cliffs or Nucor. Hobart's 400-500 °F bake-out is for
  4130/4140 [Hobart-41] and sits near Hardox's 437 °F maximum; don't transfer it unasked
  (inference).
- **Buttering:** SSAB wants a 307 (first) or 309 buffer under hardfacing, and austenitic filler to
  join Hardox to manganese, stainless or spring steel [SSAB-HB]. Hobart butters the carbon-steel
  member with 309L, 310 or 312 "where other procedures have failed" [Hobart-DM]. SSAB's catch:
  "Flame cutting in joints welded with stainless austenitic consumables is not possible" [SSAB-HB].

## 4. Welding plasma-cut and oxyfuel-cut AR edges

| Edge | What is on it | Remove before welding | Source |
|---|---|---|---|
| Any thermal cut, Hardox or Strenx | "an oxide or a nitrite layer and a carbonized layer", about 0.2 mm (0.008 in) total | Grind ("usually by grinding") | [SSAB-HB] [SSAB-W] |
| Air or nitrogen plasma, carbon steel | Nitride that "can cause porosity in welds" | "generally 0.006 to 0.010 in. thick and thus easy to remove"; "a few passes ... with a flap disc" | [Hyp-gas] [Colt] [S] |
| Oxygen plasma, carbon steel | "the cleanest and most weld-friendly edges" | Dross only | [Hyp-WR] |
| Plasma, AR wear plate | "some slight softening, usually less than 0.010 in. from the edge" | Nothing extra; the weld HAZ overruns it (inference) | [Colt] [S] |
| Oxyfuel, Hardox | HAZ 4-10 mm (0.16-0.39 in), kerf 2-5 mm | The surface layer; SSAB doesn't ask for the whole cut HAZ (not found) | [SSAB-HB] |

**Grind about 0.010 in (0.25 mm) to bright metal**, which clears SSAB's 0.2 mm and the nitride
depth (inference). Algoma asks for ground or machined flame-cut edges under dynamic load or
restraint (R35-WP §6.1). Separately, SSAB warns cut-edge cracks "will become visible between 24
hours and up to several weeks after the cutting", more on hard and thick plate [SSAB-HB]: cut
with SSAB's cutting preheat (R34-FE), slow-cool cut parts "stacked together while still warm ...
covered with an insulating blanket" [SSAB-HB], and inspect thick oxyfuel-cut bevels by MT or PT
before welding (inference). D1.1's roughness and gouge limits for thermally cut preparations need
the standard; oxygen gouging of quenched-and-tempered steel is barred (R35-WP §6.1).

## Issues and resolutions

| Problem | Cause | Fix | Source |
|---|---|---|---|
| Hook wire breaks beside a tack | Martensite or soft HAZ on the working span, plus a weld-toe notch | Welds off the working span; shroud, wire-formed hook, or weld in the hook body | [Tokai] [SEI] [AISC], R36 |
| Weld or braze on music wire cracks | Quench hardening; braze heat hardens 60C wire too | Mechanical or adhesive joint; a joint that carries no load | [SEI] [Fusehatsu] |
| 304 spring-wire weld yields | HAZ anneals toward 75 ksi | Weld where load is low; size on annealed strength | [IMOA] [ATI] [SCI] |
| 304 wire to carbon steel cracks | 308 diluted below about 17Cr/7Ni | 309L; 312 below 800 °F service | [Hobart-DM] [Hobart-SS] |
| 309L on high-carbon wire still cracks | HAZ martensite in the wire | Don't weld A227, A228 or A229 under load | [Hobart-DM] |
| Tool steel cracks on cool-down | Welded cold, or cooled part-way and reheated | Full preheat, finish hot, slow cool, temper at once | [U-Weld10] |
| Hardened D2 or A2 die softer after repair | Preheat above the last temper | Ask the temper; Crucible and Swiss Steel stay 25-50 °F below | [Cru-D2] [U-Weld10] |
| Prehard brake die soft after stress relief | Post-heat over about 1050 °F | 1000 °F post-heat, not the 1200 °F structural relief | [SS-BD] [Lincoln-41] [S] |
| 312 buffer under hot-work repair embrittles | Retemper above 312's 800 °F limit | Nickel or matching buffer; ask the filler maker | [Lincoln-312] (inference) |
| Tungsten erodes on tool-steel TIG | DC positive, as Swiss Steel prints | DCEN | [U-Weld10] [SS-BD] |
| Thick Hardox 500/550: no preheat-interpass window | 200 + 25 = 225 °C maximum | ≥1.7 kJ/mm, 307/309, or ask SSAB | [SSAB-W] [SSAB-HB] |
| No preheat for Hardox 600 over 30 mm | Low-alloy table stops at 30 mm | Austenitic filler at 100 °C | [SSAB-web] |
| Hardox Extreme welded with E7018 | Not in the low-alloy table | Austenitic only, 100 °C preheat and interpass | [SSAB-web] [SSAB-W] |
| Porosity at air-plasma edges | Nitride layer | Grind about 0.010 in, or cut with oxygen plasma | [Hyp-gas] [Colt] [S] |
| Crack in a bevel found after welding | Delayed cut-edge crack | Slow-cool cut parts; inspect bevels first | [SSAB-HB] |
| Bad austenitic weld won't flame-cut | Stainless weld metal | Plasma or arc-gouge, then grind | [SSAB-HB] |

## Gaps

- **Spot-weld schedules for A227, A228 and A229 screen wire:** not published. Trial on the shop's
  welder with a bend test and hardness traverse per wire lot.
- **Fatigue of high-carbon wire with a weld or attachment:** no wire-specific data; AISC categories
  are proxies. Fatigue-test a hooked panel, or ask the wire mill.
- **ASTM A821 and A416 clause text:** needs the standard; quotes here come via a DOT provision.
- **Hardox 600 austenitic preheat at 10-30 mm:** web table and 2026 brochure disagree. Ask SSAB or
  run WeldCalc.
- **Thick North American AR over 2 in, and combined thickness over 4 in:** not published. Get the
  mill's written answer, or calculate by CE and qualify.
- **Hydrogen bake-out for AR plate:** no mill guidance. Ask SSAB and Algoma.
- **AWS D1.1 cut-surface roughness and gouge limits:** need the standard.
- **4340 prehard from a steel maker,** and a **maximum interpass from Crucible or Swiss Steel:** not
  found; use Uddeholm's +270 °F rule (inference). Confirm Swiss Steel's "D.C. positive" TIG line.

## Earlier runs checked

No earlier claim was found wrong. Refinements: R35-WP §6.2's Hardox 400 figure of 347 °F for
1-1/2 to 2-1/2 in applies only from 50.1 mm; SSAB asks 167-212 °F below that [SSAB-web]. Module
fact `weld-austenitic-no-preheat`: Hardox 600 needs no preheat to 10 mm with austenitic filler
[SSAB-web].

## Sources

- [AISC] AISC 360-22, Appendix 3, Table A-3.1 (free PDF): https://www.aisc.org/aisc/publications/current-standards/aisc-360
- [A821] ASTM A821/A821M-21 store page: https://store.astm.org/a0821_a0821m-21.html
- [ATI] ATI 302/304/304L/305 data sheet: https://www.atimaterials.com/Products/Documents/datasheets/stainless-specialty-steel/austenitic/ati_302_304_304l_305_tds_en2_v1.pdf
- [BW140] voestalpine Böhler Welding, *Welding in Tool Making*, BW140 E, 11.2010: https://www.voestalpine.com/highperformancemetals/app/uploads/sites/249/productdb/api/bw140e_welding-in-tool-making.pdf
- [Caltrans] Caltrans, *Prestress Manual*, Section 4: https://dot.ca.gov/-/media/dot-media/programs/engineering/documents/structureconstruction/ps/ps-section4-a11y.pdf
- [Colt] J. Colt (Hypertherm), *The Fabricator*, 2015 [S]: https://www.thefabricator.com/thewelder/article/cuttingweldprep/troubleshooting-cnc-plasma-cutting-part-ii
- [Cru-A2] Crucible Airkool (A2) DS304 [S host]: https://www.burgessknives.com/media/A2.pdf
- [Cru-D2] Crucible eSelector, Airdi 150 (D2): https://crucible.com/eselector/prodbyapp/plastics/airdi150p.html
- [Cru-H13] Crucible Nu-Die V (H13) DS137 [S host]: https://www.alphaknifesupply.com/Pictures/Info/Steel/H13-DS-Crucible.pdf
- [Cru-S7] Crucible S7 DS314 [S host]: https://www.alphaknifesupply.com/Pictures/Info/Steel/S7-DS-Crucible.pdf
- [Eaton] Eaton Detroit Spring, "Never Weld Springs": https://www.eatondetroitspring.com/never-weld-springs-instead/
- [ESAB-309] ESAB, "Welding Dissimilar Metals Using 309 Stainless Steel": https://esab.com/us/nam_en/esab-university/blogs/welding-dissimilar-metals-using-309-stainless-steel/
- [Fusehatsu] Fusehatsu Industry, "Welding of spring products and materials": https://www.fusehatsu.co.jp/com_info/fusehatsu/about-spring/Welding-of-spring-products-and-materials.html
- [Hobart-41] Hobart, "4130 vs 4140": https://www.hobartbrothers.com/resources/technical-articles/4130-vs-4140/ and "Pairing the right heat treatment and filler metal": https://www.hobartbrothers.com/resources/technical-articles/the-right-pair-pairing-the-right-heat-treatment-and-filler-metal-for-optimized-welds/
- [Hobart-DM] Hobart, "Dissimilar Metal Welding – A Few Guidelines": https://www.hobartbrothers.com/resources/technical-guides/stainless-steel-technical-guide/dissimilar-metal-welding-a-few-guidelines/
- [Hobart-SS] Hobart, "How to weld stainless steel": https://www.hobartbrothers.com/resources/technical-articles/how-to-weld-stainless-steel/
- [Hyp-gas] Hypertherm, plasma gas selection guide: https://www.hypertherm.com/resources/more-resources/articles/guide-to-plasma-gas-selection/
- [Hyp-WR] Hypertherm, "What Does 'Weld Ready' Mean", 2026-06-10: https://www.hypertherm.com/resources/more-resources/blogs/weld-ready-meaning/
- [IMOA] IMOA, ICDA and Nickel Institute, *Practical Guidelines for the Fabrication of Austenitic Stainless Steels*, 2020: https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf
- [Lincoln-312] Lincoln Electric, Excalibur 312-16: https://www.lincolnelectric.com/en/Products/excalibur31216_smaw and ER312: https://www.lincolnelectric.com/en/Products/lincolner312_gtaw
- [Lincoln-41] K. Beardsley (Lincoln Electric), *Fabricating & Metalworking*, 2010 [S]: https://fabricatingandmetalworking.com/the-meaning-of-weld-repair/
- [Lincoln-SS] Lincoln Electric, "Master Class", *Arc*, Fall 2017: https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Arc-Magazine/Issues/2017-Fall_Issue-Landing-Page/Magazine-Article---Fall2017---Master-Class
- [Lincoln-SSG] Lincoln Electric, *Stainless Steels Welding Guide*, 2003: https://ch-delivery.lincolnelectric.com/api/public/content/468b884c48d34770b842ed4d20610306?v=edd177d4
- [NYSDOT] NYSDOT, Kosciuszko Bridge Part 5 Special Provisions, 2013 (quotes ASTM A416 8.1.2): https://www.dot.ny.gov/portal/page/portal/content/delivery/region11/projects/X72977-Home/X72977-Repository/Part5_Spec_Provisions.pdf
- [SCI] SCI and IMOA, *Design Manual for Structural Stainless Steel*, §7.4.4: https://www.imoa.info/download_files/stainless-steel/sci/P413-designmanual-structuralstainless-steelbiz.pdf
- [SEI] Izumida et al., *SEI Technical Review* 75, 2012: https://sumitomoelectric.com/sites/default/files/2020-12/download_documents/75-27.pdf
- [SS-A2], [SS-D2], [SS-S7], [SS-BD], [SS-H13] Swiss Steel USA data sheets (Cryodur 2363, 2379, 2357, 2312 Brake Die; Thermodur 2344 EFS), index: https://swisssteel-group.com/en/group/locations/usa/swiss-steel-usa; e.g. https://swisssteel-group.com/content-media/documents/Data-Sheets/Swiss-Steel-USA-Canada/Tool-Steel/cold-work/Cryodur_2379_D2_SSI_Datasheet_06092021.pdf
- [SSAB-HB] SSAB, *Welding Handbook*, 2nd ed.: https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf
- [SSAB-W] SSAB, *Welding of Hardox*, 103-EN V4 2026: https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf
- [SSAB-web] SSAB, recommended interpass and preheating temperature: https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- [Tokai] Tokai Spring forum answers: https://www.tokaibane.com/en/topic/10757 and https://www.tokaibane.com/en/topic/10785
- [U-Arne], [U-Rigor], [U-Sv21], [U-Orvar] Uddeholm welding recommendations: https://www.voestalpine.com/highperformancemetals/app/uploads/sites/249/productdb/api/uddeholm-arne_welding-recommendations-.pdf, https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-rigor_welding-recommendations.pdf, https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf, https://www.voestalpine.com/highperformancemetals/app/uploads/sites/249/productdb/api/uddeholm-orvar-supreme_welding-recommendations-.pdf
- [U-Weld10] Uddeholm, *Welding of Uddeholm Tool Steels*, edition 10, 06.2025: https://www.uddeholm.com/app/uploads/sites/239/2024/06/Tech-Uddeholm-Welding-EN.pdf
- [U-Weld7] Uddeholm, same title, edition 7: https://www.uddeholm.com/app/uploads/sites/247/2024/09/welding-eng-1710-e7.pdf
- Earlier runs in `research/runs/`: R33-FW, R34-FE, R35-WP, R36 (wire-screen-hooks), R37 (ar-mill-welding-data, hardox-low-heat-input); module `skills/manufacturing/references/welding-procedures.md`.
