# Sheet metal forming

Read this for forming 10 to 22 gauge sheet on a press brake or folding machine: stainless and
aluminum gauges, die and radius by gauge, force per foot, K-factor starting values, springback,
hems, offsets, flanges, holes and reliefs, coating and finish damage, and oil canning.

It covers cold-rolled and hot-rolled steel, G60 and G90 galvanized, galvannealed and 304
stainless, about 0.135 in (3.4 mm) to 0.030 in (0.76 mm). The `plate-and-sheet-forming` module
holds the gauge-by-decimal rule (facts `form-gsg-weight`, `form-gsg-allowance`, `form-msg-16ga`),
air bending, the K-factor formula and test strips (fact `form-sw-kfactor`) and the 6t die floor
(fact `form-mate-6t`); this module builds on them. Plate and AR plate go to that module, rolling
to `plate-rolling`, and punching to `punching-and-perforating`.

## Rules

1. **Ask which gauge table a stainless or aluminum supplier uses.** Stainless has two: the US
   standard gauge in law (fact `sheet-usg-stainless`) and service centers' nominal decimals
   (fact `sheet-alro-stainless`), apart at 16 ga by the whole tolerance band. Aluminum's gauge is
   a thinner series (fact `sheet-mate-gauges`). Order by decimal; model the certificate's.
2. **Size the die by gauge, and know who allows smaller.** Start from Wilson's rule and chart
   (fact `sheet-wilson-chart`): 6t to 12 ga, 8t above. Mate stops at 6t; LVD allows 5t (fact
   `sheet-lvd-force`), and Wilson's metric chart lists a 4 mm (0.157 in) die for 20 ga. A smaller
   die raises force and tightens the radius and the minimum flange.
3. **Rate force on the higher chart.** For 16 ga in a die near 1/2 in (12.7 mm), Wilson's
   imperial chart gives 3.6 tons/ft, LVD's formula about 4.1 at 450 MPa, Wilson's metric chart
   5.0 (read and computed). Rate brake and tools on the highest, scaled by the certificate's
   tensile strength over the chart's basis, the square of the real decimal, and the material's
   factor (fact `sheet-wilson-chart`): stainless takes half again as much.
4. **Take the larger of the die's radius and the material's floor.** Air bending leaves about a
   sixth of V (facts `sheet-wilson-chart`, `sheet-conic-hole`). Cold-rolled commercial steel
   Type B bends flat on itself (fact `sheet-cc-cs`); annealed 304 has its own floor (fact
   `sheet-imoa-pressbrake`); HSLA and structural hot-rolled grades take the mill's or ASTM
   A1011's radius; galvanized its coating's (facts `a653-current`, `form-galv-adherence`).
5. **Start K from a table, then measure.** Published K near R = t runs 0.35 to 0.45 (fact
   `sheet-ptc-k`): on 16 ga in its 0.375 in (9.5 mm) die, 0.010 in (0.25 mm) of bend deduction
   per 90° bend (computed). Bend strips as `plate-and-sheet-forming` says, at every angle the part
   uses, since CAD interpolates between cells (fact `sheet-adsk-table`), with a table per
   material, coating and supplier.
6. **Overbend by material and check the first part.** Mild and stainless steel spring back
   about 2° to 4° at 90° (fact `sheet-wila-springback`); 304 springs back more as R/t grows (fact
   `sheet-imoa-springback`). Use a die angle under 90°. Galvanized follows its base steel.
7. **Choose the hem by the material's radius.** A brake hems in two hits, a 30° prebend then a
   flatten (fact `sheet-wila-hem`). A closed hem is a 180° bend at about 0t: commercial steel,
   and galvanized within its coating's limit. HSLA, 304 past its floor and heavy coatings take a
   teardrop or open hem; galvanneal an open hem, and it still powders. A crushed hem takes
   several times the air bend's force (fact `sheet-wilson-shapes`): check the tool's thickness.
8. **Make a 90° offset at least 4t high, or bend it open** (fact `sheet-wila-offset`). Both angles
   end obtuse, so Wilson warns the height comes out short: run a trial part.
