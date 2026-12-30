# Precision measurement and flaw detection

Read this for a part that passes here and fails at the customer, a hole pattern that won't line up,
a weld that may be cracked, plate thickness and flatness, picking a gauge, measuring machines,
strain gauges, and choosing among dye, magnetic, ultrasonic, X-ray and eddy current tests.

`shop-quality` holds gauge studies, first pieces and calibration dates; `engineering-drawings` what
each symbol means, datums and stacks; `six-sigma-and-variation` guard bands; `fatigue-and-fracture`
how fast a crack grows; `welding-procedures` weld repair. It builds on uncertainty and rounding
(`engineering-calculations`), stress and strain (`statics-and-strength`) and the normal curve
(`probability-and-statistics`).

## Rules

### The basics

- **A reading is a range.** Write 799.84 ±0.09 mm at 20 °C, not 799.94 mm.
- **Lengths on a drawing are at 20 °C** unless it says otherwise.
- **"No indications" means this method, here, found nothing,** never "no cracks".
- **A crack in a lift, a guard, a pressure part or a frame people stand under stops the machine**
  until a qualified person clears it.

### What to measure first

| The job | Measure or ask first | Because |
|---|---|---|
| Passes here, fails there | Temperature of part and gauge; where each touched | Heat explains more than skill does |
| Holes won't line up | Hole sizes, then X and Y of each from the datums | Tells a bad pattern from a good one out of place |
| Maybe a crack | Does a magnet grip hard? Paint? Blasted or ground? | Decides which tests can work |
| Plate thickness | Paint both sides, the metal, one known piece | The gauge assumes one speed of sound |
| Flatness | How it's held; top and bottom temperature | Sag and heat look like bow |
| Working stress | Two directions; was load on at zero? | One gauge can read low |

### Which gauge

Our judgment, for a kept gauge and a careful user. Its certificate replaces this. Every figure grows
with length.

| Gauge | Good to about | Where it lies |
|---|---|---|
| Caliper, to 150 mm | 0.03 mm outside, 0.05 inside and depth | Tilted jaws. In a bore, use a bore gauge (0.01) |
| Micrometer, 25 mm | 0.005 mm | Hard twisting; three-lobed parts |
| Dial indicator beside a gauge block | 0.005 mm | Slanted tip |
| Height gauge, 300 mm, on a surface plate | 0.03 mm | Dirt, worn plate |
| Portable arm, 2 to 4 m | 0.05 to 0.1 mm | Loose mount |
| Measuring machine, part under 300 mm | 0.003 to 0.01 mm | Few points, soft parts bent by clamps |
| Tape, on frames | 1 mm; a laser tracker does better | Sag, pull, heat |

1. **Keep the gauge's ± error under a tenth of the ± tolerance,** or a quarter if you must
   (`shop-quality`). Past that, narrow your accept limits. A sticker with no uncertainty shows
   nothing.
2. **Work out heat before anything else.** Gauge and part side by side cancel only if they're the
   same metal: what counts is the difference in expansion (fact `pmf-expand`). By that rule, error =
   length × difference in expansion × degrees from 20.
3. **Keep the scale in line with what it measures.** Abbe's error is offset × tilt: jaws that tilt
   0.02 mm in 40 mm, used 60 mm from the scale, read 0.03 mm off. A slanted dial tip misreads by the
   cosine error: 1.5% at 10°.
4. **A few points can't show shape:** three always fit a circle. Ask how many, and where (fact
   `pmf-cmm`). For flatness, use 20 or more.
5. **Ra, average roughness, hides shape.** A few deep scratches and an even turned surface can share
   one. For seals and fatigue, ask for peak-to-valley and the direction of the marks too. Turning
   leaves at best feed² ÷ (8 × nose radius) **peak to valley, and Ra near a quarter of that:** 0.2
   mm feed and 0.8 mm nose give 6 µm, so Ra 1.6.

### Which test finds what

