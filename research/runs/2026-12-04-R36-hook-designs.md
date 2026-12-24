# Verification: R36 hook designs (2026-12-04)

Research for a small US maker of replacement screen media on the hook and edge designs makers of perforated and AR plate screen panels use, and which avoid welding to AR plate. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33, R34 and R35, and "the
fabricator" in the text is the reader. The company's own answers are kept privately. The receiving
session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| Durex: perforated plate "typically has formed edges" with openings of about 1 in or less, while flame-cut plate comes with "welded edges or bolt-down with machine counterbore and countersunk holes" | verified | [Durex, perforated and flame-cut plate sales sheet](https://durexproducts.com/wp-content/uploads/2023/01/Durex-Perforated-Flame-Cut-Plate-Sales-Sheet-1-1.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Hook and edge designs for perforated and AR plate screen panels (2026-12-04)

Research for a small US maker of replacement screen media ("the fabricator"). The question: what
hook and edge designs do the market's makers of perforated-plate and AR-plate screen panels use,
and which of them avoid welding to AR plate altogether?

Conventions. Every source was read on 2026-12-04; each tag ([M1], [P3] and so on) resolves to a
URL in Sources. [S] marks a secondary source (a distributor, reseller or a forum). "(inference)"
marks reasoning not stated by a source. "(one source)" marks a claim only one source makes.
"(excerpt)" marks a source read only through a search engine's extract of the page, not opened in
full. Prior work is cited by file and section: R34-FE is
`research/runs/2026-12-04-R34-fabrication-engineering.md`, R33-SM is `...R33-screen-media.md`,
R33-FW is `...R33-forming-and-welding.md`, R35-CMP is `...R35-comparison.md`, R35-WP is
`...R35-welding-practice.md`, R35-WC is `...R35-welding-codes.md`, all under
`/home/user/claude-code-skills/research/runs/`. They are not repeated here.

---

## Summary

1. **The trade splits by thickness and by how the holes are made.** Durex, a US maker, says it
   plainly: punched perforated plate (openings about 1 in or less) "typically has formed edges",
   while thicker flame-cut plate is "available as side-tensioned with welded edges or bolt-down with
   machine counterbore and countersunk holes" [M1]. The Western Group catalog lists "Plain Bend
   (type 1) ... Common for light perforated metal media" beside "Steel Angle Welded on Screen Edge
   (type 7) ... For thicker screens. Common for heavy wire screens and perforated plate" [M2]
   (excerpt). No maker read this session offers a hook bent from AR plate at 3/8 in or thicker,
   with a stated thickness. Formed hooks are the light-plate answer; welded hooks are the
   heavy-plate answer.
2. **Hooks bent from thick AR plate do not fit the geometry of a tension hook (inference from
   producers' data).** At the producers' minimum radii (R34-FE §1.1), 1/2 in AR400F needs a
   2.0 in inside radius, a 7 in die and a flange of at least about 3.5 in to span the die. 3/4 in
   needs 3.0 in, 10.5 in and about 5.25 in. A side-tension hook is about 3/4 in high and 1 in long
   (R33-SM §4.2). The bend radius alone is bigger than the hook. Press force for a 6 ft hook in
   1/2 in AR400F is about 350 US tons, in 3/4 in about 520, and in 1 in Hardox 500 about 860
   (derived, SSAB formula). No producer publishes a radius for bends past 90 degrees or for a
   180-degree U hook, and SSAB, JFE and Dillinger all say not to rebend (R34-FE §1.2).
3. **Designs with no welding to AR exist, but each needs a matching deck.** The fabricator can't
   choose them for a side-tension deck. These designs need no AR weld:
   - Flat bolt-down plate with countersunk holes: Deister, Telsmith's J-Beam deck, Metso CXH top
     deck, Conn-Weld [M3][M4][M5][M6].
   - Flat plate held by clamp bars or C-type clamps: Conn-Weld, Powerscreen and Finlay clamp parts
     [M6][M7].
   - Modular AR steel panels in polyurethane borders or clips: Multotec Polypunch, FLSmidth
     Ludowici PIPO Two, Haver Ty-Plate modular [M8][M9][M10].
   - Steel-backed rubber bolt-down panels: Polydeck ARMADEX and RUBBERDEX XTREME [M11][M12].
   - Rubber or urethane tension mats with their own hooks: Metso Trellex, Sandvik WX6000, Haver
     Ty-Max, Durex [M13][M14][M15][M16].

   Haver sells Ty-Plate "in both hooked screen sections and modular panels, so there's never a need
   to make any changes to a deck set-up" [M10]. The deck decides the design.
4. **On a crowned side-tension or end-tension deck, the hook is the interface, and the market's
   heavy-plate hook is a welded mild steel strip, angle or bar.** Western Group types 4, 7 and 7U
   [M2]; Graepels "Hook Type H, Welded on hook at 45 degrees 3mm M/S Plate" [M17]; a 2013 US
   catalog "US-4 Welded Bent Plate Edge ... 3/16 in or 1/4 in steel angle is welded on the screen
   edge" [M18]; Geha "welded bent plate" [M19]; Cleveland Vibrator "hook flanges can be welded to
   the sides" [M20]; Western Group's rubber-covered plate "can be manufactured with welded hooks"
   [M2]. The fabricator's 3/16 in A36 strip, fillet-welded on, is the trade's standard design, not
   an outlier.
5. **No maker read sells a hook strip bolted to an AR screen plate, and no patent read claims one.**
   Hook strips bolted to the screen frame exist [M21], and a 1942 patent bolts a screen's binding
   plates to a frame angle [P2]. A bolted hook on AR plate is a design the fabricator would have to
   prove itself, against the tension rail's clearance and the hole and bolt-head wear in the plate
   (inference).
6. **Two methods put the hardness in after the hook is made, and a published process supports
   one of them.** A 1992 Creusot-Loire patent application cuts screen grids from steel at no more
   than 300 HB, then oil-quenches them in a press to about 500 HB. It says punching and flame
   cutting are impractical above 400 HB, and that flame cutting softens and can crack the edge
   [P1]. It says nothing about hooks. Forming the hook before quenching is an inference, and it
   needs a press-quench line that a small shop does not have (inference). Hendrick lists
   "heat-treating" among its screen-plate add-ons [M22] (excerpt).
7. **No published failure data ties service life to the attachment method.** No warranty read ties
   coverage to the attachment method. Makers' installation guides blame breakage on the deck:
   - gaps at crown bars, worn clamp rails, too few clamp-rail bolts (at least one every 12 in) and
     a clamp-rail angle that presses down instead of out [M23] (excerpt);
   - uneven tension that lets the media whip or lose contact with the support bars [M26].

   The vibrating-screen fatigue literature puts cracks at welds in the screen body [L1][L2][L3].
   Not one paper read studies hook welds on screen media.
8. **SSAB's own wear-design pages rank bolting above welding for replaceable wear plate.** "Bolting
   is the most effective method for quickly replacing Hardox liners". Conical countersinking is
   "the most common choice"; stud welding is "the most cost-efficient method". Stud welding still
   puts heat into the plate and is limited to a stud no larger than the plate thickness (M8 on
   6 mm up to M20 on 20 mm) [W1][W2][W3]. For a replaceable screen panel, that favors bolt-down and
   modular designs wherever the customer's deck accepts them.

---

## 1. Who makes what: the market's attachment methods

Each row is what the maker's own page or catalog says. "Hooked" without detail means the page
does not say how the hook is made.

| Maker (region) | Plate media offered | Attachment methods stated | Source |
|---|---|---|---|
| Durex Products (US) | Perforated and flame-cut plate, 250-500 BHN | Perforated: "typically has formed edges", openings about 1 in or less, punched. Flame-cut: "side-tensioned with welded edges or bolt-down with machine counterbore and countersunk holes" | [M1] (excerpt) |
| The Western Group (US) | Perforated plate 1/4-1/2 in (common specs); rubber-covered plate | Hook types 1 (plain bend 45 degrees, light perforated), 4 (square bar welded on edge), 6 (angle welded inside hook), 7 (angle welded on edge, "for thicker screens ... perforated plate"), 7U (U-hook angle welded on edge, end tension). Plate "used in flat bolt-down systems as well as in hooked edges for crowned decks". Rubber-covered plate "with welded hooks ... or bored with attachment holes" | [M2] (excerpt) |
| A 2013 US screen media catalog (URL host tcw-website) | Perforated plate in AR200, AR400, AR500, "85B", "H2L", "T-1", "XAR-15"; rubber-clad plate on 1/4-1/2 in steel | US-1 plain formed edge, "Edges are annealed by controlled heating before forming to eliminate cracking" (for 5/16 in and larger wire). US-4 "Welded Bent Plate Edge ... 3/16 in or 1/4 in steel angle is welded on the screen edge". Rubber scalping media "Bolt down or hooked"; "Installs with clamp rails or bolts in place" | [M18] (excerpt) |
| Hendrick (US) | Heavy screening plate | "skid bars, tensioning hooks, impact pads, mounting holes, rolled/trommel screens and heat-treating" | [M22] (excerpt) |
| Haver & Boecker Niagara / W.S. Tyler (US, CA, DE) | Ty-Plate, 165-500 Brinell | "hooked screen sections and bolt-down modular panels"; Tyler handbook lists a "Plate I.W." hook for 0.3125 in wire and larger (meaning not stated) | [M10][M24] (excerpt) |
| Major (CA, Haver group) | Wire, hooks | Custom side- and end-tension hooks; the guide on clamp rails is used below | [M23][M25] (excerpt) |
| Deister (US, screen OEM) | Perforated plate | Figure 1: spring tension "for medium and fine screen cloth or lightweight perforated plate"; Figure 2: "heavy duty tension assembly for heavy wire cloth or perforated plate with hook strips"; ledge angles "formed to 94 degrees"; flat bolt-down plate "bolted down tightly with at least grade five bolts" | [M3][M26] |
| Telsmith (US, OEM) | Punch plate | Separate deck frames per media: side tension deck for wire and side-tension panels; "heavy duty J-Beam deck ... for mounting bolt-down punch plate or steel-backed rubber media" | [M4] (excerpt) |
| Conn-Weld (US, OEM) | Tuff-Plate, openings 1/4-12 in | "Hold-down systems: Bolt-in and C-Type clamp"; "C-Style Clamping Bar used in hold down systems using woven wire and perforated plate" | [M6] (excerpt) |
| Metso (FI/SE) | Perforated steel plate; Trellex rubber | CXH: "top deck ... can be equipped with bolt down punch plates or heavy rubber screen panels"; Trellex PCO "side hold-down bars and center hold-downs or with integrated fixing holes"; tension mats "come complete with tension hooks" | [M5][M13] |
| Sandvik (SE) | Steel plate; WX6000 rubber | SL and SJ decks take "modular, side-tensioned or self-supporting screening media, as well as with wire mesh or steel plate"; WX6000 tension hooks are "Extruded aluminium hooks"; clamping bar shown | [M14][M27] |
| Powerscreen / Finlay (UK) | Punch plate | Parts lists "PUNCH PLATE CLAMP PLATE" and "BOLTED DOWN PUNCH PLATE CLAMP"; "SIDE TENSION / MESH / PUNCH PLT DECK" | [M7] (excerpt) |
| Polydeck (US) | ARMADEX steel-backed rubber; RUBBERDEX XTREME | ARMADEX "backed with heavy duty steel plates", "HSLA steel backing", fastened bolt-down or pin and sleeve; XTREME "integrated 3/8 in steel backing plate", bolt-down or pin and sleeve | [M11][M12] |
| Multotec (ZA) | Polypunch, VRN 500 and Bennox steels | "laser cut perforated-plate screening surface ... with cast polyurethane borders"; 305 x 305, 305 x 610, 305 x 750 mm | [M8] |
| FLSmidth Ludowici (AU) | PIPO Two perforated plate panels; perforated plate 0.5-20 mm | "combines a perforated steel screening surface and a polyurethane clip-down system"; "lighter and much easier to handle than cross tension hooked mats" | [M9] [S] |
| Graepels (IE/UK) | Perforated, mild, stainless, wear-resistant | Plates "flat or hooked for tensioned decks"; Hook Type H "Welded on hook at 45 degrees 3mm M/S Plate"; "Hooks using heavier materials are supplied at 60 degrees" | [M17] (excerpt) |
| Brimonn, Harpscreen (UK) | Punch plate, mild, Hardox, ABRO; 8-10 mm usual, 6-12 mm | "Add hooks for tensioned flat screening boxes"; "Hooked Plate for tensioned decks; Flat/bolt down type plate" | [M28][M29] (excerpt) |
| Geha Laverman (NL) | Punch plates | End-tension hooks include "welded bent plate"; "ZS type flat tensioning hook with tensioning bolts", M12-M16 | [M19] |
| Lutze (SE, Trelleborg region) | Tensioned "Steel plate (Hardox)" | "All our screening media come with tension hooks to suit your screen" | [M30] |
| Produtiva (PT) | S235JR, Hardox 450 | "Assembly with or without tensioning hooks" | [M31] |

Weir (Linatex, Trellex distributor pages), McLanahan and Ludowici's own site did not show a steel
hook design for AR plate. Weir Linatex lists "Plate Backed Screens", rubber on plate, without the
fastening [M32] [S].

---

## 2. The designs one by one

### 2.1 Hook formed from the plate edge itself (cold bend)

**What the makers say.**
- **Light plate.** Formed hooks are the light-plate method: "Plain Bend ... Common for light
  perforated metal media" [M2]; punched perforated plate "typically has formed edges" [M1].
- **Patents.** Deister's 1979 patent describes prior apertured screens whose "side edge[s] ... have
  up-turned hook portions formed thereon" [P3].
- **Hardox.** Hardox Wearparts says screens in Hardox have "excellent bending properties [that]
  enable a high degree of shape variations" [M33]. It gives no hook thickness.
- **Wire.** Heavy wire is annealed at the edge before forming "to eliminate cracking" [M18].
- **Formed hooks on heavy media.** A trade report says Tyler forms hooks on heavier sections with
  induction heating [M34] [S] (excerpt, product type not confirmed).

Neither is a source for cold-forming hooks in Q&T AR plate.

**What limits it.**
- **Bend radius.** The producers' minimum punch radii are 2.5t to 7t for AR400 to AR500 at 90
  degrees (R34-FE §1.1). They assume one step to 90 degrees, dies with rolls and edges prepared,
  with these extras:
  - Bisalloy adds 50 % to the radius for a single-pass press;
  - SSAB, JFE and Dillinger all say to avoid rebending (R34-FE §1.1-1.2).
- **Hook angle.** A side-tension hook bends past 90 degrees (a 45-degree opening), and an
  end-tension U hook bends 180 degrees (R33-SM §4.2). No producer read covers either (inference
  from absence).
- **Geometry.** Derived from SSAB Americas AR400F (R/t 4 to 5 at 90 degrees, W 14t to 16t) and
  SSAB Hardox 500 (R34-FE §1.1), with press force by SSAB's formula
  P = b·t²·Rm / ((W − Rd − Rp)·9,800), Rd = 0.5t (R34-FE §1.4). Rm: AR400F 1269 MPa (184 ksi);
  Hardox 500 1650 MPa. The minimum flange of W/2 is a geometric lower bound (inference); SSAB's
  BendCalc gives the real value but prints no number (R34-FE §1.2).

| Plate | Inside radius | Die opening | Minimum flange, about | Force per ft | Force for a 6 ft hook |
|---|---|---|---|---|---|
| 3/8 in AR400F, bend line perpendicular to rolling | 1.50 in | 5.25 in | 2.6 in | 44 US tons | 262 US tons |
| 3/8 in AR400F, parallel | 1.88 in | 5.25 in | 2.6 in | 49 | 293 |
| 1/2 in AR400F, perpendicular | 2.00 in | 7.00 in | 3.5 in | 58 | 349 |
| 1/2 in AR400F, parallel | 2.50 in | 7.00 in | 3.5 in | 65 | 390 |
| 3/4 in AR400F, perpendicular | 3.00 in | 10.5 in | 5.25 in | 87 | 523 |
| 1 in AR400F, perpendicular | 5.00 in | 16.0 in | 8.0 in | 105 | 631 |
| 1-1/4 in AR400F, perpendicular | 6.25 in | 20.0 in | 10.0 in | 132 | 789 |
| 1/2 in Hardox 500, perpendicular | 2.00 in | 7.00 in | 3.5 in | 76 | 454 |
| 3/4 in Hardox 500, perpendicular | 3.38 in | 10.5 in | 5.25 in | 120 | 718 |
| 1 in Hardox 500, perpendicular | 5.50 in | 16.0 in | 8.0 in | 144 | 862 |
| 1-1/4 in Hardox 500, perpendicular | 6.88 in | 20.0 in | 10.0 in | 180 | 1078 |

The 1/2 in AR400F row matches R34-FE's worked example (about 58 US tons per foot).

What the table means (inference):
- **Hook size.** A side-tension hook is about 3/4 in high and 1 in long, at 45 to 65 degrees
  (R33-SM §4.2, one supplier, for wire). From 3/8 in up, the producer's minimum radius already
  exceeds the hook's height, and the flange the die needs exceeds the hook's length. The hook would
  come out a large, open curve. It would not fit a tension rail made for a 3/16 in or 10-gauge
  strip, and Deister's ledge angle is "formed to 94 degrees" to give "the correct interlocking fit"
  [M3].
- **Rolling direction.** Hooks run along the panel's side, so the bend line runs along the plate.
  If the plate was rolled lengthwise, that is the parallel, harder direction (larger radius).
  Whether it is depends on how the blank was nested.
- **Edges.** Each hook end is a thermally cut edge crossing the bend line, so it needs grinding
  before forming (R34-FE §1.5).
- **Width and machine.** The bend length is the full hook length, so the press brake must be
  longer than the panel's hooked side. Forming the second hook on the opposite side needs
  backgauge and die clearance past the first.

**Wear and life.** The hook stays at full plate hardness, but no source reports it wearing.
The hook sits under the clamp rail, outside the screening area. Cracking at the bend outer fiber is
the producers' stated risk (R34-FE §1.2); no field data was found.

**Cost and weight.** No published price. Forming avoids the strip, the weld and the preheat, but
it costs heavy tooling and tonnage (inference). It adds no weight.

**Change-out and deck fit.** The same as any hooked panel, provided the hook geometry matches the
rail. That proviso is the problem above 1/4 in (inference).

**Welding to AR.** None.

### 2.2 Welded mild steel hook strip, angle or bar

**What the makers say.** This is the documented heavy-plate method:
- **US catalogs.** Western Group types 4, 6, 7, 7U [M2]; "US-4 Welded Bent Plate Edge ... 3/16 in
  or 1/4 in steel angle is welded on the screen edge" [M18]; Durex "side-tensioned with welded
  edges" [M1]; Compass Wire's order form lists "welded hooks" as a special condition [M35].
- **Europe.** Graepels Type H, "Welded on hook at 45 degrees 3mm M/S Plate" [M17]; Geha "welded
  bent plate" [M19].
- **Rubber media.** Western Group's rubber-covered plate "with welded hooks" [M2]. A Chinese maker
  describes "welded steel hooks ... bonded to the rubber body during the vulcanization process"
  [M36] (one source).

**What limits it.** The strip is mild steel, so forming it is easy: A36 bends at 1.5t, and a
3/16 in strip needs a 0.28 in radius (R33-FW Table A). The limit is the weld to AR. The
fabricator's prior work covers it (R35-WC §2.6, §6.2; R35-WP §6.2; R34-FE §4.2-4.4):
- preheat by the brand's method, single-plate or combined thickness;
- low-hydrogen filler, undermatching;
- heat-input caps against HAZ softening;
- the qualification burden under D1.1 for AR, which is unlisted.

SSAB adds two points for welds on Hardox [W4]:
- "Place weld starts and stops preferably at least 50-100 mm (2-4 in) from a corner".
- Keep the root gap at or below 3 mm (1/8 in).

For a hook strip that runs the full panel length, that puts the weld ends at the panel corners,
the spot SSAB says to avoid (inference).

**Failure modes.**
- **Field reports.** None was found for hook welds on screen media.
- **SSAB's liner pages** describe how welded liners fail. A transverse weld "is susceptible to
  wear". Once a weld cracks, "particles act as a strong wedge ... causing further cracking of the
  weld until the plate eventually falls off" [W5] (excerpt).
- **SSAB's welding handbook** gives fatigue improvement by TIG dressing or burr grinding of the weld
  toe, "a typical increase in FAT of 30 %" [W6] (excerpt).
- **Papers.** Vibrating-screen failure analyses find fatigue cracks starting at weld defects in
  the body and beams [L1][L2][L3]. A 1975 patent says welded screens are "prone to short life when
  tensioned due to the resultant uneven stress build up in the welded areas" [P4] (excerpt).

**Wear, cost, weight.** The strip sits outside the screening area, and Western Group says an angle
welded inside the hook "adds wear protection" [M2]. The weight added is small: a 3/16 in strip is
about 7.7 lb per square foot of strip (inference, steel density). Cost is the strip plus welding,
preheat and inspection time.

**Change-out and deck fit.** The strip can be bent to exactly the rail's profile, so it fits any
side- or end-tension deck. That is why the trade uses it (inference).

**Welding to AR.** Yes, unless the panel is A36 or AR235.

### 2.3 Hook strip bolted to the plate

**Evidence.**
- Not found as a product for perforated or AR plate this session.
- HMB sells hook strips "fitted to the screen frame rail by welding or bolting", with pre-drilled
  holes [M21]. That is the frame side, not the panel.
- A 1942 Cambridge Wire Cloth patent bolts the screen's binding plates to the frame angle through
  holes. It notes that bending a binding into a hook meets "limitations, such as allowable
  thickness of the plate elements" [P2].

**Analysis (inference).**
- **Holes.** The plate's holes would be plasma- or laser-cut in the solid margin. Drilling AR is
  possible with carbide (R34-FE §5.1).
- **Bolt heads.** Countersunk heads keep the top flush, as SSAB recommends for liners [W1].
- **Preload.** SSAB's bolted-joint page applies: preload to about 80 % of yield, long bolts, flat
  plates [W2].
- **Rail fit.** The strip sits on the underside under the tension rail. The nut and bolt tail must
  clear the support ledge, and the strip's offset changes the outside-hook width, so it must be
  drawn per deck.
- **Load.** The tension load runs through the bolts in shear and the plate in bearing; vibration
  loosens bolts (Major: "Loose bolts break"; DH2 manual [M37] (excerpt)).
- **Reuse.** A bolted strip could be reused on the next plate. No source claims that.

**Welding to AR.** None.

### 2.4 Flat tension edge with bolts (no hook)

ISO 14315 names "a_hio, end tensioning with a downward hook at one end and a flat tensioning bar at
the other" (R33-SM §4.1). Two makers sell flat-edge designs:
- Haver's "Flat tension profile type 26A" [R22 in R33-SM].
- Geha's "ZS type flat tensioning hook with tensioning bolts", which takes a bolt count, M12-M16
  thread, spacing and edge distance [M19].

On AR plate this is a row of holes in a flat margin, with the deck's tension bolts pulling
through it. It needs no hook and no weld, but only end-tension machines built for it take it
(inference).

**Welding to AR.** None.

### 2.5 Flat bolt-down plate

**Which decks.** Bolt-down plate needs a flat or J-beam deck built for it, not a crowned
side-tension deck.
- Deister: "Flat Bolt Down Perforated Plate ... bolted down tightly with at least grade five
  bolts. Position openings such that the cross channel supports are protected" [M26].
- Telsmith: "heavy duty J-Beam deck ... for mounting bolt-down punch plate or steel-backed rubber
  media" [M4].
- Metso CXH: top deck "can be equipped with bolt down punch plates" [M5].
- Conn-Weld: "Bolt-in" [M6].
- Durex: "bolt-down with machine counterbore and countersunk holes" [M1].
- Western Group: "flat bolt-down systems" [M2].
- An older perforator catalog tells buyers to "submit sketch showing locations, size and type of
  the bolt holes" and the blank margins [M38] (excerpt).

**How the plate is held.** Countersunk or counterbored bolts pass through the plate into the deck
cross members.
- SSAB recommends conical countersinking as "the most common choice"; deep countersinks in
  critical areas; class 10.9 over 8.8 for wear resistance [W1].
- Plasma or waterjet countersinks are rougher, so the preload is less certain [W2].
- Telsmith recommends installing the media at the factory "to allow for resonant frequency testing
  with the media installed" [M4]. A heavy plate changes the screen's dynamics.

**What it means for the panel (inference).**
- Margins at bolt lines must be solid and must line up with the deck members.
- The hole pattern is per machine.
- Plates are flat, with no crown and no hooks.
- Bolt heads wear, and a recessed head protects them [W1].
- Change-out needs access to the nuts, unless studs or captive nuts are used.

**Welding to AR.** None.

### 2.6 Clamp-bar (hold-down bar) decks

**Evidence.**
- Conn-Weld offers a "C-Type clamp" hold-down and a "C-Style Clamping Bar used in hold down systems
  using woven wire and perforated plate" [M6].
- Powerscreen and Finlay stock "PUNCH PLATE CLAMP PLATE" (10.5 kg) and "BOLTED DOWN PUNCH PLATE
  CLAMP" (11 kg) [M7].
- Metso's Trellex PCO uses "side hold-down bars and center hold-downs" [M13].
- Multotec bolts its rubber panels with "triangular side clamping bars" and "centre clamp bars"
  [M39].
- Sandvik shows a clamping bar on its WX6000 [M14].
- Conn-Weld's 1989 patent clamps panels "by overlying or superposed clamp strips 13 bolted to the
  rails", with wedged edge blocks at the side plates [P5].
- Trelleborg's 1971 patent clamps a self-supporting screen with a rubber profile around a
  vulcanized fastening bar, bolted through the side wall [P6].
- Cleveland Vibrator: perforated plate "can also be bolted in place or installed using quick clamps
  to enable faster change out" [M20].

**How the plate is held.** The flat edge of the plate is pinched between the deck ledge or stringer
and a bolted bar (Conn-Weld patent [P5]). Center hold-downs keep a wide plate down.

**What it means for the panel (inference).**
- Plain flat edges, with solid margins wide enough for the bar to bear on.
- No hook and no holes in the screening area.
- It fits only decks that have the bars. The C-type clamp's cross-section was not found.

**Welding to AR.** None.

### 2.7 Modular AR steel panels

Small steel panels sit in a polyurethane or rubber frame and pin, clip or bolt into a modular deck:
- **Multotec Polypunch:** laser-cut VRN 500 or Bennox plate "with cast polyurethane borders" in
  305 x 305, 305 x 610 and 305 x 750 mm. "Much smaller than conventional, large punched plates
  ... safe and easy to handle", and "only the worn section needs to be replaced" [M8].
- **FLSmidth PIPO Two:** perforated steel surface plus "a polyurethane clip-down system", to replace
  "cross tension hooked mats" that are "heavy, difficult to handle and unsafe to install" [M9] [S].
- **Haver Ty-Plate:** sold as hooked sections or modular panels [M10].
- **Polydeck METALDEX:** 500 Brinell welded wire in a urethane border [M40], a wire product, cited
  only for the framing method.

These need a modular stringer deck (Polydeck PipeTop and similar [M41]). The fabricator would be
making steel inserts for someone else's frame system, or molding its own frames (inference).

**Welding to AR.** None.

### 2.8 Rubber- or urethane-covered plate and polymer tension mats

- **Steel-backed rubber, bolt-down.**
  - Polydeck ARMADEX: "HSLA steel backing"; XTREME: "integrated 3/8 in steel backing plate"
    [M11][M12].
  - A US catalog: rubber 1-5 in thick on a 1/4-1/2 in steel backing, "Bolt down or hooked", and
    "Installs with clamp rails or bolts in place" [M18].
  - Rockshield: backing plate 0.125-0.500 in, "Heavy duty bolt down screens" and "Heavy duty side
    tensioned screens" [M42] (excerpt).
- **Rubber-covered perforated plate with hooks.** Western Group: "manufactured with welded hooks
  for standard tensioned installation or bored with attachment holes" [M2].
- **Polymer tension mats with hooks.**
  - Metso Trellex TCO: T60 rubber, "heat-treated cord reinforcement ... fitted with tension hooks
    as standard", 5-50 mm thick [M13].
  - Sandvik WX6000: "Extruded aluminium hooks", polyester cord, 5-50 mm [M14].
  - Lutze L-Cord Wire PU: "steel wire embedded in the steel hook" [M30].
  - Küper: steel ropes in vulcanized rubber [M43].
  - Haver Ty-Max: urethane, "hooked section installs like woven wire cloth" [M15].
  - Durex cable-reinforced and Armor [M16].
- **Rubber-covered tension rails and clamp rails** exist to protect the hook area [M2][M42].

**Life claims, all by makers.**
- Linatex polymer screens "up to ten times longer than perforated plate" [M32] [S].
- A US catalog: a rubber tension mat's "wear life is 3-4 times more than AR Plate" [M18].
- Metso: "Typically a rubber panel system replaces perforated steel plates" [M13].

**Welding to AR.** None, but the backing steel is HSLA or mild, not AR, in the designs read.

### 2.9 Form soft, then harden

Creusot-Loire's EP 0505239 A1 (1992) is a process for screen grids 6 to 30 mm thick
(about 1/4 to 1-3/16 in) [P1]:
- **Steel:** 0.15-0.7 % C, Cr, Mo, optional B. The example is 0.3 C, 1.5 Cr, 0.2 Mo, 0.003 B.
- **Before cutting:** soften to 300 HB or less at about 600 °C (1110 °F) if needed.
- **Cutting:** punch or flame-cut.
- **Hardening:** heat above Ac3 and oil-quench in a press "to obtain a grid of good flatness with a
  hardness above 400 HB at every point", about 500 HB, with an optional 200 °C (390 °F) temper.

It states the problem it solves:

> above 400 HB "on ne sait pas découper par poinçonnage; la découpe au chalumeau adoucit
> considérablement le métal ... et est en outre susceptible de produire des fissurations"

That is: above 400 HB, punching is not possible, and the torch softens the edge and can crack it.
The patent does not mention hooks.

Inference: forming the hooks before the quench would put them at full hardness with no weld. But
the method needs a press-quench line, an alloy that can be hardened, and control of distortion.
That is a perforator's or steel mill's process, not a small fabricator's. Hendrick, a US
perforator, lists "heat-treating" as an add-on [M22] (excerpt). Whether it hardens after forming
hooks was not found.

**Welding to AR.** None.

### 2.10 Stud-welded threaded studs

SSAB: stud welding is "the most cost-efficient method", leaves "a continuous surface ... without
any holes", and "when the bolt diameter and plate thickness are approximately the same, the heat
from stud welding does not significantly affect the properties". Hardox 400-500 takes class 4.6 or
4.8 or A2-50 studs: M8 on 6-8 mm, M10 on 10, M12 on 12, M16 on 15, M20 on 20 mm. Its cautions:
- stud-welded joints are "stiff joints" that need spacer or locking washers;
- under dynamic loads, "good welding quality of the studs" is vital [W3][W1].

A mild steel hook strip could bolt to studs welded on the underside (inference). It still welds to
AR, but in an automatic process with a short, small heat input and a test routine SSAB describes.
Stud welding of AR is not a prequalified D1.1 detail (inference, from R35-WC §2.6 on unlisted
base metals).

---

## 3. Bolt-down and clamp-bar decks: what takes them, and what it means for the panel

| Deck | How the plate is held | Machines named | Source |
|---|---|---|---|
| Flat bolt-down deck | Countersunk or counterbored bolts through solid margins into cross members, grade 5 or better | Deister vibrating screens; Telsmith Vibro-King TL J-Beam deck; Metso CXH top deck; Conn-Weld incline screens | [M26][M4][M5][M6] |
| Clamp-bar or hold-down deck | Bolted bars over flat plate edges; center hold-downs | Conn-Weld (C-type); Powerscreen and Finlay punch plate decks; Metso Trellex PCO decks; Multotec bolt-down rubber decks | [M6][M7][M13][M39] |
| Modular stringer deck | Pins, clips, sleeves or bolts into ferrules on narrow rails | Polydeck PipeTop; Multotec Saddle Top; FLSmidth PIPO Two clip rails | [M41][M8][M9] |
| Side-tension crowned deck | Hooks under clamp rails, bolts no more than 12 in apart, 1 in clearance at the side plate | Most US incline screens; Major lists Hewitt-Robins, Cedarapids, Telsmith, Pioneer, Allis-Chalmers, El-Jay, Tyler, Nordberg, Deister, Simplicity clamp rails | [M23] (excerpt) |
| End-tension deck | Hook or flat bar on a curved tension bar | Many European and mobile screens | [M19][M23] |

What it means for the panel (inference, from the rows above):
- **Two machine families.** Bolt-down and clamp-bar decks are mostly on heavy top decks and
  scalpers: Telsmith J-Beam, Metso CXH top deck and Sandvik grizzlies. Side-tension crowned
  decks dominate the middle and bottom decks of US incline screens, the market the fabricator
  serves. A customer with a side-tension deck can't take a bolt-down plate without a deck change,
  and OEMs sell separate deck frames per media (Telsmith [M4]).
- **Bolt-down panels** need per-machine hole maps, solid margins over every cross member, and
  countersinks. They are flat and need no hooks.
- **Clamp-bar panels** need straight, flat edge margins the width of the bar's bearing. They are
  the simplest no-weld plate, if the deck has bars.
- **Deck dynamics.** OEMs care about panel weight and stiffness: Deister says plate sections "add
  rigidity to the vibrating frame" [M26], and Telsmith tests media for resonant frequency [M4].

---

## 4. Comparisons, failure modes and warranties

- **Published side-by-side tests of hook methods: none found.**
- **Makers' installation guidance:**
  - Major's pocket guide blames breakage on worn or dimpled clamp rails, rails shorter than the
    media, bolts more than 12 in apart, a clamp rail "at an excessive angle [that] applies downward
    pressure instead of side tension pressure", a hook butted against the pan side (leave 1 in),
    and gaps at crown bars [M23] (excerpt).
  - Deister: uniform tension "to prevent whipping and to maintain contact" [M26].
- **Failure at the hook.**
  - Deister designs the ledge at 94 degrees "to prevent the pinching or 'rocking-up' of the screen
    cloth in the hook-strip area, which causes premature breakage" [M3].
  - Cambridge Wire Cloth (1942) says bending a binding into a hook "frequently disrupts welded
    connections" and that "screen life can be assured only through a perfect fit between the hook
    and the tensioning member" [P2].
  - Allis-Chalmers' 1940 hook strip patent covers clamping cloth uniformly along the edge [P7].
- **Failure at welds in screens.** The University of Queensland thesis found "the most susceptible
  areas to cracking on the screen are in the flawed welds" [L1]. A 2024 paper traced an exciter
  beam failure to fillet welds left unbeveled against the drawing, with pores and lack of fusion
  [L2]. A 2024 Scientific Reports paper found that once a beam crack is visible, life is under 6
  days [L3]. These are screen bodies, not media. No paper on hook welds on screen media was found.
- **Failure at bends.** The producers' warnings: cracks from the compression side "attributed to
  poor punch condition"; rebending; and unground cut edges (R34-FE §1.2, §1.5). No field report of
  a formed AR hook cracking was found.
- **Warranties.** None found that names the attachment method. A screen-plant dealer's warranty
  excludes "wire mesh screen panels" and "wear plates" as wear parts [M44] (excerpt).

---

## 5. Design table

| Design | Plate material read | Thickness in the sources | Welds to AR? | Pros | Cons | Evidence |
|---|---|---|---|---|---|---|
| Hook formed from the plate | Light perforated plate; mild steel; any formable grade | Not stated for AR. Western Group's common specs are 1/4-1/2 in; Durex says punched plate | No | No weld; nothing extra to buy; hook at full hardness | Producer radii 3t-7t and die 12t-20t make a 3/4 x 1 in hook impossible from 3/8 in up (inference); 260-1080 US tons for a 6 ft hook; no producer data past 90 degrees; rebending forbidden | [M1][M2][P3]; R34-FE §1.1-1.5; derived table §2.1 |
| Welded mild steel hook strip, angle or bar | A36 or mild strip on AR, mild or rubber-covered plate | Strip 3 mm (Graepels), 3/16-1/4 in angle (US catalog); plate thicker media | Yes on AR | Fits any tension rail; cheap strip; the trade's standard | Preheat, hydrogen control and HAZ softening on AR; weld ends at corners; qualifying unlisted AR under D1.1 | [M2][M17][M18][M19][M1]; R35-WC §2.6; R35-WP §6.2 |
| Hook strip bolted to the plate | Mild strip on AR (none sold) | n/a | No | Reusable strip (inference); no AR heat | Holes in the plate; bolt-head wear; rail clearance; loosening; no product or test found | [M21][P2]; inference |
| Flat tension edge with bolts (end tension) | Wire and plate | M12-M16 bolts | No | No hook; simple | End-tension decks built for it only | [M19]; R33-SM §4.1 |
| Flat bolt-down plate, countersunk | AR, Hardox, flame-cut plate | Durex flame-cut; Telsmith punch plate | No | No weld; heavy duty; scalping | Needs a flat or J-beam deck; holes per machine; bolt access | [M1][M3][M4][M5][M26]; [W1][W2] |
| Clamp-bar or hold-down flat plate | Punch plate, rubber panels | Not stated | No | No holes, no hooks | Deck must have clamp bars; bar profile per OEM | [M6][M7][M13][M39][P5] |
| Modular AR panel in PU or rubber border | VRN 500, Bennox, Hardox-type | 305 x 610 mm panels; thickness not stated | No | Light, safe handling; replace only worn panels | Modular deck only; molding or partner needed | [M8][M9][M10] |
| Steel-backed rubber, bolt-down or hooked | HSLA or steel backing | 1/8-1/2 in backing (Rockshield, US catalog); 3/8 in (XTREME) | No (backing not AR) | Impact and noise; long life claims | Not AR steel; bonding plant needed | [M11][M12][M18][M42] |
| Rubber or urethane tension mat with hooks | Rubber or PU, cord or wire; aluminium or steel hooks | 5-50 mm (Trellex, WX6000) | No | Fits tension decks unchanged | Not steel; different product line | [M13][M14][M15][M30] |
| Form soft, then press-quench | 0.3C-Cr-Mo-B steel | 6-30 mm | No | Hard hooks with no weld (inference) | Press-quench line; distortion; mill-scale process | [P1][M22] |
| Stud-welded studs, bolted hook strip | Hardox 400-600 | Stud diameter at or below plate thickness | Yes (studs only) | Small automatic welds; no through-holes | Still welding on AR; stiff joint; stud QA | [W3][W1] |

---

## What this means for the fabricator

Options for the fabricator, ranked by how much AR welding each removes. All of them are
inferences from the evidence above, except where a row names a maker who does it.

1. **Bolt-down flat AR plate, where the customer's deck is a bolt-down or J-beam deck.** Removes
   all AR welding. Done by Durex, Western Group, Telsmith, Metso and Deister decks. The fabricator
   needs per-machine bolt maps and countersinking, by plasma bevel or machining.
2. **Clamp-bar flat AR plate, where the deck has clamp or hold-down bars.** Removes all AR welding
   and all holes. Done on Conn-Weld, Powerscreen and Finlay decks. The fabricator needs each OEM's
   clamp-bar width and edge margin.
3. **Flat bolted tension edge on end-tension machines that accept it.** Removes all AR welding.
   Done by Geha (ZS) and Haver (26A) on wire. The fabricator needs each machine's bolt pattern.
4. **Formed hooks, kept to thin plate or soft grades.** Removes AR welding for panels where the
   producer's radius fits the rail. In practice that means thin plate, or A36 or AR235 panels,
   where the AR235 radius at 3/8-1/2 in is 3t-4t (R33-FW Table A). It also needs a trial-bend
   program with the brand's radius, edge grinding, and no rebending. For AR400-AR500 at 3/8 in and
   up, the geometry table in §2.1 says it won't fit a standard tension rail.
5. **Modular AR panels in polymer frames, for modular decks.** Removes all AR welding. It is a new
   product line, molded frames or a partner (Multotec, FLSmidth and Haver do it).
6. **Hook strip bolted through the AR plate.** Removes all AR welding. Unproven: the fabricator
   would need a prototype, a check of rail clearance and a field trial, since no maker sells it.
7. **Stud-welded underside studs with a bolted mild strip.** Replaces a long fillet weld with
   small automatic stud welds, sized by SSAB's table. It still welds to AR and still needs
   qualifying.
8. **Keep the welded A36 hook strip and make the weld better.** This removes nothing, but it is the
   only design that fits every side- and end-tension deck. The levers are those in R35-WP §6.2 and
   R34-FE §4.2-4.5, plus SSAB's advice:
   - stops 2-4 in from corners;
   - root gap at or below 1/8 in;
   - TIG-dressing or burr-grinding the toe, about 30 % more fatigue strength [W4][W6].

Three facts to carry into any decision:
- **The deck decides.** Each design above needs its own deck except the welded strip and the
  rubber mats with hooks, which fit any tension deck. The fabricator's welded hook covers the
  most decks; the no-weld designs each cover a subset.
- **Thickness decides forming.** The producers' radii make a formed hook in 3/8-1-1/4 in AR400-500
  a different, larger shape than the hooks tension rails are built for (§2.1, inference).
- **No one publishes failure rates by attachment method.** A change made to cut cracking needs the
  fabricator's own field returns as the baseline.

---

## Not found or unverified

- Any maker stating the maximum AR plate thickness on which it bends hooks, or a photo-documented
  formed hook in 3/8 in or thicker AR400-AR500. Not found.
- Any producer forming data for bends past 90 degrees or for 180-degree hooks in Q&T AR plate. Not
  found.
- Any marketed hook strip bolted to an AR or perforated screen plate, or a patent claiming one. Not
  found. The patent search was by keyword on Google Patents, USPTO, FreePatentsOnline and EPO
  pages; a CPC search under B07B 1/46 and 1/48 was not run.
- Tension-rail and ledge profiles, with throat dimensions, for the common US OEMs (Deister, Cedarapids,
  Telsmith, Pioneer, Tyler). Only Deister's 94-degree ledge was read. Major's pocket guide shows
  profiles by OEM as images [M23]; their dimensions were not read.
- Conn-Weld's C-type clamp cross-section, and Powerscreen and Finlay clamp plate drawings. Not
  found.
- The meaning of Tyler's "Plate I.W." hook type [M24], and whether Tyler's reported induction
  heating of hooks [M34] applies to plate or only to wire. Unverified; the article is paywalled.
- Hendrick's heat-treating: whether it hardens after forming hooks, and to what hardness. Not
  found.
- Weir Linatex, McLanahan and Ludowici's own pages on steel plate hooks. Not found this session.
- Field failure data or warranties tied to the hook method. Not found.
- An older perforator catalog's hook-flange dimensions (McNichols "standard hook flange #1"). The
  PDF failed to download intact; only a search extract was read [M38].
- All [S] and (excerpt) items need the page opened before they are cited onward.

---

## Sources

All read 2026-12-04.

Makers and OEMs
- [M1] Durex Products, perforated and flame-cut plate sales sheet (10/22):
  https://durexproducts.com/wp-content/uploads/2023/01/Durex-Perforated-Flame-Cut-Plate-Sales-Sheet-1-1.pdf ;
  side-tensioned screens page: https://durexproducts.com/products/screen-media/side-tensioned-screens/ (excerpt)
- [M2] The Western Group, *Sizing up locally* catalog (2020):
  https://thewesterngroup.com/wp-content/uploads/2020/07/TWG_SizingUpSolutions_lores.pdf ;
  perforated plate page: https://thewesterngroup.com/sand-gravel-mining-screens/perforated-plate/ (excerpt)
- [M3] Deister Machine, Bulletin 300-D, heavy-duty inclined vibrating screens, "Deck surface
  tension systems", text extracted with pdftotext:
  https://www.deistermachine.com/files/products/Deister_Bulletin_300-D-web.pdf
- [M4] Telsmith, *Vibrating Equipment* (2009 and 2019 editions), Vibro-King TL deck frames:
  https://www.tilindia.in/assets/pdf/Vibrating-Equipment.pdf ;
  https://www.madisa.com/wp-content/uploads/fichas/Vibrating-Equipment.pdf (both [S] hosts, OEM text) (excerpt)
- [M5] Metso, CXH Series screens: https://www.metso.com/portfolio/cxh-series-screens/
- [M6] Conn-Weld, parts page: https://www.conn-weld.com/parts/ ; CONEXPO 2026 page:
  https://www.conn-weld.com/events/con-expo-conagg/ (excerpt)
- [M7] Terex PartsQuote (Powerscreen, Finlay): punch plate clamp plate
  https://partsquote.terex.com/en/product/punch-plate-clamp-plate/12502149 ; bolted down punch plate clamp
  https://partsquote.terex.com/product/bolted-down-punch-plate-clamp/20146888 ; side tension deck
  https://partsquote.terex.com/en/product/side-tension-mesh-punch-plt-deck/19129209 (excerpt)
- [M8] Multotec, Polypunch screen panels: https://www.multotec.com/en/polypunch-screen-panels ;
  brochure: https://www.multotec.com/public/uploads/files/media_files/file_6b32293b1dcc81cf1c6ec7e1607cb52b.pdf
- [M9] [S] G7 Equipment (FLSmidth distributor), LUDODECK PIPO Two perforated plate panels:
  https://www.g7eq.com/products/see-all-products/screening/screen-media/ludodeck-pipo-two-perforated-plate-panels-1
- [M10] Haver & Boecker Niagara, Ty-Plate:
  https://haverniagara.com/product/ty-plate-perforated-plate-screen-media/ ; Haver Niagara DE
  program: https://haverniagara.de/wp-content/uploads/Haver-Siebmedienprogramm_1eng.pdf (excerpt)
- [M11] Polydeck, ARMADEX: https://polydeck.com/products/screen-media/armadex/ ; catalog Vol 18:
  https://polydeck.com/wp-content/uploads/2024/12/Polydeck-Product-Catalog-Vol-18-compressed.pdf
- [M12] Polydeck, RUBBERDEX (XTREME): https://polydeck.com/products/screen-media/rubberdex/
- [M13] Metso, screening media tension systems:
  https://www.metso.com/products-and-services/parts/screening-media/screening-media-tension-systems/ ;
  panel systems: https://www.metso.com/products-and-services/parts/screening-media/screening-media-panel-systems/
- [M14] Sandvik, WX6000 tensioned screening media (B5-853/ENG, 2017):
  https://www.rockprocessing.sandvik/siteassets/parts-and-services/stationary-crushers-and-screens/images/wear-solutions-and-screening-media/pdf/sandvik-wx6000-tensioned-screening-media.pdf
- [M15] Haver & Boecker Niagara, Ty-Max: https://haverniagara.com/product/ty-max-polyurethane-screen-media/
- [M16] Durex Products, side-tensioned screens (Armor, cable-reinforced):
  https://durexproducts.com/products/screen-media/side-tensioned-screens/
- [M17] Graepels, screening media for quarrying and recycling (2025):
  https://www.graepels.com/wp-content/uploads/2025/06/Graepels-Screening-Media-for-Quarrying-and-Recycling-25-1.pdf (excerpt)
- [M18] US screen media catalog, "Productivity Tools" (2013), publisher not named in the extract:
  https://tcw-website.s3.amazonaws.com/uploads/press_release_item/attachment/39/CATALOG-040813.pdf (excerpt)
- [M19] Geha Laverman, screen systems: https://www.geha-laverman.com/en/product-range/screen-systems/
- [M20] Cleveland Vibrator, "What You Need to Know About Screening Media – Part Deux" (2015):
  https://solutionsinmotion.clevelandvibrator.com/what-you-need-to-know-about-screening-media-part-deux/
- [M21] HMB Engineering, hook strip for vibrating screens:
  https://www.hmbwiremesh.com/product/hook-strip-for-vibrating-Screens-wire-mesh
- [M22] Hendrick Manufacturing, mining and aggregate:
  https://www.hendrickcorp.com/perforated/markets/mining-aggregate/ (excerpt)
- [M23] Major, Screen maintenance pocket guide (2307):
  https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf (excerpt)
- [M24] W.S. Tyler, *Wire Cloth Handbook*:
  https://oh.haverboecker.com/wp-content/uploads/2024/05/WSTyler-WIre-Cloth-Handbook.pdf (excerpt)
- [M25] Major, custom hooks sales sheet:
  https://www.majorflexmat.com/wp-content/uploads/2026/10/MAJOR_HOOKS_SALESHEET_en.pdf (excerpt)
- [M26] Deister Machine, *General Screen Information*:
  https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf (excerpt)
- [M27] Sandvik, "The latest Sandvik modular screens":
  https://www.rockprocessing.sandvik/en/the-knowledge-hub/screening-solutions/all-about-screens/the-latest-sandvik-modular-screens/
- [M28] Brimonn, punch plate: https://www.brimonn.co.uk/products/perforated-plate/
- [M29] Harpscreen, trommel and punch plate: https://www.harpscreen.com/trommel-screens/ ;
  https://www.harpscreen.com/punch-plate-screens/ (excerpt)
- [M30] Lutze Group, tensioned screening media:
  https://www.lutze-group.com/rock-minerals-processing/screening-media/tensioned-screening-media
- [M31] Produtiva, perforated plate screens type R-T:
  https://www.produtiva.net/v4/en/products/perforated-plate-screens/perforated-plate-screens-type-r-t/
- [M32] [S] Diamond Equipment Group (Linatex distributor), Linatex screen media:
  https://www.diamondequip.com/linatex/linatex-screen-media-products/
- [M33] Hardox Wearparts, screens: https://hardoxwearparts.com/find-your-wear-part/wear-part/screens/
- [M34] [S] Mining Magazine, "Hooked engineered screen media from Haver & Boecker" (2016-10-07),
  paywalled; the induction-heating claim came from a search summary:
  https://www.miningmagazine.com/plant/news/1263655/hooked-engineered-screen-media-haver-amp-boecker
- [M35] Compass Wire, aggregate products brochure:
  https://www.compasswire.com/wp-content/uploads/2019/10/AGGREGATE-PRODUCTS-BROCHURE-12-18.pdf (excerpt)
- [M36] Strudex (China), tension installation screen panels (one source):
  https://www.miningstrudex.com/Superior-Stability-Speed-Strudex-Tension-Installation-Screen-Panels-pd559013348.html
- [M37] DH2 Vibrette manual (Processco host):
  https://processco.net/web/images/42-9301%20560%20DH2%20VIBRETTE%20Manual.pdf (excerpt)
- [M38] Metals Inc. catalog (older perforator ordering pages):
  https://www.metals-inc.com/metals-catalog.pdf (excerpt; download incomplete)
- [M39] Multotec, fastening systems: https://www.multotec.com/en/fastening-systems-and-accessories ;
  rubber screening systems: https://www.multotec.com/public/uploads/files/media_files/file_1f0975d2cdedccbac5692d27de9622af.pdf
- [M40] Polydeck, METALDEX: https://polydeck.com/products/screen-media/metaldex/
- [M41] Polydeck, PipeTop II brochure: https://cdn2.hubspot.net/hub/121794/docs/pipe_top_brochure.pdf
- [M42] Rockshield, brochure (2023):
  https://rockshieldrubber.com/wp-content/uploads/2023/04/RockshieldBrochure_Digital-copy.pdf (excerpt)
- [M43] Küper, tensioned screen panels: https://kuepergermany.com/en/portfolio/tensioned-screen-panels/
- [M44] GrinderCrusherScreen, warranty: https://www.grindercrusherscreen.com/pages/warranty (excerpt)

Steel producer
- [W1] SSAB, bolting liners:
  https://www.ssab.com/en/support/how-to-design/wear-design/wear-design/attaching-liner-plates/bolting-liners
- [W2] SSAB, pre-loading bolted joints:
  https://www.ssab.com/en/support/how-to-design/wear-design/wear-design/attaching-liner-plates/preloading-bolted-joints
- [W3] SSAB, stud welding:
  https://www.ssab.com/en/support/how-to-design/wear-design/wear-design/attaching-liner-plates/stud-welding
- [W4] SSAB, *Welding of Hardox*, 103-EN V4 2026:
  https://www.ssab.com/-/media/files/en/hardox/welding-of-hardox-wear-plate-103env4-2026.pdf (excerpt)
- [W5] SSAB, wear design, attaching liner plates (welds):
  https://www.ssab.com/en/support/how-to-design/wear-design?tpc=Attaching-liner-plates (excerpt)
- [W6] SSAB, *Welding Handbook* ed. 2, §8.6-8.8:
  https://www.ssab.com/-/media/Handbooks/Welding%20Handbook/ssab-welding-handbook-ed2.pdf (excerpt)
- Bending data, radii and the force formula: SSAB *Bending Hardox* 105-En V3
  https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf and
  SSAB Americas AR400F https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f ,
  as tabulated in R34-FE §1.1 and §1.4 (not re-read this session).

Patents
- [P1] Creusot-Loire Industrie, EP 0505239 A1 (1992), *Procédé de fabrication de grilles de crible*:
  https://data.epo.org/publication-server/rest/v1.2/patents/EP0505239NWA1/document.html
- [P2] Cambridge Wire Cloth, US 2,271,900 (1942), *Screen*: https://www.freepatentsonline.com/2271900.html
- [P3] Deister Machine, US 4,137,157 (1979), *Screen tension assembly*:
  https://www.freepatentsonline.com/4137157.html ; https://patents.google.com/patent/US4137157
- [P4] US 4,028,230 (1977), *Vibratory separator screen and method of manufacture*:
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4028230 (excerpt via search summary)
- [P5] Conn-Weld Industries, US 4,840,728 (1989), *Vibrating screening apparatus*:
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4840728
- [P6] Trelleborgs Gummifabriks, US 3,608,719 (1971), *Self-supporting screens*:
  https://www.freepatentsonline.com/3608719.html
- [P7] Allis-Chalmers, US 2,217,920 (1940), *Screen hook strip*:
  https://www.freepatentsonline.com/2217920.html

Literature
- [L1] M. Archer, *Increasing the Lifespan of a Vibrating Screen by Crack Prevention*, University of
  Queensland (2011): https://espace.library.uq.edu.au/view/UQ:357489
- [L2] S. Cong et al., "Analysis of Cracking Causes of A Vibrating Screen Excited Beam", J. Phys.
  Conf. Ser. 2881 (2024) 012006:
  https://www.researchgate.net/publication/385407565_Analysis_of_Cracking_Causes_of_A_Vibrating_Screen_Excited_Beam
- [L3] F. Yan, H. Lu, L. Xiao, "Fatigue life prediction of cracked cross beam of mining linear
  vibrating screen under cyclic load", Sci. Rep. 14:19631 (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11343887/
