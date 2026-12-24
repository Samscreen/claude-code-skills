# Verification: R36 hooks on wire screens (2026-12-04)

Research for a small US maker of replacement screen media on how tensioning hooks are attached to woven wire, self-cleaning and piano-wire screens, and what welding high-carbon screen wire does. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33, R34 and R35, and "the
fabricator" in the text is the reader. The company's own answers are kept privately. The receiving
session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|

| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Tensioning hooks on wire screen media: how makers attach them, and what high-carbon wire tolerates (2026-12-04)

Research for the fabricator described in `BRIEF.md`: a small US maker of replacement screen
media that already fillet-welds 3/16 in A36 hook strips to perforated plate with CV MIG and
flux-core, and has adopted AWS D14.0/D14.0M:2024 as its welding code. This file covers the
other half of its catalog: woven wire cloth, self-cleaning (independent-wire) screens and
piano-wire (harp) screens. All sources were read 2026-12-04. Source keys in brackets resolve in
[Sources](#sources). `[S]` marks a secondary or commercial source, "(inference)" marks a
conclusion drawn here, "(one source)" marks a claim only one source made.

It builds on, and does not repeat:

- **R33-SM**: `research/runs/2026-12-04-R33-screen-media.md` §2.4 (wire specifications),
  §3.1 (self-cleaning types), §4.1 to §4.3 (ISO 14315 hook designations, trade hook table,
  ordering dimensions).
- **R33-FW**: `research/runs/2026-12-04-R33-forming-and-welding.md` §1.1 (A227, A228, A229,
  A313 chemistry and tensile), §1.2 (bend radius for spring wire), §1.3 (stress relief),
  §3.1 (why A227 and A228 should not be welded where spring temper matters).
- **R34-FE** §4 and **R35-WC** §2 (carbon equivalents, D1.1 limitations, D14.0 status):
  `2026-12-04-R34-fabrication-engineering.md`, `2026-12-04-R35-welding-codes.md`.
- **R35-WP**: `2026-12-04-R35-welding-practice.md` (dissimilar and austenitic filler);
  **R35-A36**: `2026-12-04-R35-a36-a572.md` (A36 chemistry).

---

## Summary

1. **No maker found arc-welds a hook strip to the tensioned wires of a screen.** The standard
   construction, in catalogs and patents back to 1940, is a folded sheet-metal channel
   ("shroud", "band", "sheathing") of 16 to 20 gauge, usually galvanized, pressed over the
   cloth edge and formed with it into the hook. The cloth is held by the clamp of the fold
   itself; where a weld is used it is a **small resistance spot weld near the edge of the
   hook hardware**, outside the working span [H1][P1][P3][M3]. Fine wire (under about
   1 mm / 0.039 in) gets a **double fold** because a single fold cuts it [H1][M3].
2. **Heavy wire (about 5/16 in and up) is the exception, and there the wire itself is
   bent.** Makers form a "plain" hook from the cloth after **annealing or induction-heating
   the edge** so the bend does not crack [M3][M5][T2]; some then weld a 1/8 to 1/4 in steel
   angle inside the formed hook, or weld a 3/16 to 1/4 in bent plate to the edge
   [M5][M6][M7][M8]. None of them publishes the welding process, preheat or filler for that
   weld. That gap is exactly where the fabricator's arc-welding practice would sit.
3. **Screen wire is 0.5 to 1.0 percent carbon, and its strength comes from cold drawing or
   quench and temper.** High-carbon screen wire is typically AISI 1055 to 1070 to ASTM A510
   [W1]; oil-tempered is ASTM A229, about 0.55 to 0.85 percent carbon [W2]; tensile for
   screen wire is quoted at 180,000 to 250,000 psi [W3][S]. Its IIW carbon equivalent
   works out at roughly 0.65 to 1.0 (inference from the chemistries), against TWI's line
   that steel over CE 0.5 needs "preheat, low hydrogen processes or electrodes, post-weld
   heating and slow cooling" [K1]. Lincoln's guidance for steel over about 0.45 percent
   carbon is **500 to 800 °F preheat** [K3]. W.S. Tyler, a wire screen maker, calls its own
   high-carbon spring wire "fairly difficult to form and weld" [T1].
4. **Where screen makers do weld high-carbon wire, they use resistance welding with a built-in
   heat treatment, not an arc.** A Bison Steel patent for welded quarry screens (AISI 1055 to
   1060 wire) preheats each joint with current, welds, then holds it hot so it transforms to
   pearlite; without that, the nugget comes out "RC 65" beside "RC 30" wire and cracks at the
   nugget boundary, which is also where service stress peaks [P6]. AWS's *Welding Journal*
   (Pan and Watt, 1995) reports high-carbon cross-wire welds crack "unless an appropriate
   postweld heating schedule is applied" [K5]; a 2012 thesis shows crack-free resistance
   welds in patented spring wire with a very short weld pulse and post-heat pulses that
   temper the weld zone back to base hardness [K6].
5. **Hooks fail in service mostly from the deck, not the hook.** Major Wire says woven cloth
   "always" breaks in the hook when there is no shroud and recommends a shroud on wire of
   0.362 in (elsewhere 0.375 in) and less [M1][M2]. Its pocket guide ties hook breakage to
   worn or dimpled clamp rails, a rail set at too steep an angle, missing bolts, spring or
   wedge bolts, and hooks butted against the side plate [M2]. Patents from 1942 and 1979
   blame loose tension (flapping wires fatigue "in a matter of hours") and bending a welded
   binding after welding [P3][P5]. Protection comes from shrouds, rubber or polyurethane
   hook seals and rail liners, cushion strips at the line of bend, and correct tension
   [M1][M2][T2][P3].

Comparison: who attaches hooks how (detail in §5)

| Media | Usual hook construction | Joining at the hook | Arc welding to the wire? |
|---|---|---|---|
| Woven cloth, wire under ~1 mm | double-folded sheet shroud, sometimes canvas or rubber insert and a rivet | fold clamp; rivet | no source found |
| Woven cloth, ~1 mm to ~5/16 in | single-folded sheet shroud (U channel) formed with the cloth | fold clamp plus small spot welds near the edge | no source found |
| Woven cloth, ~5/16 in and up | wire bent into the hook after annealing or induction heating; optional angle inside, or bent plate welded on the edge | the wire itself; a weld whose process is unpublished | stated as "welded" by four makers, process not stated |
| Self-cleaning (independent wire, PU strips) | sheet shroud over the wire ends, optional PU hook seal | fold clamp | no source found |
| Piano or harp wire | 180 degree galvanized sheet hook; or wires looped round an insert plate inside a pressed sheet shroud | fold clamp; wire loop | no source found |

---

## 1. Hook types and how each is attached

### 1.1 Sheet-metal shroud (folded hook strip), the default for woven wire

- **Haver & Boecker / W.S. Tyler, "Type A".** For wire over 1 mm (0.039 in): "flat sheet
  metal formed into a U-channel, positioned onto the ends of the mesh, and then formed into
  the hook shape. Small spot welds are applied near the edge of the hook hardware to ensure
  they remain attached to the mesh." The bottom leg is "slightly shorter than the top edge"
  so it does not deform the mesh under tension. It "presents the risk of cutting or breaking
  the wire on finer wire mesh", hence the 1 mm floor. Side-tension hooks open at 45 degrees;
  end-tension hooks have parallel legs [H1].
- **"Type C", double-folded.** For wire under 1 mm: "180-degree folds at both the edges and
  the tips"; the edge folds give "a rounded, smooth surface that won't cut and break the
  smaller wire diameters" and the tip folds stop the mesh pulling out [H1].
- **W.S. Tyler handbook** hook types by wire diameter: "A" 0.047 to 0.250 in, "AH" 0.312 to
  0.375 in, "C" and "junior E" 0.041 in and smaller, "P" 0.054 to 0.120 in, "BPS"/"SPS"
  0.105 to 0.375 in, "Plate I.W." and "TU" 0.3125 in and larger. Hooks are galvanized
  steel as standard, stainless on request [T3][T4].
- **Shroud gauge.** 16 gauge standard up to 1/4 in wire, 20 gauge for double-folded
  [M3][S]; another maker uses 18 gauge galvanized as standard up to 3/8 in wire, in
  stainless, galvanized or mild steel, with rubber inserts for "additional pull-out
  resistance on .080 diameter wire and smaller" [M5][S].
- **Canvas insert and rivet.** An Australian maker's fine-wire hooks (0.35 to 1.6 mm wire)
  use a double backfold "with or without canvas insert", and for wire to 1.0 mm "canvas and
  rivet" [M7][S]. This was the only riveted hook found.
- **The patents.** Allis-Chalmers (1940) clamps woven cloth between two sheet strips, folds
  the cloth edge in a U around the inner strip, then bends the whole package past 90 degrees;
  a variant wraps the outer strip round the inner strip's edge so the cloth never touches a
  sharp edge. No welding at all [P1]. Cambridge Wire Cloth (1942) describes the common
  practice of its day as "plate elements located on opposite faces of the enclosed screen
  margin with the parts secured into a unitary structure by spot welding", then bent with
  the cloth into the hook [P3]. A Tandem Products patent (2012) for sifting screens grips the
  edge with expanded-metal patches welded inside the shroud, whose burrs "dig into" the hem
  [P4].

So the spot weld in a shroud joins **sheet to sheet through or beside the cloth**, at the
outer edge of the hook, beyond the bend the cloth works through. Whether it fuses the wire
itself is not stated by any source (inference: at 1 mm and up, a spot through the fold will
catch some wire; at the edge it carries little tension because the fold clamp does the work).

### 1.2 Wire-formed hooks on heavy wire

- **Plain formed edge.** "Typically provided on screens of 5/16" and larger wire diameters.
  Edges are annealed before forming to eliminate cracking and breakage." [M3][S]; the same
  wording, "annealed by controlled heating before forming", appears in a second maker's
  catalog [M5][S].
- **W.S. Tyler** forms "the hooks and bent edges in your heavier screen sections" with "a
  proprietary induction heating process ... the wire is heated from the inside out for a
  short period of time to maintain its integrity", and says induction heating "minimizes the
  risk of hooks breaking" [T2]. (One source for the induction claim.)
- **Bare-wire hooks** are offered by European makers for wire of 5.5 mm and larger [M8][S];
  an Australian maker forms end-tension 180 degree hooks "with parent material" on 6.3 to
  12.5 mm wire [M7][S].
- **Dillon screen, historical:** Type II "the wire is bent into a hooked edge and has no
  metal casing reinforcement", for wire 1/8 to 1/4 in; Type I has a bent metal casing below
  1/8 in [M9][S, reproduced from older public-domain literature].

### 1.3 Angles, bars and plates welded to the cloth

These are the only places makers say they **weld steel to the screen wire itself**:

| Construction | Wire size | Source |
|---|---|---|
| "1/8" steel angle insert is welded inside the wire hooks" (inside reinforced formed edge) | .313 in and larger | [M5][S] |
| "3/16" or 1/4" steel angle is welded on the screen edge" (welded bent plate edge) | 5/16 in and larger | [M5][S] |
| Type #6 "steel angle welded inside hook"; Type #7 "formed angle welded on flat edges" | .312 in and heavier (#6) | [M6][S] |
| "Welded bent plate" hooks | 5.5 mm and larger | [M8][S] |
| End-tension "180º hooks, welded, 5mm thick mild steel plate" | 8 mm and heavier | [M7][S] |
| Dillon Type III "a one-half inch square bar is welded to the edge of the screen cloth" | 1/4 to 3/8 in | [M9][S] |
| "Mesh is welded onto a plate that is formed into the hook" (food-grade) | fine cloth, sanitary | [H1] |

**Not one of these sources names the welding process, preheat, filler or post-weld
treatment.** The fabricator should not read them as evidence that a plain CV MIG fillet on
cold, high-carbon wire is safe (§2).

### 1.4 Self-cleaning (independent-wire) screens

- **Major Wire (Haver & Boecker group), FLEX-MAT.** Crimped wires are "bonded to lime-green
  polyurethane strips" and "vibrate independently from hook to hook" [M10]. "Each piece of
  FLEX-MAT is manufactured with a shroud of metal to cover the hooks" [M11]. Optional
  **hook seals** "cover the shroud in polyurethane so no material will get into the hook. The
  shroud will not bend, and the wires will remain protected." [M12]. Its 2025 patent on
  printed strips describes the hook fasteners only as "hooks, loops, or other formations ...
  thermoplastic material, metal, or other materials" [P9]. No source found says how the wire
  ends are fixed inside the shroud (inference: fold clamp, as for woven cloth).
- **Durex Products, Livewire**: "molded rubber strips that hold high-strength wires", wire
  "XT high-tensile or stainless-steel" [M13]. Hook construction not published.
- **Buffalo Wire Works**, pre-tensioned modular self-cleaning panel (2023 application): wires
  bonded to the frame with adhesive (UV-cured methacrylate or epoxy) and, preferably, "weld
  the tensioned wires to the frame on the upper bond area"; welding process and wire grade
  not stated [P8]. This is a modular panel, not a hooked one.

### 1.5 Piano-wire (harp) screens

- Australian data sheets: "single strands of straight highly tensioned wire, connected at
  either end of the screen with a sheet metal hook"; standard hook "180º hooks, with a gap of
  20mm, galv sheathing" [M14][S].
- **Durex patent US 4,140,630 (1979)**, tensioned longitudinal crimped wires of
  "high-carbon or stainless steel spring wire": the end band is "inserted during bending and
  shaping of the sheet by a hydraulic press", and the wires "are looped or bent about an
  inserted metal plate" running the full width; under tension the insert plate "tends to lock
  and jam within the shroud" [P5]. No welding.
- Piano-wire screens run on their own movable strips on bare support bars, without cushion
  rubber [M8][S].

---

## 2. Wire metallurgy, and what welding it actually involves

### 2.1 Grades used for screen wire

R33-SM §2.4 and R33-FW §1.1 give the ASTM specifications and spring-wire tensile tables.
What this session adds is the screen trade's own figures:

| Trade name | Typical grade and chemistry | Tensile | Source |
|---|---|---|---|
| High carbon (HC, hard drawn) | AISI 1055 (C 0.50-0.60), 1060 (0.55-0.65), 1070 (0.65-0.75), Mn 0.60-0.90, to ASTM A510 | 180,000-250,000 psi quoted for screen wire [S] | [W1][S]; [W3][S] |
| Oil tempered (OT) | ASTM A229, C 0.55-0.85, Mn 0.30-1.20, Si 0.15-0.35 | 165-293 ksi (A229 Class I range, R33-FW §1.1); 180,000-230,000 psi quoted for screen wire [S] | [W2][S]; [W3][S] |
| Proprietary abrasion-resistant | W.S. Tyler TY-GER ("custom high-carbon spring steel"), Durex XT, others | not published | [T1][M13] |
| Wire-maker range for quarry screens | 0.50-0.85 percent C, SAE 1050 to 1095, cold drawn or oil tempered | not given | [W4] |
| Stainless | 304 and 316 to ASTM A580 (screen cloth); annealed fine wire about 104-120 ksi | | [W5][S] |
| Galvanized | galvanizing "before or after" weaving, on low- or high-carbon wire | | [W1][S][W6][S] |

The trade's description of the two carbon grades: oil-tempered wire gives "greater strength
and abrasion resistance, although its resistance to impact is somewhat lower than regular
high carbon steel" [W6][S]. A Bison Steel patent prefers as-drawn wire because it "obviates
the need for using expensive oil tempered wire" [P6].

### 2.2 Carbon equivalent (inference from the chemistries above)

CE(IIW) = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15, as R34-FE §4.1 uses. With residual
Cr, Ni and Cu ignored:

| Grade | C (mid) | Mn (mid) | CE(IIW), approx. |
|---|---|---|---|
| A36 hook strip (for comparison) | see R35-A36 | | about 0.4 or less (R34/R35 files) |
| 1055, Bison's example (C 0.54, Mn 0.69) [P6] | 0.54 | 0.69 | 0.66 |
| 1060 | 0.60 | 0.75 | 0.73 |
| 1070 | 0.70 | 0.75 | 0.83 |
| A229 oil tempered, range | 0.55-0.85 | 0.30-1.20 | 0.60-1.05 |
| 1080 (C 0.75-0.88 per Lincoln [K3]; Mn assumed 0.60-0.90) | 0.815 | 0.75 | 0.94 |

Every screen grade is above the CE 0.5 at which TWI calls for preheat, low hydrogen,
post-weld heating and slow cooling [K1], and most are in the 0.70 to 0.90+ band where the
Metrode handbook (published by Lincoln) suggests 150 to 250 °C (300 to 480 °F) preheat
for multi-run welds [K4]. These are calculations, not mill data; a wire lot's certificate
governs.

### 2.3 Why an arc weld on high-carbon wire cracks

- **Martensite.** Steel heated above about 1,300 to 1,333 °F turns austenitic; "rapid cooling
  rates produce the martensite crystal structure. Martensite, particularly in high carbon
  steels, is hard and brittle and is prone to crack formation." [P6]. Lincoln: if the steel
  "cools too rapidly, the carbon can get trapped and the heated area under the weld will
  transform to a hard and brittle microstructure that can lead to cracking"; "as the carbon
  or alloy content goes up, the hardening effect from rapid cooling is increased" [K2].
  thyssenkrupp, for spring steels of 0.55 to 1.00 percent carbon: arc heat "can result in the
  formation of martensite, which is very hard and is consequently susceptible to cold cracking
  or hardening cracking"; suitability "must therefore be checked in component-specific trials
  in each case" [K7].
- **Hard spot in a soft field.** Bison: an untreated resistance weld gives "a hard weld nugget,
  typical hardness RC 65, surrounded by unaffected steel, hardness RC 30"; under load the
  softer wire deflects more than the nugget, putting "tensile forces ... at the boundary",
  and "the greatest forces occur in the individual wires at the intersection which is
  approximately the same position as the boundary between the weld nugget and the adjacent
  steel" [P6].
- **Hydrogen.** TWI: three things combine, "hydrogen generated by the welding process, a hard
  brittle structure ... tensile stresses"; cracking usually appears once the joint is back to
  ambient [K1]. A 2026 study of resistance-butt-welded high-carbon wire found 43 percent
  martensite in the weld, manganese-sulfide inclusions at grain boundaries, and susceptibility
  to hydrogen-assisted brittle fracture [K8].
- **Lost temper.** R33-FW §3.1: cold-drawn wire heated by welding recrystallizes and softens;
  every welding thermal cycle exceeds the 450 to 600 °F stress-relief limits of §1.3. A weld
  zone on spring wire has neither its drawn strength nor ductile annealed properties unless it
  is heat treated afterwards (inference from [K6][P6] and R33-FW).
- **Small section, big heat sink (inference).** A 1/4 in wire tacked to a 3/16 in angle is
  quenched by the angle and by the wire either side. The thin section helps preheat soak
  through, but it also makes the weld a large fraction of the cross-section carrying the
  tension.

### 2.4 What welding is done on screen wire in practice

| Practice | Who, what | Heat control | Source |
|---|---|---|---|
| Resistance cross-wire welding of screens | Bison Steel, quarry screens, AISI 1055/1060, 0.375 in wire | preheat pulse to 700-1,000 °F, weld pulse, then hold at 1,575 °F or above and ramp current down so the HAZ forms 50-100 percent pearlite, air cool | [P6] |
| Same, an earlier variant | Collier et al., US 4,686,342 (cited in [P6]) | oil quench, giving martensite only; later judged unsatisfactory | [P6] |
| Resistance cross-wire welding, simulation and trials | Pan and Watt, *Welding Journal* 74(12), 1995 | "Cracks sometimes develop ... unless an appropriate postweld heating schedule is applied" | [K5] |
| Resistance spot welding of patented and Cr-Si spring wire | Günther, Zwickau thesis, 2012 | very short heat input, defined cool-back time, then post-heat pulses that temper the weld zone to base-metal hardness; crack-free, strong and tough joints; also high-carbon to low-carbon wire | [K6] (German abstract, translated here) |
| Resistance spot welding of spring steels generally | thyssenkrupp product sheet | possible "using conventional resistance pressure welding equipment"; remove scale first; consider reheating with the electrodes, or HF induction afterwards | [K7] |
| Gas-flame preheat and local post-weld heat treatment of 4.5 mm C62D spring wire frames | Trukhanov et al., 2022 | local heating of the joint zone | [K9] (abstract only) |
| Spot welds on hook shrouds | Haver & Boecker; Cambridge (1942) | "small spot welds near the edge of the hook hardware" | [H1][P3] |
| Angles and plates "welded" to heavy wire hooks | four makers | not published | §1.3 |

### 2.5 Arc welding high-carbon steel: preheat and filler guidance

AWS D1.1 does not cover these steels: R35-WC §2.1 gives its limitations, and high-carbon wire is
neither a listed nor a prequalified base metal (R35-WC §2.2; inference that wire grades fall
with the other unlisted steels). Under D14.0 it would need a procedure qualified by test
(R35-WC summary item 5; D14.0 Table 8.1 not read). The guidance that does exist:

- **Lincoln Electric, hardfacing guide C7.710 (2021).** "High Carbon Steel (approx. over
  0.45%C) ... Highly hardenable and crack sensitive in all sizes and shapes. Preheat to
  500–800°F (260–427°C)." Near 0.80 percent carbon, butter first with E7018 or a mild-steel
  submerged-arc wire. Its table gives AISI 1080 (C 0.75 to 0.88) 600 °F at 4 in thickness
  with low-hydrogen processes; "Lower preheats could be used on thinner material", and add
  300 °F for non-low-hydrogen processes [K3].
