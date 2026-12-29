# Technical reports

Read this for writing or reviewing a lab or test report, an engineering or failure report, a design
document, a thesis or a paper, or a procedure someone will follow: what goes in, in what order, how
strongly to say it, how to give numbers, figures and sources, and what to disclose about an AI tool.

`writing-style` holds plain words, evidence verbs and dates, `documentation` a program's docs,
`work-instructions` in `manufacturing` the shop-floor sheet, and `making-a-case` in `humanities` the
argument. Tagging a PDF is in `accessibility` and `pdf-from-code`. It builds on
`engineering-calculations` in `mechanical-and-electrical-engineering` and `designing-experiments` in
`research-and-decisions`.

## Rules

1. **Decide who reads it to decide, and who reads it to repeat.** The first reads one page: the
   answer, how sure, what to do, what it costs to be wrong. The second needs every setting. Put them
   in that order.
2. **Keep four things apart:** what you did, what you saw, what you think it means, what should be
   done. A reader who rejects your meaning can still use what you saw.
3. **Write no claim stronger than its test.** "Didn't fail in 20 tries" isn't "doesn't fail": the
   rate could be 14%, at 95%. "No difference was found" needs the size of difference the test could
   have found.
4. **Report what went wrong:** points thrown out and why, a meter replaced, a run that failed, the
   change of plan. A reader who finds one alone doubts the rest.

### What each kind holds, in order

| Kind | Order | Often missing |
|---|---|---|
| Test or lab report | Answer; purpose; item tested, with serial number; method; results; uncertainty; discussion; raw data | The exact item, the calibration dates, points left out |
| Engineering report | Answer and action; basis and inputs; method; results; checks; limits; appendices | Who checked it, and what would change the answer |
| Design document | Problem; needs, each testable; options and why not; choice; interfaces; risks; how it'll be proved | Options turned down |
| Failure report | What failed and is it safe now; timeline; evidence; causes, each with its evidence; what was ruled out; actions with owners | Evidence against the favored cause |
| Paper or thesis | Abstract; question; method; results; discussion; limits; data and code | The limits |
| Procedure | Scope; who may do it; hazards; tools; steps; how you know it worked; what to do if it didn't | The last two |

The US standard requires a summary, an introduction, methods, results and conclusions, and
conclusions bring nothing new (fact `trp-conclude`). That standard, Z39.18, was last approved in
2010, so the sponsor's own template comes first.

5. **Make the abstract a small version of the report, not an introduction to it:** purpose, method,
   the main number with its uncertainty, conclusion. About 200 words (fact `trp-abstract`). Write it
   last. It must stand without figures, references or undefined abbreviations.
6. **Write a method so a stranger gets your number.** Give make, model, settings, order, warm-up,
   sample count, how samples were picked, and software with version. "Standard procedure" isn't a
   method.

### Numbers in text

7. **Say what every ± is.** Standard deviation, standard error, 95% interval and maker's tolerance
   can differ by a factor of two or more on one set of data. Give the coverage factor k (fact
   `trp-cover`) or the confidence, and the count.
8. **Round the uncertainty to two digits at most, then the value to match:** 12.13 ± 0.46 kN (95%).
   Keep raw values in the data file.
9. **Separate percent from percentage points.** From 82% to 86% efficient is 4 points, 4.9% more
   output for the same input, 4.7% less input and 26% less loss for the same output. Say which.
10. **Put the unit on every number in a list or a range,** and nothing extra on the unit: 25 mm × 30
    mm, not "25 × 30 mm"; "gauge pressure of 3 bar", not "3 barg". Write µg/g (mass) or µL/L
    (volume), not "ppm" (fact `trp-ppm`).
11. **Define each symbol where it first appears,** with its unit. Number an equation if anyone may
    point at it.

### Figures and tables

12. **A figure must work when torn out.** The caption's first sentence says what it shows. Then the
    conditions, the count, what the bars mean, and what a line is: a fit, theory, or only a guide.
13. **Label axes with quantity and unit,** and show the points, not only their mean. Mention every
    figure in the text before it appears.
14. **Use a table for exact values, a figure for a shape.** One unit per column, in the heading.

### Sources

15. **Cite what you opened.** If you read about it elsewhere, cite where you read it. Give a
    standard's edition, a number's page or clause, and a changing page's access date.
16. **Pick the system your reader uses, and don't mix.** IEEE: numbers in brackets, in order of
    first use. CSE: name and year or numbers, and its ninth edition changed the reference forms
    (fact `trp-cse`). ISO 690, 2021 edition: a framework that lets you choose, so fix one form and
    keep it.
17. **Quote only when the wording matters.** Otherwise say it your way, cited.

### Using an AI tool honestly

