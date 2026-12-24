# Verification: R33 screen media (2026-12-04)

Research for a small US fabricator's engineering team on screening media: perforated plate, woven and piano-wire screens, hooks, CAD practice. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| ISO 10630:1994 is current (confirmed 2022) and covers perforated low-carbon steel plate screens, holes 1 to 125 mm, at most 12.5 mm thick | verified | [ISO 10630:1994](https://www.iso.org/standard/18723.html) |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Industrial screening media: standards and trade practice for drafting and manufacture

Research for a small US fabricator that draws and makes perforated plate, woven wire screens,
self-cleaning (piano-wire) screens and their hook strips, with SOLIDWORKS, AutoCAD LT and ProNest
feeding plasma tables. Read 2026-12-04. It extends section 6 of
`standards-welding-materials.md` (which already lists the scopes of ASTM E2016, ISO 9044,
ISO 14315 with its aperture and size tolerances, ISO 4783, ISO 2194, ISO 7806, ISO 10630,
DIN 24041 and the IPA handbook). This file adds the clause-level content found in free previews,
the trade conventions for hooks and screen sections, and the CAD and ProNest practice.

Source keys in brackets resolve in [Sources](#sources). `[S]` marks a secondary or commercial
source. Paywalled standards are cited by scope, edition and date from the publisher; clause text
is quoted only where a free official preview shows it.

---

## One-page summary

1. **Perforated plate has a complete, free, primary rule set for punched plate, and none for
   thermally cut plate.** ISO 7805-1 (3 mm and thicker, 1984) and ISO 7805-2 (under 3 mm, 1987)
   give the patterns, five pitch/hole ratios and the tolerance formulas; ISO 7806 (1983) gives
   the designation code; ISO 10630 (1994) adds requirements and test methods for low-carbon
   plate up to 12.5 mm thick. All are current (confirmed 2022). **There is no ISO 7805-3.** The
   IPA handbook gives the US equivalents in inches. Every one of them assumes a punch press:
   hole size is measured on the punch side, margins come from the die layout, and the minimum
   hole is about one plate thickness. A shop that perforates with plasma has to write its own
   rules for hole-to-thickness ratio, taper, and flatness, and say so on the drawing
   [R1][R2][R3][R6].

2. **ISO 7805 tolerances are formulas you can put in a spreadsheet.** For plate 3 mm and up:
   average hole size ±w(4.5 − lg w)/100, average pitch ±p(4 − lg p)/100, any single pitch
   within twice that (w, p in mm). Under 3 mm the hole formula changes below 6.3 mm, any single
   hole is within twice the average tolerance, and no bar may be narrower than half the hole.
   A 1/2 in (12.5 mm) hole gets ±0.4 mm (about ±0.017 in) under ISO; the IPA table gives
   ±0.011 in for the same nominal size, so the two do not agree and the drawing has to name
   one [R1][R2][R6].

3. **Open area formulas are standard and simple.** 60 degree staggered round: 90.69 (d/p)^2
   percent; straight-line round: 78.54 (d/p)^2; square holes, straight or staggered: 100
   (s/p)^2; woven square mesh: 100 w^2/(w + d)^2; slots, harp and wedge wire: 100 w/(w + d)
   [R6][R8][R10][R30]. IPA's tabulated patterns check against these (1/2 in on 11/16 in
   staggered: 48 percent computed, 47 percent listed).

4. **Hook strips are only lightly standardized.** ISO 14315 (1997) defines side tensioning with
   upward-bent hooks (dimension b_ho) and end tensioning with downward hooks or one hook and a
   flat tension bar (a_hi, a_hio), and its tolerances; the hook profile itself is trade
   practice. The trade convention is: side-tension sections are ordered by the dimension over
   the outside of the hooks, end-tension sections by the inside; hook angle about 45 degrees for
   side tension, parallel-leg or U (180 degree) hooks for end tension; reinforcing shroud or a
   double fold on fine wire, a plain formed hook on heavy wire [R9][R18][R19][R20][R21].

5. **SOLIDWORKS can carry thousands of real holes if the pattern is built right.** A Fill
   Pattern with the Perforation layout gives instance spacing, stagger angle, margins and a
   validated instance count usable in notes and custom properties [R23][R24]. The **Geometry
   pattern** option cut a measured 841-hole rebuild from 25.34 s to 1.34 s [R25][S]. The
   cosmetic hole pattern is an appearance only: it makes no geometry, so it can not feed the
   flat-pattern DXF that ProNest needs [R26][S]. The answer for a plasma shop is two
   configurations of one part (holes for the DXF, cosmetic or blank for assemblies), not a
   choice between them.

Comparison table: what governs each product

| Product | Product standard (current) | Opening and wire choice | Designation on a drawing | Free primary text found |
|---|---|---|---|---|
| Perforated plate, punched, low-carbon steel | ISO 7805-1:1984, ISO 7805-2:1987, ISO 10630:1994; IPA handbook (US) | ISO 2194 R 10 then R 20, R 40; five pitch/hole ratios | ISO 7806 code, e.g. `R10 T16`; IPA: hole, centers, pattern, direction | ISO 7805-1/-2, ISO 7806 previews; IPA PDF |
| Perforated plate, plasma or laser cut | None found; ISO 9013 for the cut edge | as above | as above, plus cut-side and taper note | Hypertherm process guidance only |
| Woven wire cloth up to 16 mm | ISO 9044:2016; ASTM E2016-22 | ISO 4783-2:1989 | ISO: `w x d, material, weave`; US: mesh or opening, wire, alloy, crimp | ISO 9044 preview |
| Pre-crimped or welded screens 1 to 125 mm | ISO 14315:1997 | ISO 4783-3:1981 | `w x d, material, type` | ISO 14315 preview |
| Self-cleaning (piano, harp, diamond, triangle) | None found | trade tables | opening, wire, material, strip spacing | manufacturer pages only [S] |
| Wedge (profile) wire | None found; DIN 4185-3:2000 terms only | trade tables | slot, profile wire, support rod, pitch | manufacturer pages only [S] |
| Wire for screens | ISO 4782:1987 (25 to 0.02 mm); ASTM A227, A228, A229, A313, A580 | | | catalog pages |
| Test sieves (not production screens) | ASTM E11-24, E323-11(2021); ISO 3310-1:2016, -2:2013; ISO 2591-1:1988 | ISO 565 | sieve designation | publisher pages |

---

## 1. Perforated plate

### 1.1 The standards, and what each one actually says

**ISO 7805-1:1984, Industrial plate screens, Part 1: Thickness of 3 mm and above.** Current,
confirmed 2022. Scope: "three patterns using round (circular) and square perforations in low
carbon steel plate of 3 mm thickness and above. The sizes of holes range from 125 to 3.15 mm
inclusive. Five ratios of pitch to hole are prescribed which result in nominal open areas
ranging from about 64 to 23 %" [R4]. From the free French-language preview [R1]:

- Patterns: round holes 60 degrees staggered (equilateral triangle), open area = 0.9 (w/p)^2;
  square holes in line, and square holes half-pitch staggered, both (w/p)^2.
- Hole sizes from ISO 2194, first choice R 10, then R 20, then R 40 if necessary.
- Pitch from five pitch/hole ratios: 1.25, 1.4, 1.6, 1.8 and 2, giving about 58, 46, 35, 28 and
  23 percent open area for round holes and 64, 51, 39, 31 and 25 percent for square holes;
  calculated pitches are rounded to the nearest R 40 number.
- Plate thickness is agreed between purchaser and supplier and "should normally be less than
  the hole size and the bar width" (translated).
- Tolerances (w, p in mm): average hole size ±w(4.5 − lg w)/100; average pitch
  ±p(4 − lg p)/100; any individual pitch within 2 x that. Measured on the **punch-entry face**,
  by tests 2 and 3 of ISO 3310-2.
