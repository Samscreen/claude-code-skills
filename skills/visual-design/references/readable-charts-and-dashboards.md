# Readable charts and dashboards

Read this to decide how much data to show and how to make it easy to read: how many lines,
slices and charts fit, what to leave out, order, titles, labels, gridlines and number format,
and planning a dashboard: whether to build one, what goes on it, its layout and its comparisons.

Which chart fits which data is `choosing-charts`'; color, contrast, text alternatives and
libraries `data-visualization`'s; a screen read across a room `wall-displays`'; loading and
failed states `interface-patterns`'.

## Rules

### How much to show

1. **One chart, one message.** Show the data that makes the point and its comparison, and offer
   the rest as a table or download (fact `rcd-only-needed`).
2. **Four lines, four parts to a stack, four bars to a cluster, five slices.** Beyond that, use
   the table below (facts `rcd-four-lines`, `rcd-four-parts`).
3. **Every number gets a comparison:** a target, the last period, the average or a limit (fact
   `rcd-context`). Show the gap itself when the gap is the point.
4. **Round to what the decision needs:** three or four digits on a chart, `3.4 million` and not
   `3,400,000`, one precision per chart, and exact values in the table (facts `rcd-digits`,
   `rcd-precision`).
5. **Pick a period that answers the question,** and compare like with like: whole weeks with whole
   weeks, and a part-finished period marked as one.

| Too much of | Do this |
|---|---|
| Lines | Color one and gray the rest; or a small chart each, on the same scales |
| Categories | The largest five to ten, then `Other`, with the count in it |
| Slices or stacked parts | Merge the small ones; or sorted bars |
| Points on top of each other | Smaller or see-through points; past that, bins colored by count |
| Time points | Total by week or month, or a rolling average drawn over the faint raw values |
| Digits | Thousands or millions, named in the axis title |
| Charts on a page | Cut any that changes no decision; move detail one click down |

### Easy to read

6. **The title states the finding, the subtitle what is plotted:** the measure, unit, place and
   period. `Late orders fell by half`, then `Orders shipped after the promised date, by month,
   2026`.
7. **Sort bars by value,** unless the categories have their own order, such as months, sizes or age
   bands. `Other` goes last (fact `rcd-sort`).
8. **Label the data, not a key.** Put each name at the end of its line, in dark text. If a legend
   must stay, give it the order of the data (fact `rcd-direct`).
9. **Keep all text level.** Long names mean horizontal bars, not slanted labels (fact `rcd-level`).
10. **Few, light gridlines at round numbers,** ten at most (fact `rcd-gridlines`). Print values on
    the bars or keep the axis and gridlines, not both.
11. **Start in gray, then color the one thing to notice** (fact `rcd-gray`). Remove borders,
    backgrounds, shadows and markers that carry nothing.
12. **Annotate what the reader would ask about:** a target, a spike, a change of method. A dozen
    words at most, beside the point (fact `rcd-annotate`).
13. **Side-by-side charts share one scale,** or say that they don't (fact `rcd-same-scale`).
14. **Draw at the size it will be read,** then look at it at that size, in gray, and on the
    smallest screen. Ask someone who hasn't seen the data what it says.

### Dashboards

15. **Build one only for figures that change, that the same people check often, and that lead to an
    action.** For a finding, write a page with a chart or two (fact `rcd-when`).
16. **Start from decisions:** for each figure, who looks, how often, and what they do when it's
    bad. No answer means no tile.
17. **Say which kind it is.** One for monitoring shows now against normal, on one screen; one for
    analysis has filters and drill-down (fact `rcd-kinds`).
18. **Three to seven headline figures, then two or three charts** (our figures; Tableau says two or
    three views, fact `rcd-views`). The most important goes top left, and largest.
19. **Fit the first answer on one screen.** Detail can sit below or behind a link; nothing that
    must be compared may need scrolling (fact `rcd-one-screen`).
20. **The same measure looks the same everywhere:** name, color, unit, period and scale. Never mix
    last month with this week in one row (fact `rcd-consistent`).
21. **Put exceptions first.** Sort by what needs attention, mark status with a word and a shape as
    well as a color, and leave normal things quiet.
22. **Show how old the data is,** as an absolute time with its zone, and what filters are on.
23. **Review it on a date.** Remove what nobody has acted on (fact `rcd-review`).

### An example

Sorted, one color, a labeled target, values in place of an axis, and the finding as its title:

```python
import matplotlib.pyplot as plt

late = {"North": 14.2, "East": 9.1, "West": 6.4, "South": 3.8}
target = 5.0
rows = sorted(late.items(), key=lambda row: row[1])
fig, ax = plt.subplots(figsize=(7, 3.2), layout="constrained")
colors = ["#0072B2" if value == rows[-1][1] else "#8C8C8C" for _, value in rows]
bars = ax.barh([name for name, _ in rows], [value for _, value in rows], color=colors)
ax.bar_label(bars, fmt="%.1f%%", padding=4)
ax.axvline(target, color="#333333", linestyle="--", linewidth=1)
ax.text(target, 1.0, f" Target {target:.0f}%", transform=ax.get_xaxis_transform(), va="bottom")
ax.set_xlim(0)
ax.xaxis.set_visible(False)
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.tick_params(left=False)
fig.suptitle("North ships late almost three times as often as its target", x=0.01, ha="left")
note = "Share of orders shipped late, by region. Example data."
fig.supxlabel(note, x=0.01, ha="left", fontsize=9)
fig.savefig("late-orders.png", dpi=200)
```

## Mistakes

- **Showing everything the query returned.** The reader has to find the point you already know.
- **A dashboard of totals.** `1,284 orders` prompts no action until it sits beside a target.
- **Eight colored lines and a legend.** Nobody matches eight colors. Gray seven.
- **Twenty tiles of equal size.** None looks more important than the rest.
- **A partial month ending a line,** which looks like a collapse.
- **Meaning only in a tooltip.** Print, touch screens and keyboards never show it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Numbers without a comparison | A tile or chart with no target, past value or limit | `GAP` | Add one, or drop the figure |
| Partial period not marked | The last point covers less time than the rest | `GAP` | Mark it or leave it out |
| Too many series | Over four colored lines or parts | `DRIFT` | The table under rule 5 |
| Unsorted bars | Alphabetical or load order | `DRIFT` | By value, or natural order |
| Mixed scales or periods | Neighbors that look comparable and aren't | `GAP` | One scale and period, or a note |
| No purpose per figure | Nobody can say what a tile changes | `DRIFT` | Remove it |
| Data age missing | No time the data was loaded | `GAP` | Absolute time with zone |

## Why

### The limits

**The reason.** They are the UK government's published figures, the strictest we found for lines.
**What others say.** The Urban Institute allows five or six lines and fewer than seven categories; NN/g
would drop stacked bars altogether (fact `rcd-others`). None cites a test for its number, so treat
them as warning lights, not laws. **When to choose differently.** Drawn side by side here, eight
colored lines with a legend were hard to follow, and twenty-one with one in color read well: gray
is background.

### Less on the page

**The reason.** What doesn't serve the point competes with it. **What it costs.** Someone misses a
figure you cut: link to it. **What people do.** A census of 25,620 public Tableau dashboards found a
median of 8 blocks each, text, filters and legends included (fact `rcd-census`). That is what's
common, not what works.

### One screen, or scroll

**The disagreement.** Power BI, NN/g and Stephen Few want one screen; ONS says scrolling is fine
if the most important part shows first (facts `rcd-one-screen`, `rcd-scroll`). Both fit: what's
compared stays together, and detail can scroll. In a review of 144 dashboards, 44% fit the
screen (fact `rcd-patterns`).

### Titles and labels

**The reason.** The title is read first, so a finding there reaches everyone. **What it costs.** A
title that states a finding must be rewritten when the data changes, so a live dashboard names the
measure instead, and lets the comparison speak. **Values on bars.** Power BI says leave them off;
NN/g adds them and removes the axis. We choose by whether readers will quote the number.

### Dashboards last

**The reason.** ONS warns that they leave the reader to work out what matters, go out of date and
cost upkeep (fact `rcd-when`). **When to choose differently.** Running work, such as a queue,
needs one: someone acts on it every hour.

## Facts

