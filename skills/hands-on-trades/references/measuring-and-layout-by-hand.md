# Measuring and layout by hand

Read this for reading a tape, caliper or micrometer, fractions to decimals or mm, squaring a frame,
laying out holes, gauging threads, checking runout, and writing a reading others can trust.

`shop-quality` holds calibration and who decides on a bad part;
`precision-measurement-and-flaw-detection` heat, error budgets and cracks; `reading-shop-prints`
callouts; `fitting-and-assembly` bolts. It builds on `algebra-geometry-and-trigonometry`.

## Rules

### The basics

- **Stop it before you measure it.** A machinist who reached over a running lathe was caught by the
  sleeve and killed (fact `hml-sleeve`). The Army's manual says never measure turning work (fact
  `hml-turning`). Law: moving parts must be guarded (29 CFR 1910.212(a)(1)), and servicing, or
  reaching past a guard or into the point of operation, brings in lockout (1910.147(a)(2)). No lock,
  or not trained? Get the lead.
- **A steel tape or rule conducts.** Keep it off live parts. Law: 1910.333(c)(6).
- **Never reach under a hung or propped part.** Set it down first.
- **A tool reads right only when it's clean, zeroed and square to the part.**

### Which tool

Shop habit. The print's tolerance decides, and the gauge's own certificate wins.

| Tool | Use it when the tolerance is | Watch for |
|---|---|---|
| Tape | ±1/16 in to 6 ft, ±1/8 in to 30 ft | Bent hook, sag, the burned inch |
| Steel rule | ±1/32 in | Worn end; looking from the side |
| Caliper | ±0.010 in (0.25 mm); ±0.005 is marginal | Tilt; small holes read small |
| Micrometer | ±0.001 to ±0.002 in (0.03 to 0.05 mm) | Wrong turn count; squeezing |
| Dial indicator | Runout, square | Loose base; reading half |

### Job 1: read a tape, and do the fractions

1. **Check the hook.** It slides by its own thickness on purpose, so hooking and butting both start
   at zero (fact `hml-hook`). Don't tighten its rivets. Hook a good steel rule, then butt both to a
   wall. If 12 doesn't read 12 both ways, tag the tape.
2. **Does this inch have 16 spaces, or 32?** Some tapes have 32 near the hook. Start at the last
   whole inch and **count every mark, long and short.** Of 16, the thirteenth is 13/16. Of 32, the
   fifth is 5/32. **Quicker, with 16 only:** 1/4 is 4, 1/2 is 8, 3/4 is 12. One mark past 3/4 is
   **13/16**, one before 1/2 is **7/16**, one past 1/4 is **5/16**. **Halfway between 16ths is a
   32nd:** between 2 and 3 is 5/32. For 64ths, such as 7/64, use a caliper.

```text
1 . : . | . : . H . : . | . : . 2     H 1/2   | 1/4   : 1/8   . 1/16
                          ^ 13/16
```

3. **Pull it straight and square to the edge,** and look straight down.
4. **Burn an inch when the hook is doubtful:** hold the 1 in mark on the edge. **Measuring, subtract
   1. Marking, add 1.** 47-3/8 at the edge is a 46-3/8 part. Metric: burn 100 mm. Write only the
   true size.
5. **Fractions: same bottom number first.** 23-5/8 − 7-13/16: 5/8 is 10/16, too small, so borrow an
   inch: 22-26/16 − 7-13/16 = **15-13/16**.
6. **To a decimal, top ÷ bottom:** 13 ÷ 16 = 0.8125. **To millimeters, inches × 25.4,** exact (fact
   `hml-inch`): 15.8125 × 25.4 = 401.6. **Back:** 350 ÷ 25.4 = 13.780, and 0.780 × 32 is 25, so
   13-25/32.

- **Good:** a second person gets the same. **Bad:** 1 in off is the burn, 1/16 the hook.
- **How good is a tape?** Inspectors allow 1/32 in of error to 6 ft and 1/16 in to 30 ft (fact
  `hml-tape`). So past 6 ft a tape can't prove ±1/16 in.

### Job 2: caliper and micrometer

1. **Take off the burr, wipe the part, let it cool.** Ten inches of steel 100 °F **hotter than the
   room** reads 0.006 in long. Close the jaws on clean paper and pull it out.
