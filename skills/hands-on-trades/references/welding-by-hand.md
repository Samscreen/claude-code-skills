# Welding by hand

Read this for getting ready to weld, tacks, polarity, gun angle and travel, stick rods and storage,
TIG, positions 1F to 4G, wire that won't feed, keeping a frame square, gauging a fillet, holes,
undercut and cracks, and taking out a bad weld.

`everyday-process-settings` holds MIG and flux-core settings by thickness and the test piece;
`welding-procedures` codes, written procedures, preheat and inspection; `wire-welding` TIG on wire;
`tool-steel-and-thick-plate-welding` thick and hard steel; `safe-work-by-task` lens shade, shock
and burns. It builds on measuring and squaring (`measuring-and-layout-by-hand`).

## Rules

### The basics

- **Brake cleaner and other chlorinated solvents plus an arc make poison gas.** Never weld metal
  cleaned with one, or near an open can: law keeps the vapor away from welding (fact
  `wbh-solvent`). Breathed it? Out, and a doctor even if you feel fine: it can hit hours later.
- **Never weld a drum, tank, wheel with its tire on, shock or closed tube.** "Empty" ones blow up.
  The law wants it proved clean and vented, 29 CFR 1910.252(a)(3): someone qualified does that and
  signs. **Never climb in a tank, pit or hopper to weld** without the lead's entry permit: shielding
  gas takes your air, with no smell (`safe-work-by-task`, Job 2).
- **Head out of the smoke.** Zinc, stainless, cadmium, lead or paint: stop, ask how it's vented.
  Lead, lead paint and cadmium take local exhaust or an airline respirator indoors, and an approved
  respirator outdoors: law, 1910.252(c)(7), (9).
- **No splice within 10 ft of the holder, and never ground through a chain, wire rope, crane or
  hoist:** law, 1910.254(d)(8), (c)(2)(iii). Don't loop cable round you.
- **These stop the job: any crack (a tack: Job 1, step 8); lifting gear, forks or a crane; a
  pressure vessel or fuel tank; a trailer or vehicle frame, a wheel; guardrail, stairs or a
  building's steel; hard plate.** Tag it. Only a qualified person's written procedure restarts it.

### Job 1: get ready and tack

1. **Hot-work check first:** Job 1 in `torch-saw-shear-and-grinder`. Fan on, screens up.
2. **Read the print and the procedure sheet.** The symbol gives size and side. Coded job? You need
   the sheet, and a current card for that process and position.
3. **Oily? Wipe it before any spark,** with acetone or alcohol, let it dry fully, and take the can
   and rag out of the bay. They burn.
4. **Glasses and face shield on, then grind to bright metal** an inch back, both sides, and under
   the work clamp.
