# Fatigue and fracture

Read this for parts that crack or snap: fatigue life beyond welds, notches, mixed and out-of-phase
loads, crack growth and inspection intervals, cold brittle steel, hydrogen, creep, and working out
why a part broke.

It builds on `statics-and-strength`, which holds stress and the weld fatigue categories,
`engineering-materials`, the calculus in `applied-mathematics`, and `probability-and-statistics`.
`machine-design` takes shafts and bearings, `dynamics-and-vibration` finds the load that moves,
`designing-experiments` plans a test, and `shop-safety-program` covers lifting gear.

## Rules

1. **A crack in something that holds people, a lift, pressure or a road vehicle stops it now.** Take
   it out of service. Only a qualified engineer or the owner's inspector puts it back, and no
   calculation from here does.
2. **Choose by the stage.** No crack and mostly elastic: stress-life. Yielding at the notch:
   strain-life. A crack found or assumed: fracture mechanics.
3. **Give life as a range.** Scatter of 3 to 10 times is normal, and wider where the curve is flat
   (fact `fft-scatter`).

### Life before a crack

4. **Bring the lab limit down to the part.** Half of tensile strength is a polished lab bar at
   50% survival. Machined, 80 mm, at 99% survival, 700 MPa steel drops from 350 to about 172 MPa.
   The stronger the steel, the more a rough or forged skin takes back.
5. **Use the notch's local stress, then mean stress.** A tensile mean shortens life, and pressing it
   out by peening helps only until something yields it away.
6. **Past 10⁷ cycles, high-strength steel may have no limit.** Above about 1,200 MPa it can crack
   from an inclusion inside. Aluminum never had one. In one study bars broke inside under 10¹⁰ (fact
   `fft-giga`). At 15 Hz, 10⁸ takes 77 days.
7. **Corrosion erases the limit.** Bare welded steel in seawater loses about a factor of 3 in life
   and has no safe stress (fact `fft-sea`). Wet slurry and acid wash act the same way, so protect
   the surface first. Fretting under a clamp or a press fit does it with no water.
8. **Count cycles by rainflow, never by peaks,** and keep the largest cycle: join the record's end
   to its start at the highest peak.
9. **A damage sum of 1 isn't a safe line.** Sums scatter, so use 0.5: halve the life
   `statics-and-strength` gives.
10. **Out-of-phase loads can hurt more than their von Mises stress shows.** A von Mises range can be
    flat while the principal directions swing, and the turning is what does harm (fact `fft-phase`).
    For welds, the International Institute of Welding's limit is 0.5 out of phase, against 1 in
    phase (fact `fft-iiw`). Use a critical-plane method.

### Life with a crack

11. **Write units beside the growth constant.** 1 MPa√m is 31.6 N/mm^1.5, and the law cubes it, so
    one slip is a factor of 31,600 in life.
12. **Check two failures, and report the lower stress:** brittle fracture, and yield of what metal
    is left. In tough steel the net section goes first (fact `fft-net`).
13. **A thin test sample flatters toughness** (fact `fft-thin`). A valid plane-strain test needs a
    thickness of 2.5 × (toughness ÷ yield)². If it's under that, the result is a value for that
    thickness only.
14. **None found: start from what inspection can miss. One found: its size plus sizing error.** NASA
    counts a size as found only at 90% probability with 95% confidence (fact `fft-pod`): for wet
    fluorescent magnetic particle work on thicker parts, a surface crack such as 0.97 mm deep and
    9.6 mm long. That's flat, etched test pieces, so expect to miss bigger ones on a rough weld.
15. **Inspect at half the growth time or less,** counted from that missed size, and divide by a
    factor for scatter, commonly 2 or 3.
16. **One overload can hide the danger.** It may stop a crack for a while (fact `fft-slow`), so
    growth measured after it isn't the normal rate.
