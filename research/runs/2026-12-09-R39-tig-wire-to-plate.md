# Verification: R39 GTAW welding of small wire to steel up to 3/16 in (2026-12-09)

Research for a small North American maker of replacement screen media and wear parts, called
"the fabricator" in the text. It ran 2026-12-09 in the owner's session, not from a claude.ai
prompt, and is filed here because the owner allowed the general research to be public
(`docs/decisions.md`, 2026-12-04). It builds on R33 to R38 and names where it found them wrong.
The receiving session swept it for document-sharing links, unofficial copies of standards and
company detail, and removed one link to a copy of a handbook.

| Claim | Status | Checked against (2026-12-09) |
|---|---|---|
| Everything | not yet checked | checked when a module uses it (`research/README.md`) |

---
# GTAW (TIG) welding small wire to thin plate (R39, 2026-12-09)

Manual GTAW of round wire, 0.030 to 0.250 in (0.76 to 6.35 mm), in low-carbon steel, spring
steel and 304, to A36 or A1011 plate and sheet and 304 sheet up to 3/16 in (4.8 mm): joints,
fixturing, settings, filler, heat and distortion, spring wire and its alternatives, stainless
issues, testing, qualification and defects. It adds to R33-FW, R35-WC, R35-WP, R36-HWF and R38-SWS
(files listed under Sources) without repeating them. Source marking: unmarked keys are
primary (a maker's own page, manual or data sheet, a standards body, a lab or a trade association);
**[S]** marks a secondary source; **(inference)** marks a conclusion drawn here; **Needs the
standard** marks a figure only in a paid standard.

## 1. What carries over from earlier runs, and what changes

| Earlier claim | Status after this run |
|---|---|
| R33-FW: do not weld spring wire where its spring properties matter | Confirmed (§6); a spring maker "will never recommend" it [MW] |
| R33-FW §3.1: no mill or SMI procedure for welding spring-temper wire | Still none from SMI or a mill. A wire-welder maker anneals high-carbon butt welds at 650 to 750 °C (1,200 to 1,380 °F) [STR] and a spring maker anneals its welded rings [FUS]; both give up the temper at the joint |
| R35-WP: "GTAW is never prequalified" | True of **D1.1** only. **D1.3:2025** says certain GTAW WPSs "are designated as prequalified" for sheet steel joints [A1]. Neither code prequalifies a round wire to a plate (inference) |
| R33-FW Table: 304 to A36 takes ER309L; ASSDA: no direct carbon-to-austenitic weld | Confirmed for GTAW; Lincoln adds that its 308L "should not be used for mild steel to stainless joining" [L5] |
| Manufacturing skill, `screen-media` module: the needed preheat "tempers spring wire soft" | Overstated. Spring makers stress-relieve A228 at 500 °F (260 °C) and A229 at 500 to 600 °F [ACX][S], the low end of Lincoln's 500 to 800 °F high-carbon preheat [L6]. The weld cycle, not the preheat, ruins the temper (inference) |

## 2. Joint designs for round wire to flat plate

AISC calls the groove between a curved member and a flat one a flare-bevel groove, and gives no
effective throat for a radius under 3/8 in (10 mm): "use only reinforcing fillet weld on filled
flush joint" [AISC Table J2.2 note a]. Every wire here has a radius of 0.125 in (3.2 mm) or less,
and the table lists no GTAW row, so the joint's strength has to come from a test, not a table
(inference).

| Joint | Geometry | Use it when | Fit-up and fixturing | Notes |
|---|---|---|---|---|
| Fillet along the wire (flare-bevel, one or both sides) | Wire laid on the plate; weld in the V each side | The wire runs along the plate (stiffeners, retaining wires, deflectors) | Zero gap: the wire must touch the plate over the weld length. Clamp with copper or aluminum bars that also sink heat [M3] | Strength by test (above). Fill to the wire's tangent line, not over the crown (inference) |
| Plug through a hole (pin-through-hole) | Wire end through a drilled hole, fused on one or both faces | Anchoring a wire end or leg | Close slip fit; a loose hole leaves a ring to bridge (inference) | Not a code plug weld, which fills a hole at least t + 5/16 in (8 mm) across in a lapped plate [AISC J2.3b]; qualify it as a special joint (inference) |
| Edge (corner) | Wire along a plate edge; both fuse together | Sheet edges, wire as edge stiffener | Wire flush, clamped | Best case for autogenous welding: both members supply metal (inference from [E2]) |
| Seated groove | Wire pressed or set into a coined or machined V or radius groove | Many wires at a fixed pitch | Groove locates the wire, so a comb or slotted fixture is simple | Becomes nearly a flare-V groove; more fusion area (inference) |

Fixturing points:

- **Aim the heat at the heavier member.** Miller's TIG instructor: with a thick and a thin member,
  "bias our torch more down" to the thick one and "start the puddle in this member first" [M7].
  Here the plate is the thick member and the wire the thin one (inference).
- **Copper or aluminum chill bars** clamped behind the joint draw heat away [M3]; Lincoln shows a
  water-cooled copper jig for sheet [L7].
- **Sequence:** tack each end and at intervals, then backstep or weld from the middle out [L7].

## 3. Tungsten, current, pulse, gas and filler

### 3.1 Tungsten

| Tungsten diameter | DCEN range, argon (Miller, inverter machines) | Fits wire of about (inference) |
|---|---|---|
| 0.020 in (0.5 mm) | 5 to 20 A | 0.030 in and finer |
| 0.040 in (1.0 mm) | 15 to 80 A | 0.030 to 0.092 in |
| 1/16 in (1.6 mm) | 70 to 150 A | 0.092 to 0.192 in, plate to 1/8 in |
| 3/32 in (2.4 mm) | 150 to 250 A | 0.192 to 0.250 in on 3/16 in plate |

Source: [M2] (ceriated, lanthanated or thoriated). An older Miller torch manual gives 1/16 in as
50 to 160 A [M2b]: the ranges are guides. Type: Miller calls 2% lanthanated (blue) "a true all-purpose
electrode" and 2% ceriated (gray) worth considering "if you often work at low amperage"; thoriated
is falling out of use because thorium "is slightly radioactive" [M1]. Grind lengthwise to a 15 to
30° included point, 30° recommended [M2]. For sheet, "smaller electrodes start easier and perform
better at lower heat settings" [M3].

### 3.2 Current

- **Rule of thumb:** Miller's instructor gives "one amp for every thousandth of material thickness",
  then raises it for a T joint because heat flows three ways: about 60 A for butting 1/16 in
  (1.6 mm) sheet becomes "somewhere in the area of about 90 amps" for a fillet [M7].
- **Lincoln's DC tables** (GTAW, argon) [L4], thickness in mm converted:

| Thickness | Mild steel | Stainless | Tungsten | Filler | Argon |
|---|---|---|---|---|---|
| 0.020 in (0.5 mm) | 30 to 60 A | 15 to 30 A | 1.0 mm | none | 5 L/min (10.6 cfh) |
| 0.039 in (1.0 mm) | 70 to 90 A | 50 to 70 A | 1.6 mm | none | 5 L/min |
| 0.059 in (1.5 mm) | 90 to 110 A | 60 to 90 A | 1.6 mm | 1.6 / 1.2 mm | 8 L/min (17 cfh) |
| 0.079 in (2.0 mm) | 100 to 130 A | 80 to 100 A | 1.6 mm | 1.6 mm | 8 L/min |
| 0.118 in (3.0 mm) | 120 to 140 A | 100 to 130 A | 2.4 mm | 2.0 mm | 10 L/min (21 cfh) |
| 0.157 in (4.0 mm) | 150 to 190 A | 130 to 170 A | 2.4 mm | 2.4 mm | 12 L/min (25 cfh) |

- **Lincoln's stainless guide**, butt to lap joints: 1/16 in, 80 to 100 A; 1/8 in, 120 to 140 A;
  3/16 in, 200 to 250 A; a second table runs about 10 A higher [L3].
- **For wire to plate (inference; test it):** the tables size current to the sheet, but a 0.030 to
  0.062 in wire melts long before 3/16 in plate wets. Set the machine near the plate's figure, ride
  the pedal low, hold the arc on the plate and let the puddle wash onto the wire.

### 3.3 Pulse

| Setting | Miller's starting point | Source |
|---|---|---|
| Background | 20 to 30 % of peak for stainless and carbon steel; 25 to 40 % in a newer article | [M5][M4] |
| Peak time | 50 to 60 % | [M5] |
| Frequency | about 100 pps is a common default; 2 to 10 pps a soft, broad arc; above 100 pps a stiffer, narrower arc | [M4] |
| Example | 22 ga 304 outside corner, no filler: 40 A peak, 20 % background, 175 pps, 75 % peak time | [M6] |

Pulsing needs a higher peak setting [M4]; a high pulse rate narrows the arc, so it jumps to the
wire's crown less (inference).

### 3.4 Gas and flow

100 % argon to shield both steels and to purge stainless [E1][M9]. Flow: Miller 10 to 25 cfh (4.7
to 11.8 L/min) [M2]; Lincoln's ER70S-2 sheet 10 to 15 L/min (21 to 32 cfh) [L1b]; Lincoln's
thin-sheet table 5 to 8 L/min (10.6 to 17 cfh) [L4]. Raise flow on edge joints (inference).

### 3.5 Filler and when to go without it

| Pairing | Rod | Why | Source |
|---|---|---|---|
| Low-carbon wire to A36 or A1011 | ER70S-2 | "Triple deoxidized" with Zr, Ti and Al besides Si and Mn; "x-ray quality welds over most surface conditions"; listed for sheet metal | [L1] |
| Same | ER70S-6 | "High levels of silicon and manganese for use on slightly contaminated base materials" | [L2] |
| 304 wire to 304 sheet | ER308L | 0.03 % C max, "to reduce the possibility of intergranular carbide precipitation" | [L5] |
| 304 wire to carbon plate, or carbon wire to 304 | ER309L (ER309LSi) | "Mostly used for welding dissimilar materials such as mild steel to stainless"; 308L "should not be used" there | [L5] |
| High-carbon wire, when welding cannot be avoided | ER309L or similar austenitic | Holds hydrogen in the weld metal; see §6 | [T1][L3] |

Rod size: "don't use a filler metal thicker than the base metal" [M3], and "even if you're a
little undersized on your filler rod just add more" [M7]. For wire to plate, that means a rod no
larger than the wire: 0.035 or 0.045 in for 0.030 to 0.062 in wire, 1/16 in for mid sizes (inference).

**Autogenous welding (no rod)** is acceptable when the joint supplies its own metal (edge or corner
joints, a wire fused into a close hole) and the chemistry allows it [E2]. Lincoln says light-gauge
stainless "may be joined by simple fusion of the joint edges" [L3]. On carbon steel, filler supplies
the deoxidizers; plain or rimmed steel can boil and porosity results without it (an AWS forum
thread [S]). It is **not** acceptable for 304 wire on carbon plate or carbon wire on 304: the
diluted fusion zone is the martensitic mix ASSDA warns against (R33-FW §3.4), so 309L must be
added (inference).

## 4. Heat sinking and burning through the wire

- **The wire is the thin member.** Burn-through of the wire, not the plate, is the usual failure.
  Keep the arc on the plate and the wire in the puddle's edge (§2) [M7].
- **Remove heat:** copper or aluminum chill bars clamped behind the joint [M3]; copper hold-downs
  on the wire beside the weld; a water-cooled jig for sheet [L7]. Miller's sheet-metal welder also
  uses heat-sink paste [M3b].
- **Travel straight and fast:** "don't whip or weave the torch; the more time the arc is in an
  area, the hotter it becomes" [M3].
- **Add rod as a coolant:** filler "is going to act like an ice cube into a drink" [M7].
- **Stainless holds heat** near the arc [M6]; one aerospace inspector uses about 2/3 A per 0.001 in
  for stainless against 1 A for carbon steel [S, Aviation Pros 2008].

## 5. Heat input and distortion on 3/16 in and thinner

Heat input (J/in) = V × A × 60 / travel speed (in/min) [L7]. Example: 12 V, 60 A, 6 in/min gives
7.2 kJ/in (0.28 kJ/mm) arc energy, about 4.3 kJ/in (0.17 kJ/mm) net with SSAB's GTAW efficiency
factor of 0.6 (R35-WP). Lincoln notes that fillet size in inches is roughly the square root of heat
input in kJ/in divided by 500 [L7]: a 1/8 in fillet implies about 7.8 kJ/in.

All but one of Lincoln's distortion controls apply [L7]: do not overweld (fill to the wire's
tangent, no crown), one pass per side, balance and sequence the welds, backstep, preset long wires
on sheet, clamp in jigs or a water-cooled fixture, and shorten arc time with pulse [M6]. The
exception: Lincoln's intermittent welds conflict with R36-HWF, which found intermittent fillets the worst
fatigue detail on a vibrating screen. Keep welds continuous on parts that vibrate.