- **Lincoln, austenitic route.** Its Super Missileweld electrode is for "problem
  steels such as high carbon, tool steels, stainless steels, spring steels"; "With high
  carbon steel a 400°F preheat is recommended", stringer beads, peening [K10].
- **Metrode (Lincoln) handbook**, by CE(IIW): about 50 °C below 0.40, 100 °C below 0.55,
  150 °C below 0.70, 200 °C below 0.80, 250 °C at 0.90 and above, with hydrogen under
  5 ml/100 g "often an essential procedural parameter" [K4].
- **TWI.** For CE over 0.5: preheat, low hydrogen, post-weld heating, slow cooling; hold
  preheat "typically between two to three hours" after welding, longer for crack-sensitive
  joints; "In situations where adequate preheating is impracticable, or cracking cannot be
  avoided, austenitic electrodes may be used" [K1]. TWI's group 11 "High carbon steels" note
  says "care over the choice of consumables and the use of high preheat levels would be
  needed" [K11].
- **thyssenkrupp** for spring steels: low-strength low-alloy filler, or austenitic filler
  "as their low yield strength and high formability can help reduce stress peaks"; preheat
  "can prevent or delay the formation of martensite"; trials per component [K7].
- **Dilution martensite** when carbon steel melts into an austenitic weld: R35-WP and
  R33-FW §3.4 cover the 309 choice and Schaeffler check.

