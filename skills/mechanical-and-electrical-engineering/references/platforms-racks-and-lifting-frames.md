# Platforms, racks and lifting frames

Read this for things a rule already governs: a platform, mezzanine or stair and its guardrail, a
changed pallet rack, a canopy that lifts, anchors in concrete, a gantry or hoist beam, a spreader
bar or lifting beam, a tight cable or lifeline, and a machine chained to a trailer.

`trusses-frames-and-structures` finds the forces, sway and sideways buckling of beams.
`shop-safety-program` has crane, sling and forklift checks, `statics-and-strength` sling angles and
bolts. It builds on `trusses-frames-and-structures` and `statics-and-strength`.

**Each of these can drop something on someone, so somebody qualified signs before it's used.** The
number never puts a load in the air.

## Rules

### The basics

- **A design standard** says how to size it. **A safety rule** says how it must perform and be
  used. You need both.
- **Rated load** is what its designer or maker says, marked on it. No mark, no load.
- **Ask what fails first.** It's rarely yield. A bar buckles, a beam rolls over, a frame folds, a
  slab breaks around its anchor.

| Thing | What governs it in the United States | Who signs |
|---|---|---|
| Platform, mezzanine | Building code and permit; 29 CFR 1910.22, .28 and .29 | Licensed engineer |
| Stairs | The same, and 1910.25 | Licensed engineer |
| Rack | ANSI MH16.1, its maker's load table | Maker or rack engineer |
| Hoist beam, runway, gantry | 1910.179 for cranes, building code for what holds them | Licensed engineer or crane maker |
| Spreader, lifting beam | ASME BTH-1 for design, B30.20 for use | Qualified engineer |
| Lifeline | 1910.140, or 1926.502 in construction | Qualified person |
| Cargo on a truck | 49 CFR 393 | The carrier and driver |

A state with its own plan, such as California's, can ask for more. Ask for each one's newest
edition.

### What to measure first

| Measure or ask | Why |
|---|---|
| Heaviest single thing on it, and its wheels | A wheel punches where the average passes |
| Anchor type, depth, distance to the slab's edge | The concrete goes first |
| What was cut, moved or added | The rating died that day |
| How the load hangs, and where its center is | One end carries more |

### Rules that bite

1. **Every walking surface must hold its maximum intended load** (fact `prl-load`), and a repair to
   its structure is done or overseen by a qualified person. Storage floors start at 125 psf light
   and 250 heavy, more if the goods need it (fact `prl-storage`). Post the figure.
2. **An open edge 4 ft or more up needs fall protection** (fact `prl-edge`). A guardrail is 42 in
   high, give or take 3, with a midrail. The top rail takes 200 lb outward or down (fact
   `prl-rail`), the midrail 150. Dangerous equipment below needs a guard at any height
   (1910.28(b)(6)).
3. **Stairs hold five times their expected load,** and 1,000 lb at any point (fact `prl-stair`).
4. **An anchor fails by the concrete breaking out as well as the steel.** Edge and neighbor
   distance govern (fact `prl-breakout`), and a crack or a dusty hole cuts it more. Use the maker's
   data for cracked concrete. Never hang a steady load on glued anchors without an engineer: one
   state highway department bars them for that (fact `prl-creep`).
5. **For uplift, count only 0.6 of the weight that's surely there.**
6. **Don't mix two wind systems.** New maps' speeds go with 0.6 on wind. Old ones are lower by
   √0.6: 115 mph now is 89 then. An old speed with the new 0.6 takes the cut twice.
7. **Keep slings at 60° or more from level** (fact `prl-flat`), and never under 45.

| Method | Use it for | Stops when |
|---|---|---|
| Area × load per foot | Post loads | Wheels, or goods stacked in one bay |
| Euler's equation | Spreader, rack upright | It's a ceiling: real bars are crooked. Divide by the code's margin |
| Sideways-buckling rule (`trusses-frames-and-structures`) | Gantry, hoist or platform beam | Lifting beam, overhang, ends that can twist: it reads too high |
| Breakout, 17√f′c × depth^1.5 | One anchor, lb and in | Edges, neighbors and sideways pull cut it |

### Jobs

