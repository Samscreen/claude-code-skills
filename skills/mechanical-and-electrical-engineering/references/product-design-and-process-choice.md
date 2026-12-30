# Product design and process choice

Read this for turning a customer's words into a part: requirements, picking a concept, design
reviews, weld or bend, replacing a casting with a weldment, cutting a part's cost without weakening
it, a part that keeps breaking in use, choosing cast, forged, molded, machined or printed,
prototypes, warnings.

`machine-design` holds shafts, bolts and bearings; `engineering-materials` alloys and indexes;
`fatigue-and-fracture` weld life; `reliability-and-risk` failure mode tables; `engineering-drawings`
tolerances; `quoting-and-selling` prices. It builds on stress and strain (`statics-and-strength`),
natural frequency (`dynamics-and-vibration`) and margins (`engineering-calculations`).

## Rules

### The basics

- **Find out what it must do before deciding what it is.**
- **A requirement has a number, a limit and a test.** "Strong enough" has none.
- **Most cost is chosen early,** by the shape, the count of parts and the process. NASA's handbook
  shows 75% (fact `pdp-early`). Others question such figures, so use the idea.
- **A licensed engineer signs** what a building, a lift, a pressure part or people's lives rest on.

### What to measure first

| The job | Measure or ask first | Because |
|---|---|---|
| A new part | Load, how often, where it lives, what it touches, how many | Each can change the process |
| Weld or bend | Thickness, flange heights, inside radius, brake length | They decide if it bends at all |
| Casting to weldment | What limits it: stiffness, strength, shaking or wear? | Each gives a different thickness |
| Cut the cost | Cost by step: material, cutting, welding, machining, paint | The dear step is rarely the metal |
| Keeps breaking | Where, after how many hours, the broken face, the real load | Same place, same hours means design |

### From words to a release

1. **Write each need as a test.** "Easy to move" becomes "one person lifts it by two handles, under
   16 kg, weighed". Ask of each what happens if it's dropped.
2. **Sketch at least three concepts before judging one.** The first is rarely the best.
3. **Drop what fails a must. Score the rest,** on weights set beforehand. If moving one weight by a
   step changes the winner, it's a tie: build the part that decides it.
4. **Review three times: concept, before release, before tooling.** Bring someone who'll make it and
   someone who didn't draw it. Ask what's the worst load, how it fails, how it's held, lifted and
   cleaned, and what's untested.
5. **For each part write its job, how it fails, what happens then, and the test that would show it**
   (`reliability-and-risk`).
6. **Take the factor of safety from the code** for that product. With none, cover unknown load,
   metal scatter and what failure costs. **No factor fixes a wrong load,** resonance, buckling or a
   weld edge in fatigue.
7. **Ask of each part:** does it move against its neighbor, need a different material, or come apart
   later? Three noes, and it joins its neighbor (fact `pdp-parts`). By the assembly index, 5 needed
   parts × 3 seconds ÷ 142 seconds is 11%. Cut it to 61 seconds and it's 25%.
8. **Pick material by the ratio the job needs,** then by what you can buy, cut and join. In plain
   pull, steel, aluminum and titanium nearly tie on stiffness per weight; in a flat plate that
   bends, aluminum wins. Stronger steel is no stiffer, and welds in it last no longer in fatigue
   (fact `pdp-grade`).
9. **For the best design, write what to cut and every limit,** then find which limit it leans on.
   Question that one. If none binds, look for a limit you forgot.
10. **A prototype answers a question it could fail.** Say the question and the failing number first.
    Eight with no failures over one life shows 69% reliable, at 95% confidence. Over two lives, with
    wear-out like past parts' (Weibull shape 2), 91%. A printed part doesn't prove a cast one.
11. **One released revision.** If the new part won't fit where the old one did, give it a new
    number. Ask for the roughest finish and widest tolerance that work.

### Which process

**Check the metal first,** then the quantity. Unsourced figures are our judgment. Get two quotes.

