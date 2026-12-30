# Statics and strength

Read this for whether a part holds: reactions and frames, lifts and slings, beams, columns and
plates that buckle, combined stress, pressure in a shell, bolted joints, welds that crack over time,
and stress from a finite-element model.

`dynamics-and-vibration` takes loads that move, `engineering-calculations` units, safety factors and
who signs, and `shop-safety-program` in `manufacturing` the law on lifts. The rules assume you can
already draw a free body and find a bending stress. They say which method fits, and what makes a
right formula give a wrong answer.

## Rules

1. **Pick the method by a number, and write the number down.** Slenderness for a column, radius over
   thickness for a shell, length over depth for a beam, stress range for a weld.
2. **Draw the free body of the whole part first.** Reactions must balance the loads in three
   directions and about a point off the load line.
3. **Check buckling even when stress is low.** A static run in a stress program never reports it. A
   deep I-beam rolls over sideways if nothing holds its squeezed flange: a 20 ft W8×18 loaded in the
   middle passes on yield at two to three times what it may carry. A hoist or a hanging load isn't a
   brace. A post that carries a load and also bends uses up its strength twice, so add the two
   shares.
4. **A lifting device, a pressure vessel or a building frame has its own code,** and often needs a
   licensed engineer's seal. Say so with the answer.

### Which method, and where it stops

| Method | Good when | Stops when |
|---|---|---|
| Simple beam | Length over 20 × depth (fact `sas-beam`), its squeezed flange held sideways | Under 10: add shear. Flange free: it can roll over far below yield (fact `sas-ltb`) |
| Euler column | Critical stress at most half of yield (fact `sas-euler`): KL/r over 126 for 36 ksi steel, 107 for 50 | Shorter: use Johnson |
| Shell in compression | With a knockdown factor, 0.68 at r/t = 50, 0.58 at 100, 0.47 at 200 | Ever used without one: real shells failed at a tenth of theory (fact `sas-shell`) |
| Flat plate, buckling factor 4 | Long, all four edges hinged | One edge free: about 0.43 for steel. Books that print 0.46 used a Poisson ratio of 0.25 |
| Hoop stress pr/t | r/t of 10 or more, on the mean radius | Ends, nozzles, thick walls |
| Von Mises | First yield in a ductile metal | Fatigue, buckling, brittle metal |

### Lifts

5. **Ask whether a sling angle is from the horizontal or the vertical.** The federal rule allows
   either (fact `sas-angle`). From the horizontal, leg tension is the load share over the sine: 1.15
   times at 60°, 1.41 at 45°, 2.00 at 30°. A national laboratory's rigging workbook says to avoid
   angles under 45° (fact `sas-flat`).
6. **Four stiff legs don't share.** Statics can't solve it, and two legs may carry nearly
   everything. **So size each leg as if two opposite legs carry the whole load,** with the hook
   where it will really be. Use the sling maker's table, and a qualified rigger for anything
   unusual. A spreader bar is a column, and a lifting beam can roll over: an engineer designs both.

### Bolted joints

7. **Torque gives a range of preload, not a number:** ±35% dry, ±25% oiled, unless you have tests
   (fact `sas-preload`). Take 5% more off for settling.
8. **Use the lowest preload to check that the joint stays shut, and the highest to check the bolt.**
   Oil on the threads at the same torque can yield the bolt (fact `sas-oil`).
9. **Don't add the outside load to the preload.** While the joint is shut, the bolt sees preload
   plus a fraction of it, often about a quarter in steel.

### Welds and fatigue

10. **Stronger steel doesn't make a weld last longer** (fact `sas-grade`). Stress range governs,
    since the weld toe is already near yield (fact `sas-residual`). Cut the range, move the weld to
    a quieter place, or dress the toe.
11. **Life goes as one over the range cubed:** 10% less range, 37% more life (fact `sas-cube`). Weld
    curves take the full range, not the amplitude. That slip is a factor of 8.
12. **A few overloads cancel the safe limit.** Cracks have come with 0.01% of cycles over the
    threshold (fact `sas-exceed`). Count start and stop cycles, then count everything. Real sums
    scatter, so plan on half the life they give (`fatigue-and-fracture`).

Bridge values from a 2016 federal manual, for life N = A/S³ with S in ksi. They already hold 97.5%
survival. Check the edition in force before designing to them:

| Detail category | A, × 10⁸ | Threshold, ksi |
|---|---|---|
| A | 250 | 24 |
| B | 120 | 16 |
| C | 44 | 10 |
| D | 22 | 7 |
| E | 11 | 4.5 |
| E′ | 3.9 | 2.6 |

### Finite-element stress

13. **Check deflection against a beam formula before reading any stress.**
14. **A sharp inside corner has no true peak.** Finer mesh, higher stress, without end (fact
    `sas-singular`). Model the radius, use a weld method, or read at a fixed distance from the
    corner that stays put as the mesh shrinks. A distance counted in elements creeps toward the
    corner.
15. **Never model a welded frame without its welds and call the stress safe.** One published feeder
    study left them out, and its crack was at a weld (fact `sas-feeder`).
16. **Know the element.** Plain eight-node bricks are too stiff in bending (fact `sas-brick`), and
    averaged nodal stress hides jumps. The program checks no units.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A stiff 60 kN plate on four legs,** hook a little off center, leg 1 made 10 mm short. A quarter
  share over the sine says 20.2 kN. With perfect legs the worst is 26.7, and with the short one
  **36.0 kN**. Two legs carrying it all would take 44.4, so that's the figure to buy for.
- **A gusset on a vibrating frame,** category E: 3.5 ksi range for 16 hours a day at 900 rpm, and
  four starts or stops a day of 40 cycles at 14 ksi. The running range is under the 4.5 threshold,
  so it looks endless. Counting everything, the sum reaches 1 in **29 days**, so plan on 14. Measure
  the ranges.
- **An M20 bolt at 400 N·m dry** in a 40 mm steel grip. The nominal preload is 100 kN. The joint may
  open at **80.5 kN** of outside load, from the lowest preload of 61.8.

Weld life with mixed ranges, to adapt:

```python
def weld_life_days(a, threshold, per_day):
    """a in ksi^3; per_day is [(stress range in ksi, cycles per day), ...]"""
    if max(s for s, _ in per_day) <= threshold:
        return float("inf")  # only when no range at all is over it

    return 1 / sum(n * s**3 / a for s, n in per_day)


days = weld_life_days(11e8, 4.5, [(3.5, 900 * 60 * 16), (14.0, 160)])
assert 29 < days < 30
```

## Mistakes

- **A column's end taken as fixed** because it's welded. If the support can turn, it isn't.
- **In-plane stresses only.** When both have the same sign, the largest shear is out of the plane
  (fact `sas-mohr`).
- **A slit or stitch-welded tube in torsion** counted as closed. It loses almost all its stiffness.
- **An angle from a plain arctangent.** Use the two-argument form.
- **A bending-moment sign from software,** taken without checking which way it calls positive.
- **A factor of safety on yield,** offered for a part that cycles.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Lift | Four rigid legs each given a quarter | `BLOCKER` | Rule 6 |
| Buckling | Compression, or a beam with its flange free, and no buckling check | `BLOCKER` | Rules 1 and 3 |
| Fatigue | A cycling weld judged on yield strength | `BLOCKER` | Rules 10 to 12 |
| Mesh | A peak stress quoted at a sharp corner | `BLOCKER` | Rule 14 |
| Bolts | One preload used for both checks | `GAP` | Rule 8 |
| Code | A coded item with no code or engineer named | `GAP` | Rule 4 |

## Why

### Count the starts and stops

- **The advice:** measure one full start, run and stop with a strain gauge at the weld.
- **The reason:** a frame that runs under its safe limit can be killed by the seconds when it isn't
  running.
- **What others do, and why:** they check the running load, because that's the one on the drawing.
- **What it costs:** a day with gauges, against a frame that cracks in a month.
- **When to choose differently:** a machine that never crosses a resonance.

### Preload as a range

- **The advice:** carry a low and a high value through every check.
- **The reason:** one side opens the joint and the other breaks the bolt. The middle fails neither,
  on paper.
