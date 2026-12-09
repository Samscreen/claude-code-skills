# Tool steel and thick plate welding

Read this for repair and build-up welding of O1, A2, D2, S7, H13 and prehardened tool steel, and
for welding AR and Hardox plate from 1.25 to 5 in (32 to 127 mm) and its thermally cut edges.

It extends the `welding-procedures` module, which holds the codes, the WPS and PQR, and the
general preheat, heat-input, filler and hydrogen rules for AR and quenched-and-tempered plate;
this module adds only tool steel and the thick range. Cutting, cut-edge hardness and postheat
after cutting are the `plate-cutting-and-machining` module's; hardfacing alloys and overlays,
`wear-surfacing`; choosing and heat treating tool steel, `tool-steel-tooling`.

## Rules

1. **Find the tool's condition and last tempering temperature before choosing a preheat.** An
   annealed tool is preheated hot, then reannealed or high-tempered and hardened again (fact
   `tsw-crucible-d2-annealed`). A hardened or prehardened tool keeps its hardness only if no step
   of the repair passes its last temper. Hardness alone doesn't give the temper: ask the
   toolroom or the heat treater's record.
2. **For a hardened cold-work tool, pick one maker's route on purpose.** Crucible stays below the
   last temper and keeps the hardness (fact `tsw-crucible-d2-hardened`). Uddeholm preheats above
   most low tempers and accepts the softening (facts `tsw-uddeholm-d2-preheat`,
   `tsw-uddeholm-hardness-drop`). Böhler splits by job: a low preheat for one or two layers, a
   high one for build-up (fact `tsw-bohler-d2-ranges`). A die tempered above all of these loses
   nothing; one tempered low softens under the higher preheats, so repair it within Crucible's
   limits or plan to reharden. Hot-work steel such as H13 preheats hotter still (fact
   `tsw-uddeholm-h13-preheat`).
3. **Hold the interpass and finish hot.** Keep the whole tool at preheat, never let the weld zone
   rise past Uddeholm's limit above it (fact `tsw-uddeholm-interpass`), and complete the repair
   in one heat (fact `tsw-uddeholm-finish-hot`). Weld short stringers, peen them, then cool
   slowly in a furnace or under insulation (fact `tsw-uddeholm-cooling`).
4. **Temper at once, below the last temper.** A hardened tool is tempered as soon as it reaches
   hand-warm (fact `tsw-uddeholm-temper`). A prehardened tool gets a post-heat below its own
   temper (fact `tsw-swiss-prehard-postheat`), so a structural 4140 stress-relief cycle, which
   runs hotter, softens it. Hobart's advice for quenched-and-tempered 4140 is to anneal or
   normalize first (fact `tsw-hobart-4140-qt`); a prehard tool that must keep its hardness
   follows its steel maker's route and a trial piece instead.
5. **Put matching tool-steel filler on the working face, and soft filler only beneath it.** A
   soft buffer (312, ERNiCrMo-3 or a maker's soft deposit) takes the shrinkage under a thick
   build-up, capped with hard layers. 312 is limited in service temperature (fact
   `tsw-312-800f`), so under hot-work tools, which run and are tempered hotter, use a nickel or
   matching buffer and ask the filler maker. TIG runs with the tungsten negative (fact
   `tsw-uddeholm-tig-negative`); confirm any data sheet that prints "D.C. positive" for TIG with
   its maker.
6. **Read thick-plate preheat from the mill's table for that grade, at its own basis.** SSAB's
   Hardox tables use single plate thickness: the thicker plate governs, and across grades the one
   needing most (fact `tsw-hardox-thicker-governs`). Algoma's tables use combined thickness.
   Hardox preheats step up to about 2 in and then flatten (facts `tsw-hardox-400-450-thick`,
   `tsw-hardox-500-550-thick`). Past the end of a grade's table there is no figure: ask the mill.
7. **Prove the preheat leaves a window below the maximum interpass.** Add each 25 °C (45 °F)
   raise that applies: heat input of 1.0 to 1.69 kJ/mm (fact `weld-hardox-heat-input-band`),
   high humidity or steel below 5 °C (41 °F), and very high restraint (fact
   `tsw-hardox-restraint`). Compare the sum with the maximum (fact `weld-hardox-interpass`).
   Hardox 500 and 550 over 30 mm (1.18 in) already sit one raise below it, so there is no window:
   weld at 1.7 kJ/mm or more in an unrestrained joint, use 307 or 309 filler (fact
   `weld-austenitic-no-preheat`), or get SSAB's answer in writing.
8. **Keep thick Hardox within its heat-input band.** From 30 mm up the band runs from 1.7 kJ/mm
   to SSAB's maximum (fact `tsw-hardox-max-heat-input`), both including the process factor (fact
   `weld-ssab-k`). For GMAW that is about 54 to 79 kJ/in of arc energy (arithmetic): spray or
   pulsed stringers, or submerged arc.
