# Verification: R37 deck tensioning (2026-12-05)

Research for a small US maker of replacement screen media on how vibrating screen decks tension side- and end-tension media, the bolt torques and spacings makers publish, and the load that puts on a hook-strip weld. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R34 to R36, and "the
fabricator" in the text is the reader. Links to copies on document-sharing sites were removed
before filing; the text names each document. The receiving session checked these at their
sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| Deister's recommended nut torque: 125 and 220 lb-ft for 5/8 and 3/4 in Grade 5 bolts, 200 and 375 lb-ft for Grade 8 | verified | [Deister, General Screen Information](https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# How screen decks tension the media, and what that does to a welded hook strip

The question: how do vibrating screen decks tension side-tension and end-tension screen media,
what bolt sizes, torques, spacings, forces, rail profiles and clamp-bar shapes do the screen makers
publish, and what force and stress range does that put on a 3/16 in fillet weld holding a 3/16 in
A36 hook strip to perforated plate?

Conventions. Every source was read on 2026-12-05 (the brief is dated 2026-12-04; this session ran
a day later). Bracketed tags resolve to URLs in Sources. [S] marks a secondary source: a dealer, an
aftermarket supplier, a trade magazine, or a maker's document found only on a document-sharing or
dealer host. "(inference)" marks reasoning no source states. "(one source)" marks a figure only one
source gives. "(excerpt)" marks a source read only through a search engine's extract of the page.
Prior work is cited by file and section, not repeated: R33-SM is
`research/runs/2026-12-04-R33-screen-media.md`; R36-HWF is `...R36-hook-weld-fatigue.md`;
R36-HD is `...R36-hook-designs.md`; R36-WSH is `...R36-wire-screen-hooks.md`, all under
`/home/user/claude-code-skills/research/runs/`. "The fabricator" is the reader.

## Summary

1. **No screen maker read publishes a hook force or a tension per inch for side-tensioned media.**
   They publish bolt sizes, a general torque chart, bolt spacing, and "drum tight". Deister's
   torque chart gives 125 lb-ft for a 5/8 in Grade 5 nut and 220 lb-ft for a 3/4 in Grade 5,
   200 and 375 lb-ft for Grade 8 [D1]. Terex's chart, which Cedarapids and Simplicity use, gives
   maximum torques of 150 and 266 lb-ft dry for 5/8 and 3/4 in Grade 5, and prints the clamp load
   beside them: 14,408 and 21,293 lb [T1]. W.S. Tyler's patented rail uses a 3/4 in carriage bolt
   [H4]. Major and Haver put tension bolts 12 in apart [MJ1][H1]. Terex Simplicity says tightening
   cloth "is an art more than a science" [T3][S]; Major says it is "impossible to give an average
   torque" (R36-WSH §3).
2. **Those published numbers put about 500 to 2,500 lb on every inch of hook edge (inference,
   §8.1).** A 5/8 or 3/4 in bolt at the makers' torques, with a nut factor of 0.2, gives 12,000 to
   30,000 lb of preload. Spread over 12 to 24 in of rail, that is 500 to 2,500 lb per inch, before
   any loss in the rail's lever. R36-HWF §1.4 assumed 1,000 lb per inch; the published hardware
   brackets that figure. On a 3/16 in strip this is a mean membrane stress of 2.7 to 13 ksi and a
   mean shear of 1.9 to 9.4 ksi on two 3/16 in fillets.
3. **While the clamp holds, the weld's stress range is a few hundred psi; a loose or levering hook
   is what crosses the fatigue thresholds (inference, §8.2 to §8.4).** Panel inertia at ±5 g puts a
   range of 15 to 100 lb per inch on the hook edge for 3/8 to 1-1/4 in plate on 4 to 8 ft decks:
   0.06 to 0.38 ksi on the throat, against AISC thresholds of 2.6 ksi (E′) to 16 ksi (B)
   (R36-HWF §2.2). But if a worn or wrong rail moves the line of pull 1/4 in off the strip, every
   100 lb per inch of fluctuating force becomes 4.3 ksi of bending range in the 3/16 in strip, at
   Category E's 4.5 ksi threshold. If the clamp is lost altogether, the range can approach the
   full clamp force, 2.7 to 13 ksi in the strip. That is Major's "lever effect" put in numbers
   [MJ1].
4. **The rail decides the load path, so hook geometry matters as much as weld size.** Terex
   specifies a 45 degree side-tension hook "limited to 7/8 in (22 mm) from inside bend", and an
   end-tension hook formed 180 degrees "to fit over 3/8 in (10 mm) edge or clamp" [T1]. Deister
   forms its ledge angles to 94 degrees "to provide the correct interlocking fit between tension
   plate, screen cloth hook strip, and the supporting ledge angle" [D2]. A 1990 patent wants the
   bolt to pull "within about 10 degrees of straight" [P1]; Major wants the bolt "on a downward
   angle" and warns that a rail "at an excessive angle" pushes down instead of out [MJ1]. A 3/16 in
   strip yields at about 6,750 lb per inch in pure tension, but at only 1,600 lb per inch if the
   pull is 0.1 in off its center line (inference, §8.3): within reach of a Grade 8 bolt
   overtightened on a 12 in pitch.
5. **Retension after the first hours, then check weekly.** Terex Simplicity: retension after the
   first 4 h, and every 4 h until the stretch is gone [T3][S]; Deister: check bolts after about one
   day and cloth tension weekly [D1]; Geha: check side-tension bolts after one hour of screening
   [G1]; Haver: retension "a few hours after service" [H3]; Major: check the installation at least
   once a week [MJ3]. For perforated plate, which does not stretch, the early retension takes up
   seating of the hooks, rails and crown-bar rubber, not stretch (inference).

## 1. The three ways a deck holds media

