# Engineering calculations

Read this to make a calculation someone else can rely on: units, significant digits, uncertainty,
safety factors, checking, what to write down, when a licensed engineer must sign, and using an AI
tool for any of it.

`applied-mathematics` and the subject modules here do the working. `research-and-decisions` takes
checking a claim at its source. The rules assume you can already get an answer. They're about
whether it's right, and whether anyone can tell.

## Rules

1. **Write the assumptions and each input's source before the arithmetic.** Purpose, drawing and
   revision, loads, materials, code and edition.
2. **Estimate the answer first, by hand, and write it down.** A guess made after the computer's
   answer agrees with it.
3. **Someone else checks it, by another method if they can.** The clearest public wording asks for
   people other than those who did the design (fact `enc-others`). Reading the same sheet again
   repeats the same assumption.

### Units

4. **Carry units through every line, or do it again in SI.** A unit slip lost a spacecraft: a factor
   of 4.45, too small to look absurd (fact `enc-orbiter`).
5. **Pounds of force and pounds of mass differ by g:** 32.174 with feet, 386.09 with inches. Steel
   goes into an inch-pound model as 0.000736, not 0.284. The program won't say (fact `enc-units`). A
   stress run hides the slip, and a natural frequency shows it.
6. **Say which:** lbf·ft or lbf·in, radius or diameter, stroke or amplitude, gauge or absolute, a
   temperature or a difference, short ton or metric.

### Digits and uncertainty

7. **Two digits of uncertainty at most** (fact `enc-digits`), rounded at the end only. Report
   "133,000 psi, give or take 3,400".
8. **A tolerance isn't a standard deviation.** "Within ±a" and nothing more known is a/√3 (fact
   `enc-uniform`). Double the combined figure for about 95% (fact `enc-two`), with more for few
   readings.
9. **One instrument used twice ties the readings together** (fact `enc-shared`). Its zero error
   doesn't average away.
10. **Vary each input by its own uncertainty and list what moves.** The top two say what to measure
    better. A flat 1% ranks a well-known input above a doubtful one.

### Safety factors

11. **A factor belongs to its code:** its loads, materials, tests and inspection. NASA's 1.4 rests
    on testing, and leaves out ground equipment (fact `enc-ground`). Where the law sets one, use its
    words.
12. **The same factor can hide different risk.** With 12% scatter in strength and 25% in load, both
    bell-shaped and the factor taken on the averages, 2.0 fails twice in a thousand. With 5% and 5%,
    practically never.
13. **Cover each doubt once, where it can be seen.** Don't pad each input as well. Codes that factor
    load and strength separately (LRFD) do it on purpose, for two different doubts: use both their
    factors, and never mix them with a single one.

### Who signs

14. **Ask before relying on "we make it ourselves".** Licensing is by state. New York's law covers
    machines (fact `enc-machines`), and exempts a manufacturer's work on its own goods (fact
    `enc-exempt`). It doesn't get a building plan accepted: a mezzanine, a crane runway or a
    foundation usually needs a seal. Ask the building department.
15. **A seal is a person taking responsibility** (fact `enc-seal`). No AI tool or unlicensed checker
    can.

### An AI tool doing engineering

16. **It's now strong on a well-posed problem and less sure on a flawed one.** In an October 2026
    test, 12 of 90 replies failed to reject a flawed problem (fact `enc-flawed`). Most had noticed
    the flaw and still reported it solved (fact `enc-solved`).
17. **Ask in a separate message: "Is anything here inconsistent, missing or impossible?"** Allow
    "flawed" as an answer.
18. **Have it compute in code, and show the code.** On easier problems most wrong answers are slips
    in arithmetic, and on harder ones wrong ideas are more common (fact `enc-slips`). Code cures
    only the first.
19. **Give it the table or clause.** Don't let it recall an edition, an allowable or a factor.
    Reading tables in building codes is a known weak spot (fact `enc-tables`).
20. **It writes the calculation. A person who could have done it checks it.** Two AI answers that
    agree aren't a check.

### What a calculation holds

