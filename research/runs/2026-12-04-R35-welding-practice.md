# Verification: R35 welding practice (2026-12-04)

Research for a small US fabricator's engineering team on welding practice for every pair of these steels: processes, consumables, gases, starting parameters, heat input, preheat and WPS/PQR content. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). It extends R34. The company's own choices are kept
privately. Links to unofficial copies of standards were removed before filing: where a figure was
read from one, the text says so and names the standard, which is sold by its publisher. The data
file the text names is merged, with the other R35 files' data, into
`2026-12-04-R35-plate-and-welding-data.jsonl` (its first key, `dataset`, names the file each row
came from; each row keeps its own keys). The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| SSAB asks for processes and consumables giving at most 5 ml of hydrogen per 100 g of weld metal on Hardox | verified | [SSAB, Welding of Hardox wear plate (103, v4, 2026)](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) |
| Algoma: AlgoTuf 500 preheat 210 °F, H8 electrodes, and 50 °F less for GMAW | verified (the full preheat table is an image, not re-read) | [Algoma, Heat-Treated Steel Plate](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) |
| D1.1 qualifies steels it doesn't list by procedure test (clause 6.9, "Unlisted Steels Qualified by PQR"), and lists A514 among base metals requiring qualification (Table 6.10) | verified in the contents | as above |
| R34's Astralloy heat input of 3.94-11.81 kJ/in was 10-30 kJ/cm divided by 2.54 | confirmed and corrected in the R34 data file to about 25-76 kJ/in | arithmetic |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Welding practice: A36, A572-50, A514, AR235-AR500 and Hardox, by pair, process and thickness

Research run of 2026-12-04 for a small US plate fabricator (3/16 in to 6 in; screen media, wear
liners, finger decks, screen and crusher components). Every source was read on 2026-12-04.

It covers welding practice: processes, consumables, gases, starting parameters, heat input,
best practice per base metal, WPS and PQR content, and safety. The welding codes and their
preheat tables have their own report, written by a separate agent; this report cites a code
clause only where a practice depends on it. It builds on, and does not repeat:

- `claude-code-skills/research/runs/2026-12-04-R34-fabrication-engineering.md` §4. Cited as
  **R34-FE**: carbon equivalents, preheat by producer, combined-thickness method, PWHT.
- `claude-code-skills/research/runs/2026-12-04-R33-forming-and-welding.md` §3. Cited as
  **R33-FW**: filler table, hydrogen and rebake, gas table, distortion.
- `claude-code-skills/research/runs/2026-12-04-R34-ar-plate-data.jsonl`. Producer preheat notes
  for Cleveland-Cliffs HARDWEAR, Algoma AlgoTuf, SSAB AR and Astralloy.

Companion files in this folder:

- `welding-practice.jsonl`: 1,167 rows, one per base-metal pair × process × thickness band.
- `wps-template.md`: a blank D1.1-style WPS with a note per field, and two labeled examples.

Conventions. **[S]** marks a secondary source. **(inference)** marks a conclusion drawn here.
**(one source)** marks a single source. Every parameter is a published *starting point* from a
consumable maker, and must be qualified before use. "Arc energy" is A × V × 60 / travel
(in/min) / 1000, in kJ/in, with no efficiency factor; this is the AWS D1.1 form. "Heat input
(k)" is arc energy × the process efficiency k, the SSAB and EN 1011-1 form (§5).

## Summary

1. **The brand on the mill certificate sets the preheat, and the spread is wide.** Take a 1/2 in
   AR500 liner fillet-welded to 1/2 in A36 in a T-joint (combined thickness 1-1/2 in).
   Hardox 500 needs no preheat up to 13.0 mm (single plate thickness, at least 1.7 kJ/mm).
   Algoma AlgoTuf 500 needs 210 °F at low restraint and 400 °F at high restraint (E7018 H8,
   combined thickness). Cleveland-Cliffs HARDWEAR 500F needs about 300 °F (SMAW E7018, combined
   thickness). From 3/4 in (AR500) and 1-1/2 in (AR450) up, these North American mills' E7018
   preheat reaches their own 400 °F maximum interpass, which leaves no working window. Their way
   out is GMAW (both mills allow 50 °F less). SSAB's way out is 307 or 309 austenitic filler,
   which welds Hardox at 41-68 °F with no preheat, except Hardox 600 and Extreme. Sources: §6.2;
   Algoma 2025-09; Cliffs HARDWEAR 2017 [S]; SSAB 103-EN V4 2026.
2. **For Hardox under about 15 mm, a typical fillet procedure falls outside the assumptions of
   SSAB's own preheat table.** The table assumes at least 1.7 kJ/mm (43.2 kJ/in). SSAB's
   maximum-heat-input chart allows only about 1.27 kJ/mm at 12.7 mm, read from the chart. So a
   1/2 in Hardox joint is welded in the 1.0-1.69 kJ/mm band, where SSAB adds 25 °C (45 °F), or
   below 1.0 kJ/mm, where SSAB says to use WeldCalc. A spray fillet at 300 A, 28 V and 18 in/min
   gives 28 kJ/in of arc energy, which is 0.88 kJ/mm at k = 0.8. That is in the WeldCalc band.
   SSAB's limits include k; a D1.1 heat-input figure does not. Compare the two only after
   multiplying the D1.1 figure by 0.8 (GMAW, FCAW, SMAW), 1.0 (SAW) or 0.6 (GTAW). Source: SSAB
   103-EN V4 2026, pages 5 and 9.
3. **Hydrogen class rules out several common shop wires for AR, Hardox and A514.**
   - SSAB requires at most 5 ml H₂ per 100 g of weld metal.
   - Lincoln Innershield NR-232 (E71T-8, the usual FCAW-S wire) is classified H16.
   - Most E71T-1C/M gas-shielded flux-cored wires are H8: UltraCore 71A75 Dual, 71A85, Hobart
     TM-711M and Element 71T1M, and ESAB Dual Shield 7100 Ultra.
   - Wires that meet the limit: solid ER70S-6, metal-cored E70C-6M H4 (Lincoln MC-6, Hobart
     FabCOR 86R), E71T-1C-H4 / E71T-1M-JH4 (Lincoln UltraCore 360 M71) and E7018 H4R.
   - Algoma accepts H8 on AlgoTuf AR, but asks for H4 on A514-class fillets.
   - D1.1:2000 5.3.2.5: for A514, electrodes below E100XX (except E7018M and E70XXH4R) must be
     baked 1 h at 700-800 °F before use, even from sealed cans.
4. **What can be prequalified under D1.1.** Only joints between A36 and A572-50, made by SMAW,
   GMAW (not short-circuit), FCAW or SAW, can run on a prequalified WPS.
   - Short-circuit GMAW (GMAW-S) and GTAW are never prequalified (D1.1:2000 3.2.2).
   - A514 is code-approved, but its WPS must be qualified (D1.1:2000 Annex M).
   - AR plate and Hardox are not listed base metals, so each AR pairing needs its own PQR
     (inference, as in R34-FE §4.8).
   - D1.1:2020 added WPS-qualification rules for waveform (pulsed) technology (AWS 2020 preview).
   - Pulsed heat input must come from instantaneous energy or power. Volts × amps × 60 / travel
     "can introduce mistakes up to 70 %" on waveform-controlled welding (ISO/TR 18491:2015 §6).
5. **Inspect quenched and tempered joints late, and treat them differently.**
   - D1.1 bases acceptance of A514, A517 and A709 Grade 100/100W welds on VT and NDT done at least
     48 h after welding (D1.1:2000 Table 6.1, item 5, and the NDT timing clause of section 6).
   - EN 1090-2's hold time is 24-48 h for S460 and higher [S].
   - Applying 48 h to AR plate and Hardox is a reasonable shop rule (inference).
   - D1.1 bans oxygen gouging and plug or slot welds in Q&T steel.
   - D1.1 commentary: "For quenched and tempered steels, slow cooling is not desirable and is not
     recommended by the steel producer."
   - The opposite holds for as-rolled, high-carbon AR200 and AR235, where SSAB suggests slow
     cooling and a 1100 °F PWHT (R34-FE §4.7).