| Method | How the force is applied | Typical media | Sources |
|---|---|---|---|
| Side tension (cross tension) | A tension rail (clamp rail, clamp bar, tension plate, take-up rail) sits inside the hook on each side; bolts through the side plate pull it out and down, so the media is drawn over a crowned set of bars | Woven wire, self-cleaning wire, side-tension rubber and urethane, hooked perforated plate | [D1][D2][T1][H4][MJ1] |
| End tension | Hooks at the feed and discharge ends; one end over a fixed bar or anchor angle, the other over a curved ("banana") tension bar pulled by bolts, disc-spring capsules or hydraulic rams | Harp and piano wire, wire cloth on bottom decks | [T1][G1][MO1][MC1][T5][T6] |
| Bolt-down or clamp-bar (hold-down) | Flat plate bolted through countersunk holes, or held by bars bolted over its edges and center | Flat perforated plate, steel-backed rubber, pre-tensioned panels | [D1][A1][S2]; R36-HD §2.5-2.6 |

The rail pulls the hook "down toward the deck frame and outward toward the side plate" [H4]. Haver:
the camber "gives the section the down-and-out tensioning required to keep it in place" [H2]. Hooked
perforated plate goes on side-tension decks with the same rails as wire; Deister names its heavy
duty assembly "for heavy wire cloth or perforated plate with hook strips" [D1][D2].

## 2. Side-tension rails and hooks, by maker

| Maker | Rail (clamp bar) | Hook the rail expects | Bolt angle and fit | Source |
|---|---|---|---|---|
| Deister | "Tension plates of exclusive design"; "stronger curved tension plates" so "fewer tension assemblies are required"; options with rubber wear surface, "1/4 x 1-1/4 manganese steel wear surface", or AR formed wear plates welded on | Hook strips on cloth or plate | "Ledge angles are formed to 94 degrees" to stop "pinching or 'rocking-up' of the screen cloth in the hook-strip area" | [D2] |
| Terex (Cedarapids TSH, TSS, FSG) | 4 ft and 5 ft clamp bars; TSV: "4 ft (1219 mm) clamp bars with spherical washer tensioning system"; "5 ft wire clamp bars (620 and 720 models)" | Side tension: "45 Hook is angled 45 degrees. Hook length is limited to 7/8 in (22 mm) from inside bend"; 45R, one up and one down, for divided decks | Spherical washer or wedge | [T1][T2] |
| Terex Simplicity | "take-up rails with carriage bolts or wedge assemblies" | Hook strip "must be in firm contact with the deck ledge angle. If hook strip moves up during tensioning, then cloth will not seat properly" | Clearance between side plate and hook strip | [T3][S] |
| W.S. Tyler, Haver & Boecker Niagara (Ty-Rail) | Bent-sheet rail with four portions: a short lower lip that enters the hook, two intermediate bends, and an upper end that bears on the side plate (a lever). "Three-bend design ... evenly distributes tension forces across the full length of screen hook" | "Generally U-shaped" hook; lip bears on the hook's intermediate portion | Angle box outside the side plate sets the bolt's downward line; 4 bolts per rail; rails 48 and 60 in with 12 in bolt spacing | [H4][H5][H1][H6][S] |
| Telsmith (Astec) Vibro-King TL | Side-tension deck for wire up to 1/2 in diameter; QuickLok "double wedge" tension wedges optional | 5 and 6 ft: single crown, "hook up / hook up"; 7 and 8 ft: double crown, "hook up / hook down" | Wedge or bolt | [A1][A2][S] |
| Astec Valu-King incline | Crowned frame, hooks both up | | | R36-HWF §1.1 |
| Superior Guardian | "Take-Up Rails 4 ft standard", "optional 5-ft take-up rails on 20-ft screen" | Side-tension single crown decks | "Spherical washer for take-up bolts"; wedge take-ups optional | [SU1][S][SU2][S] |
| KPI-JCI | Side-tensioned cloth on Series 71 screens; "Wedge Bolts (for screen cloth retention)" optional | | | [A3][S] |
| Patent, Herren (1991) | Steel rail "preferably no greater than about 4 inches" high, "about 2 inches" wide; lower leg "about 1.5 inches or more"; anchors 12, 16 or 20 in apart; rails 4 to 10 ft | Up-turned flange must not touch the anchor | Bolt should "pull straight (or within about 10 degrees of straight)"; joining the upper and lower sections "at a 45 degree angle" is not enough | [P1] |
| Patent, Hannon (1979), heated screens | Aluminum extrusion with a wedge bar | Hook flange with "included angle of approximately 45 degrees" | Bolts draw the rail to the frame | [P2] |
| Aftermarket rails (Western Group, US) | "4 ft, 2-5 holes for both 5/8 in and 3/4 in bolts"; poly- or rubber-covered options | | Aligning, spherical and flat washers | [W1] |
| Aftermarket rails (Australia) | 1,220 mm long, 6 mm or 8 mm thick, 3 holes; heavier 15 and 16 mm rubber or urethane covered bars | | | [I1][AEG1][S] |

Two hook-clearance figures bracket the fit: W.S. Tyler wants "a minimum of 1/2 in clearance between
each hook and side plate" [H7]; Major wants 1 in [MJ1]. Haver's rule is outside-hook width equals
the inside width between side plates less 1.5 in, so 3/4 in each side [H2]. Haver's side-tension hook
tolerance on width is 0 / −(8 + d) mm, d the wire diameter [H3].

## 3. Tension bolts: diameter, grade, torque and spacing