9. **Keep flanges and holes clear of the bend, and relieve its ends.** Minimum flange: the
   largest of Wilson's (fact `sheet-wilson-chart`), LVD's (fact `sheet-lvd-force`) and Wila's
   (fact `sheet-wila-flange`). A hole stays round from 1.5t + R off the inside of the bend (fact
   `sheet-conic-hole`); slots along the bend need more. Closer, add a relief hole or slot on the
   bend line. A bend ending inside the blank takes a relief at least t wide past the bend region
   (fact `sheet-sw-relief`, ratio 1). No maker gives a corner relief: notch, then trial it.
10. **Bend HSLA and structural grades across the rolling direction.** Commercial steel and annealed
    304 don't care. On brushed stainless, keep polish lines one way on visible faces.
11. **Protect zinc from galling and powdering.** Zinc (GI) galls and flakes on die shoulders;
    galvanneal always powders a little, more with heavy coats or high iron (fact
    `sheet-gi-galvanneal`); zinc built up on the tools changes later bends. Use the widest die the
    flange allows, polished shoulders, oiled sheet or film, and clean the dies on a schedule.
    Inspect painted parts along the die line.
12. **Keep stainless off carbon steel, and its film in date.** Dedicate or clean the tools; iron
    left on the face rusts. Film lasts months (fact `sheet-imoa-film`): log its age. Urethane die
    film, a drape or a rotating die stops marking; a hem always marks (fact `sheet-wila-hem`).
