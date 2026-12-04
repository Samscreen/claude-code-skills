# Verification: R35 comparison (2026-12-04)

Research for a small US fabricator's engineering team on how A36, A572-50, A514, AR plate and Hardox compare in wear, fabrication, cost and selection. It ran in a session on 2026-12-04,
not from a claude.ai prompt, and is filed here because the owner allowed the general research to
be public (`docs/decisions.md`, 2026-12-04). It extends R34. The company's own choices are kept
privately. Links to unofficial copies of standards were removed before filing: where a figure was
read from one, the text says so and names the standard, which is sold by its publisher. The data
file the text names is merged, with the other R35 files' data, into
`2026-12-04-R35-plate-and-welding-data.jsonl` (its first key, `dataset`, names the file each row
came from; each row keeps its own keys). The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| In ASTM G65 Procedure A, A36 lost 2.250 g, AR400 1.350 g and AR500 1.009 g | verified on the sheet; it is a wear-plate maker's comparison (Abreco, which sells chromium carbide overlay plate), undated, so secondary | [Abreco wear rate comparison](https://www.moffattsupply.com/wp-content/uploads/filr/29725/Abreco%20-%20Wear%20Rate%20Comparison.pdf) |
| The American Galvanizers Association doesn't recommend galvanizing AR400; A514 (T-1) "can be successfully galvanized", but areas locally above 33 HRC or 150 ksi are unsuitable | verified | [AGA, AR400 Steel and T-1 (A514) Steel (2011-02-07)](https://galvanizeit.org/knowledgebase/article/ar400-steel-and-t-1-steel) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# A36, A572 Grade 50, A514, AR plate and Hardox compared: wear, fabrication, cost and selection

Research run 2026-12-04 for a small US plate fabricator (3/16 in to 6 in; plasma, forming,
rolling, welding, machining, some galvanizing; North American melt preferred). Every source was
read on 2026-12-04. The data file is `comparison.jsonl` (117 rows, dataset `comparison`), one
row per sourced comparative data point, with a `test_basis` key on every row.

This report covers how the five families compare and what decides the choice. It builds on, and
does not repeat, the earlier runs in `/home/user/claude-code-skills/research/runs/`:

- `2026-12-04-R34-fabrication-engineering.md` (cited as **R34-FAB**): AR and Hardox bending,
  cutting, welding, machining and heat limits.
- `2026-12-04-R34-branded-grades-and-hardox.md` (**R34-BR**): Hardox against generic AR.
- `2026-12-04-R34-standards-naming-buying.md` (**R34-STD**): standards, hardness conversion,
  Section 232.
- `2026-12-04-R34-north-american-producers.md` (**R34-NA**) and `2026-12-04-R33-forming-and-welding.md`
  (**R33-FW**).

Cross-standard specification tables and metallurgy belong to a separate run and are not repeated
here.

## Summary