## 6. High-carbon and spring wire: A227, A228, A229 and music wire

### 6.1 Why it embrittles

- A227 is 0.45 to 0.85 % C, A228 0.70 to 1.00 % (R33-FW), A229 0.55 to 0.85 % (R38-SWS). Their
  strength comes from cold drawing or oil quenching and tempering.
- TWI: "the HAZ immediately adjacent to the weld hardens on welding with an attendant risk of cold
  (hydrogen) cracking"; high-carbon steels "will be less weldable", needing "care over the choice
  of consumables and the use of high preheat levels" [T2].
- TWI: a fast-cooled weld zone in steel over 0.12 % C "is fully martensitic" [T5]; a small wire
  on a cold plate cools fast (inference). Beyond the hard zone lies an overtempered soft band
  (R33-FW): hard next to soft, where the wire flexes (inference).
- Spring makers: welding will "damage the grain structure" and the weld "will fail easily" [MW];
  "the welded part becomes hard and may cause cracking" [TOK].
- A field case: 1080 wire butt welds failed wrap tests from "martensite produced in cooling from
  the welding operation that was not tempered adequately"; the fix was a standard 760 °C
  (1,400 °F) post-weld treatment [ASM].

### 6.2 Preheat and post-heat

| Measure | Figure | Source |
|---|---|---|
| Preheat for steel over about 0.45 % C | 500 to 800 °F (260 to 427 °C); "highly hardenable and crack sensitive in all sizes and shapes" | [L6] |
| Preheat for SAE 1080, low-hydrogen, 4 in thick reference | 600 °F (316 °C); "lower preheats could be used on thinner material" | [L6] |
| With austenitic filler, steel over 0.4 % C | at least 150 °C (302 °F) | [T1] |
| Post-heat for hydrogen | hold at preheat 2 to 3 h, or 250 to 300 °C for 3 to 4 h when crack-sensitive | [T1] |
| Butt-weld anneal in wire over 0.5 % C | 650 to 750 °C (1,200 to 1,380 °F), in stages | [STR] |
| Spring stress relief after forming | A228 500 °F (260 °C), 30 min; A229 500 to 600 °F (260 to 316 °C), 30 min | [ACX][S] |