| Process | Works in | Tends to win at | Holds, unmachined | Limits |
|---|---|---|---|---|
| Cut and bend | Steel, stainless and aluminum soft enough to bend; not cast iron | 1 to thousands | A bend: 0.5 mm in sheet, 1.6 in plate | Closed or deeply curved shapes |
| Weld | Weldable steel, stainless, aluminum; cast iron only as a repair | 1 to hundreds | 1 to 3 mm | Heat pulls it; edges crack in fatigue |
| Machine | Nearly any metal; hardened steel mostly ground | 1 to hundreds; bar-fed turned parts, thousands | 0.05 mm | Parts that become mostly chips |
| Sand cast | Iron, steel, aluminum, bronze | 50 up; 1 with a printed mold | 0.7 to 2 mm (fact `pdp-cast`), more if big | Thin walls |
| Investment cast | Steel, stainless, nickel, aluminum, bronze | 20 to thousands, small | 0.1 to 0.4 mm | Big parts |
| Forge | Steel, aluminum, titanium; **not gray iron** | Open die, 1 up; closed, 1,000 up | Stock to machine; about 1 mm | Deep hollows |
| Stamp | Sheet that stretches | 10,000 up | 0.05 to 0.5 mm | Any change |
| Die cast | Zinc, aluminum, magnesium, some brass; **not steel or iron** (fact `pdp-die`) | 5,000 up | 0.05 to 0.6 mm | Holds pores |
| Press and sinter | Iron, steel or bronze powder | 10,000 up, small | 0.05 to 0.1 mm | Side holes; holds pores |
| Extrude | Aluminum; steel at few shops | Hundreds of meters up | 0.2 to 0.5 mm | One shape along its length |
| Mold | Plastic only | 5,000 up; hundreds in an aluminum tool | 0.1 to 0.3 mm | Uneven walls; it creeps under load |
| Print | Plastic; some steels, aluminum, titanium | 1 to 100 | 0.2 to 0.5 mm | Weak across layers |

- **The tool breaks even at tool cost ÷ the saving on each.** Made up: laser and bend, $300 a lot
  and $18 each; cast, $7,500 and $9; stamped, $55,000, $100 a lot to set the die, and $2.50. In one
  lot casting beats bending past 800, and stamping beats casting at 7,324. For 1,500, cast: $21,000
  against $27,300 and $58,850. **For 1,500 a year for five years in 15 lots they tie:** $75,000
  cast, $75,250 stamped, before interest on $55,000. **A tie is no reason to buy a die.** Ask how
  many, ever, in what lots, and whether it will change.
- **Keep walls even.** By Chvorinov's rule, freezing time goes with (volume ÷ surface)² (fact
  `pdp-freeze`). Beside a 15 mm wall, a 40 mm thick pad takes about 7 times as long, and a round 40
  mm boss up to about twice. Either can leave a hole inside. Molded plastic sinks there too.

```python
def cost(n, lots=1):
    stamp = 55000 + 100 * lots + 2.5 * n
    return {"bend": 300 * lots + 18 * n, "cast": 7500 + 9 * n, "stamp": stamp}


def best(n, lots=1):
    c = cost(n, lots)
    return min(c, key=c.get)


assert [best(n) for n in (500, 1500, 9000)] == ["bend", "cast", "stamp"]
assert best(7500, 15) == "cast"
first = next(n for n in range(1, 9999) if cost(n)["stamp"] < cost(n)["cast"])
assert first == 7324
```

**One part:** get it right once; file and shim. **A hundred:** a jig, a program, slots and tabs;
check first and last. **Ten thousand:** tooling, seconds each, any part fits any other, a trial run
on the real tool.

### Job 1: weld it or bend it?

A channel in 6 mm plate, made up. Bent: 25 minutes' setup, 3 each. Three strips welded: 10 and 22.

1. **Can it bend?** Check flange height, inside radius, tonnage and length
   (`plate-and-sheet-forming`).
2. **Time it.** One: 28 minutes against 32. Ten: 55 against 230. Bending saves 19 minutes a part for
   15 more of setup, so it wins from the first. **Check** the times on a real one.
3. **Weld instead** for a box, unlike thicknesses, or a flange too short to grip. Keep welds away
   from the most bent, most shaken spot.