1. **In the standard sand-abrasion test, AR400 lasts about 1.7 times as long as A36, not 4 to 10
   times.** One lab ran A36, AR200, AR400, AR400F, AR450 and AR500 through ASTM G65 Procedure A.
   Mass loss was 2.250 g for A36, 1.350 g for AR400, 1.009 g for AR500. That is a ratio of 1.67
   for AR400 and 2.23 for AR500 [W1]. A separate peer-reviewed G65-A test of Hardox 400 measured
   190 mm³, about the same as that lab's AR400 (about 172 mm³) [W3]. The larger multiples that
   circulate (SSAB WearCalc's 1.25 to 15 times; "4 to 5 times" in sales copy) are model output for
   coarse rock, not test results. Two sources quoting AR400 at 50–80 mm³ in G65-A disagree with
   both measurements by a factor of 2–3 [W4]. Use test data to rank grades. Price a liner's life
   only from a WearCalc run or from the shop's own wear history on that material.
2. **A514 and AR200 are not wear plate.** In G65 Procedure B, A514 at 269 HB lost 122 mm³ and
   AISI 1020 mild steel lost 133 mm³, only 8 % less. AISI 5160 at nearly the same hardness lost
   51 mm³ [W2]. In G65-A, as-rolled AR200 lost only 5 % less than A36 [W1]. In low-stress sliding
   abrasion, wear resistance comes from the martensite of quenched plate at 400 HBW and above (and
   from carbon), not from strength.
3. **Hardness stops being the deciding property in four cases:**
   - **Impact.** SSAB's own model gives Hardox 600 12.4 times mild-steel life in sliding but
     4.2 times in impact on the same ore [W6].
   - **Very hard abrasive.** Against corundum, Hardox 500 wore worse than S235 [W9].
   - **Gouging.** Work-hardening manganese steel beat A514 by 2.1 times at lower hardness [W2],
     and matched 600-class martensite once work-hardened [W10].
   - **Corrosion.** In wet or acid service the wear plate corrodes about like mild steel [W6].

   Even at one nominal hardness, fifteen 400 HB steels differed by more than 50 % in high-stress
   abrasion [W7]. The data for this, by microstructure, is in §1.3.
4. **Every fabrication property moves the wrong way from A36 to AR500. The jumps are at A514
   (bending, filler) and at Q&T AR (heat).**

   | Property, 1/2 in plate | A36 | A514 | Hardox 400 | AR500 |
   |---|---|---|---|---|
   | Minimum punch radius, bend line perpendicular to rolling | 1.5t | 1.75t | 3.0t (SSAB AR400F 4.0t) | 4.0t (Hardox 500) |
   | Springback | about 4° (355 MPa class) | — | about 17° (Hardox 450, 10 mm) | — |
   | Press force | — | — | 2.2–2.5 times a 355 MPa steel, each at its own tooling (Bisalloy: 5–6.4 times on the same tooling) | — |
   | Heat limit (hot forming, flame straightening, stress relief, galvanizing) | 1,200 °F | 1,100 °F | 302–482 °F | 302–482 °F |
   | Galvanizing | yes | yes, with care | AGA: not recommended | AGA: not recommended |

   Sources: [F1][F4][F5][F6][F8], R34-FAB.

   Plasma cutting is the one operation that doesn't change: SSAB says to use the same parameters
   as for mild steel [F7].
5. **Dissimilar joints:**
   - Take the higher preheat. Filler may match the lower-strength steel if it deposits
     low-hydrogen weld metal (AWS D1.1) [F12].
   - A514 is not prequalified under D1.1, so its joints need a WPS qualified by test, with a
     maximum interpass of 400 °F to 1-1/2 in and 450 °F over [F10][F11].
   - D1.1 and SSAB read thickness differently for a mixed joint. D1.1 takes the thickest part at
     the weld under the higher-strength steel's column. SSAB takes each plate at its own
     thickness. For 1/2 in A514 to 1 in A36 the readings give 125 °F and 50 °F (§6).
6. **Price (2025 to 2026):**
   - North American A36 plate rose from $800 per short ton in January 2025 to $1,122 in April
     2025, after Section 232 went to 25 % on March 12 (MEPS) [C1].
   - US plate stood at about $1,550 per short ton on November 10, 2026 (SMU) [C2], with record
     lead times of about 11 weeks [C3].
   - At service-center retail in December 2026, AR400F cost 1.4 to 2.0 times A36 per pound,
     depending on thickness. A572 Grade 50 cost 0.85 to 1.5 times A36 [C7]. At mill level, A572-50
     costs about $2.25 per cwt over A36 [C6].
   - A mill-direct order needs 20 tons (Cleveland-Cliffs) [C5].
   - No published grade extra for AR400, A514 or Hardox was found.
7. **Selection follows the load path:**
   - Structure that carries cyclic load (screen-box side plates, frames, cross members, brackets)
     is A572 Grade 50 or A36, bolted where it vibrates. McLanahan's side plates are A572-50 and
     fully bolted [S1]. One screen maker forbids welding on side plates [S2].
   - Wear surfaces are AR400 to Hardox 500/500 Tuf, bolted on as replaceable liners.
   - A514 suits the narrow case of a high-strength structural part that needs no wear resistance
     and may need galvanizing (§5).

## How to read the numbers (apples to apples)

| Pair of numbers | Comparable? | Why |
|---|---|---|
| G65 Procedure A vs Procedure B | **No** | B is one third of A's sliding distance (2,000 against 6,000 revolutions). G65 itself says the procedures can't be compared. The Bureau of Mines repeats this [W2]. |
| G65 mass loss vs volume loss | Yes, for steels | All the steels here are about 7.8 g/cm³, so 1 g is about 127 mm³ (inference). G65 requires volume loss to be reported. |
| G65 vs T-07 tester or Tampere crushing tests | **No** | Different apparatus, load and abrasive. Compare rankings only. |
| G65 vs WearCalc "relative service life" | **No** | G65 is a fine-sand test. WearCalc is a model for coarse rock, sliding or impact. |
| Hardox guaranteed hardness window vs generic AR "typical" hardness | **No** | A guarantee is a limit on every plate; a typical value is a center. See R34-BR. |
| Brinell converted to tensile vs a producer's typical tensile | **No** | The conversion gives Hardox 400 about 201 ksi. SSAB's typical value is 181 ksi [M1][M2]. |
| A6 X4 bend radii vs AR producers' radii | Partly | Both are punch radius over thickness, bend line perpendicular to rolling. A6 X4 is "suggested" for typical shops; Hardox's is a guarantee; generic AR's are recommendations. |
| SSAB BendCalc force, Hardox vs Domex | Partly | Each grade is bent with its own recommended (wider) die. On identical tooling the ratio is larger, as in Bisalloy's 5.0–6.4 times (R34-FAB §1.4). |
| MEPS vs SMU plate price | **No** | MEPS is US and Canadian A36, ex-works, 3/8–2 in, 72–96 in wide. The SMU excerpt doesn't state its basis. |

## 1. Abrasion wear

### 1.1 ASTM G65 dry sand and rubber wheel results

G65 is ASTM G65-16 (reapproved 2021) [W0]; no newer edition was found. Its own scope says it is
for "predicting the relative ranking" of materials, "not ... the exact resistance ... in a
specific environment". It also says Procedure B "should be used when the volume-loss values
developed by Procedure A exceeds 100 mm³" [W0]. The A36 and AR200 rows below exceed that, so
they sit outside the procedure's recommended range.

**One lab, one procedure (G65-A, 6,000 revolutions, 30 lbf)**, Alberta Research Foundation, from
an undated Abreco sheet hosted by a distributor [W1] [S]:

| Material as labeled | Hardness, BHN as printed | Mass loss, g | ≈ mm³ (÷ 7.85 g/cm³) | A36 loss ÷ this loss |
|---|---|---|---|---|
| 44W / A36 | 150.8 | 2.250 | 287 | 1.00 |
| AR 100 | 246.3 (doesn't fit the label; unverified) | 2.332 | 297 | 0.96 |
| AR 200 | 255.6 | 2.137 | 272 | 1.05 |
| AR 400F | 415.2 | 1.525 | 194 | 1.48 |
| AR 400 | 429.4 | 1.350 | 172 | 1.67 |
| AR 450 | 461.8 | 1.215 | 155 | 1.85 |
| AR 500 | 534.0 | 1.009 | 129 | 2.23 |

**Other measurements:**

| Material | Hardness | Procedure | Volume loss | Source |
|---|---|---|---|---|
| Hardox 400 | 372–435 HV, as the paper states | G65-00 A, 2 specimens | 190 mm³ | [W3], peer-reviewed 2020 |
| AISI 1020 mild steel | 127 HB | G65 B | 133 mm³ | [W2], US Bureau of Mines IC 9001, 1985 |
| ASTM A514 | 269 HB | G65 B | 122 mm³ | [W2] |
| 12 % Mn austenitic | 197 HB | G65 B | 57.1 mm³ | [W2] |
| AISI 5160 | 280 HB | G65 B | 51.3 mm³ | [W2] |

What this means for a fabricator:

- **AR400 against A36 is about 1.5 to 1.7 times in G65-A.** AR500 is about 2.2 times. AR400F
  lost 13 % more than the plain AR400 row in the same test, at 14 BHN lower hardness. That fits
  the "F" grades' leaner chemistry, but it is one test (inference).
- **A514 and AR200 behave like mild steel in this test.** Neither is a wear grade.
- The Bureau of Mines warns that a material wearing half as much in the test "probably will not
  last twice as long in the field because the test tends to exaggerate differences" [W2]. The
  vendor sheet claims the opposite for its overlay: 1:1 in the lab and 4–6:1 in the field [W1].
  Don't extrapolate either way without field data.
- **Unreliable numbers in circulation.** A reference site lists A36 at 250–300 mm³ and AR400 at
  50–80 mm³ in G65-A, with no source [W4]. That implies a ratio of 4 to 5. Both measured AR-class
  values are about 172–190 mm³. Don't use it.

### 1.2 SSAB WearCalc relative service life

WearCalc is SSAB's model, calibrated by its own field and lab work. It is the basis of every
"N times mild steel" Hardox claim. It gives ranges because the result depends on the rock.

**SSAB 2026 brochure, sliding wear, Hardox 400 = 1** [W5]:

| Mild steel | Hardox 400 | Hardox 450 | Hardox 500 / 500 Tuf | Hardox 550 | Hardox 600 |
|---|---|---|---|---|---|
| 0.2–0.8 | 1 | 1.1–1.5 | 1.3–2.1 | 1.5–4 | 1.8–8 |

On that scale, Hardox 400 lasts 1.25 to 5 times as long as mild steel, depending on the abrasive
(inference from the ratio).

**One mine, worked by SSAB engineers, mild steel = 1.0** [W6] (2003 article, older Hardox
generation):

| Case | Hardox 400 | 450 | 500 | 600 |
|---|---|---|---|---|
| Sliding, ore with soft minerals | 1.9 | 2.9 | 3.9 | 12.4 |
| Sliding, waste rock (plagioclase 56 %, quartz 14 %) | 1.6 | 2.5 | 3.1 | 15.1 |
| Impact, same ore, averaged over angles | 1.75 | 2.10 | 2.62 | 4.20 |

SSAB's design guide puts the change from fast "cutting" wear to slow "plowing" wear at the point
where the abrasive is less than 1.8–2.1 times harder than the steel. For granite that starts at
about 340 HBW [W8]. That is why AR400 and up separate sharply from A36 and A572 on coarse rock,
while G65's fine rounded quartz shows a smaller gap (inference). Quartz is about 1,070 HV [W6],
so no plate steel reaches the plowing regime against quartz-rich sand.

### 1.3 Same hardness, different wear

| Finding | Test | Source |
|---|---|---|
| Fifteen commercial 400 HB steels differed by **more than 50 %** in mass loss. The cause was chemistry and auto-tempered microstructure. | Granite, high-stress abrasion | Ojala et al., *Wear* 317 (2014) [W7] |
| Differences among three 500 HB grades "could not be explained by ... bulk hardness"; microstructure and hardenability decided them. A 600 HB grade wore up to 58 % less than a 400 HB grade. | Crushing pin-on-disc, granite to 12.5 mm | Valtonen et al. (2019) [W11] |
| One 500 HB steel at three grain sizes and the same hardness lost 1.626 g against 1.836 g, 11 % less with finer grain. Worn-surface hardness, not initial hardness, tracked wear. | High-stress dry-pot, granite | Haiko et al. (2020) [W12] |
| 5160 at 280 HB lost 58 % less than A514 at 269 HB. | G65 B | [W2] |

For an AR order, hardness is a necessary specification, not a sufficient one. A branded grade or
a fixed supplier makes wear life repeatable. A low-bid AR400 can wear 1.5 times faster than
another AR400 (inference from [W7]).

### 1.4 Where hardness stops helping

| Situation | What the evidence shows | What to use | Source |
|---|---|---|---|
| Impact (drop zones, crusher feed) | Hardness gains fall to about a third of the sliding gain: Hardox 600 gave 4.2 times in impact against 12.4 times in sliding. | A tougher grade with guaranteed Charpy (Hardox 500 Tuf), or a softer, thicker plate | [W6]; Charpy guarantees in R34-BR |
| Gouging and heavy impact | 12Mn austenitic at 197 HB beat A514 at 269 HB by 2.1 times in G65-B. Work-hardened Hadfield matched Hardox 600/Extreme in loose-abrasive tests. | Manganese castings or plate, which need impact to harden | [W2][W10] |
| Abrasive much harder than the steel (corundum, SiC, slag) | Hardox 500 was the worst of five steels against corundum | Overlay (chromium carbide) or ceramic | [W9][W3] |
| Fine, rounded abrasive (sand) | Gap from mild steel narrows to about 1.5–2.2 times in G65 | AR400–AR500, or overlay if life must multiply | [W1] |
| Wet or acidic slurry | Wear-plate corrosion rate is "roughly equal to mild steel"; the WearCalc advantage "may be partially reduced" | Rubber, polyurethane or stainless | [W6] |
| Service above 400 °F | Q&T AR loses hardness from 302–482 °F, by producer | Hardox HiTemp, HiAce, DILLIDUR 325 L | R34-FAB §6 |
| Structural steel under wear | S355 lost more than twice as much as Raex 400–500. Its surface work-hardened by 100–160 HV against 30–50 HV for Raex 400. | AR for the surface, A572 for the structure | [W13] |

## 2. Mechanical comparison (only what drives the choice)

The separate specification run holds the full tables.

| Family | Hardness | Yield | Tensile | Charpy | Basis |
|---|---|---|---|---|---|
| A36 | not specified; about 120–160 HB (inference from 58–80 ksi) | 36 ksi min | 58–80 ksi | none unless ordered | ASTM A36 |
| A572 Grade 50 | not specified | 50 ksi min | 65 ksi min | "to be negotiated" (scope) | R33 welding-and-materials |
| A514 | 235–293 HBW to 3/4 in, when used in place of tension tests | 100 ksi to 2-1/2 in; 90 ksi over (0.2 % offset or 0.5 % EUL) | 110–130 ksi to 2-1/2 in; 100–130 over | supplementary | A514/A514M-05 text [F9] (current edition not read) |
| Generic AR400F | 360–444 HBW (SSAB, 0.5–3 mm deep) | typical only | typical only | typical only | R34-BR |
| Hardox 400 | 370–430 HBW guaranteed, 0.5–3 mm deep | 1,000–1,300 MPa typical (tube) | 1,250 MPa typical | 45 J at −40 °C typical, 20 mm | [W5][M2] |

**Hardness to tensile, approximate** (ASTM A370 strength column via a service-center table [M1]
[S]): 150 HB ≈ 72 ksi; 269 HB ≈ 131 ksi; 401 HB ≈ 201 ksi; 444 HB ≈ 229 ksi; 495 HB ≈ 264 ksi.
A370 calls these approximate and warns that composition and processing shift them. For Q&T wear
plate the conversion runs high: 201 ksi against SSAB's 181 ksi typical for Hardox 400. Use a
producer's typical tensile for press-force estimates. E140 hardness-to-hardness conversions are in
R34-STD §3.2.

## 3. Fabrication at 1/4, 1/2, 1 and 2 in

Bend radius is punch radius over thickness (R/t), with the bend line perpendicular to rolling.
Preheat is the minimum preheat and interpass temperature in °F. "Hardox" values come from SSAB's
metric bands, so 1/4 in = 6.35 mm, 1/2 in = 12.7 mm, 1 in = 25.4 mm and 2 in = 50.8 mm. A dash
means not published or outside the grade's range.

### 3.1 Bending

| Grade | 1/4 in | 1/2 in | 1 in | 2 in | Source |
|---|---|---|---|---|---|
| A36 | 1.5t | 1.5t | 1.5t | 1.5t (2.0t over 2 in) | A6 X4 / AISI RP98-1 [F1] |
| A572 Grade 50 | 1.5t | 1.5t | 1.5t | 2.0t | [F1] |
| A514 | 1.75t | 1.75t | 2.25t | 4.5t | [F1] (A6 X4 group F) |
| SSAB AR235 | 3t | 4t | 8t | — (to 1.00 in) | R33-FW Table A |
| SSAB AR400F | 4.0t | 4.0t | 5.0t | 5.0t | R33-FW Table A |
| Hardox 400 | 2.5t | 3.0t | 4.0t | — (SSAB table ends at 50 mm) | R33-FW / [F4] |
| Hardox 450 | 3.0t | 3.5t | 4.5t | 4.5t | [F4] |
| Hardox 500 | 3.5t | 4.0t | 5.5t | 5.5t | [F4] |

- **Parallel to rolling.** A6 X4 multiplies by 1.5. Hardox lists its own values, about
  0.5–1.0t more [F1][F4].
- **Two notes on the A6 X4 values:**
  - A514's step from 2.25t to 4.5t at 1 in comes from its tensile-to-yield ratio of 1.10. A6 X4
    puts every steel at or below 1.15 in group F [F1].
  - Above 1 in, A514 needs a larger radius than Hardox 400 does at 1 in.
- **Springback.** SSAB BendCalc at 10 mm (0.394 in), 90° final angle [F5]:

  | Grade | Springback | Press force |
  |---|---|---|
  | Domex 355MC (A572-50 class) | 3.9° | 630 kN/m |
  | Hardox 450 | 16.6° | 1,380 kN/m |
  | Hardox 500 Tuf | 19.0° | 1,570 kN/m |

  10 mm Hardox 450 must be bent to about 73° to finish at 90°, so the die angle must allow it.
  SSAB's rule of thumb below 10 mm is springback in degrees ≈ Rm (MPa) ÷ 100, about 12.5° for
  Hardox 400 [F6]. A514's springback was not found. At 100 ksi yield it should fall between A572
  and Hardox, by SSAB's "100 MPa more yield ≈ 1° more springback" (inference).
- **Press force against A36.**
  - SSAB BendCalc at each grade's own tooling: Hardox 450 is 2.2 times a 355 MPa steel, Hardox
    500 Tuf 2.5 times [F5].
  - Bisalloy on the same tooling: 5.0 times (400 class) to 6.4 times (500 class) a Grade 250 steel
    (R34-FAB §1.4).
  - A514 by tensile ratio: about 1.4–2 times A36 on the same die (110–130 ksi against 58–80 ksi;
    inference).
  - Worked example: 1/2 in Hardox 400, 10 ft long, at minimum tooling, needs about 518 US tons
    (R34-FAB §1.4).

### 3.2 Cutting, machining, heat and coating

| Operation | A36 / A572-50 | A514 | AR400 class | AR500 class | Source |
|---|---|---|---|---|---|
| Plasma speed and parameters | baseline | as mild steel (no source found; inference) | same as mild steel (SSAB) | same as mild steel (SSAB) | [F7] |
| Plasma edge | — | flame-cut T-1 edges reach 41–46 HRC (anecdotal) | O₂ plasma heat-affected zone < 0.005 in; air plasma leaves a 0.006–0.010 in nitrided edge that can cause weld porosity unless ground [S] | same | [F8][F13] |
| Oxyfuel | no preheat | — | preheat or slow speed from about 2 in (Hardox 400 sensitive from 70 mm) | from about 1 in (Hardox 500 from 25 mm needs ≤ 300 mm/min unheated) | R34-FAB §3.3, §3.5 |
| Movement during cutting | low | — | Hardox "prone to more movement ... than ordinary steels" | same | [F7] |
| Punching and shearing | yes | — | Hardox 400/450 only, ≤ 10 mm (0.394 in) | no | [F7] |
| Drilling | HSS | HSS-Co about 50–75 sfm or carbide [S] | HSS-Co 7–9 m/min (23–30 sfm); carbide 50–70 m/min | HSS-Co 3–5 m/min; carbide 35–50 m/min; HSS only to 500 HBW | [F14]; R34-FAB §5.1 |
| Tapping | routine | "drills and form taps wonderfully" (forum) [S] | 4–8 m/min (Hardox 400) | 1–3 m/min; thread-mill from Hardox 550 | R34-FAB §5.2 |
| Machinability | A36 baseline | 40–70 % of AISI 1212 [S] | Cliffs HARDWEAR 400F mills at 45 % of A572-50 speed | 500F at 35 % | [F14]; R34-NA |
| Heat curving and flame straightening | ≤ 1,200 °F | ≤ 1,100 °F | not allowed: heat limit 302–482 °F by producer | same | AISC 360-16 M2.1 [F6b]; R34-FAB §6 |
| Hot-dip galvanizing (bath about 830 °F) | no significant change in properties (IZA study of A36, A572-50, A572-65) | "can be successfully galvanized"; reject areas locally above 33 HRC or 150 ksi; A514 is tempered ≥ 1,150 °F | AGA: "not recommended"; crack risk at cut, bent and welded areas; Hardox 500 surface softened to 202–230 HV10 in independent tests | same | [F8][F9]; R34-FAB §6 |

### 3.3 Welding at the same thicknesses

D1.1 values are D1.1:2025 Table 5.11, Category B (low-hydrogen), as quoted [F10] [S]. A514's
are the qualification-table minimums quoted from D1.1:2015 [F11] [S]. The SSAB A514 Grade S
values are the producer's suggestion "in the absence of a specified welding code" [F15]. AR
values are from R33-FW Table B.

| Grade | 1/4 in | 1/2 in | 1 in | 2 in | Maximum interpass | Filler |
|---|---|---|---|---|---|---|
| A36, A572-50 (D1.1 Cat. B) | 32 (70 if steel < 32) | 32 | 50 | 150 | none in code | E70 low-hydrogen |
| A514 (D1.1 qualification table) | 50 | 50 | 125 | 175 | 400 to 1-1/2 in; 450 over | matching E100/E110; or E70 low-hydrogen to a lower-strength member |
| A514 Grade S (SSAB suggestion) | 50 | 50 | 150 | 200 | as code | E10018-X, ER110S, E11XT |
| SSAB AR235 | 300 | 300 | 400 | — | — | E70 allowed "when matching consumables are not required" |
| SSAB AR400F | 60 | 60 | 210 | 300 | 400 (Cliffs) | E70 low-hydrogen, H ≤ 5 |
| Hardox 400 | none | none | 167 | 347 (2 in = 50.8 mm, just over SSAB's 50 mm break; 212 at 50 mm) | 437 | ≤ 500 MPa (E70/E80) or 307/309 |
| Hardox 500 | none | none | 347 | 392 | 437 | same |

- **Joint strength.** An E70 weld on AR400 or A514 undermatches the plate by design. The weld,
  not the plate, sets the joint's strength. Size it on E70 strength (inference; SSAB and
  Bisalloy recommend undermatching, R34-FAB §4.6).
- **Distortion.** No numeric comparison was found. SSAB notes Hardox moves more in thermal cutting
  than ordinary steel because of its residual stress [F7].

## 4. Cost and availability

### 4.1 Price signals

| Date | Measure | Value | Basis | Source |
|---|---|---|---|---|
| Dec 2024 | NA hot-rolled plate | $820/short ton | MEPS: US ex-works A36, 3/8–2 in, 72–96 in wide; US/Canada weighted | [C1] |
| Jan 2025 | same | $800 | same | [C1] |
| Feb 2025 | same | $899 | same | [C1] |
| Mar 2025 (Section 232 at 25 % from Mar 12) | same | $1,084 | same | [C1] |
| Apr 2025 | same | $1,122 | same | [C1] |
| Jun 2025 (Section 232 at 50 % from Jun 4) | same | $1,068 | same | [C1] |
| Sep 2025 | same | $980 | same | [C1] |
| Jan–Mar 2025 | Nucor plate increases | +$260/ton total; indexes up about $360, then down $60 | service-center letter [S] | [C4] |
| Oct 2, 2026 | Nucor plate increase, November book | +$60/short ton ($3/cwt) | mill letter | [C2] |
| Nov 10, 2026 | SMU plate assessment | $1,550/short ton | SMU; basis grade not stated in excerpt | [C2] |
| Nov 13, 2026 | Nucor plate increase, December book | +$70/short ton; fuel surcharge $40/short ton | mill letter; Kallanish reported on Nov 18 that it "fails to lift US plate" | [C2] |
| Week of Nov 2, 2026 | plate index; lead time | $1,540/ton; 11.12 weeks, "all-time record" | Zekelman snapshot of unnamed indices [S] | [C3] |
| Jan 3, 2027 shipments | SSAB Americas base plate increase | at least +$60/short ton | mill letter, via SMU | [C2] |

The MEPS and SMU figures are different series, so the roughly 90 % rise from January 2025 to
November 2026 is only indicative (inference). Section 232 at 50 % applies to steel "melted and
poured" abroad. Service-center executives said in September 2025 that it shut most imported plate
out, including about 300,000 t a year of Algoma plate [C8]. The 2026 proclamations and the Canada
and Mexico questions are in R34-STD §5.5.

### 4.2 Relative prices between the families

| Measure | A36 | A572-50 | A514 | AR400F | Hardox | Source |
|---|---|---|---|---|---|---|
| Mill grade extra, plate cut from coil, July 2026 | base | +$2.25/cwt (about +$45/short ton, about 3 %) | — | — | — | SDI price book [C6] |
| Retail $/lb, 1/4 in, Dec 2026 | 1.09 | 1.62 | — | 2.21 (2.0 times A36) | — | [C7] [S] |
| Retail $/lb, 1/2 in | 1.25 | 1.64 | — | 2.25 (1.8 times) | — | [C7] |
| Retail $/lb, 1 in | 1.58 | 1.34 | — | 2.25 (1.4 times) | — | [C7] |
| Service-center ranking, 2026 | lowest | 2nd | 5th (Q&T) | highest | — | Leeco [C9] |
| SSAB relative example (unstated units) | — | — | — | AR400 3,800; AR450 4,400 | Hardox 500 5,000 | R34-BR [B19] |

The retail rows mix piece sizes and suppliers, so they show order of magnitude only. The
AR500 and A514 pages on the same aggregator were unusable (Hardox was not listed there): one retail point each, or
$/lb errors. **No mill grade extra for AR400, A514 or Hardox was found in a public price book.**
Cliffs' 2025 public book lists size extras only [C5].

### 4.3 Minimums and stock

- **Mill direct:**
  - Cliffs: 20 tons minimum. Item extras are $0.30/cwt under 20,000 lb and $0.60/cwt under
    10,000 lb; under 6,000 lb, ask [C5].
  - SDI coil plate: 20-ton line items are base; 10–20 tons add $1/cwt; some sizes need up to
    400 tons [C6].
- **Service-center stock:**
  - West Central Steel: AR400 1/4–1-1/4 in (96 × 288); Hardox 450 3/16–1/4 in; A572-50
    3/16–2-1/2 in; A514 1/4–1 in [C10].
  - Mill Metals: Hardox 500 1/8–3 in and AR400F 3/16–1 in, 8 × 24 ft [C10b].
- **SSAB:** the common Hardox grades ship "within 48 hours" from more than 80 stock locations
  worldwide [W5].
- **SSAB Americas A514:**
  - Grades B, E, F, H, Q and S, 0.185 in to 6 in, depending on grade (E and Q to 6 in) [F15].
  - SSAB Americas' plate covers A514, AR400F and Hardox. The Q&T line is at Mobile, AL (R34-STD
    §5.5).

## 5. Selection guide

| Part | Family that suits | Why | Evidence |
|---|---|---|---|
| Perforated screen plate (punch plate), abrasive aggregate | AR400–AR500 or Hardox 450/500; A36 where wear is light | Wear on the bridges between holes. Perforated holes are plasma- or laser-cut in AR; punching is limited to Hardox 400/450 to 10 mm. Hooked edges must meet the AR bend radius. | Makers list AR200–AR500, Hardox 450/500, mild steel [S3][S4]; punching limit [F7]; hooks on Hardox punch plate are offered [S5] |
| Finger-deck tines | Not found in a primary source; AR400–Hardox 500 or spring steel (inference) | Bending cantilevers under impact need toughness as well as hardness | Not found |
| Bolted wear liners | AR400–AR500 / Hardox 450–500 | Sliding wear; WearCalc 1.1–2.1 times Hardox 400 for 450–500; bolting avoids welding preheat and lets the liner be replaced | [W5]; bolted wear parts [S6] |
| Chute and hopper liners, drop zones | Hardox 500 Tuf, 550 or 600 (SSAB); generic AR500 if no impact; manganese or rubber where impact dominates | Sliding plus impact; impact gains shrink with hardness | SSAB quarry brochure [S7]; [W6] |
| Screen box side plates | A572 Grade 50 (or A36), bolted | Fatigue under vibration; welds and holes concentrate stress; AR has no guaranteed Charpy and can't be repaired by heating | McLanahan [S1]; Dahua [S2] |
| Frames and cross members | A572-50 or A36; A514 only where weight is critical | Welded details govern fatigue, not yield (AISC Appendix 3, not read this session) | [S6] (inference for A514) |
| Hooks and tension strips | A36 or A572-50 (1.5t radius); AR235 (3–4t) if some wear is wanted | Tight bends and springback; AR at 2.5–4t with 15–19° springback | [F1]; R33-FW Table A; [F5] |
| Crusher wear parts | Hardox 500 Tuf/550/600 or manganese castings; frames in A572/A514 | Combined sliding and impact; gouging favors manganese | [S7][W2][W10] |
| Structural brackets and lugs | A36 or A572-50 | Weldable without preheat at thin gauges; can be galvanized; bendable at 1.5t | [F1][F8][F10] |
| Any part to be hot-dip galvanized | A36, A572-50; A514 with care | AR is "not recommended" and loses hardness | [F8] |

### Common mistakes

| Mistake | What goes wrong | Evidence |
|---|---|---|
| AR plate used as structure | No guaranteed toughness on Hardox 400/450/500 or most generic AR. Low elongation. Can't be heat-straightened or stress relieved. Welds undermatch it. | R34-BR finding 1; [F6b]; R34-FAB §4.6 |
| A514 or AR200 bought "for wear" | Wears like mild steel in sand abrasion | [W1][W2] |
| AR welded to A36 with filler matching the AR | High-strength filler raises hydrogen-cracking risk with nothing gained. D1.1 allows low-hydrogen filler matching the lower-strength steel, and AR producers ask for ≤ 500 MPa filler. | [F12]; R34-FAB §4.6 |
| AR welded to A36 with A36's preheat | The higher preheat governs | [F12][F16] |
| Galvanizing Q&T AR | Cracking at cut, bent or welded areas; hardness loss | [F8]; R34-FAB §6 |
| Hot forming or flame straightening Q&T AR | Heat limits 302–482 °F; AISC allows 1,100–1,200 °F only for structural grades | [F6b]; R34-FAB §6 |
| A514 heated past 1,100 °F, or stress relieved | AISC limit; reheat cracking risk | [F6b][F15] |
| Ordering "AR400" by hardness alone | 50 % wear spread at one hardness; no core or thickness guarantee | [W7]; R34-BR |
| Trusting "N times mild steel" claims | Fine-sand tests show 1.5–2.2 times; model claims are rock-specific | [W1][W5][W6] |

## 6. Dissimilar joints

**The rules:**

- **AWS D1.1:**
  - "In joints involving base metals of different groups, either of the following filler metals
    may be used: (1) that which matches the higher strength base metal, or (2) that which matches
    the lower strength base metal and produces a low-hydrogen deposit. Preheating shall be in
    conformance with the requirements applicable to the higher strength group" (D1.1:2015 Table
    3.1 note 1 [F12]; carried into D1.1:2025 §5.7.2 per a secondary site [S]).
  - The governing thickness is the thickest part at the point of welding (D1.1 Table 5.11, as
    quoted [F10]).