- Designation: hole shape, hole size, arrangement and orientation, pitch, by the ISO 7806 code.
  The purchaser also states thickness, plate shape and size, and material.

Worked values from the formula: 6.3 mm hole ±0.23 mm; 12.5 mm ±0.43; 25 mm ±0.78; 50 mm ±1.40;
pitch 10 mm ±0.30, 20 mm ±0.54, 40 mm ±0.96. The preview's own table lists 25 mm ±0.8 and
12.5 mm ±0.4 [R1].

**ISO 7805-2:1987, Part 2: Thickness below 3 mm.** Current, confirmed 2022. From the free English
preview [R2]: same three patterns (named T-arrangement for 60 degree round, U for square in line,
Z for square half-pitch staggered), same five ratios, holes down to 0.5 mm round and 2 mm
square. Differences from Part 1:

- Average hole size: above 6.3 mm, ±w(4.5 − lg w)/100; at 6.3 mm and below,
  ±w(14 − 12.5 lg w)/100, minimum 0.1 mm.
- Any individual hole within 2 x the average tolerance.
- Average pitch: 6.3 mm and above ±p(4 − lg p)/100; below 6.3 mm ±5p/100.
- "The measured width of any bridge (bar) shall be not less than 0,5 times the nominal size of
  hole."
- Holes tested with a limit plain plug gauge; average from about 20 consecutive holes; pitch over
  at least 20 pitches, e.g. with a transparent rule.
- Thickness "shall be less than the size of holes and also less than the bridge width (bar)."

**ISO 7805-3 does not exist.** Searches of ISO's catalog and national resellers found only
Parts 1 and 2. The only "Part 3" in this field is India's IS 2405 (Part 3), a national sieve
standard [R5][S].

**ISO 10630:1994, Industrial plate screens: Specifications and test methods.** Current, confirmed
2022; 9 pages; ISO/TC 24/SC 8. Applies to low-carbon steel plate to ISO 7805-1 and -2, round holes
from 1 mm and square from 4 mm up to 125 mm, up to 12.5 mm thick, flat or coiled [R3]. The free
preview shows only scope and definitions [R7]:

- Its normative references are ISO 2194:1991 and ISO 7805-1 and -2.
- "plate": flat rolled material 3 to 12.5 mm; "sheet": under 3 mm; after perforating both are
  "perforated plate."
- "perforated plate: Screening surface consisting of a plate with uniform holes in symmetrical
  arrangement. The holes may be square, slotted, circular or of other regular geometrical shape."
- "plate thickness: Thickness of the plate before perforation."
- "feed direction: Direction in which a plate or sheet was fed through the perforating press."
- "punch side: Surface of a perforated plate which the punch entered."

Its flatness, size and squareness tolerances are behind the paywall and were **not read**.

**ISO 7806:1983, Codification for designating perforations.** Current, confirmed 2022. The free
preview contains the whole normative text [R8]. It is the code to put on a drawing for a metric
or international customer:

| Item, in this order | Code |
|---|---|
| Hole shape | `R` round; `C` square, sides parallel to plate edges; `CD` square, diagonals parallel to edges; `H` hexagon; `LR` slot, round ends; `LC` slot, square ends |
| Aperture, mm | after the shape symbol; slots as width x length, e.g. `LR4x20` |
| Arrangement | `U` holes at rectangle corners (straight line); `Z` rectangle corners plus diagonal centers (staggered); `M` square corners plus centers; `T` equilateral triangles (60 degree staggered) |
| Pitch, mm | `U` and `Z`: both pitches, shorter first, joined by `x` (one value if equal, `U` only); slots: pitch across the slot width first; `M` and `T`: one pitch |
| Orientation | `T`: Orientation 1 = pitch p parallel to the longer plate edge; Orientation 2 = parallel to the shorter edge. `U`/`Z` round, square, hex: Orientation 1 = shorter pitch parallel to the longer edge. Slots: Orientation 1 = slot width parallel to the longer edge |

Examples from the standard: `R10 U15x20`, `C5 Z10x20`, `LR3x10 U12x18`, `LC3x10 Z18x12`,
`CD8 M12,5`, `H10 T16`, `LR3x18 Z12x36 Orientation 1`. ISO 7806 also says the purchaser should
state size, thickness and material in addition to the code, and that the code came from the
European perforators' association EUROPERF (1968) [R8].

**The IPA's default is ISO 7806's Orientation 1.** IPA: "Normally the straight row of a
staggered pattern will run the long way of the sheet" [R6]; ISO 7806: T-arrangement Orientation 1
has the pitch (the straight row of closely spaced holes) parallel to the longer edge [R8].

**Industrial Perforators Association, *Designers, Specifiers and Buyers Handbook for Perforated
Metals*.** The PDF is dated (c) 1993, 124 pages; its trade-practice terms say the 1978 handbook's
"Perforating Standards and Practices ... shall prevail unless specifically excluded or modified"
[R6]. Section 6.2 of the welding file covered its existence; the clause content follows in 1.2 to
1.6 below.

### 1.2 IPA standard patterns and designations

The IPA numbers its standard round-hole 60 degree staggered patterns 100 to 131, for example
[R6]:

| IPA no. | Hole | Centers | Open area |
|---|---|---|---|
| 106 | 1/16 | 1/8 | 23 % |
| 113 | 1/8 | 3/16 | 40 % |
| 115 | 1/8 | 1/4 | 23 % |
| 118 | 3/16 | 1/4 | 51 % |
| 121 | 1/4 | 3/8 | 40 % |
| 123 | 1/4 | 1/2 | 23 % |
| 124 | 3/8 | 1/2 | 51 % |
| 128 | 1/2 | 11/16 | 47 % |
| 131 | 3/4 | 1 | 51 % |

Pattern conventions from the handbook [R6]:

- **60 degree staggered round** is the strongest and most common; round holes are 80 percent of
  the industry's output. In the "closed pattern" the stagger runs across the sheet width and "the
  straight row of closely-spaced holes is parallel to the long dimension"; the "open pattern" is
  special order and reverses the directional strength.
- **45 degree staggered round** is a standard option, weaker than 60 degree and with less open
  area.
- **Straight line** patterns are weaker and stretch the material more.
- **Square holes** are standard in straight line; staggered is available; both weaker than round
  and costlier.
- **Slots**: side staggered, end staggered and straight line are all IPA standards; the order must
  say whether the slot's long dimension is parallel to the sheet's long or short side, and for
  sieving "the direction of flow must be clearly stated."

The handbook also gives yield-strength and stiffness ratios for perforated vs solid plate, by
direction, for patterns 100 to 131 (for example pattern 121, 40 percent open: S*/S = 0.333 across
the stagger and 0.270 along the rows; E*/E = 0.310) [R6]. Useful when a screen plate is checked
for span between supports.

### 1.3 Open area formulas

| Pattern | Open area, percent | Source |
|---|---|---|
| Round, 60 degree staggered, hole D on centers C | 90.69 D^2/C^2 (ISO rounds it to 0.9 (w/p)^2) | [R6][R1] |
| Round, straight line (square grid) | 78.54 D^2/C^2 | [R6] |
| Round, 45 degree staggered (special) | 157.08 D^2/S^2 | [R6] |
| Square holes, straight or staggered, side S on centers C | 100 S^2/C^2 | [R6][R1] |
| Hexagon, staggered, across flats D | 100 D^2/C^2 | [R6] |
| Slot, square ends, L x W, centers C1 and C2 | 100 L W/(C1 C2) | [R6] (IPA writes C^2) |
| Slot, round ends | 100 (L W − 0.2146 W^2)/(C1 C2) | derived here from the square-end case |
| Holes per square inch | %OA/(78.54 D^2) | [R6] |

The 45 degree formula holds when S is the straight-row (square-cell) pitch: two holes per S^2
cell gives 2 x 0.7854 D^2/S^2. That reading is geometry, not stated in the text extraction; check
the IPA figure before using it. Check of the 60 degree constant: pi/(2 sqrt 3) = 0.9069.

