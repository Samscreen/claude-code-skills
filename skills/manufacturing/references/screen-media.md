# Screen media

Read this for specifying and making screening media for vibrating screens: woven wire cloth and
its wire, weaves, open area, self-cleaning and piano-wire screens, perforated plate, hooks, deck
tension, rubber and polyurethane panels, and paired field trials of media.

It covers aggregate, mining and recycling screens: the drawing and purchase order, the hook
against the deck, and proof that one media outlasts another. The `structural-and-wear-plate`
module chooses plate grades, `welding-procedures` writes the hook strip's weld procedure, and
`plate-and-sheet-forming` bends a hook in plate or sheet. A hook bent in wire follows
`spring-wire`; a sheet shroud bent on a folder, `sheet-metal-forming`.

## Rules

1. **Call woven cloth out by opening, wire diameter, wire specification, weave, and the cloth
   standard with its edition.** In the US that's ASTM E2016 (fact `screen-e2016-current`), with
   a clear opening called "space cloth" or a count called "mesh". For metric customers, give
   aperture, wire, material, then weave (fact `screen-iso4783-order`), and cite ISO 9044 for
   woven cloth (fact `screen-iso9044-scope`) or ISO 14315 for coarser pre-crimped screens (fact
   `screen-iso14315-current`). Write decimals, never a wire gauge.
2. **Name the wire by specification and condition, never "high carbon" alone.** Plain
   high-carbon wire comes under ASTM A510, a general specification, so the order gives the grade
   and a minimum tensile; order and drawing outrank A510 (fact `screen-a510-precedence`).
   Oil-tempered wire is A229 with its class (fact `screen-a229-classes`), music wire A228,
   stainless weaving wire A478 with its type. Write "SAE 1065 (UNS G10650)", not "AISI 1065".
   Ask what a proprietary wire is certified to. E2016 tolerances wire before weaving: check the
   coil or mill certificate, not the cloth.
3. **State open area and weight as reference values.** Square mesh: 100 w²/(w + d)², opening
   w, wire d; rectangular: 100 w₁w₂/((w₁ + d₁)(w₂ + d₂)); harp and wedge wire:
   100 w/(w + d). Perforated plate, hole D on centers C: 90.69 (D/C)² for 60° staggered round,
   78.54 (D/C)² straight-line round, 100 (S/C)² for square holes of side S. Carbon-steel cloth
   weighs about 12.7 d²/(w + d) kg/m², sizes in mm. Example: a 1.000 in (25.4 mm) opening with
   0.250 in (6.35 mm) wire gives 64 % and 16.1 kg/m² (3.3 lb/ft²):

   ```text
   WOVEN WIRE CLOTH PER ASTM E2016-22, 1.000 IN SQUARE OPENING (SPACE CLOTH)
   X 0.250 IN DIA WIRE, DOUBLE CRIMP. WIRE: OIL TEMPERED PER ASTM A229/A229M-24
   CLASS I. OPEN AREA 64% REF. WT 3.3 LB/FT2 REF. MILL TEST REPORT REQUIRED.
   ```

4. **Choose the weave from the wire's size against the opening, and the feed.** Double crimp
   for heavy wire on its opening; lock crimp for light to medium wire; intermediate crimp for
   light wire on large openings; flat top for abrasive feed, marked "flat side up"; slotted or
   triple-shute cloth for wet feed, with the slot direction stated against the hooks.
5. **Specify self-cleaning and piano-wire screens fully, since no standard does.** Give the
   opening and its definition (inscribed circle for wavy wire, clear gap for straight), wire
   and specification, type (diamond, triangle, zig-zag, straight), strip material and hardness,
   and each strip dimensioned from the panel centerline, so it lands on a support bar.
6. **Draw perforated plate with hole, pattern, pitch, orientation, flow direction, margins,
   crown and the burr or torch side.** ISO 7805 sets punched patterns and pitch ratios, ISO 7806
   their code. Keep hole and bar at least the plate's thickness (facts `screen-ipa-min-hole`,
   `screen-plasma-hole-ratio`), and state the crown at the centerline or its default (fact
   `screen-ipa-crown`). A plasma hole is wider on the torch side: say which face goes up.