| Test | Finds | Misses |
|---|---|---|
| Eye, 10-power glass, low light | Open cracks, undercut, rust bleeding from a line | Tight cracks; most short ones |
| Dye penetrant | Cracks open to the surface | Anything buried, painted or smeared shut; porous castings bleed |
| Magnetic particle | Surface and slightly deeper, in any metal a magnet grips hard: carbon, alloy, tool and wear steel, 400 series stainless | 300 series stainless, manganese steel, aluminum; cracks along the field: do two directions |
| Eddy current | Surface cracks in metal that conducts, some through paint | Deep flaws; permeable weld metal confuses it |
| Ultrasonic | Buried and flat flaws, depth and length | Flaws edge-on to the beam; coarse castings and stainless welds; thin plate |
| X-ray, gamma | Gas holes, slag, thin spots | Cracks not in line with the beam; laminations. Needs both sides |
| Leak or pressure | Through leaks | Cracks that don't go through. Use water: air can kill (`thermodynamics-and-fluids`) |
| Hardness | Wrong heat treatment, brittle weld zone | Every crack |

- **Smallest crack NASA lets a standard inspection count on** (fact `pmf-nasa`), depth × length on
  an open surface: eddy current 0.5 × 5.1 mm, dye 0.6 × 6.4, ultrasonic 0.8 × 7.6, magnetic 1.0 ×
  9.6. X-ray needs a crack 70% of the thickness deep. **That's fluorescent dye and wet fluorescent
  particles on flat, etched test pieces.** Expect red dye or dry powder on a weld to miss bigger
  ones.
- **Blasting, grinding and wire wheels smear cracks shut.** The same standard has smeared metal
  etched before dye.

**How often people miss.** On painted steel bridge specimens checked at arm's length, a fitted curve
gives even odds at 26 mm long, and 90% near 140 mm, the edge of its data (fact `pmf-eye`).

**Who may do it.** Usually the employer certifies its own people by a written practice, as under
SNT-TC-1A. ASNT and others also certify people directly. Ask for the certificate, method, level and
date. Law may name who inspects pressure parts and cranes.

**Radiation can kill.** Only a licensed crew does radiography, and **only the licensed radiographer
sets the boundary, by survey meter.** Stay behind it. With a gamma source away from a fixed room,
never one person alone (fact `pmf-two`); states set the X-ray machine rules. The public limit is
0.02 mSv in any hour and 1 mSv in a year (fact `pmf-public`). Why ropes sit so far out: a 4 TBq
iridium source gives 0.13 × 4,000 = 520 mSv an hour at 1 m (fact `pmf-source`), so bare, by the
inverse square law, it needs 160 m. Never set a rope by that sum.

### Job 1: passes here, fails there

An aluminum rail, 800 ±0.10 mm, reads 799.94 on a steel caliper. Both have sat at 30 °C.

1. **Correct for heat:** 800 × (23.6 − 11.5) millionths × 10 = 0.097 mm. At 20 °C it's **799.84:
   bad.** The long way: the caliper grew too, so the rail is truly 800.032, and shrinks 0.189.
2. **Then the budget.** Divide each ± limit by √3 to get a standard uncertainty: caliper ±0.07 gives
   0.040; repeats 0.020; part 1 °C off the gauge 0.011; expansion figures 0.007. Root of the
   squares: 0.047. Doubled, **±0.09 mm**, against ±0.10. Simulating 200,000 readings gives 0.09 too.
3. **It means** this caliper proves a part good only if it reads within 0.01 of 800, corrected.
   Compare it with a gauge block, or use a measuring machine.
4. **Then both measure one part,** at an agreed temperature, support and contact points.

### Job 2: the hole pattern won't line up

1. **Check hole size first,** with a pin.
2. **Get position from X and Y:** 2 × √(x² + y²), against the tolerance plus any bonus where the
   drawing has a circled M: how far the hole is over its smallest size. Off 0.20 and 0.20 is 0.57,
   which fails 0.5.
3. **Take out the pattern's own shift and turn.** Below, four holes read up to 1.15 mm out of
   position, and what's left after one shift and a 0.11° turn is 0.08. **The pattern is good and
   sits crooked to its datums.** Drilled in a cut blank? Suspect the stops. Cut in one program with
   the edges? Suspect the datum edge, or how it was set up to measure. Then fix that.