### 1.4 Minimum hole and bar for punching, plasma and laser

| Process | Rule | Source |
|---|---|---|
| Punching, carbon steel and aluminum | Hole not less than thickness; "Stay at 2-to-1 or larger if possible"; bar not thinner than thickness | IPA [R6] |
| Punching, stainless and higher-strength | "drop at least one thickness gage thinner than hole diameter" | IPA [R6] |
| Punching, ISO screens | Thickness less than hole and less than bar; under 3 mm, no bar narrower than 0.5 x hole | [R1][R2] |
| Plasma, general | "The general rule is to use a one-to-one thickness-to-hole ratio." Small hole defined as diameter under 1.5 x thickness | Hypertherm [R11][R12] |
| Plasma, Hypertherm True Hole | Mild steel only, up to 1 in (25 mm); diameter-to-thickness 2:1 to 1:1, "may deliver 0.5:1 ratio depending on OEM machine design"; XPR or HPRXD systems; not for water tables at or above plate surface; "does not provide any benefits for stainless steel or aluminum" | Hypertherm [R13][R14] |
| Plasma, conventional vs high tolerance | Conventional: 0.030 in accuracy, 3 to 5 degree bevel; high tolerance: 0.010 in, 0 to 3 degrees, holes "as small as 4.76 mm (3/16")" | Hypertherm [R12] |
| Laser, fiber | Job-shop rules vary from 0.5 x thickness in thin sheet to 0.75 x over 3 mm and 1.0 x at 15 mm and up | [R15][S][R16][S] |

Consequences for a plasma shop making screen plate in A36 and AR grades from 3/16 in to 5 in:

- Below about 1:1, plasma holes are not reliable; a 1 in AR plate wants holes of 1 in or more.
  True Hole is stated for "mild steel"; whether the setup's True Hole processes cover AR400 to
  AR500 was **not found** and is a question for the dealer.
- ISO's "thickness less than hole and less than bar" and IPA's 1:1 bar rule were written for
  punching but are sound defaults for plasma bars too: a bar narrower than the plate is thick
  will overheat and distort.
- Hypertherm's hole technique: lead in from the hole center, no lead-out but a 0.100 in overburn,
  holes under 1 in at 60 percent of the contour feed rate, working height control [R11]. A
  Hypertherm application engineer adds: for holes under 1.25 in, lock the arc-voltage height
  control after the pierce [R17][S].

### 1.5 Margins, blank areas, flatness, camber, crown, burr, taper

**Margins (IPA) [R6].** Punching leaves an unfinished pattern at each end; that is the IPA
standard end. A finished end pattern is non-standard and must be specified. Side margins
"introduce stresses into the sheet and cause distortion"; uneven margins can buckle the sheet
beyond what roller leveling corrects. Approximate minimum unperforated side margins, limited by
die layout: 30 to 20 ga safe edge; over 20 to 14 ga about 1/5 in; over 14 to 8 ga 1/4 in;
over 8 ga to 3/8 in 1/2 in; over 3/8 to 5/8 in 3/4 in; over 5/8 to 1 in 1 in. "Designers are
requested to avoid different margins whenever possible."

**Blank areas (IPA) [R6].** Two ways to dimension unperforated areas: Figure A, standard, where
each distance X "is subject to the permitted tolerance of pitch"; Figure B, special, dimensioned to
avoid cumulative error, which "entails more work - Higher Costs!" Each value's tolerance is pitch
tolerance plus feed repeatability.

**Flatness (IPA) [R6].** Measured on a flat table, highest point minus thickness; commercial
quality unless specified; for roller-leveled sheet with no or minimum margins; for length over
10 ft, per any 10 ft. Under 36 in the variation should not exceed 1/4 in each way; from 36 to
72 in, 75 percent of the table value but not under 1/4 in. Hot- and cold-rolled steel up to 36 in
wide, commercial / superior: 11 ga to 1/4 in 5/8 / 1/2 in; 5/16 to 3/8 in 9/16 / 15/32 in;
7/16 to 1/2 in 1/2 / 7/16 in; 9/16 to 3/4 in 7/16 / 11/32 in. Heat-treated plate of 185 to
360 HB has its own, larger, table (about 1-1/8 to 1-5/16 in commercial in the text extraction;
the width band is ambiguous in the extraction, so read pages 69 to 70 of the PDF). The handbook
asks for a discussion when margins are not "safe" or "no," blank areas fall inside the pattern,
open area is very high, or "hole diameter and/or bar between holes is less than material
thickness."

**Camber (IPA) [R6].** Commercial, all metals after perforating: to 4 ft 1/8 in; over 4 to 6 ft
3/16 in; over 6 to 8 ft 1/2 in. "Camber is always expressed in 8 ft"; conversion
C2 = L^2 C1/8^2. Coil-to-coil camber can reach 2 in in 20 ft. Unequal side margins cause camber.

**Crowned screen plates (IPA) [R6].** "If a screen plate is to be 'crowned' state the amount of
the crown measured at the centerline." Unless otherwise specified, for screens 3/16 in and
heavier: 3 or 4 ft wide vibrating screens 1/2 in crown; 5 ft 3/4 in; 6 ft and wider 1 in. Width
is across the flow and, with hook flanges, "measured outside the hook flanges"; length is along
the flow; both +0 / −1/4 in. Ask for IPA bulletin 512 when ordering screen plates for vibrating
or revolving equipment (not found online).

**Burr and hole taper on punched plate (IPA) [R6].** A punched hole shows "approximately a 1/3
penetration or shear and a 2/3 breakout," tapering from the punch-entry side. "The normal view of
drawings (upper side) is the punch entry side. The burr-side is the underside. Burr-side must be
stated explicitly for asymmetrical plates." Commercial / superior burr height: up to 24 ga 0.005
/ 0.003 in; over 1/8 to 1/4 in 0.012 / 0.008; over 1/4 to 7/16 in 0.022 / 0.018; over 7/16 in
0.028 / 0.020 in. Heat-treated plate hardness, through-hardened: commercial ±20 HB total,
superior ±15.

**Taper on plasma-cut holes.** Plasma holes taper with "the top of the hole ... larger than the
bottom" [R17][S]; Hypertherm describes the same lagging-arc mechanism as positive bevel [R18a]
and True Hole as the "virtual elimination of hole taper that is typical of plasma cut holes"
[R14]. A punched screen plate therefore has holes that widen downward when the punch side is up,
which relieves near-size particles, while a plasma-cut plate laid torch-side up has holes that
narrow downward. This is an inference from the two sources, not a stated rule: **whether
plasma-cut screen plate should be installed torch side down, and whether the drawing should say
so, needs a decision and a trial.**

**IPA tolerances on openings and bars** [R6]: a table by nominal size in inch and metric. Openings
run about ±2 percent (5 in ±0.100 in; 1 in ±0.020; 1/2 in ±0.011; 1/4 in ±0.009; 1/8 in
±0.006); bars about ±2.5 percent (5 in hole: bar ±0.125 in; 1 in: ±0.030; 1/2 in: ±0.017). Its
metric sizes (125, 106, 100, 90, 75, 63, 53, 50, 45, 37.5, 31.5, 26.5, 25, 22.4, 19, 16, 13.2,
12.5, 11.2, 9.5, 8, 6.7, 6.3, 5.6, 4.75, 4, 3.35 mm) are the test-sieve series, so a US perforated
size and an ASTM sieve size line up.

### 1.6 How perforated plate is called out

From IPA's ordering checklist [R6], ISO 7806 [R8] and ISO 7805 [R1]:

1. Material and thickness (gauge or decimal; thickness before perforating).
2. Overall size; for screen plate, width across flow and length along flow.
3. Hole shape and size.
4. Arrangement (60 degree staggered, straight line, 45 degree, slot stagger).
5. Centers (both pitches when they differ), or open area, or holes per square inch for small
   holes. Give one; the others are reference.