- **SSAB:** "the plate ... requiring the highest preheating temperature determines the required
  preheat and interpass temperatures" [F16]. JFE says the same (R34-FAB §4.4).
- **Bisalloy** uses combined thickness (R34-FAB §4.3).
- **Code status:**
  - A514 is listed in D1.1 but not prequalified: qualify the WPS by test (AWS Welding Digest,
    June 2025 [F11b]).
  - AR plate is not a D1.1-listed steel at all, so AR-to-A36 joints are welded to the producer's
    guidance under a qualified or shop procedure (inference; R33-FW §3.7).

**Worked joints** (derived from the tables above; AR rows from R34-FAB §4.4):

| Joint | D1.1 reading | Producer reading | Use | Filler |
|---|---|---|---|---|
| 1/2 in A514 to 1 in A36, fillet | A514 column at the thickest part (1 in): 125 °F | SSAB A514 at its own 1/2 in: 50 °F; A36 at 1 in: 50 °F | 125 °F (code governs when the job is under D1.1); max interpass 400 °F | E7018 / E71T-1 low-hydrogen (matches A36) |
| 1 in A514 to 1 in A572-50, butt | A514 125 °F; A572 50 °F | SSAB A514: 150 °F | 150 °F | E70 low-hydrogen if A572 strength suffices; E110 if the joint must develop A514 |
| 1/2 in Hardox 400 liner on 1 in A36 | not a D1.1 steel | Hardox: none; A36: 50 °F | 50 °F | E70 low-hydrogen, ≤ 500 MPa |
| 1 in Hardox 500 to 1 in A36 | — | 347 °F | 347 °F; max interpass 437 °F | E70 low-hydrogen or 307/309 |
| 3/4 in AR235 to 3/4 in A36 | — | 400 °F | 400 °F | E70 allowed by SSAB |

