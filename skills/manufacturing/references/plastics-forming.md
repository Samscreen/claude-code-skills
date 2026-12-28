# Plastics forming

Read this for bending and forming rigid PVC strip, sheet and profile, cold or hot, and for planning
a bend test: strain limits, cold-weather impact loss, temperatures, heat times, radii, memory,
whitening and the ASTM tests; then HDPE, UHMW-PE, polyurethane and polycarbonate.

Rigid PVC (PVC-U) comes first. Metal bends belong to `plate-and-sheet-forming`,
`sheet-metal-forming` and `plate-rolling`; choosing a plastic wear surface to `wear-surfacing`;
urethane screen panels to `screen-media`. The numbers come from sheet and pipe makers: a
profile's supplier and a shop trial settle them.

## Rules

1. **Know the compound before you bend it.** Ask the supplier for the ASTM D1784 cell class (D4216
   for building profiles) and whether it's impact-modified. The class describes test bars; D1784
   says its values don't apply directly to finished products.
2. **Cold curving keeps outer-fiber strain within the maker's limit.** Strain (%) is 50·t/r, and
   PVC-U tolerates 0.2 %, so r ≥ 250t; CPVC needs 500t, HDPE 50t (fact `plastic-strain-limit`).
   1/8 in (3.2 mm) PVC-U curves no tighter than about 31 in (0.8 m) (computed). That's for a strip
   sprung round and fastened. Curve slowly and steadily: a sudden bend can fracture it.
3. **Don't brake-bend rigid PVC cold to a set.** No PVC maker endorses it: a set needs strain many
   times the limit, and the outer fiber whitens, crazes or cracks. Hot-bend instead, or prove the
   cold bend by the test in rule 11.
4. **Warm the strip before cold work.** Impact strength falls with temperature (fact
   `plastic-pipe-cold`), by an amount set by the formulation. Store strips indoors and condition
   them at a recorded temperature. No maker gives a hard cold limit: test on the coldest shop day.
5. **Hot-bend PVC-U in the makers' band, measured on the sheet:** 110 to 140 °C (230 to 284 °F),
   never at or below 90 °C (194 °F), and under 180 °C (356 °F), where it discolors, then degrades
   (facts `plastic-oven-time`, `plastic-pvc-hot-band`) and gives off hydrogen chloride, an acid gas
   (fact `plastic-hcl`): exhaust it, and if it yellows or stings, heat off and leave. Read the
   surface with a checked IR thermometer, or temperature strips. CPVC forms hotter: ask.
6. **Time the heat by thickness, then confirm it.** Start a strip or radiant heater at 25 to
   40 s per mm (fact `plastic-strip-time`), and heat both sides from 3 mm (0.12 in) (fact
   `plastic-both-sides`); oven 3 min per mm (fact `plastic-oven-time`). For 1/8 in (3.2 mm): about
   80 to 130 s, or 10 min (computed). Heat evenly through the wall.
7. **Set radius, heated zone and legs together:** inside radius at least 2 to 3t, heated zone at
   least 5t, legs at least 20t or heat the whole piece (fact `plastic-hot-geometry`). A wider zone
   gives a larger radius; for a tighter one, heat a narrow band on the inside face.
8. **Overbend, clamp until cool, release cold.** The angle opens as it cools: find the overbend by
   trial, and hold the bend in a jig, out of drafts, to about 40 °C (104 °F) (fact
   `plastic-release-40`). Set the stop at target plus overbend and shim the stop, not the part;
   clamp outside the heated zone with felt or PTFE faces; form on wood or felt, not bare metal;
   coat a contact heater with PTFE; log every shim.
9. **Test each lot's heat reversion before the trials.** Extrusion orientation comes back above
   the glass transition, and annealing doesn't remove it (fact `plastic-memory`): a strip heated
   at the bend shortens and bows, and an asymmetric profile twists. Run EN 479 on each lot (fact
   `plastic-en479`), so a high-reversion lot isn't blamed on the process. Mark extrusion direction.
10. **Read stress whitening as modifier cavitation, not a crack.** The white band in
    impact-modified PVC is burst rubber particles; crazing barely contributes, and compounds that
    whitened less were less tough (fact `plastic-whitening`). Look at 10× for a crack or craze,
    and judge a whitened bend by impact against controls. On unmodified PVC a craze starts a
    crack. Deburr sawn edges.