6. Orientation: which way the straight rows or slot lengths run relative to the long edge, and
   the **flow direction** for any screen.
7. Margins: side and end, equal where possible; "minimum or no margins" when they do not matter;
   finished or unfinished end pattern.
8. Blank areas, dimensioned per IPA Figure A unless cumulative error matters.
9. Burr or punch side, or for thermal cutting the torch side.
10. Quality level (IPA commercial, superior, special) or the named tolerance standard.
11. Crown at centerline and hook flanges, if a screen plate.

Example notes:

- Inch, IPA: `PERF: 1/2 DIA ON 11/16 CTRS, 60 DEG STAGGERED, STRAIGHT ROWS PARALLEL TO LENGTH
  (FLOW), 47% OA REF. MARGINS PER VIEW. TOLERANCES PER IPA COMMERCIAL UNLESS NOTED.`
- Metric, ISO: `R12,5 T18 ORIENTATION 1, ISO 7806; TOLERANCES ISO 7805-1.` (18 mm is the
  pitch ISO 7805-1's annex lists for a 12.5 mm hole at about 46 percent nominal open area;
  the exact formula gives 44 percent.)

---

## 2. Woven wire screens

### 2.1 Standards and what they contain

**ISO 9044:2016, Industrial woven wire cloth: Technical requirements and tests.** Third edition,
17 pages; confirmed 2021, under systematic review again from 2026-07-15 [R31]. Square apertures,
steel, stainless or non-ferrous; excludes cloth coated after weaving and pre-crimped or welded
screens (those are ISO 4783-3 and ISO 14315). From the free preview [R30]:

- Definitions: aperture width w "measured in the projected plane at the mid-positions"; pitch =
  w + d; warp runs lengthwise "as woven," weft crosswise; open screening area
  A0 = 100 w^2/(w + d)^2 "rounded to a full percentage value."
- Types of weave named: plain and twilled.
- Mass per unit area rho_A = d^2 rho/(618.1 (w + d)), in kg/m^2 with d, w in mm and rho in
  kg/m^3; for carbon steel (7 850 kg/m^3) rho_A = 12.7 d^2/(w + d). "618,1 is based on the crimped
  wire."
- Aperture and wire combinations shall be chosen from ISO 2194, ISO 4782, ISO 4783-1 or -2 unless
  agreed otherwise.
- Tolerances on aperture (Table 1, apertures 16 mm down to 20 micrometers), three values per size
  and two material columns (austenitic stainless; and steel, copper alloys, aluminum and other
  stainless): **Y** (average aperture, ±), **s0** (maximum standard deviation) and **X** (maximum
  single aperture, + only). Examples, austenitic stainless / other metals: 16 mm Y ±0.69 / ±0.78,
  X +1.89 / +2.09; 10 mm ±0.43 / ±0.50, +1.34 / +1.48; 5 mm ±0.22 / ±0.25, +0.82 / +0.90; 2 mm
  ±0.09 / ±0.10, +0.43 / +0.47; 1 mm ±0.05 / ±0.05, +0.27 / +0.30 (all mm). Formulas:
  Y = (w^0.98/27 + 1.6) x 1.4 (or x 1.6), X = (2 w^0.75/3 + 4 w^0.25) x 1.9 (or x 2.1), in
  micrometers, X not over w. "A line of apertures exceeding the value Xi is deemed to be a major
  blemish."
- Table of contents (clauses not in the preview): major blemishes, overall size, flatness,
  surface, wire material and wire diameter error, inspection documents, ordering, rolls and
  labeling.

So ISO 9044 stops at 16 mm. Coarser mining and aggregate screens (pre-crimped, up to 125 mm) fall
under ISO 14315, whose tolerances section 6.1 of the welding file already quotes.

**ASTM E2016-22, Standard Specification for Industrial Woven Wire Cloth.** 29 pages, E29.01;
inch-pound units are standard; "the only Standard that covers wire cloth as specified and
manufactured according to mesh count"; tolerances for wire, mesh count (double-crimp square mesh)
and width of opening (space cloth); excludes dutch weave, hardware cloth, insect screen, spiral
weave, test sieve cloth, welded cloth [R32]. References ASTM A510/A510M (carbon steel rod and
coarse round wire) and A555/A555M (stainless wire), E11, E1638 (terminology) and E2814 (filter
cloth) [R33][S]. A search summary says E2016 warns that "Bolting Grade" designations should not be
specified without a wire diameter [R34][S, unverified].

**ISO 4783-1, -2, -3** (choice of aperture and wire combinations; -2:1989 for woven cloth 16 mm to
0.02 mm, designated "a) width of aperture, b) diameter of wire, c) material of wire, d) type of
weave"; -3:1981 for pre-crimped or pressure-welded screens 125 to 1 mm, designated aperture, wire,
material, type; confirmed 2023) [R35][R36]. ISO 14315 refers to "ISO 4783-3:1981, table 1" for the
**type of screen** (the way the wires are pre-crimped or joined) and a **type conversion factor f**
used in its mass formula rho_A = d^2 rho f/(618.1 (w + d)) [R9]. The letters in that table were
not seen.

**ISO 4782:1987, Metal wire for industrial wire screens and woven wire cloth.** Edition 2; round
wire 25 mm to 0.02 mm; diameters, requirements, tolerances and testing; confirmed 2022 per ISO,
"Current, Under Review" per BSI; adopted as DIN ISO 4782 [R37][S]. ISO 14315 says wire diameter
tolerance before weaving is ISO 4782's, and after weaving "the diameter of the wire is
untoleranced" [R9].

**DIN 4189** (the old German woven-cloth dimensions standard) is withdrawn and replaced by DIN ISO
4783-2:1995-03 [R38][S]. Its form letters survive in European trade literature: Form A plain
weave (A1 plain both ways, A2 with pre-crimped weft), A3 or B double crimp, C intermediate crimp,
D lock crimp, E flat top, F spot welded [R39][S][R40][S]. Treat these letters as trade usage,
not as a current standard, unless ISO 4783-3 Table 1 confirms them.

### 2.2 Mesh, opening and wire

- **Opening** w: clear distance between parallel wires. **Mesh count** M: openings per linear
  inch, counted from the center of a wire. **Space cloth**: specified by clear opening rather than
  mesh. [R32][R41][S]
- Inch relations: w = 1/M − d; M = 1/(w + d); d = (1 − M w)/M [R41][S].
- Open area: 100 w^2/(w + d)^2 square; 100 w1 w2/((w1 + d1)(w2 + d2)) rectangular or slotted
  [R30][R42].
- Mass: ISO 9044 formula above; good enough to set a SOLIDWORKS mass override for a sheet that
  stands in for cloth (section 6.3).
- State wire as a decimal: wire gauge systems differ [R41][S].

### 2.3 Weave and crimp types

Composite from trade glossaries [R40][S][R41][S][R43][S][R44][S]; no standard text defining all of
these was seen beyond ISO 9044's "plain or twilled."

| Type | Construction | Typical use |
|---|---|---|
| Plain weave (plain crimp) | Each wire over one, under one; fine cloth woven straight on the loom | Fine openings; about 3 x 3 mesh and finer |
| Double crimp | Both wire sets pre-crimped, crimps only at the intersections | Medium to heavy wire relative to opening; rough surface helps stratify |
| Intermediate crimp (intercrimp) | Extra crimps between intersections, one or both directions | Light wire on large openings, where open area matters |
| Lock crimp (press-locked) | Straight wire between deep knuckles at each intersection | Light to medium wire relative to opening; stable openings |
| Flat top (smooth top) | All crimps formed downward; top surface in one plane | Better flow and wear; can carry material too fast on steep decks |
| Slotted, long slot (single, double, triple shoot) | Rectangular openings, wires closer one way | Wet or sticky feed; capacity; slot direction must be specified |
| Twilled | Over two, under two | Heavier wire for a given mesh in fine cloth |