The A514-to-A36 row shows that the two methods disagree, as Summary item 5 says.

## Not found or unverified

- **A single G65 test of all five families together.** No one test was found. A36 and AR come
  from one lab [W1], A514 from another procedure [W2] and Hardox 400 from a third [W3]. No G65
  value was found for A572-50, AR235 or Hardox 450 to 600.
- **The Abreco/ARF sheet's date, G65 edition and specimen count.** Its AR100 row's hardness looks
  misaligned. The sheet is hosted by a distributor; it isn't an ARF report.
- **Grade extras ($/cwt) for AR400, AR500, A514 or Hardox** in any public mill price book. Index
  prices for AR plate (CRU, Fastmarkets, Argus) are behind paywalls. The MEPS 2025 Q4 and 2026
  monthly values are behind its paywall.
- **Wear plate tines, and screen side-plate material, from more than one OEM** (only McLanahan
  published a grade).
- **Springback and press force for A514** from a producer.
- **A514 machinability** from a mill (only vendor and forum sources).
- **A numeric distortion comparison** between families after welding or cutting.
- **Edition checks:**
  - AISC 360-22 M2.1 text was not read; 360-16 with its 2021 errata was.
  - The current ASTM A514 edition was not read; the quoted text is A514-05.
  - D1.1:2025 tables were read only through secondary sites. The A514 preheat values come from the
    2015 edition's Table 4.9.