**The catch for screen wire (inference).** A 500 to 800 °F preheat tempers and softens
oil-tempered and cold-drawn wire over the heated length (R33-FW §1.3 puts the safe limit for
spring wire at about 450 to 600 °F). So the arc route trades a cracked weld for a soft zone,
and either way the heat-affected length of wire is no longer spring temper. That is
acceptable only where the weld sits in the hook body, beyond the bend and outside the span the
wire works through, which is where the makers in §1.3 put it.

---

## 3. Hook failures in service, and what makers say prevents them

| Failure | Cause given | Prevention given | Source |
|---|---|---|---|
| Woven cloth breaking in an unshrouded hook | the edge wires of the weave go "1 wire going down and 1 wire going up", a "vulnerable part of the screen" | shroud on wire of 0.362 in or less; shrouds "recommended for woven wire with wire diameters of .375" or 9.5 mm or less" | [M1][M2] |
| Hook breakage on the rail | worn clamp rail "cannot hold screening media hook properly"; worn rail "creates a lever effect"; rail at "an excessive angle" pulls down, not sideways | replace broken, dimpled or cracked rails; bolt on a downward angle; bolts no more than 12 in apart; one rail per screen, same length as the screen | [M2] |
| Uneven tension | spring-loaded bolts ("irregular tensioning as screen box vibrates"); wedge bolts on self-cleaning media | plain bolts and nuts; center-out tightening sequence, both sides at once | [M2] |
| No room to tension | hook butted against the side plate | 1 in clearance outside the hook (Major); at least 1/2 in (W.S. Tyler) | [M2][T3] |
| Fine wire cut at the hook edge | sharp sheet edge (Type A on wire under 1 mm) | double fold; shorter bottom leg | [H1] |
| Cracking at the hook bend on heavy wire | cold-forming hard wire | anneal or induction-heat the edge before forming | [M3][M5][T2] |
| Welded binding damaged | bending a spot-welded binding into the hook "frequently disrupts welded connections" | preform the plates, weld after forming; rubber cushions so the cloth bends "gently throughout an arc" at two lines instead of at the plate edge | [P3] |
| Fatigue of loose wires | sagging lets wires flap, "resulting in metal fatigue and breakage in a matter of hours" | crimped wires straightened by tension; retension in service | [P5] |
| Over-tension | "crank past spec and you snap hooks and wires" | tension "like a drum" and stop | [S1][S]; [M11] |
| Breaks over supports, not at the hook | missing or mixed crown-bar rubber; worn crown bars | full-length matching rubber, string test of the crown | [M2][M11] |

