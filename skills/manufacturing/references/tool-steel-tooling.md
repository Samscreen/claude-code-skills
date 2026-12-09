# Tool steel tooling

Read this for choosing and specifying steel for a shop's own press tooling: punches, dies, folder
bars and wedges, hook and wire-forming tools, shear blades and fixtures; grade, hardness, heat
treatment, buying, grinding and EDM, and what a failed tool is telling you.

It covers cold-work O1, A2 and D2, shock-resisting S7, hot-work H13 used cold, high-speed M2,
prehardened 4140, 4340 and Toolox, and AR plate as cheap tooling. The
`tool-steel-and-thick-plate-welding` module takes weld repair of tool steel;
`plate-and-sheet-forming` and `sheet-metal-forming` take bending practice, die openings and radii;
`punching-and-perforating` takes turret and perforating punch sets; `spring-wire` takes the wire;
`wear-surfacing` takes hardfacing a worn edge.

## Rules

1. **Name the failure before you pick the grade.** Abrasive wear, adhesive wear (pickup),
   chipping, plastic deformation (a dented nose, a rolled edge) or cracking each points at a
   different steel. Choose one that won't chip or crack in the job, then size its wear to the
   run: wear is predictable and cheap to refurbish (fact `tool-udd-chipping-over-wear`).
2. **Against chipping and cracking, choose a tougher steel, not a softer temper** (fact
   `tool-udd-toughness`). Toughness falls steeply from S7 to A2 to D2 and M2 (fact
   `tool-crucible-cnotch`). Against denting and rolling, go harder.
3. **Match the grade to the duty.** Hardness ranges are the maker's (fact
   `tool-crucible-ht-table`):

   | Grade | Use it for | Watch for |
   |---|---|---|
   | O1 | Short runs, simple tools; cheap, easy to machine | Oil quench distorts more |
   | A2 | General punches, forming inserts, bending rods; the safe default | Less abrasion life than D2 |
   | D2 | Abrasion with little shock: thin stock, light wire, thin shear blades | Chips under impact |
   | S7 | Shock: struck tools, heavy wire, thick-plate shear blades | Wears faster than A2 |
   | H13 | Tough parts at lower hardness, nitrided | Wears faster than cold-work grades |
   | M2 | Small punches and pins needing compressive strength | Brittle; a heat treater hardens it |
   | 4140, 4340 prehard | Bodies, holders, fixtures, die blocks | Dents unless the edge is hardened |
   | Toolox | Prehardened plate bodies (fact `tool-toolox44`) | Not a high-hardness edge |
   | AR400, AR500 | Wear strips and fixtures against mild steel | Soft beside spring wire; heat ruins it |

4. **Build a long tool as a tough body with a hard working surface.** Brake tooling makers
   harden only the tips and radii of a moderately hard body (facts `tool-wilson-body-surface`,
   `tool-wila-deep-hardened`), and Uddeholm sells a prehardened steel to flame harden at the edge
   (fact `tool-fermo-flame`). For a folder's bending bar, a long punch nose or a wedge, use a
   prehardened body with a hardened edge, or a replaceable A2 or S7 strip. A full-length D2 bar
   through-hardened to 60 HRC bows in the quench and breaks rather than wears.
5. **Make every die edge that bends AR plate at least as hard as the plate,** such as lubricated
   hardened rods in milled grooves (fact `tool-ssab-die-edge`), at the edge radius
   `plate-and-sheet-forming` gives. AR plate can't be re-hardened and loses hardness above the
   mill's limit (fact `tool-hardox-250c`): a torch-cut or welded AR edge stays soft.
6. **Buy by AISI grade and ASTM specification, not brand:** alloy tool steel to ASTM A681 (fact
   `tool-astm-a681`), high-speed steel such as M2 to ASTM A600, carbon tool steel to ASTM A686.
   Ask for heat chemistry, delivery hardness and the specification on the certificate. A brand
   name hides the grade; write the grade beside it.
