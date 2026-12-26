# Accessible charts

Read this for a chart someone may read with a screen reader, a keyboard, magnification or their
ears: what its text alternative says, the table beside it, what a charting library writes by
itself and what it leaves out, keyboard access, sound, and what studies with blind readers found.

Contrast, color-blind-safe series colors and choosing a library for other reasons are
`data-visualization`'s; which chart fits is `choosing-charts`'; the WCAG criteria, the law and
manual testing are `accessibility`'s. Charts inside Word, Excel and PowerPoint files are
`business-apps`' `office-themes-and-charts`, and a chart in a PDF its `pdf-from-code`.

## Rules

1. **Give every chart a name, a finding and its numbers.** The name is a short label on the chart.
   The finding is a sentence or two of visible text. The numbers are a table or a file. W3C asks
   for two of these parts, the short one and the long one (fact `ac-w3c-two-part`).
2. **Write the finding to levels 2 and 3 of the study's model:** extremes, totals and comparisons,
   then the trend or the exception. Blind readers ranked those most useful, and what the chart is
   made of least (fact `ac-levels`). Give the chart type and axes a few words.
3. **Leave opinion out of the alternative, or label it.** Most blind readers in the same study
   didn't want the author's interpretation (fact `ac-levels-opinion`). "Rose from 3 to 6 in March"
   is a finding. "A worrying jump" is an opinion.
4. **Put the finding and the table where everyone sees them** (fact `ac-w3c-visible`). Text only a
   screen reader gets goes out of date unnoticed; Highcharts' own guide warns of it (fact
   `ac-hc-hidden`).
5. **Don't put a table in `aria-describedby`.** The reference is read as one run of text, with no
   table to move through (fact `ac-w3c-describedby`). Give the table its own markup after the chart.
6. **Read what the library wrote before trusting it.** Most name nothing, some name the wrong
   thing, and the table below says which. Set the name yourself, from the text on the page.
7. **Never leave a control with no name.** A chart that takes keyboard focus says what it is and
   what the keys do. If it can't, take it out of the tab order and rely on the table.
8. **Whatever hovering shows, focus shows too,** or the table holds it.
9. **Treat sound as an extra.** It gives the shape of a series. It doesn't replace the text or the
   numbers, and it never starts by itself.
10. **Generate the text from the data that drew the chart,** and fail the build when the two
    differ. A model may draft the finding; a person or a check compares each number with the data.
11. **Test with a screen reader and a keyboard,** by `accessibility`'s method. A snapshot of the
    accessibility tree shows what's exposed, not how it sounds.

### The pattern

A visible heading, the chart, the finding, and the table folded under it:

```html
<figure>
  <h2 id="scrap-title">Scrap doubled from February to March</h2>
  <div id="scrap-chart" style="width: 40rem; height: 20rem"></div>
  <figcaption>
    <p id="scrap-text">
      Scrap fell from 4 to 3 panels in February, then rose to 6 in March, its highest.
    </p>
    <details>
      <summary>Scrap by month, as a table</summary>
      <table>
        <caption>Panels scrapped, January to March</caption>
        <thead>
          <tr><th scope="col">Month</th><th scope="col">Panels</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">January</th><td>4</td></tr>
          <tr><th scope="row">February</th><td>3</td></tr>
          <tr><th scope="row">March</th><td>6</td></tr>
        </tbody>
      </table>
    </details>
  </figcaption>
</figure>
```

The chart takes its name from the heading, so the finding isn't heard twice. In ECharts:

```js
const chart = echarts.init(document.getElementById("scrap-chart"), null, { renderer: "svg" });
chart.setOption({
  aria: {
    enabled: true,
    label: { description: document.getElementById("scrap-title").textContent.trim() },
    decal: { show: true },
  },
  xAxis: { type: "category", data: ["January", "February", "March"] },
  yAxis: { name: "Panels" },
  series: [{ name: "Scrapped", type: "bar", data: [4, 3, 6] }],
});
```

A canvas takes `role="img"` and an `aria-label`, or `aria-labelledby` naming the heading. An
inline SVG takes the same, with a `<title>` child as well if the page will be printed to PDF.

### What each library writes

Our own test on 2026-12-26: one three-bar chart in each, in Chromium 158, reading the accessibility
tree. No screen reader was run.

| Library | By default | What to add |
|---|---|---|
| Vega-Lite 6.5, SVG | Axes and every bar described; the chart is called "Vega visualization" (fact `ac-vl-description`) | `description`; no keyboard access |
| Vega-Lite 6.5, canvas | The chart's name only | `description`, and the table |
| ECharts 6.1 | Nothing; `aria` is off (fact `ac-echarts-off`) | `aria.enabled` with your own `label.description` |
| Highcharts 13.1 | An image named by its title (fact `ac-hc-without`) | The accessibility module: summary, points, arrow keys |
| Chart.js 4.6 | Nothing at all (fact `ac-chartjs`) | `role="img"` and a label on the canvas, and the table |
| Plotly.js 4.4 | Names for its toolbar buttons, none for the chart | A labeled figure around it, and the table |
| Observable Plot 0.6 | Generic names such as "bar" | `ariaLabel` and `ariaDescription`, both empty at first (fact `ac-plot-null`) |
| Recharts 3.11 | A focusable `role="application"` with no name | `title`, and a `Tooltip`, which speaks the values |
| matplotlib 3.11, SVG | No title, no role, letters drawn as shapes | `alt` on the `img` that shows it |