2. **Close it and look for zero.** On a digital, check **in or mm**, and that **INC** isn't lit: INC
   means someone set a false zero. **Don't press ZERO to hide a bad one** (fact `hml-zero`). A 1 to
   2 in micrometer must read 1.000 on its bar. **Still off after a second wipe? Tag it and get
   another.** No other? Closed, or on its bar, it reads 0.002 high: take 0.002 off every reading.
   0.002 low: add it.
3. **Close it gently and rock it a hair** until it sits flat. Use the micrometer's ratchet or
   friction thimble.
4. **Read it in place,** three times, turning a round part between readings.
5. **Put away** wiped, in its case, micrometer faces a little open.

| Reading | Add up | Example |
|---|---|---|
| Inch vernier caliper | Bar to the last 0.025 + the slide's matching line | 2.350 + 0.018 = **2.368** |
| Dial caliper | Bar to the last 0.1 + the dial | 2.3 + 0.068 = **2.368** |
| Metric vernier, 0.02 mm | Whole mm + matching line × 0.02. Count lines: a printed 3 is line 15, 0.3 mm | 32 + 18 × 0.02 = **32.36 mm** |
| Inch micrometer | Number × 0.1 + lines × 0.025 + thimble. On a 1 to 2 in, add 1 | 0.2 + 0.075 + 0.014 = **0.289** |
| Same, with vernier | Add matching line × 0.0001 | 0.289 + 0.0003 = **0.2893** |
| Metric micrometer | Whole mm + 0.5 if the half line shows + thimble × 0.01 | 5 + 0.5 + 0.28 = **5.78 mm** |

```text
VERNIER 2.368: read the bar at the slide's 0, not its end
bar    2.3      2.325     2.350     2.375     2.4
        |         |         |         |         |
slide                              0 . . . . . . . 18 . . 25
              just past 2.350 -----^               ^ meets a bar line: + 0.018

MICROMETER 0.289
 0       1       2      [ 15      [ is the thimble's edge
 | | | | | | | | | | | |[
------------------------[-14      meets the long line: + 0.014
                        [ 13      2, then 3 lines: 0.275
```

- **Bad:** off by 0.025 in or 0.5 mm: a miscounted turn. Check with a caliper.
- **Holes.** Rock for the **largest** reading. Jaws 0.045 in off center turn a 0.504 hole into
  0.496, and jaw thickness adds error in small holes (fact `hml-inside`). Try pins.
- **Telescoping gauge:** lock it tilted, pull it through center **once** (fact `hml-tele`), then
  measure it. **Small-hole gauge,** under 1/2 in: open the ball until it barely drags, and measure
  the ball.

### Job 3: square a frame, read an angle

1. **Measure all four sides first.** Equal diagonals prove square only if opposite sides match. Ends
   of 47-1/2 and 48-1/2 on a 72 in run give the same diagonals as a true 48 × 72: 86-17/32.
2. **Then both diagonals,** same tape, same pull.
3. **Push the long diagonal's corners together** until they match. How far out? Lean = (long² −
   short²) ÷ (4 × the side it leans along). At 86-5/8 and 86-3/8 that's 0.15 in over 48, and both
   should end near 86-1/2.
4. **Check twist:** strings corner to corner should barely touch where they cross.
5. **Tack, measure, weld, let it cool, measure again.** Welding pulls.

- **Good:** sides match, and diagonals agree within the print's limit. No number? Ask. **Bad:** they
  drift after tacking. Cut the tacks holding it out, pull it back, tack again.
- **No second corner?** Mark 3 and 4 ft along the legs. Square is 5 ft across.
- **Test a square:** scribe, flip it, scribe again. The gap is twice its error.
- **Protractor:** ask which angle the print wants. A flat bar bent 60° **measures 120°** inside.

### Job 4: lay out holes from a baseline

1. **Eye protection on** for punching and scribing. Law where bits can fly: 1910.133(a). Grind off a
   mushroomed punch head first.
2. **Deburr, degrease, dye.** Pick two finished edges, or scribe a baseline and one square to it.
3. **Measure every hole from those same edges,** never hole to hole.
4. **Scribe once.** Light prick punch at the cross, look, fix, **then** the center punch.
5. **Bolt circle: draw the circle first.** Scribe two center lines, prick where they cross, and
   swing the circle at **half** its diameter. Mark hole 1 on the line. If the print has the holes
   straddle it, set the dividers by the **half step** row, step off once, and start there. Never use
   half the setting.
