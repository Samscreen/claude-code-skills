# Plate and sheet forming

Read this for press brake bending and plate rolling of sheet, structural plate and AR plate: die
opening, minimum inside radius, bend direction, force against brake and tooling, springback, edge
grinding, K-factor from test strips, gauge against decimal thickness, galvanized bends and safety.

It covers sheet from about 22 to 10 gauge, bare and galvanized; A36 and A572-50 plate from about
3/16 to 3/4 in (4.8 to 19 mm); A514; and AR plate from AR235 to AR500, branded families such as
Hardox included. The `structural-and-wear-plate` module takes grade selection, hardness and heat
limits; `plate-cutting-and-machining` takes cutting the blank; `welding-procedures` takes welding.

## Rules

1. **Specify sheet by decimal thickness, never by gauge.** A gauge is a weight class, and
   galvanized gauge is its own series, set by weight whatever the coating (fact
   `form-gsg-weight`) and thicker than bare by the allowance in fact `form-gsg-allowance`. 16 ga
   bare is fact `form-msg-16ga`; 16 ga galvanized is 0.0635 in (1.61 mm). Order the decimal,
   nominal or minimum, coated or base steel, and model the part at the certified thickness.
2. **Air bend by default.** The radius floats on the die opening, about 5/32 of it in mild steel
   (fact `form-ci-radius`). Bottoming and coining fix angle and radius but multiply the force
   (fact `form-ci-bottoming`). Bottom or coin only thin mild sheet, force checked; never AR or
   other high-strength plate, where SSAB warns bottoming can crack the steel.
3. **Pick the die opening from the thickness and the mill.** Mild steel: about 8t up to 1/2 in
   (12.7 mm), up to 10t thicker (fact `form-ci-vee`), never under 6t (fact `form-mate-6t`). AR
   plate: the mill's minimum W/t, 10t to 22t (facts `form-hardox-radius`, `form-ar400f-radius`,
   `form-ar235-radius`).
4. **Take the minimum inside radius from the mill's table for grade, thickness and direction.**
   Structural plate: facts `form-rp98-a36` and `form-rp98-a514`. AR plate: the brand's own table.
   The radius rises with hardness and thickness, and brands of one nominal hardness differ, so
   where several brands are accepted, use the largest. Above 500 HBW most mills give no radius:
   ask. Put radius and bend direction on the drawing, and keep that direction on the nest.
5. **Bend across the rolling direction where you can.** A bend line parallel to rolling needs
   1.5 times the radius on structural plate (fact `form-rp98-a36`) and the mill's along-rolling
   column on AR plate.
6. **On AR plate the punch sets the radius,** and the bend can end a little tighter than the
   punch. Use a punch at or above the minimum, and die edges at least as hard as the plate with an
   edge radius of at least half the thickness (fact `form-hardox-die-edge`), ideally rollers.
7. **Check force against the brake and every tool, per foot.** Mild steel: the brake maker's
   chart, scaled by tensile strength. AR plate: the mill's formula, such as SSAB's
   P = b·t²·Rm / ((W − Rd − Rp)·9,800), in metric tons, mm and MPa. Compare the total with the
   brake's rating, derated off center, and the force per foot with each punch's and die's rated
   load per foot. At the minimum tooling, 1/2 in Hardox 400 takes about 52 US tons per foot.
8. **Overbend for springback, far more on AR plate.** For Hardox under 10 mm (0.394 in) SSAB
   puts it near the tensile strength in MPa divided by 100, in degrees (fact
   `form-hardox-springback`), several times mild steel's. A 90° die can't make 90° in
   high-strength steel: use an acute die. Never rebend to correct an angle.
9. **Grind thermal-cut and sheared edges on AR plate before bending.** Deburr and round every cut
   edge and hole edge in the bend zone, grinding across the bend line. No mill gives a depth for
   plasma edges: set one in-house and put it on the drawing. Don't bend over the mill's stamp.
   Bend at 68 °F (20 °C) or warmer (fact `form-ar235-radius`).
10. **Find K with test strips on the production tooling.** Bend strips of measured flat length
    L0 to 90° on the job's punch and die; measure both outside legs L1 and L2 to the virtual
    sharp, the inside radius R and the thickness T. Then OSSB = R + T, BD = L1 + L2 − L0,
    BA = L0 − L1 − L2 + 2·OSSB and K = (2·BA/π − R)/T, using CAD's BA = π(R + KT)A/180 (fact
    `form-sw-kfactor`). Repeat per material, thickness, coating and die; store K in the CAD table.