## Mistakes

- **Trusting ECharts' generated sentence.** For a bar chart with named categories it read out "the
  data for Jan is 0, 4", where 0 is the category's position. It also stops after ten items. Write
  the description, as above.
- **Turning on `aria` in a trimmed ECharts build and getting nothing.** The component has to be
  imported there (fact `ac-echarts-import`).
- **Leaving Vega-Lite's name alone.** "Vega visualization" tells a listener that a chart exists and
  nothing else.
- **A Recharts chart with no `Tooltip`.** Arrow keys still move, and nothing is announced.
- **"Bar chart showing scrap by month" as the whole alternative.** That's level 1, the kind blind
  readers ranked among the least useful.
- **One sentence as title, alternative and caption.** It's heard three times, without numbers.
- **Hiding the table from sighted readers.** People with low vision want it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Name | A chart, canvas or SVG with no name in the accessibility tree | `BLOCKER` | A name from the visible heading |
| Finding | No visible sentence with the key numbers | `GAP` | Extremes, comparison, trend |
| Data | No table or file of the plotted values | `GAP` | A table under the chart |
| Drift | Text or table that disagrees with the plotted data | `DRIFT` | Generate all three from one source |
| Generated text | A library's sentence shipped unread | `GAP` | Read it; write your own |
| Keyboard | Values reached only by hovering; focus on an unnamed element | `BLOCKER` | Name it, or remove the tab stop and give the table |
| Sound | Plays by itself, or is the only alternative | `BLOCKER` | A button, beside text and a table |
| Real use | No screen reader ever run on it | `UNVERIFIABLE-HERE` | A manual pass with one |

## Why

### A finding and a table, not a longer label

- **The advice:** a short name, a visible finding and the data, in place of a long `aria-label`.
- **The reason:** screen-reader users in one study got answers from online charts 61% less
  accurately than others and took about three times as long, and asked for tables and text (fact
  `ac-gap`). A label can't be moved through; a table can, cell by cell.
- **What others do, and why:** charting libraries generate a sentence listing values, because it
  needs nothing from the author. It has no finding in it.
- **What it costs:** a sentence per chart and room for a table. For thousands of points the table
  is a summary, with the full data as a file.
- **When to choose differently:** a sparkline or an icon beside its own number is decoration. Hide
  it from the tree and let the number speak.

### Levels 2 and 3

- **The advice:** extremes, comparisons and trends first; chart type and axes in passing.
- **The reason:** 30 blind and 90 sighted readers ranked descriptions at four levels. The blind
  readers put levels 2 and 3 on top. The sighted readers preferred 3 and 4, so an author's own
  taste misleads here (fact `ac-levels`).
- **What others do, and why:** many start with the chart type and axes, which is easy to check.
- **What it costs:** someone, or a tested function, has to look at the data.
- **When to choose differently:** when your own readers say so. The study ranked sentences and
  didn't measure understanding.

### Structure to explore, when the chart carries the work

- **The advice:** for a chart people analyze rather than glance at, offer more than one level of
  detail: summary, series, then points, by keyboard.
- **The reason:** a study with 13 blind and low-vision readers designed charts around structure,
  navigation and description, letting readers choose their own depth (fact `ac-rich`). VoxLens,
  which answers spoken questions and adds a summary and sound, raised accuracy by 122% for 21
  screen-reader users (fact `ac-voxlens`).
- **What others do, and why:** most products ship a picture with a label. Highcharts' module comes
  closest to the studied designs, and its license is commercial (fact `ac-hc-license`).
- **What it costs:** a library that supports it, or your own keyboard code and its tests. VoxLens'
  figure compares with an earlier study's participants, not a random split.
- **When to choose differently:** a chart in a report that's read once. The table is enough.

### Sound as an extra

- **The advice:** offer it on a button, with text and a table beside it.
- **The reason:** we found no controlled study on 2026-12-26 that compared sound with a table or
  text for accuracy. VoxLens' interviews found it helped people picture the data, among three modes.
