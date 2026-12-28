# Welding procedures

Read this for which welding code governs, prequalified WPS against PQR, what a WPS, PQR and
welder qualification hold, preheat, interpass and heat input on structural and AR plate, filler
and hydrogen, dissimilar joints, welds under cyclic load, galvanized fume and visual acceptance.

It covers arc welding of carbon, high-strength and abrasion-resistant plate in a fabrication
shop. Which grade to buy is the `structural-and-wear-plate` module; cutting and machining,
`plate-cutting-and-machining`; hardfacing and overlays, `wear-surfacing`; screen hook design,
`screen-media`.

## Rules

1. **Name the code and its edition on the drawing.** AWS D1.1 governs structural steel (fact
   `weld-d11-current`); D1.0 was merged into it in 1972, so "D1.0" means D1.1 (fact
   `weld-d10-merged`). AWS D14.0 governs machinery and equipment (fact `weld-d14-replaces`): it
   classifies weldments, welds and loading, qualifies a WPS by prototype test, standard tests or
   prequalification, and covers machinery beyond its list only when owner and maker agree. The
   international route is ISO 3834-2 for the shop and ISO 15614-1 for the procedure test (facts
   `weld-iso3834-current`, `weld-iso15614-1-current`).
2. **Prequalify only steels the code lists for it.** A36 and A572 Grade 50 are on D1.1's list
   for prequalified WPSs. A514 is code-approved but needs a qualified WPS. AR and branded wear
   plate are unlisted: each needs a PQR, which covers only the steel combination tested, so
   AR400 to A36 doesn't cover AR400 to A572.
3. **Write the WPS from the PQR, and hold its essential variables.** A WPS names process, transfer
   mode, joint, position, base metals and thicknesses, filler, gas, electrical values per pass,
   preheat, maximum interpass, heat-input range and PWHT; the PQR records what was run and the
   test results. Raising filler strength, leaving low hydrogen, changing the steel combination
   or transfer mode, cutting preheat or adding PWHT needs a new PQR. Welders qualify separately
   (WPQ) by process, position and thickness.
4. **Take preheat from the code for listed steels and from the mill for the rest.** For
   prequalified steels with low-hydrogen processes, read the code's category table at the
   thickest part (fact `weld-d11-2025-preheat` shows A992's row). For AR and
   quenched-and-tempered plate, use that brand's chart (facts `weld-ar400f-preheat`,
   `weld-hardox-heat-input-band`) on its own thickness basis, single plate or combined, and at
   the heat input it assumes. With no chart, calculate from the certificate by CET (fact
   `weld-ssab-cet`; only up to 0.32 % carbon, fact `weld-cet-range`), D1.1 Annex B or AWS D14.8M,
   and qualify it. **A softer wear grade can need more preheat than a harder one:** AR235 may hold
   more carbon than AR400 (fact `weld-ar235-preheat`). Never pass the mill's maximum
   interpass (fact `weld-hardox-interpass`).
5. **Keep heat input in the window, computed as the limit was.** Too low cools too fast: hard
   HAZ, hydrogen cracks, poor fusion and lower toughness. Too high widens a soft HAZ that wears
   faster. D1.1 arc energy is amps × volts × 60 / (travel in/min × 1000), in kJ/in; SSAB's limits
   multiply it by k (fact `weld-ssab-k`). On pulsed GMAW, use the machine's true energy or power.
6. **Match filler on structural steel; undermatch, low-hydrogen, on AR plate.** E70 filler
   matches A36 and A572 Grade 50; A514 grooves take matching high-strength filler. AR and wear
   plate take low-strength filler (fact `weld-ssab-filler`). Austenitic 307 or 309 filler avoids
   preheat on most Hardox grades (fact `weld-austenitic-no-preheat`), but its fume carries
   chromium (VI): `wear-surfacing`, rule 12, has the controls.
7. **Control hydrogen by designator and storage.** Specify the H-designator (fact
   `weld-h-designators`). SSAB asks for 5 ml/100 g or less (fact `weld-ar400f-preheat`): H4
   electrodes or solid wire, not H8 or H16 flux-cored wire. Keep opened electrodes in a heated
   cabinet (fact `weld-e7018-oven`) within the code's exposure limits, and weld clean, dry steel.