11. **Bend galvanized sheet within its coating's limit.** ASTM A653 (fact `a653-current`)
    requires a bend test on the coated sheet, at a diameter set by coating and thickness: read it
    from the current edition, as only unofficial copies are public. Zinc (GI) takes tight bends
    (fact `form-galv-adherence`); galvanneal can powder or flake. Parts bent before batch
    galvanizing take fact `form-aga-3t`.
12. **Roll plate within the roll's minimum diameter, and plan the flat ends.** The smallest
    diameter is a multiple of the top roll's, larger for AR plate and A514 (fact
    `form-roll-min-dia`). Shells keep unbent flat ends (fact `form-roll-flats`): prebend, press
    them out, or add stock and trim. The mill's minimum R/t still applies.
13. **Form A514 and quenched-and-tempered AR plate cold.** A514 needs larger radii than A36 above
    3/4 in (fact `form-rp98-a514`). Heat limits are the `structural-and-wear-plate` module's.
14. **Treat every AR bend as able to crack and release suddenly.** SSAB: nobody stands in front of
    the press brake while high-strength steel is bent. Clear the flanges' path, guard the sides,
    and run trial bends on offcuts of the same heat.

## Mistakes

- **Reading a gauge as a thickness.** 16 ga galvanized modeled at the bare decimal is 0.0037 in
  (0.094 mm) thin, and every flat comes out long.
- **The mild-steel 8t die and tonnage chart on AR plate.** The radius is too tight and the force
  several times the chart's: the bend cracks or the tooling fails.
- **One radius for "AR400".** Brands of the same nominal hardness ask for different radii.
- **Ignoring rolling direction on the nest.** A bend along rolling cracks at a radius that holds
  across it.
- **Bending AR plate with plasma-cut edges as cut.** The hard, notched edge starts the crack.
- **Bottoming AR plate to beat springback.** Overbend in an acute die instead.
- **K from a chart, a CAD default or an AI answer.** K depends on brake, die and material; a
  generic value puts every flat off.
- **Taking the plate's radius as the rolling limit.** The roll usually limits first.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Sheet thickness | A gauge with no decimal, or galvanized modeled at bare decimals | `GAP` | State the coated decimal, nominal or minimum |
| Bend radius | Inside radius below the mill's table for grade, thickness and direction | `BLOCKER` | Raise the radius, or change grade or direction |
| Bend direction | No bend-direction note on a plate drawing, or a nest that ignores it | `GAP` | Add the note; lock the nest's grain |
| Die and force | Die under the mill's W/t or 6t, or force per foot over the brake's or a tool's rating | `BLOCKER` | Wider die, shorter bend or bigger brake |
| AR edges | No grinding note for cut edges in the bend zone | `GAP` | Add the note with an in-house depth |
| Bend method | Bottoming or coining on AR or high-strength plate | `BLOCKER` | Air bend in an acute die |
| K-factor | A CAD gauge table with a default K and no strip record | `DRIFT` | Bend strips; record K per material and die |
| Rolled parts | Diameter under the roll's minimum, or flat ends not allowed for | `GAP` | Bigger diameter, prebend, or trim stock |

## Why

### Decimal thickness, not gauge

- **The advice:** order and model sheet by the certified decimal, coated or base stated.
- **The reason:** gauges aren't regulated, galvanized gauge is a heavier series, and mills sell
  decimals; a part at the wrong decimal gets the wrong flat.
- **What others do, and why:** shops keep gauge names because the floor uses them.
- **What it costs:** a gauge-to-decimal table per material and coating.
- **When to choose differently:** never on a purchase order; on the floor, beside the decimal.

### The mill's table, by direction

- **The advice:** take radius and die opening from the brand's own table.
- **The reason:** mills test their own steel, values differ between brands, and bends along
  rolling crack sooner.
- **What others do, and why:** some keep one conservative radius per hardness class, giving up
  tighter tooling.
- **What it costs:** a radius per brand, and a grain note nesting must honor.
- **When to choose differently:** tighter only with the mill's written approval and a passed
  trial.

### Air bending, force checked

- **The advice:** air bend, and check the brake and every tool.
- **The reason:** air bending needs the least force; bottoming and coining multiply it and start
  cracks in AR plate. A tool overloaded per foot breaks even when the brake is within rating.
