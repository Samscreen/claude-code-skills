# Tool steel and thick plate welding

Read this for repair and build-up welding of O1, A2, D2, S7, H13 and prehard tool steel, for AR
and Hardox plate from 1.25 to 5 in (32 to 127 mm), and for welding thermally cut edges.

It extends the `welding-procedures` module, which holds codes, WPS and PQR, and the general
preheat, heat-input, filler and hydrogen rules for AR plate; this module adds tool steel and the
thick range. Cutting and postheat after cutting are the `plate-cutting-and-machining` module's;
hardfacing, `wear-surfacing`; choosing and heat treating tool steel, `tool-steel-tooling`.

## Rules

1. **Learn the tool's condition and last tempering temperature first.** An annealed tool is
   preheated hot, then reannealed or high-tempered before hardening (fact
   `tsw-crucible-d2-annealed`). A hardened or prehard tool keeps its hardness only if no step
   passes its last temper. Hardness doesn't reveal the temper: ask for the heat-treat record.
2. **For a hardened cold-work tool, choose a maker's route on purpose.** Crucible stays below
   the last temper and keeps hardness (fact `tsw-crucible-d2-hardened`). Uddeholm preheats above
   low tempers and accepts the softening (facts `tsw-uddeholm-d2-preheat`,
   `tsw-uddeholm-hardness-drop`). Böhler preheats low for a one- or two-layer repair and high
   otherwise (fact `tsw-bohler-d2-ranges`). A die tempered low softens under the higher
   preheats: repair it within Crucible's limits or plan to reharden.
3. **Hold the interpass and finish hot.** Keep the whole tool at preheat, keep the weld zone
   within Uddeholm's rise above it (fact `tsw-uddeholm-interpass`), and finish in one heat (fact
   `tsw-uddeholm-finish-hot`). Weld short stringers, peen them, and cool slowly under insulation.
4. **Temper at once, below the last temper** (fact `tsw-uddeholm-temper`). A prehard tool's
   post-heat stays below its own temper (fact `tsw-swiss-prehard-postheat`), so the hotter
   structural 4140 stress relief softens it. Hobart says to anneal or normalize
   quenched-and-tempered 4140 before welding (fact `tsw-hobart-4140-qt`); a prehard tool that
   must stay hard follows its steel maker's route and a trial piece.
5. **Matching tool-steel filler goes on the working face; soft filler only beneath it.** A 312,
   ERNiCrMo-3 or soft-deposit buffer takes shrinkage under thick build-up, capped with hard
   layers. 312 has a service limit (fact `tsw-312-800f`), so under hot-work tools use a nickel
   or matching buffer and ask the filler maker. TIG runs with the tungsten negative, as Uddeholm
   says; confirm a sheet that prints "D.C. positive" for TIG with its maker.
6. **Read thick-plate preheat from that mill's table, on its basis.** SSAB uses single plate
   thickness, the thicker plate or the more demanding grade governing; Algoma uses combined
   thickness. Hardox preheat steps up to about 2 in, then flattens (facts
   `tsw-hardox-400-450-thick`, `tsw-hardox-500-550-thick`). Past a table's end there is no
   figure: ask the mill.
7. **Prove a window below the maximum interpass.** Add 25 °C (45 °F) for each that applies: heat
   input of 1.0 to 1.69 kJ/mm (fact `weld-hardox-heat-input-band`), humidity or steel below 5 °C
   (41 °F), and severe restraint (SSAB's handbook). Compare with the maximum (fact
   `weld-hardox-interpass`). Hardox 500 and 550 over 30 mm (1.18 in) sit one raise below it: weld
   so no raise applies, use 307 or 309 (fact `weld-austenitic-no-preheat`),
   or get SSAB's written answer.
8. **Keep thick Hardox in its heat-input band:** 1.7 kJ/mm up to SSAB's maximum (fact
   `tsw-hardox-max-heat-input`), both with k (fact `weld-ssab-k`). For GMAW that is about 54 to
   79 kJ/in of arc energy (arithmetic): spray or pulsed stringers, or submerged arc.
9. **Weld Hardox 600 over 30 mm and Hardox Extreme with austenitic filler, preheated** (facts
   `tsw-hardox-600-austenitic`, `tsw-hardox-extreme`). SSAB notes such joints can't be flame cut
   later, and allows stress relief on Hardox HiTuf alone.
10. **The heat's chemistry sets preheat, not the grade name.** Two mills' "AR500" are two steels
    with two tables, and North American mills publish little for thick joints. Use the mill on the
    certificate; with no table, calculate from its chemistry, up to 0.32 % carbon (facts
    `tsw-algoma-mtr-ce`, `weld-ssab-cet`, `weld-cet-range`), and qualify by test. Hydrogen follows
    the mill: SSAB 5 ml/100 g (fact `weld-ar400f-preheat`), Algoma H8 with more preheat above it; on
    thick restrained joints use the lower limit.
