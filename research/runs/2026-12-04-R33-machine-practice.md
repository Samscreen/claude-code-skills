# Verification: R33 machine practice (2026-12-04)

Research for a small US fabricator's engineering team on plasma cutting, press brakes and plate rolls as design rules. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| The XPR460 pierces 2 in (air shield) or 2-1/2 in (argon-assist) and severs 4 in of mild steel, so no XPR cuts 5 in mild steel; on stainless its enhanced severance is 5 in | verified, with the stainless qualification | [Hypertherm XPR460](https://www.hypertherm.com/hypertherm/xpr/xpr460/), updated 2025-11-13 |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Plasma, press brake and plate roll practice: the shop-floor reference

Research for a small US fabricator that cuts A36 and AR plate from 3/16 in to 5 in on two
plasma tables, forms on many press brakes and two plate rolls, and cuts galvanized sheet. It is
the machine-side reference behind the design rules and the equipment register. It extends,
and does not repeat:

- `standards-welding-materials.md` §5 (ISO 9013 ranges, AWS C4.1 and C4.6M, Hypertherm's
  angularity claims);
- `standards-forming-welding.md` §2 (AR plate grades, mill bend radii and die widths, SSAB
  springback and tonnage formulas, heating limits, K-factor);
- `pronest.md` §§10–11, 18–23 and 30 (cut charts, cutting techniques, leads, sequence, common
  line, nesting, Production Manager).

Every source was read 2026-12-04. `[S]` marks a secondary source or vendor marketing. A number
marked **derived** is this document's own arithmetic from the cited inputs.

## One-page summary

1. **5 in plate is beyond every Hypertherm plasma's pierce rating.** The largest current system,
   the XPR460, pierces 2.5 in (64 mm) and severs 4 in (102 mm). The XPR300 pierces 2 in with argon
   assist, 1-3/4 in without, and severs 3-1/8 in. The MAXPRO200 pierces 1-1/4 in and severs 3 in
   at 5 ipm. The Powermax125 pierces 1 in in a machine torch. Anything over about 2 in needs an
   edge start, and anything over the severance figure needs oxyfuel or a saw [H1] [H2] [H3] [H5].
2. **HPR260XD and HPR130XD were last made in October 2019.** They are "legacy, limited support";
   Hypertherm still sells their consumables. HPR400XD and HPR800XD remain on full support [H4]
   [H6].
3. **True Hole needs five things at once:** an XPR or an HPRXD with an auto-gas console; a
   True Hole-enabled CNC (Hypertherm's own, or an OEM's under license; not Burny); a height
   control that can lock out arc voltage; True Hole-enabled nesting software such as ProNest; and
   a table with good motion. It covers mild steel only, at hole diameters from 2 to 1 times the
   thickness, up to 1 in (web page) or 1-1/2 in (XPR data sheet, February 2026), and not with the
   water at or above the plate [H7] [H8] [H9].
4. **Without True Hole, Hypertherm's own rule is a hole no smaller than the plate is thick,**
   cut at about 60 % of the straight-line speed if it is under 1 in diameter, with the height
   control locked and no lead-out. Hypertherm calls any hole under 1.5 times the thickness a
   "small hole". Conventional air plasma (Powermax) is ISO 9013 range 5 [H10] [H11] [H5].
5. **ISO 9013 tolerance class 2, the class plasma is usually held to, allows ±1.8 mm (±0.071 in)
   on a 35 mm to 125 mm (1.4 in to 4.9 in) feature in 10 mm to 50 mm plate; class 1 allows
   ±0.40 mm (±0.016 in) in 10 mm to 15 mm plate** [S]. A drawing that says ±0.030 in on 1/2 in
   plasma-cut plate asks for more than class 2, which a high-definition table in good condition
   can hold by Hypertherm's figures [M1] [H12].
6. **Plasma's good side is the right side of travel:** 1 to 3 degrees there, 3 to 8 degrees on
   the left with conventional torches. Common-line cutting therefore gives one of the two parts
   the bad side [H13].
7. **AR plate cut edges are re-hardened 1 mm to 2 mm deep (0.04 in to 0.08 in), with a tempered
   band behind it.** SSAB puts plasma's hardness-affected zone at 2 mm to 5 mm and says
   plasma needs no preheat for Hardox 400 or 450; oxyfuel does, from 45 mm (1.77 in) on Hardox 400
   and 40 mm (1.57 in) on Hardox 450. Small oxyfuel-cut parts from plate 30 mm and thicker can
   soften through when cuts are under 200 mm (7.9 in) apart [A1] [A2].
8. **Press brake tooling style is read from the punch tang:** American 0.500 in (12.7 mm),
   European/Promecam 13 mm with a front groove, Wila/Trumpf New Standard 20 mm, and Amada's bevel
   tang [B1] [B2]. Tooling is not interchangeable without adapters, so the style belongs in the
   register of every brake.
9. **An air-bent inside radius is about 16 % of the V opening in 60 ksi steel and scales with
   tensile strength;** 304 stainless runs 20 % to 22 %. Minimum flange is a little over half the
   V opening (Wila), with 0.67 times V a common chart value [B3] [B4] [B5].
10. **Tonnage:** 575 × t² ÷ V tons per foot (inches, 60 ksi steel), times tensile ÷ 60 ksi, times
    5 for bottoming and 10 for coining. In metric that is about 67 × t² ÷ V metric tons per meter
    (mm), **derived**, and it matches Wila's chart. Never load a brake above its centerline load
    limit: rated tons ÷ (0.6 × distance between housings) [B6] [B7].
11. **The press brake safety standard is ANSI B11.3-2022** (the 2012 edition, reaffirmed 2020,
    is superseded), used with B11.0 and B11.19 [B8] [B9].
12. **Plate rolls are rated for about 36 ksi (235–250 MPa) steel at a stated width and minimum
    diameter, and there is no standard for the rating** [R1] [R2] [S]. Capacity in a stronger
    plate scales with the square root of the yield ratio: a roll rated 1 in A36 takes roughly
    1/2 in AR400F at the same width, before allowing for springback (**derived**).
13. **AR plate springs back far more in a roll.** For a 48 in diameter shell in 1/2 in plate, the
    loaded radius has to be about 20 in for A36 but about 14 in for AR400F (150 ksi yield), and
    1/2 in AR400F takes no permanent set at all above roughly 97 in diameter (**derived** from the
    textbook springback relation [R5]).

## 1. Plasma cutting

### 1.1 Current Hypertherm systems and their capacities on mild steel

| System | Status | Max current | Production pierce | Severance (edge start, slow) | ISO 9013 range claimed | Source |
|---|---|---|---|---|---|---|
| XPR460 | current | 460 A | 64 mm (2.5 in) | 102 mm (4 in) | range 2 under 10 mm, 3 above (all XPR) | [H1] [H12] |
| XPR300 | current | 300 A | 45 mm (1-3/4 in) air shield; 50 mm (2 in) with argon assist | 80 mm (3-1/8 in) | as above | [H2] |
| XPR170 | current | 170 A | 40 mm (1-9/16 in) | 60 mm (2-3/8 in) | as above | [H1] |
| HPR400XD | current, full support | 400 A | 50 mm (2 in) | 80 mm (3.2 in) "maximum cutting capacity" | 2–4 | [H6] |
| HPR260XD | last made Oct 2019 | 260 A | 38 mm (1-1/2 in) | 64 mm (2-1/2 in) | 2–4 | [H4] |
| MAXPRO200 | current | 200 A | 32 mm (1-1/4 in) | 75 mm (3 in) at about 5 ipm | not stated | [H3] |
| Powermax125 | current | 125 A | 25 mm (1 in), machine torch | 57 mm (2-1/4 in) | 5 | [H5] |
| Powermax105 SYNC | current | 105 A | 22 mm (7/8 in) | 50 mm (2 in) | 5 | [H5] |
| Powermax85 SYNC | current | 85 A | 20 mm (3/4 in) | 38 mm (1-1/2 in) | 5 | [H5] |
| Powermax65 SYNC | current | 65 A | 16 mm (5/8 in) | 32 mm (1-1/4 in) | 5 | [H5] |

Notes on the table:

- **Pierce and severance are different claims.** Hypertherm defines MAXPRO200 severance as "the
  thickness that can be severed at approximately 125 mm/min (5 ipm) with reduced cut quality.
  Cutting at severance thickness should be infrequent." Its manual gives the same torch a
  "maximum production cutting capacity", the thickness it cuts at 100 % duty cycle, of 32 mm
  (1-1/4 in) on mild steel [H3] [H3a]. Plan production to the pierce figure.