| Maker or source | Bolt | Grade | Torque or tension rule | Spacing | Source |
|---|---|---|---|---|---|
| Deister, general screen information | 7/16-7/8 in chart | 5 and 8 | Grade 5: 45, 65, 125, 220, 325 lb-ft for 7/16, 1/2, 5/8, 3/4, 7/8 in. Grade 8: 55, 100, 200, 375, 475 lb-ft. Heavy duty tensioner is a "swivel washer and hex nut" | Not given | [D1] |
| Terex (Cedarapids, Simplicity, Canica) torque chart | 1/4-3 in | 2, 5, 8 | "Maximum torque values are based on 75 % of the specified proof strength"; 5/8-11 Grade 5: 150 lb-ft dry, 115 lube, clamp 14,408 lb; 3/4-10 Grade 5: 266 / 205, 21,293 lb; 5/8 Grade 8: 212 / 163, 20,340 lb; 3/4 Grade 8: 376 / 289, 30,060 lb | Clamp bars 4 or 5 ft | [T1] |
| Cedarapids parts list 3144HS | "Carriage Bolt, 5/8 in x 4-1/2 in", 5/8 flat washer, hex nut | Not stated | | "As Req" | [T4][S] |
| W.S. Tyler side-tension patent | Carriage bolt, 0.75 in shank, 5.5 in long; flange nut 1.62 in wide | Not stated | Not stated | Four per rail | [H4] |
| Haver Ty-Rail | Not stated | | | 12 in on 48 and 60 in rails | [H1] |
| Major Pocket Guide | Not stated | | "Bolts and nuts"; no wedge bolts on self-cleaning media; no spring-loaded bolts; sequence from the center out, both sides at once ("3, 1, 2, 4 or 4, 2, 1, 3, 5") | "never more than 12 in or 305 mm apart"; "Only two bolts on clamp rail ... results in improper tensioning" | [MJ1] |
| Eagle Crusher (portable plant maker) | Not stated | Not stated | Cloth of 3/8 in wire or smaller: 150-160 lb-ft; 1/2 in wire and larger: 180 lb-ft | Not stated | [E1] |
| Western Group (aftermarket) | Allis-Chalmers / Svedala style: slotted 3/4 x 5-7/8 in; universal: slotted 3/4 in, 4-3/4 to 7-5/16 in long; Deister style: slotted 3/4 x 7-3/8 in with rubber tension spring; Cedarapids and El-Jay style: slotted 5/8 x 5 in with 7/8 in ID spherical washer and wedge. "Shaker bolts" 1/2 x 6, 5/8 x 4-1/2, 5/8 x 6, 3/4 x 5, 3/4 x 6 in | "Fully heat-treated" | Not stated | | [W1] |
| Quarry magazine (Australia) | | | Prefers domed washers to springs | "Some screen box manufacturers have only two bolts for a 1220 mm long clamp bar, while others may have three or four ... Ideally ... 300 mm centres" | [Q1][S] |
| Mogensen | Metric | 8.8 | General torque chart only (M16: 182 N·m, 134 lb-ft; M20: 355 N·m, 262 lb-ft); cloth "drum tight", "DO NOT OVER-TIGHTEN" | | [MO1][S] |
| Sandvik (rubber and polyurethane tensioned media) | Not stated | | Proper tension when the cloth can be lifted "with light force (between 5N and 20N)" to leave "a 5mm to 8mm space" above the capping rubber; tighten "a few turns at a time", lock with a counter nut or spring washer | | [S1] |

What these say together: no maker read gives a torque for the screen tension bolts themselves. The
torques in the table are general fastener charts (Deister, Terex, Mogensen) or one plant maker's
field rule (Eagle Crusher). Terex says its chart applies "unless specific torques are given in our
equipment manual" [T1].

## 4. Springs, wedges, disc springs and hydraulics

| Device | Maker and setting | Force published? | Source |
|---|---|---|---|
| Steel coil spring ("automatic") | Deister, fine and medium cloth or "light weight perforated plate": compress until "approximately 1 7/8 in between the spring socket and the spring washer" | No | [D1][D2] |
| Rubber spring and wedge | Deister: compress "until there is approximately 7/8 in from outside face to face"; Deister patent US 4,137,157 uses "rubber or neoprene" with a wedge in a slotted stud | No | [D1][P3] |
| Wedge on slotted bolt | Terex Simplicity, Cedarapids TSV, Telsmith QuickLok, KPI-JCI, Finlay "quick wedge tensioning" on top and middle decks; Rock Industries patent C-shaped wedge (1975) | No | [T3][S][T2][A2][S][A3][S][T6][P4] |
| Disc-spring capsule | McLanahan MD: tighten "until the piston of the capsule is completely contracted ... Do not over tighten"; Mogensen: "colour coded disc spring unit" matched to aperture; M-I patent: 16 Belleville washers give "a predetermined, precise tension" | No | [MC1][MO1][S][P5] |
| Spring cartridge, fine screens | Derrick Ramp-Lok: "each assembly provides 900 lbs. tension for a total of 3600 lbs. per screen panel"; AirKwik tool "1179 lbs. of force with 100 psi" | **Yes** (one source) | [DR1][S] |
| Hydraulic | Powerscreen Chieftain 1400 bottom deck: rams pull the tension bar; "Absolute maximum tension is obtained when the screen tension bar is parallel with the hook"; Finlay 683, 694+, 873 and Magna MT6S: hydraulic end tension on the bottom deck; Roppo patent: hydraulic rams on the clamp rail, "pressure valves to control the force" | No | [T5][S][T6][P6] |
| Ratchet | Sandvik QA451, QA442 "Tensioning system: Ratchet" | No | [S3] |

The makers split on springs. Deister makes springs its standard for fine cloth and light plate [D1].
Major says to "Replace spring-loaded bolts with regular bolts and nuts", because they cause "irregular
tensioning as screen box vibrates" [MJ1]. The Quarry article agrees: "Unless the springs are fully
compressed, the screen cloth will pull on the clamps" [Q1][S]. For heavy cloth and hooked plate every
maker read uses a solid bolt with a spherical or swivel washer [D1][D2][T2][SU1][S].

The patents name the weakness of torque. Roppo (2011): "there is no precise way, in the absence of
using a torque wrench, for determining how much tensioning force is applied to the draw bolts.
Frequently, this method results in side clamp rails ... which are unequally tensioned", and "on a
machine having three screens, there is usually at least twenty four draw bolts" [P6].

## 5. Crown height and crown-bar spacing