11. **Grind a thermal-cut joint face to bright metal.** Hardox cuts carry an oxide or nitride skin
    (fact `cut-weld-oxide`); some mills grind deeper (fact `cut-weld-grind`). Air and nitrogen
    plasma nitride causes porosity (fact `tsw-air-plasma-nitride`). Hypertherm calls oxygen
    plasma weld-ready on carbon steel, but on wear plate the mill's removal rule still applies.
12. **Inspect oxyfuel-cut bevels on thick AR plate before welding.** Edge cracks show from 48 hours
    to several weeks later (fact `cut-crack-delay`), so wait two days at least. Use the mill's
    cutting preheat, slow-cool cut parts stacked under a blanket, and check bevels by MT or PT
    before fit-up.

## Mistakes

- **One preheat for "D2" from memory,** as AI assistants give. It depends on the route and the
  die's last temper; the annealed column tempers a hardened die soft.
- **Welding a tool in two sessions.** Cooling between them cracks it.
- **Stress relieving a prehard tool on the structural 4140 cycle.** It loses hardness.
- **A 312 buffer under a hot-work repair.** The tool runs past 312's limit.
- **Thick Hardox 500 at the table preheat with restraint or low heat input.** It reaches the
  maximum interpass.
- **E7018 on Hardox Extreme or Hardox 600 over 30 mm.** Those take austenitic filler.
- **Hardox 500's table for another mill's "AR500".** Different chemistry, different preheat.
- **Welding an oxyfuel bevel unchecked the day it was cut.** A crack welded over is buried.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Tool record | No grade, condition or last temper | `GAP` | Record them before preheat |
| Tool heat | Preheat, temper or stress relief above the last temper, unplanned | `GAP` | A route below it, or plan the reharden |
| Tool filler | 309 or 312 as the face; 312 under hot-work tools | `DRIFT` | Matching face; nickel or matching buffer |
| Thick AR preheat | No mill named, or thickness past its table | `GAP` | The mill's table or written answer |
| Window | Preheat plus raises at or over the maximum interpass | `GAP` | Higher heat input, austenitic filler, or the mill |
| Heat input | Thick Hardox WPS outside 1.7 kJ/mm to the maximum | `DRIFT` | Set the range, k stated |
| Austenitic grades | Low-alloy filler on Hardox Extreme or 600 over 30 mm | `GAP` | Austenitic filler, listed preheat |
| Cut faces | Unground plasma or oxyfuel faces; bevels uninspected | `DRIFT` | Grind bright; MT or PT first |

## Why

### Choose the hardened-die preheat on purpose

- **The advice:** learn the last temper, then pick the route that fits it.
- **The reason:** a cold tool cracks as each pass turns to martensite; a preheat over the temper
  softens it. Uddeholm holds the tool above the weld metal's martensite start and accepts that.
- **What others do, and why:** Crucible and Swiss Steel stay below the temper to keep hardness;
  Böhler preheats low only for a one- or two-layer repair.
- **What it costs:** below the temper, more crack risk; above it, a softer die or a reharden.
- **When to choose differently:** a die tempered high, or being rehardened, takes the hot route.

### Check thick Hardox for a window

- **The advice:** add every raise to the table preheat and compare with the maximum interpass.
- **The reason:** too little preheat cracks; over the maximum the plate tempers and a soft zone
  widens. On Hardox 500 and 550 over 30 mm one raise closes the gap.
- **What others do, and why:** many shops weld thick AR plate with 307 or 309 to skip preheat.
- **What it costs:** heavier passes limit position; austenitic filler costs more and its fume
  carries chromium.
- **When to choose differently:** a flat, unrestrained joint at high heat input needs no raise.

### Inspect bevels before welding

- **The advice:** slow-cool thick oxyfuel-cut parts and inspect bevels before fit-up.
- **The reason:** cut-edge cracks appear after the part leaves the table; welded over, they are
  found only in service or by volumetric testing.
