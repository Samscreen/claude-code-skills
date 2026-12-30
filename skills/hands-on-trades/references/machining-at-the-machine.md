# Machining at the machine

Read this for running a drill press, mill or lathe: holding and lining up the work, speeds fixed by
sound and chip, drilling, tapping, offsets, G-code and how controls differ, proving a program, and
what to do after a crash.

`everyday-process-settings` holds starting speeds and feeds by metal; `plate-cutting-and-machining`
wear plate and part planning; `machine-safety` guards and lockout; `measuring-and-layout-by-hand`
the gauges; `machine-upkeep` service plans. It builds on `safe-work-by-task` and
`reading-shop-prints`.

## Rules

### The basics

- **No gloves, loose sleeves, rings, lanyards or loose hair near a turning spindle** (fact
  `mam-gloves`). Shop rule: no federal section says it in those words. Gloves for sharp stock and
  tools **with the spindle stopped**.
- **The chuck key never leaves your hand while it's in the chuck.** Left in, it's thrown.
- **Stop the spindle before you measure, clear chips, reach in or wipe.** Brush or hook for chips,
  never a hand or a rag.
- **Eyes covered, with side shields.** Law: 1910.133(a). **Guards on, door shut.** Law: the cutting
  point must be guarded, 1910.212(a)(3)(ii) (fact `mg-212`). Never defeat a door switch.
- **Air under 30 psi to clean, with chip guarding and eye protection.** Law: 1910.242(b) (fact
  `mam-air`). Never at skin.
- **Bar out the back of a lathe kills.** A stainless bar stuck out 3 ft unsupported, bent and hit
  the machinist (fact `mam-bar`). Cut it to stay inside the spindle, or use a proper bar feeder. No
  speed makes a bare overhang safe.
- **Setup inside the machine, or clearing a jam, brings in lockout:** 1910.147 names both (fact
  `mam-unjam`). Small routine tool changes may not need it, with other protection that works (fact
  `mg-minor`). Ask which. Not trained on lockout? Don't reach in.
- **Hit stop, then get the lead:** crash, smoke, a new noise, a part that moved, coolant gone.
  **Feed hold isn't stop:** the spindle keeps turning.

### What to measure first

| Before the cut | With | Good |
|---|---|---|
| Vise jaw, end to end | Indicator in the spindle | 0.0005 in over 6 in (fact `mam-vise`) |
| Head to table, swung 4 in out | Indicator in the spindle | 0.001 in side to side |
| Tool runout | Indicator on the shank | 0.001 in or less (habit) |
| Stickout, tool and work | Rule | As short as clears |

### Job 1: hold the work and line it up

1. **Wipe and stone** table, vise, parallels and part. One chip tilts everything.
2. **Vise:** bolt it loosely, run an indicator along the **solid** jaw, tap it true, tighten,
   recheck.
3. **Seat the part** on parallels, tighten once, tap it down until the parallels won't slide.
   Tightening again lifts it. Load every part against the same stop.
4. **Clamps:** bolt near the part, heel block a hair higher than the part.
5. **Lathe:** past **three diameters** of stickout, or under one diameter of grip, use the
   tailstock. Turn the chuck by hand to see that the jaws clear.
6. **Tram a mill head** (spindle square to the table), **before the vise goes on.** Power off,
   neutral, indicator 4 in out, about 0.020 in of preload. Read left and right. **Ease the head
   bolts only until it moves: loose, it falls.** No adjusting screw? Someone holds it. **Move the
   tilt half the difference**, tighten, recheck. Then front to back: both readings move the same way
   there, so creep up on it.
7. **Find an edge:** finder at its marked speed, creep in until the tip kicks sideways, lift clear,
   **move in by half the tip's diameter**, set zero. A 0.200 in tip moves 0.100. Do it twice.

- **Good:** the second reading matches. **Bad:** it moves after tightening: dirt or a loose jaw.

### Job 2: drill, ream, countersink and tap

1. **Clamp it, or stop it against the column's left side.** A grabbed part spins. Never hold it by
   hand.
2. **Punch, center drill, drill.** Peck deep holes to clear chips. **Ease off as it breaks
   through:** that's where it grabs.