Fatigue is the common mode: a screen maker's survey attributes about 90 percent of screen
breakage to fatigue, recognizable by "rounded wire ends with a dark color" [S2][S] (one
source, round vibratory separators rather than tensioned decks).

**Bend radius.** No screen maker publishes a minimum inside radius for a wire hook. R33-FW §1.2
gives the spring-wire practice: a pin of 2d (inside radius 1d) for spring temper, and an
inside radius of at least 2d where a hook carries load in fatigue. **Tension.** No maker found
gives a tension or torque figure; Major says it is "impossible to give an average torque" and
asks for "drum" tightness [M11].

---

## 4. Hook geometry and the deck's tension rail

R33-SM §4.1 to §4.3 already covers ISO 14315's designations (b_ho, a_hi, a_hio), the trade
hook table and angles (45 degrees side tension, parallel legs or U for end tension; 30 and 60
also offered; standard 3/4 in high, 1 in long, 45 to 65 degrees), and the outside-to-outside
and inside-to-inside ordering dimensions. Additions from this session:

- The hook angle is chosen to match the rail: the Tandem patent bends its shroud to "an angle
  which is a function of the tension rail", about 45 degrees for a 45 degree rail apex [P4].
- Major's pocket guide: the cross bar must be "flush with hook lip", not above it; the
  clamp rail must sit inside the hook and pull sideways; on end-tension decks the hook must be
  "butted into tension bar", and a hook that is too long is a fault; the curved ("banana")
  tension bar must face the right way [M2]. Geha Laverman describes the same curved bar,
  convex side into the hook's concave side [M8][S].