13. **Put long, thin, coated or finished panels on a folder.** Its angle ignores thickness and it
    barely slides on the face (fact `sheet-ras-folder`, a folder maker's claim). The brake keeps
    heavy gauges, small parts, acute bends and offsets. Folders are rated in mild steel and lose
    capacity with length and on stainless: read the maker's chart, and test its radius.
14. **Design oil canning out; nobody can promise it away.** Waviness in wide flats comes from
    coil, slitting, forming and fixing. Use leveled coil, heavier gauge, narrower flats, ribs or
    cross-breaks, and low gloss. Commercial steel can age into stretcher strain: level it before
    forming, or order drawing steel Type B (fact `sheet-cc-cs`).

## Mistakes

- **A stainless gauge read from the steel chart.** 16 ga 304 is 0.0595 in from one supplier and
  0.0625 in on another's paper; every flat is off.
- **One tonnage chart, believed.** Charts differ by a third for one die; tools rated on the low
  one break.
- **A closed hem on HSLA, hard stainless or galvanneal.** It cracks or powders.
- **A hole drawn 1t from the bend.** It pulls oval, and the blank is already cut.
- **A K-factor from an AI answer or a CAD sample table.** Only strips from the shop's die settle it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Gauge | Stainless or aluminum by gauge, no decimal | `GAP` | State the decimal |
| Die and force | Die under the maker's floor, or force rated on the lower chart | `BLOCKER` | Wider die; rate on the higher figure |
| Radius | Under the material's floor, or HSLA bent along rolling | `BLOCKER` | Raise the radius or turn the blank |
| Hem | Closed hem on a material that can't take 0t | `BLOCKER` | Teardrop or open hem |
| Holes and flanges | Hole inside 1.5t + R, flange under the die's minimum, bend end unrelieved | `GAP` | Move, relieve, or change the die |
| K-factor | No strip record per material, coating and supplier | `DRIFT` | Bend strips; record K |
| Finished faces | No film, drape or die cleaning on coated or stainless work | `DRIFT` | Add them to the routing |

## Why

### The supplier's decimal, not a gauge

- **The advice:** order stainless and aluminum by decimal, and model the certificate's.
- **The reason:** two stainless tables are in use, and aluminum's gauge is another series.
- **What others do, and why:** shops keep gauge names because buyers and the floor use them.
- **What it costs:** a table per supplier, and a question on every quote.
- **When to choose differently:** never on a purchase order or in CAD; on the floor, beside it.

### Force on the higher chart

- **The advice:** rate brake and tools on the highest published force, scaled to the material.
- **The reason:** charts assume different strengths; a tool rated per foot breaks on the low one.
- **What others do, and why:** many shops trust the chart taped to the brake.
- **What it costs:** sometimes a bigger brake or a wider die.
- **When to choose differently:** when the brake's load monitor has measured the job.

### Hems by the material's radius

- **The advice:** close a hem only on sheet that bends flat on itself.
- **The reason:** a closed hem is a 0t bend; HSLA, hard stainless and galvanneal crack or powder.
- **What others do, and why:** shops close every hem because it looks finished.
- **What it costs:** a teardrop or open hem, slightly thicker at the edge.
- **When to choose differently:** commercial or drawing steel, and galvanized within its limit.

### A folder for panels

- **The advice:** fold long, thin, coated or finished panels; brake the rest.
- **The reason:** a folder holds the part flat, ignores thickness and doesn't scratch.
- **What others do, and why:** shops without one brake everything, with drapes and film.
- **What it costs:** a second machine and its own radius tests.
- **When to choose differently:** heavy gauges, small parts, acute bends and offsets.

## Facts

Values from law, mills, trade bodies and equipment makers, named above by ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sheet-usg-stainless` | US standard gauge: 16 ga is 0.0625 in (1.5875 mm), 2.5 lb/ft² | [15 U.S.C. 206](https://www.law.cornell.edu/uscode/text/15/206) | "the only standard gauge for sheet and plate iron and steel" | 2026-12-09 | 2027-12-09 |
| `sheet-alro-stainless` | Service-center stainless 16 ga: 0.0595 ±0.003 in (1.511 ±0.076 mm) | [Alro](https://www.alro.com/Resources/WebResources/AlroCom/MetalsGuideCatalog/PDFs/005-Stainless-Steel.pdf) | "Stainless Sheet Thickness Tolerances" | 2026-12-09 | 2027-12-09 |
| `sheet-mate-gauges` | 16 ga: aluminum 0.051 in (1.30 mm), mild steel 0.060, stainless 0.063 | [Mate](https://www.mate.com/wp-content/uploads/2016/03/LIT01198_PB_Trumpf-Wila_2016_PN_Rev_A_SPA.pdf) | "16GA .051(1.30) .060(1.52) .063(1.60)" | 2026-12-09 | 2027-12-09 |
| `sheet-wilson-chart` | V 6t to 0.105 in (2.6 mm), 8t to 0.313 in; 60 ksi (414 MPa), 88°; IR 0.167 V, flange 0.72 V; 16 ga, 0.375 in V: 5.6 tons/ft; stainless × 1.5, soft aluminum × 0.5 | [Wilson Tool](https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_nato3mt2690hp60koahd5hem62/Air-Bend-Force-Chart-B332F-Mar2019.pdf) | "Stainless Steel = Tons x 150%" | 2026-12-09 | 2027-12-09 |
| `sheet-lvd-force` | F = 1.42·L·Rm·S²/(1000·V) kN, mm, MPa; V 8S, 5S to 12S; flange 0.77 V at 90°; 304 × 1.35 | [LVD](https://www.lvdgroup.com/sites/default/files/uploads/downloads/tooling_essentials_en_nl_fr_de_1.cleaned.pdf) | "min. V = 5 x S" | 2026-12-09 | 2027-12-09 |
| `sheet-wilson-shapes` | Tons/ft = t (in) × factor, mild steel: vee 60; offset 150 air, 300 to 600 bottomed; teardrop 200; crushed hem 400 | [Wilson Tool](https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_vadirm3aq155l0r68l1dteo72g/B352C_WT_Feb2026_NP.pdf) | "MULTIPLY METAL THICKNESS BY FACTOR = TONS PER FT." | 2026-12-09 | 2027-12-09 |
| `sheet-imoa-pressbrake` | Press brake radius: annealed austenitic 0.5t to 1.5t, ¼ hard 1t to 2t, ½ hard 2.5t to 4t, full hard 4t to 6t | [IMOA](https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf) | "Minimum bend radii for press brake forming" | 2026-12-09 | 2027-12-09 |
| `sheet-imoa-springback` | 300-series at die radius 10t: bend to 100.8° for 90° | [IMOA](https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf) | "bent to 100.8° which corresponds to a springback of 10.8°" | 2026-12-09 | 2027-12-09 |
| `sheet-imoa-film` | Protective film lasts 3 to 9 months by exposure | [IMOA](https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf) | "as little as 3 or as long as 9 months" | 2026-12-09 | 2027-12-09 |
| `sheet-wila-springback` | Mild and stainless steel spring back about 2° to 4° at 90° | [Wila](https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/tool-angle/) | "the springback is usually around 2° to 4°" | 2026-12-09 | 2027-12-09 |
| `sheet-wila-flange` | Flange at least 6t and more than half the V | [Wila](https://www.wilatooling.com/en-us/applications/bending-short-flanges/) | "at least 6 times the material thickness" | 2026-12-09 | 2027-12-09 |
| `sheet-wila-offset` | A 90° offset needs Z about 4t | [Wila](https://www.wilatooling.com/en-us/applications/offset-bending-z-bending/) | "about 4 times the sheet thickness" | 2026-12-09 | 2027-12-09 |
| `sheet-wila-hem` | Hem: 30° prebend, then flatten; it always marks and damages film | [Wila](https://www.wilatooling.com/en-us/applications/hemming/) | "a hemming operation will always damage the foil" | 2026-12-09 | 2027-12-09 |
| `sheet-conic-hole` | Hole edge to inside of bend at least 1.5t + R, plus 1.0 mm (0.04 in) for tight holes; IR about V/6 | [CONIC](https://www.conic.co.jp/en/tech/press_brake/pdf/pb_vol14.pdf) | "f = material thickness x 1.5 + R" | 2026-12-09 | 2027-12-09 |
| `sheet-sw-relief` | Relief width and depth past the bend = ratio × t, ratio 0.05 to 2.0 | [SOLIDWORKS](https://help.solidworks.com/2026/English/SolidWorks/Sldworks/c_Auto_Reliefs.htm) | "must be between 0.05 and 2.0" | 2026-12-09 | 2027-12-09 |
| `sheet-ptc-k` | Machinery's Handbook K at 90°: 0.35 soft copper; 0.41 soft steel, aluminum; 0.45 cold-rolled steel | [PTC Creo](https://support.ptc.com/help/creo/creo_pma/r12/usascii/sheetmetal/sheetmetaldesign/About_Bend_Tables.html) | "three standard bend tables for 90° bends" | 2026-12-09 | 2027-12-09 |
| `sheet-adsk-table` | Bend tables interpolate between cells; each needs measured pieces | [Autodesk](https://help.autodesk.com/cloudhelp/2025/ENU/Inventor-Help/files/GUID-27FD9757-5B40-4528-B361-D9BDFDB2EA4D.htm) | "Each cell in such a table requires measured sample pieces" | 2026-12-09 | 2027-12-09 |
| `sheet-cc-cs` | CS Type B bends flat on itself in any direction; DS Type B shows no stretcher strain | [Cleveland-Cliffs](https://www.clevelandcliffs.com/_assets/_986b77cbd5fa024fe96852fcb3a6acb0/clevelandcliffs/db/1190/10473/file/CLF_ProductData_Cold+Rolled_62024.pdf) | "can be bent flat on itself without cracking" | 2026-12-09 | 2027-12-09 |
| `sheet-gi-galvanneal` | Galvanneal always powders some; A40 or lighter preferred; iron over 12% fouls dies | [GalvInfo](https://www.galvinfo.com/wp-content/uploads/sites/8/2017/05/GalvInfoNote_1_3.pdf) | "coating cracks and powdering are always present to some degree" | 2026-12-09 | 2027-12-09 |
| `sheet-ras-folder` | On a folder, thickness variation doesn't change the angle | [RAS](https://ras-systems.com/products/folding-machines/comparison-metal-folding-press-brake-bending/) | "Sheet thickness tolerances do not affect the bend angle" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| 15 U.S.C. 206 | The US standard gauge | US federal law, public domain |
| Wilson Tool, Wila, LVD, Mate, CONIC, RAS; IMOA, Cleveland-Cliffs, Alro, GalvInfo; SOLIDWORKS, PTC and Autodesk help, each linked under Facts | Dies, force, radii, hems, holes, folders; stainless, steel, gauges, zinc; reliefs and K | Copyright of each; own words, short quotes |
| [Colorado School of Mines thesis](https://repository.mines.edu/server/api/core/bitstreams/96e47f69-4af9-4e91-bf48-4fe0eca37af3/content); [MCA](https://www.metalconstruction.org/index.php/online-education/oil-canning-in-metal-roof-and-metal-wall-systems); [U.S. Steel](https://www.ussteel.com/documents/40705/43746/Buckle+Resistant+Steel.pdf/8ef405f3-9360-ea31-1ce1-f67935df21e6) | Zinc on tools; oil canning and its remedies | Copyright of each; own words |
| [ASTM A1011](https://store.astm.org/a1011_a1011m-25.html) | Named for hot-rolled radii; not read | Copyright ASTM; named only |