7. **Choose annealed or prehardened on purpose.** Annealed tool steel arrives soft (fact
   `tool-crucible-ht-table`): rough machine, stress relieve, harden, then grind. Prehardened
   4140, 4340, Toolox or AR plate is machined and used, with no heat-treat distortion, at body
   hardness only.
8. **Remove the decarburized skin before making the tool.** Uddeholm warns it can crack the tool
   in the quench or let working faces deform. Harden in vacuum, a controlled atmosphere, neutral
   salt or stainless foil, or the surface loses hardness for good.
9. **Specify the heat treatment; temper at once and at least twice** (fact
   `tool-crucible-temper`). Use the lowest hardening temperature that gives the hardness and the
   highest temper that keeps it. Air-hardening A2, D2 and S7 move and crack less than
   oil-quenched O1.
10. **Leave grinding stock for growth; read shrinkage as retained austenite.** Tool steel grows in
    hardening (fact `tool-crucible-growth`). A2 and D2 can hold enough austenite to shrink
    instead (fact `tool-crucible-retained-austenite`): a sub-zero step and a temper fix it.
11. **Design out crack starters:** generous fillets, no sharp corners, no stamps or tool marks on
    working faces, no heavy section beside a light one, pieces small enough to harden and replace.
12. **Finish EDM by fine sparking, stone off the white layer and retemper** (fact
    `tool-udd-edm`). Rough out big blocks before hardening; wire EDM can crack thick hardened ones.
13. **Never grind a tool before it is tempered, and grind it cool:** a soft, freshly dressed wheel
    for hard steel, light infeed (fact `tool-udd-grind-infeed`), plenty of coolant at the
    contact. Burn color means a softened or rehardened skin; cracks across the grinding direction
    usually scrap the tool (fact `tool-udd-grind-cracks`).
14. **On galvanized sheet and wire, plan for zinc pickup.** Zinc galls die radii, marks parts and
    can trap them (fact `tool-wila-galling`). Clean with a fine pad, polish, and use coated or
    nitrided tools and a larger shoulder radius; wire-bending pins pick up zinc the same way.
15. **Dress or replace a struck tool or wedge before its head mushrooms** (fact
    `tool-osha-mushroom`): a mushroomed head throws chips.

## Mistakes

- **D2 because it's "the hard one".** It chips on heavy wire, thick plate and struck tools; A2 or
  S7 lasts longer there.
- **Tempering softer to stop chipping.** It trades chipping for denting; change grade instead.
- **AR plate or prehard 4140 as the edge that bends AR plate or spring wire.** The tool is no
  harder than the work, so it grooves and rolls within a short run.
- **Grinding straight after the quench, or dry.** Cracks and burn scrap the tool.
- **An AI answer giving one hardness per grade.** Each grade spans several HRC; the job's failure
  mode sets where to aim.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Grade against duty | D2 or M2 on struck tools, heavy wire or thick plate | `GAP` | A2 or S7, or a hard insert in a tough body |
| Edge hardness | Prehard or AR edge bending AR plate or spring wire | `GAP` | Hardened insert, rod or flame-hardened edge |
| Tool drawing | No grade, HRC range or heat-treat note | `GAP` | State grade, range, double temper |
| Purchase order | A brand or "tool steel" with no grade or ASTM spec | `DRIFT` | Grade, A681, A600 or A686, certificate |
| Decarb | Tool made from black bar with no stock removed | `BLOCKER` | Remove the skin first |
| EDM | EDM-finished working edge, not stoned or retempered | `GAP` | Fine cut, stone, retemper |
| Grinding | Burn color, or cracks across the grinding direction | `BLOCKER` | Magnetic particle check; scrap or regrind |
| Struck tools | Mushroomed heads on wedges, drifts or punches | `BLOCKER` | Dress or replace |

## Why

### Name the failure first

- **The advice:** pick the grade for the failure the tool shows or will see.
- **The reason:** a steel chosen for abrasion chips under shock; a tough one dents. A softer
  edge than the work grooves and marks parts, as SSAB says for its own plate.
- **What others do, and why:** shops reorder what was there before, because it's known.
- **What it costs:** looking at the failed tool, sometimes a trial.
- **When to choose differently:** a one-off short run; use what's on the shelf.