- W.S. Tyler's tension rail uses a "three-bend design" whose stiffness "evenly distributes
  tension forces across the full length of screen hook" [T2].
- Haver's shorter bottom leg on a Type A hook keeps the shroud edge off the tensioned cloth
  [H1].

---

## 5. Table: media x attachment x wire grade

| Media | Attachment method | Wire grades seen | Pros | Cons | Evidence |
|---|---|---|---|---|---|
| Woven cloth, under ~1 mm | Double-folded sheet shroud (20 ga typical), optional canvas or rubber insert, rivet | HC, OT, stainless | No heat on the wire; rounded fold does not cut fine wire; resists pull-out | Pull-out if fold is loose; more forming steps | [H1][M3][M5][M7] |
| Woven cloth, ~1 mm to ~5/16 in | Single U-channel shroud (16-18 ga, usually galvanized) formed with the cloth; small resistance spot welds at the edge | HC, OT, stainless | Standard across makers; spreads rail load along the edge; galvanized shroud resists corrosion | Sharp edge can cut wire; spot welds can be disrupted if bent after welding; spot welder needed | [H1][P2][P3][M3][M5][T3] |
| Woven cloth, ~5/16 in and up | Wire itself formed into hook after annealing or induction heating | HC, OT | No added part; no weld | Forming hard wire cracks it unless the edge is heated; loss of temper at the bend | [M3][M5][T2][M8] |
| Woven cloth, ~5/16 in and up | Steel angle welded inside the formed hook, or bent plate or bar welded to the edge | HC, OT; angle or plate mild steel | Stiff, accurate hook; resists flattening | Weld on CE 0.65-1.0 wire: martensite, hydrogen cracking, lost temper; no published procedure | [M5][M6][M7][M8][M9]; §2 |
| Welded-intersection screens (not hooked) | Resistance cross-wire welding with pre- and post-heat current | AISI 1055-1060 as drawn | Proven in production for quarry screens | Needs a resistance welder with programmable current; trials per wire size | [P6][K5] |
| Self-cleaning, PU or rubber strips | Sheet shroud over wire ends; PU hook seal option | OT, HC, stainless; proprietary high-tensile | No heat; wires keep spring temper to the hook | Shroud can bend unless sealed; tension method matters (no wedge or spring bolts) | [M1][M2][M10][M11][M12][M13] |
| Piano or harp | 180 degree galvanized sheet hook; or wires looped round an insert plate in a pressed shroud | high-carbon or stainless spring wire | Plate jams tighter as tension rises; no heat | Hook must match the end-tension bar exactly | [M14][P5] |
| Modular self-cleaning (not hooked) | Adhesive or welding of tensioned wires to a frame | not stated | Pre-tensioned at the factory | Not a hooked product; welding detail not given | [P8] |

