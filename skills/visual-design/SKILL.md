---
name: visual-design
description: "How interfaces, charts and documents look and who can use them: tokens, palettes, fonts, dark mode, contrast, accessibility and WCAG, charts, dashboards. Read it before styling, charting or checking accessibility, or a question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Visual design

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How a program, a chart or a document looks: its colors, spacing and type kept as design tokens and
built for every place they land, dark mode, contrast, and choosing, building and planning charts and
dashboards. How the program behaves (status, dialogs, settings) belongs to `user-experience`; markup
and the HTML side of accessibility to `coding`'s `html-coding`; diagrams and documentation to
`house-style`. Accessibility, from WCAG and the law to testing, is `accessibility`'s. A company's
own palette and template belong in that company's repository, never in this one. Pinning the
libraries named here follows the project-bootstrap-and-audit standard's dimension 8, *Dependencies*.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one
that fits before answering.

1. **Colors, spacing and type are tokens,** in one file, built for each target: CSS, charts and
   documents. A screen or chart never hard-codes a value the tokens hold.
2. **Dark mode is a second set of values for the same tokens,** not a second design.
3. **Measure contrast on the color that ships,** and never round a ratio up to pass.
4. **Color never carries meaning alone:** pair it with a label, a shape, a pattern or text.
5. **A chart states its takeaway in words and offers its data.** Its type fits the comparison it
   makes, every number has something to compare it with, and what the point doesn't need is left
   out.
6. **Take each standard's status and each library's version from the Facts.** Several popular
   charting libraries haven't released in years, and a token format can be stable without being
   a W3C standard.
7. **Every interface is built to be usable by everyone.** The target, the laws, their dates and
   the tests are `accessibility`'s; read it for any question on WCAG, ARIA, screen readers or
   accessible documents.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`default-look`](references/default-look.md) | One plain, ready-made look for a public app, page, report or picture with no brand of its own, and for several projects that should match: a stylesheet to copy, fonts every system already has, five text sizes, five spaces, light and dark colors, buttons, tables, forms, and what carries over to a desktop program, a command line, a document or a README |
| [`visual-theme`](references/visual-theme.md) | Theming an interface or a document: design tokens in the DTCG format and building them with Style Dictionary, naming tokens by role, OKLCH, WCAG contrast thresholds and large text, Windows contrast themes (forced colors), and Office's color scheme |
| [`dark-mode`](references/dark-mode.md) | Adding or fixing dark mode: surface colors and raised layers on Apple, Material 3, Fluent, GNOME and KDE, accents, shadows and pictures, `color-scheme` and `light-dark()`, following the system setting and its live changes, what studies found about reading and eye strain, and WCAG 3 and APCA |
| [`type-and-fonts`](references/type-and-fonts.md) | Fonts: system font stacks, Aptos, web fonts that don't move the page (`font-display`, `size-adjust`), variable fonts and subsetting, text size, line length and spacing, figures that line up in tables, and bundling a font under the Open Font License |
| [`data-visualization`](references/data-visualization.md) | Building a chart: never color alone, color-blind-safe palettes from the tokens, the takeaway in words with the data on offer, contrast of marks, choosing a charting library by where the chart lands and how active it is, and figures computed in one run, stamped with when they were made |
| [`choosing-charts`](references/choosing-charts.md) | Which chart for which data: change, ranking, targets, parts of a whole, spread, relationships, process data, flows and schedules; when a table or one number is better; where an axis starts; and pies, two axes, gauges, 3D, uncertainty and missing data, with where published guides disagree |
| [`readable-charts-and-dashboards`](references/readable-charts-and-dashboards.md) | How much to show and how to make it easy to read: how many lines, slices and charts, rounding, titles, direct labels, order, gridlines, annotation and highlighting; and dashboards: whether to build one, which figures, their comparisons, layout, one screen or scrolling, and data age |
| [`accessible-charts`](references/accessible-charts.md) | Charts for people using a screen reader, a keyboard or sound: what the text alternative says and how long, the table beside it, what ECharts, Chart.js, Recharts, Vega-Lite, Highcharts and Plotly write by themselves and leave out, sonification, and what studies with blind readers found |
| [`accessibility`](references/accessibility.md) | Making desktop, web and document interfaces usable by everyone: WCAG 2.2 AA and its new criteria, WCAG 3.0's draft status, the ADA Title II rule, the European Accessibility Act with EN 301 549, and Section 508 with their dates, ARIA's first rule and the APG patterns, keyboard and focus, contrast themes, reduced motion and reflow, UI Automation, AT-SPI and AppKit with Qt and GTK, screen readers to test with, automated checkers and what they miss, and tagged Word and PDF/UA documents |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