### 2.4 Wire materials

| Trade name | Specification to name on a PO or drawing | Note |
|---|---|---|
| High-carbon (often "HC") | ASTM A510/A510M general requirements; grade and tensile per supplier | E2016 references A510 [R33] |
| Oil-tempered ("OT") | ASTM A229/A229M-24, quenched and tempered spring wire, two classes | [R45] |
| Hard-drawn spring | ASTM A227/A227M-24, cold-drawn spring wire, two classes | [R46] |
| Music wire | ASTM A228/A228M-18(2024)e1, music spring quality | [R47] |
| Stainless spring | ASTM A313/A313M-18(2025) | [R48] |
| Stainless general | ASTM A580/A580M-23 (304, 316 and others; not free-machining) | [R49] |
| International | ISO 4782:1987 diameters and tolerances | [R37] |

Brand or house names for abrasion-resistant screen wire are supplier designations, not
standards [R21][S]. **ASTM A1066 is not a wire standard**: it is high-strength low-alloy
structural plate made by thermo-mechanical controlled processing [R50].

---

## 3. Self-cleaning, piano-wire, harp and wedge wire screens

### 3.1 Self-cleaning (piano-wire, harp, polyurethane-strand) screens

**No ISO, ASTM, EN or DIN product standard was found.** These are trade products. One supplier
labels its types "TYPE Q / D / Z (DIN 4185/3)" [R51][S]; DIN 4185-3:2000-05 is a terms-and-symbols
standard for "cloth-like screens, wedge wire screens and gratings," 9 pages, current [R52][S].
Whether it defines these screen types was not checked.

Types in the trade, from several suppliers [R51][S][R53][S][R54][S][R55][S]:

| Type | Wires | Opening |
|---|---|---|
| Diamond (square-like) | Crimped wires, each crimped in the plane, nested | Diamond, near-square; best sizing accuracy of the family |
| Triangle (diamond with straight wire) | Crimped and straight wires alternating | Triangular; stiffer, for impact |
| Wave, zig-zag | Crimped wires, not touching | Large open area, low accuracy |
| Harp, piano wire, straight | Straight parallel wires | Rectangular slot between cross bands; largest open area, lowest accuracy |

How they are specified (trade practice, all [S]):

- **Opening**: one supplier defines the working size of a wavy-wire opening as "the diameter of
  the circle written into this opening" (inscribed circle) [R54]; another measures with a mesh
  gauge at "the first complete mesh hole next to the fixing bar" [R53].
- **Wire diameter** and **material** (spring steel, oil-tempered, stainless) [R54].
- **Cross bands or strips**: polyurethane, typically 80 Shore A, or wire; their spacing sets the
  free wire length and therefore the precision; they "should be positioned according to the
  screen machine's support beam locations"; a blind area is left for a center hold-down bar
  [R51][R53].
- **Measuring a panel or deck** for a replacement: outside of hook to outside of hook; hook
  length and type; outside of hook to panel centerline; centerline to the center of each strip,
  "to avoid compiling error"; for the box, inside side sheet to inside side sheet, rail length,
  and centerline to each support [R21].

For the drawing, the useful habit is the last one: dimension every cross band from the panel
centerline, not chained from a hook, so that it lands on the deck's support bars.

### 3.2 Wedge wire (profile wire) screens

**No product standard found**; DIN 4185-3 gives terms only [R52]. Trade practice [R56][S][R57][S]
[R58][S]:

- Four numbers define a screen: **slot**, **profile wire** (head width x height, sometimes face
  angle), **support rod** (shape, width x height, pitch), and panel or cylinder size.
- **Slot** is the clear gap at the face, its narrowest point; set by winding or welding pitch =
  wire width + slot.
- Open area = 100 S/(S + W), with W the head width; support rods reduce effective area further
  (one supplier says 3 to 8 percent).
- Slot tolerance quoted by suppliers: ±5 percent of nominal, checked with feeler gauges at several
  points; another quotes ±0.05 mm.
- For a sieve bend the cut size is smaller than the slot.
- State slot orientation relative to flow; panels cut across the profile wire need the rod
  direction shown.

---

## 4. Mounting and tensioning

### 4.1 What the standard covers

ISO 14315 (1997) section 4.6 [R9]:

- Rectangular screening surfaces may be cut with or without hook strips "for fixing in a screen
  frame with optimum tension."
- Dimensions are a (parallel to flow) and b (across flow).
- Without hooks: tolerances ±(1.5 + d) mm to 300 mm, ±(2 + d) to 1000, ±(3 + d) to 2000,
  ±(6 + d) to 4000 (d = wire diameter).
- With hooks: tensioned **across** the flow (side tensioning) or **parallel** to it (end
  tensioning). Designations: **b_ho**, side tensioning with upward-bent hook strips; **a_hi**, end
  tensioning with downward-bent hooks, or one down and one up; **a_hio**, end tensioning with a
  downward hook at one end and a flat tensioning bar at the other. The tolerance table for these
  is past the free preview.

No standard for hook profiles, angles or crown bars was found. VSMA, which published a screen
handbook, is reported disbanded (welding file, section 6.3).

### 4.2 Trade practice for hooks

All from suppliers' public ordering pages [S]:

| Hook | Where used | Source |
|---|---|---|
| Plain formed (bare) hook, edges annealed before forming | Heavy wire, about 5/16 in and larger | [R18][R20] |
| Plain bend at 45 degrees | Light perforated plate media | [R21] |
| Shroud-banded (sheet metal band, 16 to 20 ga) | Wire up to about 1/4 in; prevents flattening and pull-out | [R18][R20] |
| Double-folded shroud, or band with canvas or rubber insert | Fine wire (about 0.063 in, 1 mm and under) | [R18][R19][R21] |
| Steel angle welded inside the hook | Heavy wire, about 3/8 in and up | [R20][R21] |
| Angle or bar welded on the edge | Thick plate media, some machines | [R20][R21] |
| U hook (180 degree) | End-tension machines | [R20][R21] |
| Flat tension profile | End tension with a tension bar | [R22] |

Angles and sizes quoted: "45 degree, 180 degree (U type hook), 30 degree, 60 degree are the most
popular options" [R20]; side-tension hooks open at 45 degrees, end-tension hooks with the legs
parallel [R19]; one supplier's standard hook is 3/4 in high, 1 in long, at 45 to 65 degrees, and
asks for "vertical height of hook (H) and angle of formed edge (A)" [R18]. Another separates type A
(formed U channel over the mesh, spot welded, for wire over 1 mm, bottom edge slightly shorter)
from type C (double folded, for wire under 1 mm) [R19].

### 4.3 How a section is specified (the customer's dimension sheet)

Consistent across the ordering guides [R18][R21][R59][S]:

1. Machine make, model, size and deck; deck position.
2. Opening or mesh, wire diameter (decimal), material.
3. Finished width: **side tension measured outside to outside of the hooks (OD or "OCW")**;
   end tension inside to inside (ID or "ICW") [R22][R59]. One guide derives OCW as the clear
   width between the side plates "minus 1 to 1-1/2 inches"; another asks for 1/2 to 1 in
   clearance each side [R59][R21].
4. Length along the flow; if two sections make the length, the lap and which end laps.
5. Hook type, hook material and gauge, hook height or length, and angle.
6. Hook orientation: both down (normal side tension), or one up one down.
7. Slot direction relative to the hooks: "with the flow" (parallel to hooks) or "against the
   flow" (right angle); end tension reverses the terminology [R59].
8. Crown, center hold-down holes (size and location), rubber or urethane strips on the bearing
   bars.

For perforated plate sections the IPA crown defaults and +0 / −1/4 in width and length tolerances
apply (section 1.5).

---

## 5. Test sieves and how screen opening relates to product size

Test sieves verify product; they are not production media (welding file, 6.1). Editions
confirmed here:

| Standard | Edition, status | Scope | Source |
|---|---|---|---|
| ASTM E11 | E11-24 | Woven wire test sieve cloth and test sieves; average, maximum and standard-deviation tolerances; compliance, inspection and calibration grades | [R60] |
| ASTM E323 | E323-11 (reapproved 2021) | Perforated-plate sieves for testing | [R61][S] |
| ASTM C136/C136M | C136/C136M-25, active (2019 edition historical) | Sieve analysis of fine and coarse aggregates; finer than No. 200 needs C117 washing (stated in earlier editions) | [R62][S][R63] |
| ISO 3310-1 | 2016, confirmed 2022 | Wire cloth test sieves, 125 mm to 20 micrometers, sizes per ISO 565 | [R64][S] |
| ISO 3310-2 | 2013, fifth edition, confirmed 2024 | Perforated plate test sieves, round 125 to 1 mm, square 125 to 4 mm | [R65][S] |
| ISO 2591-1 | 1988, confirmed 2023 | Test sieving methods with wire cloth or perforated plate sieves | [R66][S] |
| ISO 565 | 1990 | Nominal sizes of openings for test sieves | named in ISO 3310-1 [R64] |

Relating opening to product:

- **Slope shrinks the opening the particle sees.** Effective aperture = aperture x cos(slope)
  [R67][R68][S]. For screens vibrated steeply, "The width of screen openings has to be increased to
  correct for the slope, by dividing the desired cutpoint by the cosine of the angle" [R68][S].
- **Openings are chosen larger than the product size.** One textbook-style summary quotes a
  manufacturer's figures for an inclined deck: wire mesh, product size plus 5 to 10 percent;
  polyurethane panels plus 15 to 20 percent; rubber plus 25 to 30 percent [R69][S]. A university
  course gives the capacity correction factors used in screen sizing, including open area,
  aperture shape (round apertures about 0.8, long slots 1.1 to 1.6) and slope [R67].
- The cutpoint is defined against the laboratory sieve: the percent of feed that passes the same
  opening on a test sieve is the reference for efficiency [R68][S]. A screen opening and an ASTM
  E11 sieve of the same nominal size do not make the same cut.

---

## 6. CAD practice for these products

### 6.1 SOLIDWORKS: holes that are real

**Fill Pattern, Perforation layout** [R23][R24]:

- Boundary: a face, co-planar faces or a sketch on them.
- Perforation layout: instance spacing (center to center), stagger angle (60 degrees for the
  standard pattern), margins (zero allowed), pattern direction (defaults to the longest linear
  edge), and a seed vertex to start the pattern from a corner rather than the face center.
- Predefined cut shapes: circle, square, diamond, polygon; or pattern an existing feature (for
  example a Hole Wizard hole).
- **Instance count** "is a driven dimension that you cannot edit. You can use the instance count
  in annotations, custom properties, and equations." **Validate Count** excludes instances that
  fall off the part.

**Rebuild speed.** In a reseller's test of a 29 x 29 (841) hole plate, feature or face patterns
took 25.34 s, a sketch-driven pattern 23.79 s, the same pattern with **Geometry pattern** on
1.34 s, and a cosmetic pattern 0.00 s [R25][S]. Geometry pattern copies the seed's geometry
instead of re-solving its end condition; use it on flat plate with constant thickness, not where
the end condition must adapt to an uneven face [R27][S]. Users report patterns of patterns
(a 10 x 10 block, patterned along a row, then down) handling 10 000 holes [R28][S].

### 6.2 SOLIDWORKS: holes that only look real

- **Cosmetic hole pattern**: from the Appearances tab, Miscellaneous, RealView Only Appearances,
  "cosmetic hole pattern"; same Perforation, square and other layouts [R26]. It is an appearance:
  "no actual model geometry is produced" [R25][S]; it applies to planar, parallel faces and can be
  shown in drawing detail views [R29][S]. It changes neither mass nor the flat-pattern DXF. The
  2014 help page was read; the 2026 help site refused automated reads, so the current menu path is
  **not confirmed**.
- **Decals** are images on a face, rendering only [R70][S].
- **Drawing practice used by others**: show the pattern in one corner, hatch or outline the
  perforated area, and add a note that the pattern fills it; override mass properties with the
  weight of the full pattern [R28][S].

### 6.3 A workable arrangement for a plasma shop

Inference from the above, to trial:

- **One part, two configurations.** `PERF` carries the real Fill Pattern with Geometry pattern on
  and is the one exported to the flat-pattern DXF for ProNest. `DISPLAY` suppresses the pattern
  and shows a cosmetic pattern or plain face; assemblies and general-arrangement drawings use it.
- Put the instance count and the computed open area into custom properties for the title block
  and the ERP; drive the perforation note from them.
- **Woven and self-cleaning cloth**: do not model wires. Model a thin body of the cloth's
  envelope (thickness about 2 d for double crimp), give it an appearance, and override its mass
  with ISO 9044's rho_A times area (with the ISO 14315 type factor f for pre-crimped screens).
  Model hooks, bands, angles and urethane strips as real sheet-metal or solid bodies, since they
  are what is fabricated and what the tension rail meets.

### 6.4 ProNest

- Holes reach ProNest as interior profiles in the DXF. Hypertherm's coursework lists six routes for
  geometry: CAD files, ERP work orders, Variable Shape Parts, the pipe library, the part library,
  and 3D CAD interfaces [R71]. VSP parts take a "cut-out" only where the shape has no interior
  profile yet [R72][S]. **No ProNest function that adds a perforation array to a part was found**;
  so the holes should come from SOLIDWORKS.
- True Hole is applied automatically: on import "the software automatically recognizes the
  presence of holes" and sets gas, pierce, lead-in and speeds [R14].
- **Collision avoidance, Holes tab**: small-hole size, medium-hole size and proximity settings
  sequence small holes before nearby larger interiors to avoid tip-ups (ProNest 2019 manual,
  third-party copy) [R72][S]. With thousands of holes this setting and the heat-dissipation
  sequence in `pronest.md` decide both distortion and crash risk.
- Hole cutting on plasma: lead in from the center, overburn, 60 percent feed on holes under 1 in,
  height control locked (section 1.4).

### 6.5 Drawing callouts that avoid drawing every hole

- Perforated plate: an outline of the perforated area with its margins dimensioned; one detail of
  the seed pattern with hole size, both centers and the stagger angle; the flow arrow; a note in
  IPA or ISO 7806 form (section 1.6); hole count from the instance count, as reference; open area
  as reference; torch or punch side; tolerance standard named.
- Woven or self-cleaning section: an outline with the hook profile in a section view; OD or ID
  over hooks named as such; hook type, height and angle; hook orientation; crown; strip
  positions from the centerline; a note `w x d, material, weave` (ISO 4783 order) or mesh,
  wire, alloy, crimp (US order); slot direction relative to flow.

---

## What a shop like this should adopt

1. **Name a tolerance standard on every perforated-plate drawing.** For punched or bought plate,
   "IPA commercial" (inch) or "ISO 7805-1 / 7805-2" (metric); they differ by about half at
   1/2 in. For plasma-cut plate, a house standard: hole size and pitch tolerances measured on the
   bottom (narrow) side, minimum hole equal to thickness, bar not less than thickness, and
   ISO 9013 or the drawing default for the cut edge.
2. **Use the ISO 7806 code for metric customers and the IPA wording for US customers**, and keep
   both in a note block library. Default orientation: straight rows (pitch p) parallel to the
   long edge and to the flow, which is IPA's default and ISO 7806 Orientation 1.
3. **Keep a spreadsheet of the formulas**: ISO 7805 tolerance formulas, open area for each
   pattern, ISO 9044 Y and X, the ISO 9044 / 14315 mass formula, and w = 1/M − d. It replaces
   look-ups and drives SOLIDWORKS custom properties.
4. **Set a hole-to-thickness floor for plasma**: 1:1 for all grades; 2:1 and up where True
   Hole processes exist for the grade and thickness; nothing under 1:1 without a trial.