- **What others do, and why:** a table's torque works on ordinary joints with room to spare.
- **What it costs:** doing the sum twice.
- **When to choose differently:** measured bolt stretch or a calibrated wrench on a tested joint
  narrows the range.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sas-ltb` | Beams buckle sideways and twist | [FHWA-NHI-15-044, section 4.5.1](https://www.fhwa.dot.gov/bridge/pubs/nhi15044.pdf) | "the mode of buckling is often referred to as lateral-torsional buckling (LTB)" | 2026-12-30 | 2028-12-30 |
| `sas-beam` | Where simple beams hold | [MIT 2.080J text, 2013](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/2_080j_f13_coursetextbook.pdf) | "10 develop considerable shear stresses in addition" | 2026-12-29 | 2028-12-29 |
| `sas-euler` | Where Euler holds | [Purdue ME 323, lecture 42](https://purdue.edu/freeform/me323/wp-content/uploads/sites/2/2019/12/Lecture42_annotated.pdf) | "the critical stress for Euler buckling is at least half the yield strength" | 2026-12-29 | 2028-12-29 |
| `sas-shell` | Shells fail far under theory | [NASA/SP-8007, rev. 2, 2020](https://ntrs.nasa.gov/api/citations/20205011530/downloads/20205011530%20Rev%202FINALa%201-2023.pdf) | "Not only did cylinders buckle at loads sometimes as low as 10 percent of the theoretical values" | 2026-12-29 | 2028-12-29 |
| `sas-angle` | Two ways to state an angle | [29 CFR 1910.184](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.184) | "inclination of a leg or branch of a sling measured from the horizontal or vertical plane" | 2026-12-29 | 2027-12-29 |
| `sas-flat` | Flat sling angles | [Brookhaven, Basic Rigging Workbook](https://training.bnl.gov/demo/BasicRiggingWorkbook.pdf) | "Avoid rigging loads where angle is less than 45°" | 2026-12-29 | 2028-12-29 |
| `sas-preload` | Scatter under torque control | [NASA-STD-5020B](https://standards.nasa.gov/system/files/tmp/NASA-STD-5020B%20Revalidated%201-5-2026.pdf) | "25 percent for fasteners lubricated at assembly and 35 percent for non-lubricated and as-received fasteners" | 2026-12-29 | 2028-12-29 |
| `sas-oil` | Less friction, more stretch | [Sandia, SAND2008-0371](https://www.osti.gov/servlets/purl/929124) | "A low nut factor gives a higher preload and clamping force but puts the bolt closer to yield" | 2026-12-29 | 2028-12-29 |
| `sas-grade` | Grade doesn't help a weld | [FHWA-NHI-16-016, 2016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | "the minimum or maximum expected fatigue life was generally the same for all grades of steel" | 2026-12-29 | 2028-12-29 |
| `sas-residual` | Already at yield | [FHWA-NHI-16-016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | "The magnitude of the residual stress local to the weld is equal to the yield strength of the base metal." | 2026-12-29 | 2028-12-29 |
| `sas-cube` | A small cut pays | [FHWA-NHI-16-016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | "a 10 percent reduction in the stress range results in a 37 percent increase in fatigue life" | 2026-12-29 | 2028-12-29 |
| `sas-exceed` | Rare overloads crack | [FHWA-NHI-16-016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | "Several transverse stiffeners demonstrated cracking with exceedance rates as low as 0.01 percent." | 2026-12-29 | 2028-12-29 |
| `sas-singular` | No peak at a sharp corner | [Jefferson Lab, 2019](https://www.jlab.org/sites/default/files/physics/ansys/Stress%20Concentration%20or%20Singularity.pdf) | "For linear elastic analysis, the finer the mesh, the higher the stress in the singularity." | 2026-12-29 | 2028-12-29 |
| `sas-feeder` | A model with no welds | [Feeder failure study, 2024](https://openaccess.marmara.edu.tr/bitstreams/d5bea0ed-4ff8-40a3-bfb9-295ecb4c24c9/download) | "simplifications based on the elimination of welds, bolt holes, nuts, washers, fillets, radii, and some other details" | 2026-12-29 | 2028-12-29 |
| `sas-brick` | The plain brick element | [CalculiX manual 2.24](https://www.dhondt.de/ccx_2.24.pdf) | "the element tends to be too stiff in bending, e.g. for slender beams or thin plates under bending" | 2026-12-29 | 2028-12-29 |
| `sas-mohr` | The third stress | [Roylance, MIT 3.11](https://web.mit.edu/course/3/3.11/www/modules/trans.pdf) | "The Mohr’s circle procedure is not capable of finding principal stresses for three-dimensional stress states" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [FHWA-NHI-16-016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | Weld fatigue and the table | US government |
| NASA and Sandia, in the table | Shells and bolted joints | US government |
| University course notes, in the table | Beams, columns, stress | Short quotes; MIT's are CC BY-NC-SA |

The current bridge code, European and offshore weld curves, and the crane and vessel codes are sold
and weren't read. The torsion mistake is from memory. No structural engineer has reviewed this.
