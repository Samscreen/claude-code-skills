# Wire welding

Read this for welding round wire of about 0.030 to 0.250 in (0.76 to 6.35 mm) to steel up to
3/16 in (4.8 mm), mostly by GTAW: joint design, settings, filler, spring wire, 304 and stainless
care, pull and peel tests, and which code to name.

It covers the wire joint. Codes for plate, preheat on plate and fatigue rules are the
`welding-procedures` module, named here by fact ID; wire grades and their strength,
`spring-wire`; screen hooks and deck tension, `screen-media`; tool steel and thick plate,
`tool-steel-and-thick-plate-welding`.

## Rules

1. **Prove the joint by test, not by a throat table.** A wire on a plate makes a flare-bevel
   groove, and AISC gives no effective throat when the radius is under 3/8 in (10 mm) (fact
   `wirew-aisc-flare-small-radius`); every wire here is smaller. Choose a fillet along the wire,
   a plug through a close-fitting drilled hole, or an edge joint. A wire through a hole isn't a
   code plug weld: qualify it as its own joint.
2. **Aim the arc at the plate and let the puddle wash onto the wire.** The wire is the thin
   member and melts first. Set current for the plate, keep the arc short, travel straight, and
   clamp copper or aluminum chill bars behind the joint. Tack both ends,
   then weld from the middle out. Fill to the wire's tangent line, not over its crown.
3. **Size the tungsten to the current, and pulse to narrow the arc.** Use Miller's ranges
   (fact `wirew-tungsten-ranges`) with 2% lanthanated or ceriated tungsten, ground lengthwise
   to a point. Start pulse at the maker's background setting (fact `wirew-pulse-background`); a
   higher pulse rate stiffens the arc so it jumps to the wire's crown less. Shield with 100%
   argon. Every published current table is by sheet thickness, so record each wire size's
   settings on a PQR.
4. **Add filler that matches the pair; never 308 on carbon steel.** Low-carbon wire to A36 or
   A1011 takes ER70S-2 (fact `wirew-er70s2`), or ER70S-6 on slightly dirty steel; 304 to 304
   takes ER308L; 304 to carbon steel takes ER309L (facts `wirew-309l-dissimilar`,
   `wirew-never-308`). Use a rod no thicker than the wire as a start.
5. **Weld without filler only where the joint supplies the metal and the chemistry allows.**
   An edge joint, or a wire fused into a close hole, can go autogenous in like metals; Lincoln
   joins light-gauge stainless by fusing the joint edges. Carbon steel without rod loses the
   deoxidizers and can go porous. 304 to carbon steel never goes autogenous: the diluted zone
   cracks, so add ER309L.
6. **Never weld spring wire where it flexes,** as `screen-media` says of tensioned screen wire.
   A227, A228 and A229 harden beside the weld (fact `wirew-twi-haz-hardens`), and a band beyond
   it loses its temper. The anneal that cures the martensite (fact `wirew-strecker-anneal`)
   removes the temper too, so no heat treatment saves both. Spring makers weld only where no
   load acts (fact `wirew-spring-no-load`).
7. **Retain spring wire mechanically instead.** Fold, hook, clamp strip, bolted bar or crimp.
   Resistance, capacitor-discharge, micro-TIG and laser welding only shrink the zone; laser
   still makes martensite (fact `wirew-laser-martensite`). Where a design needs a weld, use
   low-carbon or 304 wire.
8. **If spring wire must be welded, keep it off the load path and test it.** Weld clean, with
   low-hydrogen GTAW and ER309L, preheat by fact `wirew-austenitic-preheat` (a ferritic filler
   needs fact `wirew-high-c-preheat`), cool slowly, keep the weld away from bends, and pass a
   pull test and a hardness traverse.
9. **Treat welded 304 spring wire as annealed wire.** It forms no martensite, but its heat-
   affected zone loses the drawn strength (fact `wirew-cold-work-lost`): size the joint on
   annealed 304's specified strength.