6. **Manganese and hexavalent chromium (§8).**
   - OSHA's manganese PEL is a 5 mg/m³ ceiling. ACGIH's TLV is 0.02 mg/m³ respirable and
     0.1 mg/m³ inhalable, as an 8 h TWA.
   - Using 307 or 309 filler on AR plate brings in Cr(VI): OSHA PEL 5 µg/m³, action level
     2.5 µg/m³ (29 CFR 1910.1026). That puts an exposure assessment on the job (29 CFR
     1910.1026(d)).

## 1. Processes

| Process | Suits (thickness, position) | D1.1 status | Hydrogen (typical class) | Notes and sources |
|---|---|---|---|---|
| SMAW, E7018 H4R | All thicknesses; all positions except vertical down; field and repair | Prequalified with listed base metals (D1.1:2000 3.2.1) | H4R: at most 4 ml/100 g (Lincoln 7018 MR) | Slow. Low-hydrogen storage rules (§2.4). 5/32 in max in V and OH with low-hydrogen electrodes (D1.1:2000 Table 3.7 note 2) |
| GMAW short-circuit (GMAW-S) | Lincoln: "0.024-0.20 in (0.6-5.0 mm)", and open roots | **Not prequalified**; WPS by test; a separate process for welder qualification (D1.1:2000 3.2.2, Table 4.10) | Solid wire meets 5 ml (SSAB) | Lincoln: "Poor welding procedure control can result in incomplete fusion" |
| GMAW globular | Seldom chosen | Prequalified as GMAW | Low | Lincoln: high spatter, electrode efficiency 85-88 % with CO₂ |
| GMAW axial spray | Lincoln: about 1/8 in and up, flat and horizontal only | Prequalified | Low | Needs at most 18 % CO₂ in argon (Lincoln). Transition currents are in §3 |
| GMAW pulsed spray (GMAW-P) | Lincoln selector: 1/16 in to unlimited; all positions | Waveform rules added in 2020 (AWS preview); current prequalified status **not verified** | Low; "lower hydrogen deposit" (Lincoln) | Heat input by IE or IP only (§5) |
| FCAW-G | 3/16 in up; all positions with T-1 rutile wires; flat and horizontal with T-5 basic wires | Prequalified | H8 typical; H4 available | Basic T-5 slag (e.g. E110T5-K4C H4) for A514 matching |
| FCAW-S | 3/16 in up (NR-232: "4.8 mm (3/16 in) and heavier"); all positions; outdoors | Prequalified | **H16** (NR-232); H8 types exist | DC electrode negative. Not for AR, Hardox or A514 (§2) |
| Metal-cored (MCAW, A5.18 E70C) | Thin to thick; spray in flat and horizontal | Prequalified as GMAW (inference: A5.18 electrode, GMAW process) | **H4** (MC-6, FabCOR 86R) | Hobart: "For out of position welding, short circuit or pulsed spray transfer mode must be used" |
| SAW | Thick plate, long flat or horizontal fillets and grooves | Prequalified | Depends on flux dryness | High arc energy (44-111 kJ/in in the ESAB guide values). Above Hardox's 63.5 kJ/in limit at the upper end |
| GTAW | Roots and repairs; thin | **Not prequalified** (code-approved) | Lowest | SSAB k = 0.6 |

Where each GMAW mode belongs, by Lincoln C4.200's mode selector [chart, read approximately]:
short-circuit about 0.9-3.2 mm, surface tension transfer up to about 6.4 mm, pulsed spray from
about 1.6 mm up, and axial spray from about 3.2 mm up. Short-circuit and the surface-tension-transfer waveform are for sheet and open roots,
not for fillets on AR liners.

## 2. Consumables

### 2.1 Filler by pair (the JSONL carries one row per pair, process and band)

| Pair | Ferritic choice | Why | Sources |
|---|---|---|---|
| A36-A36, A572-50-A572-50, A572-50-A36 | E7018 H4R; ER70S-6; E71T-1C/M H8; E70C-6M H4; F7A2-EM12K; E71T-8 (FCAW-S) | Matching E70 class | D1.1:2000 Table 3.1; Lincoln |
| A514-A514 | E11018M or E11018-X (to 2-1/2 in), E10018-X over 2-1/2 in; ER110S-X; E11XTX-X (e.g. E110T5-K4C H4); F11XX | D1.1 Annex M "matching" list for A514 | D1.1:2000 Annex M; Hobart FabCO 115 |
| A514 fillets that may undermatch | E7018 H4 (sized for strength) | Algoma: "E4918 (E7018) electrodes may be used provided that the welds are appropriately sized and electrodes are categorized as low hydrogen H4" | Algoma 2025-09 (Algoma 100) |
| A514-A36, A514-A572-50 | E70 low-hydrogen | D1.1: any steel in one group to any steel in another, "Any filler metal listed for a lower strength group" (SMAW must be low-hydrogen) | D1.1:2000 3.3 |
| Every AR or Hardox pair, ferritic | E7018 H4R; ER70S-6 or ER80S-X; E70C-6M H4; E71T-1M-JH4; F7AX H4/H8 | SSAB: yield at most 500 MPa (72 ksi), at most 5 ml/100 g | SSAB 103-EN V4 2026, Table 5 |
| AR235 (as-rolled) to A36 | E7018 H4R, with 300-400 °F preheat | SSAB lists E90 and E100, but "When matching consumables are not required, lower strength electrodes are recommended" | R34-FE §4.6 |
| AR or Hardox, crack-sensitive (restrained, thick, no preheat possible) | ER307 first, ER309 second (also E307-X/E309-X, E307T-X, EC307, SAW ER307) | SSAB: 307 "can withstand hot cracking better than AWS 309"; yield up to about 500 MPa | SSAB Table 6 |
| Hardfacing cap over a joint | Hardfacing wire over a 307 or 309 buffer | SSAB p. 13 | SSAB |

**Undermatching is the right choice for AR plate** whenever the joint does not carry the AR
plate's tensile strength, which covers nearly every liner, deck and wear-part joint.

- No AR producer asks for matching filler. SSAB, Bisalloy, thyssenkrupp, Dillinger and Algoma
  each recommend lower-strength filler (R34-FE §4.6; Algoma).
- With A36 as the other member, an E70 filler already matches A36, the weaker member.
- Lower-strength weld metal also takes up shrinkage strain. TWI names "a lower strength
  consumable" as a remedy for lamellar tearing.
- When the weld itself wears, cap it with hardfacing over a 307 or 309 buffer. Algoma: "most of
  the joint can be filled with lower-strength material, with a capping layer of
  abrasion-resistant weld material".

### 2.2 Diameters

The JSONL gives a diameter per process and band, from the makers' tables:

| Process | Diameters |
|---|---|
| SMAW | 1/8 in to 1/2 in plate; 5/32 in all-position; 3/16 in flat fill |
| GMAW-S | 0.035-0.045 in |
| GMAW spray | 0.045 in to 3/4 in plate; 0.052 in or 1/16 in thicker |
| FCAW-G | 0.045 in all-position; 1/16 in flat and horizontal |
| FCAW-S | 0.068, 0.072 or 5/64 in |
| MCAW | 0.045, 0.052 or 1/16 in |
| SAW | 1/8-3/16 in |

### 2.3 Diffusible hydrogen, by product checked

