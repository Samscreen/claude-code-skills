# Equations and theory

Read this when someone asks which equation, theorem, law or theory an answer rests on, who says so,
or whether a rule of thumb is true, and before relying on a formula from memory.

The lookup covers every field in these skills, not engineering alone: sound, statistics, scheduling,
computing, money and metalwork too. `property-data` holds the numbers that go into an equation, and
`checking-and-deciding` in `research-and-decisions` weighs a claim that isn't an equation.

## Rules

### Look it up

1. **Look it up before answering.** From this skill's folder:
   `python3 scripts/equations.py find "buckling"`. It prints the equation, each symbol with its
   unit, what it rests on, when it holds, when it fails, and its source with a quote. Without a
   shell, search the files in `assets/equations/` for the word; each line is one entry.
2. **Try the other names too.** One idea has several: Euler and critical load, Bond and work index,
   the *also* list. `equations.py modules` shows what's filed.
3. **Nothing filed isn't an answer.** Say it isn't on file, find it at a primary source, answer with
   that source, then ask the person whether to add it. When no module covers the subject at all, say
   so and offer to add one, rather than stretching the nearest.

### Say what kind of truth it is

4. **Name the kind every time.** The person decides how far to lean on it by this:

   | Kind | It's true because | It breaks when |
   |---|---|---|
   | Law | Tested again and again, and it held inside its limits | Outside them: speed, scale, heat |
   | Theorem | It's proved from its assumptions | An assumption isn't met, though the arithmetic looks fine |
   | Definition | The word means that | Someone uses another definition |
   | Model | A simplified picture that's close enough | What was left out starts to matter |
   | Empirical | It was fitted to tests | Used outside the range or units tested |
   | Rule of thumb | It has worked, and was checked against the above | The case isn't the usual one |

5. **A rule of thumb can carry a recommendation,** if it has stood up to a check and the case is the
   usual one. Say what it was checked against and by how much it misses.
6. **A standard is an agreement, and usually a good one.** It says what's accepted, not what's true.
   Follow it where it applies, and give the physics beneath it when asked.
7. **Say "habit" when that's all there is.** *Everyone uses it, and I found no test or derivation*
   is an honest answer. A confident reason made up for it isn't.

### Use it

8. **Check "holds when" against the actual case before computing,** one condition at a time. Most
   wrong answers use a right equation outside its limits.
9. **Keep the units the equation was fitted in.** An empirical constant carries hidden units, so a
   metric constant with inch sizes gives a believable wrong answer.
10. **Run the worked example, then your own numbers through the same code.** It proves the form and
    the units, not that the equation fits the case.
11. **Test a rule that matters:** derive it roughly from a law, check its units, try the extremes
    (zero, double, huge), and compare with one published measurement.
12. **Give the source, its page and the quote,** and open the source before a decision with safety
    or money in it. Say who first published it only when the entry does.

### Where fields overlap

13. **One idea, one entry, and every field that uses it named in `used_by`.** Decay with a time
    constant is a capacitor, a cooling plate, a draining tank and a first-order reaction. Two copies
    drift apart.
14. **When an entry names other fields, open their modules too if the case touches them.** The
    equation is the same, and its limits often aren't: the time constant fits a thin cooling part
    and fails a thick one.
15. **Say where two fields clash** on a symbol, a sign or a safety factor before mixing them. σ is
    stress, conductivity and standard deviation.

### Add one

16. **File what the person agreed to add,** as one line in `assets/equations/<module>.jsonl`, with
    every field `equations.py check` asks for, then run it. Quote only what you opened. A
    copyrighted book's equation is a fact: file it from an open source, in your own words.
17. **An entry that fails its test stays, with that said,** since people will keep asking about it.

## Mistakes

- **Citing from memory.** Models invent page numbers, years and first authors that look right.
- **Naming the equation and not its limits.** "By Euler's formula" on a short, thick column is wrong
  by a lot, and unsafe.
- **Calling a fitted curve a law.** It invites use where nobody tested.
- **Dismissing a rule because it's empirical.** Much of engineering is, and it works in its range.
- **Defending a rule with a standard that repeats it.** Ten sources that copy one another are one.
- **Matching the units and stopping.** Right units pass a wrong constant, a missing 2 or a wrong
  exponent of a ratio.
- **Quoting the famous form when the module uses a corrected one.**

## Audit

- [ ] Each equation an answer leans on is named, with its kind and source
- [ ] Its conditions were checked against this case, in writing
- [ ] Units of any fitted constant are stated
- [ ] A rule of thumb says what it was checked against
- [ ] No page, year or author came from memory
- [ ] `python3 scripts/equations.py check` reports 0 findings

## Why

**Look it up (rules 1 to 3).**

- **The advice:** the filed entry first, a primary source second, memory never.
- **The reason:** a person who digs should reach something solid. A filed entry was opened, quoted
  and worked once already.
- **What others do, and why:** they answer from memory, since the famous ones are nearly always
  right.
- **What it costs:** one command.
- **When to choose differently:** arithmetic and definitions everybody shares, such as area.

**Kinds of truth (rules 4 to 7).**

- **The advice:** say law, theorem, model, fitted or habit, and let a tested rule of thumb stand.
- **The reason:** all five print as a formula, and they fail in different ways.
- **What others do, and why:** they present every formula alike, or distrust anything not derived.
  The first oversells, and the second throws away what trades learned the hard way.
- **What it costs:** a few words an answer.
- **When to choose differently:** never for a rule someone will build or buy on.

**Limits first (rules 8 to 12).**

- **The advice:** conditions, units, the example, then the answer.
- **The reason:** the arithmetic of a misused equation is perfect, so nothing in the result warns
  you.
- **What others do, and why:** they compute first and look at the size of the answer.
- **What it costs:** a minute.
- **When to choose differently:** a quick estimate that says it's one.

**Overlap (rules 13 to 15).**

- **The advice:** file a shared idea once, under every field that leans on it.
- **The reason:** a fix then reaches them all, and someone from one field learns what another
  already knows about the limits.
- **What others do, and why:** each field keeps its own copy in its own letters, since that's how
  it's taught.
- **What it costs:** a look for an existing entry before filing.
- **When to choose differently:** two forms that look alike and rest on different things, such as a
  fitted curve and the law it resembles.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eqt-dlmf` | NIST's free, reviewed library of mathematical formulas | [NIST, about the DLMF](https://dlmf.nist.gov/about/) | "disseminated in the free electronic Digital Library of Mathematical Functions" | 2026-12-29 | 2028-12-29 |
| `eqt-codata` | Physical constants, agreed worldwide | [NIST, fundamental constants](https://physics.nist.gov/cuu/Constants/) | "Internationally recommended 2022 values of the Constants" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Digital Library of Mathematical Functions](https://dlmf.nist.gov/) | Formulas to check others against | NIST; see its notices |
| [NIST constants](https://physics.nist.gov/cuu/Constants/) | Constants | US government |

Each entry carries its own source. The entries were written and tested by AI, and no professor or
licensed engineer has reviewed them.
