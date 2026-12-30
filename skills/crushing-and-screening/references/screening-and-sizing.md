# Screening and sizing

Read this for whether a screen is big enough and doing its job: efficiency tests, screen area, bed
depth, which deck limits, stroke and speed, horizontal, inclined or trommel, plugged or blinded
decks, wet screening, and media by duty, in quarries, gravel, recycling, topsoil and compost.

`screen-media` holds weaves, hooks, panels and drawings, `dynamics-and-vibration` stroke, g and
throw, and `plant-flow-and-balance` what a bad screen does to the plant. It builds on
`rock-and-particles` for sieve curves and sampling, and on algebra and percentages.

## Rules

**Safety first.** Nobody samples, measures or clears a screen or belt that can move. For repairs, a
US mine's rule is power off and the machine blocked against motion (fact `scz-lockout`); a US yard
under OSHA has its own, 29 CFR 1910.147 (`machine-safety`). Do the same for sampling, and block the
box, which still moves on its springs. A screen shakes roughly as it coasts down: stay clear until
it's still.

### The basics

- **Undersize** is smaller than the opening, **oversize** larger. **Overs** leave over the end,
  always with some undersize; **unders** go through.
- **Two things happen on a deck.** Shaking lets fines sift down through the bed (stratification),
  then each grain gets repeated tries at a hole.
- **Near-size** decides the difficulty: grains from about half to one and a half times the opening
  by one course; others use narrower bands. Grains a little over the opening wedge too. By Gaudin's
  chance of passing, ((a − x)/(a + b))² for grain x, opening a and wire b, a grain half the opening
  passes one try in six on 1/2 in. cloth of 1/8 in. wire, and one at 0.9 of it one in 156.
- **Half-size** is the feed under half the opening. It falls through early.
- **Open area** is hole over total: a²/(a + b)² for square cloth.

### Say which efficiency

1. **Never accept "efficiency" without its formula.** From one set of samples, with f, o and u the
   fractions passing the reference sieve in feed, overs and unders, the share of feed going through
   is y = (f − o)/(u − o), by the two-product formula:

| Name | Formula | Answers | Stops being useful when |
|---|---|---|---|
| Undersize recovery | y·u/f | How much of my product did I get? | A torn cloth scores near 100% |
| Purity of unders | u | Does the product meet its top size? | It says nothing of what went over |
| Purity of overs | 1 − o, the makers' figure | Are my chips clean? | It moves with the feed, on the same deck |
| Overall | Recovery of unders × recovery of overs | One number for both faults | It hides which fault |

2. **Fix the reference size and keep it.** A sloped deck shows a falling grain a shorter hole, and
   thick media shortens it again: by geometry, opening × cos(slope) − thickness × sin(slope) for a
   square-edged panel. At 18°, a 1 in. hole is 0.95 in. in thin media and 0.80 in. through a 1/2 in.
   panel. Test at the product's specification sieve, not the cloth's label.
3. **Spend the care on the overs sample.** In the example below, two points of error there moves the
   recovery two points; in the unders, 0.3.

### Size it

4. **Find area for each deck, then check the bed. A deck must pass both.** Area = undersize in that
   deck's feed / (A × factors), by the makers' method. A is tons an hour *passing* a square foot at
   that opening.

| Factor | Area needed goes | Watch for |
|---|---|---|
| More half-size in feed | Down | A crusher change can cut it |
| More oversize | Up | It blocks the holes |
| Lower efficiency accepted | Down | Fine for scalping |
| Second, third deck | Up | Capacity × 0.9 for each deck down (fact `scz-deck`); one maker says 0.8 |
| More open area than the chart's cloth | Down | Heavy wire or thick rubber goes the other way |
| Slots | Down | They let flat and long pieces through |
| Spray on fine openings | Down | Little gain on coarse ones |
| Lighter than the chart's 100 lb/ft³ | Up, in proportion | Compost at 40 lb/ft³ carries 0.4 of the chart's tons |
| Damp, sticky feed | Up | The factor assumes it still runs |

