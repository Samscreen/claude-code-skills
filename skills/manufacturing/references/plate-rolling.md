# Plate rolling

Read this for rolling plate into cylinders and cones on 3-roll and 4-roll machines: flat ends,
sequences, capacity charts and derating, minimum diameter, springback, AR and Hardox, edges,
temperature, measuring and safety, with minimum bend radii by grade.

It covers pyramid, initial-pinch, double-pinch and variable-geometry 3-roll machines and 4-roll
machines, rolling A36, A572-50, A514, AR235 to AR500 and Hardox. The `plate-and-sheet-forming`
module takes the press brake, `structural-and-wear-plate` grade choice and heat limits,
`plate-cutting-and-machining` the cut edge, and `welding-procedures` the seam.

## Rules

1. **Know what the machine leaves flat.** A pyramid 3-roll can't prebend: bump the ends on a
   press brake, or add stock and trim. An initial-pinch 3-roll, for lighter work, is reloaded to
   prebend its second end; a double-pinch 3-roll prebends both ends, then reverses (fact
   `roll-carell-pinch-types`). A variable-geometry 3-roll prebends both edges in place, and a
   4-roll keeps the plate pinched throughout. Fact `form-roll-flats` gives the light-duty flat;
   near prebend capacity flats run larger, as the edge's short lever arm needs the most force
   (fact `roll-davi-prebend-limit`). Take the flat from the chart or a trial; leave trim stock.
2. **Read the chart's footnote first.** Each chart rates one yield and one diameter: about
   355 N/mm² (51.5 ksi) for one maker (fact `roll-davi-yield-scaling`), 260 N/mm² (37.7 ksi) at
   3 times the top roll for another (fact `roll-mg-chart-basis`). Prebending is rated below
   rolling, cones lower still: prebend on the roll, and the prebend column governs.
3. **Derate from the plate's real yield.** Force scales with yield and t² (fact
   `roll-davi-yield-scaling`): t_max = t_chart × √(Y_chart / Y_plate). Use the certificate's
   yield, not the grade minimum, and the maker's own factors where published. Read the width
   columns, never extrapolate, and center narrow plate. A roll rated 1/2 in (12.7 mm) takes
   (computed; AR yields typical, fact `roll-cmc-yield`):

   | Chart basis | A572-50 | A514 (100 ksi) | AR400F (175) | AR450F (181) | AR500F (220) |
   |---|---|---|---|---|---|
   | 355 N/mm² | 0.507 in | 0.359 in | 0.271 in | 0.267 in | 0.242 in |
   | 260 N/mm² | 0.434 in | 0.307 in | 0.232 in | 0.228 in | 0.207 in |

   One 370 HB grade takes about twice S355's force (fact `roll-creusabro-rolling`).
4. **Size the top roll for the loaded diameter.** The best 4-roll reaches 1.1 times the top roll
   at reduced load (fact `roll-davi-4roll-min-dia`); fact `form-roll-min-dia` gives mild steel
   1.2 times and AR and A514 2 times or more, since they must be bent far tighter than they end.
5. **Set the first pass from springback, then log it.** Radii to mid-thickness, x =
   R_loaded·Y/(E·t): R_loaded/R_final = 4x³ − 3x + 1 (E = 29,000 ksi, elastic-perfectly-plastic).
   No set until the loaded diameter is under E·t/Y: about 83 in (2.1 m) for 1/2 in at 175 ksi.
   Loaded inside diameter, computed:

   | 1/2 in (12.7 mm) plate | Target 24 in (610 mm) | 48 in (1219 mm) | 96 in (2438 mm) |
   |---|---|---|---|
   | A572-50 (50 ksi) | 21.2 in | 38.3 in | 64.2 in |
   | A514 (100 ksi) | 19.1 in | 32.0 in | 48.7 in |
   | AR400F (175 ksi) | 16.5 in | 25.7 in | 36.1 in |
   | AR500F (220 ksi) | 15.3 in | 23.1 in | 31.4 in |

   A hardness band spans a wide yield range, so plates of one grade finish differently: record
   loaded and finished diameters per grade and thickness.
6. **Close AR shells from the open side.** Roll passes in one direction, each a little tighter;
   never roll tight and open it back. Rebending cuts bendability (fact `roll-ssab-no-rebend`),
   and one mill adds half to its radii for single-pass pressing (fact
   `roll-bisalloy-rolling-radii`). Mild-steel shops roll a little tight, as shells open in
   handling; not on AR plate.
