# Reading shop prints

Read this for finding what to make on a print: which view is which, hole, thread and weld callouts,
bend notes, a tolerance box in plain words, turning a print into a cut list, and what to do when the
print is wrong or two disagree.

`engineering-drawings` holds how to make a print and which file governs; `welding-procedures` how to
weld it; `plate-and-sheet-forming` flat patterns. It builds on `measuring-and-layout-by-hand`, which
covers checking the part.

## Rules

### The basics

- **A print tells you the part, not the danger.** Before you start, look for three things on it: the
  **weight** (too much for two people? get the crane plan), the **coating** and the **material**.
  Welding zinc-coated steel gives off fumes. Law: indoors, a hood or booth that pulls the fume away
  at the weld; more in a tight space (29 CFR 1910.252(c)(6)). An open door isn't enough. Paint or
  plating nobody can name: no heat until the lead finds out.
- **Lifting gear, pressure parts, guards and ladders: never fill in a blank yourself.** Stop until
  the engineer answers.
- **Read the notes first.** They cover the whole part, except a note whose number sits in a flag or
  triangle: that one applies only where the same flag points.

### Job 1: prove you have the right print

1. **Match three things to the traveler** (the job's paper): part number, revision, quantity. Any
   mismatch stops the job. Build to the newest released revision (fact `rsp-rev`), unless the order
   names an older one in writing.
2. **Read the title block:** material, grade, thickness, finish, units. Get every sheet.
3. **Read the revision block:** what changed?
4. **Find the tolerance box.** It covers every size with no tolerance of its own.
5. **Turn in or destroy old copies.**

- **Bad:** rev B at the brake, rev C on the traveler. The change you can see may not be the only
  one. Tag cut parts and get the lead.

### Job 2: see the part

```text
  THIRD ANGLE              FIRST ANGLE
          __--|            __--|
 (( ))   |    |           |    |   (( ))
         |__  |           |__  |
            --|              --|
```

1. **Find the front view.** On most US prints, called **third angle**, the top view sits above it
   and the right side sits on the right.
2. **Check the cone symbol by the title block.** Circles beside the cone's **small** end: third
   angle. Beside the **big** end: **first angle**, common overseas, where the right side is drawn on
   the *left*. Mix them up and parts come out mirror image. No symbol on an outside print? Ask, then
   make one and have it checked.
3. **Follow each edge across the views.** Sketch it or fold a piece of paper, and mark one hole that
   proves left from right.
4. **"Opposite hand"** means mirror image, a second part number. Lay it out separately.

| Line | Means |
|---|---|
| Thick, solid | An edge you can see |
| Short dashes | An edge hidden behind |
| Long, short, long | Center of a hole or round |
| Thick with arrows, A–A | A pretend cut, for section A–A. **Don't saw it.** Look the way the arrows point |
| Thin slanted lines | The face of that cut |
| Long, two short, long | Another position, or the part next to it. Don't make it |
| Wavy or zigzag | Broken off or shortened |
| Thin line across a flat view, marked UP or DOWN | Bend here. Never cut it |
| Check mark with a number, on an edge | How smooth that face must be. Smaller is smoother |

- **Section A–A:** the part sawn open. Hidden edges are usually left out (fact `rsp-section`), so
  check the other views before you say a hole isn't there.
- **Detail B:** a circled spot drawn bigger. Its numbers are true sizes.

### Job 3: read sizes, holes and threads

1. **Use the number, never a rule on the paper.** Copies shrink and stretch (fact `rsp-scale`). At
   1:4, being 1/32 in off on paper is 1/8 in on the part.
2. **Missing size?** Work it out only if others fully give it and the lead agrees. Or ask.
3. **Get the high and low limit** and write both down. A tolerance beside the size beats the box.
4. **Count the decimals.** 2.00 and 2.000 often carry different tolerances.
5. **(2.00) or REF is for information.** Don't accept or reject on it (fact `rsp-ref`). A boxed
   number is an exact target: its tolerance is in a tolerance frame.
6. **Angles:** 60° can mean bent 60° or 60° left inside. See which the arrows span.

| Callout | Say it | Watch for |
|---|---|---|
| 4X ⌀.531 THRU | Four holes, 0.531 in across, all the way | "4X" may count both flanges |
| ⌀.500, down arrow, 1.25 | 1.25 in deep | Full diameter, not the drill's tip (fact `rsp-depth`). A 118° tip adds 0.15 in |
| Squared U, ⌀.81, down arrow, .50 | Counterbore: flat-bottom hole for a bolt head | Depth is from the top face |
| Squared U with SF | Spotface: skim until flat | Not a deep pocket |
| NEAR SIDE, FAR SIDE | On the face toward you in that view; on the back | Dashed ring round a solid hole: it's on the back. Not said? Ask |
| Wide V, ⌀.812 X 82° | Countersink: cone for a flat head | The **diameter** rules. Measure across the top |
| 1/2-13 UNC-2B | 1/2 in, 13 threads an inch, coarse, fit class 2, inside | A is outside, B inside. LH is left-hand |
| Same, then down arrow, 1.25 | 1.25 in of full thread | Drill deeper, to the drill depth shown. None shown: ask |
| M12 × 1.75 - 6H | 12 mm, 1.75 mm from thread to thread | Capital is inside, small is outside |
| 1/2 NPT | Taper pipe thread | It's about 0.84 in across, not 1/2 |

**Countersinks: 82° is for inch screws, 90° for metric** (fact `rsp-csk`). Don't mix them: the head
touches on a thin ring and can stand proud. If the cutter, screw and print don't all agree, stop.
Depth = (top − hole) ÷ 2 ÷ tan(half the angle): 0.812 over 0.422 at 82° is **0.224 in**. Set close,
then creep up.

### Job 4: read a tolerance frame out loud

It's a row of boxes: **what's controlled, how much, measured from where.**

```text
| (+) | ⌀.030 (M) | A | B | C |
 what   how much    from where, in this order
```

| First box | Plain words |
|---|---|
| Crosshair in a circle | Position: the center stays in a zone this wide, so half that far off |
| Slanted four-sided shape | Flat: whole face between two flat sheets that far apart |
| Upside-down T | Square to the letter |
| Two slanted lines | Same distance from the letter all along |
| Half circle, flat side down | Profile: outline or surface within a band |
| One slanted arrow / two | Runout, each circle / whole surface |

Say this one: *position, ⌀.030 circled M, A, B, C*. "This hole's center stays inside a **circle
0.030 across** when the hole is at its **smallest**. Set the part on face A first, push it to B,
then to C." Order matters.

1. **Find each letter on the print:** a boxed letter on a small triangle that touches the face or
   size it names. **Set up on them, in order.**
2. **Measure off each way from the exact spot.** Say 0.014 and 0.012.
3. **Actual = 2 × √(0.014² + 0.012²) = 0.037.** Each one under 0.030 proves nothing.
4. **Circled M adds what the hole grew.** Limits 0.531 to 0.562, yours 0.550: 0.019 extra, so 0.049
   is allowed. 0.037 passes. **With no circled M it fails.**

### Job 5: read the full weld symbol

```text
              other side    3/16 |\ 2-6
 tail  >-------------------------------------O---.
 notes        arrow side    3/16 |/ 2-6      ^    \
                            size length-pitch|     v the joint
                                      circle: all around
```

Start at the arrow and work along:

1. **Below the line: the arrow's side. Above: the other side.** Dashed second line means an ISO
   print: ask, since the rule differs.
2. **The shape:** triangle, fillet; V, bevel, square, U, J, grooves; rectangle, plug or slot. A
   **kinked arrow** points at the piece to bevel.
3. **Left of the shape: size.** Fillet, the leg: 3/16. Groove, bevel depth, then weld size in
   parentheses: 1/2 (3/8). **No numbers left of a groove usually means all the way through** (fact
   `rsp-groove`). A depth alone means weld at least that deep. No size on a fillet: look for a note,
   or stop and ask.
4. **Right: length, then pitch. No length: weld the whole joint** (fact `rsp-length`). **Pitch is
   center to center** (fact `rsp-pitch`). **Gap = pitch − length.**
5. **In or by the groove:** root gap, and the full angle, both sides together.
6. **On top of the shape:** flat line or curve is the finished shape. A letter says how: G grind, M
   machine, C chip. No letter: leave it as welded. Filled half circle opposite: melt-through, from
   one side. Open half circle: a back weld. Ask which side goes first.
7. **At the bend in the line:** circle, all the way around; flag, weld it in the field, so **don't
   weld it here**.
8. **The tail:** process, procedure or note. CJP: weld the full thickness.
9. **More than one line:** do the one nearest the arrow first (fact `rsp-order`).

**3/16, 2-6, triangles offset, 24 in long:** arrow side 0–2, 6–8, 12–14, 18–20. Other side starts
half a pitch along: 3–5, 9–11, 15–17, 21–23. Four a side with **4 in gaps**. Six-inch gaps give
three: short of weld. Ask whether the ends must be welded.

- **Good:** you can chalk size, start and stop on the joint. **Bad:** too little weld. Don't add any
  until the lead agrees: more heat can warp or crack it.

### Job 6: from print to cut list and order of work

1. **List every piece** from the parts list. Numbered circles match its lines. Count them in the
   views too. Disagree? Stop.
2. **Multiply by the job.** Is the quantity per frame or per order?
3. **Work out each cut length.** Which piece runs through, and which fits between? 48 × 72 in
   outside, 2 in tube, long rails through: rails 72, ends 48 − 2 − 2 = **44**.
4. **Lay out sticks with the saw cut in.** Three frames, two rails and three crosspieces each: six
   at 72 and nine at 44. Square the end, then a 240 in stick gives 72 + 72 + 44 + 44: 232.6 with
   five 1/8 in cuts. Three sticks do that, and a **fourth** gives the last three 44s.
5. **Order the work:** what gets blocked later goes first. Usually cut, drill or punch, bend, tack,
   check, weld, machine, finish. Holes near a bend: ask.
6. **Bend notes:** *UP 90° R.19* on a flat print bends toward you as you look at that view, 0.19 in
   inside radius. DOWN goes away. Mark the up face. Check whether formed sizes run to the outside.
   Flat length comes from the flat print, not your own sum.
7. **Cut one, check one,** then run.

```python
import math

got = 2 * math.hypot(0.014, 0.012)
allowed = 0.030 + (0.550 - 0.531)  # circled M
assert round(got, 3) == 0.037 and round(allowed, 3) == 0.049 and got < allowed
assert round((0.812 - 0.422) / 2 / math.tan(math.radians(41)), 3) == 0.224
```

### Job 7: the print is wrong, or two disagree

1. **Stop. Tag what's made.** Don't pick the one that fits.
2. **Check it's real:** same part, same revision, right view, right units?
3. **Write one question:** part, revision, sheet, spot, what each says, and what's already cut.
4. **Take it to the lead or engineer.** The answer comes **in writing**: a new revision, or a marked
   print with name and date.
5. **Never fix a print yourself** in pen. Send a marked copy in so the next job is right.

**No print, only a broken part?** If it's still on the machine, lock out first. Sketch three views.
Measure from one edge, and write sizes, thickness, holes, thread pitch and hand, and what it mates
with. Mark worn sizes "worn". Grade is unknown until someone proves it: don't weld on a guess.

### What only your shop can fill in

Who answers print questions on each shift; where the current revision lives; which wins, print or
model; standard tolerance box; house weld size when none is shown; who signs a marked print.

### Sheet for the bench

| Before the first cut | OK |
|---|---|
| Part number, revision, quantity match the traveler | |
| All sheets here; notes and changes read | |
| Units, material, thickness match the stock | |
| Third or first angle; one-sided features marked | |
| High and low limits written for key sizes | |
| Weld: side, size, length, gap, all around, field | |
| Pieces counted; one made and checked | |

## Mistakes

- **Trusting an old print's symbols.** Older Army books use CP for full penetration.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Revision at the machine | Differs from the traveler | `BLOCKER` | Stop, tag, get the current one |
| Scaled sizes | A rule laid on paper | `BLOCKER` | Get the number in writing |

## Why

### Never measure the paper

- **The advice:** ask for the missing number.
- **The reason:** a copy isn't true size, and small errors multiply.
- **What others do, and why:** scale it, since nobody's around.
- **What it costs:** a wait.
- **When to choose differently:** for a rough guess at stock, never to cut.

### Get the answer in writing

- **The advice:** no change without a name and date.
- **The reason:** the next shift and the repeat order read the print.
- **What others do, and why:** a spoken yes is faster.
- **What it costs:** minutes.
- **When to choose differently:** never for a size, material or weld.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rsp-rev` | Newest revision | [WisTech, title blocks](https://wtcs.pressbooks.pub/blueprintreading/chapter/7-title-blocks/) | "You must be sure you are working with the latest revision level" | 2026-12-30 | 2028-12-30 |
| `rsp-section` | Section views | [WisTech, sections](https://wtcs.pressbooks.pub/blueprintreading/chapter/11-section-views/) | "hidden features are not represented in the section view" | 2026-12-30 | 2028-12-30 |
| `rsp-scale` | Never scale | [Army TC 9-237](https://armypubs.army.mil/epubs/DR_pubs/DR_a/pdf/web/tc9_237.pdf) | "The print may have been reduced in size from the original drawing." | 2026-12-30 | 2028-12-30 |
| `rsp-ref` | Reference sizes | [WisTech, tolerances](https://wtcs.pressbooks.pub/blueprintreading/chapter/8-tolerance-on-dimensions/) | "these reference dimensions should not be inspected, as they do not carry tolerance values" | 2026-12-30 | 2028-12-30 |
| `rsp-depth` | Hole depth | [Introduction to Machining, 3.5](https://openwa.pressbooks.pub/intromachining1/chapter/wa3-5/) | "this is the depth of the full diameter, not the depth to the drill tip" | 2026-12-30 | 2028-12-30 |
| `rsp-csk` | Flat head angles | [WisTech, symbols](https://wtcs.pressbooks.pub/blueprintreading/chapter/9-print-symbols-and-notes/) | "a metric flathead fastener is 90°, while an inch flathead fastener will have an 82° angle" | 2026-12-30 | 2028-12-30 |
| `rsp-groove` | No groove size | [Blueprint reading for welders, grooves](https://openwa.pressbooks.pub/cloverpark/?p=255) | "If no weld size is shown the weld should be complete joint penetration." | 2026-12-30 | 2028-12-30 |
| `rsp-length` | No length shown | [Same, fillets](https://openwa.pressbooks.pub/cloverpark/chapter/chapter-3/) | "If the weld does not have a dimension the weld will be the continuous length of the joint." | 2026-12-30 | 2028-12-30 |
| `rsp-pitch` | Pitch | [Same, fillets](https://openwa.pressbooks.pub/cloverpark/chapter/chapter-3/) | "measured as center to center of the next segment" | 2026-12-30 | 2028-12-30 |
| `rsp-order` | Several lines | [Army TC 9-237](https://armypubs.army.mil/epubs/DR_pubs/DR_a/pdf/web/tc9_237.pdf) | "The first operation must be shown on the reference line nearest the arrow." | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Army TC 9-237, 29 CFR 1910 | Lines, weld symbols, law | US government work |
| WisTech, SBCTC machining and welder texts | Views, callouts, tolerances | CC BY 4.0 |

Not read: ASME Y14.5 and Y14.100, AWS A2.4, ISO 2553. Unsourced advice is our judgment. No licensed
or academic expert, and no working fabricator, has reviewed this.