18. **Open every source it names, and find the claim in it.** One audit put PubMed papers citing an
    invented source at 1 in 277 for early 2026, against 1 in 2,828 for 2023 (fact `trp-fake`). A
    real title cited for something it doesn't say is harder to spot.
19. **Never let it supply a result,** a reading, a photo or a reason you didn't check.
20. **Disclose by the venue's rule on the day you submit.** As of 2026-12-29:

| Who | Asks for |
|---|---|
| IEEE | The tool, the sections and the level of use, in the acknowledgments (fact `trp-ieee`). For grammar only, disclosure is recommended, not required. Don't run it over the references |
| ICMJE, medical journals | How it was used, in the cover letter and in the paper (fact `trp-icmje`). It's never an author. A section on AI was added in January 2026 |
| arXiv | Significant use, in the paper. Authors answer for all of it (fact `trp-arxiv`), and unchecked output can cost a year's ban (fact `trp-ban`) |

For a report at work, one line does: which tool, for what, who checked. Paste data only into a tool
your employer or client approved.

### Procedures

21. **Start each step with a verb, one action to a step.** Put the condition first: "If the light is
    red, stop the pump." Give the number and its tolerance in the step.
22. **Put a warning right before the step it guards,** on the same page (fact `trp-warn`), with the
    danger and what happens. **Never hide an action in a warning** (fact `trp-embed`): "put on
    gloves" is its own numbered step.
23. **End each stage with what the user should see.** Prove it by `work-instructions` rule 2. Work
    on live power, pressure or stored energy needs a qualified person to review the procedure first.

### Revise, check and sign

24. **Revise in passes:** answer and order, then claims against data, then numbers and units, then
    sentences. Recompute every number in the summary from the data file.
25. **Name who wrote, who checked and what they checked.** A check of the arithmetic isn't a check
    of the method. A report used to build may need a licensed engineer's seal.
26. **Export a PDF; don't print to one.** Printing from Word drops the tags a screen reader needs
    (fact `trp-print`). A passing checker doesn't prove the reading order makes sense.

### Worked examples, with made-up numbers

**Efficiency.** Draft: "The new burner improved efficiency by 4%, from 82% to 86%." Better: "The new
burner raised efficiency from 82% to 86%, which cuts fuel by 4.7% for the same heat." *Two ways:* 1
− 82/86 = 4.7%; for 100 kW of heat, 121.95 kW of fuel falls to 116.28, the same 4.7%.

**A pull test and a comparison:**

```python
import numpy as np
from scipy import stats
a = np.array([12.1, 11.4, 12.6, 11.9, 12.5, 12.3])  # kN, old glue
b = np.array([12.4, 12.9, 11.8, 13.0, 12.7, 12.2])  # kN, new glue
n, m, s = len(a), a.mean(), a.std(ddof=1)
half = stats.t.ppf(0.975, n - 1) * s / n**0.5       # 95% interval of the mean
assert np.isclose(m + half, stats.t.interval(0.95, n - 1, m, s / n**0.5)[1])
assert (round(m, 2), round(s, 2), round(half, 2)) == (12.13, 0.44, 0.46)
r = stats.ttest_ind(b, a, equal_var=False)
lo, hi = r.confidence_interval(0.95)
va, vb = a.var(ddof=1) / n, b.var(ddof=1) / n       # the same interval by hand
df = (va + vb) ** 2 / (va**2 / (n - 1) + vb**2 / (n - 1))
w = stats.t.ppf(0.975, df) * (va + vb) ** 0.5
assert np.allclose([lo, hi], [b.mean() - m - w, b.mean() - m + w])
print(f"p = {r.pvalue:.2f}, difference {b.mean() - m:.2f} kN, 95% {lo:.2f} to {hi:.2f}")
```

Wrong: "The new glue has no effect (p = 0.19)." Right: "Six joints of each averaged 0.37 kN stronger
with the new glue, 95% interval −0.21 to 0.94 kN. The test can't rule out no gain, or a gain of 8%."

### Second checks

- Read only the summary, headings and captions. The story should be whole.
- For each conclusion, point at the figure or table that carries it.
- Search for "significant", "proves" and "never". Defend each or change it.

## Mistakes

- **Telling the story in the order it happened.**
- **Results in the method, and opinions in the results.**
- **"Human error" as a cause.** It says where the search stopped.
- **Copying a number by hand,** then changing the sheet.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Source | A citation nobody opened | `BLOCKER` | Open it or cut it |
| Warning | An action inside, or placed after its step | `BLOCKER` | Rule 22 |
| Claim | Stronger than the count or interval allows | `BLOCKER` | Restate with the interval |
| ± | Not said what it is | `GAP` | Name it, give n |
| Method | No settings, versions or serial numbers | `GAP` | Add them |
| AI use | None stated, or the venue's rule not checked | `GAP` | Rule 20 |
| Figure | Can't stand alone | `DRIFT` | Rewrite the caption |