17. **Leak before break must be shown:** the crack that goes through the wall has to be shorter than
    the one that bursts it, with a leak that someone will notice. It needs a pressure engineer.

### Cold, hydrogen and heat

18. **Charpy energy is a grade check, not a design value.** The test is an impact, so slowly loaded
    steel stays tough colder than its Charpy curve. For 50 ksi steel the shift is 140 °F (fact
    `fft-shift`), so US bridge steel is tested warmer than it serves (fact `fft-bridge`). **Real
    impact takes that credit away,** and by 140 ksi yield it's almost gone.
19. **Hydrogen cracks hours or days after the load.** Suspect it in plated steel over 39 HRC or
    welds over 350 HV. Baking works only before cracks start (fact `fft-bake`), so bake soon after
    plating.
20. **Above about 0.35 of the absolute melting point, time breaks parts.** Carbon steel creeps from
    about 370 °C. Use rupture data at the real temperature.

### Reading a break

21. **Don't touch the faces together** (fact `fft-mate`). Then, in order: make safe, photograph as
    found, mark position, keep dry, look by eye and low power, sample deposits, clean gently first
    (fact `fft-clean`), and cut last. In a dispute, nothing is cut until all sides agree.
22. **Read the face, then prove it.** Smooth with curved beach marks is fatigue. Steps at the edge
    mean several starts, so a high local stress. A small final zone means a low load, a large one a
    high load. Chevrons point back to the start. Grains like sugar: hydrogen, temper, creep or
    corrosion. No beach marks doesn't rule fatigue out.
23. **Name the cause above the crack:** why was the stress, the notch or the metal that way? The lab
    says how it broke, seldom why.

### Which method, and where it stops

| Method | Good when | Stops when |
|---|---|---|
| Stress-life, Goodman | Over 10⁴ cycles, elastic | Notch yields; brittle metal; corrosion |
| Neuber with strain-life | Notch yields, 10² to 10⁵ | Whole section yields; heat |
| Rainflow and damage sum | One main stress direction | Load order matters; directions turn |
| Paris law | Middle growth rates, long crack | Near threshold, short cracks, near fracture |
| Fracture toughness | Plastic zone small, thick part | Thin or tough: use an elastic-plastic method |

### Worked examples

Each was solved two ways. The numbers are made up.

- **Inspection time.** A 4 mm edge crack in a plate over a meter wide (200 mm: 4 h), 90 MPa from
  zero, toughness 70 MPa√m. Breaks at 154 mm. With the BS 7910 bound, C = 1.65 × 10⁻¹¹ (fact
  `fft-paris`), it takes 282,000 cycles, 5.2 h at 15 Hz. The average for S355 steel gives 19.2 h.
  Use the bound, and stop the machine.
- **Which fails first.** A 200 mm wide plate with a 60 mm central crack, toughness 100 MPa√m, yield
  355 MPa. Fracture needs 307 MPa, net yield 248, so it yields first. A valid test of that toughness
  would take a sample 198 mm thick.
- **Notch.** Elastic stress 442 MPa, K′ 1,100, n′ 0.14: Neuber gives 387 MPa and 0.00246 strain.

```python
import math

SPAN = 1.12 * 90 * math.sqrt(math.pi)  # geometry factor x stress range, MPa
START, TOUGH = 0.004, 70  # m, MPa*sqrt(m)
crit = (TOUGH / SPAN) ** 2

def closed(c: float, m: float) -> float:
    p = m / 2 - 1
    return (START**-p - crit**-p) / (p * c * SPAN**m)

def stepped(c: float, m: float, n: int = 20_000) -> float:
    grow = (crit / START) ** (1 / n)
    mids = (START * grow ** (i + 0.5) for i in range(n))
    return sum(a * math.log(grow) / (c * (SPAN * math.sqrt(a)) ** m) for a in mids)

# printed for N/mm^1.5 and mm
for small, m, hours in ((5.21e-13, 3, 5.23), (8.41e-14, 3.08, 19.2)):
    c = small * 1000 ** (m / 2) / 1000
    assert math.isclose(closed(c, m), stepped(c, m), rel_tol=1e-5)
    assert math.isclose(closed(c, m) / 15 / 3600, hours, rel_tol=0.005)
```