5. **Fillet? Close the gap.** (A butt joint's gap is on the print.) Up to 1/16 in: weld as drawn.
   Over that, to 3/16: make each leg bigger by the whole gap (fact `wbh-gap`). Over 3/16: refit it
   or ask.
6. **Preheat if the sheet says, tacks too:** 3 in out each way, or the steel's thickness if more,
   proved with a temperature crayon beside the joint, not in it. No sheet, and it's thick, hard,
   freezing or unknown? Ask.
7. **A tack is an arc. Before the first one: hood, dry gloves, and Job 2, steps 1, 2 and 5.** Then
   clamp and tack: 1/2 to 3/4 in long, about a foot apart, closer on sheet. Ends, middle, then
   split what's left. **A tack is a weld:** coded work takes a qualified welder and the same
   sheet.
8. **Measure again.** Feather the tack ends. **A cracked tack: stop, tell the lead.** On plain steel
   with no code they may have you grind it all out. Never weld over it (fact `wbh-burn`).

### Job 2: run the bead

| Process | Lead on the gun or rod | Gas | Travel | Stickout or arc |
|---|---|---|---|---|
| MIG, solid wire | Positive | 75/25 on thin steel, 20 to 30 cfh | Push for flat, drag for deep | 3/8 in on thin steel |
| Flux-core, self-shielded | **Usually negative** (E71T-11); some run positive: read the label (fact `wbh-neg`) | **None** | Drag | 3/4 in |
| Flux-core with gas | Usually positive: read the label | By label | Drag | By label |
| Stick 6010 | Positive | None | Drag, whip | Short |
| Stick 6011, 7018 | Positive or AC | None | Drag | 7018: touching |
| Stick 6013 | Either, or AC | None | Drag | Short |
| TIG, steel or stainless | **Negative** | Argon, 15 to 20 cfh | Push | 1/16 to 1/8 in |
| TIG, aluminum | AC | Argon | Push | Same |

That MIG row is short-circuit. **From 1/4 in up it can lie on top without fusing:** use spray or
gas flux-core, set by `everyday-process-settings`, rules 3 to 6.

**If there's slag, you drag,** or it rolls under the bead. Going straight up, point nearly square.

1. **Dry gloves, boots and footing; safety glasses under the hood.** Glove on to change a rod;
   **machine off to change a tip or tungsten, or to swap the leads.** Two welders on one piece:
   never touch both holders. A tingle: stop, tag it.
2. **Set from the door chart or wire sheet,** then run scrap the same thickness and position.
3. **Aim:** straight down on a butt, 45° on a T, 60 to 70° on a lap, toward the thick piece.
4. **Lean 5 to 15° along the travel.** Past 20 to 25° you lose depth and throw spatter.
5. **Say "covering," helmet down, start.** Stay on the front edge of the puddle. Bead width tells
   speed: too fat, go faster; thin and ropey, slow down.
6. **Pause at each side** of a weave.
7. **Fill the crater:** back up half an inch before you stop. A crater left hollow cracks.
8. **Chip and brush every pass.** Stick: rod out of the holder before you set it down.

**Stick.** 6010 and 6011 dig, for dirty or gapped joints. 6013 runs shallow, for sheet. 7018 is
strong and low in hydrogen, for thick or structural. **With 7018 never pull a long arc or whip it.**
Keep opened 7018 in an oven at 250 to 300 °F (fact `weld-e7018-oven`); out of it the limit is hours,
not days: ask. Wet rods go to scrap, or a re-dry by the maker's sheet. **6010 and 6011 never go in
that oven:** they need their moisture.

**TIG.** Pointed 2 percent lanthanated or ceriated tungsten; 3/32 in carries most work to 220 A.
Start near **1 amp a thousandth** (fact `eps-miller-amps`): 1/16 in, 60 A. Past 1/8 in that reads
high. Dab the rod in the puddle, never on the tungsten. Touched it? Regrind. Hold the torch still
till the gas stops.

**Amps to try,** from [Lincoln's chart](https://ch-delivery.lincolnelectric.com/api/public/content/582e9857a7324db29d14ceb7d16a8609); the box wins.

| Rod | 12 gauge | 10 gauge | 3/16 in |
|---|---|---|---|
| 1/8 in 6011 or 6013 | 65 to 85 | 75 to 95 | 90 to 110 |
| 1/8 in 7018 | 90 to 110 | 105 to 125 | 115 to 135 |

**Positions.** 1 flat, 2 horizontal, 3 vertical, 4 overhead; F fillet, G groove. Turn the part to
flat if you can. Keep the puddle small. Flux-core takes 10 to 15 percent less amps and volts for
vertical, 15 to 20 for overhead. Up for 1/4 in and thicker, down only for thin.

### Job 3: keep a frame square

1. **Cut square, and lay it on a flat table.** Clamp every corner.
2. **Tack all corners, then check diagonals.** Fix it now.
3. **Weld no bigger than the print.**
4. **Jump around:** corner 1, then the opposite one. Do the same face of each, then flip.
5. **Long seams: back-step.** Short lengths, each ending where the last began.
6. **Work from what's held toward what's free.** Do the joints that shrink most first.
7. **Let it cool clamped.** Then measure again.

**Out of square?** Pin it flat. Stand clear of the line of pull. Then pull the *long* diagonal with
a clamp or come-along, a hair past, let off, measure. Still off: let the pull off, clamp both
sides, cut the last corner welded and refit. Heat straightening is for someone trained, never on
hard plate.

### Job 4: wire won't feed

1. **Glasses and gloves on, power off,** gun pointed away. Pull the wire by hand, rolls open. Hard
   to pull: change the liner.
2. **Tip:** right size, hole still round.
3. **Rolls:** plain V for solid, knurled V for flux-core, U for aluminum. Groove to match the wire.
4. **Tension.** Power on: the wire is live at the trigger, so gun clear of people and metal. Let go
   of the trigger each time you reach for the knob. Back it off, feed into dry wood, tighten until
   it stops slipping, then a half turn. **Too tight plus a dirty liner or bad tip makes most
   nests.**
5. **Spool brake:** stops with the trigger, doesn't drag.

### Job 5: check the weld

1. **Let it cool by itself. Glasses on, chip it, light it.** Look at both edges and both ends.
2. **Gauge the fillet** where it looks smallest and at each end. Sit the gauge flat on both plates.
   **Bulging face:** leg end; read both legs, and the *smaller* counts. **Hollow face:** throat
   end, since legs lie on a hollow bead.
3. **Take off any gap over 1/16 in.** 1/4 in legs over a 1/8 in gap are really 1/8 in.
4. **Mark what's bad.** Fix the cause before the weld.

How much is allowed? The print's code decides. These are the US bridge code's, by its federal
manual, and NASA's for "none":

| Fault | Typical limit | Cause | Cure |
|---|---|---|---|
| Crack | None, ever (fact `wbh-none`) | Hard steel, wet rods, no preheat, hollow crater | Stop. Job 6 |
| Lack of fusion | None | Cold, too fast, riding the puddle, wrong angle | More amps, front of puddle |
| Undercut: a groove along the edge | 1/32 in; 0.01 in where the pull runs across the weld (fact `wbh-under`) | Hot, long arc, fast, no pause | Fewer amps, short arc, pause |
| Porosity: holes | By the code | No gas, wind, wet, oil, paint, wrong polarity | Clean, check gas, leads |
| Overlap: cold roll on the plate | None | Too slow, cold | Faster, hotter |

### Job 6: take out a bad weld

**Who says yes.** Your own work, plain steel, no code: grind and reweld if the shop lets you. **Any
crack, coded work, or a second try at one spot: the lead and the written procedure first.**

1. **Take the load off and block up whatever the weld holds** before you cut any of it.
2. **Find the ends of the crack** with dye or magnetic powder, by someone trained. Dye and cleaner
   burn: dry, and cans out, before a spark.
3. **Set up for gouging:** it throws metal yards and it's loud. Fire watch, shield plate, people
   clear, ear plugs, air at the torch book's pressure. **For carbon arc, a welding helmet, shade 10
   or darker, and screens up:** a clear face shield won't stop the arc. **Then grind, or gouge with
   carbon arc,** always away from you.
4. **Start in sound metal and work toward the crack,** or the heat drives it on. Go 2 in past each
   end (fact `wbh-two`).
5. **Shape it like a U,** open enough to reach, ends sloped about 2-1/2 times the depth. Grind the
   black skin off.
6. **Check again. Clean? Now weld,** with the sheet's preheat. A bead over a crack doesn't burn it
   out (fact `wbh-burn`).
7. **Same check, same limits.** Log it.

### Who may weld what

- **By process:** a MIG card doesn't cover stick or TIG.
- **By position:** easy never covers hard. A vertical groove test (3G) covers flat and horizontal
  (fact `wbh-3g`), not overhead. **Don't assume overhead (4G) covers horizontal or vertical
  grooves:** read the card.
- **By thickness:** a 3/8 in groove test covers up to 3/4 in; 1 in covers any (fact `wbh-thick`).
  Bridge code; yours may differ.
- **Six months without a process and the card lapses** (fact `wbh-six`). Log it: name, process,
  date, job, who saw it.

### Your shop's blanks

Ask, never guess: the print's code, the procedure number, wire and gas on hand, the machine's
chart, rod oven setting and time out, who's qualified for what, who signs a repair, how many tries.

### Sheet for the booth

- [ ] Permit, fan on, dry, no solvent near
- [ ] Polarity, gas and rolls match the wire
- [ ] Bright metal, gap under 1/16 in or legs enlarged
- [ ] Tacks sound, diagonals written: ____ / ____
- [ ] Scrap run, setting: ____
- [ ] Gauged at the ends and smallest spot; craters full
- [ ] Fire watch started

### Worked examples

1. **1/4 in fillet, 1/8 in gap.** Legs needed: 1/4 + 1/8 = **3/8 in**. Back check: 3/8 − 1/8 = 1/4.
2. **48 × 72 in frame, one diagonal 3/16 in longer.** Pull it in 3/32 in, halfway.

```python
leg, gap = 0.25, 0.125
need = leg + gap if gap > 1 / 16 else leg
assert need == 0.375 and need - gap == leg
```

## Mistakes

- **More tension** on a dirty liner.
- **More metal** on a cold or cracked bead.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Solvent | Chlorinated cleaner in the weld bay | `BLOCKER` | Take it out |
| Crack | Welded over | `BLOCKER` | Tag, dig, test |

## Why

### Fix the fit, not the weld

- **The advice:** close the gap before you strike.
- **The reason:** a gap comes straight off the weld's strength.
- **What others do, and why:** fill it, since refitting is slow.
- **What it costs:** minutes.
- **When to choose differently:** up to 3/16 in, with bigger legs.

### Take the load off before you cut a weld

- **The advice:** block it up, then gouge.
- **The reason:** the weld may be all that holds it.
- **What others do, and why:** cut first, since it looks stiff.
- **What it costs:** a jack and some cribbing.
- **When to choose differently:** never.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wbh-solvent` | Degreaser vapor | [29 CFR 1910.252](https://www.law.cornell.edu/cfr/text/29/1910.252) | "no vapors from these operations will reach or be drawn into the atmosphere surrounding any welding operation" | 2026-12-30 | 2027-12-30 |
| `wbh-gap` | Gap over 1/16 in | [Los Alamos WFP 2-04](https://engstandards.lanl.gov/esm/welding/vol2/WFP%202-04%20Procedure-R1.pdf) | "each leg of the fillet weld shall be increased by the amount of separation" | 2026-12-30 | 2027-12-30 |
| `wbh-neg` | Self-shielded polarity | [NAVEDTRA 14250A](https://media.defense.gov/2014/Jun/20/2002655936/-1/-1/1/140620-N-ZZ182-6576.pdf) | "flux-cored wires are used with DCEP and others are used with DCEN" | 2026-12-30 | 2028-12-30 |
| `wbh-none` | Cracks, overlap, lack of fusion: none in any class | [NASA PRC-0005 Rev. I, 2026](https://www.nasa.gov/wp-content/uploads/2026/11/prc-0005-rev-i.pdf) | "OVERLAP None allowed None allowed None allowed" | 2026-12-30 | 2027-12-30 |
| `wbh-under` | Undercut, bridge code | [FHWA manual](https://www.fhwa.dot.gov/bridge/steel/pubs/hif19088.pdf) | "only accepts a depth of 0.01 inch for this condition" | 2026-12-30 | 2027-12-30 |
| `wbh-two` | Past the crack | [FHWA manual](https://www.fhwa.dot.gov/bridge/steel/pubs/hif19088.pdf) | "2 inches of sound material beyond the end of the crack must also be removed" | 2026-12-30 | 2027-12-30 |
| `wbh-burn` | Welding over a crack | [FHWA manual](https://www.fhwa.dot.gov/bridge/steel/pubs/hif19088.pdf) | "it is unlikely that subsequent welding will “burn out the crack”" | 2026-12-30 | 2027-12-30 |
| `wbh-six` | Lapse | [FHWA manual](https://www.fhwa.dot.gov/bridge/steel/pubs/hif19088.pdf) | "six or more months, the welder must requalify" | 2026-12-30 | 2027-12-30 |
| `wbh-3g` | What 3G covers | [Minnesota DOT](https://www.dot.state.mn.us/bridge/pdf/Field%20Welder%20Qualification%20Review.pdf) | "Flat, horizontal and vertical positions" | 2026-12-30 | 2027-12-30 |
| `wbh-thick` | Test plate | [FHWA manual](https://www.fhwa.dot.gov/bridge/steel/pubs/hif19088.pdf) | "limited thickness qualification (up to ¾ inch thickness in production welding)" | 2026-12-30 | 2027-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| 29 CFR 1910, NAVEDTRA 14250A, FHWA | Law, hand skills, cards, cracks | US government work |
| NASA PRC-0005 Rev. I; Minnesota DOT | Limits, cards | US and state government |
| Los Alamos National Laboratory, 2006 | Gap rule | Government contractor: short quotes |
| Miller, Lincoln | Polarity, rods, TIG | All rights reserved: short quotes |

Not read: AWS D1.1, D1.5 and ASME IX, which are sold: check the current edition. The Los Alamos
sheet follows an older D1.1. Unsourced advice is our judgment. No licensed or academic expert or
working welder has reviewed this.
