# Engineering drawings

Read this for making or reviewing a fabrication drawing a shop can build from without a call: which
standard to name, title block and revisions, default tolerances for plate work, GD&T and datums,
stack-ups, hole patterns, bend and weld notes, foreign prints, inch and metric, and which file
governs when the print and the model differ.

The `manufacturing-terms` module defines the words. `plate-cutting-and-machining` holds ISO 9013,
`plate-and-sheet-forming` bend allowance and radii, `welding-procedures` weld sizes and codes,
`solidworks-automation` drawing macros, `cad-to-cut` DXF and nesting, `shop-quality` inspection, and
`fasteners-and-finishes` bolts, hole sizes and coatings.

## Rules

1. **Name the tolerancing standard and edition on the sheet:** "ASME Y14.5-2018" or "Tolerancing ISO
   8015". ASME's Rule #1 makes a size tolerance limit form too; ISO takes each requirement alone
   (fact `drw-rule1`). With none named, nothing settles which applies: ask before cutting, and write
   down the answer. Fact `drw-y14` lists the current ASME editions.
2. **Fill the title block:** part number, title, material with its specification and grade,
   thickness, finish, units, projection symbol, scale, sheet *n* of *n*, revision, approval and
   date. Say whether sizes apply before or after coating.
3. **Give the first release a revision, and never reuse one.** Y14.35-2025 took away the option of a
   blank (fact `drw-rev`). Each revision says what changed, where, and who approved it. A change
   that breaks interchangeability gets a new part number. Pull old prints.
4. **Set default tolerances by process, not by decimal places.** A machine shop's ±0.005 in (0.13
   mm) on a plasma part is ignored or paid for. One plate processor publishes ±0.040 in (1.0 mm) for
   plasma, ±1/16 in (1.6 mm) and ±1° per bend (fact `drw-shop-us`). Give cut, formed, welded and
   machined a line each, from your own measured parts. A missing tolerance isn't zero:
   it's a question.
5. **Cite ISO general tolerances by edition and class.**
   - **ISO 2768:2026** covers linear and angular *sizes* only, not hole-to-edge distances or broken
     edges (fact `drw-2768`), so tolerance those yourself.
   - **ISO 22081:2021** replaced part 2's H, K and L classes (fact `drw-2768-2`). It gives rules and
     no values (fact `drw-22081`), so write the profile tolerance and datums. "ISO 2768-mK" calls up
     a withdrawn part.
   - **ISO 13920:2023** covers weldments (fact `drw-13920`) and **ISO 9013** thermal cuts (fact
     `cut-iso9013-current`). Name the class. For scale, see fact `drw-shop-eu`.
6. **Use GD&T where it buys something.** A fab shop needs few controls: position for bolt holes,
   profile of a surface for cut outlines and formed faces, flatness for mounting pads, and
   perpendicularity or parallelism where a face must seat. Don't use concentricity or symmetry on an
   ASME drawing: the 2018 edition removed them (fact `drw-rule1`).
7. **Choose datums the shop and the inspector can touch:** a machined pad, a long straight edge, two
   holes. Not a centerline in space, an edge that gets trimmed, or a face the weld will pull.
   Machine after welding whatever has to be true.
8. **Dimension a hole pattern as one group,** from one datum, never as a chain: five spaces at
   ±0.040 in (1.0 mm) can drift 0.200 in (5.1 mm). Where a bolt passes through both parts, each
   hole's position zone is the smallest hole less the bolt; where one part is tapped, the two zones
   share that clearance. Check that the process holds it: ±0.040 in each way is a 0.113 in (2.9 mm)
   zone, so a 3/4 in bolt needs a hole never under 0.863 in: 15/16 in where size also varies
   ±0.040 in, not 13/16 in. In a structural joint that hole is oversize, so ask the engineer first.
9. **Stack tolerances worst case for one-offs and small lots.** Root-sum-square (RSS) assumes each
   dimension is centered, with ±3σ filling its tolerance (fact `drw-rss`). Use it only with
   measurements that show that.
