# Choosing charts

Read this to pick a chart for the data in hand: which type shows which relationship, when a
table or one number is better, where an axis starts, and what to do about pies, two axes,
gauges, 3D, uncertainty, missing data and process data.

How much to put on a chart or a dashboard, and labels, order and number format, are
`readable-charts-and-dashboards`'; color, contrast and libraries
`data-visualization`'s; text alternatives `accessible-charts`'; screens on a wall `wall-displays`'. A company's own chart style sits on
top of this module, in that company's repository.

## Rules

1. **Write the message first, in a sentence or two,** and pick the chart that shows it. No message
   means no chart yet: explore, or give a table (fact `chc-message`).
2. **Name the relationship, then use the table below.** Start from a bar, a line or a scatter plot;
   reach past them only when they can't show the point (facts `chc-ftvv`, `chc-basics`).
3. **Encode amounts as position or length.** Angle, area and color are read less exactly (fact
   `chc-position`): use them for rough shares and patterns, not for close comparisons.
4. **One number is not a chart.** Print it large, with what it's compared with. Use a table when
   readers look up values, or when units and sizes are mixed (fact `chc-table`).
5. **Start every bar and filled area at zero.** If that hides a difference that matters, plot the
   difference itself, or use dots or a line (facts `chc-zero`, `chc-bar-cut`).
6. **A line or scatter axis may start above zero** when zero means nothing for the data, or hides a
   change that matters. Scale it to the size of change that matters, start it at a round number and
   say so on the chart. Marking the break doesn't stop readers overrating the change (facts
   `chc-line-cut`, `chc-trunc`).
7. **No two-axis charts for two measures.** Use two charts, one above the other on one time axis,
   or index both to 100. Two exceptions: one measure in two units, and a Pareto chart (facts
   `chc-dual`, `chc-dual-ok`).
8. **A pie only when the parts make a whole, there are five or fewer, and one dominates.**
   Otherwise bars. Never compare one pie with another (fact `chc-pie`).
9. **No 3D** (fact `chc-3d`).
10. **Show the spread, not only the average.** Under about 20 values in a group (our figure), plot
    every point (fact `chc-spread`).
11. **Show uncertainty when it could change the reading,** as a shaded band or a dot with its
    range, explained in plain words. Not as error bars on bars (facts `chc-uncertain`,
    `chc-errorbars`).
12. **Leave a gap where data is missing,** and say why. Never join across it, and never plot
    missing as zero (fact `chc-gap`).

### Which chart

| The reader asks | Use | Also fits | Avoid |
|---|---|---|---|
| How did it change over time? | Line | Columns, for one series and few periods | A pie per period |
| Which is biggest? | Horizontal bars, sorted | Dots; columns for short names | Packed bubbles |
| Are we on target? | Bars or a line with the target drawn and labeled | The number beside its target; a bullet graph | A gauge, where a number would do |
| How far from plan or average? | Bars either side of a zero line | A line of the difference | Two bars the reader must subtract |
| What makes up the total? | One stacked bar; a pie by rule 8 | A treemap for many nested parts | A pie with many slices |
| How has the mix changed? | A small chart per part | Stacked bars, up to four parts | A row of pies |
| Before and after? | A slope chart, or dots joined by a line | Bars of the change | Two pies |
| How is it spread? | Histogram | Box plots to compare groups; every point for few | A bar of the average |
| Do two measures move together? | Scatter | Two charts on one time axis | Two axes |
| Which few causes make most of it? | Pareto: sorted bars and a cumulative line | Sorted bars with the shares printed | A pie of causes |
| Is the process steady? | Control chart: average and limits | Values in time order | Comparing two points |
| When, over two categories? | Heatmap, such as hour by weekday | Small charts | 3D columns |
| Where? | A map, of rates and not totals | Sorted bars by region | A map when place isn't the point |
| What goes from where to where? | Sankey | A table of from and to | Arrows of equal width |
| How did we get from A to B? | Waterfall | A table with the subtotals | Stacked bars with negatives |
| What is scheduled when? | Gantt | A table sorted by date | A pie of hours |

### Process and quality data

- **Plot measurements in time order before averaging them.** A shift, a drift or an outlier
  shows at once (fact `chc-runseq`).
- **Control limits come from the process; tolerances come from the drawing.** A control chart
  asks whether the process changed, a tolerance whether the part is good. Label each
  (fact `chc-control`).

## Mistakes

- **Two lines on two axes "to show they're related".** The scales you picked set where they cross.
  For a relationship, use a scatter plot.
- **Invented data.** AI assistants fill gaps to look finished. Plot what exists,
  and mark sample data "example data" on the chart itself.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Bars not from zero | A bar or area axis that starts elsewhere | `GAP` | Start at zero, or plot the change |