8. **On dissimilar joints, the harder side sets preheat and interpass.** Preheat to the higher
   figure of the two plates, each at its own thickness, and stay under the lower maximum
   interpass. Use low-hydrogen filler matching the weaker side: A36 to AR400 takes E70
   low-hydrogen filler. A 307 or 309 buffer suits a joint the window can't reach.
9. **Weld cyclically loaded joints continuously, with ends kept off edges and holes.** D1.1
   prohibits intermittent fillets on cyclically loaded joints, and D14.0 lists its own prohibited
   joints. Fatigue cracks start at the weld toe and at each start and stop, and a harder plate
   doesn't help (fact `weld-fatigue-grade`). Stop weld ends short of plate edges (fact
   `weld-dnv-edge`) and clear of holes, wrap fillets around ends, start and stop where stress
   is low, and grind or TIG-dress critical toes.
10. **Remove zinc from the joint or extract the fume** (fact `zinc-indoors`).
11. **Accept welds by the named code's visual table, after cracks have had time.** Read the
    table of the edition and amendment the drawing names. On AR and quenched-and-tempered
    plate, accept no sooner than 48 hours after welding. D1.1 has asked that of A514 (fact
    `weld-d11-a514-48h`), and SSAB looks at 16 to 48 (fact `weld-crack-delay`). Record the time.

## Mistakes

- **A prequalified WPS for AR plate or A514.** Neither is prequalified; the joint was never
  proved. Qualify a PQR per steel combination.
- **"AWS D1.0" on a drawing.** It ended in 1972; write the D1.1 or D14.0 edition.
- **Reading a mill chart at the wrong basis.** Combined thickness read as single plate, or a
  heavy-pass chart used for a small fillet, underheats the joint.
- **Matching filler to AR plate's hardness.** Strong filler raises cracking risk and buys no
  wear; a hard cap is the `wear-surfacing` module's job.
- **H8 or H16 flux-cored wire on AR plate,** or E7018 left out overnight.
- **Stitch-welding a vibrating part against distortion.** Each stitch end starts a crack.
- **Preheating A36 to AR400 by the A36 table.** The AR side cracks; the harder side governs.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Code on drawings | No code, "D1.0", or no edition | `GAP` | Name D1.1 or D14.0 and its edition |
| WPS basis | AR or A514 on a prequalified WPS; a WPS outside its PQR | `GAP` | Qualify a PQR, or narrow the WPS |
| Preheat and interpass | AR WPS without the brand's chart, thickness basis or maximum interpass | `GAP` | Record the brand and its limits |
| Heat input | No range, or D1.1 arc energy checked against a k-based limit | `DRIFT` | State the range and formula |
| Hydrogen | Filler above 5 ml/100 g on AR plate; no oven log | `GAP` | H4 filler, and a cabinet with a log |
| Cyclic joints | Intermittent fillets, or weld ends at edges or holes | `GAP` | Continuous welds, ends held back |
| Inspection timing | A514 or AR welds accepted before 48 hours | `GAP` | Wait 48 hours; record the time |
| Galvanized fume | Indoor welding on zinc without exhaust | `GAP` | Local exhaust, or remove the zinc |

## Why

### Qualify AR plate by test

- **The advice:** run a PQR for each AR grade and mating steel, with the mill's sheet.
- **The reason:** AR plate isn't a listed base metal, and producers' preheats for the same
  nominal grade differ widely. A fillet T-test with a macroetch is cheap proof of fusion and no
  cracks.
- **What others do, and why:** some shops weld AR plate on an A36 WPS because it usually holds;
  the failures show in service as toe cracks.
- **When to choose differently:** work under no code may run on a written shop procedure;
  record that choice.

### The mill's chart, not a rule of thumb

- **The advice:** take preheat, maximum interpass and heat-input basis from the brand's chart.
- **The reason:** too little preheat cracks; too much, or too much heat input, tempers quenched
  plate and lowers its hardness. Each mill tested its own chemistry.
