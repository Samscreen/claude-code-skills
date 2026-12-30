# Fasteners and finishes

Read this for bolts and coatings on fabricated steel: grades and substitutes, nuts, reuse,
tightening, vibration, holes, galvanized and plated bolts, hot-dip galvanizing after fabrication,
paint and powder, stainless pickling, and mixed metals.

The `spring-wire` module holds hydrogen in wire; `plate-and-sheet-forming` and
`sheet-metal-forming`, bends in galvanized stock; `welding-procedures` and `wire-welding`, welds;
`punching-and-perforating`, hole fatigue; `screen-media`, screen bolts.

## Rules

1. **Match the standard, not only the strength.** Structural joints take ASTM F3125 heavy hex
   bolts, Grade A325 (120 ksi) or A490 (150 ksi) (fact `fin-f3125`). SAE Grade 5 and 8 are
   finished hex bolts for machinery, not substitutes (fact `fin-grade8`). A307 is mild and
   general-purpose; A193 B7 is for heat and pressure; metric 8.8, 10.9 and 12.9 follow ISO 898-1;
   stainless follows ISO 3506-1 or ASTM F593. The engineer of record approves any swap.
2. **Buy bolt, nut and washer as one matched set, one finish.** The nut's threads must outlast the
   bolt. Galvanized nuts are tapped oversize, so A325 takes only A563 DH or DH3, or A194 2H (fact
   `fin-a490-zinc`), lubricated and tested with its bolts by the supplier.
3. **Don't reuse A490 or any coated structural bolt.** Plain A325 may go again in snug joints; in
   pretensioned ones the engineer approves (fact `fin-reuse`).
4. **Never hot-dip or mechanically galvanize A490,** or hot-dip twist-off bolts (fact
   `fin-a490-zinc`); order a zinc-flake coating F3125 allows. Between 33 and 39 HRC (Grade 8,
   10.9, A354 BD) sources disagree: a bolt vendor says avoid hot-dip (fact `fin-hdg-33hrc`), a
   fastener institute's review says sound bolts are safe (fact `fin-he-39hrc`). Default to zinc
   flake; hot-dip only with the engineer's yes and an embrittlement test.
5. **Don't electroplate 12.9 or alloy socket screws** without a bake and test plan. They pass 39
   HRC, and a 4-hour bake is too short (fact `fin-he-39hrc`). Zinc-nickel is plating too. The metric
   standard is ISO 4042:2022 (fact `spring-iso4042-current`). A bolt that snaps hours or days after
   tightening suggests hydrogen: pull the lot.
6. **Treat a torque table as a starting point.** A wrench gives preload within about ±25 % (fact
   `fin-preload`), and oil, wax or zinc shifts it. Use the figure for that finish and lubricant,
   or test. RCSC withdrew its calibrated wrench method in 2025 (fact `fin-rcsc`).
7. **For structural bolts, turn the nut.** Snug every ply, match-mark, then turn by Table 8.1
   (fact `fin-turns`).
8. **Under vibration, stop the slip.** Nuts unscrew when the joint slides sideways (fact
   `fin-slip`). Add preload, more or larger bolts, a longer grip, flat clean faces, close holes.
   In structural joints, pretension for load reversal, or fatigue that doesn't reverse; fatigue
   that reverses needs a slip-critical joint (fact `fin-slip-critical`). Then add adhesive, a
   prevailing-torque nut or wedge washers; a split washer doesn't lock (fact `fin-preload`).
9. **Recheck wear and liner bolts after the first day** (fact `screen-retension-day`): faces bed
   in, and paint or thick zinc in the grip creeps.
10. **Match the countersink to the head:** 82° for inch flat socket screws, 90° for metric (fact
    `fin-countersink`). Low and countersunk heads can carry less than their grade (fact
    `fin-iso-heads`). For plow bolts, copy the wear-part maker's hole.
11. **Standard holes are the bolt plus 1/16 in, or plus 1/8 in from 1 in up** (fact `fin-holes`).
    Oversize holes need washers and a slip-critical joint. In a blind hole, size depth for the
    weaker metal (fact `fin-engagement`): it gives Grade 5 in A36 a cautious 2 diameters. A through
    bolt ends at least flush with its nut.
12. **Lubricate stainless threads and run them slowly,** or they seize (fact `fin-galling`). Lower
    the torque to suit.
