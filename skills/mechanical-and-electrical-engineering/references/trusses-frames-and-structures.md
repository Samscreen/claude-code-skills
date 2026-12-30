# Trusses, frames and structures

Read this for the forces in anything that holds something up: a truss, machine stand, frame, beam
on many supports, bracket on a column; for a beam that could roll over sideways, a member somebody
cut, and holding it up while it's built.

`platforms-racks-and-lifting-frames` takes guardrails, racks, uplift, anchors, gantries, spreaders
and tie-downs, with the rules that govern them. `statics-and-strength` has slings, bolts and column
formulas. `stress-and-deflection` has the stress inside a member, `finite-elements` the software.
It builds on `statics-and-strength`, and on matrices from `applied-mathematics`.

**Someone licensed signs it before it's used** if people go on it or under it, if it lifts, carries
a hoist or trolley, holds a vehicle, stores goods above head height or ties to a building, or if a
permit asks. Sums here find the question to ask, or a reason to stop.

## Rules

### The basics

- A **load path** is every piece a load passes through to reach the ground, connections included.
  Draw three: down, sideways and up.
- A **truss** is triangles whose members push or pull. A **frame** has stiff corners; its members
  bend. A **mechanism** has neither.
- **Determinate** means balance alone finds every force. **Indeterminate** means stiffness decides
  who carries what, so a support that sinks moves the load.
- **Bracing** stops sideways movement. Holding a column straight takes little strength. Holding a
  frame against wind, a bump or a crane takes the **whole** sideways load, through the brace, its
  ends and its anchors.

### What to measure first

| Measure or ask | Why |
|---|---|
| What stops it falling sideways, each way | The piece most often missing |
| Each member's size, wall, **which way it's turned** and free length between braces | On its side a W200×27 has about a quarter of its strength |
| What holds each beam's squeezed flange sideways | It can roll over far below yield |
| Base: anchors, depth, slab edge, shims | Pinned, fixed, or pulled out |
| Gaps under supports, by feeler gauge | A beam on three supports may be on two |
| What was cut, moved or added, and when | The drawing shows the old structure |

### Finding the forces

1. **Go sideways before down.** Bolts through a beam's web, and two anchors in line, are hinges.
   Columns can pass five times over and still fold.
2. **Count, then look.** A flat truss with members b, reactions r and joints j is determinate when
   b + r = 2j, if it's stable. The count can pass with one panel double-braced and the next one
   open.
3. **A zero-force member isn't spare.** It's zero only while supports and loads stay as drawn (fact
   `tfs-zero`). Often it halves a chord's free length.
4. **Work each joint for the same load as its member:** bolt shear and tear-out, weld throat, the
   plate it's welded to, and prying. The weld or the plate often goes first.

| Method | Use it for | Stops when |
|---|---|---|
| Method of joints, or sections | Truss forces; a cut gives one member fast | Loads land between joints: add chord bending |
| Unit load method | How far a truss or frame moves | Bolt holes slip: often more than the stretch |
| Three-moment equation | Beams on many supports | Members meet at an angle |
| Moment distribution | Frames by hand | It sways: add a shear equation |
| Stiffness method (any frame program) | Everything | Supports typed in aren't the real ones; buckling and rolling over aren't in a plain run |
| Portal method | First guess at a frame pushed sideways | Outer columns: it's unsafe there |

5. **The portal method shorts the outer columns.** It gives an inner one twice the shear (fact
   `tfs-portal`). On 24 two-bay frames modeled here, outer feet took 1.3 to 2.0 times its moment.
6. **Put a moving load where it hurts each part:** mid-span for bending, beside the support for
   shear.

### Beams that roll over

7. **A beam can roll over before it yields.** Its squeezed flange is a column: it bows sideways and
   the beam twists, called lateral-torsional buckling (fact `tfs-ltb`). By Timoshenko's equation
   the moment that does it is Mcr = (π/L)√(E·Iy·G·J + (πE/L)²·Iy·Cw).

- **Allow no more than the smaller of 0.6 × Mcr and 0.7 × yield × section modulus, over 1.67**
  (fact `tfs-margin`). The second is where the steel code says metal starts to yield part way (fact
  `tfs-short`).