- **What others do, and why:** sheet shops bottom thin mild sheet for consistent angles.
- **What it costs:** springback must be measured and overbent.
- **When to choose differently:** thin mild sheet with tight angles and force checked.

### Grinding AR edges

- **The advice:** grind and round cut edges in the bend zone.
- **The reason:** cut edges are hard and notched, and the outer fiber's strain opens the notch;
  every AR mill read asks for edge preparation.
- **What others do, and why:** some cut AR blanks by waterjet to avoid the hard edge.
- **What it costs:** grinding time per part.
- **When to choose differently:** edges well clear of the bend, or burr-free waterjet edges.

### Test strips for K

- **The advice:** measure K on the production tooling and keep it in CAD.
- **The reason:** K moves with radius, die, material and method; a strip settles one setup.
- **What others do, and why:** some use a chart value and fix flats after first articles.
- **What it costs:** an hour of strips per material, thickness and die.
- **When to choose differently:** one-off parts with loose tolerances.

## Facts

Values from mills, standards bodies and equipment makers, each named above by its ID. Checked
2026-12-07.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `form-gsg-weight` | Galvanized gauge is the US standard gauge's weight plus 2.5 oz/ft²; 16 ga is 2.656 lb/ft² (12.97 kg/m²) | [NBS Circular 391](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular391.pdf) | "regardless of the weight of coating" | 2026-12-07 | 2027-12-07 |
| `form-gsg-allowance` | Galvanized gauge decimals are bare plus 0.0037 in (0.094 mm) | [GalvInfo](https://www.galvinfo.com/wp-content/uploads/sites/8/2021/01/GalvInfoNote-1-1-Rev-4-0.pdf) | "with a 0.0037” allowance" | 2026-12-07 | 2027-12-07 |
| `form-msg-16ga` | 16 ga bare is 0.0598 in (1.519 mm); order by decimal | [CSSBI](https://cssbi.ca/assets/resources/Fact_Sheets/CSSBI-Facts10-12.pdf) | "Decimal thickness is required for structural design and material ordering." | 2026-12-07 | 2027-12-07 |
| `form-ci-vee` | Mild steel vee die 8t up to 1/2 in (12.7 mm), up to 10t thicker | [Cincinnati](https://wwwassets.e-ci.com/PDF/Products/press-brake-capacities-brochure.pdf) | "eight times the metal thickness" | 2026-12-07 | 2027-12-07 |
| `form-ci-radius` | Air-bent radius in mild steel is about 0.156 times the vee opening | [Cincinnati](https://wwwassets.e-ci.com/PDF/Products/press-brake-capacities-brochure.pdf) | "about 5/32” (.156”) x the vee die opening" | 2026-12-07 | 2027-12-07 |
| `form-ci-bottoming` | Bottoming takes 3 to 5 times air-bend force; coining at least 5, near 10 at a radius of t/2 or less | [Cincinnati](https://wwwassets.e-ci.com/PDF/Products/press-brake-capacities-brochure.pdf) | "three to five times the normal air bend tonnage" | 2026-12-07 | 2027-12-07 |
| `form-mate-6t` | No die opening under 6t | [Mate](https://www.mate.com/product/press-brake-tooling/press-brake-faq/) | "Never go below 6xMT" | 2026-12-07 | 2027-12-07 |
| `form-rp98-a36` | Bend across rolling: A36 1.5t to 2 in (51 mm), 2.0t to 3 in (76 mm); A572-50 1.5t to 1 in, 2.0t to 2 in, 2.5t to 3 in; along rolling, times 1.5 | [AISI RP98-1](https://www.buildusingsteel.org/wp-content/uploads/2022/05/AISI-RP98-1-Fabrication-Guidelines-for-Cold-Bending-republished-May-2022.pdf) | "multiply values by 1.5" | 2026-12-07 | 2027-12-07 |
| `form-rp98-a514` | A514 across rolling: 1.75t to 3/4 in (19 mm), 2.25t to 1 in, 4.5t to 2 in, 5.5t to 3 in | [AISI RP98-1](https://www.buildusingsteel.org/wp-content/uploads/2022/05/AISI-RP98-1-Fabrication-Guidelines-for-Cold-Bending-republished-May-2022.pdf) | "A514 1.75t 2.25t 4.5t 5.5t" | 2026-12-07 | 2027-12-07 |
| `form-hardox-radius` | Hardox 400 punch radius across / along rolling, and die: 2.5t / 3.0t, 12t under 8 mm (0.315 in); 3.0t / 4.0t, 14t to 20 mm (0.787 in); 4.0t / 5.0t, 16t to 50 mm (1.969 in). Hardox 500: 3.5t / 4.5t under 8 mm, to 5.5t / 6.0t from 20 mm. 550 and 600: ask SSAB | [SSAB, Bending Hardox](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf) | "Please contact SSAB Tech Support" | 2026-12-07 | 2027-12-07 |
| `form-hardox-die-edge` | Die edge radius at least half the thickness | [SSAB, Bending Hardox](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf) | "at least half the plate thickness" | 2026-12-07 | 2027-12-07 |
| `form-hardox-springback` | Hardox under 10 mm (0.394 in), die 10 to 12t: springback in degrees about tensile MPa / 100; Hardox 400 (1250 MPa) about 12.5° | [SSAB, Bending Hardox](https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf) | "by dividing the tensile strength (MPa) by 100" | 2026-12-07 | 2027-12-07 |
| `form-ar400f-radius` | SSAB AR400F, 0.1875 to 0.75 in (4.8 to 19 mm): 4.0t across, 5.0t along, die 14t; to 2.00 in: 5.0t, 6.0t, 16t | [SSAB AR400F](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f) | "should be removed by grinding prior cold forming" | 2026-12-07 | 2027-12-07 |
| `form-ar235-radius` | SSAB AR235 across / along, and die: 3t / 4.5t, 10t / 12t to 0.250 in (6.4 mm); 4t / 6t, 11t / 15t to 0.500 in; 8t / 10t, 20t / 22t to 1.00 in; formed at 68 °F (20 °C) or warmer | [SSAB AR235](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235) | "Cold forming should be performed at a minimum temperature of 68°F (20°C)." | 2026-12-07 | 2027-12-07 |
| `form-sw-kfactor` | BA = π(R + KT)A/180, K the neutral sheet's depth over thickness | [SOLIDWORKS](https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_K_Factor.htm) | "BA=pi(R + KT) A/180" | 2026-12-07 | 2027-12-07 |
| `form-galv-adherence` | Lead-free zinc (GI) survives a zero-T bend; galvanneal can powder or flake | [GalvInfo](https://www.galvinfo.com/wp-content/uploads/sites/8/2022/01/Galvanizing-2022.pdf) | "will not even crack on the outside of a “zero T” bend" | 2026-12-07 | 2027-12-07 |
| `form-aga-3t` | Before batch galvanizing, bend radius at least 3t, or stress relieve at 1100 °F (593 °C), one hour per inch | [AGA](https://galvanizeit.org/design-and-fabrication/design-considerations/bend-diameters) | "three times the section thickness" | 2026-12-07 | 2027-12-07 |
| `form-roll-min-dia` | Minimum rolled diameter: mild steel 1.2 times the top roll; thin galvanized 1.5; AR and A514 2 or more | [WDM](https://wdmrolls.com/wp-content/uploads/2025/11/2024-12-12-Revision-Roll-Bending-Tips.pdf) | "2 or more x Top Roll Diameter" | 2026-12-07 | 2027-12-07 |
| `form-roll-flats` | Initial-pinch and 4-roll machines leave flats of about 1.5 to 2t; pyramid rolls longer | [WDM](https://wdmrolls.com/wp-content/uploads/2025/11/2024-12-12-Revision-Roll-Bending-Tips.pdf) | "approximately 1.5 to 2 x metal thickness" | 2026-12-07 | 2027-12-07 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [SSAB](https://www.ssab.com/en/support/how-to-process/how-to-bend) brochure, product and support pages | AR radii, dies, force, springback, edges, safety | Copyright SSAB; own words, short quotes |
| AISI RP98-1, linked above | Structural plate radii | Copyright AISI; own words, short quotes |
| Cincinnati, Mate and WDM, linked above | Dies, radius, force, rolling | Copyright of each maker; own words, short quotes |
| SOLIDWORKS help, linked above | K-factor | Copyright Dassault Systèmes; own words, short quote |
| NBS Circular 391, linked above | Galvanized gauge | US federal work, public domain |
| GalvInfo, CSSBI and AGA, linked above | Gauges, coatings, galvanizing after bending | Copyright of each body; own words, short quotes |
| [ASTM A653](https://store.astm.org/a0653_a0653m-25a.html) | The coating bend test | Copyright ASTM; named, not quoted |