---

## What this means for the fabricator

All of this section is inference from the sources above.

1. **Do not carry the perforated-plate practice over to wire.** A CV MIG fillet that is
   routine on A36 to AR400 is a different job on 0.55 to 0.85 percent carbon wire with a
   CE of 0.65 to 1.0. No maker found publishes such a weld, and the metallurgy says it will
   either crack (cold) or lose temper (preheated).
2. **Make the shroud hook the standard for wire up to about 5/16 in, for self-cleaning
   screens and for piano wire.** It needs a press brake and galvanized sheet in 16 to 20
   gauge, a double fold below about 1 mm wire, a shorter bottom leg, and a rounded or
   wrapped edge against the wire. For piano wire, the Durex looped-wire insert plate is an
   expired 1979 patent and free to use.
3. **If spot welds are wanted on the shroud, they need a resistance spot welder; the
   FlexTec 500X cannot make them.** Keep them at the outer edge of the hook, formed after
   bending, not before (the Cambridge lesson).
4. **For heavy wire hooks, heat the edge before bending.** Annealing or induction heating
   the hook zone is what the makers do. Name the wire grade, bend radius (at least 1d inside,
   2d where loaded in fatigue, R33-FW §1.2) and heating step on the traveler.
5. **If the shop decides to weld an angle into a heavy-wire hook, treat it as an unlisted
   base metal and qualify it by test under D14.0**, with: the weld kept in the hook body
   beyond the bend; low-hydrogen GMAW (ER70S-6) with high preheat (500 to 800 °F by Lincoln)
   and slow cooling, or an austenitic filler (309L, or an electrode sold for spring steels
   such as [K10]) at about 400 °F preheat; a macroetch and hardness traverse across wire, HAZ and weld; and a pull test of
   finished hook samples to wire breaking load. Expect the qualified procedure to apply only
   to the wire grade and diameter tested (R35-WC on PQR scope).
6. **Ship the installation rules with every wire section.** Most hook failures the makers
   describe come from worn rails, wrong bolts and wrong tension. A one-page sheet with
   Major's checklist items (rail condition, bolt spacing, clearance, sequence) would prevent
   warranty claims that look like hook defects.

---