```python
import numpy as np

want = np.array([[0, 0], [300, 0], [300, 200], [0, 200]], float)
off = np.array([[0.28, -0.12], [0.33, 0.47], [-0.09, 0.52], [-0.12, -0.07]])  # found - print


def fit(p, d):
    q = p - p.mean(0)
    turn = (q[:, 0] @ d[:, 1] - q[:, 1] @ d[:, 0]) / (q**2).sum()
    return turn, d - d.mean(0) - turn * np.c_[-q[:, 1], q[:, 0]]


turn, left = fit(want, off)
assert round(2 * np.hypot(*off.T).max(), 2) == 1.15
assert round(np.degrees(turn), 2) == 0.11
assert 2 * np.hypot(*left.T).max() < 0.09
```

### Job 3: a weld that may be cracked

1. **Make it safe.** Lock it out and take the load off. Nobody goes under it. **Cleaner and dye
   sprays burn, and push out air.** In a tank, bin or pit that's permit space work (fact
   `pmf-space`): air tested before and during, forced ventilation, an attendant, no flame or arc.
2. **Look, don't grind.** Clean, light from the side, 10-power glass. Rust weeping from a line, or
   paint split at the weld's edge, counts as a crack until shown otherwise. **No chlorinated solvent
   near welding:** the arc turns its vapor to poison gas. Keep it 200 feet off unless shielded, and
   the metal fully dry (fact `pmf-solvent`).
3. **Pick the test by metal.** A magnet grips hard: magnetic particle, two directions, with a yoke.
   Prods can arc and burn the part (fact `pmf-burn`), and a burn on hard steel can crack. Keep
   pacemakers away; demagnetize after. Weak grip or none: dye. Mark both ends, then ultrasonic for
   depth. New weld in wear or quenched steel? Wait 48 hours first (`welding-procedures`).
4. **Ask the report for** metal, surface, method, what wasn't reached, name and level.
5. **Say the odds.** At 50 mm long, the curve gives one look 62%. Two lookers give 85% at most: a
   hard crack is hard for both.
6. **Find why it cracked** before welding it shut. Get all dye and developer out, and dry it, before
   any arc.

### Job 4: plate thickness and flatness

1. **Set the ultrasonic gauge on a known piece of the same metal.** Set for steel, 5,900 m/s, it
   reads 10 mm of gray iron as about 14: by iron's stiffness, sound runs near 4,100 there.
2. **Take off the paint.** Single-echo gauges count paint at two to three times its thickness (fact
   `pmf-paint`): 10.2 mm over 0.5 mm of paint is about **9 mm of steel**. Echo-to-echo mode skips
   it. Check with a micrometer at an edge or hole.
3. **A thin plate can read double.** Doubt any reading near twice what you expect. Scan, and report
   the lowest.
4. **Flatness: measure it, flip it, measure again.** Sag stays down, and bow turns over: half the
   difference is the plate's bow. A 20 mm plate resting on two edges 2 m apart sags 2.3 mm.
5. **Let it cool.** Three degrees between faces bows that plate 0.9 mm (expansion × degrees ×
   length² ÷ 8 × thickness).

### Job 5: how hard is it working?

1. **Two gauges beat one.** Steel reading 600 millionths one way and 300 across is at **152 MPa**,
   not the 120 that one gauge gives, by Hooke's law in two directions. Work the strains back from
   the answer to check. Direction unknown? Use three.
2. **It reads change since zero.** Welding stress and dead load aren't in it.
3. **Wire it with three leads.** With two, on a 120 ohm gauge, leads of 0.3 ohm warming ten degrees
   look like 49 millionths.
4. **Load a known weight first,** standing clear. Lock the machine out while you fit gauges.

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Good in the morning, bad by afternoon | Heat; gauge drift | Measure a kept steel piece both times: steady means the part's heat |
| Crack back after repair | Not all removed; cause still there | Dye the groove, clean out all dye, dry it, then weld; measure strain |
| Thickness reads over nominal on worn plate | Paint, wrong setting, double echo | Echo-to-echo; micrometer |