- **The SMU plate assessment's basis grade.**
- **Whether hot-dip galvanizing affects A514's Charpy.** AGA addresses only cracking and
  hardness.

## Sources

Read 2026-12-04. [S] marks a secondary source.

**Wear**

- [W0] ASTM G65-16(2021), scope and significance: https://store.astm.org/g0065-16r21.html and the
  text copy at https://www.normadoc.com/media/file/28/42/3184edac56b40d02941a455e6995.pdf [S]
- [W1] Abreco, "Relative wear resistance of various wear plate materials", ASTM G65-A, Alberta
  Research Foundation (undated, distributor-hosted) [S]:
  https://www.moffattsupply.com/wp-content/uploads/filr/29725/Abreco%20-%20Wear%20Rate%20Comparison.pdf
- [W2] US Bureau of Mines, IC 9001, "Laboratory wear testing capabilities of the Bureau of Mines"
  (1985), Table 2: https://stacks.cdc.gov/view/cdc/235900/cdc_235900_DS1.pdf
- [W3] Czupryński, *Materials* 13(23):5445 (2020), Table 3:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7730896/
- [W4] MechCodex, "Dry sand / rubber wheel abrasion test volume loss" [S], recorded as unreliable:
  https://mechcodex.com/reference/dry-sand-rubber-wheel-abrasion-test-volume-loss