5. **Decide and document the installed side of plasma-cut screen plate** after a trial (section
   1.5), and put the torch side on the drawing.
6. **Standardize hook types with numbered drawings**, each giving profile, angle, height, band
   gauge and material, and the wire-diameter range it is used for; measure side-tension
   sections OD over hooks and end-tension ID, and print which on every drawing.
7. **Dimension cross bands, bearing strips and hold-down holes from the panel centerline.**
8. **Model perforations as a Fill Pattern with Geometry pattern on, in a configuration that the
   DXF export uses**; never model woven wires; override cloth mass from the ISO formula.
9. **Buy wire to a named ASTM specification** (A229 for oil-tempered, A227, A228, A313 or A580)
   rather than a trade name, and name the same on the drawing.
10. **Do not quote test-sieve standards for production screens.** Quote ASTM E11 or ISO 3310
    only for a sieve or a lab check.

---

## Questions this raises for the owner

1. Which tolerance standard does each product line promise today: IPA, ISO 7805, or a house
   rule? Find it in past quotes, order acknowledgments and the drawing template's notes.
2. What is the smallest hole-to-thickness ratio production actually cuts in AR400, AR450 and
   AR500, and with which plasma process? Ask the plasma operators and check the ProNest
   process-parameter and Cutting Techniques spreadsheets.
3. Do the plasma systems on both tables have True Hole (or equivalent) processes, and do they
   list any AR grades? The machine setup's process-parameter spreadsheets and the dealer will say.
4. Which way up are plasma-cut screen plates installed, and do customers complain of pegging?
   Ask sales and field service; check warranty or return records.
5. Is there a numbered list of hook types and edge preparations, with drawings? Look in the
   drawing folders and in sales' order forms or price lists.
6. Do customer order forms ask for OD or ID over hooks, and do they say so for end-tension
   sections? Check the current order forms and a sample of recent purchase orders.
7. Which ASTM specifications do wire purchase orders name? Check purchasing's Epicor part and
   supplier records and mill certificates.
8. Do metric customers send ISO 7806 codes, DIN 24041 references or form letters (A to F)? Check
   recent customer drawings in the incoming-file folders.
9. Should the IPA handbook (and its bulletin 512 on screen plates) be bought or requested from the
   IPA so the full flatness and screen-plate pages can be checked? The IPA's website lists contacts.
10. Should ISO 10630 and ISO 9044 be bought in full, for their flatness, overall-size and
    blemish clauses? The ANSI or ISO web stores sell them.

---

## Not found or unverified

- **ISO 7805-3**: does not exist in ISO's catalog.
- **ISO 10630** clauses beyond scope and definitions (flatness, size, squareness): paywalled, not
  read.
- **ISO 4783-3 Table 1** (types of pre-crimped screen and the factor f): not seen; whether the
  European "Form A to F" letters come from it is unverified.
- **ASTM E2016** body text (weave definitions, tolerance tables): paywalled; scope only. The
  "Bolting Grade" note is from a search summary.
- **No public standard** for self-cleaning or harp screens, polyurethane strips, wedge wire
  products, hook profiles, hook angles or crown bars. DIN 4185-3 content was not read.
- **IPA heat-treated plate flatness**: the extracted table's width bands are ambiguous; read the
  PDF pages 69 to 70.
- **IPA 45 degree and slot formulas**: variable definitions come from figures not in the text
  extraction; the readings above are geometric.
- **Laser minimum hole sizes** come from job shops, not a standard or a machine maker.
- **Plasma hole taper direction** is from a trade article and Hypertherm's bevel explanation, and
  the installation advice derived from it is an inference to trial.
- **True Hole on AR grades**: not stated by Hypertherm; "mild steel" only.
- **SOLIDWORKS 2026 help** for Fill Pattern and cosmetic patterns: the help site refused automated
  reads; the 2014, 2015 and 2017 pages were read. Behavior is assumed unchanged.
- **ProNest** perforation or array tools: none found; the ProNest 2019 manual was read from a
  third-party copy.
- **Opening oversizing percentages** (5 to 30 percent) are one manufacturer's figures via a
  secondary source; one web page attributes figures to a "VSMA screening handbook, 2024," which is
  doubtful since VSMA is reported disbanded, and was not used.
- **ASTM A1066** is plate, not wire; no ASTM standard specific to screen wire was found.

---

## Sources

All read 2026-12-04. `[S]` = secondary or commercial.

- [R1] ISO 7805-1:1984 free preview (French text, iTeh):
  https://cdn.standards.iteh.ai/samples/14701/5f382135e14a49fe88e8eefca60816ac/ISO-7805-1-1984.pdf
- [R2] ISO 7805-2:1987 free preview (iTeh):
  https://cdn.standards.iteh.ai/samples/14702/e341f3dae06f45d6bde6a69f7b9cd566/ISO-7805-2-1987.pdf
- [R3] ISO 10630:1994 catalog page: https://www.iso.org/standard/18723.html
- [R4] ISO 7805-1:1984 catalog page: https://www.iso.org/standard/14701.html ; ISO 7805-2:
  https://www.iso.org/standard/14702.html
- [R5] Search of ISO catalog for ISO 7805-3, and IS 2405 (Part 3) listing [S]:
  https://services.bis.gov.in/tmp/CED22120142_21072023_1.pdf
- [R6] Industrial Perforators Association, Designers, Specifiers and Buyers Handbook for
  Perforated Metals (PDF, (c) 1993): https://www.iperf.org/IPRF_DES.pdf
- [R7] ISO 10630:1994 preview (ANSI webstore):
  https://webstore.ansi.org/preview-pages/ISO/preview_ISO+10630-1994.pdf
- [R8] ISO 7806:1983 free preview (iTeh), and catalog https://www.iso.org/standard/14703.html :
  https://cdn.standards.iteh.ai/samples/14703/2044930c3e79496cb2b7eb8d1612071d/ISO-7806-1983.pdf
- [R9] ISO 14315:1997 free preview (SIST):
  https://preview.sist.si/sist-preview/23703/421f832ec3c44b4480426fab01b57fda/ISO-14315-1997.pdf
- [R10] see [R30] and [R56]
- [R11] Hypertherm FAQ, How can I cut better holes?:
  https://hypertherm.com/resources/faqs/how-can-i-cut-better-holes
- [R12] Hypertherm, Troubleshooting cut quality: hole quality:
  https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/hole-quality/
- [R13] Hypertherm, True Hole technology:
  https://www.hypertherm.com/products/surecut-technology/plasma/true-hole/
- [R14] Hypertherm, True Hole technology FAQ: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP107193
- [R15] [S] Fiber laser job shop design guide:
  https://www.andoverlaser.co.uk/guides/designing-for-laser-cutting/
- [R16] [S] Laser job shop minimum hole table:
  https://portal.dumaco.com/knowledgebase/en/operations/lasercutting/guidelines/
- [R17] [S] J. Colt, Troubleshooting CNC plasma cutting: Part I, The Fabricator, 2015:
  https://www.thefabricator.com/thewelder/article/cuttingweldprep/troubleshooting-cnc-plasma-cutting-part-i
- [R18a] Hypertherm, Troubleshooting cut quality: cut angularity:
  https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/cut-angularity/
- [R18] [S] Screen supplier technical page, tension hook strips and edge styles:
  https://www.wovenwire.com/reference/woven-wire-vibrating-screen-hooks.htm
- [R19] [S] Screen supplier article, screen section hook strips (2024):
  https://blog-oh.haverboecker.com/woven-wire/screen-section-hook-strips
- [R20] [S] Screen supplier page, hooks and edge preparation:
  https://www.vibratormeshscreen.com/wiremesh/hooks_edge_preparation.html
- [R21] [S] Screen distributor catalogs with hook types and ordering steps:
  https://thewesterngroup.com/wp-content/uploads/2020/07/TWG_SizingUpSolutions_lores.pdf and
  https://midwesternind.com/wp-content/uploads/2025/09/Wire-Cloth-Book-2025.pdf