11. **Plan the bend test before the first strip.**
    - **Variables:** lot, grade, thickness, cold or hot, sheet temperature across the band, heat
      time, radius block (2t, 3t, 5t), release temperature, cooling, strip temperature, edge
      finish, direction. Screen with a two-level fractional design; confirm with a larger run.
    - **Conditioning and counts:** coupons by ASTM D618, strips at a recorded temperature. As shop
      practice, not a standard: 5 strips per combination to screen, about 30 to confirm, 5 unbent
      controls per lot.
    - **Measure:** angle on both legs by digital protractor at release, 1 h, 24 h and 7 days;
      radius by gauge on a cut section; length between marks; bow and twist.
    - **Pass and fail,** agreed with the customer: no crack or craze at 10× at 24 h or after a
      cold impact check; whitening none on unmodified PVC, rated on a photo scale on modified PVC
      and accepted only when impact matches controls; angle in tolerance at 24 h and stable at
      7 days; radius, length and bow in tolerance.
12. **Use each ASTM method for what it shows.** D1784: the compound class. D790: flexural
    coupons, as received against heated and cooled, along and across extrusion, valid only to
    5 % fiber strain (fact `plastic-d790-strain`). D256: notched Izod, with failure type. D4226:
    flat sections only (fact `plastic-d4226-flat`): test the legs against controls, and call a
    drop test on bent parts a shop test. Take counts from the current editions.
13. **HDPE:** cold curve at 50t or more. Oven times disagree by about 2× (facts
    `plastic-oven-time`, `plastic-hdpe-time`): measure the core. Natural HDPE turns clear when
    hot enough, and it shrinks and moves with heat far more than PVC.
14. **UHMW-PE:** form above its melt point, near 300 °F (149 °C), and keep it fastened until cool
    (fact `plastic-uhmw-form`). Use wood forms, which draw less heat, and cool thick parts slowly.
15. **Polyurethane:** cast urethane can't be reshaped by heat (fact `plastic-cast-pu`); it bends
    only elastically, held by clamps or fasteners. TPU remelts, but no maker publishes a hot-bend
    figure: ask the grade's maker, and test.
16. **Polycarbonate:** cold curve at the maker's radius, 100t uncoated, more for coated grades
    (fact `plastic-pc-cold`). Brake-bend only thin, non-flame-retardant sheet (fact
    `plastic-pc-brake`), overbent, with notch-free edges, and let it relax a day or two. Dry
    thick sheet before hot bending, or it bubbles.

## Mistakes

- **Steel rules on plastic.** A steel R/t or springback formula fails: plastic creeps back.
- **A cold-curve limit read as a cold-bend radius.** 250t is for a strip held curved.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Compound | No cell class or grade on the certificate | `GAP` | Ask the supplier |
| Cold radius | A held curve under the maker's strain limit | `BLOCKER` | Larger radius, or hot bend |
| Hot temperature | Only a heater set point, or a sheet outside the band | `BLOCKER` | Measure the surface |
| Bend geometry | Radius, heated zone or legs under the maker's minimum | `GAP` | Change the block, or heat the piece |
| Heat reversion | No EN 479 result for the lot under trial | `GAP` | Test three specimens per lot |
| Test plan | No controls, one angle reading, or no pass and fail | `GAP` | Add them first |
| Whitening | Accepted or rejected by eye alone | `DRIFT` | Inspect at 10×; compare impact |

## Why

### Strain, not a remembered radius

- **The advice:** size a cold curve from the maker's tolerable strain.
- **The reason:** stress peaks at forming and relaxes slowly; PVC-U's limit is so low that tank
  builders allow almost no cold bending.
- **What others do, and why:** makers quote 200t to 500t, by grade and how long it's held.
- **What it costs:** large radii, or a hot bend.
- **When to choose differently:** a supplier's tested figure for its own profile.

### The surface temperature, in the band

- **The advice:** hot-bend at a measured 110 to 140 °C.
- **The reason:** too cold leaves a stressed, fragile bend; too hot discolors and fumes.
- **What it costs:** a thermometer and the time to use it.
- **When to choose differently:** the grade's maker gives another band.