- [W5] SSAB, "Hardox hard and tough", 123-EN V4-2026:
  https://www.ssab.com/-/media/files/en/hardox/hardox-hard--tough123env42026pdf.pdf?m=20261116092324
- [W6] Bergkvist, Lowgren, Lofvenholm (SSAB Oxelösund), "Tough choices made simpler", Agg-Net,
  2003-12-01: https://www.agg-net.com/resources/articles/maintenance-repair/tough-choices-made-simpler
- [W7] Ojala et al., *Wear* 317 (2014) 225–232: https://doi.org/10.1016/j.wear.2014.06.003
  (abstract via https://researchportal.tuni.fi/en/publications/effects-of-composition-and-microstructure-on-the-abrasive-wear-pe/)
- [W8] SSAB, "Sliding wear relative to steel hardness":
  https://www.ssab.com/en/support/how-to-design/tipper-design/wear-resistance-in-tipper-bodies/sliding-wear-relative-to-steel-hardness
- [W9] Szala et al., *Adv. Sci. Technol. Res. J.* (2019): https://doi.org/10.12913/22998624/113244
- [W10] Zemlik et al., *Appl. Sci.* 14(23):11141 (2024): https://www.mdpi.com/2076-3417/14/23/11141
- [W11] Valtonen et al. (2019), Wear of Materials abstract:
  https://researchportal.tuni.fi/en/publications/comparison-of-various-high-stress-wear-conditions-and-wear-perfor/
- [W12] Haiko et al. (2020), University of Oulu repository:
  https://oulurepo.oulu.fi/bitstream/handle/10024/31720/nbnfi-fe2020062645904.pdf?sequence=1
- [W13] Ratia et al., *Tribology Online* 8(2) (2013):
  https://www.jstage.jst.go.jp/article/trol/8/2/8_152/_article

**Mechanical**

- [M1] O'Brien Steel, hardness table "per ASTM E-140, strength per ASTM A 370" (2019) [S]:
  https://www.obriensteel.com/wp-content/uploads/2019/04/OBrienSteelHardness-Table_2019.pdf ;
  ASTM A370-07 copy [S]:
  unofficial copy of ASTM A370, read but not linked
- [M2] SSAB, "Bending Hardox", 105-EN V3-2024:
  https://www.ssab.com/en/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf?m=20240912072244

**Fabrication**

- [F1] AISI RP98-1, "Fabrication guidelines for cold bending" (1998, republished 2022):
  https://www.buildusingsteel.org/wp-content/uploads/2022/05/AISI-RP98-1-Fabrication-Guidelines-for-Cold-Bending-republished-May-2022.pdf ;
  A6/A6M-26 scope listing: https://webstore.ansi.org/standards/astm/astma6a6m26
- [F4] SSAB bending tables, as [M2]
- [F5] SSAB, "Springback": https://www.ssab.com/en/support/how-to-process/how-to-bend/how-to-press-brake/how-to-set-up-the-press-brake/springback
- [F6] SSAB springback rule, as [M2]; SSAB Americas blog:
  https://www.ssab.com/en-us/ssab/blog/improve-workshop-operations-in-bending-and-forming
- [F6b] AISC, 15th Edition Manual errata (March 2021), Specification M2.1:
  https://www.aisc.org/media/drellugt/errata-to-15th-ed-manual-3rd-printing.pdf ; AISC 360-10 copy
  [S]: http://design.medeek.com/resources/DOCUMENTS/AISC_360-10.pdf
- [F7] SSAB, "Cutting Hardox wear plate", 106-EN V3-2025:
  https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf?m=20251212081215
- [F8] American Galvanizers Association, "AR400 steel and T-1 (A514) steel" (2011):
  https://galvanizeit.org/knowledgebase/article/ar400-steel-and-t-1-steel ; AGA design guide:
  https://galvanizeit.org/uploads/publications/Design_of_Products_to_be_Hot-Dip_Galvanized_After_Fabrication.pdf
- [F9] ASTM A514/A514M-05 text [S]: unofficial copy of ASTM A514/A514M-05, read but not linked ;
  WTIA Technical Note 15 (tempering ranges) [S]:
  unofficial copy of WTIA Technical Note 15, read but not linked
- [F10] Calibr, "Weld preheat chart" (AWS D1.1:2025 Table 5.11, verified 2026-10-09) [S]:
  https://calibr.pro/tables/weld-preheat-chart/ ; clause5.io, maximum interpass [S]:
  https://clause5.io/welding/maximum-interpass-temperature/
- [F11] Welding Answers, "Recommendations for welding T-1 steels" (D1.1:2015 Table 4.9) [S]:
  https://weldinganswers.com/recommendations-for-welding-t-1-steels/
- [F11b] AWS Welding Digest, June 2025 (Shaw):
  https://www.aws.org/magazines-and-media/welding-digest/2025/june/wd-june-2025-preheat-and-interpass/
- [F12] AWS D1.1:2015 Table 3.1 note 1 (copy) [S]:
  unofficial copy of AWS D1.1/D1.1M:2015, read but not linked ; D1.1:2025 §5.7.2 [S]:
  https://clause5.io/welding/dissimilar-metal-welding-d1-1/
- [F13] Hypertherm employee on Practical Machinist [S]:
  https://www.practicalmachinist.com/forum/threads/waterjetting-ar-400-plate-pierce-issues.257119/ ;
  PlasmaSpider [S]: https://plasmaspider.com/viewtopic.php?t=16192
- [F14] A514 machining, forum [S]:
  https://www.practicalmachinist.com/forum/threads/machine-ability-of-a514-steel-plate.370816/ ;
  seller page [S]: https://gangsteel.net/product/Pressure/Steel_Plate/A514-Gr-C-steel-plate.html
- [F15] SSAB Americas, ASTM A514 Grade S:
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/astm-a514/grade-s ;
  grade list: https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/astm-a514
- [F16] SSAB, "Factors affecting preheat and interpass temperatures":
  https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/factors-affecting-preheat-and-interpass-temperatures

**Cost and availability**

- [C1] MEPS International, North America steel prices (free sample table):
  https://mepsinternational.com/gb/en/products/north-america-steel-prices ; Section 232 dates:
  Fastmarkets, https://www.fastmarkets.com/insights/ghost-of-steel-past-a-timeline-of-2025-in-the-americas-steel-industry/
- [C2] Steel Market Update, plate news and assessment:
  https://www.steelmarketupdate.com/category/plate/ and
  https://www.steelmarketupdate.com/2026/11/13/nucor-aims-to-raise-plate-prices-by-70-ton-opens-december-orderbook/ ;
  Kallanish headline: https://www.kallanish.com/en/news/steel/market-reports/article-details/us-plate-market-rejects-price-increase-for-now-1126/
- [C3] Zekelman Industries Steel Snapshot, November 2026 [S]:
  https://pipexch.com/zekelman-industries-steel-snapshot-november-2026/
- [C4] Farwest Steel, Market overview mid-April 2025 [S]:
  https://www.farweststeel.com/market-overview-mid-april-2025/
- [C5] Cleveland-Cliffs, *Plate products & prices*, effective 2025-02-13:
  https://d1io3yog0oux5.cloudfront.net/_f6b1442df1e98e4e24f1e1ffeafb1310/clevelandcliffs/files/pages/clevelandcliffs/db/1184/description/2025+Documents/CLF_Pricebook_PlatePrice_2025.pdf
- [C6] Steel Dynamics price book, July 2026:
  https://www.steelmarketupdate.com/wp-content/uploads/sites/2/2026/05/SDI-5.8.26-eff-7.6.26.pdf
- [C7] Material Price Book, A36, A572 Gr 50, AR400F plate, December 2026 [S]:
  https://www.materialpricebook.com/prices/steel/a36/plate ,
  https://www.materialpricebook.com/prices/steel/a572-50/plate ,
  https://www.materialpricebook.com/prices/steel/ar400f/plate
- [C8] Metal Center News, "Steel plate report", 2025-09-28 [S]:
  https://www.metalcenternews.com/editorial/search-back-issues/September2025/steel-plate-report/45928
- [C9] Leeco Steel, "How much does steel plate cost: 2026?":
  https://www.leecosteel.com/news/cost-of-steel-plate
- [C10] West Central Steel, plates: https://www.wcsteel.com/product/plates/
- [C10b] Mill Metals, Hardox: https://millmetals.net/hardox

**Selection**

- [S1] McLanahan, inclined screens: https://www.mclanahan.com/products/inclined-screens
- [S2] Luoyang Dahua, screen box cracking (2019) [S]:
  https://www.huazn-ru.com/news/Fracture-Reason-and-Improvement-Method-of-Vibrating-Screen-Box-Cracking-and-Beam-Breakage.html
- [S3] Buffalo Wire Works, perforated plates: https://www.buffalowire.com/product-families/perforated-plates
- [S4] ASGCO, screen media: https://www.asgco.com/products/product_category/screen-media/ ; Produtiva:
  https://www.produtiva.net/v4/en/products/perforated-plate-screens/perforated-plate-screens-type-r-t/
- [S5] Brimonn, punch plate: https://www.brimonn.co.uk/products/perforated-plate/
- [S6] TEDA Ganghua, bolted against welded connections in vibrating screens (2026) [S]:
  https://www.tedametal.com/vibrating-screen-fatigue-bolted-vs-welded
- [S7] SSAB, Hardox in quarry and open-pit mining, 121 V6-2025:
  https://www.ssab.com/-/media/files/en/hardox/hardox-wear-plate-in-quarry-and-open-pit-mining-121v62025.pdf?m=20260227104736