## Why

### Answer first

**The advice:** put the conclusion and its limits on page one. **The reason:** a busy reader may
stop there. **What others do, and why:** they build up to it, as a proof or a thesis does, so nobody
objects early. **What it costs:** a cold reader. **When to choose differently:** when bad news needs
its evidence first, or a form sets the order.

### Plain words in a technical text

**The advice:** write plainly for experts too. **The reason:** in a trial with 170 science students,
abstracts in the more accessible style scored higher on understanding (fact `trp-plain`): 58%
against 48% right. That's one group and two questions each, and the middle styles did worse than the
hardest. **What others do, and why:** they write densely, since the field does and it sounds
careful. **What it costs:** an extra pass. **When to choose differently:** when the plain word is
less exact.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `trp-abstract` | Length of an abstract | [ANSI/NISO Z39.18-2005 (R2010)](https://www.niso.org/publications/z39.18-2005-r2010) | "presents a concise (approximately 200 words" | 2026-12-29 | 2027-12-29 |
| `trp-conclude` | Conclusions hold nothing new | [ANSI/NISO Z39.18-2005 (R2010)](https://www.niso.org/publications/z39.18-2005-r2010) | "The section introduces no new material other than remarks based on these findings" | 2026-12-29 | 2027-12-29 |
| `trp-cover` | Say k | [NIST TN 1297](https://emtoolbox.nist.gov/Publications/NISTTechnicalNote1297s.pdf) | "Report U together with the coverage factor k used to obtain it" | 2026-12-29 | 2028-12-29 |
| `trp-ppm` | No ppm | [NIST SP 811](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf) | "the use of ppm, ppb, ppt, and the like is deprecated" | 2026-12-29 | 2028-12-29 |
| `trp-cse` | CSE's ninth edition, 2024 | [CSE Manual, what's new](https://www.csemanual.org/info/9th-Ed-Whats-New.html) | "Overhauled recommendations on references to promote conciseness and searchability" | 2026-12-29 | 2027-12-29 |
| `trp-fake` | Invented references | [Retraction Watch, 2026-05-07](https://retractionwatch.com/2026/05/07/one-in-277-pubmed-indexed-papers-in-2026-shows-fabricated-references-says-analysis/) | "one in 277 papers published in the first seven weeks of 2026 referenced a paper that didn’t exist" | 2026-12-29 | 2027-12-29 |
| `trp-ieee` | IEEE's rule | [IEEE Author Center](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/) | "shall be disclosed in the acknowledgments section" | 2026-12-29 | 2027-06-29 |
| `trp-icmje` | ICMJE's rule | [ICMJE](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html) | "should describe, in both the cover letter and the submitted work" | 2026-12-29 | 2027-06-29 |
| `trp-arxiv` | Authors answer for it | [arXiv moderation](https://info.arxiv.org/help/moderation/index.html) | "take full responsibility for all its contents, irrespective of how the contents were generated" | 2026-12-29 | 2027-06-29 |
| `trp-ban` | arXiv's penalty, May 2026 | [CERN Courier](https://cerncourier.com/a/arxivs-one-strike-rule-on-ai/) | "will risk a year’s suspension from arXiv" | 2026-12-29 | 2027-06-29 |
| `trp-warn` | Where a warning goes | [Sandia writer's guide, 2021](https://www.osti.gov/servlets/purl/1761029) | "appear immediately before and on the same page as the action step(s) to which they apply" | 2026-12-29 | 2028-12-29 |
| `trp-embed` | No action in a warning | [Sandia writer's guide, 2021](https://www.osti.gov/servlets/purl/1761029) | "Do not include action steps in warnings and cautions" | 2026-12-29 | 2028-12-29 |
| `trp-print` | Print drops tags | [University of Washington](https://www.washington.edu/accesstech/documents/word-pdfs) | "will not preserve the document structure and will result in a PDF document with no tag structure" | 2026-12-29 | 2027-12-29 |
| `trp-plain` | Plainer abstracts, 2021 | [Freeling and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC8430246) | "written in a more accessible style resulted in higher readability, understanding, and confidence" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NISO Z39.18, NIST SP 811 and TN 1297, Sandia guide | Order, numbers, procedures | Free to read; quoted briefly |
| IEEE, ICMJE, arXiv, CSE pages, CERN Courier, Retraction Watch | Disclosure, invented sources | Read; quoted briefly |
| Freeling and others, 2021; University of Washington | Plain style, PDF tags | Read; quoted briefly |

Not read: ISO 690 and the CSE and IEEE manuals themselves. ISO 690's 2021 date is from search
results. The table of kinds and the order of the rules are this module's judgment. No licensed or
academic expert in the field has reviewed it.