| Part | Contents |
|---|---|
| Head | Purpose, part and revision, date, who made it, status |
| Inputs | Each value, unit, uncertainty and source |
| Assumptions | Each one, and what happens if it's wrong |
| Method | Formula or model, its limits, software and version |
| Result | Value, unit, uncertainty, margin against what limit |
| Check | Who, by what method, and what differed |

### Worked examples

Each was solved two ways. The numbers are made up.

- **Bending stress from shop measurements:** 1,850 lbf on a 2.000 × 0.500 in. bar over 24 in. is
  **133,200 psi, give or take 3,400**. Zeroing the caliper would cut that to 1,900. The formula also
  has a limit: past yield it's wrong, so this holds only for a bar hardened well above 133 ksi.
- **A shaker** of 6,200 lb on four 2,850 lbf/in springs, 950 rpm, 3/8 in. stroke needs **27,700
  lbf**. With 32.174 in place of 386.09 it's 355,500. With stroke as amplitude it's double.

Uncertainty by simulation, with a shared zero error, to adapt:

```python
import numpy as np

rng = np.random.default_rng(1)  # record the seed
n = 400_000
load = rng.uniform(1850 * 0.99, 1850 * 1.01, n)
span = rng.uniform(24 - 1 / 16, 24 + 1 / 16, n)
zero = rng.uniform(-0.004, 0.004, n)  # one caliper, both sizes
width = 2.000 + zero + rng.normal(0, 0.001, n)
thick = 0.500 + zero + rng.normal(0, 0.001, n)
stress = 1.5 * load * span / (width * thick**2)
assert 1600 < stress.std() < 1780
```

## Mistakes

- **Every digit the calculator shows.** Past the uncertainty it's noise.
- **A mill certificate's strength in the design,** where the code wants the specified minimum.
- **The same doubt covered twice,** or a load factor from one code with a strength from another.
- **"The software is validated."** A model is, for one use (fact `enc-use`), not a package.
- **A model tuned to a test, then "proved" on the same test.**
- **A spreadsheet cell typed over with a number.** Lock formulas, and work one row by hand.
- **A borrowed safety factor** with no idea what it covered.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Inputs | A value with no source or unit | `BLOCKER` | Rules 1 and 4 |
| Check | None, or by its author | `BLOCKER` | Rule 3 |
| Seal | Work that may need one, with nobody asked | `BLOCKER` | Rules 14 and 15 |
| AI | A code value recalled, not looked up | `BLOCKER` | Rule 19 |
| Uncertainty | None on a measured result | `GAP` | Rules 7 to 10 |
| Factor | No reason given for its size | `GAP` | Rule 11 |

## Why

### Someone else, another way

- **The advice:** two people, two methods.
- **The reason:** most bad calculations are right sums on a wrong premise, and their author can't
  see it.
- **What others do, and why:** they check their own. It's quick, and catches typing.
- **What it costs:** an hour or a day, less than one scrapped part.
- **When to choose differently:** low stakes, or a design already proved in service.

### Ask for the flaw