Checked 2026-12-26. GAF is the UK Government Analysis Function; ONS the Office for National
Statistics.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rcd-only-needed` | ONS: only the data the point needs | [ONS principles](https://service-manual.ons.gov.uk/data-visualisation/guidance/principles) | "Only include the data that are needed to show the important trends" | 2026-12-26 | 2027-12-26 |
| `rcd-four-lines` | GAF: four lines at most; else small charts or one in color | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | "it often results in the chart becoming too cluttered" | 2026-12-26 | 2027-12-26 |
| `rcd-four-parts` | GAF: four parts to a stack, four bars to a cluster | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | "a maximum of four categories within each stack" and "a limit of four bars per cluster" | 2026-12-26 | 2027-12-26 |
| `rcd-others` | Urban: five or six lines, under seven categories; NN/g: no stacked bars | [Urban](https://urbaninstitute.github.io/graphics-styleguide/), [NN/g](https://www.nngroup.com/articles/choosing-chart-types/) | "no more than five or six" and "we strongly recommend that you stay away from them" | 2026-12-26 | 2027-12-26 |
| `rcd-context` | Few, 2006: a measure needs a comparison; GAF: include targets | [Few](https://www.perceptualedge.com/articles/Whitepapers/Common_Pitfalls.pdf), [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | Checked by hand, 2026-12-26: “Compared to what? Is this good or bad?” and "a policy target or a relevant average" | 2026-12-26 | 2027-12-26 |
| `rcd-digits` | Power BI: three or four digits; scale to thousands or millions | [Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips) | "Don't exceed three or four numerals when displaying numbers." | 2026-12-26 | 2027-12-26 |
| `rcd-precision` | GAF: one precision per column, commas, right-aligned | [GAF tables](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/) | "use the same level of precision within each column" | 2026-12-26 | 2027-12-26 |
| `rcd-sort` | ONS: sort by value, keep a natural order, "other" last | [ONS ordering](https://service-manual.ons.gov.uk/data-visualisation/guidance/ordering-in-charts) | "sort the categories by their value" and "Always use their usual or natural order." | 2026-12-26 | 2027-12-26 |
| `rcd-direct` | GAF and Wilke: label lines directly, no legend | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), [Wilke](https://clauswilke.com/dataviz/redundant-coding.html) | "In line charts legends can be avoided by labelling the lines directly." and "Whenever possible, design your figures so they don’t need a legend." | 2026-12-26 | 2027-12-26 |
| `rcd-level` | GAF: horizontal text only | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | "always use horizontal text as vertical or diagonal text is hard to read" | 2026-12-26 | 2027-12-26 |
| `rcd-gridlines` | GAF: ten gridlines at most, light gray; ONS: round intervals | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), [ONS axes](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines) | "generally, we advise a maximum of ten" and "Gridlines should be at sensible, round-number, intervals." | 2026-12-26 | 2027-12-26 |
| `rcd-gray` | NN/g, quoting Schwabish: start with gray | [NN/g](https://www.nngroup.com/articles/contrast-charts/) | "strategically add color to highlight the values or series that are most important" | 2026-12-26 | 2027-12-26 |
| `rcd-annotate` | ONS: about 50 characters, 10 to 12 words | [ONS annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations) | "around 50 characters (10 to 12 words) and a single sentence" | 2026-12-26 | 2027-12-26 |
| `rcd-same-scale` | ONS: comparable charts share a scale | [ONS axes](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines) | "Different scales can be misleading." | 2026-12-26 | 2027-12-26 |
| `rcd-when` | ONS: a dashboard only with clear justification | [ONS dashboards](https://service-manual.ons.gov.uk/data-visualisation/guidance/dashboards) | "Only use a dashboard if you have clear justification for doing so." and "they put the burden of interpreting and understanding data onto the user" | 2026-12-26 | 2027-12-26 |
| `rcd-scroll` | ONS: scrolling is fine if the important part shows | [ONS dashboards](https://service-manual.ons.gov.uk/data-visualisation/guidance/dashboards) | "you do not have to fit everything onto one screen" | 2026-12-26 | 2027-12-26 |
| `rcd-kinds` | NN/g: operational against analytical | [NN/g](https://www.nngroup.com/articles/dashboards-preattentive/) | "Operational dashboards aim to impart critical information quickly" | 2026-12-26 | 2027-12-26 |
| `rcd-views` | Tableau: two or three views, most important upper left | [Tableau](https://help.tableau.com/current/pro/desktop/en-us/dashboards_best_practices.htm) | "limit the number of views you include in your dashboard to two or three" | 2026-12-26 | 2027-12-26 |
| `rcd-one-screen` | Power BI: one screen; cut to the essential | [Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips) | "having all the tiles on one screen is best" | 2026-12-26 | 2027-12-26 |
| `rcd-consistent` | Power BI: one precision and time frame; steady colors | [Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips) | "Don't mix levels of precision and time." | 2026-12-26 | 2027-12-26 |
| `rcd-review` | ONS: review the measures regularly | [ONS dashboards](https://service-manual.ons.gov.uk/data-visualisation/guidance/dashboards) | "regularly review the measures in the dashboard" | 2026-12-26 | 2027-12-26 |
| `rcd-census` | A census of Tableau Public dashboards, 2025 | [paper](https://doi.org/10.1109/TVCG.2024.3490259) | Checked by hand, 2026-12-26: “The number of blocks per dashboard ranged from 2 to 267 (median: 8, mode: 4).” | 2026-12-26 | 2027-12-26 |
| `rcd-patterns` | Bach and others, 2022: 144 dashboards, eight groups of patterns | [arXiv](https://arxiv.org/abs/2205.00757) | "Based on a systematic review of 144 dashboards, we report on eight groups of design patterns" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| GAF, ONS | Limits, order, labels, when to build a dashboard | Open Government Licence v3.0: quoted, adapted in our words |
| Microsoft, Tableau, NN/g, Urban Institute, Few, Wilke | Digits, views, color, context | Copyright: short quotes, linked |
| The studies | What dashboards hold | Copyright of authors or publishers: one quote each |
