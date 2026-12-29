# Designing experiments

Read this for finding out whether something is true by trying it, in a shop, a lab, an office or
software: what to change and hold, how many to run and in what order, several factors at once,
checking the gauge first, writing a procedure others can repeat, records, accepting a machine, A/B
tests, and what a test can and can't prove.

`shop-quality` holds inspection and gauge studies, `small-data-statistics` counts and charts,
`test-strategy` software tests, and `benchmarking` timing code. It builds on basic statistics
(`probability-and-statistics`) and stated uncertainty (`engineering-calculations`).

## Rules

**Safety first.** No test runs with a guard removed or bypassed. Nobody tests a guard, light curtain
or interlock with a part of their body. A qualified person tests it with the maker's test piece, by
the maker's procedure, with everyone out of danger. If a test can hurt someone, write the hazards
and the abort rule first, and have the person responsible for safety agree.

### Before anything runs

1. **Ask if a test is needed.** Skip it if no result would change the decision, a calculation or old
   records already answer it, or trying the change is cheap and easy to undo.
2. **Write a question that can fail,** with a predicted number and the size that would change the
   decision. "Does coolant B help?" can't fail. "B lasts at least 15% more parts per tool" can.
   Plans written before the data keep their p-values honest (fact `exd-prereg`).
3. **Sort everything that could matter:** changed on purpose, held still, recorded only, left to
   chance. The last list is what randomizing is for.
4. **Find the unit: the thing that gets its own random draw.** One oven load of 20 coupons is one
   unit. Measuring a part five times says how good the gauge is, and adds no parts (fact
   `exd-pseudo`).
5. **Prove you can see the change before making it.** The gauge's spread should be well under the
   difference you hope for. Use everyone who gauges, or three or more: with two, the true spread
   among people runs 0.45 to 32 times yours.
6. **A certificate doesn't make your measurement traceable.** Whoever gives the result backs the
   claim (fact `exd-trace`): the chain of calibrations, their dates, and your own uncertainty.
7. **Do a pilot of two or three units.** It finds the missing step, not the spread. Leave it out of
   the count unless planned in.
8. **Choose the number from the size that matters.** For 4 chances in 5 of seeing a difference D
   with unit spread s, take about 16(s/D)² units on each side, plus 2 if that is under 10. Yes-or-no
   results need far more: see `small-data-statistics` in `data`. If that's too many, use blocks, a
   better gauge or a bigger change.

### Which design, and where it stops

| Situation | Design | Stops when |
|---|---|---|
| One change, uneven material or days | Both versions inside each block, in random order | The change works differently by block |
| Two to four factors | Every combination at two levels, with center points | The response bends: add levels |
| Five or more, most unimportant | A fraction, or Plackett-Burman in 12 runs | Pairs of factors matter: rule 12 |
| One factor slow to change | Split plot | Analyzed as if every run were independent |
| Near the best setting | Response surface: corners, center, axial points | Used outside the range tried |
| A web or app change | Random split by user | Counted by click, or the split is off |
| Everyone must switch | Staggered start in random order, with groups still waiting | A before and after, alone |

### Running it

9. **Randomize the order, and block what you can** (fact `exd-block`). With four runs of A, then
   four of B, and a drift of half a spread per run, a change that did nothing looked real 52% of the
   time. In random order, 5%. Check each run is safe. Keep to the order.
10. **Hide the version from whoever measures or judges.** Use codes.
11. **Change several factors together, by plan.** Eight runs of three factors use all eight for each
    effect. One at a time takes 16 for the same precision, and can't see factors that work only
    together.
12. **Know what each effect is mixed with before you run.** With D set as A × B, a big D may be A
    and B working together, and those runs can't tell. Plackett-Burman mixes each factor with many
    pairs (fact `exd-aliased`). Run the mirror image, all signs reversed, to split them.
13. **Without repeats there's no free error estimate.** Calling the ten smallest of 15 effects
    "error" made the largest look real 98% of the time on pure noise. Name the effects that will
    serve as error beforehand, or repeat the center point.
14. **Center points show that the response bends, not which factor bends it.** Spread them through
    the run, first and last included: they catch drift too (fact `exd-center`).
15. **If one factor was reset less often, it has fewer trials.** It needs its own error (fact
    `exd-split`). Six oven loads at three temperatures leave 3 degrees of freedom, however many
    coupons went in. Treating 24 coupons as separate gave false alarms 37% of the time.
16. **Write down when to stop:** the planned count, a safety limit, a broken gauge. Log every
    deviation as it happens, and keep every run in the record. Drop one only for a cause you can
    show, never for its value.