**A storage platform.** 16 × 20 ft, 125 psf light storage and 15 of its own, four posts 10 ft tall.

- *Method:* area gives each post's load, if all four touch: on an uneven floor two can carry it
  all. Then deck; beams, their ends and webs; sideways, both ways; rails, toeboards, a gate where
  pallets go in; stairs, anchors; a base plate punching the slab; soil.
- *Sign-off first:* a licensed engineer, and usually a permit.
- *Number:* 11,200 lb a post, or 22,400 on two. A 4 × 4 × 1/4 in tube is good for about 60,000,
  which proves little: on two-anchor bases with bolted webs nothing stops it folding. Each 20 ft
  edge beam carries 22,400 lb, or 56 kip-ft, on its top flange, and can roll over.
- **The rail post fails at its anchor.** 200 lb at 42 in is 8,400 lb·in. Pushed outward, the base
  turns on its outer edge. With that at the slab's edge and one anchor 2 in back, the pull is
  8,400/2 = **4,200 lb**. A 1/2 in anchor's steel is good for 3,900. In cracked 3,000 psi concrete,
  2.5 in deep, it's good for about **1,000** (over 1.6, fact `prl-alpha`). Building codes also ask
  50 lb on each foot of rail, less in some shops (fact `prl-foot`): 6 ft of it is 300 lb, too much
  for a 1½ in pipe post.
- *Build:* weld or bolt rail posts to the steel, not the slab edge.

**A canopy that lifts.** 36 m², four posts, 7 kN dead load, 1.0 kPa uplift from an old
service-level map.

- *Method:* 0.6 of dead load less wind, uneven, then each link down to soil. *Sign-off first:* a
  licensed engineer.
- *Number:* spread evenly, (36 − 0.6 × 7)/4 = 8.0 kN up on each post. It isn't even: with three
  quarters on the windward half (my example) those two posts see **12.5 each**.
- A 0.3 m pier 0.9 m deep weighs 1.5 kN, and 0.6 of that counts: 0.9. The rest is soil grip, a
  geotechnical number. Wind pushes sideways too: it bends the posts and tips the footing.

**A rack somebody changed.** Taking out the bottom beam turns 1.2 m of free upright into 2.4.