Preheat overlaps the spring stress-relief range, so it costs little temper; the anneal that
removes martensite (650 to 760 °C) removes the temper too. **No temperature both cures the weld
and keeps the spring** (inference from [L6][STR][ASM][ACX]).

### 6.3 Whether to weld it at all

- **Do not weld a spring wire in its working span.** Where it must be welded, weld only where the
  wire carries no load: Tokai's advice is to "perform the welding only on the part where no load
  is generated", or to choose a low-carbon steel for a welded design [TOK2].
- **Switch material where a weld is required (inference):** low-carbon wire, or 304, which
  "cannot ... be quench hardened" and needs no preheat [T4], though it loses drawn strength locally.
- **If a high-carbon wire is welded anyway (inference, test first):** clean low-hydrogen GTAW,
  309L filler, preheat at least 150 °C (300 °F) [T1], arc on the plate, slow cooling, the weld
  away from any bend or flex point, and a qualified pull and bend test (§8).

### 6.4 Alternatives

| Method | How it treats a high-carbon wire | Limits | Source |
|---|---|---|---|
| Mechanical retention: fold, hook, clamp strip, bolted bar, crimped tab | No heat; temper kept | Design and fit | R36, R33-SM |
| Resistance welding (cross-wire, projection, butt) | Small HAZ, still hardens; wire makers anneal after | Press welder; limited joint forms | [AMA2][STR] |
| Capacitor-discharge resistance welding | Energy released in milliseconds; "small heat effected weld zones" | 0.1 to 1,100 Ws machines; best on fine wire and thin sheet | [SUN3] |
| Micro-TIG or pulse-arc | Low energy per spot, 1 to 150 J, spot about 0.5 to 3.5 mm (0.02 to 0.14 in) | Small parts, up to about 5 × 5 mm (0.2 × 0.2 in) welds | [SUN2][AMA] |
| Laser | Narrow zone; fast cooling still makes martensite; a pre- or post-heating pass reduces hardness | Equipment cost; fit-up | [T5][Ng] |
| Brazing or braze welding | Cooler than fusion, still far above stress relief | A spring maker's brazed high-carbon joint "hardens and breaks easily" | [FUS] |