- The 0.6 is for any loads pressing down on a rolled shape, none higher than its top face, which is
  the worst place (fact `tfs-top`). Over 10,000 cases modeled here, W, S, channel, tube and plate,
  15 to 500 × ry long and at least 3 depths, the worst buckled at 0.63 × Mcr.
- M is the most a beam with free ends would see, or the real peak if larger, even where ends are
  held.
- L is between points where that flange can't move sideways or the beam can't twist. A hoist, a
  hanging load or loose grating isn't one. Both ends must be held upright.
- **Not covered, so get an engineer:** an overhang (0.34 here), a lifting beam, a load standing
  above the flange or off the shear center, thin or cut webs. The rule is low on purpose: the full
  formula often allows more.

### Loads

8. **Name the edition beside every load.** The 2024 International Building Code uses ASCE/SEI 7-22
   for loads (fact `tfs-ibc`) and AISC 360-22 for steel. A 2027 edition is out, and binds only
   where a town or state adopts it. Yours may be older: ask.
9. **A moving load hits harder than its weight.** Hoists, trolleys and forklifts jolt up and down
   and push sideways: the code or the crane's maker gives how much. A frame that shakes or lifts
   daily cracks at its welds first: `fatigue-and-fracture`. Tall machines and racks may need an
   earthquake check, even indoors.

### Jobs

**A stand that sways.** Two hinged posts 3 m tall (I = 3.25 × 10⁶ mm⁴), stiff corners, beam 5 m (40
× 10⁶), pushed 5 kN sideways, 100 kN on top.

- *Sign-off first:* an engineer, if it holds people, a hoist or stored goods.
- *Two ways:* statics plus the unit load method gives Hh³/(6EI) + Hh²L/(12EI beam) = 37.0 mm.
  Slope-deflection agrees.
- *Then lean the load on it (P-delta):* it multiplies by about 1/(1 − 100 × 0.037/(0.85 × 5 × 3)) =
  1.41, so **52 mm**, and the posts bend with 10.1 kN·m, not 7.5. The 0.85 is for posts that bow in
  a frame with stiff corners: from memory, check the code book. A separate model agrees, and folds
  at 341 kN.
- **So this stand fails.** With the posts of the bracket job below, push uses 0.60 and bending
  0.64, or 0.83 with the 1.6 the steel code puts on load here. The shares add to **1.3**. The posts
  are good for about 65 kN on top; the beam needs rule 7 too.
- *Build:* one 16 mm rod corner to corner cuts it to about 1 mm, with 5.8 kN in the rod, its welds
  and its anchors. A rod only pulls, so cross two, in both directions. Then the posts use 0.2.
  Empty, the push lifts one post by 3 kN.

**A machine or skid on three feet.** W310×79 beam (I = 177 × 10⁶ mm⁴), two 2.4 m spans, 36 kN/m,
middle foot 6 mm low.

- *Two ways:* on level feet the reactions are 32.4, 108, 32.4 kN. Freed of its middle it sags 7.0
  mm, so the middle foot takes 108 − 6 × 15.4 = 15.8 kN and each end 78.5. The three-moment
  equation with the sunk support agrees.
- Over the middle foot the moment goes from 26 kN·m, stretching the top, to 85, stretching the
  bottom. By rule 7 it may take 168. Check its web over each foot too.
- *Check:* weigh the ends with a jack and gauge, or slide a feeler under each foot.
- *Build:* shim or grout before bolting down. Each millimeter moves 15 kN.

**A bracket on a column.** 20 kN hung 0.5 m out, 2.4 m up a 3.6 m hinged post that already carries
120 kN. Square tube 102 × 102 × 6.4, 345 MPa.

- *Sign-off first:* a building column belongs to its engineer.
- The post feels 20 kN down **and** 10 kN·m: 2.8 kN sideways at top and foot, bending 6.7 kN·m
  below the bracket and 3.3 above. They must differ by 10.