9. **Weld Hardox 600 over 30 mm and Hardox Extreme with austenitic filler, and still preheat.**
   SSAB's low-alloy table for Hardox 600 stops at 30 mm; only the austenitic table goes on (fact
   `tsw-hardox-600-austenitic`). Hardox Extreme takes austenitic filler only (fact
   `tsw-hardox-extreme`). An austenitic joint can't be flame cut later (fact
   `tsw-austenitic-no-flame-cut`). Only Hardox HiTuf may be stress relieved (fact
   `tsw-hardox-pwht`).
10. **Let the heat's own chemistry set preheat, not the grade name.** "AR500" from two mills is
    two steels with two tables, and North American mills publish little past 2 in single or 4 in
    combined. Use the mill on the certificate; with no table, calculate from that certificate's
    chemistry (fact `tsw-algoma-mtr-ce`; CET in fact `weld-ssab-cet`) and qualify by test.
    Hydrogen follows that mill too: SSAB asks for 5 ml/100 g (fact `weld-ar400f-preheat`),
    Algoma recommends H8 with more preheat above it; on thick restrained joints use the lower.
11. **Grind a thermal-cut joint face to bright metal before welding.** Every thermal cut on Hardox
    carries an oxide or nitride skin to remove (fact `cut-weld-oxide`), and some mills grind
    deeper (fact `cut-weld-grind`). Air or nitrogen plasma leaves nitride that causes porosity
    (fact `tsw-air-plasma-nitride`). Oxygen plasma gives a weld-ready edge on carbon steel (fact
    `tsw-oxygen-plasma-weld-ready`), but on wear plate the mill's removal rule still applies.
12. **Inspect oxyfuel-cut bevels on thick AR plate before welding.** Cut-edge cracks show hours to
    weeks after cutting (fact `cut-crack-delay`), most on hard, thick plate. Cut with the mill's
    cutting preheat, slow-cool cut parts stacked under an insulating blanket, and check bevels by
    magnetic particle or dye penetrant before fit-up.

## Mistakes

- **Preheating a hardened die by the annealed column.** That preheat tempers it soft. Use the
  hardened route and its temper limit.
- **One preheat for "D2" from memory,** as AI assistants give. It depends on the maker's route
  and the die's last temper.
- **Welding a tool in two sessions.** Cooling between them cracks it; finish hot.
- **Stress relieving a prehard tool on the structural 4140 cycle.** It loses its hardness.
- **A 312 buffer under a hot-work repair.** Its service limit is below the tool's; use nickel or
  matching filler.
- **Reading thick Hardox 500 preheat and adding nothing.** Restraint or low heat input reaches the
  maximum interpass.
- **E7018 on Hardox Extreme or on Hardox 600 over 30 mm.** Those take austenitic filler.
- **Taking Hardox 500's table for another mill's "AR500".** Different chemistry, different
  preheat.
- **Welding an oxyfuel bevel the day it was cut, unchecked.** A crack welded over is buried in
  the joint.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Tool repair record | No grade, condition or last tempering temperature | `GAP` | Record them before setting preheat |
| Tool preheat | Above the last temper, with no plan to retemper or reharden | `GAP` | Use a route below the temper, or plan the heat treatment |
| Tool post-weld | No temper, or a temper or stress relief above the last temper | `GAP` | Temper at once, below the last temper |
| Tool filler | 309 or 312 as the working face; 312 under hot-work tools | `DRIFT` | Matching filler on the face; nickel or matching buffer |
| Thick AR preheat | No mill named, or a thickness past the mill's table | `GAP` | The mill's table, or its written answer |
| Preheat window | Preheat plus raises at or above the maximum interpass | `GAP` | Higher heat input, austenitic filler, or the mill's answer |
| Thick heat input | A thick Hardox WPS outside 1.7 kJ/mm to the maximum | `DRIFT` | Set the range with k stated |
| Austenitic-only grades | Low-alloy filler on Hardox Extreme or Hardox 600 over 30 mm | `GAP` | Austenitic filler at the listed preheat |
| Cut joint faces | Air-plasma or oxyfuel faces welded unground; bevels not inspected | `DRIFT` | Grind to bright metal; MT or PT before fit-up |

