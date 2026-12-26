# RESEARCH RUN R20c: Office documents, PDF and accessible charts, what R20b didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and designers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: visual-theme, dark-mode, data-visualization, choosing-charts, accessibility, word-documents, excel-modeling. They already hold the Design Tokens format, OKLCH, WCAG 2.2 contrast, color-blind-safe palettes, the main charting libraries' versions, dark mode on the web and the desktop, fonts and the Open Font License, which chart fits which data, an Office theme's twelve colors, and writing .docx and .xlsx from code, so leave those out.

## Rules

1. Primary sources first: Microsoft Learn and Microsoft Support, ECMA-376 and Microsoft's Open XML documentation, the PDF Association and PDF/UA, the W3C, each charting library's own documentation, and published studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R20c · FORM: research-result v1
Save as: R20c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make when they write Office files, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- No maintained tool builds an Office theme (.thmx) from design tokens, so people write the theme XML by hand or save it from PowerPoint.
- An Excel chart made by openpyxl or XlsxWriter keeps theme colors only if the code names them as theme colors, not as hex values.
- Word's and PowerPoint's dark modes change how a document looks on screen and never what's saved or printed. Colors set as automatic adapt, and fixed ones may not.
- Word's own PDF export makes a tagged file, and LibreOffice can write PDF/UA, while most HTML-to-PDF printing loses some structure.
- Published tests of AI-made charts find invented or misread values, overlapping labels and one stock look, and most of them test pictures of charts and not chart code.
- Highcharts has the most complete accessibility module, and most open-source libraries leave the text alternative to you.

## Questions

### Priority

1. Themes in Office: a theme's color, font and effect schemes, light and dark variants, how Word styles, Excel cells and PowerPoint charts refer to them, how to set them from Python, C# and PowerShell without breaking the file, and any maintained tool that goes from design tokens to a theme.
2. Charts in Excel, Word and PowerPoint made from code: what openpyxl, XlsxWriter, python-pptx, docx libraries and Open XML SDK can and can't do, with versions; native charts against pictures; and what LibreOffice, Excel for the web and Google Sheets change when they open one.
3. Dark mode for documents: how Word, PowerPoint, Excel, Outlook, Edge and Acrobat show a file in dark mode, which colors flip, what Outlook does to HTML mail, and how to make a file that reads well both ways.
4. Charts for people who can't see them: published guidance and studies on text alternatives, data tables, sonification and keyboard use; what Vega-Lite, Plotly, ECharts, Chart.js, Highcharts, Observable Plot, D3, matplotlib and Excel support, with versions; and how to write a useful description, with examples from the sources.
5. Charts and layouts AI makes: measured faults, with the model, the date and the sample, and any check that caught them.

### Standard

6. PDF from code: tagged PDF and PDF/UA from Word, LibreOffice, Chromium's print, WeasyPrint, Typst and LaTeX, with versions, tested with veraPDF or PAC in published results.
7. Controlled tests of a finding as a chart's title against a topic title, and of two measures on two y axes, with samples and effects. Say if none exists.
8. Printed shop documents: type size, contrast, revision marks and barcodes on paper read at a machine, from standards or studies.
