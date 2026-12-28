# Punching and perforating

Read this for punching sheet and thin plate on a CNC turret, an ironworker or a punch press, and
perforating screen panels: force and press share, die clearance, minimum hole and spacing,
nibbling, hit order and flatness, galvanized and stainless practice, burr, sharpening, fatigue of
punched holes, and when to cut or drill instead.

It covers 22 gauge (0.0299 in, 0.76 mm) to 1/4 in (6.35 mm) cold-rolled, galvanized, 304
stainless and AR235. The `screen-media` module holds perforated plate's patterns, open area and
crown; `tool-steel-tooling` chooses punch and die steels; `cutting-process-settings` and
`plate-cutting-and-machining` take thermal cutting; `sheet-metal-forming` takes holes near bends.
Guarding and lockout are `machine-safety`'s.

## Rules

1. **Size the hit: perimeter × thickness × shear strength** (fact `punch-force-formula`), and
   plan at a share of the press, not its rating (fact `punch-capacity-share`), because force
   rises as the tool dulls. Ironworker makers write it as diameter × thickness × a constant,
   times a material multiplier (fact `punch-ironworker-formula`).
2. **Take shear strength from a tooling maker's table, by material.** Cold-rolled and galvanized
   punch as their base steel; stainless takes its own row (facts `punch-force-formula`,
   `punch-ssina-shear-ratio`). AR235 is made to chemistry only (fact `punch-ar235-chem`), so no
   one publishes its shear strength: plan it at the abrasion-resisting row (fact
   `punch-ar-shear`) and confirm on scrap at the machine.
3. **Shear on the punch is for noise and shock, not to rescue an overload.** It cuts force only
   when deep against the thickness, and Mate doesn't recommend it to bring a hit within
   capacity. Shear goes on the punch when the slug is scrap, on the die when the blank is the
   part.
4. **Set total die clearance by material and thickness from the maker's table** (fact
   `punch-clearance-mate`), and write whether a figure is total or per side (fact
   `punch-clearance-ssina`). Stainless gets more than mild steel. No maker gives a galvanized
   column; use the base steel's (inference). Ironworker charts run tighter than turret tables,
   so for 304 or AR ask the tooling maker for a larger die.
5. **Read the slug.** At the right clearance the fractures from punch and die meet, and the
   burnished band is about a third of the thickness in mild steel, less in stainless. A large
   rollover and rough fracture mean too much clearance; a second burnished band, heavy force and
   fast wear mean too little.
6. **Keep the hole at or above the maker's ratio to thickness** (fact `punch-min-hole`), and in
   304 keep holes apart by the stainless rule (fact `punch-stainless-hole`). Perforated plate's
   own limit is fact `screen-ipa-min-hole`. For AR235, start at the stainless ratio and prove it
   on scrap (inference). Below the ratio, use a fully guided tool, a laser or a drill.
7. **Space holes and forms by thickness** (fact `punch-spacing`). Closer, they bulge the web,
   distort each other and break punches.
8. **Make full hits.** A partial hit side-loads the punch; Mate advises against nibbling stock
   over 4 mm (0.157 in) and never with the punch's width. Split a large hole into full hits or a
   quad-radius tool, which can halve the force. An ironworker punches full holes only.
9. **Order perforating hits against distortion.** Every hole stretches the sheet below it, and
   the stretch adds up (fact `punch-perf-warp`). Punch every other hole, then return; spread
   cluster punches so no hit takes adjacent holes; start away from the clamps; lubricate. Long
   runs of a standard pattern belong on a perforating press.
10. **Plan leveling, then check flatness and burr after it.** The roller leveler must be rated
    for perforated sheet of that thickness; for perforated AR plate, send its maker a sample.
    Leveling can push burrs back into the holes.
11. **Fight galling on galvanized and stainless at the punch tip.** Lubricate, stone galling off
    parallel to the stroke, never sandblast, and order more back taper with more clearance (fact
    `punch-galling`). Pick the coating with the tooling maker for the material punched.