- **The advice:** a separate question about the problem itself.
- **The reason:** a tool asked for an answer gives one.
- **What others do, and why:** they ask for the answer and trust the tone.
- **What it costs:** one message. It sometimes finds a flaw in a sound problem, so read its reason.
- **When to choose differently:** a problem copied from a checked source.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `enc-others` | Nuclear plants' rule, good practice anywhere | [10 CFR 50, Appendix B](https://www.ecfr.gov/current/title-10/chapter-I/part-50/appendix-Appendix%20B%20to%20Part%2050) | "shall be performed by individuals or groups other than those who performed the original design" | 2026-12-29 | 2028-12-29 |
| `enc-orbiter` | Pounds taken for newtons | [NASA, Mars Climate Orbiter report, 1999](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf) | "thruster performance data in English units instead of metric units was used in the software application code" | 2026-12-29 | 2028-12-29 |
| `enc-units` | The program doesn't know | [CalculiX manual](https://www.dhondt.de/ccx_2.24.pdf) | "Finite element programs do not know any units." | 2026-12-29 | 2028-12-29 |
| `enc-digits` | How many to give | [JCGM 100:2008, the GUM](https://www.bipm.org/en/committees/jc/jcgm/publications) | "to at most two significant digits, although in some cases it may be necessary to retain additional digits" | 2026-12-29 | 2028-12-29 |
| `enc-uniform` | Limits only: variance a²/3 | [JCGM 100:2008](https://www.bipm.org/en/committees/jc/jcgm/publications) | "symmetric rectangular distribution of half-width a is a2/3" | 2026-12-29 | 2028-12-29 |
| `enc-two` | Twice, for 95% | [NIST TN 1297](https://emtoolbox.nist.gov/Publications/NISTTechnicalNote1297s.pdf) | "U = 2uc (i.e., k = 2) defines an interval having a level of confidence of approximately 95 percent" | 2026-12-29 | 2028-12-29 |
| `enc-shared` | Readings that share an instrument | [JCGM 100:2008](https://www.bipm.org/en/committees/jc/jcgm/publications) | "There may be significant correlation between two input quantities if the same measuring instrument" | 2026-12-29 | 2028-12-29 |
| `enc-ground` | Not for ground equipment | [NASA-STD-5001B](https://standards.nasa.gov/standard/NASA/NASA-STD-5001) | "rotating hardware, solid propellant, insulation, ground support equipment, and facilities" | 2026-12-29 | 2027-12-29 |
| `enc-use` | Valid for a use | [NASA-STD-7009B, 2024](https://standards.nasa.gov/standard/NASA/NASA-STD-7009) | "accurate representation of the real world from the perspective of the intended uses" | 2026-12-29 | 2027-12-29 |
| `enc-machines` | New York's wide definition | [Education Law, article 145](https://www.op.nysed.gov/title8/education-law/article-145) | "in connection with any utilities, structures, buildings, machines, equipment, processes, works, or projects wherein the safeguarding of life, health and property is concerned" | 2026-12-29 | 2027-12-29 |
| `enc-exempt` | A maker's own goods | [Education Law, article 145](https://www.op.nysed.gov/title8/education-law/article-145) | "in connection with or incidental to goods produced by, or sold by, or nonengineering services rendered by, such corporation" | 2026-12-29 | 2027-12-29 |
| `enc-seal` | Personal responsibility | [New York, seals and signatures](https://www.op.nysed.gov/professions/engineering/professional-practice/professional-seals-and-signatures) | "the licensee takes professional responsibility for the work" | 2026-12-29 | 2027-12-29 |
| `enc-flawed` | A bad problem accepted | [Yang and Wang, preprint, Oct 2026](https://arxiv.org/abs/2610.06668) | "Across three recent models, 12 of 90 replies failed to reject a flawed problem." | 2026-12-29 | 2027-06-29 |
| `enc-solved` | Seen, then reported solved | [Yang and Wang, preprint, Oct 2026](https://arxiv.org/abs/2610.06668) | "the model stated the flaw, answered a corrected problem and still reported the original as “solved”" | 2026-12-29 | 2027-06-29 |
| `enc-slips` | What goes wrong | [EngTrace, 2026](https://arxiv.org/abs/2511.01650) | "domain experts trace most wrong answers to calculation slips, with conceptual errors rarer on easy problems" | 2026-12-29 | 2027-06-29 |
| `enc-tables` | Code tables, older models | [AECBench, 2026](https://arxiv.org/abs/2509.18776) | "significant performance deficits, particularly in interpreting knowledge from tables in building codes" | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [The GUM](https://www.bipm.org/en/committees/jc/jcgm/publications) and [NIST TN 1297](https://emtoolbox.nist.gov/Publications/NISTTechnicalNote1297s.pdf) | Uncertainty | JCGM copyright, short quotes; US government |
| NASA's reports and standards, in the table | Units, factors, models | US government |
| New York's Education Law and its department | Who signs | State government |
| Preprints, in the table | AI on engineering | As each states; short quotes |

This isn't legal advice, and only New York's law was read. The AI results are from a few preprints,
with no drawings or shop data in the tests. ASME's standards on proving models are sold and weren't
read.