## Why

### Choose the hardened-die preheat on purpose

- **The advice:** learn the die's last temper, then pick a maker's route that matches it.
- **The reason:** a cold tool cracks, since the weld metal turns to martensite between passes;
  a preheat above the temper softens the die. Uddeholm holds the tool above the weld metal's
  martensite start and says the hardness drop must be accepted.
- **What others do, and why:** Crucible and Swiss Steel stay below the temper to keep hardness;
  Böhler preheats low for a quick one- or two-layer repair and high for build-up.
- **What it costs:** below the temper, more crack risk and a tighter procedure; above it, a
  softer die or a reharden.
- **When to choose differently:** a die tempered high, or one being rehardened anyway, takes the
  hotter preheat freely.

### Check thick Hardox for a window

- **The advice:** add every raise to the table preheat and compare with the maximum interpass.
- **The reason:** too little preheat cracks the joint; passing the maximum tempers the plate and
  widens a soft zone. On Hardox 500 and 550 over 30 mm one raise closes the gap.
- **What others do, and why:** many shops weld thick AR plate with 307 or 309 to avoid preheat;
  that trades strength and cost for crack resistance.
- **What it costs:** a higher heat input needs heavier passes and position limits; austenitic
  filler costs more and adds chromium fume.
- **When to choose differently:** a joint in flat position with low restraint and a high heat
  input needs no raise.

### Inspect bevels before welding

- **The advice:** slow-cool thick oxyfuel-cut parts and inspect bevels before fit-up.
- **The reason:** cut-edge hydrogen cracks appear after the part has left the table, and once
  welded over they're inside the joint, found only in service or by volumetric testing.
- **What others do, and why:** some shops cut, bevel and weld the same shift, which works on thin
  plate where the risk is low.