| Source | Media | Crown or bar figure | Source |
|---|---|---|---|
| Metals Inc. catalog (IPA default) | Perforated plate 3/16 in and heavier | 1/2 in crown for 3 or 4 ft wide screens; 3/4 in for 5 ft; 1 in for 6 ft and wider, measured at the centerline | [MI1]; R33-SM §1.5 |
| Major crown deck adapters | Wire (FLEX-MAT) on converted flat decks | Bars at 12 in centers. Adapter heights from one side: 4 ft: 1, 1-1/4, 1 in; 5 ft: 1-1/4, 1-7/8, 1-7/8, 1-1/4; 6 ft: 1-3/16, 1-7/8, 2-1/8, 1-7/8, 1-3/16; 7 ft: 1, 1-3/4, 2-1/8, 2-1/8, 1-3/4, 1; 8 ft: 1, 1-11/16, 2-1/8, 2-1/4, 2-1/8, 1-11/16, 1 | [MJ2][S] |
| Major Pocket Guide | All tensioned media | "Cross bar is flush with hook lip"; J-bolts holding media down indicate "an inadequate crown"; crown bar rubber "same style, thickness and hardness" | [MJ1] |
| Major, crown curve | All tensioned media | String test corner to corner; too low a crown lets media flap, too high wears the edges | [MJ4] |
| Deister | Wire and plate | "Support spacing is governed by size of opening and shape of screening media"; 7, 8 and 10 ft: double crown with split cloths | [D2] |
| Terex | Wire | "Interior cross wire clusters are normally spaced 12 in (305 mm)" | [T1] |
| Astec Vibro-King TL | Wire | Single crown at 5 and 6 ft, double crown at 7 and 8 ft | [A1] |
| Metso | Rubber tension mats | Center hold-downs for widths of 1,300 mm or more | [ME1] |
| Sandvik WK pre-tensioned panels | Rubber, urethane on crowned decks | Side hold-down "Max. c/c 360 mm"; "Max. width without centre hold down 1500 mm" | [S2] |

The crowns differ by media (inference). The plate defaults put 1/2 to 1 in of crown at the
centerline [MI1]. Fitting a parabola through Major's adapter heights gives roughly 1 in of crown on
a 4 ft deck and about 2 in on 5 to 8 ft decks, relative to the hook line (inference; the adapter
sheet does not give the hook-ledge height). A preformed plate and a wire cloth do not need the same
deck, and the plate's own crown should match the deck's (inference).

## 6. End-tension bars, clamp bars and hold-downs

| Item | Published shape or size | Source |
|---|---|---|
| Terex end-tension hook | "Square Hook is formed 180 degrees, able to fit over 3/8 in (10 mm) edge or clamp" | [T1] |
| End-tension bar | Curved "banana" bar whose convex side fits the hook's concave side; "Proper tension is attained by straightening tensioning bar" | [G1]; Major's "curved tensioning bar installed in reverse" fault [MJ1] |
| Powerscreen Chieftain 1400 | Hydraulic tension bar; maximum tension when the bar is parallel with the hook; side-tensioned impact mesh held by clamps with quick-release pins | [T5][S] |
| Geha end and side | "ZS type flat tensioning hook with tensioning bolts", M12-M16 | R36-HD §1 |
| Center hold-down bar (aftermarket, Australia) | Steel 1,216 mm x 50 mm x 12 mm, 5 holes; rubber 1,220 x 90 x 30 or 75 x 50 | [AEG1][I1][S] |
| Deister tension-plate wear surface | 1/4 x 1-1/4 in manganese steel | [D2] |
| Sandvik WK | Side and center hold-downs; side hold-down at most 360 mm centers | [S2] |
| Clamp-bar decks for flat plate | Conn-Weld C-type clamp, Powerscreen and Finlay punch-plate clamps | R36-HD §2.6 |

No end-tension clamp-bar cross-section with dimensions was found from a US OEM (Not found).

## 7. Inspection and retensioning intervals

| Maker | After installation | In service | Source |
|---|---|---|---|
| Terex Simplicity | "Adjust new screen cloth after the first four (4) hours"; "re-tensioned approximately every four hours until all stretch is removed" | Daily: "Check the screen cloth for wear and proper tension", "Check all bolts for tightness" | [T3][S] |
| Deister | "All bolts should be visually checked for tightness after approximately one day" | Weekly: screen cloth tension, wear on media and tension plates, loose bolts | [D1] |
| Geha Laverman | Side tension: "Check all tensioning bolts after one hour of screening"; end tension: "re-checked every few hours within first two days" | "At the beginning of every shift" (end tension) | [G1] |
| Haver & Boecker | "Re-tension ... a few hours after service" | Check torque; "a bolt in every hole" | [H3][H2] |
| Major | Retension per media | "At least once a week" | [MJ3] |
| Eagle Crusher | "Re-torque new screen cloth after initial 4 hours" | "Check tension regularly throughout the first week" | [E1] |
| Mogensen | "May stretch during the first few hours of use" | "Periodically re-tensioned" | [MO1][S] |
| DH2 Vibrette (fine screener) | 30-40 min, then 24 h | Bolts at two weeks: "Loose bolts break" | [DH2][S] |
| Powerscreen Chieftain 1400 | | Screen mesh tension "Check / Tighten" in the 10 h / 50 h schedule (column not legible in the copy read) | [T5][S] |

## 8. What the published hardware does to a 3/16 in hook strip (inference)

Everything in this section is arithmetic on the figures above, marked inference. The joint is the
one in R36-HWF §1.4: a 3/16 in A36 strip lapped on the plate edge with a 3/16 in fillet on each
edge of the lap, each with a 0.133 in throat (0.707 × 3/16), the pull transverse to both welds.

### 8.1 Force per inch of hook edge

Bolt preload F = T / (K × D), with T the torque in lb-in, D the diameter and K the nut factor. Terex's
chart implies K = 0.20 dry and 0.15 lubricated (check: 266 lb-ft × 12 / (0.2 × 0.75 in) =
21,280 lb against its 21,293 lb) [T1]. The force per inch of edge is q = η × F / s, with s the bolt
spacing and η the rail's lever efficiency. η = 1 is an upper bound; a rail that bears on the side
plate above the bolt, as Tyler's does [H4], passes less than the bolt force to the hook. The table
uses η = 1.