5. **Take base and factors from one maker's sheet.** Tables start from different feeds, and the same
   long slot is worth 1.2 to 1.6 depending on whose table (fact `scz-slot`).
6. **Width carries the bed; length buys tries.** Discharge bed, inches = T × K/(5 × S × W): tons an
   hour of overs, cubic feet a ton, travel in feet a minute, clear width in feet. Keep it to 4 times
   the opening for stone, 3 for light material. That's a rule of thumb: one maker's pages say both 4
   at most and 4 to 6 (fact `scz-bed`), so design to 4. Keep length at least about twice the width,
   another rule of thumb.
7. **Measure travel; don't look it up.** For a 20° deck one maker says 75 ft/min and a course 125
   (fact `scz-fast`), and the bed moves by the same 1.67. Time a painted stone from outside the
   guards.
8. **The deck with the least spare limits the screen.** Often it's the bottom one: the smallest
   holes, and its front idles, fed only by what falls through. A relief deck helps more than speed.
9. **A light load can screen worse.** Grains bounce on a thin bed, so efficiency rises with feed,
   peaks, then falls (fact `scz-hump`). Test at three rates. Too thin: slow it, flatten it, turn it
   against the flow or fit dam bars across the deck.

### Set it up

10. **Finer cut: shorter stroke, higher speed. Coarser: longer stroke, slower.** Change one thing,
    stay inside the maker's chart, and retest.
11. **Speed is paid for in bearings.** Force grows with speed squared, and by the roller-bearing
    life equation 10% faster leaves 48% of the hours. A maker says half (fact `scz-bearing`).
12. **Slope and rotation set travel.** Less slope, or a shaft turning so its top moves uphill, holds
    material longer: often a cleaner cut, always a deeper bed, and near-size may peg more (fact
    `scz-counter`). Ask the maker before reversing.

| Machine | Good for | Stops when |
|---|---|---|
| Inclined, circular throw, about 15 to 30° | Volume, coarse to medium cuts, low cost | Overloaded: stone skates over the holes |
| Banana, steep then flat | High tons with much fine material | Few fines, little headroom |
| Horizontal, straight or oval throw | Low headroom, portable plants, sharper cuts, wet or sticky feed | More power and price; less help from gravity |
| High-frequency, short stroke, steep | Fine, dry cuts, a thin bed | Deep beds, big lumps, damp clay |
| Flip-flow, stretching mats | Damp, sticky fines, about 0.2 to 50 mm, by a maker's claim | Easy dry stone: cost |
| Trommel | Compost, topsoil, stringy or flat trash | Low share of cloth in use; fine cuts |
| Disc or star | Wet, fibrous compost and mulch | Hard abrasive stone, exact cuts |

13. **Run a trommel near half its critical speed** (fact `scz-trommel`). Critical, rpm = 76.6/√(drum
    diameter in feet). At full critical speed the load rides round and never falls.

### Plugged: ask what's in the hole

14. **Pegging is stones wedged in holes. Blinding is damp fines coating or bridging them.** Sources
    mix the words, so look, then cure what you see.

| You see | Cause | Try, in order | Won't help |
|---|---|---|---|
| Stones tight in holes | Near-size, tapered or flaky feed | More stroke, or more speed, within the maker's chart; self-cleaning or tapered media; another opening or crusher setting | Water, heat |
| Film over wires, holes closing in | Clay or damp fines | Dry or wash the feed; self-cleaning wire, ball trays or heated decks; coarser cut; more stroke | A smaller hole |

15. **Wet or dry, not damp.** Wash screening below about 12 mm (fact `scz-wet`), with 0.8 to 1.4 m³
    of water a ton: 3 to 6 US gal/min for each short ton an hour.
16. **Choose media by what kills it.** Wears through: rubber, urethane or plate, with a larger
    opening for the same cut and the area worked again. Plugs: self-cleaning wire, or tapered rubber
    or urethane. Short of area: thin wire. Wrong top size: check for a hole first.

### Field checks, in this order