- **Add the shares.** Load, 140 of 237 kN allowed (1.67 on push: from memory, check the code book),
  is 0.59. Bending, 6.7 of 15.9, is 0.42. From a load share of 0.2 up, the steel code's sum is load
  + 8/9 × bending, with bending raised for the bow of the loaded post: **1.27**. A separate
  second-order model gives 1.06. Each passes alone and the pair fails.
- *The wall can fold first:* a 10 mm plate 200 tall on the middle of this tube's face folds it at
  8.5 kN·m or less, not 10 (`stress-and-deflection`). Weld full width.
- *Build:* the top needs a tie good for 2.8 kN too.

**A beam that yield alone passes.** W200×27 (W8×18), 345 MPa, 6.1 m span, load in the middle,
nothing holding it sideways.

- *Sign-off first:* an engineer, before it holds anything over anyone.
- By yield it carries 37.7 kN. Mcr is 35.8 kN·m, and 0.6 of it over 1.67 is 12.8: **8.4 kN**, less
  its own weight. A full model of this one case allows 14.
- *Build:* a brace at mid-span to something stiff takes the rule to 22.

### Putting it up, or taking it apart

10. **Half-built is the weakest it will ever be.** The bracing that makes the numbers true isn't
    there. Structural stability must hold at all times during erection (fact `tfs-stable`). Columns
    need at least four anchor rods (fact `tfs-anchor`), good for 300 lb at 18 in from the face. A
    post of 300 lb or less, as under a mezzanine, is exempt, and needs bracing all the more.
11. **A crane hook isn't a brace.** It stops neither sway nor twist (fact `tfs-hook`). Brace the
    first two as a pair before letting go.
12. **Added weight finds the forgotten piece.** A highway truss fell from under-designed gusset
    plates after years of added weight (fact `tfs-gusset`), with that day's stockpiles and traffic
    on it. Check connections and parking.

### Two of them in one script

```python
from math import pi, sqrt
E, h, L, Ic, Ib, H, P = 200e3, 3000, 5000, 3.25e6, 40e6, 5000, 100e3  # N, mm
sway = H*h**3/(6*E*Ic) + H*h**2*L/(12*E*Ib)
leaned = sway/(1 - P*sway/(0.85*H*h))
bend = H*h/2/(1 - 1.6*P*sway/(0.85*H*h))/1e6              # kN m, the code's 1.6
assert 51.5 < leaned < 52.5 and (P/2 + 3000)/89e3 + 8/9*bend/15.9 > 1  # fails
G, Iy, J, Cw, S, Z, Fy, s = 77.2e3, 3.32e6, 71.6e3, 32.8e9, 249e3, 279e3, 345, 6096
Mcr = pi/s*sqrt(E*Iy*G*J + (pi*E/s)**2*Iy*Cw)              # W200x27
rolls = 4*min(0.6*Mcr, 0.7*Fy*S)/1.67/s/1e3                # kN at mid-span
assert 8.3 < rolls < 8.5 < 4*Fy*Z/1.67/s/1e3
```

### When it goes wrong

| Symptom | Likely causes | The test that tells them apart |
|---|---|---|
| Sways when someone walks | No bracing; loose bolts; soft floor | Clamp on a diagonal: if it stops, bracing |
| A chord or flange bows sideways | A brace cut or never fitted; overload | **Unload it.** Free length against the drawing, then the load |
| One foot cracks its grout | Load moved to it; rocking | Feelers and a jack at every foot |

**Second checks:** the reactions add to the load; each joint balances; swap pinned for fixed and
see what changes; would each part buckle, tip, crush, pull out or crack before it yields?

## Mistakes

- Checking columns for down load and calling the frame done.
- Passing a beam on yield with its flange free.
- Welding a truss without its designer.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Sideways path | No brace or stiff corner in one direction | BLOCKER | Keep people off; engineer adds it |
| Beam | Yield checked, sideways buckling not | BLOCKER | Out of use; brace it; engineer |
| Column | Load and bending never added | BLOCKER | Rule for shares, above; engineer |
| Removed member | A cut web or brace | BLOCKER | Unload, shore, engineer |
| Supports | Gaps, or no level tolerance | GAP | Shim, grout, re-measure |
| Loads | No edition named | DRIFT | Ask the town |