### Second checks

- Put the answer beside the service record: has the part already outlived it?
- Double the stress: life should fall by 8 or more. If it doesn't, find why.

## Mistakes

- "It never saw more than half of yield, so it can't be fatigue."
- Taking a life of years for a crack at 10 Hz: often a unit slip.
- Buying stronger steel to cure a crack at a notch, weld or rusty surface.
- Grinding out a crack and calling it fixed, with the cause still there.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Cracked and in use | A known crack in a lift, vessel, guard or vehicle | `BLOCKER` | Out of service; qualified engineer |
| Growth units | Constant with no units | `BLOCKER` | State them; convert once more by hand |
| Start size | Zero, or smaller than a crack found | `GAP` | The larger of found and missable |
| Endless life | "Infinite" past 10⁷, or when wet | `GAP` | Extend the curve; protect the surface |
| Phase | One von Mises range for turning loads | `GAP` | Critical plane or the weld code |
| Cold use | Impact loading with bridge-style credit | `GAP` | Test at or below the coldest service |
| Evidence | Faces cleaned or joined, no photographs | `DRIFT` | Bag the parts; write what was lost |

## Why

### Start from the crack you could have missed

- **The advice:** begin at the larger of the crack found and the one inspection can miss.
- **The reason:** most growth time is spent small. From 2 mm the example lasts 1.5 times as long.
- **What others do, and why:** say "no cracks found" and restart the clock, because it's simple.
- **What it costs:** shorter intervals, or a better method shown on real cracks.
- **When to choose differently:** where one part can break safely and be seen, a visual round may
  do.

### Keep the faces apart