17. **Look:** is feed centered and full width? Any holes, loose cloth or broken springs?
18. **Measure stroke with a stroke card,** a printed gauge stuck on the box, at all four corners,
    empty and then loaded: some faults show only under load. It reads twice the amplitude. Fit it
    locked out, read it from outside the guards. Corners that differ mean a spring, load or frame
    fault.
19. **Get the bed while it runs, from outside the guards:** a photo of the discharge lip against
    marks painted on the side plate while it was locked out; check it by rule 6. Don't stop a loaded
    screen for it unless the maker allows that: the bed shifts as it coasts, and it must restart
    full.
20. **Test efficiency:** steady feed for 15 minutes. Then stop the feed belt loaded, let the screen
    run clear, and stop the overs and unders belts while they still carry steady flow. Lock out and
    take a full belt-width cut of each, well away from the thin tail. Short belts need a full-stream
    cutter. Wash and sieve at the reference size. Do three rounds.

### Worked examples

Each solved two ways. Numbers are made up; read your own factors from one maker's sheet.

- **Efficiency.** Passing 3/8 in.: feed 55%, overs 12%, unders 96%. y = 0.43/0.84 = 51.2%. Recovery
  = 0.512 × 0.96/0.55 = **89.3%**. By tons, on 100: 51.2 through holds 49.1 of the 55. Overall is
  85.3%, purity of overs 88%, of unders 96%.
- **Same area, different bed.** 250 tons/h of overs at 100 lb/ft³, 75 ft/min, 1/2 in. holes, 6 in.
  lost to rails. A 5 × 16 ft deck gives 250 × 20/(5 × 75 × 4.5) = **3.0 in.**, over the 2.0 limit.
  An 8 × 10 has the same area and gives **1.8**, but it's short. Look at an 8 × 16, which passes on
  bed and length. By volume: 83.3 ft³/min over 75 × 4.5 is 0.247 ft, the same 3.0 in.
- **Which deck.** 240 tons/h on a 6 × 16 two-deck, 88 ft² clear. The top must pass 192 tons/h at
  3.67 a square foot: 52 ft². The bottom must pass 108 at 1.045: **103 ft²**. It limits at 240 ×
  88/103.3 = **204 tons/h**. Check: 204.4 × 0.45/88 is 1.045.

```python
def efficiency(f, o, u):
    """Fractions passing the reference sieve in feed, overs, unders."""
    y = (f - o) / (u - o)  # share of feed going through the deck
    unders = y * u / f
    overs = (1 - y) * (1 - o) / (1 - f)
    return y, unders, overs, unders * overs


def bed_inches(overs_tph, lb_per_ft3, ft_per_min, clear_ft):
    return overs_tph * (2000 / lb_per_ft3) / (5 * ft_per_min * clear_ft)


y, unders, overs, overall = efficiency(0.55, 0.12, 0.96)
assert abs(unders - 0.893) < 0.001 and abs(overall - 0.853) < 0.001
assert abs(y * 0.96 + (1 - y) * 0.12 - 0.55) < 1e-9  # the balance closes
assert bed_inches(250, 100, 75, 4.5) > 4 * 0.5 > bed_inches(250, 100, 75, 7.5)
```

**Second checks:** does y match the belt scales? Does the bed thin toward the discharge? Is any deck
asked for over 95%?

## Mistakes

- **Finer cloth to stop oversize** when the cause is a hole.
- **Two people, one test, two efficiencies:** each used a different formula.
- **Speed as the first cure for a clay film.** A maker does advise more speed for plugged decks
  (fact `scz-speed`), and it can shake stones loose. A sticky film usually stays (judgment), and
  bearings wear.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Sampling | A person reaching to a moving belt or deck | `BLOCKER` | Lock out first |
| Efficiency | A figure with no formula or sieve size | `GAP` | Rules 1 and 2 |
| Bed | Area sized, bed depth never checked | `GAP` | Rule 6 |
| Factors | Base from one maker, factors from another | `GAP` | Rule 5 |
| Speed | Raised past the maker's chart | `BLOCKER` | Rules 10 and 11 |
| Test age | No test since media or feed changed | `DRIFT` | Rule 20 |