### What it shows

17. **Do the planned analysis first,** and label anything else as an idea for the next test.
18. **Run the winner again, at least three times** (fact `exd-confirm`). The best of 16 runs that
    are all the same looks 1.8 spreads better than average, by luck.
19. **A demonstration shows it worked once.** NASA separates it from a test by the missing detailed
    data (fact `exd-demo`). Verifying shows it meets the written requirement. Validating shows it
    does the job where it's used.
20. **A clean run proves only what it covered.** At 95%, it takes 299 good parts to show under 1%
    bad, 300 from a coil are one. Spread the sample over what will vary: coils, setups, shifts, a
    warm and a cold start.
21. **Near a limit, allow for the gauge.** Pull each limit in by the expanded uncertainty: ±0.005
    with a gauge good to 0.002 means accept at ±0.003. That space is a guard band (fact
    `exd-guard`). Agree on it before the test: it decides who carries the doubt.
22. **Report a "no" with its range.** "No difference seen, and more than 6% either way is ruled out"
    is a result. File it where others will look.

### Software and people

23. **Check the split before the result.** A planned 50/50 test with 50,600 and 49,400 users is
    broken: chance does that about 1 time in 7,000. About 6% of one company's tests had this fault
    (fact `exd-srm`). Find the cause, fix it and start over. Don't reweight.
24. **People aren't parts.** In the US, a study of people meant to add general knowledge is research
    (fact `exd-research`), and most of it with federal support needs an ethics board's review first.
    Drug and device trials have rules whoever pays, and so do many states, employers and other
    countries. Improving your own office usually isn't that. Still tell people, let them object, and
    don't rate them on it. If you may publish, ask the board first.

### What a test procedure holds

| Part | Contents |
|---|---|
| Head | Question, prediction, item and revision, writer, approver |
| Safety | Hazards, who must be present, abort limits, lockout at changes |
| Setup | Gauges by number with calibration dates, conditions, a photo |
| Steps | One action each, with the value expected and its limits |
| Hold points | Where work stops until a named person signs |
| Run order | As drawn, with how it was drawn |
| Analysis | The method and the pass rule, chosen now |
| Changes | What, why, who agreed, when |

Have someone who didn't write it run it from the page alone. Keep records as US drug-safety labs
must: entries made at once, dated and signed, with changes that don't hide the original (fact
`exd-ink`). On a computer, keep raw files unedited and log changes.

### Worked examples

Each was solved two ways. The numbers are made up.

- **Speed and feed.** Parts per tool are 60 at the old settings, 55 with speed up, 57 with feed up,
  and **75 with both up**. One at a time says keep the old. By plan, the effects are +6.5 for speed,
  +8.5 for feed and **+11.5 for the pair**. With three runs at each and a spread of 3, each has a
  standard error of 1.7: the pair is real.
- **Center points.** Eight corners average 50, four centers average 56 with spread 2. That's t = 4.9
  on 3 degrees of freedom, p = 0.016: it bends. Axial runs show where.
- **Accepting a machine** that must average 100 hours between stops, if stops come at a steady rate.
  A clean 40-hour run shows only that it's over **13 hours**, at 95% confidence. To show 100 takes
  **300 clean hours**, or 474 with one stop. If that's too long, put the rest in the warranty.

Drawing the order, the effects and the hours, to adapt:

```python
import math
import random


def run_order(versions, blocks, seed):
    """Every version once in each block, in a fresh random order. Record the seed."""
    draw = random.Random(seed)
    return [draw.sample(versions, len(versions)) for _ in range(blocks)]


def effects(low_low, high_low, low_high, high_high):
    first = (high_low + high_high - low_low - low_high) / 2
    second = (low_high + high_high - low_low - high_low) / 2
    return first, second, (low_low + high_high - high_low - low_high) / 2


def hours_needed(target, stops, confidence=0.95):
    """Test hours to show this average between stops, allowing so many. confidence < 1."""
    low, high = 0, 20 + 3 * stops
    for _ in range(60):
        m = (low + high) / 2
        chance = sum(math.exp(-m) * m**k / math.factorial(k) for k in range(stops + 1))
        low, high = (m, high) if chance > 1 - confidence else (low, m)
    return target * high


assert all(sorted(b) == ["A", "B"] for b in run_order(["A", "B"], 6, seed=20261229))
assert effects(60, 55, 57, 75) == (6.5, 8.5, 11.5)
assert [round(hours_needed(100, s)) for s in (0, 1)] == [300, 474]
```

### Second checks