| Bolt and torque | Preload, lb (K = 0.2) | q at 12 in, lb/in | q at 16 in | q at 24 in | Strip mean stress, ksi (12 / 16 / 24 in) | Throat mean shear, ksi (12 / 16 / 24 in) |
|---|---|---|---|---|---|---|
| 5/8 in Gr 5, 125 lb-ft (Deister) | 12,000 | 1,000 | 750 | 500 | 5.3 / 4.0 / 2.7 | 3.8 / 2.8 / 1.9 |
| 5/8 in Gr 5, 150 lb-ft (Terex max dry) | 14,400 | 1,200 | 900 | 600 | 6.4 / 4.8 / 3.2 | 4.5 / 3.4 / 2.3 |
| 5/8 in Gr 8, 200 lb-ft (Deister) | 19,200 | 1,600 | 1,200 | 800 | 8.5 / 6.4 / 4.3 | 6.0 / 4.5 / 3.0 |
| 3/4 in, 150 lb-ft (Eagle; diameter assumed) | 12,000 | 1,000 | 750 | 500 | 5.3 / 4.0 / 2.7 | 3.8 / 2.8 / 1.9 |
| 3/4 in, 180 lb-ft (Eagle; diameter assumed) | 14,400 | 1,200 | 900 | 600 | 6.4 / 4.8 / 3.2 | 4.5 / 3.4 / 2.3 |
| 3/4 in Gr 5, 220 lb-ft (Deister) | 17,600 | 1,467 | 1,100 | 733 | 7.8 / 5.9 / 3.9 | 5.5 / 4.1 / 2.8 |
| 3/4 in Gr 5, 266 lb-ft (Terex max dry) | 21,280 | 1,773 | 1,330 | 887 | 9.5 / 7.1 / 4.7 | 6.7 / 5.0 / 3.3 |
| 3/4 in Gr 8, 375 lb-ft (Deister) | 30,000 | 2,500 | 1,875 | 1,250 | 13.3 / 10.0 / 6.7 | 9.4 / 7.1 / 4.7 |
| 7/8 in Gr 5, 325 lb-ft (Deister) | 22,286 | 1,857 | 1,393 | 929 | 9.9 / 7.4 / 5.0 | 7.0 / 5.3 / 3.5 |

Spacings: 12 in from Major and Haver [MJ1][H1]; 16 in is three bolts on a 4 ft rail; 24 in is two,
which Major and Quarry call too few [MJ1][Q1][S]. The nut factor moves these numbers a lot: for a
3/4 in bolt at 220 lb-ft, K = 0.15, 0.20, 0.25 and 0.30 give 23,500, 17,600, 14,100 and 11,700 lb.
A spherical washer on a rough casting likely runs at the high-K end (inference). A bolting firm
found torque-tightened vibrating screen bolts 30-40 % below specification, with another 30-40 %
bolt-to-bolt scatter [B1][S]. So the hook force at a given torque is uncertain by about a factor of
two, and the table's figures are upper-middle estimates.

These are **mean** stresses. In an as-welded joint, mean stress barely affects fatigue
(R36-HWF Summary 6). Static capacity is not close: two 3/16 in E70 fillets have a nominal shear
strength of about 11,100 lb per inch (0.6 × 70 ksi × 0.133 in × 2), and the strip yields at 6,750 lb
per inch in pure tension.

### 8.2 Stress range while the clamp holds

The fluctuating load on a clamped hook is the panel's inertia. Per inch of edge, each hook carries
half the panel width; R36-HWF §1.4 did one case. With 40 % open area (steel 40.8 lb/ft² per inch of
thickness), ±5 g, and the whole reversal assumed to pass through the hook (an upper bound, since the
crown bars carry the downward half):

| Plate | Weight, lb/ft² | 4 ft deck: range, lb/in / throat ksi | 6 ft deck | 8 ft deck |
|---|---|---|---|---|
| 3/8 in | 9.2 | 15 / 0.06 | 23 / 0.09 | 31 / 0.12 |
| 1/2 in | 12.2 | 20 / 0.08 | 31 / 0.12 | 41 / 0.15 |
| 3/4 in | 18.4 | 31 / 0.12 | 46 / 0.17 | 61 / 0.23 |
| 1 in | 24.5 | 41 / 0.15 | 61 / 0.23 | 82 / 0.31 |
| 1-1/4 in | 30.6 | 51 / 0.19 | 76 / 0.29 | 102 / 0.38 |

Membrane stress in the strip is 1.4 times the throat figure (0.06 to 0.54 ksi). Every case is far
below the AISC thresholds in R36-HWF §2.2: 16 ksi (B, continuous longitudinal fillet), 10 ksi (C,
transverse fillet toe), 4.5 ksi (E, stitch ends), 2.6 ksi (E′), and the 8 ksi floor for shear on the
throat (Category F). It is also below the IIW knee values of 4.2 to 7.6 ksi (R36-HWF §2.4).

The peak edge load is also small next to the clamp. On 1-1/4 in plate on an 8 ft deck, the uplift
at 5 g is about 4 × 10.2 = 41 lb per inch, against 500 to 2,500 lb per inch of clamp, of which even
a 10 degree downward pull supplies 90 to 430 lb per inch (inference). A heavy plate stays seated if
the clamp holds.

One deck limit bears on this: Superior's 2016 Guardian horizontal screen sheet gives "Max. Media
Weight 8 lb/ft² (383 pascal)" [SU1][S]. Perforated plate of 3/8 in at 40 % open area already weighs
9.2 lb/ft² (inference). A heavy plate on a deck rated for wire cloth loads the deck, the rails and
the bolts beyond what the maker planned.

### 8.3 Stress range when the rail levers the hook

A worn, dimpled, wrong or upside-down rail does not pull along the strip; it pulls at an offset
[MJ1][H2][Q1][S]. An offset e between the line of pull and the strip's center line adds a bending
stress 6 q e / t² = 171 × q × e psi per inch of edge (q in lb per inch, e in inches) for t = 3/16 in.
Applied to the fluctuating part of the load:

| Fluctuating load, lb/in | e = 0.10 in | e = 0.25 in | e = 0.50 in |
|---|---|---|---|
| 50 | 0.9 ksi | 2.1 ksi | 4.3 ksi |
| 100 | 1.7 ksi | 4.3 ksi | 8.5 ksi |
| 200 | 3.4 ksi | 8.5 ksi | 17.1 ksi |

At e = 1/4 in, 100 lb per inch of fluctuation, the range of a 1-1/4 in plate on an 8 ft deck, reaches
Category E's 4.5 ksi. At 200 lb per inch it passes Category C's 10 ksi. The same offset cuts the
static capacity: the strip yields at 6,750 lb per inch with no offset, about 2,600 at 0.05 in, about
1,600 at 0.10 in and 750 at 0.25 in (combined membrane plus bending reaching 36 ksi). A Grade 8
3/4 in bolt at 375 lb-ft on a 12 in pitch, 2,500 lb per inch, would yield the strip at the bend
with any offset over about 0.05 in. This fits the field report that tension "past spec" snaps hooks
(R36-WSH §3) and Major's warnings about worn rails, rail angle and the "lever effect" [MJ1].

### 8.4 Stress range when the clamp is lost

If a bolt loosens, the hook is no longer preloaded. The range at the weld is then set by impact and
by the hook re-seating, not by the old preload. An upper bound is the full clamp force cycling, as in
R36-HWF §1.4: 2.7 to 13 ksi in the strip and 1.9 to 9.4 ksi on the throat from §8.1. That is above
the Category E′ and E thresholds (2.6 and 4.5 ksi) in almost every case. The pull is transverse to
the welds, so the continuous weld's governing details are the transverse fillet toe, Category C at
10 ksi, and shear on the throat, Category F with its 8 ksi floor (R36-HWF §2.1-2.2). The 5/8 and
3/4 in Grade 5 cases stay under 10 ksi in the strip and under 8 ksi on the throat; the Grade 8
3/4 in case at 12 in spacing exceeds both. Category B's 16 ksi applies only to stress along the
weld, such as plate bending between supports.

### 8.5 Comparison with R36

| R36-HWF assumption (§1.4) | Published values found here | Verdict |
|---|---|---|
| 3/4 in bolt | Tyler 3/4 in carriage bolt [H4]; Cedarapids 5/8 in [T4][S][W1]; aftermarket 5/8 and 3/4 in [W1] | Confirmed as one of the two common sizes |
| 150 lb-ft | Deister 125-375 lb-ft by size and grade [D1]; Terex maximums 150-376 lb-ft [T1]; Eagle 150-180 lb-ft [E1] | Within the published range, at its low end for 3/4 in |
| K = 0.2, 12,000 lb | Terex's chart is built on K = 0.2 dry [T1] | Consistent |
| Every 12 in | Major maximum 12 in, Haver standard 12 in [MJ1][H1] | Confirmed |
| About 1,000 lb per inch | 500-2,500 lb per inch across the published hardware | R36's figure is mid-range; a Grade 8 3/4 in bolt at Deister's torque gives 2.5 times it |
| Clamped range about 0.15 ksi | 0.06-0.38 ksi across 3/8-1-1/4 in plate and 4-8 ft decks | Confirmed; larger only on heavy plate and wide decks |

## What this means for the fabricator

1. **Design the hook to the rail, not just the weld.** Match the deck maker's hook: Terex's is
   45 degrees with at most 7/8 in from the inside bend, or 180 degrees over a 3/8 in bar for end
   tension [T1]. Keep the strip lying flat in the lap, with no gap the rail can lever open
   (inference from §8.3). Ask the customer for the make, model and rail style, as Major and Haver do
   [MJ1][H2].
2. **The weld is not the weak link while the deck is maintained.** A continuous 3/16 in fillet on
   each side carries the mean clamp load at well under its static strength, and the clamped stress
   range is under 0.4 ksi (§8.1-8.2). The continuous weld is what tolerates a loose clamp:
   its transverse-toe threshold, 10 ksi (C), covers the lost-clamp cases for 5/8 and 3/4 in Grade 5
   bolts in §8.4, while a stitch end's 4.5 ksi (E) covers almost none (R36-HWF §2.5).
3. **Overtorque is a hook hazard.** A 3/16 in strip has little margin once the pull is off its center
   line (§8.3). If the fabricator prints installation guidance, it should name a bolt sequence
   (center out, both sides at once [MJ1]) and warn against impact wrenches and Grade 8 hardware at
   Grade 8 torques on a 3/16 in hook, rather than invent a torque (inference). No maker read
   publishes a hook torque to copy.
4. **Heavy plate needs a deck rated for it.** One horizontal screen is rated for 8 lb/ft² of media
   [SU1][S]; 3/8 in plate at 40 % open area weighs more than that. On thick plate orders, ask for
   the deck's media-weight rating (inference).
5. **Build the retension and inspection steps into the instructions that ship with plate:** recheck
   after the first hours, then weekly; replace worn or bent rails; a bolt in every hole; one rail
   per section; crown-bar rubber renewed [T3][S][D1][MJ1][H2].
6. **A measurement would settle the open question cheaply.** Strain gauges on one hook strip during
   installation and a day of running would give the real preload per inch and the real range,
   replacing §8's factor-of-two uncertainty (inference). See R36-HWF on what range matters.

## Not found or unverified

- **A screen maker's torque for side-tension bolts.** Only general fastener charts (Deister, Terex,
  Mogensen) and one plant maker's field rule (Eagle Crusher) were found. The Terex Simplicity manual
  points to a torque chart in its parts manual, not read [T3][S].
- **A published hook force, tension per inch, or spring force for side-tension decks.** The only
  published tensioner force found is Derrick's 900 lb per fine-screen spring cartridge [DR1][S].