6. **Set dividers to circle diameter × the factor below** and step round lightly. The last step must
   land on the first. Then punch.
7. **Check neighbor to neighbor, all the way round, last to first. Every gap must be the same** and
   match the setting. Outside to outside, less one hole, is center to center. Don't check straight
   across: with 3 or 5 holes, none sits opposite another. **Then check two holes from the edges:**
   a turned circle still has equal gaps.

| Holes | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| Factor | 0.8660 | 0.7071 | 0.5878 | 0.5000 | 0.3827 | 0.3090 | 0.2588 |
| Half step | 0.5000 | 0.3827 | 0.3090 | 0.2588 | 0.1951 | 0.1564 | 0.1305 |

Setting dividers to the radius works for **six holes only**. For real accuracy use **X = radius ×
sin(turn), Y = radius × cos(turn)**, from the top and **from the circle's center**. Turn is 360° ÷
holes, times 0, 1, 2 and on. Gaps on a 10 in circle:

```python
import math

for n, gap in ((3, 8.660), (5, 5.878), (8, 3.827)):
    turn = [2 * math.pi * k / n for k in range(n)]
    hole = [(5 * math.sin(t), 5 * math.cos(t)) for t in turn]
    gaps = [math.dist(hole[k - 1], hole[k]) for k in range(n)]
    assert all(round(g, 3) == gap for g in gaps)
```

Keep marks off bends, wear plate and spring wire: cracks can start there.

### Job 5: threads, and go and no-go

1. **Measure across the threads, then lay pitch gauge leaves in** until no light shows. Do both:
   5/16-18 measures 0.3125 in and M8 × 1.25 measures 0.315, but ten threads run 0.556 in and 0.492.
2. **Clean the hole and the gauge. Never force one.**
3. **Go must run the full thread, freely.**
4. **No-go may start, then must drag. Stop there.** **Inch:** a clear drag by the third turn passes
   (fact `hml-nogo`). **Metric:** we found no open source for the limit. Drags within two turns:
   pass. Otherwise hold the part and ask. Thin or soft parts, or few threads, get less. The print or
   customer's rule wins.
5. **Plain hole:** the go pin is the smallest size and must drop in, and the no-go must not. On a
   shaft, go is the largest.

- **Bad:** go won't enter: chips, burr, worn tap. No-go runs in: oversize. Hold the lot back to the
  last good check.

### Job 6: dial indicator and runout

1. **Lock it out. Turn it by hand,** never under power with a hand near it.
2. **Rest the part on the surfaces the print names.** Mind your fingers: the magnet base snaps down.
3. **Plunger type: square to the surface. Lever type: arm nearly flat along it,** or it reads high.
   Press in part of a turn, set zero, tap the arm. It should return to zero.
4. **One slow full turn. Read highest to lowest.** That whole swing is the runout.
5. **Compare the whole swing with the print.** 0.012 in fails 0.010. Half of it is only how far off
   center a round, straight part runs.

- **Square:** clamp the named face to an angle plate, sweep the other. **Parallel:** set it on a
  surface plate, sweep the top. **Flat:** first level three far-apart points on jacks until they
  read alike, then sweep. Otherwise a tapered part fails.
- **V-block:** holds rounds for layout. For roundness use a micrometer too: an oval shows at half
  size in a 90° V, and a three-lobed part reads round on the micrometer.
### Other gauges

- **Radius leaves:** no light under them. **Fillet weld gauge:** seat it on both plates. The weld
  must reach the leaf's mark on each leg, and a hollow face must touch the throat point.
- **Film gauge:** zero it on the same bare steel.
- **Rockwell hardness:** flat, clean, nothing stacked. Keep dents three dent-widths apart (fact
  `hml-rock`) and two and a half from an edge.

### Write it down

**Part and piece number, print revision, what you measured, the number with units, the tool's ID,
your name, date and time.** Write 0.504, not "OK". Out of tolerance? Write that too, tag it, get the
lead. Fix a slip with one line and your initials. Never fill in a check you didn't do. Look for
burrs, scratches, twist, wrong hand.

### What only your shop can fill in

Which gauges may accept parts; where standards are kept; no-go turns by customer; how many places to
record; who tags and who releases; whether layout may be punched.

### Sheet for the bench