| Product | Class | H₂ (ml/100 g) | Use on AR, Hardox or A514? |
|---|---|---|---|
| Lincoln Excalibur 7018 MR | E7018 H4R | at most 4; typical 1-4 | Yes |
| ESAB Atom Arc 7018 | E7018 H4R | under 4.0 | Yes |
| Lincoln UltraCore 360 M71 | E71T-1C-H4 / E71T-1M-JH4 | at most 4.0 | Yes |
| Lincoln UltraCore 71A75 Dual, 71A85; Hobart TM-711M, Element 71T1M; ESAB Dual Shield 7100 Ultra | E71T-1C/M H8 | at most 8 | No, by SSAB's 5 ml limit; yes on A36 and A572-50 |
| Lincoln Metalshield MC-6; Hobart FabCOR 86R | E70C-6M H4 | at most 4 | Yes |
| Hobart FabCO 115 | E110T5-K4C H4 | at most 4 | Yes (A514 matching) |
| Lincoln Innershield NR-232 | E71T-8-H16 | at most 16 | No |
| Hobart Fabshield XLR-8 | E71T-8J H8 (5.4 as received, 7.7 after 7 days' exposure) | at most 8 | No (R33-FW §3.3) |
| Austenitic 307 and 309 | none stated | none | Yes; SSAB sets no hydrogen limit |

### 2.4 Storage and rebake

Lincoln's rebake temperatures, and the shift rule for EXX18 electrodes, are in R33-FW §3.3.
D1.1:2000 Table 5.1 gives the atmospheric exposure limits:

| Electrode | Exposure limit before redrying (Column A) |
|---|---|
| E70XX | 4 h |
| E70XXR, E70XXHZR, E7018M | 9 h |
| E80XX-X | 2 h |
| E90XX-X | 1 h |
| E100XX-X and E110XX-X | 1/2 h |

Electrodes are held in quivers or other small open containers. Algoma: once out of their sealed
containers, E7018 electrodes go in an oven at 250 °F (120 °C). Hobart FabCO 115, FabCOR 86R and
MC-6-type cored wires: "RE-DRYING: Not recommended"; store dry, in the original packaging. SAW
fluxes: follow the maker. D1.1:2000 5.3.1.3: shielding gas "shall be of a welding grade and have
a dew point of -40 °F (-40 °C) or lower".

## 3. Shielding gases

| Gas | Transfer modes and use on carbon and AR steel | Effect | Source |
|---|---|---|---|
| 100 % CO₂ | GMAW-S; FCAW-G (E71T-1C); globular above the short-circuit range | Deep, broad penetration; most spatter and slag; lowest Mn and Si recovery, so lower weld strength | Lincoln C4.200 |
| 75 Ar / 25 CO₂ (C25) | GMAW-S; FCAW-G (E71T-1M); MCAW (+1-3 V against 90/10, Hobart) | "Reduces spatter and improves weld bead appearance" in short-circuit. **Does not give axial spray**: above 18 % CO₂ | Lincoln |
| 80/20, 82/18 | Short-circuit and spray; 82/18 is "the effective limit for axial spray with CO₂" | Broad arc, good sidewall fusion | Lincoln; SSAB recommends 18-20 % CO₂ for manual GMAW on Hardox |
| 85/15 | Spray and pulse | "Increases sidewall fusion"; tolerates light mill scale | Lincoln |
| 90/10 | Axial spray or GMAW-P | Broader than Ar/O₂, reduces the "finger-like" penetration | Lincoln (the spray tables in §4 were measured with it) |
| 92/8 | Axial and pulsed spray | More fluid puddle | Lincoln; SSAB 8-10 % CO₂ for robots |
| 95/5 Ar/CO₂ | Pulsed spray | "For use on descaled plate only" (Lincoln pulse table) | Lincoln |
| 98/2 Ar/O₂ | Spray or pulse on carbon or stainless; spray at lower current than Ar/CO₂ | "often used when superior mechanical properties are required from low alloy ... electrodes"; needs clean plate | Lincoln |
| 90 Ar / 8 CO₂ / 2 O₂ tri-mix | Short-circuit, pulse and spray on carbon steel | Low spatter | Lincoln |
| 38 He / 65 Ar / 7 CO₂ (as printed; sums to 110 %) | Short-circuit on mild and low-alloy steel | Broad penetration, less cold lap | Lincoln (misprint) |
| 98 Ar / 2 O₂ or Ar + 2 % CO₂ | 307 and 309 spray on AR (stainless practice) | Lincoln stainless spray table | Lincoln |
| 100 % Ar | GTAW | Inert | SSAB Table 7 |

**Lower CO₂ raises weld strength.** Lincoln: lower CO₂ "increase[s] the amount of alloy, silicon
and manganese retained in the weld", which raises yield and tensile strength. A WPS qualified on
C25 is not the same weld on 100 % CO₂, and D1.1 treats any change in the nominal composition as
an essential variable (D1.1:2000 Table 4.5, item 19).

**Spray transition currents**, Lincoln C4.200 Table 1, carbon and low-alloy solid wire:

| Wire diameter | 90 Ar / 10 CO₂ | 98 Ar / 2 O₂ |
|---|---|---|
| 0.030 in | 155-165 A | not listed |
| 0.035 in | 175-185 A | 130-140 A |
| 0.045 in | 215-225 A | 205-215 A |
| 0.052 in | 265-275 A | 240-250 A |
| 1/16 in | 280-290 A | 265-275 A |

Composite (metal-cored) wire in 90/10 transitions lower: 0.045 in at 160-170 A. In the same
Lincoln table, the stainless rows for 98 Ar / 2 CO₂ print 200-210 A for 0.035 in and 145-155 A
for 0.045 in, the reverse of the trend. That is a probable misprint.

**Flow rates.**

| Process | Flow | Source |
|---|---|---|
| GMAW-S | 25-35 cfh | Lincoln |
| Spray | 35-45 cfh | Lincoln |
| Pulsed | 30-40 cfh | Lincoln |
| FCAW-G | 40-50 cfh | Lincoln |
| MCAW | 35-50 cfh | Hobart |
| Any gas-shielded process | l/min ≈ nozzle inside diameter in mm (about 35 cfh for a 16 mm nozzle; inference by conversion) | SSAB |

D1.1:2000 Table 4.5 item 20 makes a change in total flow of more than +25 % or -10 % (GMAW) an
essential variable.

## 4. Starting parameters (makers' tables; qualify before use)

### 4.1 GMAW, ER70S-6 (Lincoln C4.200, 08/14)

| Mode, joint | Wire | WFS (in/min) | Amps | Volts | Travel (in/min) | Gas, CTWD | Arc energy (kJ/in) |
|---|---|---|---|---|---|---|---|
| Short-circuit, horizontal fillet on 3/16 in plate | 0.045 | 150 | 165 | 19-21 | 15 | CO₂ (-2 V for Ar/CO₂), 1/2 in | 12.5-13.9 |
| Short-circuit, horizontal fillet on 1/4 in plate | 0.045 | 200 | 200 | 20-22 | 13 | same | 18.5-20.3 |
| Short-circuit, vertical up, 1/4-5/16 in leg on 3/8 in plate | 0.045 | 150 | 165 | 19 | 4-5 | C25, 1/2 in, weave | 37.6-47.0 |
| Spray, flat and horizontal fillet, 1/4 in leg on 5/16 in plate | 0.045 | 375 | 300 | about 28 | 18 | 90/10, 5/8-3/4 in | about 28 |
| Spray, fillet, 5/16 in leg on 3/8 in plate | 0.045 | 475 | 335 | about 30 | 13 | 90/10 | about 46 |
| Spray, flat butt | 0.045 | 375-500 | 300-340 | 29-30 | 12-18 | 90/10 | 29.0-51.0 |
| Spray, flat butt | 0.052 | 300-485 | 300-430 | 30-32 | 14-24 | 90/10 | 22.5-59.0 |
| Spray, flat butt | 1/16 | 210-290 | 325-430 | 25-28 | 14-23 | 90/10 | 21.2-51.6 |
| Pulsed, flat and horizontal fillet, 3/16-5/16 in leg | 0.045 | 300-375 | n/a (pulse) | 23-28 (95/5); 24.5-29 (90/10); 28-31 (75-80/20-25) | 10-15 | 30-40 cfh | use IE or IP |
| Pulsed, vertical up, 5/16 in leg | 0.045 | 125-145 | n/a | trim 1.0 | as needed | 90/10 | use IE or IP |

The volts for the spray fillet rows are read from a table whose voltage row has one value fewer
than its other rows, so the volts in those two rows are approximate. Lincoln also prints a full
CTWD guide: 3/8-1/2 in for GMAW-S, 3/4-1 in for spray and pulse.

### 4.2 Other processes (makers' typical procedures)

| Process, filler (product) | Diameter | WFS (in/min) | Amps | Volts | Gas, polarity | Source |
|---|---|---|---|---|---|---|
| FCAW-G E71T-1C/M H8 (UltraCore 71A75 Dual), all positions | 0.045 | 175-400 | 135-205 | 20-29 | C25 (+1 V with CO₂), DC+, CTWD 1 in | Lincoln |
| Same, flat and horizontal | 0.045 | 450-600 | 225-285 | 25-33 | same | Lincoln |
| Same, flat and horizontal | 1/16 | 300-400 | 315-405 | 25-35 | same | Lincoln |
| FCAW-G E71T-1M-JH4 (UltraCore 360 M71) | 0.045 | 236-453 | 160-260 | 21-29 | 80/20, DC+, CTWD 3/4 in | Lincoln |
| FCAW-G E110T5-K4C H4 (FabCO 115), flat and horizontal | 0.045; 1/16; 3/32 | 160-359; 117-265; 103-218 | 120-220; 190-350; 290-525 | 22-27; 22-30; 25-32 | 100 % CO₂ 35-50 cfh, DC+ | Hobart |
| FCAW-S E71T-8 H16 (NR-232) | 0.068; 0.072; 5/64 | 110-320; 80-290; 60-180 | 195-400; 130-350; 145-365 | 18-27; 16-25; 16-23 | none, **DC-**, CTWD 3/4-1-1/4 in | Lincoln |
| MCAW E70C-6M H4 (MC-6) | 0.045; 0.052; 1/16 | 200-700; 200-600; 100-500 | 170-370; 220-455; 175-485 | 21-30; 22-31; 21-32 | 90/10 (+1-2 V for more CO₂), DC+ | Lincoln |
| SMAW E7018 H4R (7018 MR; Atom Arc 7018) | 3/32; 1/8; 5/32; 3/16; 7/32; 1/4 | n/a | 70-110; 90-160; 130-210 (ESAB 130-220); 180-300; 250-330; 300-400 | 23.2; 23.9; 24.3; 24.3; 24.9; 25.5 (ESAB, at 90 % of max current) | DC+ (AC possible) | Lincoln; ESAB |
| SAW fillet, one head, 6/8/10 mm plate, 3/4/5 mm throat | 3 mm; 4 mm; 4 mm | n/a | 450; 575; 650 | 26-28; 28-30; 28-30 | OK Flux 10.70/10.81; 75, 70, 60 cm/min (29.5, 27.6, 23.6 in/min) | ESAB |
| SAW horizontal positional fillet, 8-15 mm plate | 4-6 mm | n/a | 750-875 | 32-35 | 83-42 cm/min (32.7-16.5 in/min) | ESAB |
| GMAW 307 or 309 spray (stainless table), fillet on 3/16-5/16 in and up | 0.045 | 240-360 | 195-260 | 24-26 | 98/2 Ar/O₂ (printed "90 % Argon, + 2 % Oxygen"), 30-40 cfh | Lincoln |

Travel speeds for FCAW, MCAW and SMAW are not published. Set them to give the required weld size
and the band's heat-input limit, and record them on the PQR.

## 5. Heat input

### 5.1 Formulas

| Method | Formula | Use |
|---|---|---|
| ISO/TR 18491 method A (arc energy) | E = U × I / v × 10⁻³ | Any non-waveform process. In D1.1 form: kJ/in = A × V × 60 / (travel in/min × 1000); D1.1:2000 Table 4.5 note 5, "60EI/V" |
| Method B (instantaneous energy) | E = IE / L | Waveform-controlled or pulsed: IE in joules from the power source or a "true energy" meter; L is the run length to the middle of the end crater |
| Method C (instantaneous power) | E = IP × 60 / v | Waveform-controlled or pulsed: IP in watts, sampled at "at least 10 times the frequency of the wave form" |
| Heat input with efficiency (SSAB; EN 1011-1) | Q = k × arc energy | k = 0.8 GMAW and MAG, 0.8 SMAW, 1.0 SAW, 0.6 GTAW (SSAB Table 1). EN 1011-1's own table not read; SSAB uses the same factors |

- ISO/TR 18491: "For waveform-controlled welding, method B or C should be used as method A can
  introduce mistakes up to 70 %." "All pulsed welding processes ... are waveform-controlled".
- ASME IX added methods B and C as QW-409.1(c) in 2010 (Lincoln; EPRI).
- AWS B2.5/B2.5M:2021 specifies how to measure power-source output for heat-input calculation.
- SSAB's 2026 brochure prints both pulsed formulas: Q = k·IE/(L·1000) and Q = k·IP·60/(v·1000).

**Measuring on a pulsed machine.** Read the energy (J) or power (W) from the power source's
display only if it is a true-energy readout; otherwise use an external meter. "Meters identified
by the terms 'kVA', 'DC power', or 'average power' do not generally meet these requirements"
(ISO/TR 18491). Time the arc and measure the run, or use IP with a measured travel speed. Record
the program or mode number on the WPS, because the waveform is part of the procedure.

### 5.2 Limits and cooling time

| Steel | Heat-input or cooling-time guidance | Basis | Source |
|---|---|---|---|
| All Hardox | Max about 0.5 kJ/mm at 5 mm, 1.0 at 10 mm, 1.5 at 15 mm, 2.0 at 20 mm, 2.5 kJ/mm (63.5 kJ/in) from 30 mm up [chart]; t8/5 under 3 s hurts toughness | Includes k; single-pass joints; single plate thickness | SSAB 103-EN V4 2026 p. 5 |
| Hardox preheat tables | Valid at 1.7 kJ/mm or more; +25 °C at 1.0-1.69; WeldCalc below 1.0 | Includes k | SSAB p. 9 |
| Strenx 700 E and Strenx 100 (A514 class) | t8/5 5-20 s; preheat +25 °C at 1.0-1.6 kJ/mm, for firmly clamped joints, or below 5 °C | Min 27 J at -40 °C in the HAZ | SSAB 420-EN V1 2026 |
| Strenx 700 | t8/5 5-25 s (TechSupport #64, older) | as above | SSAB TechSupport 64 |
| A514, A517, A709 Gr 100 | "heat input shall be restricted in conjunction with the maximum preheat and interpass temperatures ... in conformance with the producer's recommendations" | Code | D1.1:2000 5.7 |
| Algoma 100 and 130 | Use high heat input "cautiously, particularly for thinner thicknesses"; no electroslag or electrogas | Producer | Algoma 2025-09 |
| Bisalloy, Industeel, distributor | Tables in R34-FE §4.5 | | R34-FE |
| AR mills (Cliffs HARDWEAR) | Preheat tabled by heat-input column (30-45 kJ/in) | SMAW, combined thickness | R34 data [S] |

**Worked comparison.** A GMAW spray fillet at 300 A, 28 V and 18 in/min gives 28.0 kJ/in of arc
energy (D1.1). At k = 0.8 that is 22.4 kJ/in, 0.88 kJ/mm (SSAB). On 1/2 in (12.7 mm) Hardox:

- it is below SSAB's maximum of about 1.27 kJ/mm (32 kJ/in) [chart];
- it is also below the 1.0 kJ/mm floor of SSAB's preheat table, so SSAB says to use WeldCalc;
- at 1.0-1.69 kJ/mm, the minimum becomes room temperature + 25 °C (about 113 °F; reading the
  "+25 °C" as added to room temperature is an inference).

**Data error found in earlier research.** The R34 data row for Astralloy AstraWear gives
"Heat input 3.94-11.81 kJ/in". That is 10-30 divided by 2.54. A range of 10-30 kJ/cm is
25.4-76.2 kJ/in, which matches Industeel's "10-30 kJ/cm". The R34 figure looks like a unit
error (inference; the Astralloy guide itself was not re-read).

## 6. Best practice by base metal

### 6.1 Joint preparation, preheat and technique

| Topic | A36 and A572-50 | A514 (Q&T structural) | AR235 (as-rolled, high C) | AR400 to AR500 and Hardox (Q&T, boron) |
|---|---|---|---|---|
| Cut edges | Clean to bright metal | Grind or machine flame-cut edges that will see dynamic load, forming or weld restraint (Algoma); no oxygen gouging (D1.1:2000 5.7) | Preheat for cutting (R34-FE §3) | Grind off the oxide or nitride layer, up to 0.2 mm (0.008 in) (SSAB). Plasma or laser edges need no cutting preheat (R34-FE §3.2). Oxyfuel on thick plate risks delayed edge cracking (R34-FE §3.4) |
| Removing the cut HAZ | Not needed | Grind (Algoma) | Grind | Grind cut faces at weld joints; "Mark 'grind cut edges at weld joints'" (R33-FW §3.8) |
| Primer and scale | Remove | Remove | Remove | SSAB: weld through its own low-zinc shop primer is possible, but "Removing primer prior to welding can be beneficial", and porosity is "slightly higher" if left. FCAW with basic flux gives the least porosity |
| Root gap and fit | D1.1 tolerances | D1.1 tolerances | Tight | At most 3 mm (1/8 in) root gap; even gap (SSAB) |
| Preheat area | At least the thickest part's thickness, but not less than 3 in, "in all directions" from the point of welding (D1.1:2000 5.6; 2015 wording in AWS forum guide [S]) | same | same | 75 mm + 75 mm (3 in + 3 in) around the joint (SSAB) |
| Measuring | Contact thermometer, crayon or IR | same | same | Wait 2 min per 25 mm (1 in) of thickness before reading, when heat and gauge are on the same side (SSAB; ISO 13916) |
| Tacks | D1.1 rules | Preheat tacks | Preheat tacks | Tacks need the full preheat; at least 50 mm (2 in) long (SSAB; Dillinger) |
| Max interpass | Not limited by D1.1 Category B | 400 °F to 1-1/2 in, 450 °F above (D1.1 Annex M) | Not stated | 437 °F Hardox (SSAB); 400 °F Cliffs, CMC, Nucor; 200 °C JFE and Dillinger 450+ (R34-FE) |
| Bead technique | Stringer or weave | **Stringer**; weaving raises heat input against the 5.7 limit (inference) | Stringer | **Stringer, low heat input** (SSAB). Lincoln's vertical-up weave fillet runs 38-47 kJ/in, above SSAB's limit for plate under about 15 mm (§4.1) |
| Peening | Intermediate layers only; "No peening shall be done on the root or surface layer of the weld or the base metal at the edges of the weld" (D1.1:2000 5.27) | same | same | same (no AR source found) |
| Back-gouge | Arc-air or grinding | **Arc-air or grinding only**: "Oxygen gouging of quenched and tempered steel is not permitted" | Arc-air with preheat | Arc-air or grinding (inference from the Q&T rule) |
| Arc strikes | Avoid; grind smooth (D1.1:2000 5.29) | Critical on Q&T (inference) | Critical | Critical: an arc strike quenches a hard spot (inference) |
| Plug and slot welds | Allowed | **Not permitted in Q&T steel** (D1.1:2000 2.5.6) | n/a | Not permitted on Q&T AR if the joint is under D1.1 (inference). CCO makers do plug-weld liners (§6.4) |
| Starts and stops | Normal | Normal | Normal | At least 50-100 mm (2-4 in) from corners; use run-off tabs at plate edges (SSAB) |
| Cooling | Air | Air; "slow cooling is not desirable" for Q&T (D1.1:2000 commentary C3) | **Slow cool**; 1100 °F PWHT suggested (SSAB) | Air cool (SSAB "allowed to air cool"); CMC: "Slow cooling rates should be avoided" (R34 data) |
| PWHT | By contract | Avoid: ArcelorMittal USA (now Cleveland-Cliffs) A514 sheet says the HAZ "may be susceptible to cracking ... during post-weld heat treatment" (file read from this session's shared download folder; URL not recorded) | 1100 °F suggested | None, except Hardox HiTuf (SSAB) |

**Distortion and sequence** (SSAB, adding to R33-FW §3.6):

- Use the lowest heat input and the smallest weld cross-section.
- Weld symmetrically. Preset or clamp.
- Close up the tack spacing.
- Use back-step or skip welding.
- Weld from rigid areas toward loose ends.
- On plate over 25 mm in a double-V joint, shift the root about 5 mm (0.2 in) off the
  centerline.

### 6.2 Preheat envelope for generic AR plate (how the JSONL sets AR400, AR450 and AR500)

The method:

- The envelope is the highest value any North American producer publishes, at low restraint, for
  a T-joint of equal plates.
- For combined-thickness producers, combined thickness is taken as 3 × the band's upper
  thickness.
- Each Hardox row uses SSAB's single-plate table instead.
- For any real joint, use the table of the producer on the mill certificate.

| Band | AR400 envelope °F (SSAB AR400F / Cliffs 400F / Algoma 400F low; high) | AR450 °F (Cliffs 450F / Algoma 450F low; high) | AR500 °F (Cliffs 500F / Algoma 500 low; high) | Hardox 400 / 450 / 500 °F (SSAB single plate) |
|---|---|---|---|---|
| 3/16-1/2 in | **60** (60 / 60 / none; 120) | **200** (200 / none; 210) | **300** (300 / 210; 400) | RT / RT / RT (to 13 mm) |
| 1/2-3/4 in | **60** (60 / 60 / none; 120) | **250** (≥250 / 210; 255) | **400** (300-400 / 255; 400) | RT / RT / 347 |
| 3/4-1-1/2 in | **300** (210-300 / 250 at 4 in / 255; 300) | **400** (400 at 4 in / 300; 350) | **400** | 167 / 257 / 392 |
| 1-1/2-2-1/2 in | **300** (300 / beyond table / 255; 300) | **400** (inference) | **400** | 347 / 302 / 392 |
| 2-1/2-6 in | **255** (Algoma only; 300 high) | **400** (inference) | **400** | 392 / 302 / 392 (none above 100 mm or 103 mm) |

The method changes the answer. For the Hardox column against the others, the gap comes from the
basis: single plate at at least 1.7 kJ/mm, against combined thickness with E7018. "These
temperatures are based on the SMAW process, using E7018 electrodes", and both Algoma and Cliffs
allow 50 °F less for GMAW. These numbers cannot be compared directly without that adjustment.

### 6.3 Inspection

| Step | Practice | Source |
|---|---|---|
| VT | Every weld. On A514-class steel, acceptance is based on VT at least 48 h after welding | D1.1:2000 Table 6.1(5) |
| MT, UT | Toe cracks and HAZ cracks: MT. Internal cracks and lamellar tears: UT ("almost impossible to detect by radiography", TWI). D1.1 also bases A514 NDT acceptance at 48 h | D1.1:2000 section 6; TWI |
| Hold times elsewhere | EN 1090-2 (2008, as quoted [S]): S235-S420 from "cooling period only" to 16 h; S460 and above 24-48 h (48 h for welds over 12 mm at above 3 kJ/mm). TWI reprints the S235-S420 table | mec-engineering [S]; TWI |
| Evidence on delay | Rp0.2 ≥ 690 MPa steels "showed an explicit time delay for crack initiation of more than 48 h"; lower grades cracked within about 5 h | Welding in the World 65 (2021) [S] |
| Shop rule proposed | Q&T AR plate, Hardox and A514: final VT and MT at least 48 h after welding; record the time on the report | inference from the rows above |
| HAZ hardness | D1.1 Annex B HAZ-hardness method (fillets) appears in the codes report; hardness traverse in a PQR macro for AR joints (inference) | R33-FW |

### 6.4 Hardfacing and chromium carbide overlay (CCO) wear parts

- **Hardfacing over Hardox.** Some hardfacing consumables need preheat above Hardox's 225 °C
  (437 °F) maximum, which "may reduce the hardness of the base plate". Weld a tough buffer layer
  first, preferably 307 or 309 (SSAB p. 13). The JSONL's austenitic rows apply.
- **CCO plate.**
  - Join through the mild-steel backing, with E7018, E8018 or E81T1-Ni2. Cover the
    hardfacing-side joint with hardfacing rod or wire (SSAB Wear Solutions CCO data sheet,
    2012-03-14 [S host]).
  - JADCO (rev 06, 2025-08-01): use its own wire "or 309 equivalent"; E7018 or ER70S only if
    "the weld stays minimum 2mm away from" the overlay. "If too large a fillet weld is used, it
    will pick up carbon from the hardfacing layer, become brittle, and crack."
  - HardSteel: lifting lugs on the mild-steel side only; "Welds to the chromium-carbide overlay
    are not structural".
  - Check cracks run across the bead, 1-2 in apart, and are normal. Cracks parallel to the
    beads are not.
- **AWS Welding Digest (Oct 2024, ESAB)**:
  - Some dilution is needed, a transition of about 25 % of the deposit, or underbead cracking
    follows.
  - Too much heat input spoils the carbide structure.
  - Open-arc stickout under 1/2 in causes porosity.
  - Higher-carbon base metal needs preheat and controlled cooling.

### 6.5 Common defects and causes

| Defect | Where and why | Prevention | Source |
|---|---|---|---|
| Hydrogen (cold, delayed) cracking | HAZ coarse grain or weld metal; needs hydrogen, a hard microstructure and tensile stress; forms "at or near normal ambient" | Low-hydrogen filler and storage, preheat, undermatching filler, sequence, 48 h hold | TWI; SSAB |
| Toe cracks | High-stress toes, starts and stops at corners | Starts and stops 2-4 in from corners; smooth profile; grind toes | SSAB |
| Lamellar tearing | Parent plate under T and corner joints, through-thickness strain; low through-thickness ductility (STRA below 10-15 %); risk higher above 25 mm and with leg lengths over 20 mm | Two fillets instead of one CJP T; balanced welds; lower-strength filler; low hydrogen; buttering 5-10 mm thick, extending 15-25 mm past the toes | TWI |
| Porosity | Mill scale, primer, oil, moisture, drafts; CTWD too short on open-arc hardfacing | Clean, remove primer, windscreens, correct flow | SSAB; Lincoln; AWS Welding Digest |
| Incomplete fusion (cold lap) | GMAW-S on plate; globular | Spray, pulse or FCAW on plate | Lincoln |
| HAZ softening (loss of wear life) | Excess heat input or interpass on Q&T | Heat-input and interpass limits | SSAB; R34-FE §4.5 |
| Hot cracking (austenitic) | 309 more than 307 | Prefer 307 | SSAB |
| Martensite in carbon-to-austenitic dilution | Carbon steel side dilutes | 309 or 307, check on Schaeffler or WRC-1992 | R33-FW §3.4 |

## 7. WPS, PQR and welder qualification

Clause numbers below are from **D1.1:2000**, the newest edition whose text is publicly readable.
In D1.1:2020, the old Clause 3 (prequalification) became Clause 5, old 4 (qualification) became
6, old 5 (fabrication) became 7, and old 6 (inspection) became 8. The 2020 edition also added a
shielding-gas table (5.7) and waveform rules (AWS 2020 preview). The current edition is
D1.1/D1.1M:2025 (R33-FW §3.7). Check every figure below against it.

### 7.1 What a WPS must contain

The D1.1 sample form (Annex E, Form E-1) has these fields: process and type (manual,
semi-automatic, machine, automatic); supporting PQR; joint design (type, backing, root opening,
root face, groove angle, back gouging and method); position and vertical progression; electrical
characteristics (transfer mode for GMAW, current and polarity, pulsed); base metal specification,
grade and thickness; filler AWS specification and classification; shielding (flux, gas,
composition, flow, cup size); technique (stringer or weave, single or multi-pass, number of
electrodes, CTWD, peening, interpass cleaning); preheat and interpass minimum and maximum; PWHT;
and a per-pass table (process, filler class and diameter, current and polarity, amps or wire feed
speed, volts, travel, joint details).

Prequalified WPSs must state amperage (or wire feed speed), voltage, travel speed and gas flow,
within the Table 4.5 limits (D1.1:2000 3.6). `wps-template.md` carries every field with a note.

### 7.2 Prequalified against qualified by test

| | Prequalified | Qualified by test |
|---|---|---|
| Base metals | Listed (A36, A572-50; D1.1 Table 3.1, Table 5.3 in 2020) | Anything else: A514 (Annex M / Table 6.9), AR and Hardox (unlisted; Engineer's approval: D1.1:2000 4.7.3 says unlisted metals "shall be qualified ... and have the Engineer's approval") |
| Processes | SMAW, SAW, GMAW (not GMAW-S), FCAW | Also GMAW-S, GTAW, ESW, EGW |
| Joints | Prequalified details, fillet and pass limits (D1.1:2000 Table 3.7: maximum single-pass fillet, SMAW 3/8 in flat, 5/16 in horizontal, 1/2 in vertical, 5/16 in overhead; GMAW and FCAW 1/2, 3/8, 1/2 and 5/16 in [scanned table, read approximately]) | Any detail, as tested |
| Preheat | Code table (Table 3.2 / 5.8), or Annex XI / B by chemistry; a lower value requires qualification | As on the PQR, within the essential-variable limits |
| Paperwork | Written WPS | WPS + PQR + test reports |

### 7.3 Essential variables (D1.1:2000 Table 4.5; scanned, read carefully)

Changes from the PQR that require requalification:

| Group | Variable | Limit |
|---|---|---|
| Filler | Strength | Increase in filler classification strength |
| Filler | SMAW type | Low-hydrogen to non-low-hydrogen |
| Filler | Classification | Change of classification (SMAW, SAW, GMAW, FCAW) |
| Filler | Diameter | Any increase (SMAW, GMAW, FCAW); more than 1/32 in up or down (SAW) |
| Electrical | Amperage | More than 10 % (SAW, GMAW, FCAW); outside the maker's range (SMAW); more than 25 % (GTAW) |
| Electrical | Voltage | More than 7 % (SAW, GMAW, FCAW); more than 25 % (GTAW) |
| Electrical | Wire feed speed | More than 10 % |
| Electrical | Travel speed | Read as more than 15 % (SAW), 25 % (GMAW, FCAW) and 50 % (GTAW); the scan is unclear |
| Electrical | Heat input | Increase of more than 10 % where CVN tests are required (note 5: only "when heat input control is a contract document requirement") |
| Electrical | Current type, polarity, transfer mode (GMAW) | Any change |
| Gas | Composition | Any change in gas or nominal percentage |
| Gas | Flow | Total flow more than +25 % or -10 % (GMAW) |
| General | Passes | Groove passes more than ±25 % |
| General | Position | Not qualified by Table 4.1 |
| General | Thickness | Beyond the Table 4.2 range |
| General | Base metal | Change of base metal or combination |
| General | Vertical progression | Uphill to downhill or back |
| General | Groove | Groove type; groove angle down, root opening down, root face up beyond tolerance |
| General | Backing or back-gouging | Omission of either |
| General | Preheat | Decrease of more than 25 °F (GTAW 100 °F) |
| General | Interpass | Decrease of more than 25 °F; increase of more than 100 °F if CVN is required |
| General | PWHT | Addition or deletion |

A decrease in filler strength is allowed without requalification (note 2), so an undermatching
change needs no new PQR.

### 7.4 PQR testing

| Weld | Tests | Thickness qualified |
|---|---|---|
| CJP groove, plate T from 1/8 to 3/8 in | 2 reduced-section tension, 2 root bends, 2 face bends | 1/8 in to 2T |
| CJP groove, plate T over 3/8 and under 1 in | 2 tension, 4 side bends | 1/8 in to 2T |
| CJP groove, plate T of 1 in and over | 2 tension, 4 side bends | 1/8 in to unlimited |
| Fillet (plate T-test) | Macroetch on 3 faces, for the maximum single-pass and minimum multi-pass sizes. If the consumable is not prequalified, an extra groove plate with all-weld-metal tension | Unlimited thickness; fillet size as tested |
| All tests | VT of every test plate; RT or UT of groove test plates. One plate per position. A CJP qualification qualifies any fillet or PJP for any thickness | (Table 4.2 notes) |
| CVN | Only when contract documents require it (Annex III, 2000; all CVN requirements gathered in Table 6.7, 2020) | |

For AR joints, add a HAZ hardness traverse on the macro. Hold the plate 48 h before VT and MT
(inference). The 2000 PQR form records tensile results, bend results, VT (undercut, porosity,
convexity), RT and UT report numbers, fillet macroetch results, the welder, the laboratory and
the signer.

### 7.5 Welder performance qualification (D1.1:2000)

- **Positions** (Table 4.8, plate groove tests):
  - 1G qualifies flat (F) groove, and F and horizontal (H) fillet.
  - 2G qualifies F and H.
  - 3G qualifies F, H and vertical (V).
  - 4G qualifies F and overhead (OH) groove, and F, H and OH fillet.
  - 3G + 4G qualifies all positions.
  - Fillet tests: 1F qualifies F; 2F F and H; 3F F, H and V; 4F F, H and OH; 3F + 4F all.
- **Thickness** (Table 4.9):
  - A 3/8 in groove test plate (1 face bend + 1 root bend) qualifies 1/8 to 3/4 in.
  - Over 3/8 and under 1 in (2 side bends) qualifies 1/8 in to 2T.
  - A 1 in plate (2 side bends) qualifies 1/8 in to unlimited. Groove qualification also
    qualifies fillets on unlimited thickness.
  - Fillet option 1 (1/2 in plate, fillet break plus macroetch) and option 2 (3/8 in plate,
    2 root bends) each qualify 1/8 in to unlimited.
- **Requalification triggers** (Table 4.10):
  - a new process (GMAW-S counts as a separate process);
  - a higher SMAW F-number (F4 is the EXX15, EXX16 and EXX18 low-hydrogen group);
  - an electrode and shielding combination not covered by an AWS A5 specification;
  - a new position, thickness or diameter;
  - a change of vertical progression;
  - omitting backing that was used in the test.
- **Continuity** (4.1.3.1): a qualification stays in effect indefinitely unless the welder has not
  used the process for more than six months, or there is "specific reason to question" the
  welder's ability.
- **Base metal.** Base metal is not among the performance essential variables listed, so a welder
  qualified on A36 is not requalified for AR. The WPS is (inference from Table 4.10).

### 7.6 Records

Keep, per job and on file:

- WPS, PQR and lab reports;
- each welder's WPQ and continuity log;
- consumable certificates and lot numbers, and electrode oven logs;
- preheat and interpass readings: where, with what instrument, and the time;
- heat input, or the IE or IP readings for pulsed welds;
- the mill certificate for each AR heat: its CET or CEV and the brand that sets the preheat
  table;
- NDT reports with the time after welding;
- repairs.

D1.1 requires the written WPS to be "available to those authorized to use or examine them"
(D1.1:2000 3.6).

## 8. Safety notes that change with material

| Hazard | Limit or rule | Applies when | Source |
|---|---|---|---|
| Manganese fume | OSHA PEL **5 mg/m³ ceiling** (Table Z-1); NIOSH REL 1 mg/m³ TWA, 3 mg/m³ STEL; ACGIH TLV **0.02 mg/m³ respirable, 0.1 mg/m³ inhalable** (8 h TWA, 2012); Cal/OSHA 0.2 mg/m³ | All steel welding. Higher with high-Mn fillers and fluxes, FCAW-S, and confined spaces. 307 filler is "18 8 Mn" type | 29 CFR 1910.1000 (eCFR); OSHA chemical data 501; CDC NIOSH (2026-03-09) |
| Hexavalent chromium | OSHA PEL **5 µg/m³** 8 h TWA; action level **2.5 µg/m³** (29 CFR 1910.1026) | 307, 309 and other stainless fillers, buffer layers, and CCO overlays (25-30 % Cr in JADCO's deposit) | eCFR 1910.1026 |
| Nickel | PEL 1 mg/m³ | Stainless fillers | Table Z-1 |
| Iron oxide fume | PEL 10 mg/m³ | All | Table Z-1 |
| Welding fume generally | IARC lists welding fume as a cancer risk to humans (AWS FS 1, 11/2024). ANSI Z49.1 §5.5 "special ventilation precautions" when chromium, manganese, nickel or zinc are other than trace constituents (AWS FS 1) | All | AWS Fact Sheet No. 1 (11/2024); No. 38 (10/2023) |
| Ventilation and respirators | Measure exposure; engineering controls first; respirators if not enough (AWS FS 38); 29 CFR 1910.252(c) | All; FCAW makes more fume than gas-shielded processes (AWS FS 38) | AWS; eCFR 1910.252 |
| Primer and zinc | Remove primer near joints; ventilate (SSAB); galvanized parts need zinc precautions (1910.252(c)(6)) | Primed AR; galvanized assemblies | SSAB; eCFR |
| Preheating | Torches and heating mats near flammables; hot plate burns; crayons only indicate a threshold and do not control (TWI) | AR and A514 preheats of 120-400 °F | TWI; inference |

## 9. What the owner's machine list will change

When the owner sends machines, processes, wires and gases, the generic rows narrow to the shop's
own.

| Owner's information | What it changes |
|---|---|
| Pulse capability and an energy readout | Whether GMAW-P is usable, and how heat input is recorded |
| Which wires are H4 | Which wires may be used on AR plate |
| Which AR brands are bought | Which preheat table governs |
| Customer codes (D1.1, D14.x or mining specifications) | Which pairs need PQRs |

The full question list is in R33-FW §4.

## Not found or unverified

- **The current D1.1 (2025) text.** Not read. Clause and table numbers above are from the
  public-domain 2000 edition and the AWS 2020 preview; values may have changed.
- **D1.1:2020 Table 5.7 contents** (prequalified GMAW shielding gases). Not read. Confirm that a
  given blend is a prequalified option before relying on it (it matters for Example 1 in
  `wps-template.md`).
- **The prequalified status of GMAW-P in D1.1:2020 or 2025.** Not verified. The preview says
  only that waveform qualification rules were added.
- **Travel speeds** for FCAW, MCAW and SMAW. Not published by the makers read.
- **GTAW parameters; E307 and E309 SMAW parameters; ER307-specific GMAW parameters.** Not found.
  The 307 row uses Lincoln's ER3XXLSi stainless table (inference).
- **North American AR producers' maximum heat input.** No SSAB Americas, Nucor or CMC
  maximum-heat-input table found. Cliffs tables preheat by heat input (R34 data [S]).
- **SSAB AR450F and AR500F preheat tables.** Not found this session. The generic AR450 and AR500
  rows rely on Cliffs [S] and Algoma.
- **EN 1011-1 efficiency table and EN 1011-2 text.** Not read. The k factors are SSAB's.
- **EN 1090-2 Table 23.** Read only from secondary hosts; the edition quoted is 2008.
- **D1.1 2000 Table 3.7 and Table 4.5 travel-speed limits.** Read from a poor scan; marked
  approximate.
- **Two Lincoln C4.200 misprints:** the stainless 98/2 Ar/CO₂ transition currents for 0.035 and
  0.045 in look swapped, and two gas mixes are printed as "90% Argon, + 2% Oxygen" and "38%
  Helium + 65% Argon + 7% CO2".
- **R34 data error:** the Astralloy heat-input conversion (§5.2).

## Sources

All read 2026-12-04. Dates are the documents' own.

**Codes and standards**

- AWS D1.1:2000, *Structural Welding Code - Steel* (17th ed., superseded; public-domain copy
  incorporated in 30 CFR 250.901). https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf
- AWS D1.1/D1.1M:2020 public preview (foreword, summary of changes).
  https://pubs.aws.org/Download_PDFS/D1_1_2020SecondP_PV.pdf
- ISO/TR 18491:2015 draft (2014-11), as hosted by SSAB WeldCalc.
  unofficial copy of ISO/TR 18491:2015, read but not linked
- ISO 13916:2025 catalog page (edition 3, 2025-08). https://www.iso.org/standard/88397.html
- AWS B2.5/B2.5M:2021 catalog page.
  https://pubs.aws.org/p/2106/b25b25m2021-specification-for-measurement-of-welding-power-source-output-for-calculation-of-welding-procedure-heat-input
- Lincoln, *ASME Code Requirements QW-409.1 of ASME IX* (article).
  https://ch-delivery.lincolnelectric.com/api/public/content/16193e81eadf469f8a6c1181448f3481
- EPRI 1022881, *Instantaneous Power Monitoring for GMAW*.
  https://restservice.epri.com/publicdownload/000000000001022881/0/Product
- EN 1090-2 Table 23 [S]: https://www.mec-engineering-spreadsheets.com/documentation-area/welding-specifications-4/

**Steel producers**

- SSAB, *Welding of Hardox*, 103-EN V4 2026.
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf
- SSAB, preheat web table.
  https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- SSAB, heat input page. https://www.ssab.com/en/support/how-to-process/how-to-weld/welding-heat-input/heat-input
- SSAB, *Welding of Strenx*, 420-EN V1 2026.
  https://www.ssab.com/-/media/files/en/strenx/420-en-welding_of_strenx-v1-2026-consid_ab-a4-web.pdf ;
  TechSupport #64. https://www.ssab.com/-/media/files/en/strenx/64-techsupport-static-strength-in-joints-of-strenx-grades-en.pdf
- SSAB Americas AR400F and AR235 pages (via R34 data).
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f
- Algoma, *Heat-Treated Steel Plate* (PDF created 2025-09-16).
  https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf
- Cleveland-Cliffs (ArcelorMittal USA) HARDWEAR brochure, September 2017 [S host], via R34 data.
  https://highstrengthplates.com/wp-content/uploads/2021/07/hardwear-brochure.pdf
- SSAB Wear Solutions CCO data sheet 2012-03-14 [S host].
  https://www.dmsupplies.com/wp-content/uploads/2020/12/020_SSAB-Wear-Solutions_Chromium-Carbide-Overlay-Plate-datasheet.pdf
- JADCO Chromeweld 600, rev 06 2025-08-01. https://jadcomfg.com/wp-content/downloads/chromeweld-600.pdf
- HardSteel FAQ. https://hardsteel.com/about/faqs/

**Consumable makers**

- Lincoln C4.200, *GMAW Product and Procedure Selection*, 08/14.
  https://ch-delivery.lincolnelectric.com/api/public/content/3966f03d7d874608a20d73baf0795626
- Lincoln Excalibur 7018 MR. https://www.lincolnelectric.com/en/Products/excalibur7018mr_smaw
- ESAB Atom Arc 7018. https://www.esab.com/us/nam_en/products-solutions/product/filler-metals/mild-steel/stick-electrodes-smaw/atom-arc-7018/
- Lincoln UltraCore 71A75 Dual.
  https://ch-delivery.lincolnelectric.com/api/public/content/3efc3041b77f411c967929d3fbba65ac?v=f9bf0bbd ;
  UltraCore 71A85. https://www.lincolnelectric.com/en/Products/ultracore71a85_fcawg ;
  UltraCore 360 M71. https://www.lincolnelectric.com/en/Products/ultracore360m71_fcawg
- Lincoln Innershield NR-232 (C3.2000.12, 05/2020).
  https://www.lincolnelectric.com/en/Products/innershieldnr232_fcaws
- Lincoln Metalshield MC-6. https://www.lincolnelectric.com/en/Products/metalshieldmc6_mcaw
- Hobart FabCOR 86R (rev 261015).
  https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/Fabcor86R.pdf ;
  FabCO 115. https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/Fabco115.pdf ;
  TM-711M. https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/TM_711M.pdf ;
  Element 71T1M. https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/Element_71T1M.pdf
- ESAB Dual Shield 7100 Ultra product sheet [S host].
  https://cx1content.unilogcorp.com/ug_csr/view/api/asset/v1/dam/assets/ITEM/DOC/file/189/ESB%20248000028_ProductSheet.pdf
- ESAB, *Submerged Arc Welding* handbook (02-10-08).
  http://eng.esab.co.kr/Web-App/Upload/2012/04/05/SUBMERGED%20ARC%20WELDING.pdf
- Lincoln filler-metal selection notes (SAW).
  https://ch-delivery.lincolnelectric.com/api/public/content/68d84dea69be4500b499480e19a468be?v=e2c7b09c

**Practice, TWI, AWS**

- TWI, preheat FAQ. https://www.twi-global.com/technical-knowledge/faqs/faq-why-is-preheat-used-when-arc-welding-steel-and-how-is-it-applied ;
  Tempilstik FAQ. https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-a-tempil-stick ;
  hold times FAQ. https://www.twi-global.com/technical-knowledge/faqs/faq-which-standards-stipulate-delay-time-before-inspecting-welds ;
  hydrogen cracks. https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-identification-045 ;
  lamellar tearing. https://www.twi-global.com/technical-knowledge/job-knowledge/defects-lamellar-tearing-047
- AWS *Welding Digest*, October 2024, "25 Hardfacing Tips".
  https://www.aws.org/magazines-and-media/welding-digest/2024/october/wd-oct-24-25-hardfacing-tips-a-best-weld-overlay-practice/
- RC Technical Services, *Suggestions for Preheating Structural Steel*, 2nd ed. [S] (AWS forum attachment).
  https://app.aws.org/mwf/attachments/16/286016/PreheatGuide.pdf
- Schaupp et al., "Waiting time before NDT ...", *Welding in the World* 65 (2021) [S].
  https://link.springer.com/article/10.1007/s40194-020-01060-5

**Safety**

- 29 CFR 1910.1000 Table Z-1 (eCFR). https://www.ecfr.gov/current/title-29/section-1910.1000
- 29 CFR 1910.1026 (eCFR). https://www.ecfr.gov/current/title-29/section-1910.1026
- 29 CFR 1910.252 (eCFR). https://www.ecfr.gov/current/title-29/section-1910.252
- OSHA chemical data, Manganese (06/14/2023). https://www.osha.gov/chemicaldata/501
- CDC NIOSH, *Welding Fumes and Manganese* (2026-03-09). https://cdc.gov/niosh/welding/about/index.html
- ACGIH manganese page. https://www.acgih.org/manganese-elemental-and-inorganic-compounds/
- AWS Safety and Health Fact Sheet No. 1 (11/2024).
  https://aws-p-001-delivery.sitecorecontenthub.cloud/api/public/content/Fact-Sheet-No.1 ;
  No. 38 (10/2023). https://aws-p-001-delivery.sitecorecontenthub.cloud/api/public/content/Fact-Sheet-No.38