- *Method:* buckling goes with length squared, so the same upright can hold as little as a quarter.
- *Sign-off first:* unload it now. The maker or a rack engineer gives a new rating and sign, since
  a new layout changes the safe load (fact `prl-rack`, an Australian regulator's words).
- *Number:* with two loads of three left, up to 2.7 times worse. Check the floor under the upright
  too.
- *Build:* lock beams in their clips, anchor feet, replace bent uprights.

**A gantry or hoist beam.** W200×27 (W8×18), 345 MPa, 6.1 m span, hoist in the middle.

- *Method:* its squeezed top flange can bow sideways and roll the beam over (fact `tfs-ltb`). A
  trolley doesn't brace it.
- *Sign-off first:* a licensed engineer or the crane's maker. A crane is rerated only after it and
  what holds it are checked by a qualified engineer or its maker (fact `prl-rerate`).
- *Number:* by yield 37.7 kN. By the sideways-buckling rule, **8.4**, less the hoist's own weight
  and jolt, side pull, the beam's weight, and wheels bending the bottom flange. With the trolley at
  one end, that end's legs take it all: do they fold, or tip? Daily lifts crack welds.

**A spreader bar, or a lifting beam.** A spreader hangs by slings from both ends and is squeezed. A
lifting beam hangs from its middle, bends, and can roll over. 40 kN, 3 m apart.

- *Method:* squeeze = half the load × half the length ÷ sling rise, then buckling over the full
  length. *Sign-off first:* a qualified engineer designs it to BTH-1 (fact `prl-lifter`), whose own
  margin goes on; it's marked and proof tested.
- *Number:* at 60° the bar takes 11.5 kN, at 45° 20. At 27° it's 40, with 45 in each sling: too
  flat, don't. For 20 kN, a 48.3 × 3.2 mm pipe crushes at 113 but **buckles at 25**: no good. An
  88.9 × 5.5 mm pipe reaches about 200, before any margin.
- A load off center puts more on one end: at 60/40, 24 kN, not 20. With equal slings the bar also
  tilts until the load's center is under the hook. Check eyes, welds and pins, for cracks too.

**A tight cable.** A qualified person designs a lifeline, with a safety factor of at least two
(fact `prl-lifeline`). One load P mid-span at sag s pulls T = PL/(4s), measured loaded. 1 kN on 18
m with 0.15 m of sag is 30 kN, in the cable and on both anchors.

**A machine on a trailer.** The counted limits must reach half the cargo's weight.

- **A chain from the trailer straight to the machine, or back to the same side, counts for half its
  limit** (fact `prl-half`). Only one going over to the other side counts in full. So direct chains
  need limits adding to the **whole** weight.
- 20,000 lb: four chains of 5,000 count 10,000, and pass. Three don't. A wheeled or tracked machine
  of 10,000 lb or more needs four at least (393.130).
- The weakest of chain, binder and anchor sets each limit. Tied by all these rules, it's taken as
  meeting the 0.8 g forward, 0.5 g back and sideways (393.102). Lower booms and buckets and tie
  them (393.130).

```python
from math import pi, sqrt, radians, tan
def euler_kN(D, t, L, E=200e3): return pi**2*E*pi/64*(D**4 - (D - 2*t)**4)/L**2/1e3
def squeeze(load, deg): return load/2/tan(radians(deg))
assert squeeze(40, 45) < euler_kN(48.3, 3.2, 3000) < 1.3*squeeze(40, 45)  # no margin
assert abs(squeeze(40, 60) - 11.5) < 0.1
h, c, fc = 2.5, 2.0, 3000                               # anchor depth, edge, in; psi
breakout = 17*sqrt(fc)*h**1.5*(1.5*h + c)/(3*h)*(0.7 + 0.3*c/(1.5*h))
assert 0.65*breakout/1.6 < 1000 < 200*42/2              # concrete goes before the steel
```

### When it goes wrong

| Symptom | Likely causes | The test that tells them apart |
|---|---|---|
| Anchor nut lifts | Uplift; tipping; vibration; pulling out | Mark it. Does it move in wind or while running? Ring crack? |
| Rack upright leans or bows | Struck; beam moved | Unload. Dent at fork height, or a long free length? |

**Second checks:** the shares add to the load; every link has a number; would it buckle, tip,
crush, pull out or crack first?

## Mistakes

- Sizing a hoist beam on yield.
- Hanging a hoist from a building beam or truss without its engineer.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Lifting frame | No rating, designer or proof test | BLOCKER | Out of use |
| Hoist beam | No sideways check | BLOCKER | Out of use; engineer |
| Rack | Beam removed or upright bent | BLOCKER | Unload; maker |
| Open edge | 4 ft or more, no rail | BLOCKER | Keep people off; rail it |
| Chains | Direct ones counted in full | BLOCKER | Count half; add chain |
| Anchors | Steel checked, concrete not | GAP | Maker's cracked data |
| Load sign | None, or older than the layout | DRIFT | New rating, posted |

## Why

### Say who signs before the number

- **The advice:** name the signer, then give the sum.
- **The reason:** a neat number gets used the same day.
- **What others do, and why:** put the warning last, by habit.
- **What it costs:** a wait.
- **When to choose differently:** never, where it can fall on someone.

### Look for the weakest way to fail

- **The advice:** check buckling, tipping and pull-out before yield.
- **The reason:** above, yield passed over twice too much on a beam, four times on an anchor.
- **What others do, and why:** use Mc/I, which all learned.
- **What it costs:** time.
- **When to choose differently:** short, thick parts bolted to steel.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `prl-load` | Hold the intended load | [29 CFR 1910.22](https://www.law.cornell.edu/cfr/text/29/1910.22) | "each walking-working surface can support the maximum intended load for that surface" | 2026-12-30 | 2027-12-30 |
| `prl-storage` | Storage floors: 125 or 250 psf, or more | [UFC 3-301-01](https://api.digital.wbdg.org/v1/criteria/8b2a6677-6a8c-480b-899d-e839f07a0c03/versions/latest/content) | "shall be designed for heavier loads if required for anticipated storage" | 2026-12-30 | 2027-12-30 |
| `prl-edge` | Protection from 4 ft | [29 CFR 1910.28](https://www.law.cornell.edu/cfr/text/29/1910.28) | "an unprotected side or edge that is 4 feet (1.2 m) or more above a lower level" | 2026-12-30 | 2027-12-30 |
| `prl-rail` | Top rail strength | [29 CFR 1910.29](https://www.law.cornell.edu/cfr/text/29/1910.29) | "capable of withstanding, without failure, a force of at least 200 pounds (890 N)" | 2026-12-30 | 2027-12-30 |
| `prl-stair` | Stair strength | [29 CFR 1910.25](https://www.law.cornell.edu/cfr/text/29/1910.25) | "at least five times the normal anticipated live load, but never less than a concentrated load of 1,000 pounds" | 2026-12-30 | 2027-12-30 |
| `prl-breakout` | What limits breakout | [Wisconsin DOT, 2022](https://wisconsindot.gov/documents2/research/0092-21-01-final-report.pdf) | "concrete breakout in tension, which is limited by the edge distance and anchor spacing" | 2026-12-30 | 2028-12-30 |
| `prl-alpha` | Strength to allowed load: over the load factor | [ICC-ES ESR-4421](https://icc-es.org/wp-content/uploads/report-directory/ESR-4421.pdf) | "Conversion factor calculated as a weighted average of the load factors for the controlling load" | 2026-12-30 | 2027-12-30 |
| `prl-foot` | Rail load per foot | [California safety board, 2023](https://www.dir.ca.gov/oshsb/documents/Walking-Working-Surfaces-Feb-2023-AC-minutes.pdf) | "from 20 to 50 pounds per linear foot with some exceptions" | 2026-12-30 | 2027-12-30 |
| `prl-creep` | No glued anchors for steady pull | [Michigan DOT](https://www.michigan.gov/mdot/-/media/Project/Websites/MDOT/Programs/Bridges-and-Structures/Structure-Construction/Field-Manual-for-Concrete-Anchoring.pdf) | "a moratorium on adhesive anchors placed in sustained tensile applications due to the possibility of creep failure" | 2026-12-30 | 2027-12-30 |
| `prl-flat` | Sling angle | [FHWA-NHI-15-044, 3.3](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "minimum angle from the horizontal, typically specified as 60 degrees" | 2026-12-30 | 2028-12-30 |
| `prl-rack` | New layout, new safe load | [WorkSafe Victoria](https://www.worksafe.vic.gov.au/pallet-racking-operation-and-maintenance) | "Changes to the racking configuration alters the safe working loads." | 2026-12-30 | 2027-12-30 |
| `prl-rerate` | Who rerates a crane | [29 CFR 1910.179](https://www.law.cornell.edu/cfr/text/29/1910.179) | "checked thoroughly for the new rated load by a qualified engineer or the equipment manufacturer" | 2026-12-30 | 2027-12-30 |
| `prl-lifter` | BTH-1 for lifters | [FHWA-NHI-15-044, 3.3.5](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "The design of lifting beams and spreader beams should be in accordance with" | 2026-12-30 | 2027-12-30 |
| `prl-lifeline` | Lifeline design | [29 CFR 1910.140](https://www.law.cornell.edu/cfr/text/29/1910.140) | "Is designed, installed, and used under the supervision of a qualified person" | 2026-12-30 | 2027-12-30 |
| `prl-half` | Direct chain: half | [49 CFR 393.106(d)](https://www.law.cornell.edu/cfr/text/49/393.106) | "One-half the working load limit of each tiedown that goes from an anchor point on the vehicle to an anchor point" | 2026-12-30 | 2027-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules on Cornell's site | Edges, stairs, cranes, lifelines, cargo | Public domain text |
| Defense Department and highway documents | Wind, floors, lifting | US government work |
| Two states' highway departments, ICC-ES, two safety regulators | Anchors, rails, racks | Quoted briefly |

BTH-1, B30.20, MH16.1, ASCE 7 and the concrete code weren't read. Breakout and 0.65 are as
Wisconsin's report prints them, the edge cut as a University of Texas thesis does (Mouras, 2008),
0.6 of dead weight as NIST TN 2214 does. The 1.67 on posts is from memory. No licensed or academic
expert has reviewed this.