## Not found or unverified

- The **welding process, preheat and filler** any screen maker uses to weld angles, bars or
  plates to heavy screen wire. Not published by any maker found.
- **How self-cleaning screen makers fix the wire ends inside the shroud** (fold clamp,
  adhesive, spot weld). Major, Durex and Polydeck pages do not say. Polydeck's wire products,
  Rotex and CS Hyde were not reached this session.
- **Projection welding** of hooks to screen wire: no source found.
- **Spot-weld schedules** (current, time, temper pulse) for shrouds on galvanized sheet over
  high-carbon wire: not found. AWS C1.1 preview gave no readable text. The Zwickau thesis
  [K6] and Pan and Watt [K5] were read as abstracts only.
- **AWS D14.0 Table 8.1** weldability class for high-carbon wire: not read (needs the standard).
- **A minimum hook bend radius** from any screen maker: not found; R33-FW §1.2 gives
  spring-maker practice only.
- **Tensile data for proprietary wires** (TY-GER, OptimumWire, Durex XT, Tufflex): not
  published.
- The **1080 manganese range** used in §2.2 is assumed (SAE J403 not read).
- The 180,000 to 250,000 psi figure for screen wire is one maker's marketing page [W3].
- Kason's 90 percent fatigue figure is for round separators, one source [S2].

---

## Sources

All read 2026-12-04. `[S]` = secondary or commercial.

Makers' catalogs, manuals and pages

- [H1] Haver & Boecker (W.S. Tyler), "Screen Section Hook Strips: Maximizing Your Screening
  Performance", 2024-08-23, updated 2026-06-08:
  https://blog-oh.haverboecker.com/woven-wire/screen-section-hook-strips
- [T1] Haver & Boecker (W.S. Tyler), "Leveraging Woven Wire Alloy Selection To Optimize Your
  Screen Sections", 2024-08-23: https://blog-oh.haverboecker.com/woven-wire/screen-section-alloy
- [T2] W.S. Tyler, *The Rock Book* (catalog, 2012), hosted by AusIMM:
  https://www.ausimm.com/globalassets/insights-and-resources/minerals-processing-toolbox/the_rock_book_ps.pdf
- [T3] W.S. Tyler, *Wire Cloth Handbook*:
  https://oh.haverboecker.com/wp-content/uploads/2024/05/WSTyler-WIre-Cloth-Handbook.pdf
- [T4] W.S. Tyler, "Understanding How W.S. Tyler Screen Sections Can Be Applied", 2021-11-24:
  https://blog.wstyler.com/vibrating-screen-panels/screen-section-versatility
- [M1] Major Wire, "Wire Screen Media FAQ": https://www.majorflexmat.com/en-resources/technical-information/
- [M2] Major Wire, *Screen Maintenance Pocket Guide*:
  https://www.majorflexmat.com/wp-content/uploads/2025/06/Pocket_Guide_2307.pdf
- [M3] [S] Web-catalog reference page, "Vibrating Screen - Tension Hook Strips and Edge Styles"
  (modified 2017-05-25): https://www.wovenwire.com/reference/woven-wire-vibrating-screen-hooks.htm
- [M5] [S] Unified Screening & Crushing, *Productivity Tools* catalog (2013):
  https://tcw-website.s3.amazonaws.com/uploads/press_release_item/attachment/39/CATALOG-040813.pdf
- [M6] [S] Midwestern Industries, *Wire Cloth Book*: https://midwesternind.com/pdf/Wire-Cloth-Book.pdf ;
  2025 edition https://midwesternind.com/wp-content/uploads/2025/09/Wire-Cloth-Book-2025.pdf
- [M7] [S] Agile Screening, *Heavy Screen Edges / Hooks*, AGS-100.4, 2025-02-17:
  https://www.agilescreening.com.au/wp-content/uploads/2026/09/ags-100-4-heavy-screen-edges-hooks.pdf
- [M8] [S] Geha Laverman, "Screen systems":
  https://www.geha-laverman.com/en/product-range/screen-systems/
- [M9] [S] 911Metallurgist, "Vibrating Screen Working Principle" (reproduces older
  public-domain literature): https://www.911metallurgist.com/blog/vibrating-screen-working-principle/
- [M10] Major Wire, "FLEX-MAT Tensioned": https://www.majorflexmat.com/product/flex-mat-tensioned/
- [M11] Major Wire, "Installation 101", 2020-02-26: https://www.majorflexmat.com/installation-101/ ;
  "Properly Tightening Your Screen Media", 2023-04-03:
  https://www.majorflexmat.com/properly-tightening-your-screen-media/
- [M12] Major Wire, *Strips, Overlaps & Side Seals* fact sheet:
  https://www.majorflexmat.com/wp-content/uploads/2026/08/MAJOR_FACTSHEET_STRIPS_OVERL_SIDE-SEAL_ENG.pdf
- [M13] Durex Products, "Boost Productivity and Improve Wear Life with Livewire Screen Media",
  2020-01-06: https://durexproducts.com/company/blog-news-events/boost-productivity-and-improve-wear-life-with-livewire-screen-media/
- [M14] [S] Agile Screening, *Piano Wire Screens*, AGS-119.3, 2025-02-18:
  https://www.agilescreening.com.au/wp-content/uploads/2026/09/ags-119-3-piano-wire.pdf ;
  Locker, LEX-119.3, 2024-04: https://locker.com.au/pdfs/technical-data-sheets/LEX119.3PianoWire.pdf