7. **Draw a tensioned section to its deck.** Side-tension sections are ordered over the outside
   of the hooks, end-tension over the inside. Side-tension hooks open at about 45°, end-tension
   hooks have parallel legs or a 180° U. Get the machine's make, model, deck and rail style, and
   leave the maker's clearance between hook and side plate.
8. **Make the hook to suit the media, and never arc-weld across tensioned high-carbon wire.**
   Cloth takes a folded sheet shroud spot-welded at its edge (facts `screen-hook-type-a`,
   `screen-shroud-wire`), and fine wire a double fold that can't cut it. Makers anneal
   or induction-heat the edge of heavy wire, about 5/16 in and up, before bending it, which gives
   up the temper at the hook: leave that to them, and bend lighter wire cold, by `spring-wire`. Light perforated plate takes a formed hook,
   heavy plate a welded mild-steel hook strip.
9. **Weld a hook strip continuously, and keep the weld toe off the holes.** Stitch-weld ends are
   a far weaker fatigue detail (fact `screen-weld-category`), and a cut hole near a weld toe
   lowers its class again.
10. **Tension evenly, then retension.** A loose section whips and breaks wires (fact
    `screen-uniform-tension`); overtension levers and snaps hooks. Fit every rail bolt at the
    maker's spacing (fact `screen-rail-bolt-spacing`), tighten from the center out on both sides
    at once, use plain bolts rather than spring-loaded ones on heavy media, and recheck after the
    first day (fact `screen-retension-day`). Ship these steps with every section.
11. **Weigh rubber and polyurethane panels by cost per ton, not price.** They last longer and
    plug less, but a thicker panel needs a larger opening for the same cut (fact
    `screen-thick-panel-aperture`), and modular panels need a deck built for them.
12. **Prove media in a paired field trial.** Same screen and feed, test and control side by side
    in one zone and swapped at change-out, end of life agreed first, tons from the belt scale,
    hours from the meter, wear at marked points, then a paired t-test and cost per ton. Keep the
    protocol, gauge calibration and raw sheets as ISO 9001 asks (fact `iso9001-2026`). Measure
    on a locked-out deck (fact `screen-mine-lockout`), after the mine's site hazard training.

## Mistakes

- **"Wire cloth, 1 in, 1/4 in wire, high carbon".** Two suppliers ship different cloth to it.
- **A plate shop's fillet weld on wire.** Screen wire runs 0.5 to 1 % carbon: an arc weld
  leaves hard martensite beside a softened band, and the anneal that cures it removes the spring
  temper. Assistants suggest a "small tack" to
  hold cloth in a hook; makers fold it.
- **Bending a hook in thick AR plate.** The minimum bend radius exceeds the hook. Weld a
  mild-steel strip.
- **Blaming the hook for a deck fault.** Worn rails, missing bolts and worn crown rubber break
  most hooks.
- **"Lasted three times longer".** Without tons, positions, feed and end of life, nobody can
  repeat or trust it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Cloth callout | Each of rule 1's items | `GAP` per missing item | Rewrite by rule 1 |
| Wire grade | "High carbon" with no specification, class or tensile | `GAP` | Rewrite by rule 2 |
| Gauge for wire | A gauge where a diameter belongs | `DRIFT` | Decimal inch and mm |
| Hole against thickness | Hole or bar smaller than plate thickness | `BLOCKER` | Thinner plate or larger hole |
| Section size | No hook reference, hook angle or crown | `GAP` | Take from the machine's data |
| Arc weld on wire | A weld on high-carbon wire in the span | `BLOCKER` | Shroud or fold |
| Hook strip weld | Stitch weld, or toe beside a hole | `GAP` | Continuous fillet, blank margin |
| Install sheet | Section shipped with no tensioning steps | `DRIFT` | Add rule 10's steps |
| Trial report | Life in days, no tons, positions or end of life | `GAP` | Restate by rule 12 |