- **The advice:** keep the halves separate, dry and untouched until someone trained has looked.
- **The reason:** contact smears the marks that tell fatigue from overload.
- **What others do, and why:** fit them together, to see that nothing is missing. Photographs do it.
- **What it costs:** a bag, a box, and some patience before the repair.
- **When to choose differently:** if holding the parts puts anyone at risk, safety comes first.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fft-scatter` | Lives scatter more as the curve flattens | [MIT, fatigue notes](https://web.mit.edu/course/3/3.11/www/modules/fatigue.pdf) | "we must expect more variability in the lifetimes as the S − N curve becomes flatter" | 2026-12-29 | 2028-12-29 |
| `fft-giga` | Breaks from inside, under 10¹⁰ | [ISIJ International, 2021](https://www.jstage.jst.go.jp/article/isijinternational/61/1/61_ISIJINT-2020-212/_html/-char/en) | "revealed internal fractures originating from oxide-type inclusions" | 2026-12-29 | 2028-12-29 |
| `fft-paris` | BS 7910's bound, air, R under 0.5: 5.21 × 10⁻¹³ for N/mm^1.5 and mm, m = 3 | [Devine and others, 2026](https://strathprints.strath.ac.uk/97396/7/Devine-etal-FFEMS-2026-High-strength-steel-fatigue-crack-growth-database.pdf) | "the BS7910 linear approximation provides a conservative estimate of the FCG behavior" | 2026-12-29 | 2028-12-29 |
| `fft-sea` | Seawater cuts life by 3 and ends the limit | [TWI, 2005](https://twi-global.com/technical-knowledge/published-papers/corrosion-fatigue-of-welded-c-mn-steel-risers-for-deepwater-applications-a-state-of-the-art-review-june-2005) | "the fatigue life is reduced by a factor of about 3 and the fatigue limit disappears" | 2026-12-29 | 2028-12-29 |
| `fft-phase` | Turning strain directions shorten life | [You and Lee, 1996](https://doi.org/10.1016/0142-1123%2896%2900002-3) | "decrease of fatigue life under out-of-phase strains was caused by the changing direction of principal strains" | 2026-12-29 | 2028-12-29 |
| `fft-iiw` | Weld limit falls to half out of phase | [Ng and others, 2024](https://eprints.whiterose.ac.uk/211424/3/Fatigue%20Fract%20Eng%20Mat%20Struct%20-%202024%20-%20Ng%20-%20Multiaxial%20fatigue%20assessment%20of%20welded%20joints%20%20A%20review%20of%20Eurocode%203%20and.pdf) | "is 1 for in-phase fatigue loading and 0.5 for out-of-phase fatigue loading" | 2026-12-29 | 2027-12-29 |
| `fft-net` | Tough steel fails by net-section yield | [FHWA-HIF-18-047](https://www.fhwa.dot.gov/bridge/steel/pubs/hif18047.pdf) | "from a brittle fracture mode to a ductile tension fracture mode on the net section" | 2026-12-29 | 2028-12-29 |
| `fft-thin` | Thin samples overstate toughness | [MIT, fracture notes](https://web.mit.edu/course/3/3.11/www/modules/frac.pdf) | "using too thin a specimen in measuring toughness will yield an unrealistically optimistic value" | 2026-12-29 | 2028-12-29 |
| `fft-pod` | What "reliably detected" means | [NASA-STD-5009C](https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf) | "can be detected with at least 90% POD with 95% confidence" | 2026-12-30 | 2027-12-30 |
| `fft-slow` | An overload can stall a crack | [Damage Tolerant Design Handbook](https://afgrow.net/applications/DTDHandbook/sections/page5_2_1_0.aspx) | "the crack virtually stopped growing during many cycles" | 2026-12-29 | 2028-12-29 |
| `fft-shift` | Shift in °F is 215 less 1.5 × yield in ksi | [FHWA-HIF-16-002, vol. 1](https://rosap.ntl.bts.gov/view/dot/42712/dot_42712_DS1.pdf) | "calculate a temperature shift between the static and impact transition curves" | 2026-12-29 | 2028-12-29 |
| `fft-bridge` | Bridge Charpy tests run warmer than service | [FHWA-HIF-16-002, vol. 1](https://rosap.ntl.bts.gov/view/dot/42712/dot_42712_DS1.pdf) | "CVN test temperatures that are higher than the actual service temperatures in bridges" | 2026-12-29 | 2028-12-29 |
| `fft-bake` | Baking works only before cracking | [NASA, hydrogen embrittlement](https://ntrs.nasa.gov/api/citations/20160005654/downloads/20160005654.pdf) | "if the materials have not yet started to crack, the condition may be reversed" | 2026-12-29 | 2028-12-29 |
| `fft-mate` | Never touch mating faces together | [FBI Laboratory, metal analysis](https://fbilabqsd.fbi.gov/file-repository/chemistry/metal-220-10-analysis-for-failure-damage-and-fracture.pdf) | "should not be brought into contact with each other" | 2026-12-29 | 2027-12-29 |
| `fft-clean` | Clean gently first | [FBI Laboratory, metal analysis](https://fbilabqsd.fbi.gov/file-repository/chemistry/metal-220-10-analysis-for-failure-damage-and-fracture.pdf) | "using methods that progress from least to most aggressive" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| FHWA, NASA and FBI documents | Cold steel, detection, hydrogen, evidence | US government work |
| MIT notes, TWI, ISIJ, Ng, the multiaxial review, AFGROW | Scatter, water, long life, phase, overloads | Read free; short quotes |
| Devine 2026; NASA RP-1123 | Growth constants; factors | CC BY; US |

Not read: the institute's recommendations, BS 7910 or any test standard. The 1.65 × 10⁻¹¹ bound is
for air and R under 0.5, not for as-welded joints or slurry. Rules with no fact are common practice
or my judgment. No failure analyst or licensed engineer has reviewed this.