- **XPR argon-assist pierce** needs the CorePlus, VWI or OptiMix gas console, not Core [H2] [H1].
- **HPR400XD "maximum pierce"** (the stainless row) needs an auto-gas console and a
  controlled-motion process [H6].
- **The MAXPRO200 bevel figure disagrees between Hypertherm's own pages:** 66.5° on the product
  page, 45° on the data sheet [H3]. Ask the dealer.
- **Hypertherm's support list (read 2026-12-04):** full support for HPR400XD, HPR800XD,
  MAXPRO200, XPR170/300/460 and current Powermax; limited support for HPR130, HPR130XD, HPR260,
  HPR260XD, HySpeed HSD130 and the ArcWriter marker [H4].

**What this means for 3/16 in to 5 in plate.** Up to 1-1/4 in, any of the mechanized systems
above pierces. From 1-1/4 in to 2 in only an HPR400XD or an XPR300/460 pierces. From 2 in to
2-1/2 in only the XPR460 pierces. Above that, plasma can only edge-start, and above 3 in to 4 in
it cannot cut at all. A shop with 3 in to 5 in AR plate needs oxyfuel, a saw or a supplier for
it, and the AR preheat rules in §1.9 then apply.

### 1.2 True Hole and True Bevel: what each needs

**True Hole** [H7] [H8] [H9]:

| Needs | Detail |
|---|---|
| Plasma system | XPR (X-Definition), or HPRXD with an **auto-gas** console |
| Material and thickness | Mild steel only. "Up to 25 mm (1")" on the current web page; "up to 38mm (1-1/2")" on the XPR data sheet revision 6, February 2026. The XPR process chart runs 30 A at 3–5 mm up to 460 A at 20–38 mm |
| Hole size | Diameter-to-thickness 2:1 to 1:1; "may deliver 0.5:1 ratio depending on OEM machine design and components" |
| CNC | True Hole-enabled: Hypertherm's EDGE Pro, MicroEDGE, Voyager, Mariner and EDGE Connect, or an OEM CNC licensed for it. "We have not licensed True Hole for use with Burny" |
| Height control | One that can lock out arc voltage and hold pierce and cut heights |
| Nesting | True Hole-enabled: ProNest, or an OEM's licensed package |
| Table | Good motion control; Hypertherm sells a pen-trace test fixture to check it |
| Water | Not with the water at or above the plate. The XPR cut chart manual: the water must be at least 25 mm (1 in) below the plate's bottom surface |

How it works: the software and CNC switch the hole from O2/Air to O2/O2 and back, and set lead-in,
lead-out, speed by segment and arc-off timing for each amperage, thickness and hole size [H8]. The
result is "bolt-ready", not a perfect-looking hole: Hypertherm says to check it with a gauge pin
or bolt [H8]. ProNest's cut-sequence option "cut True Hole interiors first" is in `pronest.md`
§19.

**True Bevel** [H14] [H15] [H16]:

| Needs | Detail |
|---|---|
| Plasma system | XPR or HPRXD; mild steel only |
| Bevel head | AC type (tilt-rotate) or ABXYZ type (tilt-tilt with a virtual pivot), with validated transformation equations |
| CNC and software | For Hypertherm's SureCut route: EDGE Connect with Phoenix 10 or later and ProNest 2019 v13.04 or later (EDGE Pro with Phoenix 9.70 and ProNest 10.1 for HPRXD). Otherwise a CNC and CAM that read Hypertherm's bevel parameter tables |
| Cut charts | One of eight Excel bevel-compensation spreadsheets (ProNest or XPR-only; English or metric; ABXYZ or AC), plus a 32- or 64-bit DLL |
| ProNest | The optional **Bevel Machine Interface** module: A, V, X, Y-top, Y-bottom and K cuts, blind and gradual bevels |
| Coverage (XPR) | V, A and Y-top: 1/4 in to 2 in at 80 A to 460 A, angles 15° to 50°. X: 1/2 in to 1-1/2 in at 170 A and 300 A, to 45°. K: 5/8 in to 1-1/2 in at 170 A and 300 A, to 45° |
| Limits | Maximum recommended tilt 52.0° at 0.100 in (2.5 mm) clearance; clearance range 0.080 in to 0.160 in |

### 1.3 Hole diameter versus thickness, by process

| Process | Smallest good hole | Source |
|---|---|---|
| Any plasma, general rule | Hole diameter ≥ plate thickness ("one-to-one thickness-to-hole ratio") | [H10] |
| Hypertherm's "small hole" | Any hole under 1.5 × thickness needs special technique | [H11] |
| High-tolerance plasma (older article) | "can accurately cut holes as small as 4.76 mm (3/16")"; ±0.010 in and 0 to 3° bevel against ±0.030 in and 3 to 5° for conventional | [H11] |
| True Hole (XPR, HPRXD) | 1 × thickness, up to 1 in or 1-1/2 in plate; 0.5 × thickness on some OEM tables | [H7] [H9] |
| Laser (Hypertherm's comparison) | The better choice below a 1:1 hole-to-thickness ratio | `standards-welding-materials.md` §5 |
| Conventional/oxyfuel, shop guides | 1.5 to 2 × thickness | [S] [M5] |

Hypertherm's technique for holes without True Hole [H10] [H11] [H17]: use the lowest-amperage
consumables that cut the thickness, with amperage at 95 % to 100 % of the nozzle rating; start the
lead-in at the center of the hole; no lead-out, but an overburn of about 0.100 in past the
lead-in kerf or a negative cut-off time; under 1 in diameter, cut at about 60 % of the
straight-line feed rate; lock out arc-voltage height control after the pierce. Slow holes carry
easily removed low-speed dross. ProNest holds these settings in the Cutting Techniques
spreadsheets (`pronest.md` §11).

### 1.4 Cut quality, kerf and dross

**ISO 9013 dimensional tolerance classes.** `standards-welding-materials.md` §5 has the
perpendicularity and roughness ranges but not the dimensional classes. Two independent
secondary sources reproduce the same tables [M1] [M2] [S]. Selected values, in mm (inches):

| Plate thickness | Class 1, feature 35–125 mm | Class 1, 315–1000 mm | Class 2, 35–125 mm | Class 2, 315–1000 mm |
|---|---|---|---|---|
| over 3.15 to 6.3 mm (to 1/4 in) | ±0.25 (±0.010) | ±0.40 (±0.016) | ±0.9 (±0.035) | ±1.2 (±0.047) |
| over 6.3 to 10 mm (to 3/8 in) | ±0.30 (±0.012) | ±0.45 (±0.018) | ±1.3 (±0.051) | ±1.5 (±0.059) |
| over 10 to 50 mm (to 2 in) | ±0.40 to ±0.70 | ±0.55 to ±1.0 | ±1.8 (±0.071) | ±2.3 (±0.091) |
| over 50 to 100 mm (to 4 in) | ±1.3 (±0.051) | ±1.7 (±0.067) | ±2.5 (±0.098) | ±3.0 (±0.118) |

One of these sources says plasma typically achieves class 2 and laser class 1 [M1] [S]. Hypertherm
claims ±0.015 in to ±0.020 in for X-Definition on a good table (`standards-welding-materials.md`
§5), which is class 1 territory. The proposed house tolerance of ±0.030 in to 1/2 in
(`standards-drawing.md`) sits between the two classes.

**Perpendicularity in inches, worked from the range formulas** in `standards-welding-materials.md`
§5 (**derived**; u = perpendicularity tolerance, the width of the zone):

| Thickness | Range 2 | Range 3 | Range 4 | Range 5 |
|---|---|---|---|---|
| 1/4 in (6.35 mm) | 0.008 in | 0.018 in | 0.036 in | 0.056 in |
| 1/2 in (12.7 mm) | 0.009 in | 0.021 in | 0.041 in | 0.065 in |
| 1 in (25.4 mm) | 0.013 in | 0.026 in | 0.052 in | 0.082 in |
| 2 in (50.8 mm) | 0.020 in | 0.036 in | 0.072 in | 0.117 in |

**AWS C4.1** (1977, reaffirmed 2010) is a set of criteria and a plastic replica gauge for
**oxygen-cut** surfaces. It is not written for plasma; for plasma the US adoption of ISO 9013 is
AWS C4.6M (see `standards-welding-materials.md` §5).

**Bevel angle** [H13] [H18]:

- Hypertherm torches swirl clockwise, so the right side of the kerf, relative to travel, is
  squarer. "Typical bevel angles for conventional plasma torches range from 1-3 degrees on the
  'good' side of the cut and 3-8 degrees on the 'bad' side". Over 5° suggests a setup fault.
- The CNC therefore cuts outside profiles clockwise and holes counterclockwise, so the good side
  faces the part.
- Positive bevel (top narrower than bottom) comes from a worn nozzle, high standoff, low current
  or excess speed. Negative bevel comes from low standoff, high current or low speed.
- Positive and negative bevel on one part points to a failed nozzle, an out-of-square torch or
  misaligned consumables.

**Kerf and kerf compensation.** Hypertherm's cut charts give a kerf-compensation value per
process, "estimated with new consumables"; worn consumables need a larger value [H19].
Examples:

| Process | Thickness | Kerf or kerf compensation | Source |
|---|---|---|---|
| MAXPRO200 50 A O2/Air | 0.018 in to 0.135 in | about 0.053 in to 0.057 in | [H20] |
| MAXPRO200 130 A O2/Air | 0.135 in / 1/2 in / 1 in / 1-1/2 in | 0.092 / 0.105 / 0.151 / 0.170 in | [H20] |
| MAXPRO200 130 A Air/Air | 0.135 in / 1/2 in / 1 in | 0.085 / 0.098 / 0.137 in | [H20] |
| XPR 170 A EPA O2/Air | 3/8 in and 1/2 in | 0.150 in and 0.151 in | [H19] |

Kerf compensation is set at the machine or in ProNest (`pronest.md` §10); the only edits the
ProNest research allows are Feedrate % and kerf, recorded with a test cut.

**Dross** [H21] [H18]:

| Type | Looks like | Cause | Fix |
|---|---|---|---|
| Low-speed | Thick, bubbly, globular on the bottom edge; flakes off; vertical lag lines | Too slow, too low, too much current | Speed up in 5 ipm steps; raise 5 V or 1/16 in; drop 10 A |
| High-speed | Small hard bead or rollover on the bottom edge; S-shaped lag lines; needs grinding | Too fast, too high, too little current, worn nozzle | Check nozzle; slow 5 ipm; lower 5 V; more current (not above 95 % of nozzle rating) |
| Top spatter | Light spatter on top edge; most common with air plasma | Worn nozzle, too fast, too high | Check nozzle; slow down; lower |

O2 plasma has a wider dross-free window on carbon steel than air or nitrogen; pickled plate cuts
cleaner than unpickled, cold-rolled cleaner than hot-rolled; dross increases as the plate heats
during a nest [H21] [H18].

### 1.5 Marking

| Method | What it is | Text and limits | Source |
|---|---|---|---|
| Plasma marking (XPR) | Low-current argon or nitrogen arc through the cutting torch | Argon marks better than nitrogen. Argon marking needs the VWI or OptiMix console (2017 note) and, per the current product page, CorePlus; not Core. Default argon marking feed rate 100 ipm. Needs Phoenix 10.4+ and ProNest 2017 v12.1.1+ | [H22] [H1] |
| Phoenix text marker | The CNC strokes text in its own font | ASCII only, ALL CAPS, left-justified, no current override, no asynchronous stop | [H23] |
| ProNest scribe text, smoothed | Line-segment text smoothed into arcs (tolerance such as 0.01 in) | Any language the font supports; single-stroke fonts mark best. Smoothing applies to all imported geometry | [H23] |
| Powermax marking | Low-current marking on Powermax45 SYNC and later | Listed as an application; no text size found | [H5] |
| ArcWriter | Hypertherm's separate arc marker | Legacy, limited support | [H4] |
| Pneumatic scribe or pin stamp | Mechanical marker on a separate tool station | Depends on the OEM | [K1] [S] |
| Ink jet | 7-dot multi-jet head (Messer example) | Character heights 9, 12, 18, 24 or 27 mm (0.35 in to 1.06 in); 3 to 26 m/min; black MEK-based ink, dries in 3 to 5 s, no surface damage | [K2] |

**Minimum plasma-marked text height: not found** in any Hypertherm document. Set it by a test
plate per thickness. Plasma marking depth can be set so the mark survives or disappears under
paint [H24]. Marking text in ProNest is covered in `pronest.md` §§16 and 27.

### 1.6 Controllers, program formats and transfer

**Hypertherm.** EDGE Connect (smallest, for integration into the OEM's cabinet) and EDGE Connect
TC (with a 19.5 in touchscreen), both on Phoenix software on Windows 10 Enterprise, connected to
the plasma and drives by a single EtherCAT cable; Sensor THC is the optional height control and
also works with other CNCs [H25]. Older Hypertherm CNCs (EDGE Pro, MicroEDGE, Voyager, Mariner)
are named in the True Hole FAQ [H8].

**Other CNCs in US shops.** Burny (Phantom II, Phantom ST II, 10LCD Plus, on Burny 8 software)
belongs to Lincoln Electric, which bought Burny and Kaliburn from ITT in 2012; Burny offers its
own "UltraSharp" hole technology in place of True Hole [K3] [K4]. Table makers' own CNCs (Messer,
ESAB, Kinetic and others) were not researched here.

**Program formats** [H26] [H27]:

- **EIA RS-274D** (G-code dialect). Phoenix rejects unknown codes with a translator error, and
  ignores a listed set of unsupported ones. It does not accept `P` (program number), `D`
  (indexed kerf) or `V` (variable load).
- **ESSI, as ISO 6582.** Phoenix converts ESSI to EIA on load. The end-of-program code (0, 64, 63,
  99, `/` or `=`) must be set in `Phoenix.ini` to match the post.
- Both carry kerf compensation (EIA `G41`/`G42`/`G40`; ESSI 29, 30, 38) and units (ESSI 70 inch, 71
  mm).

**Transfer** [H28] [H29] [H30]:

- **Mapped network drive.** Map it in Windows and in Phoenix with a drive letter, not a UNC path;
  Phoenix reads only the root of the mapped folder, not subfolders; the file extension must be
  listed in Special Setups. Hypertherm cannot troubleshoot password-protected domains and
  recommends a trusted workgroup.
- **USB memory stick.**
- **ProNest Production Manager**, which points the EDGE Connect at the machine's NC folder on the
  share (ProNest Server 15.0.3+, Phoenix 10.21+; see `pronest.md` §30).
- **Remote Help** for Hypertherm support sessions and file transfer.
- Phoenix can save `Phoenix.ini`, `Phoenix.xml`, `Network.xml` and logs to USB without a password:
  the CNC's configuration backup.

### 1.7 Consumable life

- Hypertherm: "track the number of starts and arc-on time for each consumable change", comparing
  like jobs; it publishes a data-collection sheet for it [H31].
- XPR electrode replacement by pit depth: under 130 A at 1 mm (0.04 in); 130 A to under 220 A at
  1.25 mm (0.05 in); 220 A and over at 1.5 mm (0.06 in). Replace the nozzle with the electrode.
  Older systems: 1 mm copper, 2 mm silver [H32] [H31].
- A long-standing Hypertherm figure for air and oxygen plasma: 1 to 2 hours of arc-on time and
  several hundred pierces per set, some systems 1,000 starts or more [H33].
- Life is lost to arc starts and stops: XPR's manual recommends chain cutting to cut starts, and
  ramp-down error protection works only at cut speeds of 140 ipm (3,560 mm/min) or less [H34].
- Powermax SYNC cartridges carry RFID and record "trackable utilization data" [H35].

### 1.8 Table makers and what to record

Common US plasma table makers include Messer, ESAB, Koike Aronson, Kinetic, Hornet, MultiCam,
Lincoln Electric (Torchmate, PythonX) and Arclight (seen across the sources; not a complete
survey). Hypertherm makes plasma systems, CNCs, height controls and software, not tables.

The register entry per table (from what the sources above show each part depends on):

| Group | Record |
|---|---|
| Table | Maker, model, serial, year; cutting envelope X × Y; rail length; drive type; water or downdraft (zoned?); slat pitch |
| Plasma | Power supply model and serial; gas console (for XPR: Core, CorePlus, VWI or OptiMix; for HPR: manual or auto-gas); torch and lead length (arc voltage in cut charts assumes a lead length); firmware |
| CNC | Maker and model; software and version (Phoenix version gates True Hole, True Bevel, argon marking, Production Manager); True Hole license yes/no |
| Height control | Model; can it lock out arc voltage |
| Bevel | Head type (AC or ABXYZ), maximum tilt |
| Markers | Plasma marking gas; scribe, pin or ink jet, and its offset from the torch |
| Program | Format (EIA or ESSI), ESSI end code, file extension, NC folder, ProNest machine name and post version |
| Capability | Measured kerf by process; measured hole quality and part tolerance on test plates; ISO 9013 range achieved |
| Fume | Extraction type and airflow; last inspection |

### 1.9 Cutting AR plate

From SSAB, which publishes the only detailed mill guidance found [A1] [A2] [A3]:

- **Edge hardness.** The band about 1 mm to 2 mm (0.04 in to 0.08 in) from the cut edge exceeds
  900 °C and re-quenches: it is harder than the plate. Behind it, a tempered band is softer. SSAB
  gives plasma a kerf of 2 mm to 6.5 mm, a hardness-affected zone of 2 mm to 5 mm and ±1.0 mm
  tolerance on Hardox. Hypertherm says a "narrow heat-affected zone, typically less than 0.25 mm
  (0.010")" [H12]: the two figures measure different things and the mill's is the one to use for
  Q&T plate.
- **Preheat.** "No difference in plasma cutting Hardox and Strenx compared to ordinary mild
  steel"; preheat or postheat is not required for plasma on most grades, except Hardox 600 and
  Extreme. Preheat helps oxyfuel and oxygen-plasma cutting and hurts nitrogen plasma and laser. For
  **oxyfuel**: Hardox 400 none under 45 mm, 100 °C (212 °F) at 45 mm to 59.9 mm, 150 °C (302 °F) at
  60 mm to 80 mm, 175 °C (347 °F) above 80 mm, maximum 225 °C (437 °F); Hardox 450 none under 40 mm,
  then 100/150/175 °C at 40, 50 and 70 mm. The 2023 Japanese edition adds that oxygen-plasma
  cutting of thick plate may need the oxyfuel preheat.
- **Delayed cracking.** Cut-edge cracks appear 48 hours to several weeks after cutting; risk rises
  with hardness and thickness. Remedies: preheat, postheat started within 30 minutes (at least
  5 minutes per mm of thickness in a furnace; edge under 700 °C with a torch), slower cutting,
  and slow cooling with warm parts stacked under an insulating blanket.
- **Geometry.** Avoid sharp inward corners, use smooth shapes, loop around outward corners, and
  finish with a clean cut before stopping overnight. Beveled edges crack more readily than square
  ones.
- **Softening of small parts.** For oxyfuel on 30 mm (1.18 in) and thicker plate, a part can
  lose hardness through if two cuts are under 200 mm (7.9 in) apart. Plasma and laser put in
  less heat than oxyfuel.
- **Minimum hole before cracking: not found.** No mill gives one. SSAB's stress-raiser advice and
  Hypertherm's 1:1 hole rule point to holes no smaller than the thickness, and drilled holes
  where a hole must be smaller, but that is inference.
- Grinding the re-hardened edge before bending or welding is covered in
  `standards-forming-welding.md` §2.2.

### 1.10 Cutting galvanized sheet

- Plasma cuts galvanized steel; Hypertherm's only condition is ventilation, and its safety manual
  lists zinc among metals that release toxic fumes and calls for local exhaust and, where
  needed, an air-supplied respirator [H12] [H36].
- OSHA's limit for zinc oxide fume is 5 mg/m³ as an 8-hour TWA (29 CFR 1910.1000 Table Z-1); NIOSH
  also recommends a 10 mg/m³ short-term limit [G1] [G2]. HSE notes cutting fume causes metal fume
  fever [G3].
- A Hypertherm applications engineer, on a user forum: HVAC duct shops have cut galvanized on
  plasma for decades with downdraft extraction that captures the fume; use extraction or a
  fresh-air respirator [G4] [S].
- Water or downdraft: water gives very good fume control and less warpage on thin parts but adds
  rust, dross where water splashes, slower speeds and freezing; downdraft gives better cut
  quality on steel. A 4 ft × 4 ft downdraft needs about 3,200 to 3,600 cfm for a 100 A or smaller
  system [G5].
- Dust collectors handling dry cutting dust may need explosion venting under NFPA 68 [H36].
- **Not found:** how far plasma burns the zinc back from the cut edge, and what that does to
  edge corrosion on each coating weight.

## 2. Press brakes

### 2.1 Tooling styles

| Style | Punch tang | Die | Notes | Source |
|---|---|---|---|---|
| American (planed or precision) | 0.500 in (12.7 mm); optional safety lip 0.626 in | 0.500 in tang, shoulder load | Planed tooling: ±0.002 in, 28–32 HRC through-hardened, bow and camber ±0.030 in per 6 ft; precision: ground, ±0.0004 in | [B1] [B10] [B11] |
| European / Promecam (Amada-Promecam) | 13 mm (some 14 mm) with a groove facing the operator | Die holder or 60 mm wide dies | Intermediates and clamps; more contact faces, so more tolerance build-up; not reversible | [B1] [B2] [B11] |
| Amada bevel tang | Angled tang for newer Amada clamps | Same as European | | [B1] |
| New Standard (Wila, Trumpf, LVD, Safan) | 20 mm (0.787 in) with front and back grooves; button under 12.5 kg (27.6 lb), pin above | 13 mm tang | Self-aligning; reversible; head load-bearing to 200 mm tall | [B1] [B2] |
| Bystronic | 20 mm | 13 mm | | [B11] |

Wila marks a maximum load in kN/m on each tool; a 100 mm segment rated 1,000 kN/m carries 100 kN
(about 10 metric tons), evenly spread [B12].

### 2.2 Air bending, bottoming and coining

- **Air bending:** the punch pushes the sheet into the V without bottoming; penetration sets the
  angle and the die opening sets the radius [B5].
- **Bottom bending:** forming "to a depth within 20 percent of the material thickness"; about 5
  times air-bend tonnage (3 to 5 times per Wila) [B6] [B7].
- **Coining:** forming at less than material thickness; 10 times or more [B6].
- Bottoming and coining stamp the punch radius; the 20 % rule (§2.3) applies only to air bending
  [B13].
- Peak force occurs at about 120° opening angle, so a 90° bend needs the same force as a 120°
  bend [B12]. SSAB uses the same assumption for Hardox (`standards-forming-welding.md` §2.3).

### 2.3 Inside radius in air bending

The Fabricator's "20 percent rule" (Benson) [B3] [B13] [S]:

| Material | Inside radius as % of V opening |
|---|---|
| 60 ksi cold-rolled steel (baseline) | 15–17 % (use 16 %) |
| Hot-rolled pickled and oiled | 14–16 % |
| 304 stainless | 20–22 % |
| Soft (H-series) aluminum | 13–15 % (5052-H32: 10–12 % in a 2023 column) |
| Any other material | 16 % × (tensile strength ÷ 60 ksi) |

Applying the scaling (**derived**, using tensile strengths from `standards-forming-welding.md` §2.1
and SSAB): A36 at 58–80 ksi gives about 15 % to 21 %; AR400F at about 180 ksi would give about
48 %. That last figure is far outside the rule's tested range. For AR plate, SSAB's minimum punch
radii and die widths (`standards-forming-welding.md` Table A) govern, and SSAB notes the part's
inside radius can end smaller than the punch radius. Wila: steel in V openings 6 to 8 times
thickness up to about 3 mm gives a natural inside radius close to the thickness [B4]. The
Cincinnati and Bystronic figures for plate are in `standards-forming-welding.md` §2.2.

### 2.4 Minimum flange

- Wila: "The leg length must be a bit more than half the V-opening so that the product does not
  slide into the V-opening" [B4].
- Common chart value for 90°: inside flange ≥ 0.67 × V, scaled by 1.6 at 30°, 1.1 at 60°, 0.9 at
  120° and 0.7 at 150° [B5] [S]. Wila's tonnage chart lists minimum outside flange B: 7 mm at
  V10, 14.4 mm at V20, 29 mm at V40, 71 mm at V100, 114 mm at V160, about 0.7 × V [B7].
- Worked for plate (**derived**): 1/2 in A36 in an 8t die (V = 4 in) needs about a 2.7 in flange;
  1/2 in AR400F in SSAB's 14t die (V = 7 in) needs about 4.7 in.

### 2.5 Tonnage

- **Inch formula** (Benson, The Fabricator) [B6] [S]: tons per foot = 575 × t² ÷ V (t and V in
  inches), for 60 ksi steel. Multiply by tensile ÷ 60 ksi, by 5+ for bottoming, 10+ for coining,
  and by 5 for offset or hat tools, 4 for hemming tools.
- **Metric** (**derived** from the above): metric tons per meter ≈ 67 × t² ÷ V (t and V in mm) for
  60 ksi (414 MPa) steel. Check: 2 mm in V12 gives 22 t/m, which is the figure in Wila's chart
  [B7].
- **Wila's chart** gives air-bend force for mild steel in t/m by thickness and V, with stainless at
  150 % and soft aluminum at 50 % [B7].
- **SSAB's formula for Hardox** is in `standards-forming-welding.md` §2.3.
- **Worked for plate** (**derived**, inch formula): 1/2 in A36 (tensile 70 ksi) in V = 4 in:
  575 × 0.25 ÷ 4 × 1.17 ≈ 42 tons per foot. 1/2 in AR400F (about 180 ksi) in V = 7 in:
  575 × 0.25 ÷ 7 × 3.0 ≈ 62 tons per foot. A 10 ft bend in the AR400F needs about 620 tons.
- **Centerline load limit** (Benson): most brakes are built to reach their design deflection with
  full tonnage spread over 60 % of the distance between housings. Limit = rated tons ÷ (0.6 ×
  distance between housings). A 100-ton brake with 10 ft between housings: 1.39 tons per inch,
  16.7 tons per foot. Exceeding it permanently sets the ram and bed ("ram upset"). Ask the maker for
  the actual figure [B6].

### 2.6 Bed deflection and crowning

- Typical design deflection limit is 0.0015 in per foot between housings: 0.015 in at center on
  a 10 ft brake [B6].
- Deflection opens the angle in the middle ("canoe" effect). Options: shimming (trial and error),
  pre-crowned bed (fixed curve, accurate for one load), hydraulic crowning (cylinders in the bed,
  built in, often not full length) and mechanical wedge crowning (full length, can be retrofitted
  in a tool holder) [B14] [B15].
- Crowning is generally used on brakes of 80 tons and 8 ft or more [B15].

### 2.7 Back gauges and CNC controls

- **Delem** (Netherlands): DA-50Touch (2D, for example DA-58T, offline Profile-T/58TL) and
  DA-60 series (DA-66T/66S 2D, DA-69T/69S 3D, offline Profile-S3D); crowning control, X1-X2 angle
  back-gauge programming, angle-sensor and thickness-measurement options, OPC UA interface on the
  DA-69S [B16].
- **Cybelec** (Switzerland): CybTouch 8/12/15 PS and VisiTouch, with PC1200, PC-ModEva or VisiTouch
  offline software [B17] [S].
- **ESA** (Italy): S630 to S660W; Windows-based; Modbus TCP option [B17] [S].
- Large makers (Amada, Trumpf, Bystronic, LVD and others) use their own controls; not researched
  here.
- Back-gauge axes (X, R, Z1, Z2, X1-X2) and crowning (CNC or manual) are what the register needs;
  they decide which parts a brake can bend without manual gauging.

### 2.8 Safety

- **ANSI B11.3-2022**, *Safety Requirements for Power Press Brakes*, is current (B11 Standards
  list). It is a Type-C standard used with ANSI B11.0 (2023) and B11.19, and excludes folding
  machines, hand and apron brakes, tangent benders and presses [B8] [B9].
- The 2012 edition's contents include a **press brake capacity data plate** clause (6.1.4), a
  stopping-performance monitor (6.1.8), presence-sensing devices (8.7.2) and, new in 2012,
  **close-proximity point-of-operation AOPD** (laser) devices (8.7.7) and **safe-speed**
  safeguarding (8.8) [B9a]. The 2022 text was not read.
- OSHA has no press-brake-specific rule; general machine guarding (29 CFR 1910.212) applies, and
  OSHA and state plans cite B11.3 as the recognized practice [B18].

### 2.9 What to record per brake and per tool

Per brake: maker, model, serial, year; rated tonnage; bed length and distance between housings;
**centerline load limit** (from the maker or the capacity data plate); stroke, open height
(daylight) and throat depth; tooling style (§2.1) and clamping (manual, hydraulic); crowning type;
CNC and software version; back-gauge axes and range; safeguarding (light curtain, laser AOPD,
two-hand, safe speed) and last stopping-time test.

Per tool: style and tang; punch tip radius and angle, height; die V opening, angle and shoulder
radius; **rated load (tons per foot or kN/m)**; segment lengths; hardness (planed 28–32 HRC,
precision tips 55–60 HRC, the comparison chart's die figures 68–70 HRC or 55–60) [B11]; which
brakes it fits; condition. For AR plate also record hardened die shoulders or rollers (SSAB:
edges at least as hard as the plate, edge radius ≥ t/2).

Per material and thickness (the bend table): die used, measured inside radius, measured bend
deduction or K-factor, springback, tonnage per foot. This is what `standards-forming-welding.md`
§2.5 asks the SOLIDWORKS bend table to be built from.

## 3. Plate rolls

### 3.1 Configurations

| Type | How it works | Prebends ends? | Source |
|---|---|---|---|
| 2-roll | Steel top roll pressed into a urethane-covered bottom roll | Not researched here; used for thin sheet | — |
| 3-roll symmetrical (pyramid) | Top roll moves down between two fixed bottom rolls | No; ends need a press brake | [R3] [S] |
| 3-roll initial pinch (asymmetric) | Top and one bottom roll pinch; the rear roll bends | Yes, one end at a time; the plate is turned to prebend the second end. Prebend capacity is usually about 3/4 of rolling capacity | [R3] [R4] [S] |
| 3-roll double pinch | Either bottom roll can pinch | Both ends in one insertion, but passing control between rolls is awkward | [R4] [S] |
| 3-roll variable geometry (variable axis) | Top roll moves vertically; bottom rolls move horizontally | Yes; widening the bottom rolls gives leverage for thick plate. One maker says prebend capacity can be as low as 50 % of rolling capacity and full capacity leaves 7 in to 10 in flats | [R1] [R6] [S] |
| 4-roll | Top and bottom rolls pinch; two side rolls bend | Both ends in one setup; easiest to automate; Davi claims prebending to 1.1 × top roll diameter | [R1] [R7] |

### 3.2 Prebending and flat ends

- A flat end is the part of each plate end the rolls cannot bend because it never sits between
  them; without prebending it is up to about half the bottom-roll center distance and the seam
  "peaks" [R1] [R3] [S].
- With prebending on a 4-roll or a good 3-roll, the flat drops to about 1 to 2 times the
  thickness [R3] [S]. One heavy variable-geometry roll maker's chart states the remaining flat as
  a factor k of 1.20 to 1.69 in relation to thickness and diameter [R8].
- **Prebending capacity is lower than rolling capacity** because the lever arm is short at the
  plate edge; a plate thicker than the prebend rating must be prebent on a press brake or trimmed
  after rolling [R1].
- **Drawing consequence:** a rolled part either carries a flat-ends allowance that is trimmed off,
  or names the prebend method; see §4.

### 3.3 Minimum diameter and top-roll diameter

- A rolled diameter cannot be smaller than the top roll plus springback allowance. Davi's 4-roll
  claims 1.1 × top roll; Bertsch says its rolls reach 1.1 × and that "most competitors limit their
  maximum capacity to five times the top roll diameter" [R1] [R6].
- A US dealer: on 3-roll machines near capacity thickness, under 3 × top roll diameter is
  difficult without skill; 1.5 × is a usual tightest with thinner, narrower plate [R4] [S].
- China's JB/T 10924-2010 (as cited by a calculator page) rates arc-adjusted 3-roll machines at 2.5
  × top roll for rated thicknesses to 60 mm, 3 × above [R9] [S].
- Published ratings are often given at 1.2 to 1.5 × top roll diameter at full width [R3] [S], and
  some at 5 × [R6]: **the diameter in the rating matters as much as the thickness.**

### 3.4 Capacity ratings

- Ratings are thickness × width for a stated yield strength (235–250 MPa, about 34–36 ksi, is
  typical; Akyapak names St-37 at 240 N/mm²; Bertsch calculates at 45 ksi) and a stated minimum
  diameter. "There is no standard for claiming the capacity of a bending roll" (Bertsch) [R6]
  [R10] [S].
- Force is roughly proportional to yield strength; equivalent thickness ≈ t × √(rated yield ÷
  plate yield), since the bending moment goes with yield × t² [R2] [R3] [S].
- Bertsch's checklist for sizing a roll: maximum thickness with its width, diameter and grade;
  maximum width with its thickness, diameter and grade; minimum diameter with its width,
  thickness and grade; cone rolling; CNC [R6]. The same questions serve to rate a roll already
  owned.

### 3.5 Rolling AR plate

The springback relation found in manufacturing texts and course material (Kalpakjian; MIT 2.008),
Ri/Rf = 4x³ − 3x + 1 with x = Ri·Y ÷ (E·t), where Ri is the loaded radius, Rf the final radius, Y
yield strength, E modulus and t thickness [R5]. Applied (**derived**, E = 29,000 ksi, radii to
mid-thickness, 1/2 in plate, target 48 in diameter):

| Plate | Yield | Loaded radius needed | Overbend | Largest radius that takes any permanent set (E·t ÷ 2Y) |
|---|---|---|---|---|
| A36 | 36 ksi (minimum) | about 20.4 in | 15 % tighter | about 201 in (diameter about 400 in) |
| AR400F (SSAB typical) | 150 ksi | about 14 in | 42 % tighter | about 48 in (diameter about 97 in) |
| AR500 (CMC typical) | 220 ksi | about 11.7 in | 51 % tighter | about 33 in (diameter about 66 in) |

What this means:

- An AR400F or AR500 shell needs a top roll small enough to reach the overbent radius, and far
  more force: by the √ rule, a roll rated 1 in A36 at 36 ksi handles about 0.49 in AR400F at the
  same width and diameter, and about 0.40 in AR500, before the extra overbend is counted.
- Large-radius AR liners barely yield; they spring almost flat. Expect several passes and
  measure with a template.
- The punch-radius minimums in `standards-forming-welding.md` Table A also bound the tightest
  roll radius: 1/2 in AR400F at SSAB's 4t is a 2 in inside radius, far below any roll's reach, so
  in rolling the machine, not the plate, is the limit.
- No heating: quenched-and-tempered AR loses its properties above 400 °F (CMC) or 482 °F
  (Hardox 500), so hot rolling is not an option (`standards-forming-welding.md` §2.4).
- Edge prep (grind thermal-cut edges) and rolling direction apply as for press braking. SSAB:
  higher yield, larger radius and larger die width all increase springback, and springback is
  "very difficult to accurately predict" [A4].

### 3.6 Cone rolling

Cones are rolled by tilting rolls; variable-geometry 3-roll machines with all rolls tilting can
also "bump" thick cones like a press brake. Davi's MAV tilts up to 100 mm per 3 m of roll length
(4 in per 10 ft) [R7]. The small end's diameter is limited by the top roll as in §3.3; whether a
cone device is fitted belongs in the register.

### 3.7 What to record per roll

Maker, model, serial, year; type (§3.1); roll length; top, bottom and side roll diameters;
driven rolls; **rated rolling and prebending capacity as thickness × width × minimum diameter ×
yield strength**, copied from the maker's chart; remaining flat at prebend; cone capability and
maximum tilt; control (manual, NC, CNC); section-rolling attachments; and a measured table of
what the shop has actually rolled in each AR grade (thickness, diameter, passes, springback).

## 4. Design-for-manufacture rules for drawings

These turn §§1–3 into rules a drawing should follow. Values marked `[S]` come from fabricators'
design guides and are thin-sheet rules; the plate versions are **derived** from the machine
limits above.

| Rule | Thin sheet (guides) | Plate (from machine limits) |
|---|---|---|
| Smallest plasma-cut hole | Diameter ≥ thickness [S] [D1] | ≥ thickness (Hypertherm 1:1). Under 1.5 × thickness, expect taper and call it "drill" or "True Hole" if the table has it. AR plate: ≥ thickness and drilled where it must be smaller (not verified by any mill) |
| Hole to bend line | Hole edge ≥ 2.5t + R from the bend (2t + R for holes under 2.5 mm) [S] [D1] [D2] | Hole edge outside the die opening: the larger of V ÷ 2 and 2.5t + R from the bend line, since the plate between the shoulders is what bends. For 1/2 in A36 in an 8t die that is 2.0 in; for 1/2 in AR400F in a 14t die (R = 4t) 3.5 in. Closer holes are cut after forming, or slotted into a relief |
| Hole to edge | ≥ 2t [S] [D1] | Thermal-cut holes in bolted connections follow AISC/RCSC (`standards-welding-materials.md` §3.2) |
| Bend relief | Width ≥ t, depth ≥ R + t [S] [D2] | Same, cut by plasma; round-ended reliefs on AR plate (SSAB avoids sharp inward corners) |
| Minimum flange | ≥ 0.67 × V (inside, 90°); some guides 4t [S] [D2] | Use the V the shop actually uses for that thickness and grade: about 2.7 in for 1/2 in A36 at 8t; about 4.7 in for 1/2 in AR400F at 14t |
| Inside bend radius | About 1t in mild steel sheet [S] | Air-bent radius ≈ 16 % of V in A36 (call it as a reference radius); SSAB punch-radius minimums for AR, by rolling direction |
| Bend sequence | Bends in the same direction; one radius per part [S] [D1] | Check flange-to-ram and flange-to-back-gauge clearance in the CNC's simulation (Delem 2D/3D) before releasing; long AR bends checked against centerline load limit |
| Rolled shells | — | Blank length = π × mean diameter; add a flat-ends allowance of about the roll's stated flat per end (or 1–2t on a 4-roll) when prebend is uncertain; mark rolling direction; state inside or outside diameter |
| Part spacing in the nest | — | At least the kerf plus clearance for leads and heat; secondary guides suggest 8 mm to 25 mm for conventional plasma on 1 mm to 20 mm plate and less for high-definition [S] [D3]. Keep the material between two cuts wider than the plate is thick [D3] [S]. ProNest holds separations by material and thickness (`pronest.md` §12) |
| Common-line cutting | — | One part gets the "bad side" (3° to 8° bevel); use it only where both edges tolerate it, or where the shared edge is weld-prepared or trimmed. Fewer pierces is the gain on thick plate (`pronest.md` §21) |
| Grain and roll direction | — | State it on any part that will be bent or rolled; the nest must keep it (`standards-forming-welding.md` §2.6) |
| Marking | — | Single-stroke text, upper case if the CNC's text marker is used; place marks away from bend lines (SSAB: do not bend over the mill stamp) |

## What a shop like this should adopt

1. **An equipment register** with the fields in §§1.8, 2.9 and 3.7, kept where engineering and
   the floor both read it, with each machine's **measured** capability (hole quality, part
   tolerance, ISO 9013 range, bend radius by die, rolled diameters by grade) beside the maker's
   rating.
2. **A thickness map for cutting:** which table pierces which thickness, where edge starts
   begin, and which plate goes to oxyfuel or out. Over 2 in, and certainly 3 in to 5 in AR, plan
   on oxyfuel with SSAB's preheat table.
3. **A hole rule on drawings:** plasma-cut holes ≥ thickness; below 1.5 × thickness only with True
   Hole (if the table has it) or a drill note.
4. **Plasma-cut tolerance stated by process:** ISO 9013 class and range for metric customers, the
   house inch tolerance otherwise, set from test plates on each table rather than from
   Hypertherm's claims.
5. **Cut direction left to the CNC,** and common-line cutting only for parts whose shared edge can
   take the bad-side bevel.
6. **Consumable records** per change: starts, arc-on time, pit depth, reason.
7. **A bend table per brake, die and grade,** measured, feeding SOLIDWORKS bend tables and the
   minimum-flange and hole-to-bend rules on drawings.
8. **Centerline load limit written on every brake** and checked for long AR bends.
9. **AR rolling trials recorded** (thickness, diameter, passes, springback) before quoting AR
   shells.
10. **Fume control checked for galvanized cutting** against the 5 mg/m³ zinc oxide limit, by air
    sampling if in doubt.

## Questions this raises for the owner

1. Which plasma system, gas console, CNC and Phoenix (or other) version is on each table, and
   does either have True Hole or True Bevel enabled? (The data plates on the power supply and gas
   console; the CNC's About screen; the table dealer.)
2. How is plate over 2 in cut today: edge start, oxyfuel, saw or bought cut-to-shape? (The
   operators and purchasing records.)
3. Is AR plate over about 1-1/2 in preheated before oxyfuel cutting, and are cut AR parts stacked
   to cool slowly? (The cutting operators.)
4. Has either table been measured for hole and part tolerance, and what ISO 9013 range does it
   hold? (Test plates, or the table's acceptance report from installation.)
5. Which tooling styles are on which brakes, and are the tools marked with a load rating?
   (The brakes and the tool racks.)
6. What is each brake's centerline load limit, and does each have a capacity data plate? (The
   plate on the machine, or the maker's manual.)
7. What are each plate roll's rolling and prebending ratings, at what width, diameter and yield
   strength? (The maker's capacity chart or manual.)
8. Has the shop rolled AR400F or harder plate, and with what result? (The roll operators.)
9. Is galvanized sheet cut on a downdraft table with extraction, and has fume been sampled?
   (The safety lead, the table's extraction specification.)
10. Which press brake safeguarding is fitted (light curtain, laser AOPD, two-hand) and when was
    stopping time last tested? (The safety lead, maintenance records.)

## Not found or unverified

- **Minimum plasma-marked text height** for XPR, HPR or Powermax: no Hypertherm figure found.
- **Minimum hole size in AR plate before cracking:** no mill figure found; the rule above is
  inference.
- **Zinc burn-back width** at plasma-cut galvanized edges, by coating weight: not found.
- **ISO 9013 dimensional tables** come from two secondary sources that agree, not from the
  standard; the class 2 rows for 10 mm to 50 mm plate are identical in both, which looks odd but
  was reproduced in both.
- **True Hole thickness limit:** 1 in on Hypertherm's web page (updated 2026-02-12), 1-1/2 in on
  its XPR data sheet revision 6 (2/2026). Ask the dealer which applies to the machine.
- **MAXPRO200 bevel capability:** 66.5° on one Hypertherm page, 45° on another.
- **Argon marking console:** a 2017 application note says VWI and OptiMix; the current XPR page
  says CorePlus can mark with argon too.
- **ANSI B11.3-2022 text** was not read; clause references are from the 2012 (R2020) contents.
- **The 20 % rule, minimum flange and tonnage formulas** are trade-press and fabricator rules of
  thumb `[S]`, cross-checked against Wila's chart but not against a brake maker's manual.
- **Plate roll figures** are mostly from dealers and makers' marketing `[S]`; no standard for
  roll ratings exists (Bertsch). The springback figures are textbook theory for an ideal
  elastic-plastic plate and need trial rolls.
- **2-roll machines**, table makers' own CNCs and the large brake makers' proprietary controls
  were not researched.

## Sources

All read 2026-12-04.

Hypertherm (vendor; capacity and technology claims are vendor statements):

- [H1] XPR plasma cutting systems overview: https://www.hypertherm.com/solutions/about-our-products/xpr-plasma-cutting-systems/
- [H2] XPR300 product page: https://www.hypertherm.com/hypertherm/xpr/xpr300/ ; XPR300 data sheet 870930 rev 4 (via a dealer): https://www.plazmax.com.au/wp-content/uploads/2026/10/Hypertherm-XPR300-Plazmax.pdf
- [H3] MAXPRO200 product page: https://www.hypertherm.com/hypertherm/longlife/maxpro200/ ; data sheet 870890 rev 5: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP113684
- [H3a] MAXPRO200 Instruction Manual 807700 rev 4 (dealer copy): https://rapidwelding.com/files/IM_807700_R4.pdf
- [H4] HPR260XD legacy page: https://www.hypertherm.com/hypertherm/hyperformance/hyperformance-hpr260xd/ ; support status list: https://www.hypertherm.com/resources/resources-by-product/
- [H5] Powermax comparison: https://www.hypertherm.com/solutions/about-our-products/powermax-plasma-cutting-and-gouging-systems/powermax-system-comparison/
- [H6] HPR400XD page: https://www.hypertherm.com/hypertherm/hyperformance/hyperformance-hpr400xd/
- [H7] True Hole page: https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/
- [H8] True Hole FAQ: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP107193
- [H9] True Hole data sheet 897200 rev 6 (2/2026): https://xnet.hypertherm.com/Xnet/library/download/?file=HYP179051
- [H10] How can I cut better holes?: https://www.hypertherm.com/resources/faqs/how-can-i-cut-better-holes/
- [H11] Troubleshooting hole quality: https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/hole-quality/
- [H12] Understanding plasma attributes: https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/
- [H13] Cut angularity troubleshooting: https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/cut-angularity/
- [H14] True Bevel page: https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-bevel/
- [H15] True Bevel XPR bevel compensation cut charts white paper: https://hyperthermcam.com/Download?fileId=HYP191562&zip=False ; HPRXD version: https://www.hypertherm.com/globalassets/learn-about-cutting/articles/wp_807830r1.pdf
- [H16] ProNest Bevel Machine Interface sheet: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP177547
- [H17] Jim Colt (Hypertherm), small-hole techniques, 2001 (forum-hosted copy): https://forum.linuxcnc.org/media/kunena/attachments/20660/hyperthermholes.pdf [S]
- [H18] How to improve plasma cut quality: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP105860 ; basic tips: https://www.hypertherm.com/resources/more-resources/articles/basic-tips-to-improve-plasma-cut-quality/
- [H19] XPR Cut Charts 809830 rev 9: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP184133 ; rev 1 (dealer copy): https://www.westermans.com/downloads/xpr%20cut%20charts-1.pdf
- [H20] MAXPRO200 cut charts, manual 807700 rev 2 (dealer copy): https://tmrsuppliesus.com/wp-content/uploads/2021/03/maxpro-200-cut-charts.pdf
- [H21] Too much dross: https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/too-much-dross/
- [H22] ProNest argon marking spreadsheets for XPR, application note 809860 (dealer copy): https://veracitytechs.com/docs/ProNest%20Argon%20Capable%20Marking%20Spreadsheets%20for%20XPR%20Application%20Note%20(AN_809860_R1)%2018%20May%202020.pdf
- [H23] Text marking with ProNest and Phoenix, application note 809850 rev 2: https://hyperthermcam.com/Download?fileId=HYP183735&zip=False
- [H24] Marking with plasma: https://www.hypertherm.com/solutions/applications/marking/
- [H25] EDGE Connect: https://www.hypertherm.com/hypertherm/edge/edge-connect/
- [H26] EDGE Connect Programmer Reference 809550 rev 3 (dealer copy): https://veracitytechs.com/docs/EDGE%20Connect%20Programmer%20Reference%20(IM_809550_R3)%2002%20Oct%202019.pdf
- [H27] Phoenix V9 Programmer's Reference 806420 (dealer copy): https://veracitytechs.com/docs/Phoenix%20Software%20V9%20Series%20Programmer's%20Reference%20(V9.76.0)%20(IM_806420_R9)%2022%20Dec%202014.pdf
- [H28] EDGE Connect Installation and Setup Manual 809340 rev 4 (dealer copy): https://veracitytechs.com/docs/EDGE%20Connect%20Installation%20and%20Setup%20Manual%20(IM_809340_R4)%2009%20Nov%202020.pdf
- [H29] Production Manager on EDGE Connect: https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Production%20Manager/productionmgr_ECQueue.htm ; https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Production%20Manager/productionmgr_ECSetup.htm
- [H30] Phoenix software (Remote Help): https://www.hypertherm.com/products/motion-controls/phoenix-software/
- [H31] Consumable care guide 895540 rev 3: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP116271
- [H32] XPR300 manual, electrode emitter wear: https://xnet.hypertherm.com/docs/en/XPR300_IM/csw1739393603887.html
- [H33] Extending parts life: https://www.hypertherm.com/resources/system-support/maintenance-and-use/consumable-care-and-optimization/extending-parts-and-consumables-life/
- [H34] XPR300 Instruction Manual 809480 rev 9: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP176529
- [H35] Powermax85 SYNC: https://www.hypertherm.com/hypertherm/powermax/powermax85-sync/
- [H36] Safety and Compliance Manual 806690 rev 9: https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104686

Other cutting sources:

- [M1] ISO 9013 tolerance tables, Modulus Metal: https://www.modulusmetal.com/iso-9013-thermal-cutting-dimensional-tolerances/ [S]
- [M2] TMA group tolerance standard INS-033.005: https://www.groupe-tma.com/wp-content/uploads/2026/05/INS-033.005-STANDARD-DE-TOLERANCE-EN.pdf [S]; ISO 9013 scope: https://www.iso.org/standard/60321.html
- [M5] Lapas, plasma small holes: https://lapas.io/blog/plasma-cutting-small-holes/ [S]
- [K1] Kinetic Primecut help, marking: https://kineticusa.com/PrimecutHelp/marking.html [S]
- [K2] Messer ink-jet marking: https://us.messer-cutting.com/products/inkjet-marking/
- [K3] Lincoln Electric cutting brochure (Burny, UltraSharp): https://ch-delivery.lincolnelectric.com/api/public/content/584cc92bc5ac412bbaabee7e20245c75?v=89f2c7f5 ; Phantom II: https://ch-delivery.lincolnelectric.com/api/public/content/cde93fe2983a432c9775d6fc48e8f016?v=a505e42e
- [K4] Lincoln Electric acquires Burny and Kaliburn (2012): https://www.prnewswire.com/news-releases/lincoln-electric-acquires-shape-cutting-and-engineered-systems-businesses-from-itt-179170511.html
- [A1] SSAB, Manage deformations and thermal effects: https://www.ssab.com/en/support/how-to-process/how-to-cut/manage-deformations-and-thermal-effects
- [A2] SSAB, Thermal cutting of Hardox and Strenx (2016): https://www.ssab.com/-/media/files/en/general-multibrand/ssab-cutting-of-hardox-and-strenx-v2-2016.pdf?m=20211110115339 ; Japanese Hardox brochure (2023): https://www.ssab.com/-/media/files/ja/hardox/hardox-wear-plate106jpv22023.pdf?m=20250404101535
- [A3] SSAB, Preheat before thermal cutting: https://www.ssab.com/en/support/how-to-process/how-to-cut/planning-and-preparation/preheat-before-thermal-cutting
- [A4] SSAB, Springback: https://www.ssab.com/en/support/how-to-process/how-to-bend/how-to-press-brake/how-to-set-up-the-press-brake/springback ; Bending Hardox (2024): https://www.ssab.com/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf?m=20240912072244
- [G1] OSHA chemical data, zinc oxide: https://www.osha.gov/chemicaldata/215 ; Table Z-1: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1000tablez1
- [G2] NIOSH Pocket Guide, zinc oxide: https://www.cdc.gov/niosh/npg/npgd0675.html
- [G3] HSE WL15, plasma arc cutting: https://www.hse.gov.uk/pubns/guidance/wl15.pdf
- [G4] PlasmaSpider forum, Jim Colt (Hypertherm) on galvanized: https://plasmaspider.com/viewtopic.php?t=21280 [S]
- [G5] Hypertherm blog, water or downdraft: https://www.hypertherm.com/resources/more-resources/blogs/fume-control/

Press brakes:

- [B1] Mate, identifying press brake tooling style: https://www.mate.com/technical-resources/press-brake-tooling/mate-press-brake-tooling-helpful-information/identifying-press-brake-tooling-style/
- [B2] Wila, tool tang: https://www.wilatooling.com/knowledge-innovation/knowledge-articles/tool-tang/
- [B3] Benson, The Fabricator, Bending basics: how the inside bend radius forms (2013): https://www.thefabricator.com/thefabricator/article/bending/bending-basics-how-the-inside-bend-radius-forms ; Predicting an air-formed inside bend radius (2018, updated 2023): https://www.thefabricator.com/thefabricator/article/bending/predicting-an-air-formed-sheet-metal-inside-bend-radius [S]
- [B4] Wila, V-opening: https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/v-opening/
- [B5] MetalFabPapers, selecting V die: https://www.metalfabpapers.com/selecting-v-die ; Harsle, V-die opening: https://www.harsle.com/v-die-opening-for-press-brake-bending/ [S]
- [B6] Benson, The Fabricator, Four steps to calculate press brake tonnage limits (2015): https://www.thefabricator.com/thefabricator/article/bending/four-steps-to-calculate-press-brake-tonnage-limits [S]
- [B7] Wila catalog USA, air bending tonnage chart: https://catalog.wilatooling.com/WILA-Catalog-USA/140/
- [B8] B11 Standards, current standards: https://www.b11standards.org/current-standards ; scopes: https://www.b11standards.org/b11scopes
- [B9] ANSI B11.3-2012 (R2020) store page: https://www.b11standards.org/storeitems/ansi-b113-2012-r2020
- [B9a] ANSI B11.3-2012 (R2020) preview pages: https://webstore.ansi.org/preview-pages/AMT/preview_ANSI+B11.3-2012+(R2020).pdf
- [B10] Wilson Tool, American Planed catalog (2026): https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_iktvfmtkup0k3b88v20094h66n/American%20Planed_B360C_Feb2026.pdf?content-disposition=inline
- [B11] Wilson Tool, tooling comparison chart B386F: https://d2mw1gqvnic7hf.cloudfront.net/asset/636361170875/document_6lm8lk4jgp5j1ccvfpkhgst83u/Press-Brake-Tooling-Comparison-Chart-B386F-May2022.pdf?content-disposition=inline ; Eurostamp/NovoTech catalog (American style dimensions): https://novotechmachinetools.com/files/NovoTech-Press-Brake-Tooling-Catalogue-2026.pdf
- [B12] Wila, tools and load capacity: https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/learn-about-wila-tools-and-load-capacity/
- [B13] Benson, The Fabricator, Bump bending and air forming (2023): https://www.thefabricator.com/thefabricator/article/bending/bump-bending-and-air-forming-sheet-metal-on-the-press-brake [S]
- [B14] Wila, compensating for deflection: https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/how-to-compensate-for-deflection-of-a-press-brake/
- [B15] Lucas, The Fabricator, crowning (2018): https://www.thefabricator.com/thefabricator/article/bending/better-bend-accuracy-on-the-press-brake-through-crowning [S]
- [B16] Delem DA-69S: https://www.delem.com/en/solutions/pressbrake-controls/da-60-series/da-69s ; DA-58T: https://www.delem.com/en/solutions/pressbrake-controls/da-50-series/da-58t ; DA-60 series: https://www.delem.com/en/solutions/pressbrake-controls/da-60-series/
- [B17] Beigema, CNC control options (Cybelec, ESA): https://www.beigema.com/services/cnc-control-system/ [S]
- [B18] OSHA 29 CFR 1910.212: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212 ; NC DOL powered press brakes: https://www.labor.nc.gov/powered-press-brakes

Plate rolls:

- [R1] Davi, pre-bending glossary: https://www.davi.com/en/resources/glossary/pre-bending ; variable axis: https://www.davi.com/en/resources/glossary/variable-axis ; plate rolls: https://www.davi.com/en/products/plate-rolls [S for capacity claims]
- [R2] plateroller.com, pre-bending and rolling capacities: https://www.plateroller.com/plate-roller-operation-manual/pre-bending-and-rolling-capacities-of-the-plate-rolling-machine.html [S]
- [R3] Kavdo, 3-roll vs 4-roll: https://www.kavdo.com/3-roll-vs-4-roll-plate-rolling-machine/ ; how to roll a plate: https://www.kavdo.com/how-to-roll-a-plate/ [S]
- [R4] American Machine Tools, bending rolls: https://www.americanmachinetools.com/bending_rolls.htm [S]
- [R5] MIT OCW 2.008 Design and Manufacturing II, homework 5 solution (springback relation): https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2004/4c25fa18116b92aa429b85a4a188e92f_hmewrk_05_sol.pdf
- [R6] Bertsch plate and angle rolls brochure (via a dealer): https://piranhafab.com/pdf/brochure/piranha-bertsch-bending-rolls.pdf [S]
- [R7] Davi MAV technical features summary: https://www.davi.com/hubfs/MAV_Technical%20Features%20Summary.pdf ; MCA: https://www.davi.com/hubfs/MCA_Technical%20Features%20Summary.pdf [S]
- [R8] Heavy variable-geometry roll capacity chart (VRM-hy 3500-4712): https://mach4metal.com/media/download/518997
- [R9] JS Ragos plate rolling calculator (cites JB/T 10924-2010 and a Faccin catalog row): https://ragosmt.com/plate-rolling-calculator/ [S]
- [R10] Akyapak roll manual excerpt: https://5.imimg.com/data5/SELLER/Doc/2023/4/300307695/LH/IA/OX/100076187/plate-rolling-job-work.pdf [S]

Design-for-manufacture guides (all [S]):

- [D1] Xometry, sheet metal design guide v2.2: https://cdn2.hubspot.net/hubfs/340051/Design_Guides/Xometry_DesignGuide_SheetMetal.pdf
- [D2] SSG MFG, sheet metal design guidelines: https://ssgmfg.com/design-guides/sheet-metal-fabrication ; ESI metal stamping design guide v3: https://cdn2.hubspot.net/hubfs/542723/ESI-Metal-Stamping-Design-Guide-v3.pdf
- [D3] Lapas, part spacing in nesting: https://lapas.io/blog/part-spacing-nesting/