## Why

### Fold the hook; don't weld the wire

- **The advice:** shroud or fold cloth into its hook; leave heavy wire's heated hooks to the maker.
- **The reason:** screen wire's carbon equivalent needs high preheat and slow cooling to weld,
  and even then the weld's heat leaves hard martensite beside a band softened past its temper;
  annealing the martensite away takes the temper with it. That edge is where the wire cracks,
  and where vibration stresses it most.
- **What others do, and why:** makers spot-weld only the sheet, at the hook's edge.
- **What it costs:** sheet stock.
- **When to choose differently:** a weld qualified by test, macroetch and hook pull, kept out of
  the span, by the `welding-procedures` module.

### Continuous hook-strip welds

- **The advice:** run the fillet the strip's full length.
- **The reason:** a deck passes millions of cycles a week, so a weld must sit below its fatigue
  threshold. A clamped hook sees a small range; a worn or loose rail adds bending, and only a
  continuous weld keeps margin then.
- **What others do, and why:** structural codes bar intermittent fillets under cyclic load.
- **What it costs:** more heat.
- **When to choose differently:** a bolt-down panel with no hook.

### Even tension

- **The advice:** every bolt, center out, plain bolts, recheck after a day.
- **The reason:** a loose section lifts off its supports and flexes at crown bars and hook until
  wires fatigue; an over-tight one bends the hook strip as the rail levers it.
- **What others do, and why:** machine makers give general torque charts and "drum tight", not
  a tension, so sequence and recheck carry the load.
- **What it costs:** a second visit.
- **When to choose differently:** use the machine maker's figure where its manual gives one.

### Paired trials

- **The advice:** pair by position, measure per ton, fix end of life first.
- **The reason:** wear varies along a deck and with feed, so an unpaired result measures the
  feed. Days hide throughput; cost per ton counts change-outs and lost production.
- **What others do, and why:** makers publish multiples without conditions; tons, points and
  statistics outweigh them.
- **What it costs:** weeks of site visits, samples and calibrated gauges.
- **When to choose differently:** a quick check on one screen, labeled as such.

## Facts