13. **Vent every closed space before galvanizing.** A sealed tube or lapped plate can burst in
    the bath and kill. Vent high, drain low. Seal weld laps with gaps under 3/32 in, and vent a
    sealed lap from 16 in² (fact `fin-vent`). Agree on holes with the galvanizer first.
14. **Order steel for zinc:** silicon under 0.04 % or 0.15 to 0.22 %, phosphorus counted (fact
    `fin-silicon`), or the coat is thick, dull and may flake. Grind flame, plasma and laser edges
    (fact `fin-cut-edge`).
15. **Don't hot-dip AR or other quenched wear plate.** The bath softens it (fact `fin-ar-soft`):
    galvanize the frame and bolt the plate on. Bends need fact `form-aga-3t`. Symmetric welds, like
    thicknesses and one dip limit warping.
16. **Cite the right zinc standard.** Fabrications: A123, by steel thickness, with no maximum (fact
    `fin-a123`), so leave room at pins and threads. Bolts: F2329 (fact `fin-f2329`). Small
    hardware: A153. Repair: A780, area agreed first.
17. **Tell the galvanizer in writing if you'll paint or powder coat,** so they skip the
    quench. The coater then profiles and, for powder, outgasses (fact `fin-duplex`).
18. **On bare steel, name the blast grade and the paint maker's profile.** SP 10 is cleaner than
    its near match, Sa 2½ (fact `fin-blast`). Break sharp edges; take oxide off oxygen-laser
    edges, or paint chips (fact `fin-laser-oxide`). Under sliding rock, use a liner.
19. **Pickle weld tint; passivation isn't enough.** The acid often holds hydrofluoric acid: trained
    crew only, calcium gluconate gel at hand, and any splash is an emergency, even if painless.
    Passivation (A967) cleans off iron; the layer under the tint, short of chromium, must go too
    (fact `fin-tint`).
20. **In mixed metals, make the fastener the nobler one.** Stainless bolts suit galvanized plate;
    zinc bolts in stainless corrode fast (fact `fin-area-ratio`).
21. **Strip zinc back before welding and exhaust the fume** (fact `zinc-indoors`). Heat or
    grinding on chrome or stainless can release chromium (VI) (fact `wear-cr6-pel`).

## Mistakes

- **"Grade 8 is stronger, so it's better than A325."** Wrong head and rules, and nearer the
  hydrogen limit.
- **Double nuts and split washers against vibration.** The joint still slips.
- **"Seal weld it all" for galvanizing.** Without vents that builds a bomb.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Closed sections | A sealed tube or lap going to zinc, no vents | `BLOCKER` | Add vents |
| Hard bolts | A490 galvanized, or 12.9 plated with no test | `BLOCKER` | Pull the lot; zinc flake |
| Substitution | Grade 5 or 8 where the drawing says F3125 | `GAP` | Replace, or get approval |
| Vibration | Split washers, no preload method | `GAP` | Preload, then a real lock |
| Stainless welds | "Passivate" alone over tint | `GAP` | Pickle first |
| Standards | A325 or A490 cited alone | `DRIFT` | Cite F3125 and the grade |

## Why

### Preload holds a joint, not hardware

- **The advice:** design against slip, tighten by a method with known scatter, then lock.
- **The reason:** friction under the clamp stops the sideways motion that turns a nut.
- **What it costs:** marking and a recheck.
- **When to choose differently:** light covers, with a nylon-insert nut.

### Hard bolts and zinc

- **The advice:** keep A490 out of zinc baths, and get agreement above 33 HRC.
- **The reason:** acid and plating charge steel with hydrogen, and hard steel under load cracks
  later without warning.
- **When to choose differently:** A325 and Grade 5 can be hot-dipped.

### Vents on the drawing

- **The reason:** trapped water flashes to steam in the bath.
- **When to choose differently:** never for a closed space.

## Facts