Pressure-welded screens of "high tensile steel" wire are a standard product (ISO 14315, R33-WM);
their joint properties were not found published.

## 7. Stainless: 304 wire and sheet

| Issue | What happens | Control | Source |
|---|---|---|---|
| Sensitization | Chromium carbides at HAZ grain boundaries heated to 600 to 900 °C (1,110 to 1,650 °F): about 50 s at 0.08 % C, about 8 h at 0.03 % C [T3]; 2 to 3 min at 1,300 °F (700 °C) for 0.062 % C 304 [NI1] | 304L where corrosion matters, ER308L or ER309L, low heat, stringers, interpass below 100 °C (212 °F) | [T3][NI1][L5][SAS] |
| Sugaring on the back | Granular chromium oxide where the hot back face meets air, mostly on full-penetration welds | Argon back purge when the weld penetrates or the back glows: a grooved copper or stainless bar (not carbon steel) fed 5 to 10 cfh, vented [S, CK]; pipe is purged below 1 % O2 [NI1]; fast low-heat welds help | [M8][L8] |
| Heat tint | Oxide over chromium-depleted metal | Pickle (HNO3 + HF) or electroclean; mechanically only with clean stainless or alumina media, no sand or grit; straw up to AWS D18.2 color 3 is accepted in most water service | [SS][NI2] |
| Carbon pickup | Oil, marker and dirt add carbon; never strike on a carbon block | Non-chlorinated degreaser | [SAS][L3][NI2] |
| Free iron | Carbon-steel grit, brushes and tables embed iron that rusts | Separate tools; ferroxyl test; pickle | [NI2][SS] |

Where 304 was chosen only for wear or as non-magnetic, heat tint is mostly cosmetic (inference).