| A line axis that doesn't say it's cut | It starts above zero with no note | `DRIFT` | Say so, or start at zero |
| Two axes | Two measures, two scales, one plot | `GAP` | Two charts, or index both to 100 |
| Missing shown as zero or joined | A drop to zero, or a line, across a gap | `GAP` | Break the line and say why |
| Pie past its limit | Over five slices, near-equal slices, or pies compared | `DRIFT` | Sorted bars |
| Average alone | A bar of a mean with no spread or count | `DRIFT` | Points, a box plot or a histogram |
| Chart where a number would do | One or two values drawn as a chart | `DRIFT` | Print the number and its comparison |

## Why

### The table

**The reason.** The Financial Times and the UK government both sort charts by relationship (facts
`chc-ftvv`, `chc-message`). **What it costs.** A common chart can look dull. **When to choose
differently.** A field's own chart, for that field's readers.

### Position and length first

**The reason.** In Heer and Bostock's 2010 repeat of Cleveland and McGill's 1984 study, people
judged proportions best by position; angle was worse and area worse again (fact `chc-position`).
Length against angle was not settled. A donut reads as exactly as a pie (fact `chc-donut`).

### Where good guides disagree

- **Pies.** The UK government says five slices at most, with one dominant; Datawrapper five; the
  Urban Institute fewer than five; Power BI fewer than eight; NN/g none. We take the first, the only
  one that asks for a dominant slice.
- **Two axes.** The UK government and the Urban Institute say avoid. Datawrapper added them in 2026,
  and still advises care: fine for readers who know them, or for one measure in two units. Power BI
  suggests one when scales differ. In a 2011 test, 15 people did worst with overlaid scales, but of
  one measure over two ranges, so it supports a ban without proving it (fact `chc-overlaid`). We
  keep the ban: a report's readers are rarely known.
- **A line's zero.** The Office for National Statistics (ONS) crops when it helps, and keeps zero
  when the trend still shows; the US design system starts at zero unless noted.
- **Bars and zero.** Every guide here that covers it says always. One 2024 study found that cutting
  the axis didn't hurt judging a difference, but could hurt judging growth (fact `chc-bar-study`).
  Readers do both, so the rule stands.
- **Gauges.** Power BI likes them for status; NN/g finds circular charts hard to read exactly. In a
  2018 study of 40 people, a bullet graph, a bar with its target marked, read more efficiently than
  a gauge (fact `chc-bullet`). A number beside its target takes least room.
- **Error bars.** ONS doesn't put them on bars, and a study found gradient or violin shapes read
  more soundly (fact `chc-errorbars`).

### Uncertainty and gaps