7. **Keep the loaded radius above the mill's minimum, with the grain round the shell.** The
   loaded radius is the tightest strain, and mill radii cover rolling (facts
   `roll-bisalloy-rolling-radii`, `roll-creusabro-rolling`). Set the bending roll's axis across
   the plate's rolling direction (fact `roll-jfe-direction`): the across column below. Wide
   plate cracks sooner at one radius (fact `roll-jfe-width`), so minimums are floors.
8. **Grind the rims before rolling AR or hardenable plate.** The edges transverse to the bend,
   the shell's rims, carry the strain (fact `roll-aisi-edges`): grind off thermal-cut hard edges
   and burrs full length, round corners, grind out nicks. No mill gives a rule for perforated AR
   plate: roll a perforated coupon to the loaded radius first.
9. **Roll AR plate warm:** 68 °F (20 °C) for SSAB AR235 (fact `form-ar235-radius`), 20 to 100 °C
   (68 to 212 °F) for one mill (fact `roll-bisalloy-rolling-radii`), above 10 °C (50 °F) for
   another (fact `roll-creusabro-rolling`). Heat only within the `structural-and-wear-plate`
   module's limits.
10. **Develop cones on mean diameters, and derate.** Mean end diameters D and d, height H: slant
    s = √(H² + ((D − d)/2)²), outer radius R = s·D/(D − d), inner R − s, sweep 180°·D/R. Tilt
    within the machine's limit, push the small end on a hardened cone shoe, allow trim there,
    and use the chart's cone rating.
11. **Measure stopped, and support big shells.** Inside diameter = outside circumference / π −
    2t. A barrel or hourglass is uneven pressure across the width: adjust crown or shims.
    Re-roll after welding to take out flats and peaking. A governing code (ASME VIII, API 650)
    sets roundness and peaking; otherwise the drawing must. Support large thin shells overhead.
12. **Guard the nip, and stand to the side.** OSHA lists forming rolls for point-of-operation
    guarding (fact `roll-osha-forming-rolls`); in-running nips are their most common amputation
    hazard (fact `roll-osha-3170-nip`). Use infeed guards, a trip bar or cable, reachable stops,
    jog feeding, one live control station, lockout to clear, and no gloves at the nip. AR plate
    stores energy: nobody in front of, behind or under it.

### Minimum inside radius by grade

R/t across / along rolling (across: bend line perpendicular to rolling). Mill pages only; Hardox
values are punch radii, and the bend can end tighter. Blank: not published or not made.

| Grade (fact) | 1/4 in (6.4 mm) | 1/2 in (12.7 mm) | 3/4 in (19 mm) | 1 in (25.4 mm) |
|---|---|---|---|---|
| A36 (`form-rp98-a36`) | 1.5 / 2.25 | 1.5 / 2.25 | 1.5 / 2.25 | 1.5 / 2.25 |
| A572-50 (`form-rp98-a36`) | 1.5 / 2.25 | 1.5 / 2.25 | 1.5 / 2.25 | 1.5 / 2.25 |
| A514 (`form-rp98-a514`) | 1.75 / 2.63 | 1.75 / 2.63 | 1.75 / 2.63 | 2.25 / 3.38 |
| SSAB AR235 (`form-ar235-radius`) | 3 / 4.5 | 4 / 6 | 8 / 10 | 8 / 10 |
| SSAB AR400F (`form-ar400f-radius`) | 4 / 5 | 4 / 5 | 4 / 5 | 5 / 6 |
| CMC AR400F (`roll-cmc-radius`) | 2.5 / 3 | 3 / 3.5 | | |
| AlgoTuf 400F (`roll-algoma-radius`) | 3 / 4 | 3 / 4 | 3 / 4 | 6 / |
| Hardox 400 (`form-hardox-radius`) | 2.5 / 3 | 3 / 4 | 3 / 4 | 4 / 5 |
| CMC AR450F (`roll-cmc-radius`) | 3 / 3.5 | 3.5 / 4 | | |
| AlgoTuf 450F (`roll-algoma-radius`) | 6 / | 6 / | 6 / | 8 / |
| Hardox 450 (`roll-hardox450-radius`) | 3 / 3.5 | 3.5 / 4.5 | 3.5 / 4.5 | 4.5 / 5 |
| CMC AR500F (`roll-cmc-radius`) | 3.5 / 4 | | | |
| AlgoTuf 500 (`roll-algoma-radius`) | 10 / | 10 / | 10 / | |
| Hardox 500 (`form-hardox-radius`) | 3.5 / 4.5 | 4 / 4.5 | 4.5 / 5 | 5.5 / 6 |