10. **On bent parts, dimension the formed part, inside or outside, and say which.** The flat pattern
    is for reference (fact `drw-flat`), because the bend deduction belongs to the brake that makes
    it. Give inside radius, angle, direction (up or down from the face shown), burr or good side,
    and grain where it matters. Put a tight dimension across one bend, not four.
11. **Use one weld symbol standard, named.** In AWS A2.4:2020 (fact `drw-a24`), below the line is
    the arrow side and above it the other (fact `drw-2553`). Size goes left of the symbol, length
    and pitch right, the procedure in the tail. "Weld as required" isn't a size.
12. **On a foreign print, settle five things first:** projection, units, and the tolerance, weld and
    material standards. In first angle the right view sits left of the front view (fact
    `drw-projection`), so a misread part can come out mirrored. ISO 2553 fillets carry *a* (throat)
    or *z* (leg), and a symbol on the dashed line is the other side (fact `drw-2553`). ISO's
    bracketed number is the gap between welds, where AWS gives the pitch between centers (facts
    `drw-iso-gap`, `drw-aws-pitch`): ISO 50 (100) is AWS 50-150.
13. **State one governing unit.** Convert the *limits*, not the nominal, and round inward: 12.000
    ±0.040 in is 303.784 to 305.816 mm, so 303.8 to 305.8. Don't add digits the original didn't earn
    (fact `drw-convert`).
14. **Say which file governs.** No default holds everywhere: one NASA center makes the CAD model the
    authority (fact `drw-model`), and many shops go by the print. Write
    "Drawing governs; DXF for reference", or "Model *file*, revision *n*, governs geometry; drawing
    governs tolerances and notes". Never type over a dimension: change the model. A shop that finds
    a difference stops and asks. Put tolerances in the model alone (Y14.41, Y14.47) only when every
    shop in the chain can read it.

### Worked example: does the insert fit?

Two plasma-cut plates, each 12.000 in wide, are butt-welded to make 24.000 in and dropped into a
channel 24.250 in inside. The nominal gap is 0.250 in.

| Contributor | ± in | ± mm |
|---|---|---|
| Channel inside width, two bends | 0.0625 | 1.59 |
| Plates A and B, plasma, each | 0.040 | 1.02 |
| Weld fit-up and shrinkage | 0.0625 | 1.59 |
| **Worst case** (sum) | **0.205** | **5.21** |
| **RSS** (root of the sum of squares) | **0.105** | **2.66** |

Worst case, the gap runs 0.045 to 0.455 in, so every set fits. RSS suggests 0.105 in nominal would
do. In 400,000 simulated sets, that gap jams 0.14 % with processes centered, and 47 % with each
running half its tolerance to the tight side. Keep 0.250.

### Review before release

Someone other than the drafter works this list:

- [ ] Standards, units, projection, material, thickness, finish and revision are filled in
- [ ] Every feature can be made and measured from the sheet, and nothing is dimensioned twice
- [ ] Defaults match each process; each tight tolerance has a reason and a way to measure it
- [ ] Hole patterns run from one datum, and mating parts were checked together
- [ ] Bends show radius, angle, direction and side; the formed part clears the brake
- [ ] Every weld has a size, length and side, and a torch can reach it
- [ ] The governing file is named; drawing, model, DXF and parts list carry one revision
- [ ] Someone on the floor has read it and has no questions

## Mistakes

- **Tightening every tolerance.** The shop can't tell which matter, so none do.
- **Dimensioning a feature in two views.** One gets changed and the other doesn't.
- **Fixing the DXF and not the drawing.** The next order repeats the old error.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Governing file | Drawing and model or DXF disagree, or nothing says which governs | `BLOCKER` | Stop; name one, correct the other |
| Projection | A foreign print with no projection symbol | `BLOCKER` | Confirm in writing before cutting |
| Standards | No tolerancing or weld symbol standard, or no edition | `GAP` | Add the note |
| Defaults | One decimal-place block over cut, formed and welded work | `GAP` | A line per process |
| Old callout | ISO 2768-mK on a new drawing | `DRIFT` | Rule 5 |
| Hole patterns | Chained, or a zone the process can't hold | `GAP` | Rule 8 |
| Revision | Blank, or a file that carries another | `GAP` | Assign it and reissue the set |
| Excess control | Frames with no function, or datums nobody can touch | `OVER` | Remove them |