- **What it costs:** a day or more of waiting and an MT or PT pass.
- **When to choose differently:** plasma, laser or waterjet cuts, and thin plate, carry less risk.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tsw-crucible-d2-annealed` | Crucible D2, annealed: preheat 700 to 900 °F (370 to 485 °C), keep above 700 °F, then reanneal or temper at 1425 °F (775 °C) for 6 h | [Crucible](https://crucible.com/eselector/prodbyapp/plastics/airdi150p.html) | "Preheat 700/900F(370/485C), maintain over 700F(370C) during welding." | 2026-12-09 | 2027-12-09 |
| `tsw-crucible-d2-hardened` | Crucible D2, hardened: preheat 25 to 50 °F (15 to 30 °C) below the last temper, 350 °F (175 °C) minimum; temper 25 °F (15 °C) below it after welding | [Crucible](https://crucible.com/eselector/prodbyapp/plastics/airdi150p.html) | "Preheat 25/50F(15/30C) below tempering temperature (350F(175C) minimum)." | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-d2-preheat` | Uddeholm D2 (Sverker 21) preheats to 250 ± 25 °C (480 ± 50 °F), annealed or hardened | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "Preheat material to 250°C ± 25°C / 480°F ± 50°F and maintain temperature" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-hardness-drop` | Uddeholm preheats low-tempered cold-work steel above its temper, about 200 °C (400 °F), and accepts the softening | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/239/2024/06/Tech-Uddeholm-Welding-EN.pdf) | "The hardness drop must be accepted" | 2026-12-09 | 2027-12-09 |
| `tsw-bohler-d2-ranges` | Böhler D2 (K110, 1.2379), hardened: 150 °C (300 °F) for one or two layers, 450 to 500 °C (840 to 930 °F) for build-up | [voestalpine Böhler Welding](https://www.voestalpine.com/highperformancemetals/app/uploads/sites/249/productdb/api/bw140e_welding-in-tool-making.pdf) | "(for 1-2 layers)" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-interpass` | Uddeholm D2: the weld zone stays within 150 °C (270 °F) above preheat | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "increase more than 150°C / 270°F above the preheating temperature" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-finish-hot` | Uddeholm: weld the whole repair while the tool is hot | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/239/2024/06/Tech-Uddeholm-Welding-EN.pdf) | "Partially welding, letting the tool cool down and then preheating later on to finish the job, is not to be recommended" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-temper` | Uddeholm D2: temper 25 °C (50 °F) below the last temper, 2 h | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "Temper 25°C / 50°F below previous tempering temperature for two hours." | 2026-12-09 | 2027-12-09 |
| `tsw-swiss-prehard-postheat` | Swiss Steel's prehardened 1.2312 brake-die steel (29 to 34 HRC): preheat 600 to 700 °F, post-heat 1000 °F; it prints TIG on DC positive | [Swiss Steel](https://swisssteel-group.com/content-media/documents/Data-Sheets/Swiss-Steel-USA-Canada/Tool-Steel/cold-work/Cryodur_2312_Brake_Die_SSI_Datasheet_06082021.pdf) | "Exceeding 1050°F could result in the loss of hardness." | 2026-12-09 | 2027-12-09 |
| `tsw-hobart-4140-qt` | Hobart: don't weld 4130 or 4140 quenched and tempered; anneal or normalize first; stress relief runs 1050 to 1250 °F | [Hobart](https://www.hobartbrothers.com/resources/technical-articles/4130-vs-4140/) | "Do not weld 4130 or 4140 steel in the quench and tempered or case-hardened condition." | 2026-12-09 | 2027-12-09 |
| `tsw-312-800f` | Lincoln limits ER312, listed for tool steels, to 800 °F (420 °C) | [Lincoln Electric](https://www.lincolnelectric.com/en/Products/lincolner312_gtaw) | "Applications should be limited to 800°F (420°C)" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-400-450-thick` | Hardox 400: 175 °C (347 °F) at 50.1 to 80 mm, 200 °C (392 °F) to 100 mm, the end of its table. Hardox 450: 150 °C (302 °F) at 40.1 to 160 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "40.1 - 160.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-500-550-thick` | Hardox 500 and 550: 200 °C (392 °F) from 30.1 mm, to 103 mm and 65 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "30.1 - 103.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-max-heat-input` | Maximum heat input for Hardox is 2.5 kJ/mm at 30 and 40 mm (SSAB prints 62.5 kJ/in) | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/how-to-weld-hardox/heat-input/calculations-of-heat-input) | "The recommended maximum heat input (Q) for Hardox® steel is outlined in the graph below." | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-600-austenitic` | Hardox 600's low-alloy table ends at 30 mm; with austenitic filler, 100 °C (212 °F) at 10.1 to 65 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "10.1 - 65.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-extreme` | Hardox Extreme: austenitic filler, 100 °C (212 °F) preheat and interpass, listed 12 to 19 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "12.0 - 19.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-algoma-mtr-ce` | Algoma sets AlgoTuf preheat by combined thickness and asks for the certificate's carbon equivalent on critical work | [Algoma](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) | "The carbon equivalent calculated from the mill test report should be used for critical applications." | 2026-12-09 | 2027-12-09 |
| `tsw-air-plasma-nitride` | Air plasma nitrides the cut face, which can cause weld porosity; Hypertherm's fix is filler with denitriders and deoxidizers | [Hypertherm](https://www.hypertherm.com/resources/more-resources/articles/guide-to-plasma-gas-selection/) | "this can cause porosity in welds" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Uddeholm](https://www.uddeholm.com/) welding guide and grade sheets; [voestalpine Böhler Welding](https://www.voestalpine.com/highperformancemetals/) guide | Tool-steel preheat, interpass, cooling, tempering, filler | Each maker's copyright; short quotes, values in our own words |
| [Crucible](https://crucible.com/) and [Swiss Steel](https://swisssteel-group.com/) data sheets | Hardened and annealed routes, prehard post-heat | Each maker's copyright; short quotes |
| [Hobart](https://www.hobartbrothers.com/), [Lincoln Electric](https://www.lincolnelectric.com/) | 4140 practice, 312 limit | Each maker's copyright; short quotes |
| [SSAB](https://www.ssab.com/) pages, brochure and handbook; [Algoma](https://www.algoma.com/) plate guide | Thick-plate preheat, heat input, filler, cutting | Each mill's copyright; short quotes, values stated with a link |
| [Hypertherm](https://www.hypertherm.com/) articles | Plasma edges before welding | Copyright Hypertherm; short quotes |