- **Rail profiles with dimensions** from Deister, Cedarapids, Simplicity, Telsmith, KPI-JCI, Metso,
  Sandvik, McLanahan or Superior. Haver's Ty-Rail sheet gives a bolt-pattern sketch (5.38 in,
  4.25 in, 4.88 in, 1.88 in, 2 in, 0.59 in, minimum clearances 4, 5 and 6 in) without enough labels
  to read the rail section from it [H1]. The Tyler and Deister patents give no thickness or bend
  angle [H4][P3].
- **Tension bolt angle in degrees** for any production deck. Only Herren's patent ("within about 10
  degrees of straight") gives a number [P1].
- **McCloskey, Polydeck and Metso tension figures.** McCloskey's sheets read give screen sizes only;
  Polydeck's pages say to check clamp bars and retension, with no figure [PD1]; Metso's tension
  pages give center hold-down widths only [ME1].
- **Mogensen's disc-spring colors and forces**, and McLanahan's capsule force: not stated in the
  pages read [MO1][MC1].
- **Crown heights from a deck OEM in inches.** Only the plate default [MI1] and Major's wire-deck
  adapters [MJ2][S] give numbers; Deister, Astec and Haver say single or double crown only.
- Several maker manuals were read only on document-sharing or dealer hosts: Terex Simplicity O&M
  [T3], the Cedarapids parts list [T4], the Powerscreen Chieftain 1400 manual [T5], the Mogensen
  manual [MO1], Derrick's brochure [DR1], the Telsmith brochure [A2] and KPI-JCI Facts & Figures
  [A3]. Their figures should be confirmed against the maker's own copy.
- Web pages giving "target tension in N/mm" or "kN/m" tables for wire cloth were found from sites
  with no named author or test basis; they were not used.

## Sources

Read 2026-12-05.

- [D1] Deister Machine, *General Screen Information* (torque chart, tensioning systems,
  maintenance checks): https://www.deistermachine.com/files/page/General%20Screen%20Information.pdf
- [D2] Deister Machine, *Bulletin 300-D, Heavy Duty Inclined Vibrating Screens* (deck surface tension
  systems, Figures 1-7): https://www.deistermachine.com/files/products/Deister_Bulletin_300-D-web.pdf
- [T1] Terex Minerals Processing Systems (Cedarapids, Simplicity, Canica), *Pocket Reference Book*,
  Edition 22, 2025 (screen cloth table p. 204; torque chart pp. 253-256):
  https://www.terex.com/docs/librariesprovider8/brochures/cedarapids-simplicity-canica-2025-pocket-reference-book---digital.pdf
- [T2] Terex Cedarapids, *Horizontal Screens TSV Series* spec sheet, 4-2025:
  https://www.terex.com/docs/librariesprovider8/spec-sheets/cedarapids-tsv-series-horizontal-screen-specsheet-4-2025.pdf
- [T3] [S] Terex Simplicity, *Operation & Maintenance Manual, Screens*, 06/08 Rev. 2, copy on a
  document-sharing site (excerpt): copy of a Terex manual on a document-sharing site, read but not linked
- [T4] [S] Cedarapids TSH6203-32 parts replacement manual, parts list 3144HS "Carriage Bolts for Clamp
  Bars", copy on a document-sharing site (excerpt):
  copy of a Cedarapids 6x20 parts list on a document-sharing site, read but not linked
- [T5] [S] Powerscreen (Terex GB), *Chieftain 1400 Operations Manual*, Rev. 3.4, 2018, copy on a
  document-sharing site (excerpt):
  copy of the Powerscreen Chieftain 1400 operations manual on a document-sharing site, read but not linked
- [T6] Terex Finlay, *683 Inclined Screen* brochure:
  https://www.terex.com/docs/librariesprovider4/finlay-brochures/finlay-english-brochures/finlay-683-inclined-screen.pdf ;
  [S] *694+* spec (excerpt): https://portalimages.blob.core.windows.net/products/pdfs/ircp2ijx_Terex_Finlay_694.pdf ;
  [S] *873* spec, Finlay dealer (excerpt): https://finlaygroup.co.nz/wp-content/uploads/2018/02/Technical-Specification-Heavy-Duty-Screen-873.pdf ;
  Terex Magna *MT6S* spec (excerpt): https://www.terex.com/docs/magnalibraries/default-document-library/tech-specs/magna_mt6s(tech_spec).pdf
- [A1] Astec, *Vibro-King TL Incline Screen* spec sheet, Rev. 9/21:
  https://astecindustries.com/wp-content/uploads/incline-screen-vibro-king-spec-sheet-english.pdf
- [A2] [S] Telsmith, *Vibrating Equipment* brochure, 10/09, on a dealer host (excerpt):
  https://www.tilindia.in/assets/pdf/Vibrating-Equipment.pdf
- [A3] [S] KPI-JCI, *Facts & Figures*, 5th ed., 2016, on a dealer host (excerpt):
  https://hoffmanequip.com/wp-content/uploads/2018/12/KPIJCI-facts-figures.pdf
- [H1] Haver & Boecker Niagara, *Ty-Rail Quick-Tensioning System*, 02/2020:
  https://haverniagara.com/wp-content/uploads/2020/06/HBN_Ty-Rail_EN.pdf
- [H2] Haver & Boecker Niagara, "Broken Vibrating Screen Diagnoses", 2020-09-11:
  https://haverniagara.com/broken-screen-diagnoses/
- [H3] Haver & Boecker, "Woven Wire Vibrating Screen Sections: Tensioning Your Screen Sections",
  2022-10-21: https://blog-oh.haverboecker.com/vibrating-screen-panels/woven-wire-vibrating-screen-section-tensioning
- [H4] US 9,931,672 B2, W.S. Tyler Canada, side tensioning system, 2018-04-03:
  https://patents.google.com/patent/US9931672B2/en