### Job 2: replace a casting with a weldment

A gray iron base, 25 mm walls, made up. Iron's stiffness is 100 GPa, steel's 205.

1. **Ask what kind of stiffness.** A flat wall that bends goes by thickness cubed: 25 × (100/205)^⅓
   = **19.7 mm**, 14% lighter. A box that bends as a whole goes by thickness: 12.2 mm, 47% lighter.
   Check: 205 × 19.7³ equals 100 × 25³. "Steel is twice as strong, so 10 mm" fails both. Ribs let a
   thin wall act stiff.
2. **Expect more shaking.** In Bureau of Mines tests, steels damped less than cast irons (fact
   `pdp-damp`): at one low stress they lost 0.2% to 2% of their energy a swing, flake iron 6% to
   16%. A weldment's joints add some back.
3. **Then draw it as a weldment.** No copied bosses or ribs: tabs, bends, few welds. Stress relieve
   before machining, if it must stay true. Iron slides well on iron; steel needs a liner there.
4. **Check** the first one by deflection under a known load, beside the old casting.

### Job 3: cut the cost, keep the strength

1. **Going thinner in stronger steel** is the usual offer. Take a plate bent across its thickness,
   from 10 mm at 250 MPa yield to 8 mm at 350. Bending stress rises 1.56 times and stress over yield
   1.12, it sags 1.95 times as far, and welds last about a quarter as long. **It's weaker in all
   three.** In plain pull, stress over yield falls 11%, but welds still last about half as long.
2. **Change the shape instead.** A flat 100 × 10 mm strip made 5 mm thick, with a 20 mm lip down
   each side, has 70% of the metal and 3.6 times the stiffness. Stress at the lips' edges is 5%
   higher, so it isn't stronger. Adding up slices gives the same.
3. **Look past metal:** fewer welds, one thickness, one bolt size, standard stock, wider tolerances.
4. **Load both to failure** before switching, behind a shield, and tell the customer.

### Job 4: it keeps breaking

1. **Take it out of service, and lock it out.** Keep the pieces, dry and apart. Beach marks mean
   fatigue, a stretched lip overload, a flat sparkling face brittle.
2. **Measure the load and the natural frequency** before touching thickness.
3. **Don't stiffen blindly.** Made up: an arm rings at 12 Hz on a 16 Hz machine, so motion is about
   1.3 times static. Make it 1.8 times stiffer and it rings at 16.1: resonance. Even 3.5 times
   stiffer, at 22.4 Hz, gives 2.0. **Check** by tapping the new arm in place, locked out, before it
   runs.
4. **Fix in this order:** the load, the path it takes, the shape at the crack, the weld's place and
   finish, then thickness.
5. **Prove it** past three times the hours the old one lasted, on more than one.

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Cracks beside a weld, same hours each time | Fatigue | Strain gauge in use; look for beach marks |
| Breaks soon after "stronger" version | Resonance; load moved to the next part | Tap test; look for the next crack |
| Breaks at random hours | Overload, bad parts | Load record; hardness and thickness of several |
| Prototype passed, production fails | Different process, metal or fit | Test three off the line |
| Users remove the guard | It blocks the work | Watch a shift |

### Hazards, warnings and the law, in outline

- **Remove the hazard, then guard it, then warn.** The US military's order runs that way, most
  effective first (fact `pdp-order`). A label is last. Federal rules make the employer guard
  machines (fact `pdp-guard`), so a US shop running yours without one breaks them.
- **A buyer's waiver rarely binds the worker who's hurt.** In New York, a claim for not warning can
  stand even where the user took the guard off (fact `pdp-warn`).
- **For consumer products,** a firm reports a dangerous defect within 24 hours of information that
  reasonably supports it (fact `pdp-report`).
- Ask a lawyer and your insurer before shipping. Keep the drawings, tests and reasons for each
  choice.

## Mistakes

