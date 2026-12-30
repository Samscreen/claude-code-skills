# Fitting and assembly

Read this for doing the assembly: telling one bolt and thread from another, setting and using a
torque wrench, rivets and rivet nuts, press and shrink fits, broken bolts, tapping by hand, and
checking an assembly before it leaves.

`fasteners-and-finishes` holds which bolt, swap, torque, coating or locking method is right, and
when a bolt can be used again; `machine-design` how tight a fit should be, bearings and couplings;
`measuring-and-layout-by-hand` the gauges. It builds on `safe-work-by-task` and
`reading-shop-prints`.

## Rules

### The basics

- **Hold up the load before you loosen anything.** Crane, stands or blocks take the weight, the
  power is locked out and the pressure is bled. Law: the lockout is 29 CFR 1910.147. If you aren't
  trained for it, get someone who is.
- **Eye protection for every job.** Law where things fly: 1910.133(a). Gloves for sharp or hot
  parts: 1910.138(a). Take them off at a drill press (`machining-at-the-machine`).
- **Never find a hole with a finger.** Use a drift.
- **Count parts against the print's list first.** Report a short or damaged one.
- **Pull a wrench, don't push it,** feet set. No pipe on the handle.
- **Stop and get the lead** when a mark is missing, a thread binds, a part needs forcing, or the
  number isn't on the print.

### What to measure first

| Measure | With | It tells you |
|---|---|---|
| Bolt body or thread, across the outside | Caliper | Size: a hair under the name is normal |
| Thread spacing, bolt and nut | Pitch gauge held to the light | Half of it: do they pair? |
| Marks on the head and nut | Eye, wire brush | Strength, and who made it |
| Pin and hole, two places, two ways | Micrometer, bore gauge | Whether the fit is what the print says |

### Job 1: tell bolts apart

1. **Read the head.** Inch hex: no marks is low strength, **three lines is Grade 5, six is Grade 8**
   (fact `fit-grade`). A325 or A490 is a structural bolt: no swaps. Metric has numbers: **8.8 is
   near Grade 5, 10.9 near Grade 8.** A socket-head screw may be unmarked yet harder: go by its
   box.
2. **Look for the maker's mark.** A grade mark with no maker's mark is a warning sign of a fake
   (fact `fit-suspect`). Set it aside and tell the lead.
3. **Gauge both, bolt and nut, two ways.** Lay the pitch gauge in the threads: the right leaf shows
   no light. Then caliper the bolt's outside and the nut's hole. **You need both:** 10-32 and M5,
   1/2-20 and M12 × 1.25, 3/4-10 and M20 pitches are under 2% apart, so either leaf looks right. A
   3/4-10 nut's hole is 16.3 to 16.8 mm, an M20's 17.3 to 17.7. Small nuts: a thread plug gauge, or
   scrap.
4. **Only then start it by hand,** never with a wrench or an impact (fact `fit-start`).

**Gauges are the test, never the feel.** A wrong nut that binds warns you (5/16-18 in M8, by the
second turn). One that runs on loosely feels right and holds little. Trained hands put M36 nuts on
M33 bolts, noticed nothing, and the joint failed (fact `fit-spun`). My sums, over the usual thread
limits, in a full nut of 5 to 9 threads. **A pair not listed isn't cleared:**

| Bolt | In this nut | Turns before it binds | Thread depth touching |
|---|---|---|---|
| 10-32 | M5 × 0.8 | 17 or more: **runs through** | 37 to 77% |
| 3/4-10 | M20 × 2.5 | 14 or more: **runs through** | 35 to 63% |
| M18 × 2.5 | 3/4-10 | 15 or more: **runs through** | 29 to 60% |
| 7/16-14 | M12 × 1.75 | 8 or more: **runs through** | 19 to 51% |
| M12 × 1.25 | 1/2-20 | 20 or more: **runs through** | 11 to 47% |
| 3/8-16 | M10 × 1.5 | 3 to 6: **a loose pair runs through** | 35 to 69% |

- **Good:** both gauges agree on both parts. **Bad:** either is off. Scrap the odd one, then check
  the bin and any joint made from it.

### Job 2: torque a joint