- [H5] US 10,421,102 B2, W.S. Tyler Canada, 2019-09-24 (excerpt):
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10421102
- [H6] [S] W.S. Tyler Canada, *The Rock Book* parts catalog, 2012, hosted by AusIMM (excerpt):
  https://www.ausimm.com/globalassets/insights-and-resources/minerals-processing-toolbox/the_rock_book_ps.pdf
- [H7] W.S. Tyler, *Wire Cloth Handbook* (excerpt):
  https://oh.haverboecker.com/wp-content/uploads/2024/05/WSTyler-WIre-Cloth-Handbook.pdf
- [MJ1] Major Wire, *Screen Maintenance Pocket Guide* 2307:
  https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf
- [MJ2] [S] Major Wire, *Crown Deck Adapters*, 2017, on a dealer host:
  https://mccourtequipment.com/wp-content/uploads/2020/09/Major-Wire-High-Vibration-Crown-Deck-Adapters.pdf
- [MJ3] Major, "Installation 101", 2020-02-26: https://www.majorflexmat.com/installation-101/
- [MJ4] Major, "Benefits of Crown Curve for Custom Screen Media", 2024-07-23:
  https://www.majorflexmat.com/benefits-of-crown-curve-for-custom-screen-media/
- [MC1] McLanahan, "MD Vibratory Screens Support":
  https://www.mclanahan.com/parts-and-service/md-vibratory-screen
- [S1] Sandvik Rock Processing, "Maintenance and replacement needs":
  https://www.rockprocessing.sandvik/en/the-knowledge-hub/screening-solutions/selecting-the-right-screening-media/maintenance-and-replacement-needs/
- [S2] Sandvik, *Pre-tensioned WK screening media system*, 2017:
  https://www.rockprocessing.sandvik/siteassets/parts-and-services/stationary-crushers-and-screens/images/wear-solutions-and-screening-media/pdf/pre-tensioned-wk-screening-media-system.pdf
- [S3] Sandvik, *QA451* and *QA442* specification sheets (excerpt):
  https://www.rockprocessing.sandvik/globalassets/products/mobile-crushers-and-screens/pdf/qa451-specification-sheet-english.pdf ;
  https://www.rockprocessing.sandvik/globalassets/products/mobile-crushers-and-screens/pdf/qa442_specification_sheet-english.pdf
- [ME1] Metso, "Screening media tension systems":
  https://www.metso.com/products-and-services/parts/screening-media/screening-media-tension-systems/
- [SU1] [S] Superior Industries, *Guardian Horizontal Screen*, 07/2016, on a dealer host:
  https://www.crush-tech.com/pdf/crushing-screening/Superior-CS/Guardian%20Horizontal%20Screen.pdf
- [SU2] [S] Superior Industries, *Guardian Horizontal Screen*, 2022, on a dealer host:
  https://mccourtequipment.com/wp-content/uploads/2024/01/Superior-Guardian-Horizontal-Screen.pdf
- [PD1] Polydeck, "5 Tips for Maximizing Screen Efficiency":
  https://polydeck.com/5-tips-for-maximizing-screen-efficiency/
- [W1] The Western Group, *Sizing Up Solutions* catalog (tension systems, shaker bolts, clamp rails)
  (excerpt): https://thewesterngroup.com/wp-content/uploads/2020/07/TWG_SizingUpSolutions_lores.pdf
- [G1] Geha Laverman, "Screen systems" (side- and end-tensioning instructions):
  https://www.geha-laverman.com/en/product-range/screen-systems/
- [MO1] [S] Mogensen, *Installation Operation and Maintenance Manual*, SPL 1600/2700, 2012, on a
  dealer host: https://www.stuartgroup.co.uk/media/generators/products/928/files/268020A-Instruction-Manual-for-Mogensen-Plant.pdf
- [DR1] [S] Derrick Corporation, *Screen Surfaces & Accessories*, 2003, on a document-sharing site
  (excerpt): copy of a Derrick screen surfaces catalog on a document-sharing site, read but not linked
- [DH2] [S] *DH2 Series Vibrating Screener Manual* (Vibrette), on a dealer host (excerpt):
  https://processco.net/web/images/42-9301%20560%20DH2%20VIBRETTE%20Manual.pdf
- [E1] Eagle Crusher, "Screen Cloth Maintenance: Mastering Tension and Performance", 2023-04-25:
  https://eaglecrusher.com/the-tension-with-the-screen-cloths/
- [Q1] [S] D. Williamson, "Side clamping bars essential to screen media", *Quarry*, 2020-03-19:
  https://www.quarrymagazine.com/side-clamping-bars-essential-to-screen-media/
- [I1] [S] Interscreen (Australia), *Screen Clamping & Hold Down Bars*:
  https://interscreen.net.au/wp-content/uploads/2017/11/interscreen-clamp-bars.pdf
- [AEG1] [S] Advanced Engineering Group (Australia), "Screen Tension Clamp Bars":
  https://www.aeg-group.au/screening-accessories/screen-tension-clamp-bars
- [MI1] Metals Inc., catalog (crowned screen plate defaults): https://www.metals-inc.com/metals-catalog.pdf
- [B1] [S] Boltstress Ultrasonics, "Vibrating Screens" case study:
  https://www.boltstress.com.au/services/applications/vibrating-screens
- [P1] US 5,028,316, H. L. Herren, mounting system for screen rails, 1991-07-02:
  https://patents.google.com/patent/US5028316A/en
- [P2] US 4,148,724, Hannon Electric, wedge-type tensioning rail, 1979-04-10:
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4148724
- [P3] US 4,137,157, Deister Machine, screen tension assembly, 1979-01-30:
  https://patents.google.com/patent/US4137157A/en
- [P4] US 3,870,630, Rock Industries Machinery, screen tensioning device (C-shaped wedge), 1975
  (excerpt): https://www.freepatentsonline.com/3870630.html
- [P5] US 6,520,341 B2, M-I L.L.C., screen tensioning device, 2003-02-18:
  https://patents.google.com/patent/US6520341B2/en
- [P6] US 7,918,346 B2, Roppo and Parker, vibrating screen tensioning apparatus, 2011-04-05:
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7918346