## 8. Inspection and pull or peel testing

| Check | Method | Acceptance basis |
|---|---|---|
| Visual, every weld | Fusion at both toes; no notch, burn-through or crack | D9.1:2000 preview: complete fusion; one pore up to 0.5t or three up to 0.25t per 1 in (25 mm) [A3b]; 2026 text **Needs the standard** |
| Macroetch | Section across the weld; fusion into wire and plate, throat | B2.1 Annex H macroetch procedure [A2] |
| Pull (shear) test | Load the wire along the plate to failure | ASTM A1064 asks welded wire reinforcement for 35,000 × the larger wire's area, in lbf [WRI]; for wire to plate only an analogy (inference) |
| Peel test | Bend the wire up off the plate | Pass if the wire fails outside the weld (inference); ISO 10447 covers peel tests of spot and projection welds [ISO] |
| Hardness (high-carbon wire) | Traverse across the HAZ | Set a limit with the customer; none found for wire (inference) |

Wire areas and A1064-style loads:

| Wire | Area | 35 ksi × area | Break load, A229 Class I (R38-SWS tensile) |
|---|---|---|---|
| 0.030 in (0.76 mm) | 0.00071 in² (0.46 mm²) | 25 lbf (110 N) | |
| 0.062 in (1.57 mm) | 0.00302 in² (1.95 mm²) | 106 lbf (470 N) | about 746 lbf (3.3 kN) at 247 ksi |
| 0.120 in (3.05 mm) | 0.01131 in² (7.30 mm²) | 396 lbf (1.76 kN) | about 2,490 lbf (11.1 kN) at 220 ksi |
| 0.148 in (3.76 mm) | 0.01720 in² (11.1 mm²) | 602 lbf (2.68 kN) | |
| 0.192 in (4.88 mm) | 0.02895 in² (18.7 mm²) | 1,013 lbf (4.51 kN) | |
| 0.250 in (6.35 mm) | 0.04909 in² (31.7 mm²) | 1,718 lbf (7.64 kN) | about 9,080 lbf (40.4 kN) at 185 ksi |

A weld that holds only the 35 ksi figure on a spring wire holds a small fraction of the wire's
strength. Set the pass load from the part's service load or require failure in the wire (inference).

## 9. Procedure qualification: which document fits

| Document | Scope, as its preview states | Fit for wire to plate |
|---|---|---|
| AWS D1.1:2025 | Structural steel 1/8 in (3 mm) and over (R35-WC) | GTAW not prequalified (R35-WP); round wire is not a D1.1 member type (inference) |
| AWS D1.3/D1.3M:2025 | Structural sheet "equal to or less than 3/16 in [5 mm]", yield to 80 ksi, welded "to other structural sheet steels or to supporting structural steel members"; some GTAW WPSs prequalified [A1] | Plate side only: a wire is neither, and no prequalified joint is wire to sheet, so Clause 6 qualification with the Engineer's approval (inference) |
| AWS D9.1/D9.1M:2026 | Nonstructural sheet to 0.250 in (6.4 mm) and attachments that stiffen or support it; not structural (points to D1.3); includes braze welding [A3] | Non-load-bearing wires on sheet only (inference) |
| AWS D14.0/D14.0M:2024 | Machinery; prototype test (Method I), standard tests or prequalification (R35-WC [K1]) | Best fit when the customer's machine specification invokes it: test the real joint as Method I (inference) |
| AWS B2.1/B2.1M:2026 | General qualification, GTAW included; "Materials not listed require separate qualification"; clauses on special coupons (4.6), coupons under 1/16 in (4.12), workmanship tests (5.3) [A2] | **Best fit where no code is named** (inference): a special coupon copies the real joint. Annex C listing of spring wire: **Needs the standard** |

**D1.3 or B2.1?** B2.1, for the wire joint: D1.3 covers sheet to sheet or to a structural member,
while B2.1 allows a special coupon. Under a D1.3 contract, qualify the wire joint by B2.1 or a
D14.0 prototype test with the Engineer's approval (inference).

## Issues and resolutions