Vendors' figures are labeled.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fin-a490-zinc` | No hot-dip or mechanical zinc on Group 150 (A490); overtapped nuts only A563 DH, DH3 or A194 2H | [RCSC](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “Hot-dip galvanizing is not permitted for Group 150 heavy hex bolts” | 2026-12-26 | 2027-12-26 |
| `fin-turns` | Turn from snug, faces square: 1/3 to 4 diameters long, 1/2 to 8, 2/3 to 12; +60°, −0 | [RCSC](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “tolerance is plus 60 degrees” | 2026-12-26 | 2027-12-26 |
| `fin-slip-critical` | Slip-critical for fatigue that reverses; pretension otherwise | [RCSC 4.2, 4.3](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “fatigue load with reversal of the loading direction” | 2026-12-26 | 2027-12-26 |
| `fin-he-39hrc` | Risk climbs above 39 HRC (380 HV). Bake those zinc-plated parts 8 to 24 h at 375 to 430 °F (190 to 220 °C) | [IFI](https://indfast.org/wp-content/uploads/2022/11/1.-Review-Paper-Hydrogen-Embrittlement-in-Fasteners-Brahimi-2014.pdf) | Checked by hand, 2026-12-26: “for 4 hours is insufficient and leads to occasional failures” | 2026-12-26 | 2027-12-26 |
| `fin-preload` | Preload accuracy: feel ±35 %, torque wrench ±25 %, turn of nut ±15 %. A split washer goes flat | [NASA](https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf) | Checked by hand, 2026-12-26: “useless for locking” | 2026-12-26 | 2027-12-26 |
| `fin-vent` | Trapped liquid can pass 3,600 psi (25 MPa). Lap vents, steel to 1/2 in: 3/8 in hole from 16 in², 1/2 in from 64 in² | [AGA](https://galvanizeit.org/design-and-fabrication/fabrication-considerations/overlapped-surfaces1) | "can create internal pressures greater than 3600 psi (25 MPa)" | 2026-12-26 | 2027-12-26 |
| `fin-f3125` | F3125/F3125M-26 is current; it replaced A325, A490, F1852 and F2280 | [ASTM](https://store.astm.org/f3125_f3125m-26.html) | "consolidation and replacement of six structural bolting ASTM standards" | 2026-12-26 | 2027-12-26 |
| `fin-grade8` | Vendor: Grade 8 is 150 ksi, 33 to 39 HRC, finished hex; A325 is 120 ksi, heavy hex | [Portland Bolt](https://www.portlandbolt.com/technical/faqs/grade-8-and-astm-a325-bolts-compared/) | Checked by hand, 2026-12-26: “are not the same fastener” | 2026-12-26 | 2027-12-26 |
| `fin-rcsc` | The June 5, 2025 RCSC specification is current; calibrated wrench method withdrawn | [RCSC](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “large variability of torque-to-tension” | 2026-12-26 | 2027-12-26 |
| `fin-reuse` | No reuse of coated or Group 150 bolts; plain A325 may be | [RCSC](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “Group 150 heavy hex bolts shall not be reused” | 2026-12-26 | 2027-12-26 |
| `fin-holes` | Standard hole: bolt + 1/16 in below 1 in, + 1/8 in from 1 in | [RCSC](https://boltcouncil.org/files/2025RCSCSpecification.pdf) | Checked by hand, 2026-12-26: “hole diameter and slot width clearance were increased to” | 2026-12-26 | 2027-12-26 |
| `fin-hdg-33hrc` | Vendor: avoid hot-dip on Grade 8 and A354 BD, though not banned | [Portland Bolt](https://www.portlandbolt.com/technical/faqs/galvanizing-high-strength-bolts/) | Checked by hand, 2026-12-26: “should be avoided due to the risk of hydrogen embrittlement” | 2026-12-26 | 2027-12-26 |
| `fin-engagement` | Pullout load = π × pitch diameter × shear strength × engaged length ÷ 3 | [NASA](https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf) | Checked by hand, 2026-12-26: “must be determined for the weaker material” | 2026-12-26 | 2027-12-26 |
| `fin-slip` | Sideways slip is the main cause of self-loosening | [Bolt Science](https://www.boltscience.com/pages/vibloose.htm) | "is side sliding of the nut or bolt head relative to the joint" | 2026-12-26 | 2027-12-26 |
| `fin-countersink` | Vendor: 82° is ASME B18.3 inch, 90° is ISO 10642 metric | [Eugene Fastener](https://www.eugenefast.com/home/page/resources/flat-head-socket-screw-countersink-guide) | "The two are not interchangeable" | 2026-12-26 | 2027-12-26 |
| `fin-iso-heads` | Low and countersunk heads may carry less; a leading 0 in the class, as 08.8, marks them | [Bossard](https://www.bossard.com/global-en/eshop/screws-and-bolts-with-internal-drive/hex-socket-head-cap-screws-with-low-head-partially-fully-threaded/p/17/) | "have a reduced loadability due to the head geometry" | 2026-12-26 | 2027-12-26 |
| `fin-galling` | Vendor: against galling, lubricate, use coarse threads, slow the wrench | [Fastenal](https://crafter.fastenal.com/static-assets/pdfs/Galling_rev_2017-02-21.pdf) | Checked by hand, 2026-12-26: “Thread lubrication is one of the most effective measures” | 2026-12-26 | 2027-12-26 |
| `fin-silicon` | Silicon + 2.5 × phosphorus: 0.04 to 0.15 %, or over 0.22 %, coats thick and rough | [AGA](https://galvanizeit.org/knowledgebase/article/evaluating-steel-chemistry-prior-to-galvanizing) | "may produce thick, matte, and/or rough coatings" | 2026-12-26 | 2027-12-26 |
| `fin-cut-edge` | Thermally cut edges shed zinc; grind up to 1/16 in | [AGA](https://galvanizeit.org/knowledgebase/article/prevent-thin-and-or-flaking-coatings-from-thermally-cut-edges) | "can result in edge-flaking when handled" | 2026-12-26 | 2027-12-26 |
| `fin-ar-soft` | Hot-dipped 500 and 600 HBW wear plate lost up to 240 HV, about 55 % | [Materials 14:5219](https://www.mdpi.com/1996-1944/14/18/5219) | Checked by hand, 2026-12-26: “which was approximately 55%” | 2026-12-26 | 2027-12-26 |
| `fin-a123` | A123/A123M-24 plate minimums: 65 µm from 1/16 in, 75 µm from 1/8 in, 100 µm from 5/8 in | [AGA](https://galvanizeit.org/knowledgebase/article/astm-a123-a123m) | "there are no maximum coating thickness requirements" | 2026-12-26 | 2027-12-26 |
| `fin-f2329` | F2329/F2329M-15(2023) is current for spun hot-dip fasteners | [ASTM](https://store.astm.org/f2329_f2329m-15r23.html) | "applicable to fasteners that are centrifuged" | 2026-12-26 | 2027-12-26 |
| `fin-duplex` | Preparing zinc for paint (D6386) or powder (D7803) is the coater's job | [AGA](https://galvanizeit.org/knowledgebase/article/hdg-industry-specification-updates) | "shall be the responsibility of the applicator" | 2026-12-26 | 2027-12-26 |
| `fin-blast` | Vendor: stain allowed is 5 % at SP 10, about 15 % at Sa 2½ | [Graco](https://www.graco.com/gb/en/contractor/solutions/articles/surface-prep-standards-explained-sspc-nace-iso-8501.html) | "The two versions were not equal" | 2026-12-26 | 2027-12-26 |
| `fin-laser-oxide` | Trade press: oxygen-cut edges shed powder; blast, or cut with nitrogen | [Products Finishing](https://www.pfonline.com/articles/pretreating-laser-cut-parts) | "The laser cut edge leaves an oxide area that causes adhesion problems" | 2026-12-26 | 2027-12-26 |
| `fin-tint` | Remove tint and the chromium-poor layer beneath | [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-i-remove-heat-tint-formed-during-welding-or-improper-heat-treatment-of-stainless-steels) | "the best corrosion resistance is achieved by acid pickling" | 2026-12-26 | 2027-12-26 |
| `fin-area-ratio` | Keep zinc area 10 times the nobler metal's or more | [AGA](https://galvanizeit.org/design-and-fabrication/design-considerations/dissimilar-metals-in-contact) | "anode-to-cathode surface ratio of at least 10:1" | 2026-12-26 | 2027-12-26 |

## Sources

Each source, with its license and how it's used here.

| Source | Used for | License |
|---|---|---|
| RCSC specification | Structural bolts | Copyright RCSC, free to read; short quotes |
| NASA RP-1228 | Preload, engagement | US government work; quoted |
| AGA pages | Galvanizing | Copyright AGA; short quotes |
| ASTM catalog pages | Current editions; standards paywalled | Copyright each; short quotes |
| IFI review (Brahimi), TWI, Bolt Science | Hydrogen; heat tint; loosening | Copyright each; short quotes |
| *Materials* 14:5219 | Wear plate in zinc | CC BY 4.0; quoted |
| Vendors and trade press named above | Where labeled | Copyright each; short quotes |