Each named above by its ID. Checked 2026-12-07.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `screen-e2016-current` | ASTM E2016-22 is the current US wire cloth standard | [ASTM](https://store.astm.org/e2016-22.html) | "the only Standard that covers wire cloth as specified and manufactured according to mesh count" | 2026-12-07 | 2027-12-07 |
| `screen-iso4783-order` | ISO 4783-2: woven cloth 16 to 0.02 mm (0.63 to 0.0008 in), designated aperture, wire, material, weave | [ISO](https://www.iso.org/standard/10763.html) | "Applies to aperture sizes from 16 mm to 0.02 mm." | 2026-12-07 | 2027-12-07 |
| `screen-iso9044-scope` | ISO 9044:2016: square-aperture woven cloth, not pre-crimped screens; under review | [ISO](https://www.iso.org/standard/62411.html) | "It applies to industrial woven wire cloth with square apertures" | 2026-12-07 | 2027-06-07 |
| `screen-iso14315-current` | ISO 14315:1997, industrial wire screens, confirmed 2022 | [ISO](https://www.iso.org/standard/23703.html) | "last reviewed and confirmed in 2022" | 2026-12-07 | 2027-12-07 |
| `screen-a510-precedence` | ASTM A510/A510M-25: order, then drawing, then specifications | [ASTM](https://store.astm.org/a0510_a0510m-25.html) | "the requirements in the purchase order, on the drawing, in the individual specification" | 2026-12-07 | 2027-12-07 |
| `screen-a229-classes` | ASTM A229/A229M-24 oil-tempered wire has two classes | [ASTM](https://store.astm.org/a0229_a0229m-24.html) | "two classes of commercial quality round and shaped quenched and tempered steel spring wire" | 2026-12-07 | 2027-12-07 |
| `screen-ipa-min-hole` | Punched carbon steel: hole no smaller than thickness | [IPA](https://www.iperf.org/IPRF_DES.pdf) | "the hole diameter should not be less than the thickness of the material" | 2026-12-07 | 2027-12-07 |
| `screen-ipa-crown` | Default crown, plate 3/16 in (4.8 mm) and up: 1/2 in (13 mm) at 3 or 4 ft wide, 3/4 in (19 mm) at 5 ft, 1 in (25 mm) at 6 ft up | [IPA](https://www.iperf.org/IPRF_DES.pdf) | "state the amount of the crown measured at the centerline" | 2026-12-07 | 2027-12-07 |
| `screen-plasma-hole-ratio` | Plasma holes: one-to-one hole to thickness | [Hypertherm](https://hypertherm.com/resources/faqs/how-can-i-cut-better-holes) | "use a one-to-one thickness-to-hole ratio" | 2026-12-07 | 2027-12-07 |
| `screen-hook-type-a` | A folded U-channel hook is for wire over 1 mm (0.039 in) | [Haver & Boecker](https://blog-oh.haverboecker.com/woven-wire/screen-section-hook-strips) | "standardized for wire diameters greater than 1 mm (.039 in)" | 2026-12-07 | 2027-12-07 |
| `screen-shroud-wire` | One maker advises shrouds on woven wire to 0.375 in (9.5 mm) | [Major](https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf) | "Shrouds recommended for woven wire with wire diameters of .375\" or 9.5 mm or less" | 2026-12-07 | 2027-12-07 |
| `screen-rail-bolt-spacing` | Clamp-rail bolts at most 12 in (305 mm) apart | [Major](https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf) | "Bolts should never be more than 12\" or 305 mm apart" | 2026-12-07 | 2027-12-07 |
| `screen-uniform-tension` | Uneven tension lets media whip and leave its support rubber | [Deister](https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf) | "Uniform tension must be maintained on the screen surface to prevent whipping" | 2026-12-07 | 2027-12-07 |
| `screen-retension-day` | Check bolts after about a day of running | [Deister](https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf) | "visually checked for tightness after approximately one day of operation" | 2026-12-07 | 2027-12-07 |
| `screen-weld-category` | AISC 360-16: continuous fillets fatigue category B, intermittent E | [AISC](https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf) | "Continuous longitudinal fillet welds are stress category B; intermittent fillet welds are stress category E." | 2026-12-07 | 2027-12-07 |
| `screen-thick-panel-aperture` | Thicker panels need larger openings for the same cut | [Sandvik](https://www.rockprocessing.sandvik/en/the-knowledge-hub/screening-solutions/selecting-the-right-screening-media/how-to-select-the-right-screening-media-for-the-job/) | "thicker panels need larger apertures to achieve the same separation" | 2026-12-07 | 2027-12-07 |
| `screen-mine-lockout` | MSHA: maintain only with power off and motion blocked | [eCFR](https://www.ecfr.gov/current/title-30/section-56.14105), [its text](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-30?section=56.14105) | "performed only after the power is off, and the machinery or equipment blocked against hazardous motion" | 2026-12-24 | 2027-12-24 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [ASTM](https://www.astm.org/) and [ISO](https://www.iso.org/) standard pages | Scopes and editions | Copyright ASTM and ISO; titles and short quotes |
| [IPA handbook](https://www.iperf.org/IPRF_DES.pdf) | Punching limits, crown, open area | Copyright IPA; short quotes, else our own words |
| Makers' guides linked in Facts | Hooks, tension, media choice | Copyright each maker; short quotes, else our own words; no product endorsed |
| [Hypertherm](https://hypertherm.com/) and [AISC](https://www.aisc.org/) | Plasma holes; weld fatigue categories | Copyright each; short quotes |
| [eCFR title 30](https://www.ecfr.gov/current/title-30) and the [NIST/SEMATECH e-Handbook](https://itl.nist.gov/div898/handbook/prc/section3/prc311.htm) | Mine lockout and training; the paired t-test | US federal works, public domain |