10. **Protect stainless from heat, carbon and iron.** Use L grades where corrosion matters (fact
    `wirew-sensitization`), low heat and stringers. Back-purge with argon when the weld
    penetrates or the back glows, or the back sugars. Remove heat tint by pickling or
    electrocleaning; grind only with clean stainless or alumina media. Degrease first, keep
    carbon-steel brushes, grit and tables off it, and keep copper bars from melting into it
    (fact `wirew-copper-bar-stainless`).
11. **Pull or peel every new joint to failure.** Pass when the wire breaks outside the weld, or
    at a load set from the part's service load. Macroetch trial joints for fusion into the
    wire's underside. Peel-test standards written for spot welds in sheet don't fit a wire.
12. **Name the code that fits the wire joint.** With none named, qualify to AWS B2.1, whose
    special test coupon can copy the real joint; it lists base metals, and an unlisted one needs
    its own test (fact `wirew-b21-unlisted`). Use D14.0 when the customer's machine
    specification calls it (fact `weld-d14-replaces`), testing the real joint. D1.3 covers the
    sheet side only (fact `wirew-d13-scope`), and D9.1 non-load-bearing sheet work.

## Mistakes

- **A "small tack" to hold spring wire or cloth.** It cracks beside the tack where the wire
  works; assistants suggest it often. Fold or clamp it.
- **ER308L on 304 to mild steel.** Diluted by carbon steel, it cracks. Use ER309L.
- **Annealing a welded spring wire "to fix it".** The martensite goes and so does the spring.
- **Stitch-welding a wire on a vibrating part.** Each end starts a crack (fact
  `weld-fatigue-grade`); keep welds continuous there.
- **Citing D1.1 for the wire joint.** Round wire isn't a D1.1 member, and GTAW isn't
  prequalified there.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Weld on spring wire | Arc weld or tack on A227, A228 or A229 in the working span | `BLOCKER` | Mechanical retention, or move the weld off the load path |
| Dissimilar filler | 308, 308L or no filler on 304 to carbon steel | `BLOCKER` | ER309L |
| Joint strength | Strength from a fillet or flare table, no pull test | `GAP` | Pull or peel test to failure, with macroetch |
| Code | No code named, or D1.1 for the wire joint | `GAP` | B2.1, or D14.0 where the customer's specification calls it |
| Settings | No recorded current and tungsten per wire size | `DRIFT` | Record each on the PQR |
| Stainless finish | Heat tint left, sugared back, or grit-blasted weld | `GAP` | Back purge; pickle or electroclean |
| Contamination | Carbon-steel brushes or tables on 304 | `DRIFT` | Separate stainless tools |

## Why

### Don't weld spring wire where it flexes

- **The advice:** keep welds off spring wire's working span; hold it by folding or clamping.
- **The reason:** high-carbon wire hardens to martensite beside the weld, and a softened band
  lies beyond it. Hard sits next to soft where the wire bends, and a weld toe adds a notch. The
  anneal that removes martensite also removes temper. Preheat isn't what softens the wire; the
  weld's peak heat is. One spring maker found even a brazed joint hardened and broke easily.
- **What others do, and why:** wire butt-welders anneal the joint and accept the lost temper;
  screen makers spot-weld only the sheet shroud.
- **What it costs:** forming or clamping parts, and design time.
- **When to choose differently:** a joint that carries no load, qualified by pull test and
  hardness traverse; or a wire changed to low-carbon or 304.

### ER309L for stainless to carbon steel

- **The advice:** use ER309L for 304 to carbon steel, never 308 or no filler.
- **The reason:** carbon steel dilutes the weld. 308 drops below the alloy content that keeps
  it crack-free, and an autogenous weld has no margin at all; 309L's extra alloy absorbs it.
- **What others do, and why:** some shops use 312 for its higher ferrite, which resists
  cracking but is avoided in hot service.