1. **Check the wrench.** Calibration date in, no drop since: once a year at least, and right after
   any drop (fact `fit-wrench`). The target sits in its middle range. Most are checked clockwise
   only.
2. **Get the number and its condition:** dry, oiled or anti-seize. **Oil on a "dry" number
   overtightens.** New setting = dry number × new K ÷ dry K. K, the friction number, is on the
   product's own sheet, never a guess (fact `fit-k`): 75 at a dry K of 0.20 becomes 56 at 0.15. The
   lead approves it. Tension scatters even at a perfect torque (fact `fin-preload`).
3. **Clean, straight threads; washer under the part that turns.** Turn the nut where you can.
4. **All bolts in by hand, then snug,** so the faces touch. Bolts don't pull a bent flange flat:
   shim or fix it.
5. **Go across, not around.** Six-bolt circle: 1, 4, 2, 5, 3, 6. Rows: middle outward. **Three
   passes, about 30%, 70%, 100%** (habit; the maker's sheet wins). Then go around at 100% until no
   nut moves, because each bolt you tighten slackens its neighbor.
6. **One smooth pull, hand on the grip, stop at the click.** Jerked it, or pulled on past the click?
   Loosen that one and do it again. A click on a tight nut in the last round is right.
7. **Paint a line** over nut and part. It shows turning later, not tightness.
8. **Wind a click wrench down to its lowest mark, no lower,** and case it (habit). Some manuals say
   zero: the wrench's own sheet wins.

- **Good:** the last round moves nothing. **Bad:** a bolt keeps turning with no more pull. It's
  stretching or stripping: stop, replace bolt and nut.
- **A click on a finished bolt never proves "not too much."**
- **A crowfoot or adapter in line with the wrench** adds length: set T × L ÷ (L + E), with L grip
  center to square drive and E the added reach. At 90° to the wrench, leave the setting alone.

### Job 3: rivets and rivet nuts

1. **Clamp the sheets and measure the stack.** Pick a rivet whose grip range holds it.
2. **Drill the size on the rivet maker's sheet,** not the rivet's own size. An oversize hole costs
   strength. Center it two rivet diameters or more from an edge.
3. **Deburr both sides.** Chips between sheets hold them apart.
4. **Big head on the thin or soft side.** Push the tool square and tight, then squeeze. Eyes: the
   stem snaps off. Bin the stems.
5. **Rivet nut:** thread it fully on the mandrel, seat the flange, squeeze to the set stroke,
   unwind. Set the stroke on scrap first: too little and it spins, too much strips it.
6. **Check:** head flat, no gap, no spin. Bad one? Drill the head only and punch it out. A bigger
   size needs the engineer's yes.

### Job 4: dowels, keys, shims, press and shrink fits

1. **Measure pin and hole first.** Chamfer, clean. Oil a press fit; **leave a shrink fit dry.**
2. **Dowels place, bolts clamp.** Dowels go in first and bolts are tightened after. A dowel in a
   blind hole needs an air path (a flat or a vent), or oil under it splits the part.
3. **Key:** snug on the sides, a gap on top, burrs off. Set screw on the key or a flat, not the bare
   shaft.
4. **Shims:** clean, full under the foot, few and thick. **A frame out of true:** pull it with
   clamps or a braced jack, then measure it let go.
5. **Press:** find hidden pins, setscrews and rings, support close to the bore, line it up, guard in
   place, stand aside. **A bearing: push and support only the tight ring,** the inner one on a
   shaft, never through the balls or a seal. **Watch the gauge: you can't feel the force** (fact
   `fit-press`). If it stops or jumps, release and look. **Never press a cracked part.** A hardened
   one can shatter: face shield on, brass between it and the ram.