3. **Ream** at half the drill's speed, never backward.
4. **Tap** with the right drill and oil, on a machine that reverses, near 15 ft/min in mild steel
   (habit; the tap maker wins): 1/4 in 240 rpm, 1/2 in 120, 1 in 60. Check a blind hole's depth
   first. By hand: `fitting-and-assembly`.

**A forming tap makes no chips and needs a bigger hole.** The cut-tap drill breaks it (fact
`mam-form`). Read the shank.

| Thread | Cut tap: size − pitch | Forming tap, 65% |
|---|---|---|
| 1/4-20 | 0.201 (#7) | 0.228 (#1) |
| 3/8-16 | 0.313 (5/16) | 0.347 (S) |
| 1/2-13 | 0.422 (27/64) | 0.466 |
| M6 × 1 | 5.0 mm | 5.55 mm |
| M10 × 1.5 | 8.5 mm | 9.3 mm |

The tap maker's chart wins.

### Job 3: set the speed, then listen

**rpm = 4 × feet a minute ÷ diameter in inches, or 318 × meters a minute ÷ mm** (tool on a mill,
work on a lathe). **Feed a minute = rpm × teeth × chip per tooth.** The tool's box wins. Change one
thing at a time.

| You notice | Likely | Do |
|---|---|---|
| Drill squeals | Dull | Stop, change it |
| Drill groans | Overloaded | Ease the feed |
| Hum with ripples: chatter | Something bends | Shorten, clamp, sharpen. Then **slower and feed more** on a mill; less depth on a lathe |
| Long strings (lathe) | Feed too light | Stop before clearing; feed up, use a chip breaker |
| Blue chips | Normal for carbide in steel, too hot for high-speed steel | Slow a steel tool |
| Lathe cuts a taper | Tailstock off, work bending | Two-collar test cut |

**Manual mill, slack screws:** feed against the cutter's turn. Climbing can yank the part in.

### Job 4: turn, square and grind

1. **Lathe:** face, then rough leaving about 1/32 in on diameter, stop, measure, take two equal
   finish cuts. **A 0.010 in cut takes 0.020 off the diameter.** Check which way your dial counts.
2. **Bore** with the shortest, fattest bar.
3. **Thread:** slowest speed, back out before the shoulder. Inch thread on an inch lathe: same dial
   mark every pass. **Metric on inch, or inch on metric: never open the half nut** (fact
   `mam-metric`). Back the tool out, stop, reverse to return. **A screw-on chuck can spin off in
   reverse:** lock it on, or turn it back by hand, power off.
4. **Square a block:** widest face first. That face to the solid jaw with a round bar at the loose
   jaw, cut two, flip, cut three. Deburr between every cut.
5. **Surface grinder:** ring-test the wheel and check its speed against the spindle before mounting.
   Law: 1910.215(d)(1) (fact `mam-ring`). Guard on, run it a minute with nobody in line, dress it.
   Block the part in, **tug it to prove the magnet holds** (not aluminum, brass or most stainless),
   take tenths.

### Job 5: offsets, code and proving a program

**Work offset:** where the part is. **Tool offset:** how long each tool is. **Wear offset:** small
trims, only as told, written down.

**Lathe wear in diameter mode: add target minus measured to the number already there.** Shaft or
bore at 1.003 for 1.000: **−0.003**. Bore at 0.997: **+0.003**. A bore at 1.003 is already scrap or
rework; the −0.003 saves the next. Prove the sign on your control.

**The same letters mean different things on different controls. The machine's own manual decides.**
This is Fanuc-style **mill** code, as most Fanuc and Haas mills read it. Rows with no fact named are
shop knowledge.

| Code | On a Fanuc-style mill | Changes |
|---|---|---|
| G0, G1 | Rapid, feed | G0 may not go straight |
| G20, G21 | Inch, mm | Siemens, Heidenhain: G70, G71. **On most Fanuc and Haas lathes those two cut: they're cycles** |
| G90, G91 | From zero, from here | **Fanuc and Haas lathes: G90 is a turning cycle** (fact `mam-g90`); X, Z are from zero, U, W from here |
| G54 to G59 | Which part zero | Heidenhain uses presets. Siemens: G58, G59 can be shifts |
| G43 H5 | Use tool 5's length; H must match T | **Some move Z the moment they read it;** LinuxCNC doesn't (fact `mam-g43`). X and Y first, then G43 with a Z well above every clamp. Siemens, Heidenhain: the tool call does it. **Lathes: T0505, and the turret swings at once: get clear first** |
| G40, G49, G80 | Cancel. Start each tool with these and G90, up high | **Most Fanuc and Haas lathes: `G18 G40 G80 G97 G99`, never G90.** Siemens, Heidenhain: look it up |
| G96, G97 | Surface speed, fixed rpm | **Top rpm first, under the chuck's mark, or it races near center:** G50 S on Fanuc-style lathes, LIMS on Siemens. **G97 for any drill, tap or thread** |
| F | Per minute | Most Fanuc and Haas lathes: G99 per turn, G98 per minute. **10 a minute read as 10 a turn is a crash.** On a mill they're drill return heights |
| M0, M1 | Stop, optional stop | **May leave the spindle turning.** M1 needs its switch on |
| M3 to M9, M30 | M3, M4 spindle on, reverse; M5 off; M6 tool change; M8, M9 coolant on, off; M30 end | |

**Retract that can't pass through part zero:** `G91 G28 Z0`, then `G90` on the next line. **Never
`G28 Z0` with G90 on:** G28 goes first to the point you name, so it rapids down to the part's Z0,
then home (fact `mam-g28`). **Lathe: a turning tool goes out in X, then Z. A boring bar or drill
comes out of the hole in Z first,** then X. Fanuc-style: `G28 U0`, `G28 W0`, no G90 or G91.
LinuxCNC's G28 goes to a stored point. Siemens, Heidenhain: look it up.

**Prove it, one tool at a time:**

1. Setup sheet against the machine: program and revision, tools in their pockets, stickout, clamps
   clear.
2. Run the graphics. **Before anything moves: single block on, optional stop on, rapid at 5%,** 25%
   at most (habit), **a hand on feed hold,** door shut. In a thread it stops late or not at all
   (fact `mam-hold`): know your emergency stop.
3. **Air first, set like that:** work zero **a known height above the part** (more than the deepest
   cut; on a lathe, away from the chuck). **Write the shift on the door, and take it out after.**
4. At each first approach, stop about 1 in above. **Does distance-to-go match the gap you see?** No?
   Stop: wrong offset.
5. Cut, stop at each M1, **spindle stopped before the door opens,** measure, trim. First piece
   checked by someone else, then save the program.

### Job 6: after a crash

1. **Anyone hurt? Emergency stop, then help first.**
2. **Nobody hurt? Hit the emergency stop anyway:** a jammed spindle may still be pushing. **Leave it
   alone. Get the lead.** No jog, no reset, no hands. From outside, write down tool, line, position.
3. **Lock it out before any hand goes in** (law: 1910.147, fact `mam-unjam`), by someone trained to.
   **Block a head or turret that could drop, hold up the part, then bleed air and hydraulics:**
   bleeding can drop a head or open a chuck. Try the start button. A wedged tool can spring.
4. **Backing out under power is for someone trained on that machine only:** locks off by whoever put
   them on, everyone clear, door shut, from outside the guard, smallest steps. Wedged hard? Call
   service.
5. **Then look, locked out:** tool, holder, pull stud, spindle taper, vise, clamps, hoses. Scrap
   what's marked.
6. **Then measure:** spindle runout, head tram, vise, home position, every offset used. Lathe: chuck
   runout, turret line, tailstock.
7. Warm it up slowly, door shut. Heat or a growl: lock and tag it, call service.
8. **Recheck parts made since the last good one,** then a full first piece.

### Sheet: tape to the machine

| Before the green button | OK |
|---|---|
| No gloves, sleeves up, glasses on, key out | |
| Work seated, tight; no bar out back | |
| Program and revision: ____ · Offset: ____ | |
| Tools match the sheet; H matches T | |
| Air-cut shift taken out | |
| Single block, optional stop, low rapid | |
| First piece: ____ measured, by: ____ | |

**The shop's own blanks:** top chuck rpm · longest stickout allowed · who edits programs and
offsets · parts per tool · who clears a machine after a crash.

### Worked examples

```python
from math import pi, sqrt

# 1. 1/2 in high-speed steel drill at 100 ft/min
assert 4 * 100 / 0.5 == 800 and round(12 * 100 / (pi * 0.5)) == 764

# 2. Whip speed, 1 in steel bar, 48 in out the back
E, w, L = 30e6, 0.2836 * pi / 4, 48         # psi, lb/in, in
I = pi / 64
beam = 60 * 1.8751**2 / (2 * pi) * sqrt(E * I * 386.1 / (w * L**4))
assert 730 < beam < 742 and abs(1.70e6 / L**2 / beam - 1) < 0.01    # short form: 1.70e6 d/L^2
```

## Mistakes

- Leaving G91 on, or the air-cut shift in.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Bar | Stock past the spindle, bare | `BLOCKER` | Cut it or use a feeder |
| Door | Switch defeated | `BLOCKER` | Restore it |
| Crash | Freed with no lockout | `BLOCKER` | Job 6 |

## Why

- **Air cut and single block.** Graphics are faster, but can't see a wrong offset. A proven repeat
  can skip the air cut, never the first approach.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mam-gloves` | Army's rule | [Army TC 9-524](https://archive.org/download/MManuals/UsArmyMachinistFundamentals-machineTools1996.pdf) | "Gloves should never be worn when operating machinery except when absolutely necessary" | 2026-12-30 | 2028-12-30 |
| `mam-air` | Cleaning air | [29 CFR 1910.242](https://www.ecfr.gov/current/title-29/section-1910.242) | "reduced to less than 30 p.s.i. and then only with effective chip guarding" | 2026-12-30 | 2027-12-30 |
| `mam-bar` | 2010 death | [Washington FACE](https://www.lni.wa.gov/safety-health/safety-research/files/2012/LatheStruckBySummary.pdf) | "extended past the spindle and out of the lathe and was unsupported" | 2026-12-30 | 2028-12-30 |
| `mam-vise` | Vise limit | [Intro to Machining 9.5](https://openwa.pressbooks.pub/intromachining1/chapter/wa9-5/) | "more than .0005 over the 6″ vise jaw" | 2026-12-30 | 2028-12-30 |
| `mam-form` | 1/4-20 forming tap | [Cutting Tool Engineering](https://www.ctemag.com/articles/know-what-youre-tapping) | "a No. 1 (0.228″-dia.)" | 2026-12-30 | 2027-12-30 |
| `mam-g43` | On LinuxCNC only | [LinuxCNC](https://linuxcnc.org/docs/html/gcode/g-code.html) | "G43 does not cause any motion" | 2026-12-30 | 2027-12-30 |
| `mam-g90` | A lathe's G90 | [Mach4 lathe](https://www.machsupport.com/wp-content/uploads/2014/05/Mach4%20Lathe%20GCode%20Manual.pdf) | "OD/ID Cutting Cycle" | 2026-12-30 | 2027-12-30 |
| `mam-g28` | `G28 Z0` dives | [Mach4 lathe](https://www.machsupport.com/wp-content/uploads/2014/05/Mach4%20Lathe%20GCode%20Manual.pdf) | "First the Z axis will plunge to the point Z0 then return to home" | 2026-12-30 | 2027-12-30 |
| `mam-hold` | Late in a thread | [Mach4 lathe](https://www.machsupport.com/wp-content/uploads/2014/05/Mach4%20Lathe%20GCode%20Manual.pdf) | "Feed hold will be delayed" | 2026-12-30 | 2027-12-30 |
| `mam-metric` | Half nut stays shut | [Army TC 9-524](https://archive.org/download/MManuals/UsArmyMachinistFundamentals-machineTools1996.pdf) | "Never disengage the lever until the metric thread is cut" | 2026-12-30 | 2028-12-30 |
| `mam-unjam` | Lockout covers it | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "lubrication, cleaning or unjamming of machines or equipment" | 2026-12-30 | 2027-12-30 |
| `mam-ring` | Ring test law | [29 CFR 1910.215](https://www.ecfr.gov/current/title-29/section-1910.215) | "all wheels shall be closely inspected and sounded by the user (ring test)" | 2026-12-30 | 2027-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules, US Army | Law, holding, sounds | US public domain |
| *Introduction to Machining*, SBCTC | Setup, tram, squaring | CC BY 4.0 |
| Washington FACE, LinuxCNC, Mach4, trade press | A death, code, taps | Facts only |

Not used: Fanuc, Haas, Siemens and Heidenhain manuals, or a builder's crash manual; some bar
automated reading. The crash order is shop practice built on the lockout law. No licensed or
academic expert in the field has reviewed this.