AR500 at 1/2 in runs from 4t to 10t by mill: take the radius from the mill on the certificate.

## Mistakes

- **Taking a chart's thickness as the plate's.** A chart rated at 36 ksi overloads on A36 that
  certifies at 50 ksi, and AR plate needs under half the chart's thickness.
- **Sizing the top roll to the finished diameter.** AR plate springs back far; the roll can't
  bend it tight enough, and the shell stays open.
- **Rolling AR tight and opening it back.** The reversed bend cracks plate that took the first.
- **Rolling with the grain the wrong way.** A rolling direction along the shell's axis puts every
  bend on the along column.
- **Rolling thermal-cut AR rims as cut.** The hard, notched edge starts a crack along the rim.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Capacity | Thickness over the chart after yield derating, or prebend over the prebend column | `BLOCKER` | Bigger roll, prebend on a brake, or thinner plate |
| Chart basis | Capacity read without the chart's yield and diameter basis | `GAP` | Read the footnote; derate from the certificate's yield |
| Diameter | Loaded diameter under the machine's minimum for the grade | `BLOCKER` | Larger diameter, smaller top roll, or another process |
| Loaded radius | Loaded R/t under the mill's minimum | `BLOCKER` | Larger diameter or a more formable grade |
| Grain | No rolling-direction note on a rolled AR part | `GAP` | Note the rolling direction round the shell |
| Rims | No grinding note on AR or A514 rims | `GAP` | Grind and round the rims full length |
| Over-rolling | AR rolled tight and opened back | `GAP` | Close from the open side in passes |
| Flats | No trim stock or prebend for the flat ends | `DRIFT` | Prebend, or add stock and trim |
| Guarding | Unguarded infeed nip or no trip device | `BLOCKER` | Guard, trip bar, jog feeding |

## Why

### Derate from the real yield

- **The advice:** derate the chart by √(Y_chart / Y_plate) from the certificate's yield.
- **The reason:** force scales with yield, so a plate stronger than the chart's basis loads the
  roll past its rating, and the prebend fails first.
- **What others do, and why:** some shops use the grade's minimum yield because it's on the
  drawing; makers publish their own factors.
- **What it costs:** a look at each certificate, and a lower usable thickness.
- **When to choose differently:** where the maker publishes a chart for the grade, use it.

### Close AR from the open side

- **The advice:** close in passes in one direction; never past and back.
- **The reason:** every reversal adds strain, and mills warn previous forming cuts bendability.
- **What others do, and why:** mild-steel shops roll slightly tight, as the shell opens later.
- **What it costs:** more passes and more measuring.
- **When to choose differently:** mild steel, where a reversal costs little.

### Loaded radius, grain and rims

- **The advice:** check the loaded radius against the mill, roll with the grain round the shell,
  and grind the rims.
- **The reason:** the loaded radius is the tightest strain; the rims are the bend's free edges.
- **What others do, and why:** some check only the finished radius, which flatters AR plate.
- **What it costs:** a nesting rule on grain and grinding time per rim.
- **When to choose differently:** large diameters, where the loaded R/t is far above the table.

## Facts