## Why

### Brace first

- **The advice:** settle sideways strength before member sizes.
- **The reason:** what's missing is rarely a member.
- **What others do, and why:** size columns first, since tables do it.
- **What it costs:** space.
- **When to choose differently:** stiff corners, designed as such, where access matters.

### Assume supports lie

- **The advice:** run it pinned and fixed, level and sunk, and use the worst.
- **The reason:** 6 mm took 85% off one foot.
- **What others do, and why:** trust the drawing, which is quick.
- **What it costs:** more runs.
- **When to choose differently:** determinate structures: sinking moves no load.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tfs-zero` | Zero force holds only as drawn | [Mississippi State](https://www.ae.msstate.edu/vlsm/truss/analysis_of_statdet_trusses/zfm.htm) | "as long as the support and loading conditions remain as shown" | 2026-12-30 | 2028-12-30 |
| `tfs-portal` | Portal method: inner column, twice | [NPTEL steel notes](https://archive.nptel.ac.in/content/storage2/courses/105106113/3_multi_storey/4_lateral_loads.pdf) | "each interior column carries twice the shear carried by each exterior column" | 2026-12-30 | 2028-12-30 |
| `tfs-ibc` | IBC 2024 uses ASCE 7-22 | [UFC 3-301-01](https://api.digital.wbdg.org/v1/criteria/8b2a6677-6a8c-480b-899d-e839f07a0c03/versions/latest/content) | "the structural standard referenced by the 2024 IBC: ASCE/SEI 7-22 Minimum Design Loads" | 2026-12-30 | 2027-12-30 |
| `tfs-ltb` | Beams buckle sideways and twist | [FHWA-NHI-15-044, 4.5.1](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "the mode of buckling is often referred to as lateral-torsional buckling (LTB)" | 2026-12-30 | 2028-12-30 |
| `tfs-top` | Load on top is worse | [FHWA-NHI-15-044, 4.5.3](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "the buckling capacity will be less than for cases with the load applied at midheight" | 2026-12-30 | 2028-12-30 |
| `tfs-short` | Where part-yielding starts | [NIST TN 1842](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1842.pdf) | "limiting laterally unbraced length for the limit state of inelastic lateral torsional buckling" | 2026-12-30 | 2028-12-30 |
| `tfs-margin` | 1.67 on bending | [ENERCALC worked example](https://assets.enercalc.com/uploads/2025/10/21103410/Steel-Beam-Verification-Example-2025-V1.pdf) | "Safety factor for flexure, Ωf ≔ 1.67" | 2026-12-30 | 2028-12-30 |
| `tfs-stable` | Stable throughout erection | [29 CFR 1926.754](https://www.law.cornell.edu/cfr/text/29/1926.754) | "Structural stability shall be maintained at all times during the erection process." | 2026-12-30 | 2027-12-30 |
| `tfs-anchor` | Four anchors a column | [29 CFR 1926.755](https://www.law.cornell.edu/cfr/text/29/1926.755) | "All columns shall be anchored by a minimum of 4 anchor rods (anchor bolts)." | 2026-12-30 | 2027-12-30 |
| `tfs-hook` | Hook isn't a brace | [FHWA-NHI-15-044](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "the holding crane does not provide a lateral or torsional brace point for the girder" | 2026-12-30 | 2028-12-30 |
| `tfs-gusset` | Added weight, weak gussets | [NTSB](https://www.ntsb.gov/investigations/Pages/HWY07MH024.aspx) | "substantial increases in the weight of the bridge, which resulted from previous bridge modifications" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules on Cornell's site | Erection | Public domain text |
| Defense Department, highway and safety board documents | Codes named, buckling, erection | US government work |
| University pages, a software maker's example | Zero-force members, portal method, 1.67 | Quoted briefly |

The Defense document is UFC 3-301-01 of October 23, 2026. AISC 360 and ASCE 7 are paid and weren't
read. The limits and shares sum are as NIST prints them, the 1.6 as a Kansas State report does
(Hague, 2013). The 360-22 edition is from memory. The 2027 code was seen only on its sales page. No
licensed or academic expert has reviewed this.