## Why

### Defaults by process

- **The advice:** a line each for cut, formed, welded and machined.
- **The reason:** ±0.005 in and ±1/16 in differ twelvefold, so one number can't suit both.
- **What others do, and why:** many keep a decimal-place block, the CAD template's default.
- **What it costs:** measuring your own parts.
- **When to choose differently:** fully machined parts, or a customer's own title block.

### Worst case before statistics

- **The advice:** add the tolerances, and use RSS only with data.
- **The reason:** a small lot can come from one off-center setup, which RSS assumes away.
- **What others do, and why:** volume makers use RSS because looser parts cost less.
- **What it costs:** a bigger gap, a shim or a slot.
- **When to choose differently:** long runs of measured, centered processes.

### One governing file

- **The advice:** name it on the drawing.
- **The reason:** the table cuts the DXF and the inspector reads the print, so a difference shows up
  after the steel is cut.
- **What others do, and why:** model-based shops drop the print; machines read the model.
- **What it costs:** one note, and files held to one revision.
- **When to choose differently:** a contract that sets the order.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `drw-y14` | Current ASME editions: Y14.1-2020 sheets, Y14.3-2012 views, Y14.5-2018 tolerancing, Y14.24-2020 drawing types, Y14.35-2025 revisions, Y14.41-2026 digital data, Y14.47-2023 models, Y14.100-2017 practices; B46.1-2019 surface texture | [Y14](https://www.asme.org/codes-standards/y14-standards), [B46.1](https://www.asme.org/codes-standards/find-codes-standards/b46-1-surface-texture) | "Editions: 2018, 2009, 1994" and "Editions: 2026, 2019, 2012" and "B46.1 - 2019 (R2026)" | 2026-12-26 | 2027-12-26 |
| `drw-rev` | Y14.35-2025, issued 2026-04-27: no blank revision at first release | [Reseller's preview](https://asmesections.com/goods-img/asme/3095517/preview.pdf) | Checked by hand, 2026-12-26: “leaving the revision identifier blank for initial releases” | 2026-12-26 | 2027-12-26 |
| `drw-rule1` | Rule #1 ties form to size; ISO 8015 doesn't. Y14.5-2018 dropped concentricity and symmetry | [Applied Sciences](https://www.mdpi.com/2076-3417/11/17/8269) | Checked by hand, 2026-12-26: “control the form of the feature as well as the size”; “in previous editions of this standard have been removed” | 2026-12-26 | 2027-12-26 |
| `drw-shop-us` | One plate processor, 2022: plasma ±0.040 in to 1-3/8 in (35 mm) thick; forming ±1/16 in and ±1° per bend | [Brannon Steel](https://www.brannonsteel.com/resources/Process-Capability-Chart.pdf) | Checked by hand, 2026-12-26: “+/- 1/16” per bend” | 2026-12-26 | 2027-12-26 |
| `drw-shop-eu` | One fabricator: plasma in 6.3 to 10 mm plate ±1.5 mm over 315 to 1,000 mm, as ISO 9013 class 2; weldments ±3 mm over 400 to 1,000 mm, as ISO 13920 class B | [TMA](https://www.groupe-tma.com/wp-content/uploads/2026/05/INS-033.005-STANDARD-DE-TOLERANCE-EN.pdf) | Checked by hand, 2026-12-26: “OXYCUTTING AND PLASMA CUTTING” | 2026-12-26 | 2027-12-26 |
| `drw-2768` | ISO 2768:2026 replaced part 1 of 1989 and keeps its values | [BSI](https://knowledge.bsigroup.com/products/geometrical-product-specifications-gps-dimensional-tolerancing-tolerance-limits-for-general-specification-of-linear-and-angular-sizes) | "now limited to linear and angular sizes" and "Tolerance limits for broken edges have been removed" | 2026-12-26 | 2027-12-26 |
| `drw-2768-2` | ISO 22081:2021 replaced ISO 2768-2:1989 and its H, K and L classes | [Petr, CTU Prague](https://www.atlantis-press.com/article/126000178.pdf) | Checked by hand, 2026-12-26: “canceled and replaced by ISO 22081:2021” | 2026-12-26 | 2027-12-26 |
| `drw-22081` | ISO 22081 holds no values; Germany's DIN 2769 supplements it | [TU Dresden](https://tu-dresden.de/ing/maschinenwesen/imm/vpe/forschung/3d-i-allgemeintol) | "legt nur allgemeine Regeln aber keine konkreten Toleranzwerte fest" | 2026-12-26 | 2027-12-26 |
| `drw-13920` | ISO 13920:2023 is current; its values are behind a paywall | [AFNOR](https://www.boutique.afnor.org/en-gb/standard/iso-139202023/welding-general-tolerances-for-welded-constructions-dimensions-for-lengths-/xs143640/346067) | "June 2023 International standard Current" | 2026-12-26 | 2027-12-26 |
| `drw-rss` | RSS assumes centered parts, and practice falls short of it | [Scholz](https://faculty.washington.edu/fscholz/DATAFILES498B2008/TOLSTACK.pdf) | Checked by hand, 2026-12-26: “usually not quite as good as advertised” | 2026-12-26 | 2027-12-26 |
| `drw-flat` | NASA Kennedy: dimension as formed; flat pattern without dimensions | [KSC-GP-435](https://standards.nasa.gov/sites/default/files/standards/KSC/H/1/GP-435-Vol-I-Chg-H-1.pdf) | Checked by hand, 2026-12-26: “dimensioned in the formed condition” | 2026-12-26 | 2027-12-26 |
| `drw-a24` | AWS A2.4:2020, the eighth edition, is current | [AWS](https://pubs.aws.org/Download_PDFS/2__A2_4_2020_PV.pdf) | Checked by hand, 2026-12-26: “This eighth edition of AWS A2.4” | 2026-12-26 | 2027-12-26 |
| `drw-aws-pitch` | US symbols: pitch runs center to center | [Army TC 9-237](https://armypubs.army.mil/epubs/DR_pubs/DR_a/pdf/web/tc9_237.pdf) | Checked by hand, 2026-12-26: “the distance between centers of increments” | 2026-12-26 | 2027-12-26 |
| `drw-iso-gap` | ISO symbols: the spacing is the gap, by a CAD maker's manual | [PTC](https://support.ptc.com/help/creo/creo_pma/r2027/usascii/welding/About_Fillet_Weld_User_Interface.html) | "from the end of one weld segment to the beginning of the next" | 2026-12-26 | 2027-12-26 |
| `drw-2553` | ISO 2553: *a* throat, *z* leg, dashed line the other side; AWS puts it above the line | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/weld-symbols) | "is always placed on a dotted line" | 2026-12-26 | 2027-12-26 |
| `drw-projection` | The US, Canada, Japan and Australia use third angle; most others use first | [UW](https://uw.pressbooks.pub/enggraphics/chapter/multiview-drawing/) | Checked by hand, 2026-12-26: “the right view is placed to the left of the front view” | 2026-12-26 | 2027-12-26 |
| `drw-convert` | Round a converted value to the precision of the original | [NIST SP 811](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf) | Checked by hand, 2026-12-26: “consistent with the maximum possible rounding error” | 2026-12-26 | 2027-12-26 |
| `drw-model` | NASA Marshall: the model's geometry governs | [MSFC-STD-3528](https://standards.nasa.gov/sites/default/files/standards/MSFC/E/0/msfc-std-3528.pdf) | Checked by hand, 2026-12-26: “The solid geometry in the CAD model shall be the authority” | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| ASME, AFNOR, BSI, AWS | Editions, scope | Copyright; short quotes |
| NASA, US Army, NIST | Practice, symbols, conversion | US government works |
| *Applied Sciences* 11, 8269 | ASME against ISO | CC BY 4.0; quoted |
| TWI, PTC, TU Dresden, Petr, UW, Scholz | Symbols, ISO changes, projection, stacks | Copyright; short quotes |
| Brannon Steel, TMA | Shop tolerances | Copyright; short quotes |