Values from makers, mills and OSHA, named above by ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `roll-davi-yield-scaling` | Davi charts assume about 355 N/mm² (51.5 ksi); force scales with yield and t² | [Davi](https://www.davi.com/en/resources/glossary/yield-strength) | "scales proportionally with material yield strength and thickness squared" | 2026-12-09 | 2027-12-09 |
| `roll-mg-chart-basis` | MG rates at 3 times the top roll and 260 N/mm² (37.7 ksi) yield | [MG](https://mgsrl.com/wp-content/uploads/2022/05/2022-WHO-WE-ARE-ENG.pdf) | "3 times the diameter of their top roll" | 2026-12-09 | 2027-12-09 |
| `roll-davi-prebend-limit` | Prebending needs more force than rolling and caps the thickness rating | [Davi](https://www.davi.com/en/resources/glossary/pre-bending) | "pre-bending limits a machine's maximum nominal thickness rating" | 2026-12-09 | 2027-12-09 |
| `roll-davi-4roll-min-dia` | A 4-roll prebends to 1.1 times the top roll diameter | [Davi](https://www.davi.com/en/resources/glossary/pre-bending) | "reaching 1.1 times the top roll diameter" | 2026-12-09 | 2027-12-09 |
| `roll-carell-pinch-types` | Initial-pinch rolls suit lighter work; 3-roll double-pinch prebends both ends, then reverses | [Carell](https://carellcorp.com/PlateRolls.html) | "switching roll rotation direction to roll the cylinder body" | 2026-12-09 | 2027-12-09 |
| `roll-creusabro-rolling` | Creusabro 4800 (370 HB): roll to inside diameter 30t or more, plate above 10 °C (50 °F), about twice S355's force | [Industeel](https://www.creusabro.com/sites/default/files/2025-07/DS-WRS-Creusabro-4800-11-2022.pdf) | "about double that of a S355 type" | 2026-12-09 | 2027-12-09 |
| `roll-bisalloy-rolling-radii` | Bisalloy radii cover rolling; plate 20 to 100 °C (68 to 212 °F); 50 % larger for single-pass pressing | [Bisalloy](https://www.bisalloy.com/app/uploads/sites/6/2023/10/200723-C1L2P1-Technical-Guide-Bending-Rolling-Shearing-Punching-WEB-SINGLES.pdf) | "minimum former radii for cold rolling or bending" | 2026-12-09 | 2027-12-09 |
| `roll-ssab-no-rebend` | Rebending reduces bendability | [SSAB](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf) | "Avoid rebending to correct the profile angle" | 2026-12-09 | 2027-12-09 |
| `roll-jfe-direction` | The bending roll's axis goes perpendicular to the plate's rolling direction | [JFE](https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-014.pdf) | "axe of bending roll should be placed in the direction perpendicular to the" | 2026-12-09 | 2027-12-09 |
| `roll-jfe-width` | Wider plate cracks sooner at one radius, from about 7 to 10t wide | [JFE](https://www.jfe-steel.co.jp/en/products/plate/catalog/c1e-014.pdf) | "cracks may occur easily in wider plates" | 2026-12-09 | 2027-12-09 |
| `roll-aisi-edges` | Edges transverse to the bend need care; flame-cut hardenable edges machined or softened | [AISI RP98-1](https://www.buildusingsteel.org/wp-content/uploads/2022/05/AISI-RP98-1-Fabrication-Guidelines-for-Cold-Bending-republished-May-2022.pdf) | "Flame-cut edges of hardenable steels should be machined or softened" | 2026-12-09 | 2027-12-09 |
| `roll-cmc-radius` | CMC AR400F, AR450F, AR500F radii; its "transverse" is along rolling; made to 0.500 in (12.7 mm) | [CMC](https://www.cmc.com/steel-products/impact-metals/truwear/ar450-plate) | "Transverse radius is the bend line parallel to rolling direction." | 2026-12-09 | 2027-12-09 |
| `roll-cmc-yield` | CMC typical yields: AR400F 175, AR450F 181, AR500F 220 ksi; not tested unless ordered | [CMC](https://www.cmc.com/steel-products/impact-metals/truwear/ar500-plate) | "listed for information only" | 2026-12-09 | 2027-12-09 |
| `roll-algoma-radius` | AlgoTuf 400F 3t across, 4t along to 0.787 in (20 mm), 6t over; 450F 6t, 8t over; 500 at least 10t to 0.787 in | [Algoma](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) | "forming of AlgoTuf 500 is not recommended" | 2026-12-09 | 2027-12-09 |
| `roll-hardox450-radius` | Hardox 450 punch R/t across / along: 3.0 / 3.5 under 8 mm, 3.5 / 4.5 to 20 mm, 4.5 / 5.0 over | [SSAB](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf) | "R/t stands for punch radius (R) divided by sheet thickness (t)." | 2026-12-09 | 2027-12-09 |
| `roll-osha-forming-rolls` | 29 CFR 1910.212 lists forming rolls for point-of-operation guarding | [OSHA](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212/) | "Forming rolls and calenders" | 2026-12-09 | 2027-12-09 |
| `roll-osha-3170-nip` | In-running nips are the most common amputation hazard on roll-bending machines | [OSHA 3170](https://www.osha.gov/sites/default/files/publications/OSHA3170.pdf) | "point of operation hazards created by in-running nip points" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Davi, MG and Carell pages, each linked under Facts | Machine types, chart basis, prebending | Copyright of each maker; own words, short quotes |
| SSAB, CMC, Algoma, Industeel, Bisalloy, JFE pages, each linked under Facts | Radii, yields, rolling limits, temperature, direction | Copyright of each mill; own words, short quotes |
| AISI RP98-1 | Structural radii, edges | Copyright AISI; own words, short quotes |
| OSHA 29 CFR 1910.212 and OSHA 3170 | Guarding | US federal works, public domain |