## Why

### Undersize recovery first

- **The advice:** report recovery and purity of unders, side by side.
- **The reason:** one is lost sales, the other rejected loads.
- **What others do, and why:** makers quote overs purity, which needs one sample.
- **What it costs:** three samples, not one.
- **When to choose differently:** scalping, where only the overs matter.

### Bed before area

- **The advice:** pick width from the bed, then length from the area, and at least twice the width.
- **The reason:** fines that never reach the cloth can't use the area you bought.
- **What others do, and why:** they compare square feet, the brochure figure.
- **What it costs:** a wider frame and feed box.
- **When to choose differently:** a light load on a fine cut, where the bed is thin anyway.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `scz-lockout` | Repairs at a mine | [30 CFR 56.14105](https://www.ecfr.gov/current/title-30/section-56.14105) | "only after the power is off, and the machinery or equipment blocked against hazardous motion" | 2026-12-29 | 2027-12-29 |
| `scz-deck` | Deck n from the top, a power | [UAF](https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/) | "C6 = 0.9(n-1) [equation 4-16]" | 2026-12-29 | 2028-12-29 |
| `scz-slot` | Three slot tables; the third gives 1.2 over 4:1 | [UAF](https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/) | "Rectangle >6 1.6 >25 1.4 3-4 1.15" | 2026-12-29 | 2028-12-29 |
| `scz-bed` | A looser bed rule | [Superior](https://superior-ind.com/knowledge-base/155-vibrating-screen-speed-stroke-setting-for-maximum-efficiency) | "a bed depth to media opening should be 4 to 6:1 at the discharge end" | 2026-12-29 | 2028-12-29 |
| `scz-fast` | Travel, another | [UAF](https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/) | "Incline screens having a 20 ° slope have travel rates of about 125ft/min." | 2026-12-29 | 2028-12-29 |
| `scz-hump` | Light load, worse cut | [UAF](https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/) | "At very low feed flow rates, screening efficiency increases with the feed rate." | 2026-12-29 | 2028-12-29 |
| `scz-bearing` | Speed and bearings | [Superior](https://superior-ind.com/knowledge-base/155-vibrating-screen-speed-stroke-setting-for-maximum-efficiency) | "if speed is increased by 10-percent, bearing life may be cut in half" | 2026-12-29 | 2028-12-29 |
| `scz-trommel` | Drum speed | [1992 paper](https://wtert.org/wp-content/uploads/2020/10/1992-National-Waste-Processing-Conference-01.pdf) | "50-60% of critical speed, after which it falls off sharply." | 2026-12-29 | 2028-12-29 |
| `scz-wet` | When to go wet | [UAF](https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/) | "Below 12 mm, wet screening using a low-pressure water spray is preferred" | 2026-12-29 | 2028-12-29 |
| `scz-speed` | A maker on plugging | [Superior](https://superior-ind.com/knowledge-base/155-vibrating-screen-speed-stroke-setting-for-maximum-efficiency) | "Obviously, if material is blinding or pegging, more speed is required." | 2026-12-29 | 2028-12-29 |
| `scz-counter` | Reversed rotation | [McLanahan](https://www.mclanahan.com/parts-and-service/inclined-screen) | "may have a tendency to plug screen openings with near size particles" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| University of Alaska Fairbanks, mill operator course | Theory, area, efficiency, bed | CC BY-SA 4.0; short quotes |
| Superior, McLanahan, Metso, Spaleck and Screen Technology Group | Speed, beds, machine types | Copyright; short quotes |
| 1992 waste-processing conference paper | Trommels | Copyright; short quotes |
| Electronic Code of Federal Regulations | Lockout | US government |

The makers' association handbook, whose chart most makers use, is sold and wasn't read, so no base
capacities are given. The machine and plugging tables and the 15 minutes are makers' claims and
judgment. No licensed or academic expert in the field has reviewed this.