### Reversion first, whitening by impact

- **The advice:** run EN 479 per lot; judge whitening at 10× and by impact.
- **The reason:** frozen orientation sets shrink and twist; whitening is the toughener working.
- **What others do, and why:** some reject any white mark, for looks.
- **What it costs:** an oven hour, a photo scale and impact tests.
- **When to choose differently:** pressed sheet, nearly isotropic; a visible face, where looks
  govern.

## Facts

Values from makers' guides, standards pages and papers, named above by ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `plastic-strain-limit` | Strain (%) = 50·s/r; tolerable: PVC-U 0.20 %, CPVC 0.10 %, PE-HD 1.00 % | [Simona](https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Technische_Informationen/technical.Handbook_SIMONA_Plastics.pdf) | "Tolerable surface-layer strain" | 2026-12-09 | 2027-12-09 |
| `plastic-pipe-cold` | PVC pipe at 32 °F (0 °C) keeps 70 to 90 % of its 73 °F (23 °C) impact strength | [Uni-Bell](https://www.uni-bell.org/portals/0/ResourceFile/cold-weather-no-practical-effect-on-pvc-pipe-installation-and-use.pdf) | "the pipe still maintains 70% to 90% of its strength at 73°F" | 2026-12-09 | 2027-12-09 |
| `plastic-hcl` | Overheated PVC | [Geon](https://www.geon.com/hubfs/Content/BC_Building-and-Construction/PG_Processing-Guide/PG0019BC_GEON-Pvc-Molding-Formulations-Injection-Guide.pdf) | "generating gaseous hydrogen chloride" | 2026-12-28 | 2027-12-28 |
| `plastic-pvc-hot-band` | PVC-U sheet bends at 120 to 140 °C, never at or below 90 °C; above 180 °C it discolors, then degrades | [Kömmerling](https://www.komasheets.com/cms16/files/Koemmerling-PVC-U-sheets-in-use-brochure-24211700600826-web.pdf) | "must not be formed at and below the softening temperature" | 2026-12-09 | 2027-12-09 |
| `plastic-hot-geometry` | Hot bend radius at least 2 to 3t; heated zone at least 5t; legs of 20t don't warp | [Kömmerling](https://www.komasheets.com/cms16/files/Koemmerling-PVC-U-sheets-in-use-brochure-24211700600826-web.pdf) | "The heated zone should have a width of at least five times the thickness of the sheet." | 2026-12-09 | 2027-12-09 |
| `plastic-oven-time` | Oven: PVC-U 110 to 140 °C, 3 min/mm; PE-HD 125 to 150 °C, 6 min/mm; PVC-U elongation lowest at 135 °C | [Simona](https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Verarbeitungshinweise/work.info_Thermoforming__Hot-Forming__Bending.pdf) | "The elongation at break of PVC-U has a minimum at 135 °C." | 2026-12-09 | 2027-12-09 |
| `plastic-release-40` | Slow cooling and release at about 40 °C (104 °F) minimize distortion | [Simona](https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Verarbeitungshinweise/work.info_Thermoforming__Hot-Forming__Bending.pdf) | "low demoulding temperature (40 °C)" | 2026-12-09 | 2027-12-09 |
| `plastic-strip-time` | PVC: 25 s per mm for solid sheet in a vacuum former; 30 to 40 s for foam-core sheet at a bend. None found for solid sheet at a bend | [Simona](https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Verarbeitungshinweise/work.info_Thermoforming__Hot-Forming__Bending.pdf), [Palboard](https://www.emplastic.com/docs/default-source/em-documents/em-plastic-site-documents/palboard_fabrication_guide.pdf) | Checked by hand, 2026-12-26: “the time for PVC is approx. 25 sec.” and “30 to 40 seconds per millimeter of thickness” | 2026-12-26 | 2027-12-26 |
| `plastic-both-sides` | Heat PVC sheet from both sides from 3 mm; Palram's clear sheet above 3 mm, at 95 to 105 °C | [Kömmerling](https://www.komasheets.com/cms16/files/Koemmerling-PVC-U-sheets-in-use-brochure-24211700600826-web.pdf), [Palclear's guide](https://www.palram.com/us/product/palclear/) | Checked by hand, 2026-12-26: “sheets 3 mm thick and more be heated on both sides” | 2026-12-26 | 2027-12-26 |
| `plastic-memory` | Extrusion orientation recovers above the glass transition; annealing can't remove it | [Simona](https://www.simona.de/fileadmin/user_upload/Medien/Mediacenter/Technische_Informationen/technical.Handbook_SIMONA_Plastics.pdf) | "it is not possible to eliminate orientations by conventional annealing" | 2026-12-09 | 2027-12-09 |
| `plastic-en479` | EN 479:2018 heat reversion of PVC-U profile: 1 h at 100 °C (212 °F), three specimens of 250 mm or more | [SIST preview](https://preview.sist.si/sist-preview/61636/9532b68fd2624b72ba22878c9b17236f/SIST-EN-479-2018.pdf) | "maintained in an oven at 100 °C for 1 h" | 2026-12-09 | 2027-12-09 |
| `plastic-whitening` | Whitening in rubber-modified PVC is cavities in burst rubber particles; less whitening, lower impact | [Breuer et al., 1977](https://doi.org/10.1080/00222347708212908) | "crazing did not significantly contribute to either volume dilation or stress-whitening" | 2026-12-09 | 2027-12-09 |
| `plastic-d790-strain` | ASTM D790-25 flexural stress is valid to 5 % outer fiber strain | [ASTM](https://store.astm.org/standards/d790) | "only up to a maximum fiber strain of 5 %" | 2026-12-09 | 2027-12-09 |
| `plastic-d4226-flat` | ASTM D4226-25 impact results hold only for the flat section tested; Procedure B finds brittle failure | [ASTM](https://store.astm.org/d4226-25.html) | "relevant only to the flat section that has been tested" | 2026-12-09 | 2027-12-09 |
| `plastic-hdpe-time` | HDPE thermoforms at 285 to 300 °F (141 to 149 °C), about 10 min per 1/8 in (3.2 mm) | [Röchling](https://www.roechling.com/fileadmin/downloads/Roechling_Industrial/Brochures/EN/Polystone/Rochling_Polystone_G_and_P.pdf) | "Typical heat time is 10 minutes per 1/8" | 2026-12-09 | 2027-12-09 |
| `plastic-uhmw-form` | UHMW-PE bends or folds above its melt point, at 300 °F (149 °C), held until cool | [Emco](https://www.emcoplastics.com/uhmw-faqs/) | "it must be fastened in the bent or folded position until cooled" | 2026-12-24 | 2027-12-24 |
| `plastic-cast-pu` | Cast (thermoset) urethane can't be remelted or reshaped once cured | [Gallagher](https://gallaghercorp.com/white-papers/thermoplastic-urethane/) | "Once hardened, thermoset urethanes cannot be melted and reformed." | 2026-12-09 | 2027-12-09 |
| `plastic-pc-cold` | Uncoated PC sheet cold curves to 100t; hot line bending at 155 to 165 °C (311 to 329 °F) | [Polyvantis](https://www.polyvantis.com/files/polyvantis-content/dokumente/LEXAN%E2%84%A2%20SHEET%20%28technical%20guides%29/LEXAN%E2%84%A2%20Sheet%20-%20Processing%2C%20Forming%20and%20Fabricating%20Guide%202025.pdf) | "the minimum radii is 100 times sheet thickness" | 2026-12-09 | 2027-12-09 |
| `plastic-pc-brake` | PC sheet to 0.177 in (4.5 mm) brake bends to 90°; thicker or flame-retardant sheet is strip heated | [Plaskolite](https://plaskolite.com/docs/default-source/fab/fab015%5Ftuf%5Fen.pdf) | "can be brake bent up to 90° angles" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Makers' guides and Uni-Bell, each linked under Facts | Limits, temperatures, times, geometry | Copyright of each; own words, short quotes |
| Breuer, Haaf and Stabenow (1977), abstract | Stress whitening | Copyright the publisher; short quote |
| [ASTM](https://store.astm.org/) D618, D790, D1784, D4216, D256, D4226 | What each method covers | Copyright ASTM; free pages, short quotes |
| EN 479:2018, the free preview under Facts | Heat reversion | Copyright CEN; own words, short quote |