### Tough body, hard surface

- **The advice:** prehardened body, hardened working edge or insert.
- **The reason:** a long through-hardened tool distorts in the quench and fails in fragments.
- **What others do, and why:** die makers through-harden short tools for full-depth wear.
- **What it costs:** an induction or flame hardener, or an insert pocket.
- **When to choose differently:** short tools, inserts and pins.

### Heat treatment, grinding and EDM done properly

- **The advice:** specify the cycle, temper twice, grind cool, stone EDM faces.
- **The reason:** untempered martensite, decarb, retained austenite and rehardened skins all
  start cracks or leave a soft or shrinking tool.
- **What others do, and why:** leave it to the heat treater and grind fast.
- **What it costs:** a drawing note, a hardness check on receipt, slower passes.
- **When to choose differently:** prehardened steels skip hardening; never skip on an edge.

## Facts

Values from steel makers, tooling makers, ASTM and OSHA, named above by ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tool-crucible-ht-table` | Hardened HRC: S7 54-58, O1 58-63, A2 56-62, D2 55-62, M2 58-65; O1 oil quench, the rest air (M2 needs a salt bath for full hardness); annealed about 200-250 HB | [Crucible](https://crucible.com/eselector/general/generalpart2.html) | "around 200/250 Brinell (about 20 HRC)" | 2026-12-09 | 2027-12-09 |
| `tool-crucible-temper` | Temper once quenched to hand-warm, 125-150 °F (52-66 °C); 1 h per inch, at least 2 h; cool to room temperature between tempers | [Crucible](https://crucible.com/eselector/general/generalpart2.html) | "Multiple tempers are mandatory for most grades" | 2026-12-09 | 2027-12-09 |
| `tool-crucible-growth` | Most tool steels grow 0.0005-0.002 in/in in hardening | [Crucible](https://crucible.com/eselector/general/generalpart2.html) | "grow between about 0.0005 and 0.002 inch per inch" | 2026-12-09 | 2027-12-09 |
| `tool-crucible-retained-austenite` | A2 and D2 may hold 20 % or more retained austenite; sub-zero treatment then a temper converts it | [Crucible](https://crucible.com/eselector/general/generalpart2.html) | "significant (20% or more) retained austenite" | 2026-12-09 | 2027-12-09 |
| `tool-crucible-cnotch` | C-notch impact: S7 125 ft-lb (165 J) at 57 HRC; A2 40 (53 J) at 60; D2 21 (28 J) at 60; M2 20 (27 J) at 62 | [Crucible](https://crucible.com/eselector/prodbyapp/tooldie/cpm3vt.html) | "Charpy C-notch impact test" | 2026-12-09 | 2027-12-09 |
| `tool-udd-chipping-over-wear` | Avoid chipping and cracking even at the cost of more wear | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/2025/10/Tech_Uddeholm_Cold-work_EN.pdf) | "chipping and cracking should be avoided as far as possible" | 2026-12-09 | 2027-12-09 |
| `tool-udd-toughness` | Against cracking, a tougher microstructure beats a lower hardness | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/2025/10/Tech_Uddeholm_Cold-work_EN.pdf) | "working with a low hardness is not normally a good solution" | 2026-12-09 | 2027-12-09 |
| `tool-udd-edm` | After EDM, retemper 15-25 °C (25-45 °F) below the last temper; wire EDM cracking shows in sections over 50 mm (2 in) | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/216/2025/10/Tech_Uddeholm_Cold-work_EN.pdf) | "below the last used tempering temperature" | 2026-12-09 | 2027-12-09 |
| `tool-udd-grind-cracks` | Never grind untempered steel; grinding cracks run across the grinding direction and usually scrap the tool | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/247/2024/09/Tech-Uddeholm-Grinding-EN.pdf) | "should always be tempered before grinding" | 2026-12-09 | 2027-12-09 |
| `tool-udd-grind-infeed` | Surface grinding, conventional wheel: rough 0.025-0.075 mm (0.001-0.003 in) per pass, fine 0.005-0.010 mm (0.0002-0.0004 in) | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/247/2024/09/Tech-Uddeholm-Grinding-EN.pdf) | "Rough finish ~0.025–0.075 mm/pass." | 2026-12-09 | 2027-12-09 |
| `tool-wilson-body-surface` | Precision brake tooling: base steel 28-32 HRC; punch tips 55-60 HRC at the surface; dies 55-60, or 68-70 in a thin nitrided case | [Wilson Tool](https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_6lm8lk4jgp5j1ccvfpkhgst83u/Press-Brake-Tooling-Comparison-Chart-B386F-May2022.pdf) | "28–32 RC" | 2026-12-09 | 2027-12-09 |
| `tool-wila-deep-hardened` | Bending radii hardened to at least 56-60 HRC, 4 mm (0.157 in) deep, or on the cheaper line 52 HRC, 2 mm (0.079 in) deep | [Wila](https://www.wilatooling.com/en-us/products/press-brake-tooling/new-standard-tooling/) | "CNC-Deephardenend to 56-60 HRc minimum" | 2026-12-09 | 2027-06-09 |
| `tool-fermo-flame` | Prehardened to 250-290 HB; flame or induction hardened from 850-870 °C (1560-1600 °F), air cooled: 54-56 HRC, 41 HRC at 3.5-4 mm (0.14-0.16 in) | [Uddeholm](https://www.uddeholm.com/app/uploads/sites/242/2024/05/Tech-Uddeholm-Fermo-EN.pdf) | "very important to avoid edge chipping and cracks" | 2026-12-09 | 2027-12-09 |
| `tool-toolox44` | Toolox 44 plate 6-130 mm (0.236-5.118 in), 410-475 HBW measured 0.5-2 mm below the surface, delivered heat treated | [SSAB](https://www.ssab.com/en/brands-and-products/toolox/product-offer/toolox-44) | "a steel already heat treated to the final properties" | 2026-12-09 | 2027-06-09 |
| `tool-hardox-250c` | Hardox isn't for further heat treatment and loses its delivered properties above 250 °C (482 °F) | [SSAB](https://www.ssab.com/en/brands-and-products/hardox/product-program/450) | "is not intended for further heat treatment" | 2026-12-09 | 2027-06-09 |
| `tool-ssab-die-edge` | Die edges as hard as the plate or harder, such as lubricated hardened rods in milled grooves | [SSAB](https://www.ssab.com/-/media/files/en/toolox/bending-of-toolox-2023-lowres.pdf) | "as hard as, or harder than, the plate" | 2026-12-09 | 2027-12-09 |
| `tool-astm-a681` | A681: wrought alloy tool steel, electric melted; composition, hardness, macrostructure and decarb must conform | [ASTM](https://store.astm.org/a0681-24.html) | "normally fabricated into tools, dies, or fixtures" | 2026-12-09 | 2027-12-09 |
| `tool-wila-galling` | Zinc galling can need die cleaning after about 10 bends | [Wila](https://www.wilatooling.com/en-us/applications/bending-without-galling/) | "clean tools after just 10 runs" | 2026-12-09 | 2027-06-09 |
| `tool-osha-mushroom` | Drift pins, wedges and chisels are kept free of mushroomed heads (construction; 1910.242(a) covers tools generally) | [OSHA](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.301) | "shall be kept free of mushroomed heads" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Crucible and Uddeholm, linked under Facts (decarb: Uddeholm's cold-work guide) | Grades, heat treatment, decarb, EDM, grinding | Copyright of each maker; own words, short quotes |
| Wilson Tool, Wila and SSAB, linked under Facts | Hard surfaces, prehardened plate, die edges, galling | Copyright of each maker; own words, short quotes |
| ASTM A681, [A600](https://store.astm.org/a0600-92ar24.html) and [A686](https://store.astm.org/standards/a686) abstracts | What each specification covers | Copyright ASTM; named, one short quote |
| OSHA 1926.301 and [1910.242](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.242) | Struck tools | US federal work, public domain |