- **Designing the first idea in detail.** Sketch two more.
- **Quoting tooling on one order's quantity.**
- **Testing until it passes.**

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Hazard | A label where a guard would fit | `BLOCKER` | Guard it |
| Broken part | Thickened with no load or frequency measured | `BLOCKER` | Job 4 |
| Requirement | No number or test | `GAP` | Rule 1 |
| Process | One quantity, one quote | `GAP` | Break-even sum |
| Revision | Two in use | `DRIFT` | Withdraw one |

## Why

### Change shape before grade

- **The advice:** add depth, not stronger steel.
- **The reason:** depth raises stiffness by its square or cube, and grade not at all.
- **What others do, and why:** upgrade the steel: the drawing barely changes.
- **What it costs:** bends, and room.
- **When to choose differently:** pure pull, wear, or no room.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pdp-early` | Share fixed early | [NASA handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) | "design itself will commit about 75% of the life cycle costs" | 2026-12-30 | 2028-12-30 |
| `pdp-parts` | Combining parts | [MIT 2.875](https://ocw.mit.edu/courses/2-875-mechanical-assembly-and-its-role-in-product-development-fall-2004/319a0f903d70a1a731d869d2a1c70c7c_class16_dfa04.pdf) | "do they move wrt each other after assembly" | 2026-12-29 | 2028-12-29 |
| `pdp-grade` | Welds and grade | [FHWA-NHI-16-016](https://www.fhwa.dot.gov/bridge/steel/pubs/nhi16016.pdf) | "expected fatigue life was generally the same for all grades of steel" | 2026-12-29 | 2028-12-29 |
| `pdp-cast` | Sand cast tolerance | [MIT 2.008](https://web.mit.edu/2.008/www/lectures/2.008_13Casting_05S_print.pdf) | "Tolerance (0.7~2 mm) and defects are affected by shrinkage" | 2026-12-29 | 2028-12-29 |
| `pdp-freeze` | Freezing time | [MIT 2.008](https://web.mit.edu/2.008/www/lectures/2.008_13Casting_05S_print.pdf) | "Production rate is depending on the cooling time : t~(V/A)2" | 2026-12-30 | 2028-12-30 |
| `pdp-die` | Die cast metals | [Mt. Hood Community College](https://mhcc.pressbooks.pub/metallurgy/chapter/die-casting/) | "castings of the non-ferrous lower temperature metals, such as aluminum, zinc, or bronze" | 2026-12-30 | 2028-12-30 |
| `pdp-damp` | Steel rings longer | [Bureau of Mines](https://stacks.cdc.gov/view/cdc/10399/cdc_10399_DS1.pdf) | "Steels tend to exhibit low SDC's in comparison with those of the cast irons" | 2026-12-30 | 2028-12-30 |
| `pdp-order` | MIL-STD-882E's order | [NDIA slides](https://ndia.dtic.mil/wp-content/uploads/2012/system/track914789.pdf) | "lists them in order of decreasing effectiveness" | 2026-12-30 | 2027-12-30 |
| `pdp-guard` | Guarding | [29 CFR 1910.212](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/pdf/CFR-2025-title29-vol5-sec1910-212.pdf) | "One or more methods of machine guarding shall be provided" | 2026-12-30 | 2027-12-30 |
| `pdp-warn` | Warning claims | [Liriano v. Hobart, 1998](https://www.law.cornell.edu/nyctap/I98_0105.htm) | "not persuaded that the existence of a substantial modification defense precludes, in all cases, a failure to warn claim" | 2026-12-29 | 2027-12-29 |
| `pdp-report` | 24 hours | [16 CFR 1115.14](https://www.govinfo.gov/content/pkg/CFR-2025-title16-vol2/pdf/CFR-2025-title16-vol2-part1115.pdf) | "within 24 hours, after a subject firm has obtained information which reasonably supports the conclusion" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA, FHWA, Bureau of Mines, federal rules, New York court | Requirements, welds, damping, hazards | Public record |
| MIT OpenCourseWare; Mt. Hood | Combining parts; die casting | CC BY-NC-SA; CC BY |
| All others | Casting, hazard order | All rights reserved: short quotes |

Not read: Boothroyd's books, the study questioning the 75%, ANSI Z535 on signs. This isn't legal
advice. No licensed or academic expert has reviewed it.