Wire

- [W1] [S] Phoenix Wire Cloth, "High Carbon Steel Wire Mesh": https://phoenixwirecloth.com/high-carbon-steel-wire-mesh/
- [W2] [S] Phoenix Wire Cloth, "Oil Tempered Steel Wire Mesh": https://phoenixwirecloth.com/oil-tempered-steel-wire-mesh/
- [W3] [S] Compass Wire, "Comparing Aggregate Screen Types", 2026-04-29:
  https://www.compasswire.com/comparing-aggregate-screen-types-a-technical-guide-to-industrial-media/
- [W4] Suzuki Garphyttan, "High carbon": https://www.suzuki-garphyttan.com/wire-products/high-carbon/
- [W5] [S] Cleveland Wire Cloth, "Stainless Steel Alloys": https://www.wirecloth.com/material/stainless-steel-alloys/
- [W6] [S] "Weaving Materials for Wire Mesh": http://www.wovenwire.com/reference/wire-weaving-materials.htm

Patents

- [P1] US 2,217,920, Allis-Chalmers, "Screen hook strip", 1940-10-15:
  https://www.freepatentsonline.com/2217920.html
- [P2] US 4,137,157, Deister Machine, screen tension assembly, 1979-01-30:
  https://www.freepatentsonline.com/4137157.html
- [P3] US 2,271,900, Cambridge Wire Cloth, "Screen", 1942-02-03:
  https://www.freepatentsonline.com/2271900.html
- [P4] US 8,141,715, Tandem Products, "Sifting screen", 2012-03-27:
  https://www.freepatentsonline.com/8141715.html
- [P5] US 4,140,630, Durex Products (Scarlett, Seager), sorting apparatus, 1979-02-20:
  https://patents.google.com/patent/US4140630A/en
- [P6] US 5,205,877, Bison Steel (Collier, Scheeler), "Process for making wire mesh screens",
  1993-04-27, expired: https://patents.google.com/patent/US5205877A/en
- [P8] US 2023/0090610 A1, Buffalo Wire Works, pre-tensioned self-cleaning panels:
  https://patents.google.com/patent/US20230090610A1/en
- [P9] US 12,325,049 B2, Major Wire Industries, "Self-cleaning screen", 2025-06-10:
  https://www.patents-review.com/a/20230311163-self-cleaning-screen.html
- Also read, no hook detail: US 8,893,894 B2, Buffalo Wire Works, "Wire screen with flattened
  wire": https://patents.google.com/patent/US8893894B2/en

Welding

- [K1] TWI, "Defects - Hydrogen Cracks in Steels - Prevention and Best Practice":
  https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-prevention-and-best-practice-046
- [K2] Lincoln Electric, "Master Class" (preheat), *Arc Magazine*, 2020-12-23:
  https://www.lincolnelectric.com/en/welding-and-cutting-resource-center/arc-magazine/issues/2020-winter_issue-landing-page/magazine-article---winter20---master-class
- [K3] Lincoln Electric, *Hardfacing Products and Guide*, C7.710, 2021-05:
  https://ch-delivery.lincolnelectric.com/api/public/content/cb1103a79670484faf333bbd9245f540?v=b3134a14
- [K4] Metrode (Lincoln Electric), *Technical Handbook*, distributor copy:
  https://www.diceltro.com/wp-content/uploads/2017/10/LINCOLN-CONSUMIBLES-2.pdf [S for hosting]
- [K5] Pan, R. and Watt, D. F., "Simulating microstructure development in high-carbon steel
  cross-wire welding", *Welding Journal* 74(12), 1995 (abstract): https://www.osti.gov/biblio/170248
- [K6] Günther, H., *Resistance spot welding of high carbon spring steel wires with a very short
  heat input and heat aftertreatment*, thesis, Westsächsische Hochschule Zwickau, 2012
  (abstract): https://libdoc.whz.de/opus4/frontdoor/index/index/docId/6271
- [K7] thyssenkrupp Steel, *Product information for case-hardening, tempering, and spring
  steels*: https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/c_stahl/thyssenkrupp_c-staehle_product_information_steel_en.pdf
- [K8] Chaves et al., "Study of Rotary Friction Welding as an Alternative to Resistance Welding
  in High-Carbon Steel Wires", *J. Failure Analysis and Prevention*, 2026-05-20:
  https://link.springer.com/article/10.1007/s11668-026-02455-0
- [K9] Trukhanov et al., "Influence of Preheating and Postweld Heat Treatment on ... Spring
  Steel C62D", 2022 (abstract): https://doi.org/10.4028/p-327jp3
- [K10] Lincoln Electric, Super Missileweld technical information sheet:
  https://ch-delivery.lincolnelectric.com/api/public/content/324bd0dc4eb44da2b032a4a90c4249e2?v=72a48b27
- [K11] TWI, "Weldability of Materials - Carbon Manganese and Low Alloy Steels":
  https://www.twi-global.com/technical-knowledge/job-knowledge/weldability-of-materials-carbon-manganese-and-low-alloy-steels-019

Other

- [S1] [S] ScreenerKing, "Hook Strip Screens: Side Tension & How to Measure", 2026-06-10:
  https://www.screenerking.com/blogs/news/hook-strip-screens-side-tension-measure-replacement
- [S2] [S] Kason, "Why Screens Fail" (reprinted from *Powder & Bulk Solids*):
  https://www.kason.com/resources/tech-library/why-screens-fail/