## Mistakes

- **Adding full expansion** when gauge and part both grew. Only the difference counts.
- **Solvent, dye or prods used without job 3's warnings.**

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Crack test | Method can't work on that metal or surface | `BLOCKER` | Job 3 |
| Cleared for service | "No indications" with no method, limits or name | `BLOCKER` | Ask again |
| Radiography | Boundary set by a sum, not by the radiographer's meter | `BLOCKER` | Stop work |
| Tight tolerance | No uncertainty or temperature | `GAP` | Job 1 |
| Standards | No edition | `DRIFT` | Name it |

## Why

### Choose the test by the flaw you fear

- **The advice:** write down the metal, the flaw and its direction, then pick.
- **The reason:** each method is blind to something, and its report doesn't say so.
- **What others do, and why:** order the last job's test: it's quick.
- **What it costs:** sometimes two tests.
- **When to choose differently:** a code or contract names one. Do that, and add yours.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pmf-expand` | Difference counts | [NIST Monograph 180](https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nistmonograph180.pdf) | "the difference in thermal expansion between the workpiece and the gage is the important parameter" | 2026-12-29 | 2028-12-29 |
| `pmf-cmm` | Few points | [NISTIR 5170](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5170.pdf) | "an extrapolation based on incomplete part information" | 2026-12-30 | 2028-12-30 |
| `pmf-nasa` | Tables 1 and 2 | [NASA-STD-5009C](https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf) | "Reliably Detectable Flaw Sizes for Fracture Analysis Based on Standard NDE" | 2026-12-30 | 2027-12-30 |
| `pmf-eye` | Purdue trials' curve | [arXiv 2608.17726](https://arxiv.org/pdf/2608.17726) | "exp(−0.498 + 0.0194a)" | 2026-12-29 | 2028-12-29 |
| `pmf-burn` | Prod burns | [FAA AC 43.13-1B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43.13-1B_w-chg1.pdf) | "Exercise extreme caution to prevent burning of the part at the electrode contact areas" | 2026-12-30 | 2028-12-30 |
| `pmf-solvent` | Solvent and arcs | [29 CFR 1926.353](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol8/pdf/CFR-2025-title29-vol8-sec1926-353.pdf) | "The use of chlorinated solvents shall be kept at least 200 feet, unless shielded, from the exposed arc" | 2026-12-30 | 2027-12-30 |
| `pmf-space` | Permit space | [29 CFR 1910.146](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/pdf/CFR-2025-title29-vol5-sec1910-146.pdf) | "Contains or has a potential to contain a hazardous atmosphere" | 2026-12-30 | 2027-12-30 |
| `pmf-two` | Two people | [10 CFR 34.41](https://www.govinfo.gov/content/pkg/CFR-2025-title10-vol1/pdf/CFR-2025-title10-vol1-part34.pdf) | "Radiography may not be performed if only one qualified individual is present." | 2026-12-29 | 2027-12-29 |
| `pmf-public` | Limits | [10 CFR 20.1301](https://www.govinfo.gov/content/pkg/CFR-2025-title10-vol1/pdf/CFR-2025-title10-vol1-part20.pdf) | "does not exceed 0.002 rem (0.02 millisievert) in any one hour" | 2026-12-30 | 2027-12-30 |
| `pmf-source` | 4 TBq; 0.13 mSv/h at 1 m per GBq (page 53) | [IAEA manual, 1996](https://www.osti.gov/etdeweb/servlets/purl/448843) | "for example 4 TBq iridium-192, specified on the container" | 2026-12-30 | 2028-12-30 |
| `pmf-paint` | Paint reads thick | [DeFelsko](https://dl.defelsko.com/pdf/manuals/UTG-FullGuide-3.2.pdf) | "a thickness result greater than the actual combined coating+metal thickness" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, FAA, NASA, federal rules | Heat, methods, radiation | US government work |
| All others | Curve, source strength, gauges | All rights reserved: short quotes |

Not read: the ASNT and AWS standards, or the Purdue thesis behind the curve. Unsourced advice is our
judgment. No licensed or academic expert has reviewed this.