- **What others do, and why:** Highcharts ships a sonification module (fact `ac-hc-sound`).
- **What it costs:** a stop button, and testing beside speech.
- **When to choose differently:** a long series whose shape is the point.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ac-w3c-two-part` | W3C asks for a short and a long alternative for a chart | [W3C tutorial](https://www.w3.org/WAI/tutorials/images/complex/) | "a two-part text alternative is required" | 2026-12-26 | 2027-12-26 |
| `ac-w3c-visible` | W3C advises showing long descriptions to everyone | [W3C tutorial](https://www.w3.org/WAI/tutorials/images/complex/) | "Make long descriptions available to everyone to reach a wider audience" | 2026-12-26 | 2027-12-26 |
| `ac-w3c-describedby` | Text referenced by `aria-describedby` loses its structure | [W3C tutorial](https://www.w3.org/WAI/tutorials/images/complex/) | "is treated as one continuous paragraph of text" | 2026-12-26 | 2027-12-26 |
| `ac-levels` | 30 blind readers ranked levels 2 and 3 highest, 1 and 4 lowest; 90 sighted readers preferred 3 and 4 | [Lundgard and Satyanarayan, 2021](https://vis.mit.edu/pubs/vis-text-model/) | "blind readers rank content and Levels 2 and 3 as most useful" | 2026-12-26 | 2027-12-26 |
| `ac-levels-opinion` | Most blind readers didn't want authors' interpretation | [Lundgard and Satyanarayan, 2021](https://vis.mit.edu/pubs/vis-text-model/) | "A majority of blind readers (63%, n=19)" | 2026-12-26 | 2027-12-26 |
| `ac-gap` | 36 screen-reader users against 36 others: 61.48% less accurate, 210.96% more time | [Sharif and others, ASSETS 2021](https://faculty.washington.edu/wobbrock/pubs/assets-21.01.pdf) | Checked by hand, 2026-12-26: “extract information 61.48% less accurately and spend 210.96% more time” | 2026-12-26 | 2027-12-26 |
| `ac-voxlens` | VoxLens: 21 users, 122% more accurate, 36% less time than an earlier study's participants | [UW News, 2022](https://www.washington.edu/news/2022/06/01/voxlens-adding-one-line-of-code-can-make-some-interactive-visualizations-accessible-to-screen-reader-users/) | "122% increased accuracy and 36% decreased interaction time" | 2026-12-26 | 2027-12-26 |
| `ac-rich` | A design study with 13 blind and low-vision readers | [Zong and others, 2022](https://arxiv.org/abs/2205.04917) | "13 blind and low vision readers" | 2026-12-26 | 2027-12-26 |
| `ac-vl-description` | Vega-Lite describes marks from the encoding, in SVG only | [Vega-Lite](https://vega.github.io/vega-lite/docs/encoding.html) | "By default, Vega-Lite generates a description based on the encoding" and "SVG output only" | 2026-12-26 | 2027-06-26 |
| `ac-echarts-off` | ECharts' `aria` is off by default | [ECharts handbook](https://echarts.apache.org/handbook/en/best-practices/aria/) | "This accessibility function is turned off by default" | 2026-12-26 | 2027-06-26 |
| `ac-echarts-import` | A trimmed ECharts build has to import `aria` | [ECharts handbook](https://echarts.apache.org/handbook/en/best-practices/aria/) | "aria components are no longer imported by default" | 2026-12-26 | 2027-06-26 |
| `ac-hc-without` | Without its module a Highcharts chart is an image named by its title | [Highcharts](https://www.highcharts.com/docs/accessibility/accessibility-module) | "is interpreted as an image with the chart title in the aria-label for the SVG" | 2026-12-26 | 2027-06-26 |
| `ac-hc-hidden` | Highcharts warns that hidden descriptions go stale | [Highcharts](https://www.highcharts.com/docs/accessibility/accessibility-module) | "are also prone to be forgotten if the chart is updated in the future" | 2026-12-26 | 2027-06-26 |
| `ac-hc-license` | Highcharts is licensed commercially, with the module included | [Highcharts](https://www.highcharts.com/docs/accessibility/accessibility-module) | "Every Highcharts license includes our Accessibility module" | 2026-12-26 | 2027-06-26 |
| `ac-hc-sound` | Highcharts has a sonification module | [Highcharts](https://www.highcharts.com/docs/sonification/getting-started) | "Highcharts supports audio charts through the sonification module" | 2026-12-26 | 2027-06-26 |
| `ac-chartjs` | Chart.js leaves the canvas' name to the author | [Chart.js](https://www.chartjs.org/docs/latest/general/accessibility.html) | "the accessibility has to be added with ARIA attributes on the canvas element" | 2026-12-26 | 2027-06-26 |
| `ac-plot-null` | Plot's `ariaLabel` and `ariaDescription` start empty | [Observable Plot](https://raw.githubusercontent.com/observablehq/plot/main/docs/features/accessibility.md) | "These default to null." | 2026-12-26 | 2027-06-26 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [W3C images tutorial](https://www.w3.org/WAI/tutorials/images/complex/) | Two-part alternatives | W3C terms: short quotes |
| [Vega-Lite](https://vega.github.io/vega-lite/), [Observable Plot](https://github.com/observablehq/plot), [Chart.js](https://www.chartjs.org/), [ECharts](https://echarts.apache.org/) | Defaults and options | BSD-3-Clause, ISC, MIT, Apache-2.0: short quotes |
| [Highcharts docs](https://www.highcharts.com/docs/) | The accessibility module | Highsoft terms: own words, short quotes |
| The studies in *Facts* | What readers ranked, and the measured gap | Their authors' and publishers': own words, short quotes |
| Our own test, 2026-12-26 | The library table and ECharts' sentence | Ours |