- **What others do, and why:** some shops cut and weld the same shift; on thin plate that holds.
- **What it costs:** at least two days' wait and an MT or PT pass; a crack can still show later.
- **When to choose differently:** plasma, laser or waterjet cuts, and thin plate, carry less risk.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tsw-crucible-d2-annealed` | Crucible D2, annealed: preheat 700 to 900 °F (370 to 485 °C), then reanneal | [Crucible](https://crucible.com/eselector/prodbyapp/plastics/airdi150p.html) | "Preheat 700/900F(370/485C), maintain over 700F(370C) during welding." | 2026-12-09 | 2027-12-09 |
| `tsw-crucible-d2-hardened` | Crucible D2, hardened: preheat 25 to 50 °F (15 to 30 °C) under the last temper, at least 350 °F (175 °C) | [Crucible](https://crucible.com/eselector/prodbyapp/plastics/airdi150p.html) | "Preheat 25/50F(15/30C) below tempering temperature (350F(175C) minimum)." | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-d2-preheat` | Uddeholm D2 preheat: 250 ± 25 °C (480 ± 50 °F), annealed or hardened | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "Preheat material to 250°C ± 25°C / 480°F ± 50°F and maintain temperature" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-hardness-drop` | Uddeholm preheats past a low temper, about 200 °C (400 °F), and accepts the softening | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/239/2024/06/Tech-Uddeholm-Welding-EN.pdf) | "The hardness drop must be accepted" | 2026-12-09 | 2027-12-09 |
| `tsw-bohler-d2-ranges` | Böhler D2 (1.2379), hardened: 150 °C (300 °F) for 1 or 2 layers, 450 to 500 °C (840 to 930 °F) otherwise | [voestalpine Böhler Welding](https://www.voestalpine.com/highperformancemetals/app/uploads/sites/249/productdb/api/bw140e_welding-in-tool-making.pdf) | "(for 1-2 layers)" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-interpass` | Uddeholm D2: weld zone at most 150 °C (270 °F) above preheat | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "increase more than 150°C / 270°F above the preheating temperature" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-finish-hot` | Uddeholm finishes the repair while the tool is hot | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/239/2024/06/Tech-Uddeholm-Welding-EN.pdf) | "Partially welding, letting the tool cool down and then preheating later on to finish the job, is not to be recommended" | 2026-12-09 | 2027-12-09 |
| `tsw-uddeholm-temper` | Uddeholm D2: temper 25 °C (50 °F) under the last temper, 2 h | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/productdb/api/uddeholm-sverker-21_welding-recommendations.pdf) | "Temper 25°C / 50°F below previous tempering temperature for two hours." | 2026-12-09 | 2027-12-09 |
| `tsw-swiss-prehard-postheat` | Swiss Steel 1.2312 prehard brake-die steel: preheat 600 to 700 °F, post-heat 1000 °F; its sheet prints TIG on DC positive | [Swiss Steel](https://swisssteel-group.com/content-media/documents/Data-Sheets/Swiss-Steel-USA-Canada/Tool-Steel/cold-work/Cryodur_2312_Brake_Die_SSI_Datasheet_06082021.pdf) | "Exceeding 1050°F could result in the loss of hardness." | 2026-12-09 | 2027-12-09 |
| `tsw-hobart-4140-qt` | Hobart: anneal or normalize Q&T 4130 or 4140 before welding; stress relief 1050 to 1250 °F | [Hobart](https://www.hobartbrothers.com/resources/technical-articles/4130-vs-4140/) | "Do not weld 4130 or 4140 steel in the quench and tempered or case-hardened condition." | 2026-12-09 | 2027-12-09 |
| `tsw-312-800f` | Lincoln limits ER312 to 800 °F (420 °C) | [Lincoln Electric](https://www.lincolnelectric.com/en/Products/lincolner312_gtaw) | "Applications should be limited to 800°F (420°C)" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-400-450-thick` | Hardox 400: 175 °C (347 °F) from 50.1 mm, 200 °C (392 °F) 80.1 to 100 mm (table end); Hardox 450: 150 °C (302 °F) 40.1 to 160 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "40.1 - 160.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-500-550-thick` | Hardox 500 and 550: 200 °C (392 °F) from 30.1 mm, to 103 and 65 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "30.1 - 103.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-max-heat-input` | Hardox maximum heat input: 2.5 kJ/mm at 30 and 40 mm (SSAB prints 62.5 kJ/in) | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/how-to-weld-hardox/heat-input/calculations-of-heat-input) | "30 2.5 1.18 62.5 40 2.5 1.57 62.5" | 2026-12-26 | 2027-12-26 |
| `tsw-hardox-600-austenitic` | Hardox 600: low-alloy table ends at 30 mm; austenitic filler, 100 °C (212 °F) at 10.1 to 65 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "10.1 - 65.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-hardox-extreme` | Hardox Extreme: austenitic filler only, 100 °C (212 °F) preheat and interpass, 12 to 19 mm | [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature) | "12.0 - 19.0 mm" | 2026-12-09 | 2027-12-09 |
| `tsw-algoma-mtr-ce` | Algoma uses the certificate's carbon equivalent for critical work | [Algoma](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) | "The carbon equivalent calculated from the mill test report should be used for critical applications." | 2026-12-09 | 2027-12-09 |
| `tsw-air-plasma-nitride` | Air plasma nitrides the cut face, which can cause porosity; Hypertherm's fix is filler with denitriders | [Hypertherm](https://www.hypertherm.com/resources/more-resources/articles/guide-to-plasma-gas-selection/) | "this can cause porosity in welds" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Uddeholm](https://www.uddeholm.com/), [Böhler Welding](https://www.voestalpine.com/highperformancemetals/), [Crucible](https://crucible.com/), [Swiss Steel](https://swisssteel-group.com/) | Tool-steel preheat, interpass, tempering, filler | Each maker's copyright; short quotes |
| [Hobart](https://www.hobartbrothers.com/), [Lincoln Electric](https://www.lincolnelectric.com/), [Hypertherm](https://www.hypertherm.com/) | 4140, 312, plasma edges | Each maker's copyright; short quotes |
| [SSAB](https://www.ssab.com/) pages, brochure and handbook; [Algoma](https://www.algoma.com/) | Thick-plate preheat, heat input, filler | Each mill's copyright; short quotes, values with a link |