- Compare A with A by the full procedure. Differ beyond chance, and it makes one.
- Plot the results in run order before looking at the versions.

## Mistakes

- **The control run last month.** Run it beside the new one.
- **"Average fell 12% after we switched."** Season, mix and practice changed too.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Danger | A person used to test a safeguard, or no abort rule | `BLOCKER` | Safety first |
| Unit | Repeated readings or one batch counted as many trials | `BLOCKER` | Rules 4 and 15 |
| Order | All of one version, then the other | `BLOCKER` | Rule 9 |
| Claim | "Proven" from a before and after, or one clean run | `BLOCKER` | Rules 19 and 20 |
| Mixing | A fraction reported with no list of what's mixed | `GAP` | Rule 12 |
| Gauge | No check of the measurement first | `GAP` | Rule 5 |
| Record | Dropped runs or changes with no note | `GAP` | Rule 16 |

## Why

### Write the prediction first

- **The advice:** a dated page with the question, the number expected and the pass rule.
- **The reason:** any result can be explained afterward. Only a prediction can be wrong.
- **What others do, and why:** they explore freely, to find ideas.
- **What it costs:** an hour.
- **When to choose differently:** a first look. Call it that.

### Randomize the order

- **The advice:** draw it, even when changeovers hurt.
- **The reason:** it's the only protection from what nobody listed.
- **What others do, and why:** they group runs to save changeovers: sound as a split plot, if
  each group repeats.
- **What it costs:** changeovers.
- **When to choose differently:** a run that could do harm. Step up from the mildest.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `exd-prereg` | Why plans come first | [Center for Open Science](https://www.cos.io/initiatives/prereg) | "P-values retain diagnostic value" | 2026-12-29 | 2027-12-29 |
| `exd-pseudo` | Repeats that aren't | [Lazic and others, 2018](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.2005282) | "Pseudoreplication artificially inflates the sample size" | 2026-12-29 | 2028-12-29 |
| `exd-trace` | Who backs the claim | [NIST](https://www.nist.gov/metrology/metrological-traceability) | "is the responsibility of the provider of that result, whether that provider is NIST or another organization" | 2026-12-29 | 2027-12-29 |
| `exd-block` | The general rule | [NIST](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm) | "Block what you can, randomize what you cannot." | 2026-12-29 | 2028-12-29 |
| `exd-aliased` | Mixed with pairs | [NIST](https://www.itl.nist.gov/div898/handbook/pri/section3/pri335.htm) | "main effects are, in general, heavily confounded with two-factor interactions" | 2026-12-29 | 2028-12-29 |
| `exd-center` | Drift and bending | [NIST](https://www.itl.nist.gov/div898/handbook/pri/section3/pri337.htm) | "Centerpoint runs should begin and end the experiment" | 2026-12-29 | 2028-12-29 |
| `exd-split` | Two sizes of trial | [NIST](https://www.itl.nist.gov/div898/handbook/pri/section5/pri55.htm) | "Each size of experimental unit leads to an error term in the model" | 2026-12-29 | 2028-12-29 |
| `exd-confirm` | How many repeats | [NIST](https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm) | "At least 3 confirmation runs should be planned" | 2026-12-29 | 2028-12-29 |
| `exd-demo` | Not a test | [NASA](https://www.nasa.gov/reference/5-3-product-verification/) | "differentiated from testing by the lack of detailed data gathering" | 2026-12-29 | 2028-12-29 |
| `exd-guard` | The space at a limit | [JCGM 106:2012](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf) | "interval between a tolerance limit and a corresponding acceptance limit" | 2026-12-29 | 2028-12-29 |
| `exd-srm` | How common | [Fabijan and others, 2019](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf) | "6% of experiments at Microsoft exhibit an SRM" | 2026-12-29 | 2028-12-29 |
| `exd-research` | What counts as research | [45 CFR 46.102](https://www.ecfr.gov/current/title-45/section-46.102) | "designed to develop or contribute to generalizable knowledge" | 2026-12-29 | 2027-12-29 |
| `exd-ink` | Entries at once | [21 CFR 58.130](https://www.ecfr.gov/current/title-21/section-58.130) | "shall be recorded directly, promptly, and legibly in ink" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, NASA, federal regulations | Design, proof, records, people | US government work |
| Lazic and others | Repeats | CC BY 4.0 |
| JCGM 106; Fabijan and others; Center for Open Science | Limits, splits, plans | Copyrighted: short quotes |

Percentages without a source are this module's own simulations on 2026-12-29. The sold standards on
gauge studies and machine safety weren't read. No statistician or safety professional has reviewed
this.