**The reason.** A bar looks exact, and a joined line claims data nobody has. **What it costs.**
Bands clutter a chart: ONS leaves them off when they wouldn't change the reading, and gives them
in the data (fact `chc-uncertain`).

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `chc-message` | UK Government Analysis Function (GAF): no chart without a message | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | "If you cannot write down the message your chart is giving in a few sentences, you should think again" | 2026-12-26 | 2027-12-26 |
| `chc-ftvv` | The FT's nine groups: deviation, correlation, ranking, distribution, change over time, part-to-whole, magnitude, spatial, flow | [Visual Vocabulary](https://raw.githubusercontent.com/Financial-Times/chart-doctor/main/visual-vocabulary/README.md) | "The standard way to show a changing time series" and "The standard way to show a statistical distribution" | 2026-12-26 | 2027-12-26 |
| `chc-basics` | NN/g: bar, line and scatter first | [NN/g](https://www.nngroup.com/articles/choosing-chart-types/) | "Researchers have found that bar charts, line charts, and scatter plots are easiest to understand." | 2026-12-26 | 2027-12-26 |
| `chc-position` | Heer and Bostock, CHI 2010: position read best; area worse than angle | [paper](https://idl.cs.washington.edu/files/2010-MTurk-CHI.pdf) | Checked by hand, 2026-12-26: “area to perform worse than angle, and both to be significantly worse than position” | 2026-12-26 | 2027-12-26 |
| `chc-donut` | Skau and Kosara, 2016: angle matters least; a donut is as accurate as a pie | [record](https://api.crossref.org/works/10.1111/cgf.12888) | "the donut chart being as accurate as the traditional pie chart" | 2026-12-26 | 2027-12-26 |
| `chc-table` | GAF: when a table beats a chart | [GAF tables](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/) | "you need to show values of very different sizes in the same display" | 2026-12-26 | 2027-12-26 |
| `chc-zero` | ONS: bars and areas start at zero | [ONS axes](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines) | "the axis should always start at zero" | 2026-12-26 | 2027-12-26 |
| `chc-bar-cut` | Urban Institute: show the change instead of cutting the axis | [Urban](https://urbaninstitute.github.io/graphics-styleguide/) | "consider adjusting the data to show percent change, difference, or some other similar adjustment" | 2026-12-26 | 2027-12-26 |
| `chc-line-cut` | ONS: a line's axis may be cropped, though zero is often best; the US Web Design System wants zero unless noted | [ONS axes](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines), [USWDS](https://designsystem.digital.gov/components/data-visualizations/) | "it is often still best to start your axis at zero if you can do this and still show the trend clearly" and "Line charts origin should start at zero, unless clearly noted." | 2026-12-26 | 2027-12-26 |
| `chc-trunc` | Correll, Bertini and Franconeri, CHI 2020: a cut axis exaggerates, on lines too, even when marked | [arXiv](https://arxiv.org/abs/1907.02035) | "even for designs with explicit visual cues that indicate truncation has taken place" | 2026-12-26 | 2027-12-26 |
| `chc-bar-study` | Long and Kay, CHI 2024: a cut that doesn't keep the relations in the data hurts judging growth; judging differences is unaffected | [paper](https://doi.org/10.1145/3613904.3642102) | Checked by hand, 2026-12-26: “truncating the y-axis does not affect task performance” | 2026-12-26 | 2027-12-26 |
| `chc-dual` | GAF and the Urban Institute: avoid two axes | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), [Urban](https://urbaninstitute.github.io/graphics-styleguide/) | "we do not recommend using dual axis charts" and "There are two exceptions to this rule" | 2026-12-26 | 2027-12-26 |
| `chc-dual-ok` | Datawrapper, July 2026: when two axes are safe | [Datawrapper](https://www.datawrapper.de/blog/dual-axis-charts-guide) | "Use dual-axis charts if your audience knows how to read them." and "Showing the same measure in two units" | 2026-12-26 | 2027-12-26 |
| `chc-pie` | GAF: five or fewer, a whole, one dominant. Others: Datawrapper "five max", Urban "fewer than 5", Power BI fewer than eight | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), [Datawrapper](https://www.datawrapper.de/blog/pie-charts), [Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips) | "there are five categories or fewer" and "Pie charts work best if you only have a few values" and "Pie charts are best when there are fewer than eight categories." | 2026-12-26 | 2027-12-26 |
| `chc-overlaid` | Isenberg and others, 2011: overlaid did worst; two x scales, one y | [HAL](https://inria.hal.science/inria-00638535v1) | "superimposed charts in which focus and context overlap on top of each other should be avoided" | 2026-12-26 | 2027-12-26 |
| `chc-bullet` | Wu and others, 2018, eye tracking, 40 people | [abstract](https://link.springer.com/chapter/10.1007/978-3-319-94947-5_74) | Checked by hand, 2026-12-26: “the bullet graph provides more efficient reading than gauges graphs” | 2026-12-26 | 2027-12-26 |
| `chc-3d` | Urban Institute: 3D distorts | [Urban](https://urbaninstitute.github.io/graphics-styleguide/) | "actually distorts the data values" | 2026-12-26 | 2027-12-26 |
| `chc-spread` | Weissgerber and others, PLOS Biology 2015: bars of averages hide the data | [PLOS](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) | "many different data distributions can lead to the same bar or line graph" | 2026-12-26 | 2027-12-26 |
| `chc-uncertain` | ONS: show it when it changes the reading; bands, not error bars on bars | [ONS uncertainty](https://service-manual.ons.gov.uk/data-visualisation/guidance/showing-uncertainty-in-charts) | "We do not use bar or column charts with error bars, as they are harder to interpret accurately." | 2026-12-26 | 2027-12-26 |
| `chc-errorbars` | Correll and Gleicher, 2014: gradient or violin plots over bars with error bars | [paper](https://graphics.cs.wisc.edu/Papers/2014/CG14/Preprint.pdf) | Checked by hand, 2026-12-26: “better alternatives for inferential tasks than bar charts with error bars” | 2026-12-26 | 2027-12-26 |
| `chc-gap` | GAF: don't join across missing data | [GAF charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) | "do not join the points either side of the missing data point" | 2026-12-26 | 2027-12-26 |
| `chc-runseq` | NIST: a run-sequence plot shows shifts and outliers | [NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/runseqpl.htm) | "Also, outliers can easily be detected." | 2026-12-26 | 2027-12-26 |
| `chc-control` | NIST: control limits hold almost all points while the process is in control; usually 3 sigma | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm) | "almost all of the data points will fall within these limits" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| GAF, ONS | Chart choice, axes, uncertainty | Open Government Licence v3.0: quoted, adapted in our words |
| FT Visual Vocabulary | The groups | The FT's MIT license covers its software only: short quotes |
| Urban Institute, Datawrapper, NN/g, Microsoft | Limits and exceptions | Copyright: short quotes, linked |
| USWDS, NIST | Line axis; control charts | US government work: quoted |
| The studies | What readers get right | Copyright of authors or publishers: one quote each |