| Problem | Cause | Fix | Source |
|---|---|---|---|
| Wire melts off before the plate wets | Arc on the wire; current set for the wire alone | Arc on the plate, puddle washes onto the wire; chill bar; smaller tungsten | [M7][M3] |
| Arc jumps to the wire crown | Wire is the nearest point to the tungsten | Sharp point, short arc, high-frequency pulse to stiffen the arc (inference) | [M4][M1] |
| Porosity on carbon steel | No deoxidizer added; mill scale, drawing soap or oil; rimmed sheet | Clean to bright metal; ER70S-2 or -6 rod, not autogenous | [L1][L2][S, AWS forum] |
| Porosity on coated wire | Zinc coating (A764 Type B) | Strip the zinc at the weld; ventilate | [E1] |
| Undercut or notch in the wire | Arc dwell on the wire | Lower current, faster travel, add rod; notch is a fatigue start (R36-HWF) | [M3] |
| Plate warps | Heat input, long continuous runs | Balance and backstep; chill bars; preset; on vibrating parts keep welds continuous | [L7], R36-HWF |
| Crack beside a weld on spring wire | Martensite and hydrogen in high-carbon HAZ | Don't weld spring wire in the span; use mechanical retention; if forced, 309L, preheat, test | [T1][T2][MW] |
| Gray granular crust on the back of stainless | No back purge on a through-penetrating weld | Grooved argon backing bar; lower heat; grind and pickle or scrap | [M8][L8] |
| Rust streaks on stainless after welding | Free iron from carbon-steel tools; heat tint | Separate tools; pickle and passivate | [NI2][SS] |
| Brittle 304-to-carbon joint | Autogenous or 308L weld diluted by carbon steel | ER309L | [L5], R33-FW |
| Weld passes visual, fails pull test | Lack of fusion into the wire underside | Macroetch the trial joints; qualify the joint | [A2] |

## Gaps

- **Amperage for wire-to-plate fillets:** every table is by sheet thickness. Run shop trials per
  wire size and record them on a PQR with macroetch and pull tests.
- **Strength of a GTAW weld on a wire under 3/8 in radius:** no code throat; test it (§8).
- **B2.1:2026 clauses 4.6, 4.12, 5.3 and Annex C; D9.1:2026 acceptance; D14.0 Method I:** buy them.
- **Resistance- or CD-welded high-carbon wire joint properties; SMI guidance:** ask Sunstone, Amada
  Weld Tech or Strecker for test welds on the shop's wire, and ask SMI.
- **Purge oxygen for flat sheet:** only pipe guidance was found; use a purge monitor or D18.2 color.
- **A229 tempering temperature:** ask the wire maker how far preheat can go before softening.

## Sources

All read 2026-12-09.

- [M1] Miller, "All About Tungsten in TIG Welding" (2026-03-11).
  https://www.millerwelds.com/en-us/resources/knowledge-hub/tig-welding/filler-metal-equipment-setup/all-about-tungsten-in-tig-welding-types-selection-and-use
- [M2] Miller, Dynasty 210 / Maxstar 210 owner's manual OM-270536H, §16 Selecting tungsten.
  https://contenthub.itwwelding.com/api/public/content/miller-electric-mfg-llc%2Fowners-manual%2F4f5530-o270536h_mil.pdf?v=271e1058
- [M2b] Miller, WP-17 TIG torch owner's manual OM-225427E, §5.
  https://contenthub.itwwelding.com/api/public/content/miller-electric-mfg-llc%2Fowners-manual%2FPIM%2F10c1ad-o225427e_wld.pdf?v=52a05e0d
- [M3] Miller, "Successfully Welding Sheet Metal with MIG and TIG".
  https://www.millerwelds.com/en-us/resources/knowledge-hub/automotive-welding/successfully-welding-sheet-metal-with-mig-and-tig
- [M3b] Miller, "How to Control Welding Heat Input When Working With Thin Material" (2024-02-13).
  https://www.millerwelds.com/en-us/resources/knowledge-hub/automotive-welding/how-to-control-welding-heat-input-when-working-with-thin-material
- [M4] Miller, "Understanding TIG Pulse Settings With Ron Covell" (2026-03-11).
  https://www.millerwelds.com/en-us/resources/knowledge-hub/tig-welding/how-to/understanding-tig-pulse-settings-with-ron-covell
- [M5] Miller Europe, "Advanced Inverter and Waveform Controls: DC Pulsing" (2021-05-28).
  https://millerweldseurope.com/miller-technologies/understanding-advanced-inverter-and-waveform-controls-dc-pulsing/
- [M6] Miller, "Pulsed TIG Helps Reduce Costs ... Welding Stainless Steel" (2023).
  https://www.millerwelds.com/en-us/resources/knowledge-hub/tig-welding/how-to/pulsed-tig-helps-reduce-costs-and-increase-productivity-when-welding-stainless-steel
- [M7] Miller Welders (YouTube channel), "TIG Tips and Techniques". https://www.youtube.com/watch?v=R2yabMkuFD8
- [M8] Miller, "Stainless Steel Welding Defects in Food Grade Applications" (2026-07-07).
  https://www.millerwelds.com/en-US/resources/knowledge-hub/industrial-welding/food-grade-stainless-steel-welding-defects-causes-how-to-avoid-them
- [M9] Miller, "How to Weld Stainless Steel Tube and Pipe" (2024-05-01).
  https://www.millerwelds.com/en-us/resources/knowledge-hub/industrial-welding/tube-pipe/how-to-weld-stainless-steel-tube-and-pipe-best-practices-for-corrosion-resistance-and-productivity