12. **Give stainless its own tools** (fact `punch-stainless-tools`) and a chlorinated wax, wax
    paste or soluble oil. Where close holes distort 304, SSINA suggests 1/4-hard sheet,
    flat-faced tools and less clearance.
13. **Sharpen by edge wear, not hit count** (fact `punch-sharpen`). Touching up often more than
    doubles tool life; a dull punch raises force, burr and noise.
14. **Put the burr side on the drawing and hold its height** (fact `punch-burr-height`). The
    drawing's top face is the punch side and the burr is underneath; measure it with a
    micrometer at the hole rim against the plain sheet beside it.
15. **Treat a punched or thermally cut hole as a fatigue notch** (facts `punch-fatigue-galv`,
    `punch-aisc-open-hole`), worst when galvanized after punching. In a vibrating panel's highly
    stressed bars or near a weld toe, drill, or punch undersize and ream.
16. **Cut or drill where punching can't do the job:** holes under the ratio, AR beyond the
    mill's limit (fact `cut-shear-limit`), a short run of an odd pattern. Drill a
    fatigue-critical hole; a cut one rates no better than a punched one. Plasma holes stay at or
    above the thickness (fact `cut-hole-ratio`). No primary cost per hole was found; time a panel
    both ways.

## Mistakes

- **One constant for every material.** A 304 or AR hit planned on mild steel's shear strength
  stalls the ironworker or overloads the turret.
- **Mixing total and per-side clearance.** The die comes out half or double. Write which.
- **Tighter clearance for stainless.** Some web FAQs say so; the makers' printed tables give it
  more.
- **Perforating row by row on a turret.** The sheet bows and the pitch drifts toward the clamps.
- **Galvanizing punched holes in a fatigue-loaded panel** without asking which holes carry the
  stress.
- **Treating AR235 as mild steel because it's soft for AR.** Its strength isn't specified, so
  neither is the press load.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Force plan | 304 or AR sized on mild steel, or a hit above the planning share | `GAP` | Recompute with the material's row and the share |
| Clearance | A die with no table behind it, or a figure not labeled total or per side | `DRIFT` | Cite the maker's table; write "total" |
| Small holes | Holes under the maker's ratio on standard tools | `GAP` | Guided tool, laser or drill |
| Hit order | A perforating program punching adjacent holes in one hit or in sequence | `DRIFT` | Spread the hits; every other hole first |
| Burr | No burr side on a perforated drawing, or burr over the commercial limit | `GAP` | State the side; sharpen or fix clearance |
| Fatigue | Punched or thermally cut holes in stressed bars of a vibrating panel | `GAP` | Drill or ream those holes |

## Why

### Plan force at a share of the press

- **The advice:** compute flat-face force from the material's shear strength and keep it under
  the maker's planning share.
- **The reason:** tonnage climbs as the edge dulls, so a hit at full rating when sharp
  overloads the press before the next regrind.
- **What others do, and why:** some turret makers compute from tensile strength, which reads
  higher and carries its own margin.
- **What it costs:** fewer holes per cluster hit and more hits per sheet.
- **When to choose differently:** a press with tonnage monitoring and a strict regrind schedule
  can run closer to its rating.

### Clearance by material, from the maker's table

- **The advice:** use the tooling maker's total clearance for the material and thickness.
- **The reason:** the right clearance lets the two fractures meet, for the least force, burr and
  wear; too little shears twice and dulls the punch, too much rolls the edge.
- **What others do, and why:** SSINA writes clearance per side; ironworker charts use fixed
  bands, tighter than turret tables.
- **What it costs:** a die per material and thickness band.
- **When to choose differently:** for least burr on thin mild steel some makers go tighter and
  accept more force and wear.

### Punched holes and fatigue

- **The advice:** drill or ream the holes that carry cyclic stress, above all before
  galvanizing.
- **The reason:** a University of Texas study found punched holes cut strength, ductility and
  fatigue life against drilled ones, and galvanizing cut fatigue strength further. AISC 360-22
  gives an open drilled hole a 7 ksi threshold; one left punched or thermally cut falls to the
  2.6 ksi case (our reading of cases 1.3 and 1.5).