| 16ths | Inch | mm | 16ths | Inch | mm |
|---|---|---|---|---|---|
| 1 | 0.0625 | 1.59 | 9 | 0.5625 | 14.29 |
| 2 (1/8) | 0.1250 | 3.18 | 10 (5/8) | 0.6250 | 15.88 |
| 3 | 0.1875 | 4.76 | 11 | 0.6875 | 17.46 |
| 4 (1/4) | 0.2500 | 6.35 | 12 (3/4) | 0.7500 | 19.05 |
| 5 | 0.3125 | 7.94 | 13 | 0.8125 | 20.64 |
| 6 (3/8) | 0.3750 | 9.53 | 14 (7/8) | 0.8750 | 22.23 |
| 7 | 0.4375 | 11.11 | 15 | 0.9375 | 23.81 |
| 8 (1/2) | 0.5000 | 12.70 | 1/32 | 0.0313 | 0.79 |

## Mistakes

- **Rounding toward the pass.** 46.32 is over a 46.31 limit.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Measuring in motion | Hands or gauge at a moving part | `BLOCKER` | Stop, lock, then measure |
| Bad zero in use | INC lit, or no zero check | `GAP` | Job 2, recheck parts since |

## Why

### Write the number, not "OK"

- **The advice:** record the value and the tool.
- **The reason:** if the gauge proves bad, only these say which parts to recheck.
- **What others do, and why:** tick a box, for speed.
- **What it costs:** seconds a reading.
- **When to choose differently:** go and no-go have no number. Record gauge and result.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `hml-sleeve` | 2021 lathe death | [Kentucky FACE](https://kiprc.uky.edu/sites/default/files/2021-07/21KY002%20Master%20File.pdf) | "the sleeve of his shirt became entangled on a" | 2026-12-30 | 2028-12-30 |
| `hml-turning` | Don't measure turning work | [Army TC 9-524](https://archive.org/download/MManuals/UsArmyMachinistFundamentals-machineTools1996.pdf) | "Never attempt to measure work while it is turning." | 2026-12-30 | 2028-12-30 |
| `hml-hook` | Sliding hook | [Wikipedia](https://en.wikipedia.org/wiki/Tape_measure) | "can move a distance equal to its thickness" | 2026-12-30 | 2027-12-30 |
| `hml-tape` | Metal tape tolerances | [NIST Handbook 44, 2026](https://www.nist.gov/document/2026-nist-handbook-44-section-552) | "in Excess and in Deficiency, for Metal Tapes" | 2026-12-30 | 2027-12-30 |
| `hml-inch` | So an inch is 25.4 mm | [NIST](https://www.nist.gov/pml/us-surveyfoot) | "1 foot = 0.3048 meter exactly" | 2026-12-30 | 2028-12-30 |
| `hml-zero` | Pressing zero hides the fault | [Introduction to Machining, 4.3](https://openwa.pressbooks.pub/intromachining1/chapter/wa4-3/) | "negate the “origin” setting on the caliper" | 2026-12-30 | 2028-12-30 |
| `hml-inside` | Small holes | [Mitutoyo](https://www.mitutoyo.com/webfoo/wp-content/uploads/15003A.pdf) | "additional errors can occur when measuring small internal diameters" | 2026-12-30 | 2028-12-30 |
| `hml-tele` | One pass | [TM 9-243](https://www.robins.af.mil/Portals/59/documents/technicalorders/32-1-101.pdf) | "Repeated attempts will produce an inaccurate" | 2026-12-30 | 2028-12-30 |
| `hml-nogo` | Inch no-go practice, 1969, since replaced | [NBS Handbook H28](https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook28-1969p1.pdf) | "a definite drag from contact with the product material results on or before the third turn of entry" | 2026-12-30 | 2028-12-30 |
| `hml-rock` | Dent spacing | [NIST SP 960-5](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication960-5.pdf) | "must be at least 3 times the diameter of the indentation" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, US Army and Air Force manuals, 29 CFR 1910 | Tapes, threads, hardness, law | US government work |
| Introduction to Machining; Wikipedia | Zero, feel; hook | CC BY 4.0; CC BY-SA 4.0 |
| Kentucky FACE, Mitutoyo | Death report, calipers | Short quotes |

Not read: ASME B1.2, B1.16M, B89.1.14, ISO 1502. Unsourced advice is our judgment. No licensed or
academic expert has reviewed this.