6. **Shrink:** heat the outer part evenly (torch: job 5's permit and vent rules), check with a
   temperature stick, drop it on in one move, hold it to the shoulder till it grips. **Look up the
   limit first:** heat softens hardened parts, cooks grease and ruins sealed bearings.

**Heat for steel:** rise in °F = (tightness + slip room) ÷ (0.0000065 × bore), in inches. In °C with
mm, use 0.0000117. **Add the shop's temperature: that sum is what the stick must read,** if the
part's limit allows it.

### Job 5: get a stuck or broken bolt out

1. **Find out why it broke and what it holds.** Support, lock out, bleed.
2. **Soak it for hours or overnight.** Tap the head, then work it both ways.
3. **Heat is the next step, with a hot-work permit** (`safe-work-by-task`). **Law: a used drum or
   tank is cleaned first, and every hollow space vented** (1910.252(a)(3), fact `fit-vent`). A
   sealed tube can burst. Wipe the oil off, **never with a chlorinated cleaner:** a flame or arc can
   turn it into phosgene, a poison gas (fact `fit-phosgene`). Read the can. Zinc and old paint give
   off fume. Blue threadlocker comes loose with hand tools; red needs heat, by its own sheet.
4. **Stub showing:** locking pliers, two nuts jammed together, or a qualified welder adds a nut.
5. **Broken flush:** file it flat, punch dead center, drill a pilot, then a left-hand drill, which
   may spin it out. An extractor next, by hand, gently. **A snapped extractor is harder than your
   drill.** If it won't move, stop.
6. **Last:** drill dead center to a bit under tap-drill size and pick the threads out. Chase, then
   try a new bolt by hand. Hole gone oval? Ask about a thread insert.

### Job 6: tap a hole by hand

1. **Drill the right size, square and deep:** size minus pitch for a cut tap (M10 × 1.5: 8.5 mm;
   3/8-16: 5/16 in). **No flutes? It's a forming tap, and that hole breaks it:**
   `machining-at-the-machine`. A blind hole goes deeper than the thread by the tap's lead, plus chip
   room.
2. **Chamfer the hole.** Start with a taper or plug tap and a guide block. Check it's square at two
   turns, from two sides.
3. **Oil. Half a turn in, back until the chip snaps** (fact `fit-tap`). Blind: pull it and clear
   chips often.
4. **Springy means stop.** The tap is winding up. Back out, clear, oil. Never lean on one handle.
5. **Broken tap:** soak it, use a tap extractor's fingers, or send it to be burned out. Don't drill
   it.

### Prove it before it leaves

**A part left over is a part missing.** Turn or slide everything by hand through its full travel,
power locked off. Guards go on before power. Have someone else do the sheet.

| Print and copy: assembly check | OK | By |
|---|---|---|
| Right parts, right way round: left, right, top, bottom | | |
| Bolts and nuts gauged as pairs, right grade, end flush with the nut or past it | | |
| Torqued and painted; wrench number: ____ | | |
| Rivets tight, no gap; keys, pins and cotters in | | |
| Moves freely by hand; clearances measured: ____ | | |
| Greased, holes capped, tools and rags counted out | | |
| Guards and labels on; shipping braces on | | |
| Anything not done, written on the tag | | |

**The shop's own blanks:** torque table and its lubricant · wrench numbers and due dates · press
limit · who signs a hot-work permit · who can approve a bolt swap.

### When it fails in the field

| You see | Likely cause | Check |
|---|---|---|
| Paint lines moved | Slipping joint, too little clamp | Faces clean and flat? Torque? |
| Lines straight, bolts loose | Paint or gasket crushed | Retorque; does it fall again? |
| Bolt snapped at the first thread, flat face | Fatigue from a loose joint | Beach marks; its neighbors |
| Bolt necked or twisted off | Too much torque, often oiled | What was on the threads |
| Threads pulled out | Wrong nut, or too few threads | Both gauges, both parts |

### Worked examples

```python
from math import isclose, tan, radians

# 1. 80 lb-ft wanted, 15 in wrench, 3 in crowfoot in line
setting = 80 * 15 / (15 + 3)
pull = setting / (15 / 12)                    # lb at the grip
assert round(setting, 1) == 66.7 and isclose(pull * 18 / 12, 80)

# 2. Steel ring, 3 in bore, 0.003 in tight, 0.002 in slip room, shop at 70 F
rise = (0.003 + 0.002) / (6.5e-6 * 3)
assert round(rise) == 256 and round(70 + rise) == 326
assert isclose(3 * (1 + 6.5e-6 * rise), 3.005)

# 3. Turns before a wrong bolt binds: side play / pitch difference (mm). d2, D2: pitch diameters,
# 3/4-10 class 2A in M20 x 2.5 class 6H
def turns(d2, pb, D2, pn):
    return (D2 - d2) * tan(radians(30)) / abs(pb - pn)
tight, loose = turns(17.354, 2.54, 18.376, 2.5), turns(17.205, 2.54, 18.607, 2.5)
assert 14 < tight < loose < 21 and tight > 18 / 2.5       # an 18 mm nut has 7 threads
```

**Second check:** 1 and 2 are worked backward. 3 is arithmetic, not tried on real nuts.

## Mistakes

- Setting the heat stick to the rise alone.
- Reusing cotters or worn locknuts.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Loads held | Bolts loosened under weight or pressure | `BLOCKER` | Support, lock out, bleed |
| Heat | No vent or permit | `BLOCKER` | Stop; vent, permit |
| Torque | Number with no lubricant named | `GAP` | Add it to the table |

## Why

- **A final round at full torque.** Each bolt relaxes the ones before it. Once around is only for
  covers that carry nothing.
- **Gauge both parts, every odd bolt,** in a one-system shop too: M36 on M33 is all metric, and
  7/16-14 runs through a 1/2-13 nut.
- **Soak, then heat, then drill.** Drilling first is quicker but can ruin the hole.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fit-grade` | Grade 8 head | [Missouri S&T](https://web.mst.edu/jthomas/classes/2211/lessons/fasteners/introduction/index.html) | "six equally spaced lines" | 2026-12-30 | 2028-12-30 |
| `fit-suspect` | Sign of a fake | [DOE handbook 1221](https://www.energy.gov/documents/doe-hdbk-1221-2024pdf) | "Fastener is missing a manufacturer or grade mark" | 2026-12-30 | 2027-12-30 |
| `fit-start` | Start by hand | [Intro to Machining](https://openwa.pressbooks.pub/intromachining1/chapter/wa5-9/) | "Never start a fastener with a wrench or powered drive" | 2026-12-30 | 2028-12-30 |
| `fit-wrench` | When to calibrate | [FAA AC 43.13-1B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43.13-1B_w-chg1.pdf) | "at least once a year, or immediately after it has been abused or dropped" | 2026-12-30 | 2027-12-30 |
| `fit-press` | Watch the gauge | [Navy Machinery Repairman](https://archive.org/details/machinery-repairman_20200118) | "You cannot determine the pressure exerted by" | 2026-12-30 | 2028-12-30 |
| `fit-k` | Don't guess K | [NASA RP-1228](https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf) | "this value should not be used blindly" | 2026-12-30 | 2028-12-30 |
| `fit-spun` | Wrong nuts went on | [CIF alert](https://cif.ie/safety/failure-of-nut-and-bolt-connection/) | "the bolt type was M33, whereas the nuts fitted were type M36" | 2026-12-30 | 2027-12-30 |
| `fit-phosgene` | Solvent and heat | [MSHA HH-18](https://www.msha.gov/sites/default/files/Alerts%20and%20Hazards/HH%20Cards/HH-18%20Welding%20Hazards.pdf) | "hazardous concentrations of phosgene and hydrogen chloride" | 2026-12-30 | 2027-12-30 |
| `fit-vent` | Law on hollow parts | [29 CFR 1910.252](https://www.ecfr.gov/current/title-29/section-1910.252) | "shall be vented to permit the escape of air or gases before preheating, cutting or welding" | 2026-12-30 | 2027-12-30 |
| `fit-tap` | Break the chip | [Intro to Machining](https://openwa.pressbooks.pub/intromachining1/chapter/wa5-9/) | "stop after every half turn of the tap handle and break the chips free" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules, FAA, NASA, DOE, MSHA, Navy | Law, torque, marks, presses | US public domain |
| *Introduction to Machining*, SBCTC | Threads, tapping | CC BY 4.0 |
| Missouri S&T, CIF | Marks, a failed joint | Facts only |

Not read: the bolting and thread standards that are sold, and rivet, threadlocker and press makers'
sheets. Steps with no source named are shop practice. No licensed or academic expert in
the field has reviewed this.