- [L1] Lincoln, Lincoln ER70S-2 TIG product page. https://www.lincolnelectric.com/en/products/lincolner70s2_gtaw
- [L1b] Lincoln, ER70S-2 TIG rod data sheet (Australia).
  https://ch-delivery.lincolnelectric.com/api/public/content/d943f22eaf8d46bcbb91d56074dc1b88?v=721da61b
- [L2] Lincoln, MIG Wires and TIG Rods (ER70S-6 TIG cut lengths).
  https://www.lincolnelectric.com/en-AU/Products/Filler-Metals/MIG-Wires-and-TIG-Rods
- [L3] Lincoln, *Stainless Steels Welding Guide*, C6.4000 (10/14).
  https://ch-delivery.lincolnelectric.com/api/public/content/468b884c48d34770b842ed4d20610306?v=edd177d4
- [L4] Lincoln, *TIG DC Range* brochure (Prestotig), suggested setup tables.
  https://ch-delivery.lincolnelectric.com/api/public/content/49147e6b06264e71a6961b429026146f?v=9d3d2121
- [L5] Lincoln, *C6.15 Techalloy Product Guide*.
  https://ch-delivery.lincolnelectric.com/api/public/content/65bf2d1bc4f343d39ea677484e8adc8b?v=f6b6d129
- [L6] Lincoln, *C7.710 Hardfacing Product Guide*, preheat recommendations.
  https://ch-delivery.lincolnelectric.com/api/public/content/cb1103a79670484faf333bbd9245f540?v=b3134a14
- [L7] Lincoln, "Weld Distortion". https://www.lincolnelectric.com/en/welding-and-cutting-resource-center/welding-how-tos/weld-distortion
- [L8] Lincoln, *Arc* magazine, "Master Class: Purging Stainless" (2019-12-05).
  https://www.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Arc-Magazine/Issues/2019-Winter_Issue-Landing-Page/Magazine-Article---Winter19---Master-Class
- [E1] ESAB, "Best Practices for Welding Thin Materials" (2021-07-19).
  https://esab.com/us/nam_en/esab-university/articles/best-practices-for-welding-thin-materials/
- [E2] ESAB, "What Are the Advantages of Autogenous Welding?" (2025-08-18).
  https://esab.com/ca/nam_en/esab-university/articles/what-are-the-advantages-of-autogenous-welding-ami/
- [A1] AWS, *D1.3/D1.3M:2025 Structural Welding Code—Sheet Steel*, preview. https://pubs.aws.org/Download_PDFS/D1.3-D1.3M-2025-PV.pdf
- [A2] AWS, *B2.1/B2.1M:2026*, preview. https://pubs.aws.org/Download_PDFS/B2.1-B2.1M-2026-Final%20Print_PV.pdf
- [A3] AWS, *D9.1/D9.1M:2026 Sheet Metal Welding Code*, preview. https://pubs.aws.org/Download_PDFS/AWS_D9.1M_Final_PV.pdf
- [A3b] AWS, *D9.1M/D9.1:2000*, preview (superseded; acceptance clause). https://pubs.aws.org/Download_PDFS/d9.1m-d9.1-2000PV.pdf
- [AISC] AISC, *ANSI/AISC 360-16*, Tables J2.2 and J2.4, Section J2.3.
  https://account.aisc.org/Common/Uploaded%20files/Products/A360-16W.pdf
- [T1] TWI, Job Knowledge 46, "Hydrogen Cracks in Steels: Prevention and Best Practice".
  https://www.twi-global.com/technical-knowledge/job-knowledge/defects-hydrogen-cracks-in-steels-prevention-and-best-practice-046
- [T2] TWI, Job Knowledge 19, "Weldability of Materials: Carbon Manganese and Low Alloy Steels".
  https://www.twi-global.com/technical-knowledge/job-knowledge/weldability-of-materials-carbon-manganese-and-low-alloy-steels-019
- [T3] TWI, Job Knowledge 104, "Welding of Austenitic Stainless Steel, Part 2".
  https://www.twi-global.com/technical-knowledge/job-knowledge/welding-of-austenitic-stainless-steel-part-2-104/
- [T4] TWI, Job Knowledge 103, "Welding of Austenitic Stainless Steel".
  https://www.twi-global.com/technical-knowledge/job-knowledge/welding-of-austenitic-stainless-steel-103
- [T5] TWI, Gerritsen and Howarth, "Laser and Laser-Arc Hybrid Welding in European Shipbuilding".
  https://www.twi-global.com/technical-knowledge/published-papers/a-review-of-the-development-and-application-of-laser-and-laser-arc-hybrid-welding-in-european-shipbuilding