- **What others do, and why:** most screen panels are punched throughout, since thin sheet and
  low stress keep the risk small.
- **What it costs:** a drilling or reaming step on the holes that matter.
- **When to choose differently:** thin, lightly stressed sheet away from welds; the study tested
  structural plate 3/8 in (9.5 mm) and thicker, not sheet.

## Facts

Makers' figures, each named elsewhere in this module by its ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `punch-force-formula` | Force = perimeter × thickness × shear strength; mild steel 50,000 psi (0.3447 kN/mm²), stainless 75,000 psi (0.517 kN/mm²) | [Mate](https://www.mate.com/wp-content/uploads/2021/03/LIT00682_TechSolutionsGuide_RevE_LR.pdf) | "Popular materials have approximate shear strengths of" | 2026-12-09 | 2027-12-09 |
| `punch-capacity-share` | Plan large shapes in thick stock at 80 % of press capacity, clusters at no more than 75 % | [Mate](https://www.mate.com/wp-content/uploads/2021/03/LIT00682_TechSolutionsGuide_RevE_LR.pdf) | "use 80% of press capacity because tonnage increases as the tool becomes dull" | 2026-12-09 | 2027-12-09 |
| `punch-ironworker-formula` | Round hole tons = d × t × 80 for mild steel of about 65,000 psi tensile; stainless 303 × 1.5 | [Cleveland Steel Tool](https://www.clevelandsteeltool.com/wp-content/uploads/2025/04/Catalog_103.pdf) | "For punching mild steel, approximately 65,000 psi" | 2026-12-09 | 2027-12-09 |
| `punch-ar-shear` | Abrasion-resisting steel: 110,000 psi shear, 2.2 × mild steel, as an average | [Piranha](https://piranhafab.com/pdf/manual/Piranha_ToolingAttachments.pdf) | "These are average values only." | 2026-12-09 | 2027-12-09 |
| `punch-ar235-chem` | AR235 is nominal 235 HBW, made to chemistry only | [SSAB](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235) | "It is produced to a specified chemical composition only" | 2026-12-09 | 2027-12-09 |
| `punch-ssina-shear-ratio` | Annealed austenitic stainless shears at 65 to 70 % of tensile, carbon steel 55 to 60 % | [SSINA](https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf) | "about 65 to 70 percent of its ultimate tensile strength" | 2026-12-09 | 2027-12-09 |
| `punch-clearance-mate` | Total piercing clearance, mild steel: 20 % under 0.118 in (3.00 mm), 25 % to 0.237 in (6.00 mm), 30 % over; stainless: 20 % under 0.059 in (1.50 mm), 25 % to 0.110 in (2.80 mm), 30 % to 0.157 in (4.00 mm), 35 % over | [Mate](https://www.mate.com/wp-content/uploads/2021/03/LIT00682_TechSolutionsGuide_RevE_LR.pdf) | "TOTAL clearance should be 20-25% of material thickness (not per side)" | 2026-12-09 | 2027-12-09 |
| `punch-clearance-ssina` | Stainless: 5 to 10 % of thickness per side for sheet, up to 15 % per side for plate | [SSINA](https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf) | "per side should be between 5-10% of material thickness" | 2026-12-09 | 2027-12-09 |
| `punch-min-hole` | Smallest punch to thickness: mild steel 1:1, stainless 2:1; fully guided 0.75:1 and 1:1 | [Mate](https://www.mate.com/technical-resources/punch-press-resources/tips-techniques/punching/techniques/holes/) | "Mild Steel 1 to 1 Stainless Steel 2 to 1" | 2026-12-09 | 2027-12-09 |
| `punch-spacing` | 2 × t between holes and to an edge; 3 × t form to edge; 6 × t between forms | [Mate](https://www.mate.com/technical-resources/punch-press-resources/tips-techniques/punching/techniques/holes/) | "Minimum 2 times material thickness between holes." | 2026-12-09 | 2027-12-09 |
| `punch-stainless-hole` | Austenitic stainless: hole at least 2 × t, holes at least 1/2 d apart | [SSINA](https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf) | "at least twice the thickness of the" | 2026-12-09 | 2027-12-09 |
| `punch-perf-warp` | A leveler maker: perforated sheet always distorts, by an amount hard to predict | [KOHLER](https://www.kohler-germany.com/download/?file=895.pdf) | "it will always stretch and warp" | 2026-12-24 | 2027-12-24 |
| `punch-galling` | Against galling: 2° total back taper and 20 to 30 % die clearance | [Mate](https://www.mate.com/wp-content/uploads/2021/03/LIT00682_TechSolutionsGuide_RevE_LR.pdf) | "20% to 30% clearance for the die" | 2026-12-09 | 2027-12-09 |
| `punch-stainless-tools` | Tools that touch stainless are kept for it, against iron contamination | [BSSA](https://bssa.org.uk/wp-content/uploads/2021/07/Working-with-Stainless-Steels.pdf) | "in order to avoid all risk of contamination" | 2026-12-09 | 2027-12-09 |
| `punch-sharpen` | Sharpen at a 0.010 in (0.25 mm) edge radius, removing 0.005 to 0.010 in (0.13 to 0.25 mm) in passes of 0.001 to 0.002 in | [Mate](https://www.mate.com/wp-content/uploads/2021/03/LIT00682_TechSolutionsGuide_RevE_LR.pdf) | "TIME TO SHARPEN!" | 2026-12-09 | 2027-12-09 |
| `punch-burr-height` | Commercial / superior burr maximum: 0.008 / 0.006 in over 16 ga to 1/8 in; 0.012 / 0.008 in over 1/8 to 1/4 in | [IPA](https://www.iperf.org/IPRF_DES.pdf) | "Acceptable burr heights at normal perforating & shearing conditions." | 2026-12-09 | 2027-12-09 |
| `punch-fatigue-galv` | Punched holes lower strength, ductility and fatigue life against drilled; galvanizing lowers fatigue further | [UT Austin CTR](https://library.ctr.utexas.edu/ctr-publications/0-4624-1.pdf) | "Galvanizing further reduced the fatigue strength of plates with punched holes." | 2026-12-09 | 2027-12-09 |
| `punch-aisc-open-hole` | AISC 360-22 Table A-3.1: open drilled or reamed hole, category D, 7 ksi (48 MPa); hole left punched or thermally cut, radius 3/8 in (10 mm) or more, E′, 2.6 ksi (18 MPa) | [AISC](https://cloud.aisc.org/ecom/A360-22W-ewr.pdf) | "Are open holes without bolts" and "formed by drilling, punching, water-jet cutting, or thermal cutting" | 2026-12-24 | 2027-12-24 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Mate](https://www.mate.com/) guide and *Holes* page | Force, clearance, holes, spacing, nibbling, warp, galling, sharpening | Copyright Mate; short quotes |
| [Wilson Tool](https://www.wilsontool.com/) maintenance manual | Shear depth, reading the slug | Copyright Wilson Tool; own words |
| [Cleveland Steel Tool](https://www.clevelandsteeltool.com/), [Piranha](https://piranhafab.com/) | Ironworker force and clearance, shear strengths | Copyright each; short quotes |
| [SSINA](https://www.ssina.com/), [BSSA](https://bssa.org.uk/), [SSAB](https://www.ssab.com/) | Stainless practice; AR235 | Copyright each; short quotes |
| [KOHLER](https://www.kohler-germany.com/), [IPA](https://www.iperf.org/IPRF_DES.pdf) | Perforated sheet warp; burr | Copyright each; short quotes |
| [UT Austin CTR report 0-4624-1](https://library.ctr.utexas.edu/ctr-publications/0-4624-1.pdf) | Punched holes in fatigue | Public report; quoted briefly |
| [AISC 360-22](https://www.aisc.org/aisc/publications/current-standards/) | Fatigue categories of holes | Copyright AISC; short quotes |