- [R22] [S] Screen supplier page, screen sections, outside and inside hook dimensions:
  https://www.haverboecker.com/en/products/wire-mesh-products/industrial-wire-screens/screen-sections/
- [R23] SOLIDWORKS 2015 help, Fill Pattern PropertyManager:
  https://help.solidworks.com/2015/ENGLISH/SolidWorks/sldworks/HIDD_DVE_AREA_FILL_PATTERN.htm
- [R24] SOLIDWORKS 2017 help, Fill Patterns:
  https://help.solidworks.com/2017/english/solidworks/sldworks/c_fill_patterns_overview.htm
- [R25] [S] GoEngineer, SOLIDWORKS design for performance with patterns (2020):
  https://www.goengineer.com/blog/solidworks-design-for-performance-with-patterns
- [R26] SOLIDWORKS 2014 help, Cosmetic Pattern PropertyManager:
  https://help.solidworks.com/2014/English/SolidWorks/sldworks/HIDD_DVE_COSMETIC_PATTERN.htm
- [R27] [S] Geometry pattern option, when to use it (2026):
  https://mohitkamat.com/solidworks-poor-ui-is-keeping-this-useful-checkbox-from-you/ and
  https://solidworksclub.com/learn/advanced/linear-pattern/
- [R28] [S] User forum thread "1000 holes" (2025): https://forum.cadmunity.com/t/1000-holes/5894
- [R29] [S] Reseller tip, cosmetic hole pattern (2024):
  https://centralinnovation.com/resources/how-to-create-perforated-holes-using-cosmetic-hole-pattern
- [R30] ISO 9044:2016 free preview (iTeh):
  https://cdn.standards.iteh.ai/samples/62411/f98fdc8c3647468eb347f95596fe7223/ISO-9044-2016.pdf
- [R31] ISO 9044:2016 catalog page: https://www.iso.org/standard/62411.html
- [R32] ASTM E2016-22 store page: https://store.astm.org/e2016-22.html
- [R33] [S] ASTM E2016-22 catalog summary and references (iTeh):
  https://standards.iteh.ai/catalog/standards/astm/9f46d50a-b8ec-4da2-afc9-eca5c2516d00/astm-e2016-22
- [R34] [S] Search summary of ASTM E2016 store pages: https://store.astm.org/e2016-20.html
- [R35] ISO 4783-2:1989 catalog page: https://www.iso.org/standard/10763.html
- [R36] ISO 4783-3:1981 catalog page: https://www.iso.org/standard/10764.html
- [R37] ISO 4782:1987 catalog page https://committee.iso.org/standard/10759.html ; [S] BSI listing
  https://knowledge.bsigroup.com/products/specification-for-metal-wire-for-industrial-wire-screens-and-woven-wire-cloth
- [R38] [S] DIN 4189-1 listing (withdrawn, replaced by DIN ISO 4783-2:1995-03):
  https://www.dinmedia.de/en/standard/din-4189-1/1864827
- [R39] [S] Screen maker brochure (German), technical list:
  https://www.haverboecker.com/fileadmin/HaverBoecker/DieDrahtweber/03_documents/01_pdf/Metallgewebe/Broschuere-Technische-Liste_de.pdf
- [R40] [S] Screen maker article, square mesh weaves (2024):
  https://blog-oh.haverboecker.com/woven-wire/square-mesh-industrial-wire-screen-sections
- [R41] [S] Wire cloth technical reference and formulas: https://cpiwirecloth.com/products/mesh/reference/
  ; glossary https://www.darbywiremesh.com/wire-mesh-glossary/
- [R42] see [R67]
- [R43] [S] Pre-crimped weave styles: https://www.wovenwire.com/reference/pre-crimped-weave-styles.htm
- [R44] [S] Crimps and weaves:
  https://www.brown-campbell.com/products/wire-cloth/wire-cloth-woven-wire/crimps-and-weaves/
- [R45] ASTM A229/A229M-24 store page: https://store.astm.org/a0229_a0229m-24.html
- [R46] [S] ASTM A227/A227M-24 listing: https://webstore.ansi.org/standards/astm/astma227a227m24
- [R47] [S] ASTM A228/A228M-18(2024)e1 listing:
  https://webstore.ansi.org/standards/astm/astma228a228m182024e1
- [R48] [S] ASTM A313/A313M-18(2025) listing: https://webstore.ansi.org/standards/astm/astma313a313m182025
- [R49] ASTM A580/A580M-23 store page: https://store.astm.org/a0580_a0580m-23.html
- [R50] ASTM A1066/A1066M-22 store page: https://store.astm.org/a1066_a1066m-22.html
- [R51] [S] Screen maker brochure, self-cleaning screens and cross bands:
  https://www.nubasm.com/wp-content/uploads/2023/05/5_Mallas-Anticolmatantes_ENG_mail.pdf ;
  types with DIN 4185/3 labels: https://www.geha-laverman.com/en/product-range/screen-systems/
- [R52] [S] DIN 4185-3:2000-05 listing: https://www.dinmedia.de/en/standard/din-4185-3/25210640
- [R53] [S] Screen maker catalog, self-cleaning screens:
  https://www.redstarscreens.com/catelog/redstar-self-cleaning-screens.pdf
- [R54] [S] Screen maker brochure, harp and piano screens (2022):
  https://progress-screens.com/wp-content/uploads/progress-harp-piano-screens-en-eco-sa-012022.pdf
- [R55] [S] Screen maker page, self-cleaning screen types: https://apscreens.com/self-cleaning-screens/
- [R56] [S] Wedge wire maker, profile wire selection (2026):
  https://www.simoscreens.com/engineering/profile-wire-selection/ and slot and open area
  https://www.simoscreens.com/engineering/slot-and-open-area/
- [R57] [S] Wedge wire maker, wire profile reference:
  https://adenwedgewire.com/documents/Wire_Profile_Reference.pdf
- [R58] [S] Wedge wire terminology: http://www.webwedgewire.com/news-wedge-wire-screen-terminologies-data.html
- [R59] [S] Wire cloth maker, guidelines for ordering wire cloth:
  https://www.compasswire.com/wp-content/uploads/2013/06/Guidelines-for-Ordering-Wire-Cloth.pdf
- [R60] ASTM E11-24 store page: https://store.astm.org/e0011-24.html
- [R61] [S] ASTM E323-11(2021) store page: https://store.astm.org/e0323-11r21.html
- [R62] [S] ASTM C136/C136M-25 listing: https://store.astm.org/c0136_c0136m-25.html
- [R63] ASTM C136/C136M-19 store page (historical): https://store.astm.org/c0136_c0136m-19.html
- [R64] [S] ISO 3310-1:2016 catalog page via search: https://www.iso.org/standard/62410.html
- [R65] [S] ISO 3310-2:2013 catalog page via search: https://www.iso.org/standard/63508.html
- [R66] [S] ISO 2591-1:1988 catalog page via search: https://www.iso.org/standard/7569.html
- [R67] University of Alaska Fairbanks, AMIT 145 Lesson 1, Industrial Screens:
  https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/
- [R68] [S] J. F. Sullivan, Screening Theory and Practice (2012):
  https://www.sssdynamics.com/wp-content/uploads/2018/01/screeningtheory.pdf
- [R69] [S] K. P. Shah, Construction, working and maintenance of vibrators and vibrating screens:
  https://practicalmaintenance.net/wp-content/uploads/Construction-Working-and-Maintenance-of-Vibrators-and-Vibrating-Screens.pdf
- [R70] [S] SOLIDWORKS general notes, decals: https://www.esierra.me/_SW_gen_notes.html
- [R71] Hypertherm, ProNest 2017 coursework: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP169701
- [R72] [S] ProNest 2019 manual (third-party copy): copy of the ProNest 2019 manual on a document-sharing site, read but not linked