- [Ng] E. S. Ng et al., "Improved Hardness Characteristic of CO2 Laser Welded High Carbon Steels", CLEO/Europe 1996, abstract.
  https://opg.optica.org/abstract.cfm?uri=CLEO_Europe-1996-CThE3
- [SS] SSINA, *Stainless Steel Fabrication*. https://www.ssina.com/wp-content/uploads/2019/06/fabricate.pdf
- [SAS] SASSDA (Southern Africa Stainless Steel Development Association), *The Welding of Stainless Steels*.
  https://sassda.co.za/wp-content/uploads/2023/06/Sassda-Welding-Handbook.pdf
- [NI1] Nickel Institute (as NiDI), *Guidelines for the Welded Fabrication of Nickel-Containing Stainless Steels*, No. 11007; copy hosted by IMINOX.
  https://iminox.org.mx/aplicainox/wp-content/uploads/alimentaria/2012/03/DRF02.pdf
- [NI2] Nickel Institute, *Fabricating Stainless Steels for the Water Industry*, No. 11026 (2005); copy hosted by stalenierdzewne.pl [S host].
  https://www.stalenierdzewne.pl/wp-content/uploads/2024/12/fabricatingstainlesssteelsforthewaterindustry_guidelinesforachievingtopperformance_11026_-3.pdf
- [CK] CK Worldwide (torch maker), "TIG Welding Stainless Steel: Settings, Purging, and Techniques" [S].
  https://www.ckworldwide.com/news/tig-welding-stainless-steel-settings-purging-and-techniques-for-clean-corrosion-resistant-welds
- [STR] Strecker (wire butt-welder maker), "Annealing". https://www.streckerusa.com/us/products-procedures-annealing
- [ASM] ASM International, "Failures of Upset Butt Welds in Hardenable High-Carbon Steel Wire Because of Martensite Formation and Poor Wire-End Preparation" (abstract). https://doi.org/10.31399/asm.fach.bldgs.c0047694
- [MW] MW Components (spring maker), "How Coil Springs Are Made", "Can Coil Springs Be Welded?". https://www.mwcomponents.com/how-coil-springs-are-made
- [FUS] Fusehatsu Industry (spring maker), "Welding of spring products and materials".
  https://www.fusehatsu.co.jp/com_info/fusehatsu/about-spring/Welding-of-spring-products-and-materials.html
- [TOK] Tokai Spring Industries, forum answer "Welding a spring wire" (2009). https://www.tokaibane.com/en/topic/10757
- [TOK2] Tokai Spring Industries, forum answer "It is said that welding is not recommended to spring steel" (2019). https://www.tokaibane.com/en/topic/10785
- [ACX] Acxess Spring, "How to Heat Treat Spring Steel" [S]. https://www.acxesspring.com/how-to-heat-treat-spring-steel.html
- [SUN2] Sunstone Welders, Orion 150s pulse arc welder. https://www.sunstonewelders.com/products/orion-150s-pulse-arc-welder-our-best-selling-model-1
- [SUN3] Sunstone, *CDDP Welder User's Guide*, copy hosted by ProSMT [S host]. https://prosmt.com/wp-content/uploads/2025/09/Sunstone_CDDP_Welder_User_Guide_Part_1175.pdf
- [AMA] Amada Weld Tech, "Micro TIG Welding". https://amadaweldtech.com/product-category/micro-tig-welding/
- [AMA2] Amada Weld Tech, *Solutions Brochure* 2026. https://amadaweldtech.com/wp-content/uploads/2023/04/AMADA-WELD-TECH-Solutions-Brochure-2026.pdf
- [WRI] Wire Reinforcement Institute, "Weld Shear Requirements in ASTM A1064" (2023-01).
  https://wirereinforcementinstitute.org/technical-resources/technical-blog-and-case-studies/weld-shear-requirements-astm-a1064
- [ISO] ISO 10447:2022, *Peel and chisel testing of resistance spot and projection welds*. https://www.iso.org/standard/82253.html
- [S, AWS forum] AWS Forum, "Mild steel porosity" (2003). https://app.aws.org/forum/topic_show.pl?tid=4470
- [S, Aviation Pros 2008] J. Luck, "10 Tips for TIG Welding Sheet Metal", *Aviation Pros* (2008-09-25).
  https://www.aviationpros.com/aircraft-maintenance-technology/mros-repair-shops/shop-equipment/welding-equipment/article/10377707/10-tips-for-tig-welding-sheet-metal
- Earlier runs in `research/runs/`: R33-FW `2026-12-04-R33-forming-and-welding.md`, R33-SM `-R33-screen-media.md`, R33-WM `-R33-welding-and-materials.md`, R35-WC `-R35-welding-codes.md`, R35-WP `-R35-welding-practice.md`, R36-HWF `-R36-hook-weld-fatigue.md`, R38-SWS `2026-12-05-R38-screen-wire-specs.md`.