- **What it costs:** a third filler on the rack.
- **When to choose differently:** 304 to 304 takes ER308L.

### Test the joint, and name B2.1 when no code is given

- **The advice:** qualify the wire joint by a special coupon that copies it, and pull it.
- **The reason:** no code gives a throat for a weld on wire this small, and no code
  prequalifies wire to plate. D1.3 covers sheet to sheet or to structural members; a wire is
  neither. Only a test of the real joint shows its strength.
- **What others do, and why:** machinery builders under D14.0 prove a joint by prototype test,
  for the same reason.
- **What it costs:** test pieces, a pull rig and a macroetch per wire size.
- **When to choose differently:** follow a code the customer names, with the Engineer's
  approval for the wire joint.

## Facts

Limits, settings and scopes, each named elsewhere in this module by its ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wirew-aisc-flare-small-radius` | AISC 360-16 Table J2.2 gives no flare-bevel throat for a radius under 3/8 in (10 mm) | [AISC 360-16](https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf) | "use only reinforcing fillet weld on filled flush joint" | 2026-12-09 | 2027-12-09 |
| `wirew-tungsten-ranges` | DCEN in argon: 0.020 in (0.5 mm) 5-20 A; 0.040 in (1 mm) 15-80 A; 1/16 in (1.6 mm) 70-150 A; 3/32 in (2.4 mm) 150-250 A; argon 10-25 cfh (4.7-11.8 L/min) | [Miller OM-270536](https://contenthub.itwwelding.com/api/public/content/miller-electric-mfg-llc%2Fowners-manual%2F4f5530-o270536h_mil.pdf?v=271e1058) | "Typical argon shielding gas flow rates are 10 to 25 CFH" | 2026-12-09 | 2027-12-09 |
| `wirew-pulse-background` | Miller starts pulsed TIG background at 25-40% of peak | [Miller](https://www.millerwelds.com/en-us/resources/knowledge-hub/tig-welding/how-to/understanding-tig-pulse-settings-with-ron-covell) | "A good starting place is between 25% and 40%." | 2026-12-09 | 2027-12-09 |
| `wirew-er70s2` | ER70S-2 is triple deoxidized for sound welds on mild steel | [Lincoln Electric](https://www.lincolnelectric.com/en/products/lincolner70s2_gtaw) | "Produces x-ray quality welds over most surface conditions." | 2026-12-09 | 2027-12-09 |
| `wirew-309l-dissimilar` | 309L is the usual filler for 304L to mild steel | [Hobart](https://www.hobartbrothers.com/resources/technical-articles/how-to-weld-stainless-steel/) | "the most commonly recommended filler metal is 309L" | 2026-12-09 | 2027-12-09 |
| `wirew-never-308` | 308 must not join austenitic stainless to carbon steel | [Hobart](https://www.hobartbrothers.com/resources/technical-guides/stainless-steel-technical-guide/dissimilar-metal-welding-a-few-guidelines/) | "Never use 308 to join austenitic stainless steel to plain carbon or low alloy steel." | 2026-12-09 | 2027-12-09 |
| `wirew-twi-haz-hardens` | The HAZ of high-carbon steel hardens and risks hydrogen cracks | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/weldability-of-materials-carbon-manganese-and-low-alloy-steels-019) | "the HAZ immediately adjacent to the weld hardens on welding" | 2026-12-09 | 2027-12-09 |
| `wirew-high-c-preheat` | Steel over about 0.45% C: preheat 500-800 °F (260-427 °C) | [Lincoln C7.710](https://ch-delivery.lincolnelectric.com/api/public/content/cb1103a79670484faf333bbd9245f540?v=b3134a14) | "Highly hardenable and crack sensitive in all sizes and shapes." | 2026-12-09 | 2027-12-09 |
| `wirew-austenitic-preheat` | With austenitic filler, steel over 0.4% C needs at least 150 °C (300 °F) | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-prevention-and-best-practice-046) | "above 0.4%C a minimum temperature of 150°C will be needed" | 2026-12-09 | 2027-12-09 |
| `wirew-strecker-anneal` | Butt welds in hardenable wire are annealed at 650-750 °C (1,200-1,380 °F) | [Strecker](https://www.streckerusa.com/us/products-procedures-annealing) | "Typical temperatures for this are 650 °C - 750 °C" | 2026-12-09 | 2027-12-09 |
| `wirew-spring-no-load` | A spring maker welds spring steel only where no load acts | [Tokai Spring](https://www.tokaibane.com/en/topic/10785) | "perform the welding only on the part where no load is generated" | 2026-12-09 | 2027-12-09 |
| `wirew-laser-martensite` | Fast-cooled laser welds in steel over 0.12% C are fully martensitic | [TWI](https://www.twi-global.com/technical-knowledge/published-papers/a-review-of-the-development-and-application-of-laser-and-laser-arc-hybrid-welding-in-european-shipbuilding) | "when rapidly cooled, is fully martensitic" | 2026-12-09 | 2027-12-09 |
| `wirew-cold-work-lost` | Cold-worked austenitic stainless loses its drawn strength when welded | [IMOA](https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf) | "a cold worked material does not retain its strength upon annealing or welding" | 2026-12-09 | 2027-12-09 |
| `wirew-sensitization` | 304 HAZ sensitizes at 600-900 °C (1,110-1,650 °F) in as little as 50 s | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/welding-of-austenitic-stainless-steel-part-2-104/) | "times that may be as short as 50 seconds" | 2026-12-09 | 2027-12-09 |
| `wirew-copper-bar-stainless` | Copper rubbed onto stainless and melted can crack it | [IMOA](https://www.imoa.info/download_files/stainless-steel/Austenitics_fabrication.pdf) | "can cause cracking by liquid metal embrittlement if melted" | 2026-12-09 | 2027-12-09 |
| `wirew-b21-unlisted` | AWS B2.1/B2.1M:2026 qualifies GTAW; unlisted materials need their own test | [AWS B2.1 preview](https://pubs.aws.org/Download_PDFS/B2.1-B2.1M-2026-Final%20Print_PV.pdf) | "Materials not listed require separate qualification." | 2026-12-09 | 2027-12-09 |
| `wirew-d13-scope` | AWS D1.3/D1.3M:2025 covers sheet 3/16 in (5 mm) and under, welded to sheet or structural members | [AWS D1.3 preview](https://pubs.aws.org/Download_PDFS/D1.3-D1.3M-2025-PV.pdf) | "equal to or less than 3/16 in [5 mm] in nominal thickness" | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [AWS](https://www.aws.org/) previews of B2.1:2026, D1.3:2025 and D9.1:2026; [AISC](https://www.aisc.org/) 360-16 | Code scopes, flare throat | Copyright each; short quotes, the rest in our own words |
| [Miller](https://www.millerwelds.com/), [Lincoln Electric](https://www.lincolnelectric.com/) and [Hobart](https://www.hobartbrothers.com/) guides, manuals and product pages | Tungsten, current, pulse, chill bars, filler, autogenous stainless | Each maker's copyright; short quotes, values with a link |
| [TWI](https://www.twi-global.com/) Job Knowledge and papers | Hardening, preheat, sensitization, laser welds | Copyright TWI; short quotes |
| [IMOA](https://www.imoa.info/) and [SSINA](https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf) guides | Cold work, copper, heat tint, tools | Copyright each; short quotes |
| [Strecker](https://www.streckerusa.com/), [Tokai Spring](https://www.tokaibane.com/), [Fusehatsu](https://www.fusehatsu.co.jp/com_info/fusehatsu/about-spring/Welding-of-spring-products-and-materials.html), [Amada Weld Tech](https://amadaweldtech.com/product-category/micro-tig-welding/) | Wire anneal, spring makers' advice, micro-TIG | Each maker's copyright; short quotes |