- **What others do, and why:** carbon-equivalent methods (CET, Annex B) work from the
  certificate and suit unbranded plate; SSAB finds them too conservative for its grades.

### Continuous welds on vibrating parts

- **The advice:** weld cyclically loaded joints continuously, with ends held back from edges
  and holes.
- **The reason:** a welded joint's fatigue strength is set by its geometry, and every weld end
  is a notch. A vibrating machine reaches millions of cycles quickly.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `weld-d11-current` | AWS D1.1/D1.1M:2025 with Amendment 1 is the current structural steel code | [AWS D1.1](https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/) | "D1.1/D1.1M:2025-AMD1 - Structural Welding Code–Steel" | 2026-12-07 | 2027-12-07 |
| `weld-d10-merged` | D1.0 was combined with D2.0 in 1972 to form D1.1 | [AWS D1.1:2025 preview](https://pubs.aws.org/Download_PDFS/D1.1-D1.1M-2025-AMD1_PV.pdf) | "given the designation D1.1, and retitled AWS Structural Welding Code" | 2026-12-07 | 2027-12-07 |
| `weld-d14-replaces` | AWS D14.0/D14.0M:2024 replaces D14.1, D14.3, D14.4 and D14.5 | [AWS D14.0 preview](https://pubs.aws.org/Download_PDFS/D14.0-D14.0M-2024_PV.pdf) | "This document combines and replaces AWS D14.1/D14.1M" | 2026-12-07 | 2027-12-07 |
| `weld-iso3834-current` | ISO 3834-2:2021 is current | [SIS](https://www.sis.se/en/produkter/manufacturing-engineering/welding-brazing-and-soldering/general/iso-3834-22021/) | "Comprehensive quality requirements Status: Valid" | 2026-12-26 | 2027-12-26 |
| `weld-iso15614-1-current` | ISO 15614-1:2017 with Amendment 1 is current; a revision is at final draft | [SNV](https://connect.snv.ch/en/iso-15614-1-2017-amd-1-2019) | "Now under development: ISO/FDIS 15614-1" | 2026-12-26 | 2027-06-26 |
| `weld-d11-2025-preheat` | D1.1:2025 minimum preheat for A992: 32 °F (0 °C) to 3/4 in, 50 °F (10 °C) to 1-1/2 in, 150 °F (65 °C) to 2-1/2 in, 225 °F (110 °C) over; 70 °F when the steel is below 32 °F | [ArcelorMittal](https://amiresources.arcelormittal.com/strapidata/uploads/A913_Welding_Preheats_aa7d635685.pdf) | "For metal at temperatures below 32 deg. F, minimum preheat is 70 deg. F" | 2026-12-07 | 2027-12-07 |
| `weld-ar400f-preheat` | SSAB AR400F: 60 °F (15 °C) to 3/4 in, 210 °F (100 °C) to 1.25 in, 300 °F (150 °C) to 2 in; filler at most 5 ml/100 g hydrogen | [SSAB](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f) | "using a maximum hydrogen potential of 5 ml/100g" | 2026-12-07 | 2027-12-07 |
| `weld-ar235-preheat` | SSAB AR235: 300 °F (150 °C) to 1/2 in, 400 °F (205 °C) over that to 1 in; carbon to 0.40 % | [SSAB](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235) | "400 [205]" | 2026-12-28 | 2027-12-28 |
| `weld-cet-range` | The CET preheat method is stated for 0.05 to 0.32 % carbon | [Dillinger](https://service.dillinger.de/d/en/e-service/tools/welding/help/embed_index.shtml) | "0.05 - 0.32" | 2026-12-28 | 2027-12-28 |
| `weld-d11-a514-48h` | D1.1:2000 accepted A514 welds no sooner than 48 hours after welding; the 2025 text wasn't read | [AWS D1.1:2000, 6.11](https://law.resource.org/pub/us/cfr/ibr/003/aws.d1.1.2000.pdf) | "not less than 48 hours after completion of the welds" | 2026-12-28 | 2027-12-28 |
| `weld-hardox-interpass` | Maximum interpass for Hardox 400 to 600 plate is 225 °C (437 °F) | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "225 °C (437 °F)" | 2026-12-07 | 2027-12-07 |
| `weld-hardox-heat-input-band` | Hardox preheats hold at 1.7 kJ/mm (43.2 kJ/in) or more; add 25 °C (45 °F) at 1.0-1.69 kJ/mm; below that, WeldCalc | [SSAB, Welding of Hardox](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "Tables 4a and 4b are applicable for heat inputs of 1.7 kJ/mm" | 2026-12-07 | 2027-12-07 |
| `weld-ssab-k` | Process factor k: GMAW 0.8, SMAW 0.8, SAW 1.0, GTAW 0.6 | [SSAB, Welding of Hardox](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "Thermal efficiency factors of different welding methods" | 2026-12-07 | 2027-12-07 |
| `weld-ssab-filler` | SSAB recommends filler of at most 500 MPa (72 ksi) yield on Hardox | [SSAB, Welding of Hardox](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "maximum yield strength of 500 MPa (72 ksi) are generally recommended" | 2026-12-07 | 2027-12-07 |
| `weld-austenitic-no-preheat` | 307 or 309 filler welds Hardox at 5-20 °C (41-68 °F) unpreheated, except Hardox 600 and Extreme | [SSAB, Welding of Hardox](https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf) | "They allow welding at room temperatures of 5-20 °C" | 2026-12-07 | 2027-12-07 |
| `weld-ssab-cet` | CET = C + (Mn + Mo)/10 + (Cr + Cu)/20 + Ni/40, in weight percent | [SSAB Welding Handbook](https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf) | "SSAB prefers the CET formula for the Hardox and Strenx grades" | 2026-12-07 | 2027-12-07 |
| `weld-h-designators` | H16, H8 and H4 mean at most 16, 8 and 4 ml diffusible hydrogen per 100 g of weld metal | [Lincoln Electric](https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Process-and-Theory/Added-Low-Hydrogen-Designators) | "corresponding to 16, 8, and 4 ml. per 100 grams of weld metal" | 2026-12-07 | 2027-12-07 |
| `weld-e7018-oven` | Opened low-hydrogen electrodes are kept at 250-300 °F (120-150 °C) | [Lincoln Electric](https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Welding-How-Tos/Storing-and-Redrying-Electrodes) | "Opened cans should be stored in a cabinet at 250 to 300°F (120 to 150°C)" | 2026-12-07 | 2027-12-07 |
| `weld-fatigue-grade` | A welded joint's fatigue strength doesn't depend on the parent steel's strength | [SSAB](https://www.ssab.com/en/support/how-to-design/general-design/fatigue/20-questions) | "The geometry of the weld alone determines the fatigue strength." | 2026-12-07 | 2027-12-07 |
| `weld-dnv-edge` | DNV's lap-joint fatigue details need weld ends over 10 mm (7/16 in, rounded up) from a plate edge | [DNV-RP-C203](https://rules.dnv.com/docs/pdf/DNVPM/codes/docs/2011-10/RP-C203.pdf) | "Weld termination more than 10 mm from plate edge." | 2026-12-07 | 2027-12-07 |
| `weld-crack-delay` | Hydrogen cracks are looked for 16-48 h after welding | [SSAB Welding Handbook](https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf) | "normally made 16-48 hours after the completion of welding" | 2026-12-07 | 2027-12-07 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [AWS](https://www.aws.org/) D1.1 page; D1.1:2025 and D14.0:2024 previews | Editions, history, scope, table titles | Copyright AWS; short quotes, the rest in our own words |
| [SIS](https://www.sis.se/) and [SNV](https://connect.snv.ch/) standard pages | ISO 3834-2, ISO 15614-1 status | Copyright; short quotes |
| [SSAB](https://www.ssab.com/) pages, brochure and handbook; [Lincoln Electric](https://www.lincolnelectric.com/); [ArcelorMittal](https://amiresources.arcelormittal.com/); [DNV](https://rules.dnv.com/) | Preheat, heat input, filler, hydrogen, fatigue, weld ends | Each maker's copyright; short quotes, values stated with a link |
| [OSHA regulations](https://www.osha.gov/laws-regs/regulations/standardnumber/1910) | Fume rules | US federal work, public domain |
