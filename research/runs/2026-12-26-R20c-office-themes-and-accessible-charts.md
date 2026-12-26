# Verification: R20c Office documents and accessible charts follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`accessible-charts`, `office-themes-and-charts`, `pdf-from-code` or the modules beside them were
checked at their sources the same day, and each has a fact row in its module. The report below is
unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| XlsxWriter 3.3.0 added `use_custom_theme()` for .thmx, .xlsx and theme1.xml | verified | Its changes page; run on 3.3.7 with a theme1.xml (a .thmx path is in its source, not run) |
| XlsxWriter theme color is `Color(color, shade)` | contradicted | Run on 3.3.7: `Color(9, 4)`, as XlsxWriter's own docs print it, raises `TypeError`; `Color((9, 4))` and `Color.theme(9, 4)` work |
| XlsxWriter latest is 3.3.4 (our module) | contradicted | PyPI: 3.3.7, 2026-12-19 |
| XlsxWriter pivot tables hold no data until refreshed | verified | Its changes page |
| openpyxl and python-pptx have no theme route | contradicted in part | openpyxl writes `wb.loaded_theme` (undocumented) when set; run on 3.1.5. python-pptx 1.0.2: none found, package edit works |
| Uncolored and scheme-color series follow the theme | verified in XML and LibreOffice only | Our run, LibreOffice 24.2.7 and 26.8.4 |
| python-docx: the theme color wins over the hex | verified as documented; LibreOffice draws the hex | python-docx API page; our run |
| Loading and saving with openpyxl keeps charts and drops their alt text | verified | Our run, openpyxl 3.1.5 |
| Word and Excel dark mode print light; Word charts may not map | verified | Microsoft Support pages |
| PowerPoint recolors slides in dark mode | couldn't be checked | No Microsoft statement found |
| Open XML SDK theme part, `ApplyTheme`, `ApplyDocumentTheme` | verified as documented, not run | Microsoft Learn |
| Word tags a PDF only through Save As with the option selected | qualified | Microsoft Support: "ensure" it's selected; on a Mac another choice, through an online service |
| Playwright's `page.pdf` is untagged by default; the protocol leaves it to the embedder | verified | Playwright docs, DevTools protocol JSON, and our run |
| Chromium's tagged PDF passes PDF/UA | contradicted | veraPDF 1.30.4: fails four rules |
| LibreOffice PDF/UA option gives a conforming file | verified from Word; not for a picture without alt text; decks fail | veraPDF on 26.8.4 and 24.2.7 output |
| WeasyPrint and Typst PDF/UA-1 conform | verified for our document | veraPDF; both projects' docs |
| WeasyPrint PDF/UA-2 conforms | contradicted | veraPDF `ua2`: fails three |
| LibreOffice 26.2 ended 2026-11-30 | verified | LibreOffice blog, 2026-12-22 |
| veraPDF exit codes, and PDF/A-1b as the fallback profile | verified | veraPDF CLI docs, and our run |
| Vega-Lite and ECharts write text alternatives by themselves | contradicted in part | Vega-Lite does, in SVG, but names the chart "Vega visualization". ECharts' is off by default, and misreads category axes ("the data for Jan is 0, 4") |
| Highcharts' accessibility module is in every license | verified | Highcharts docs; run on 13.1.1 |
| Blind readers rank levels 2 and 3 highest (30 blind, 90 sighted) | verified | The paper's full HTML; it isn't in the abstract |
| No measured effects of accessible charts found | contradicted | Sharif 2021: 61.48% less accurate, 210.96% more time (PDF read by hand). VoxLens 2022: 122% more accurate, 36% less time, against an earlier study's participants (UW News, and the CHI paper) |
| Rich screen reader study, 13 readers | verified | arXiv 2205.04917 abstract |
| A controlled comparison of sound with tables or text | not found | One search; the module says so |
| GPT-4V judged chart layout in VisEval | contradicted in part, not used | The paper says its accuracy wasn't high enough for overflow and overlap, so positions were measured in a browser |
| LibreOffice tags by default since 7.6 | couldn't be checked, left out | Its wiki refuses scripted reads |
| Every other claim in R20c | not used | Not opened |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R20c · FORM: research-result v1
Save as: R20c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

**Bottom line:** Four of the six "What we believe" items need correcting or narrowing. XlsxWriter can now load a custom .thmx theme and write theme colours into charts. Excel for Windows does darken cells in dark mode.\[1\] Vega-Lite and ECharts write chart text alternatives automatically.\[2\]\[3\] Several published benchmarks of AI-made charts test generated code, not just pictures. Word makes a tagged PDF only when you use Save As and the structure-tags option is on.

**How to read the labels.** Every citation carries one of two labels:
- **[O]**: the page was opened and read, by me or by the research subagent.
- **[S]**: the wording was seen only in a search-result excerpt and the page was not opened. These need checking before use, as the brief requires.

All sources were read on 26 Dec 2026 unless a page date is given. Where no verbatim wording was seen, the quote column says "paraphrased".

## 1. Summary

- XlsxWriter 3.3.0 (22 Oct 2026) added `use_custom_theme()`, which takes a .thmx, an .xlsx or a theme1.xml file **[S]**. That is the first maintained Python writer found that consumes a whole Office theme.\[4\]
- XlsxWriter's `Color(color, shade)` writes real theme colours (index 0–9, shade 0–5), and the docs say Color objects work in `add_chart()` **[S]**.\[5\] Use them instead of hex if a chart must follow the theme.
- No maintained open-source tool was found that turns design tokens (DTCG) into a .thmx. One web app claims .thmx export (marketing claim, unverified).\[6\] One open-source project lists .thmx export as a requirement it hasn't built yet **[S]**.\[7\]
- Word dark mode recolours what you see on screen only: Microsoft says the document "will print with the light mode page color" **[O]**.\[8\] Charts, text boxes and equations "may not map to Dark Mode" **[O]**.\[8\]
- Excel for Windows now has a dark mode that darkens the sheet, cells included **[O]**.\[1\]\[9\] The old belief that only Word and PowerPoint have document-level dark modes is out of date.
- Microsoft's general appearance page says Word and Outlook recolour documents and e-mails in the Black theme **[O]**.\[10\] It doesn't say PowerPoint does. No primary source states what happens to PowerPoint slides.
- New Outlook darkens the reading pane, with a "Turn on the lights" control that shows the original formatting **[O]**.\[11\] Microsoft publishes no description of its recolouring algorithm. The `data-ogsc`/`data-ogsb` hooks are documented only by third parties.\[12\]\[13\]
- Acrobat's Dark Gray theme covers the interface (menus, scroll bar, comments pane).\[14\]\[15\] Adobe never says outright that page content stays unchanged **[O, partly from snippet]**.
- Word's own PDF export is tagged only through Save As with "Document structure tags for accessibility" selected **[S]**. Print-to-PDF produces an untagged file: the University of Bath Learning and Teaching Hub warns that it "creates an untagged PDF" (secondary **[S]**).
- LibreOffice has had PDF/UA export since 7.0, makes tagged PDF by default since 7.6, and fixed a "PDF/UA-2 generation is incorrect" bug in 26.2.2 **[S]**.\[16\]\[17\]\[18\] The current release is 26.8.4 (22 Dec 2026), and 26.2 reached end of life on 30 Nov 2026 **[S]**.\[19\]
- Highcharts' accessibility module comes with every licence and supports keyboard navigation, screen readers and Windows High Contrast Mode **[S]**. Without the module, a chart is read out as a single image **[S]**.\[20\]\[21\]
- Chart.js leaves accessibility to you: role, aria-label or fallback content on the canvas **[S]**.\[22\] Vega-Lite generates mark descriptions by default (SVG only) **[S]**,\[23\] and ECharts generates a whole-chart description once `aria.show` is true **[S]**.\[3\]\[24\]
- The best-cited study on chart descriptions is Lundgard & Satyanarayan (IEEE VIS 2021): 30 blind and 90 sighted readers differed significantly on which content was most useful **[O]**.\[25\]
- VisEval (2024) tested LLM-written chart code on 2,524 queries **[O]**.\[26\] It found unexecutable code, wrong axis mappings, ignored sorting and legends placed outside the canvas **[S]**.\[27\]\[28\]
- python-pptx (1.0.2, 7 Aug 2024) and openpyxl (3.1.5, 28 Jun 2024) have had no release in over 12 months **[S]**.\[29\]\[30\] Treat both as slow-moving and pin their versions.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | No maintained tool builds a .thmx from design tokens; people hand-write theme XML or save from PowerPoint. | **Mostly confirmed, but out of date in one respect** | No maintained open-source tokens-to-.thmx tool was found. XlsxWriter (3.3.0, Oct 2026) and rust_xlsxwriter can now *apply* a supplied .thmx or theme1.xml to a workbook, so the hand-written or PowerPoint-saved theme can be reused from code.\[4\]\[31\] One web app (officetheme.online) markets .thmx export; this is unverified and a marketing claim.\[6\] | https://xlsxwriter.readthedocs.io/changes.html [S]; https://officetheme.online/ [S]; https://github.com/nonagenticai/conveyor/issues/2742 [S] |
| C2 | openpyxl/XlsxWriter charts keep theme colours only if the code names them as theme colours, not hex. | **Confirmed for XlsxWriter; openpyxl not verified** | XlsxWriter's `Color(color, shade)` writes theme colours and works in `add_chart()`.\[5\] A secondary source says Excel's automatic series colours follow the theme accents when no colour is set.\[32\] Leaving colours unset probably also keeps them theme-linked, but no primary source confirms this. | https://xlsxwriter.readthedocs.io/working_with_colors.html [S]; https://github.com/chh-ay/sheetwrite/pull/1741 [S, secondary] |
| C3 | Word's and PowerPoint's dark modes change only the on-screen look; automatic colours adapt, fixed ones may not. | **Partly wrong / out of date** | Word: confirmed that the effect is screen-only and printing uses the light page colour.\[8\] Microsoft also says colours in the document "will also be shifted",\[33\] and some objects (charts, text boxes, equations) may not map.\[8\] **Excel for Windows also has a document dark mode** that darkens cells.\[1\] **PowerPoint:** no primary source says slides recolour. Microsoft names only Word and Outlook as recolouring content.\[10\] "Automatic colours adapt" is not stated by any primary source (secondary only). | https://support.microsoft.com/en-us/word/dark-mode-in-word [O]; https://support.microsoft.com/en-us/excel/dark-mode-in-excel [O]; https://support.microsoft.com/en-us/office/foundations-experiences/change-the-look-and-feel-of-microsoft-365 [O] |
| C4 | Word's PDF export makes a tagged file; LibreOffice can write PDF/UA; HTML-to-PDF printing loses structure. | **Needs qualification** | Word tags only via Save As / Save a Copy with "Document structure tags for accessibility" selected. Print-to-PDF gives an untagged file (University of Bath Learning and Teaching Hub guidance, secondary). LibreOffice: PDF/UA option since 7.0; tagged PDF by default since 7.6; a PDF/UA-2 generation bug fixed in 26.2.2; PDF/UA-2 further improved in the 27.2 notes. HTML-to-PDF: not covered by any source in this run. | https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps [S]; https://wiki.documentfoundation.org/ReleaseNotes/7.6 [S]; https://whatsnew.libreoffice.org/26.2.2/ [S] |
| C5 | Tests of AI charts find invented/misread values, overlapping labels and one stock look; most test pictures, not code. | **Partly wrong** | VisEval and the "Visualization Generation with LLMs" evaluation test generated *code* and the rendered result. ChartMimic and its successors test image-to-code generation.\[26\]\[34\]\[35\] So code is tested widely. Faults found include unexecutable code, wrong data mapping, ignored sorting, legends off the canvas and text overflow.\[27\]\[28\] "One stock look" was not found in any measured study. | https://arxiv.org/abs/2407.00981 [O]; https://ieeevis.org/year/2024/program/paper_v-full-1332.html [S]; https://arxiv.org/html/2401.11255v2 [S] |
| C6 | Highcharts has the most complete accessibility module; most open-source libraries leave the text alternative to you. | **First half unverified, second half partly wrong** | No independent comparison names Highcharts "most complete"; its feature set is broad (keyboard, screen reader, voice input, high contrast, sonification portal) **[S]**.\[21\] Among open-source libraries, Vega-Lite auto-generates ARIA descriptions for marks (SVG only),\[23\] and ECharts auto-generates a chart description when `aria.show` is true.\[2\]\[3\] Chart.js does leave it entirely to you.\[22\] | https://www.highcharts.com/docs/accessibility/accessibility-module-feature-overview [S]; https://vega.github.io/vega-lite/docs/encoding.html [S]; https://echarts.apache.org/handbook/en/best-practices/aria/ [S]; https://www.chartjs.org/docs/latest/general/accessibility.html [S] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | XlsxWriter latest release | 3.3.7, 19 Dec 2026 (secondary tracker) | https://packagetrack.dev/pypi/xlsxwriter [S, secondary] | "3.3.7 19 Dec 2026" | read 26 Dec 2026\[36\] |
| F2 | XlsxWriter custom theme support | `use_custom_theme()` added in 3.3.0 | https://xlsxwriter.readthedocs.io/changes.html [S] | "user supplied .thmx, .xlsx or theme1.xml file" | 22 Oct 2026\[4\] |
| F3 | XlsxWriter theme colours | `Color(color, shade)`, 0–9 × 0–5 | https://xlsxwriter.readthedocs.io/working_with_colors.html [S] | "Theme colors from the standard palette of 60 colors" | read 26 Dec 2026\[5\] |
| F4 | XlsxWriter theme fonts | Setting a font name drops the theme link | https://xlsxwriter.readthedocs.io/format.html [S] | "sets the scheme to \"none\" automatically" | read 26 Dec 2026\[37\] |
| F5 | XlsxWriter Excel 2023 theme | `excel_2023_theme` option (Aptos) | https://xlsxwriter.readthedocs.io/workbook.html [S] | "Change the default workbook theme to the Excel 2023 Office/Aptos theme" | read 26 Dec 2026\[38\]\[39\] |
| F6 | openpyxl latest | 3.1.5, 28 Jun 2024 | https://openpyxl.pages.heptapod.net/openpyxl/changes.html [S] | paraphrased (page title "3.1.5 (2024-06-28)") | 28 Jun 2024\[30\] |
| F7 | python-pptx latest | 1.0.2, 7 Aug 2024; 0 releases in last 12 months | https://vigia.coredls.cloud/pypi/python-pptx [S, secondary] | "published 0 stable releases in the last 12 months" | 20 Dec 2026\[29\] |
| F8 | Theme structure | colour, font and format (effect) schemes | https://learn.microsoft.com/en-us/office/open-xml/presentation/structure-of-a-presentationml-document [S] | "combination of color scheme, font scheme, and format scheme" | read 26 Dec 2026\[40\] |
| F9 | Font scheme | major (headings) + minor (body) fonts | https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.fontscheme?view=openxml-3.0.1 [S] | "a pair of major and minor fonts" | read 26 Dec 2026\[41\] |
| F10 | Word theme colour mapping | `w:clrSchemeMapping` maps e.g. background1→light1 | https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.colorschememapping?view=openxml-3.0.1 [S] | "enables multiple theme colors to be chained together" | read 26 Dec 2026\[42\] |
| F11 | Word dark mode printing | Prints with light page colour | https://support.microsoft.com/en-us/word/dark-mode-in-word [O] | "your document will print with the light mode page color" | ms.date 13 Aug 2026; updated 26 Nov 2026\[8\] |
| F12 | Word dark mode limits | Charts, text boxes, equations may not map | https://support.microsoft.com/en-us/word/dark-mode-in-word [O] | (same source as F11; quote limit reached) paraphrased | updated 26 Nov 2026\[8\] |
| F13 | Excel dark mode (Windows) | Darkens menus and sheet background | https://support.microsoft.com/en-us/excel/dark-mode-in-excel [O] | "a dark color scheme for both the menu controls and the sheet background" | ms.date 29 Apr 2026\[1\] |
| F14 | Which apps recolour content | Word and Outlook (Black theme) | https://support.microsoft.com/en-us/office/foundations-experiences/change-the-look-and-feel-of-microsoft-365 [O] | "Word and Outlook recolor your documents and e-mails" | ms.date 26 Mar 2026\[10\] |
| F15 | New Outlook dark mode | Dark reading pane; "Turn on the lights" | https://support.microsoft.com/en-us/outlook/mail/dark-mode-in-outlook [O] | "the reading pane has a dark background to reduce eye strain" | ms.date 14 Dec 2026\[11\] |
| F16 | Outlook.com/new Outlook recolour hooks | `data-ogsc`, `data-ogsb` (+ `data-ogac`, `data-ogab`) | https://www.courier.com/blog/dark-mode-email-design [S, secondary] | "it stores the original value in a data attribute" | read 26 Dec 2026\[12\] |
| F17 | Acrobat dark theme scope | Menus, context menu, scroll bar, comments pane | https://helpx.adobe.com/acrobat/using/viewing-pdfs-viewing-preferences.html [O, theme text from snippet] | "extended to include the top menu, on-page context menu, scroll bar" | 26 Feb 2026\[14\] |
| F18 | Word tagged PDF | Option "Document structure tags for accessibility" | https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps [S] | "select Document structure tags for accessibility" | read 26 Dec 2026\[43\] |
| F19 | LibreOffice tagged PDF default | Since 7.6 | https://wiki.documentfoundation.org/ReleaseNotes/7.6 [S] | "Tagged PDF is now produced by default" | 2023 (7.6 notes)\[18\] |
| F20 | LibreOffice current | 26.8.4, 22 Dec 2026; 26.2 EOL 30 Nov 2026 | https://blog.documentfoundation.org/blog/2026/12/22/libreoffice-26-8-4/ [S] | "the only supported family since LibreOffice 26.2 reached end of life" | 22 Dec 2026\[19\] |
| F21 | LibreOffice PDF/UA-2 | Bug "PDF/UA-2 generation is incorrect" fixed in 26.2.2 | https://whatsnew.libreoffice.org/26.2.2/ [S] | "PDF/UA-2 generation is incorrect" | read 26 Dec 2026\[16\] |
| F22 | Highcharts module licensing | Included in every licence | https://www.highcharts.com/docs/accessibility/accessibility-module [S] | "Every Highcharts license includes our Accessibility module" | read 26 Dec 2026\[20\] |
| F23 | Highcharts without module | Read as one image with title | https://www.highcharts.com/docs/accessibility/accessibility-module [S] | (same source; quote limit) paraphrased | read 26 Dec 2026\[20\] |
| F24 | Chart.js | Accessibility added by you on the canvas | https://www.chartjs.org/docs/latest/general/accessibility.html [S] | "it is up to the user to create the canvas element" | read 26 Dec 2026\[22\] |
| F25 | Vega-Lite | Default mark descriptions, SVG only | https://vega.github.io/vega-lite/docs/encoding.html [S] | "Vega-Lite generates a description based on the encoding" | read 26 Dec 2026\[3\]\[23\] |
| F26 | ECharts | Auto description with `aria.show: true`; AriaComponent import needed (v5+) | https://echarts.apache.org/handbook/en/best-practices/aria/ [S] | "aria components are no longer imported by default" | read 26 Dec 2026\[44\] |
| F27 | Description study | 30 blind + 90 sighted readers; 2,147 sentences | https://arxiv.org/abs/2110.04406 [O] | "these reader groups differ significantly on which semantic content" | 8 Oct 2021\[25\] |
| F28 | VisEval dataset | 2,524 queries, 146 databases | https://arxiv.org/abs/2407.00981 [O] | "2,524 representative queries covering 146 databases" | v2 7 Aug 2024\[26\] |
| F29 | Vega-Lite LLM errors | 77.69% of incorrect outputs were Vega-Lite format errors | https://arxiv.org/html/2401.11255v2 [S] | "77.69% of the incorrect outputs are due to Vega-Lite format errors" | read 26 Dec 2026\[34\] |
| F30 | Chart-to-code scores | GPT-4o ChartMimic Direct: exec 93.2, low 79.0, high 83.5 | https://www.sota2.com/research/sota/chart-to-code-on-chartmimic-direct [S, secondary aggregator] | paraphrased | read 26 Dec 2026\[45\] |
| F31 | AstroVisBench | ~43% of LLM code failed to execute | https://arxiv.org/pdf/2505.20538 [S] | "Around 43% of all the code generated by all the subject LLMs fails" | 2025\[46\] |

## 4. Findings

### 4.1 Themes in Office

**Structure.** A theme part (`theme1.xml`) holds `a:themeElements` with three children **[S]**:\[47\]\[48\]
- `clrScheme`: twelve colours.
- `fontScheme`: a major (heading) font and a minor (body) font.
- `fmtScheme`: fills, lines and effects.

Microsoft's PresentationML overview describes a theme as a "combination of color scheme, font scheme, and format scheme" (format is also called effects) **[S]**.\[40\] The Open XML SDK maps these to `ThemeElements`, `ColorScheme`, `FontScheme` and `FormatScheme` in `DocumentFormat.OpenXml.Drawing` **[S]**.\[48\]

**Light and dark variants.** Office has no "dark theme variant" inside the theme part. Light and dark are handled by mapping:
- Word: `w:clrSchemeMapping` in settings maps logical names (background1, text1…) onto the theme's dk1/lt1/dk2/lt2 **[S]**.\[42\]
- PowerPoint: `p:clrMap` on the slide master, which a layout or slide can override with `clrMapOvr`, as the SDK's own presentation sample does **[S]**.\[49\]

A dark deck is therefore usually the same theme with bg1↔dk1 swapped in the colour map. That is an inference from the schema; no Microsoft how-to for "dark theme variants" was found.

**How content refers to the theme.**
- Excel cells: through theme colour indices plus tint, and through font scheme "minor"/"major". In XlsxWriter, an explicit font name sets scheme "none" and breaks the link to the theme font **[S]**.\[37\]
- Word: styles use theme colour names and the font slots (+Headings / +Body). This is not separately sourced in this run.
- PowerPoint charts: `a:schemeClr` references. This is not separately sourced in this run.

**Setting a theme from code without breaking the file.**
- **C# / Open XML SDK:** Microsoft's how-to "Replace the theme part in a word processing document" swaps the ThemePart as a whole **[S]**.\[50\] Replacing the whole part is the safe pattern; hand-editing pieces risks an invalid scheme. The current Open XML SDK version was not found; Learn pages reference the 3.0.1 API view.
- **Python:** XlsxWriter ≥3.3.0 `workbook.use_custom_theme("X.thmx")` **[S]**.\[38\] Pair it with `default_format_properties` so the default font matches the theme, or use `excel_2023_theme: True` for Aptos **[S]**.\[4\]\[38\]\[39\] rust_xlsxwriter has the same feature, and its docs say it must be called before any worksheet is added **[S]**.\[51\] Whether openpyxl or python-pptx have theme-replacement APIs was not found.
- **PowerShell:** no primary source found for COM or SDK theme application (not found).

**Tokens to theme.** No maintained tool found (see C1). The officetheme.online web app advertises "instant .thmx export" (marketing; not tested).\[6\] The open-source "conveyor" project's issue #2742 lists .thmx export as a requirement it has not yet built **[S]**.\[7\] Practical path: generate `theme1.xml` from tokens with your own script, validate it by opening the file in PowerPoint, then feed it to XlsxWriter or the Open XML SDK.

### 4.2 Charts made from code

| Library | Version (release) | Native charts? | Theme colours in charts | Notes |
|---|---|---|---|---|
| XlsxWriter | 3.3.7 (19 Dec 2026, secondary tracker) [S] | Yes, native Excel charts | Yes, `Color(color, shade)` in `add_chart()` [S] | Write-only. 3.3.5 fixed a corrupt-file bug with strings that look like rich-string XML [S]. 3.3.3 added pivot tables whose data "isn't stored in the file" [S].\[4\]\[36\] |
| openpyxl | 3.1.5 (28 Jun 2024) [S] | Yes (read/write) | not verified | 3.1.0 "mapped chartspace graphical properties to charts" [S]. An old bug, "Charts created with openpyxl cannot be styled", was fixed in 2.6.2 [S].\[52\]\[53\] |
| python-pptx | 1.0.2 (7 Aug 2024) [S] | Yes, native charts with embedded workbook | not verified | No release in the last 12 months [S].\[29\] |
| Open XML SDK | not found | Yes (any part) | Yes (raw `schemeClr`) | Version and end-of-support not found. |
| Word libraries (python-docx, docx.js) | not found | not found | not found | Not covered. |

**Native charts or pictures.** No primary source was found comparing the two. Inference: native charts keep the data and theme links and can be edited. Pictures need alt text and a data table to be accessible.

**What LibreOffice, Excel for the web and Google Sheets change on opening.** Not found in this run, apart from the openpyxl note that LibreOffice files can have "confusing stylesheet definitions" **[S]**.\[54\]

### 4.3 Dark mode for documents

| App | What changes in dark mode | Saved/printed file | Source |
|---|---|---|---|
| Word (Win/Mac/web) | Menus *and* page background; document colours "shifted"; View > Switch Modes; option "Never change the document page color" | Prints with light page colour | Word Support page [O]; Insider blog [S]\[8\]\[33\] |
| Excel (Windows) | Menus and sheet background, cells included; View > Switch Modes | Prints with light page colour [O] | Excel Support page [O]\[1\] |
| Excel Mac/web | not found | – | – |
| PowerPoint | No primary statement; Microsoft lists only Word and Outlook as recolouring content | – | Look-and-feel page [O] (inference) |
| Outlook (new/web) | Dark reading pane; "Turn on the lights" per message; compose toggle; View > "Light Reading Pane" | Mail as sent is unchanged (inference) | Outlook Support page [O]\[11\] |
| Outlook (classic) | Sun/moon icon switches message background; option "Never change the message background color" | – | Support mirror snippet [S]\[10\]\[55\] |
| Edge | not covered | – | – |
| Acrobat | Interface only (Dark Gray theme); pages unchanged per user reports; Accessibility > Replace Document Colors darkens pages | – | Adobe helpx [O/S]\[56\]\[57\] |

**Outlook and HTML mail.** Microsoft says only that Outlook "recolors" e-mails **[O]**.\[10\] The documented hooks come from third parties:
- Outlook.com, new Outlook and Outlook mobile store original colours in `data-ogsc`/`data-ogsb`, which you can target with CSS **[S, secondary]**.\[12\]\[13\]
- Rémi Parmentier's 2021 analysis of Outlook.com's source code (hteumeuleu.com, which Courier's blog cites) says Outlook.com changes only colours below 4.5:1 contrast against its dark background **[S, secondary; unverified]**.
- A Microsoft Q&A volunteer moderator (not official) says classic Outlook renders with Word's engine **[S]**.\[58\]

**Making one file that reads both ways.**
- Use theme and automatic colours, not hard-coded black on white.
- Check charts, text boxes and equations in Switch Modes, because Microsoft says they may not map.\[8\]
- For e-mail, avoid pure #000/#FFF, give logos transparent backgrounds with a light outline, and add `data-ogsc` overrides (secondary guidance).\[59\]

### 4.4 Charts for people who can't see them

**Studies.** Lundgard & Satyanarayan (IEEE TVCG 2022, VIS 2021) **[O]**:\[25\]
- **What was measured:** which kinds of description content readers ranked most useful.
- **Sample:** a model built from 2,147 sentences, then 30 blind and 90 sighted readers.\[25\]
- **Effect:** the groups "differ significantly" on which content they rank most useful.\[25\] Effect size not given in the abstract.
- **Replication:** Eliza & Rahman's 2026 MLLM-claims study (arXiv 2607.25021, 24 Sep 2026) analyses 1,224 descriptions of 102 visualizations from three MLLMs but did not test them with blind readers **[O]**.

Other findings:
- Chen, Iyer & Pavel (ASSETS '25, arXiv 2507.15692) ran a controlled study with 15 blind and low-vision participants: showing variation across MLLM descriptions raised their ability to spot unreliable claims 4.9-fold versus single descriptions, and 14 of 15 preferred seeing variations **[O]**.
- A comparative ACM study of human versus LLM alt text for STEM diagrams (doi 10.1145/3800424.3800457) found that neither of the LLM failure modes it identified is easily detectable by blind users **[S]**.
- No sonification or keyboard-navigation effect sizes were found (not found).

**Library support** (versions are mostly "not found"):

| Library | Version | Built-in text alternative | Keyboard | Sonification | Source |
|---|---|---|---|---|---|
| Highcharts | not found | Yes: module with `accessibility.description`, auto axis/point descriptions | Yes | Yes (audio charts, per feature overview) | Highcharts docs [S]\[20\]\[21\]\[60\] |
| Vega-Lite | not found | Yes: default ARIA descriptions per mark; `description` channel; SVG only | not found | No | Vega-Lite docs [S]\[3\]\[23\] |
| ECharts | 5.x features (exact version not found) | Yes: auto description with `aria.show`; decal patterns | not found | No | ECharts handbook [S]\[44\] |
| Chart.js | 4.5.1 (secondary audit) | No: add role/aria-label or fallback content yourself | No | No | Chart.js docs [S]; apexcharts audit [S, secondary]\[22\]\[61\] |
| Plotly, Observable Plot, D3, matplotlib, Excel | not found | not found | not found | not found | – |

**How to write a useful description.** Highcharts calls a text description "the most important option" to provide **[S]**. Its example sets `accessibility.description` on the chart (https://www.highcharts.com/docs/accessibility/accessibility-module). \[20\] Chart.js's good example is a canvas with `role="img"` and an `aria-label`. Its bad example is fallback text that says only that the browser lacks canvas support (https://www.chartjs.org/docs/latest/general/accessibility.html) **[S]**.\[62\]

From Lundgard & Satyanarayan, structure descriptions across four levels:
1. Construction: chart type, axes, encodings.
2. Statistics: extremes, correlations.
3. Perceptual trends and patterns.
4. Domain context.\[25\]

Blind readers favoured levels 2 and 3, and the authors recommend descriptions that "richly communicate overall trends and statistics" **[O]**.\[25\] Recommended pattern: a short title plus a one-sentence takeaway in the accessible name, a longer description, and a real data table.

### 4.5 Charts and layouts AI makes

| Study | Models, date | Sample | Measured faults | Check that caught them |
|---|---|---|---|---|
| VisEval (Chen et al.) | GPT-4, GPT-3.5, Gemini-Pro, CodeLlama-7B; 2024 | 2,524 queries, 146 databases [O] | Unexecutable code (CodeLlama); wrong y-axis mapping and missing legend (Gemini); unsorted output and legend off-canvas (GPT-3.5); text overflow (GPT-4) [S] | Automated validity, legality and readability checkers, including a GPT-4V readability judge [S]\[26\]\[27\]\[28\]\[63\] |
| Visualization Generation with LLMs: An Evaluation | 2024 | nvBench | 77.69% of incorrect outputs were Vega-Lite format errors; benchmark ground-truth errors too [S] | Schema validation against nvBench\[34\] |
| ChartMimic (image-to-code) | GPT-4o and others; 2024–2026 | 600 images (Direct Mimic test) [S] | GPT-4o: 93.2% execution rate, 79.0 low-level, 83.5 high-level score (aggregator) [S, secondary] | GPT-4o judge and element-level F1\[45\]\[64\] |
| AstroVisBench | 2025 | Astronomy tasks | ~43% of generated code failed to execute [S] | Execution plus expert review\[46\] |

Caveat: several of these benchmarks use LLM judges (GPT-4V, GPT-4o), and Plot2Code's original judge was replaced after deprecation **[S]**.\[63\]\[64\] Scores are not comparable across benchmark versions. No study measuring "one stock look" was found.

### 4.6 PDF from code (Standard, partial)

- Word: covered in C4. A secondary source warns that "Minimize size" may untick the tags option **[S, secondary]**.\[65\]
- LibreOffice: covered in C4. Its PDF/A-1 export has been invalid since version 24, and 26.2.2 fixes that too **[S]**.\[16\]
- Chromium print, WeasyPrint, Typst and LaTeX: not covered. Published veraPDF or PAC results: not found.

### 4.7 and 4.8

Not covered (see section 9).

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| XlsxWriter | Write .xlsx with native charts and themes | 3.3.7 | 19 Dec 2026 (secondary) | `pip install XlsxWriter` | not verified this run | https://xlsxwriter.readthedocs.io/changes.html [S]\[36\] |
| openpyxl | Read/write .xlsx, charts | 3.1.5 | 28 Jun 2024 | `pip install openpyxl` | not verified this run | https://openpyxl.pages.heptapod.net/openpyxl/changes.html [S]\[30\] |
| python-pptx | Write .pptx, native charts | 1.0.2 | 7 Aug 2024 | `pip install python-pptx` | not verified this run | https://libraries.io/pypi/python-pptx [S]\[66\] |
| rust_xlsxwriter | Rust .xlsx writer with custom themes | 0.99.1 | 14 Sep 2026 | `cargo add rust_xlsxwriter` | not verified this run | https://rustxlsxwriter.github.io/changelog.html [S]\[31\]\[67\] |
| LibreOffice | Tagged PDF, PDF/UA export | 26.8.4 | 22 Dec 2026 | `soffice --headless --convert-to pdf file.docx` (command not sourced) | not verified this run | https://blog.documentfoundation.org/blog/2026/12/22/libreoffice-26-8-4/ [S]\[19\] |
| Open XML SDK | Theme and chart parts in C# | not found | not found | `dotnet add package DocumentFormat.OpenXml` (not sourced) | not verified this run | https://learn.microsoft.com/en-us/office/open-xml/general/how-to-replace-the-theme-part-in-a-word-processing-document [S] |
| veraPDF / PAC | PDF/UA validation | not found | not found | not found | not found | – |

## 6. Changing in the next 12 months

- **LibreOffice 26.2** reached end of life on 30 Nov 2026, so 26.8 is the only supported family **[S]**.\[19\] Release notes for **27.2** exist, with PDF/UA-2 improvements and compressed tag streams **[S]**.\[68\] Its release date was not found.
- **XlsxWriter 3.3.0** dropped Python 3.6/3.7 and started adding type annotations **[S, secondary tracker]**.\[36\] 3.3.0 also changed an exception for unsupported theme types from ValueError to TypeError, which can break code that catches the old error **[S]**.\[69\]
- **python-pptx and openpyxl**: no releases in over 12 months; maintenance risk, with no announced deprecations found.
- **Outlook**: the Support page was updated on 14 Dec 2026 and now documents a "Light Reading Pane" option **[O]**.\[11\] Expect more UI churn.
- End-of-support dates for Office 2021/2024, Highcharts, Chart.js, Vega-Lite and ECharts: not found in this run.

## 7. Common mistakes (including AI coding assistants)

1. **Hex colours where theme colours are needed.** The chart then won't follow a theme change. Use XlsxWriter `Color(i, shade)` **[S]**.\[5\]
2. **Setting an explicit font name in Excel output** silently detaches it from the theme font, because the scheme becomes "none" **[S]**.\[37\]
3. **Assuming dark mode changes the file.** It doesn't. Word and Excel print with the light page colour **[O]**.\[1\]\[8\]
4. **Using hard-coded white backgrounds or black text in Word.** Some objects (charts, text boxes, equations) may not map to dark mode **[O]**.\[8\]
5. **Print-to-PDF instead of Save As > PDF** with structure tags, which produces untagged output (University of Bath guidance) **[S]**.
6. **Chart.js canvas with no role or aria-label**, or fallback text such as "browser does not support canvas" **[S]**.\[62\]
7. **ECharts `aria.show: true` without importing AriaComponent** (ECharts 5+), so it silently does nothing **[S]**.\[44\]
8. **Relying on Vega-Lite's auto descriptions in canvas output.** They apply to SVG only **[S]**.\[3\]\[23\]
9. **XlsxWriter pivot tables:** the data isn't stored, and Excel rebuilds it on open **[S]**.\[4\] Viewers that don't recalculate may show nothing (inference).
10. **Trusting LLM chart code without rendering it.** In one evaluation, 77.69% of wrong Vega-Lite outputs were format errors **[S]**.\[34\] Legend and text overflow show up only after rendering **[S]**.\[27\]
11. **Trusting LLM descriptions of charts.** Blind users can't easily detect the errors **[S]**.\[70\]

## 8. Sources and licenses

Most licences were not verified in this run. Where unknown, the safe default for an Apache-2.0 repository is: a short quote with attribution, paraphrase allowed, no code copied.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Support pages | Microsoft Terms of Use (all rights reserved; not verified this run) | Brief, yes (fair use) | Yes | No | "Microsoft Support, <title>, <URL>, read 26 Dec 2026" |
| Microsoft Learn (Open XML SDK docs) | not verified this run | Brief, yes | Yes | Only after confirming the sample's licence | Title + URL |
| XlsxWriter docs | not verified this run | Brief, yes | Yes | Only after confirming the licence | "XlsxWriter docs, John McNamara" + URL |
| Highcharts docs | Proprietary: "Copyright © 2026, Highsoft AS. All rights reserved." [S] | Brief, yes | Yes | No | "Highcharts documentation, Highsoft AS" + URL\[71\] |
| Chart.js docs | not verified this run | Brief, yes | Yes | Not until verified | URL |
| Vega / Vega-Lite docs | not verified this run | Brief, yes | Yes | Not until verified | URL |
| Apache ECharts handbook | not verified this run (Apache project) | Brief, yes | Yes | Not until verified | URL |
| arXiv papers (Lundgard; VisEval; others) | per-paper arXiv licence, not checked | Brief, yes | Yes | No | Authors, title, venue, year, arXiv ID |
| LibreOffice wiki / TDF blog | not verified this run | Brief, yes | Yes | No | URL |
| Secondary blogs (courier.com, packagetrack, vigia, sota2, wps.com) | not verified; secondary | Avoid | Yes, labelled secondary | No | URL + "secondary" |

## 9. Not found, contested, not covered

**Not found:**
- A maintained tokens-to-.thmx tool.
- Theme APIs in openpyxl and python-pptx.
- PowerShell theme recipe.
- Open XML SDK current version.
- What LibreOffice, Excel for the web and Google Sheets change in code-made charts.
- A PowerPoint dark-mode primary source.
- Excel Mac/web dark mode.
- Edge document dark mode.
- An Adobe statement that page content stays unchanged.
- An official Outlook recolouring algorithm.
- Versions for Highcharts, Vega-Lite, ECharts, Plotly, Observable Plot, D3 and matplotlib.
- Excel chart alt-text behaviour.
- Sonification and keyboard-use studies with effect sizes.
- Any "one stock look" measurement of AI charts.
- HTML-to-PDF structure loss.
- veraPDF or PAC published results.

**Contested:**
- **PowerPoint dark mode.** Microsoft names only Word and Outlook as recolouring content **[O]**.\[10\] One third-party site (wisechecker) claims every dark option turns slides black.\[72\] Other third-party sites say slides stay as designed.\[73\]\[74\]\[75\] Microsoft's wording is preferred.
- **Excel cell-colour remapping in dark mode.** Secondary sites say fills are adjusted.\[76\]\[77\] The Microsoft page doesn't say.

**Not covered** (depth over breadth):
- Q6 beyond Word and LibreOffice: Chromium, WeasyPrint, Typst and LaTeX.
- Q7: controlled tests of finding-style titles versus topic titles, and of dual y axes.
- Q8: printed shop documents (type size, contrast, revision marks, barcodes).
- Q2 Word libraries.

## Sources

1. [Dark Mode in Excel | Microsoft Support](https://support.microsoft.com/en-us/excel/dark-mode-in-excel)
2. [Echarts native support for accessibility · Issue #28173 · apache/superset · GitHub](https://github.com/apache/superset/issues/28173)
3. [Encoding](https://vega.github.io/vega-lite/docs/encoding.html)
4. [Changes in XlsxWriter — XlsxWriter](https://xlsxwriter.readthedocs.io/changes.html)
5. [Working with Colors — XlsxWriter](https://xlsxwriter.readthedocs.io/working_with_colors.html)
6. [Free AI Theme Builder for Microsoft Office & Power BI](https://officetheme.online/)
7. [decks: theme tokens, Office .thmx/.potx export and persisted render · Issue #2742 · nonagenticai/conveyor · GitHub](https://github.com/nonagenticai/conveyor/issues/2742)
8. [Dark Mode in Word | Microsoft Support](https://support.microsoft.com/en-us/word/dark-mode-in-word)
9. [Reduce eye strain with Dark Mode in Excel for Windows](https://techcommunity.microsoft.com/blog/microsoft365insiderblog/reduce-eye-strain-with-dark-mode-in-excel-for-windows/4268752)
10. [Change the look and feel of Microsoft 365 | Microsoft Support](https://support.microsoft.com/en-us/office/foundations-experiences/change-the-look-and-feel-of-microsoft-365)
11. [Dark Mode in Outlook | Microsoft Support](https://support.microsoft.com/en-us/outlook/mail/dark-mode-in-outlook)
12. [Dark mode email design: what Apple Mail, Gmail, and Outlook do to your CSS](https://www.courier.com/blog/dark-mode-email-design)
13. [Dark Mode Email Design: Make Emails Look Great in Dark Mode](https://digisaaspro.com/dark-mode-email-design-guide/)
14. [Viewing PDFs and viewing preferences, Adobe Acrobat](https://helpx.adobe.com/acrobat/using/viewing-pdfs-viewing-preferences.html)
15. [change display](https://helpx.adobe.com/id_en/acrobat/desktop/get-set-up/preferences-and-settings/change-display.html)
16. [LibreOffice - Whats new](https://whatsnew.libreoffice.org/26.2.2/)
17. [LibreOffice 7.0 ReleaseNotes für die deutschsprachige Webseite - The Document Foundation Wiki](https://wiki.documentfoundation.org/ReleaseNotes/7.0/de)
18. [LibreOffice 7.6 Community: Release Notes - The Document Foundation Wiki](https://wiki.documentfoundation.org/ReleaseNotes/7.6)
19. [The Document Foundation releases LibreOffice 26.8.4 - TDF Community Blog](https://blog.documentfoundation.org/blog/2026/12/22/libreoffice-26-8-4/)
20. [Accessibility module](https://www.highcharts.com/docs/accessibility/accessibility-module)
21. [Accessibility module feature overview](https://www.highcharts.com/docs/accessibility/accessibility-module-feature-overview)
22. [Accessibility](https://www.chartjs.org/docs/latest/general/accessibility.html)
23. [Mark](https://vega.github.io/vega-lite/docs/mark.html)
24. [Handbook - Apache ECharts](https://plainheart.github.io/echarts-website/handbook/en/best-practices/aria/)
25. [Accessible Visualization via Natural Language Descriptions: A Four-Level Model of Semantic Content](https://arxiv.org/abs/2110.04406)
26. [VisEval: A Benchmark for Data Visualization in the Era of Large Language Models](https://arxiv.org/abs/2407.00981)
27. [Virtual IEEE VIS 2024 - Paper: VisEval: A Benchmark for Data Visualization in the Era of Large Language Models](https://ieeevis.org/year/2024/program/paper_v-full-1332.html)
28. [State of AI on X: "https://t.co/imJvi2tsGs" / X](https://x.com/stateof_ai/status/1821507065669370026)
29. [python-pptx (PyPI) — latest version 1.0.2](https://vigia.coredls.cloud/pypi/python-pptx)
30. [FreshPorts -- textproc/py-openpyxl: Python library to read/write Excel 2010 xlsx/xlsm/xltx/xltm files](https://www.freshports.org/textproc/py-openpyxl/)
31. [rust\_xlsxwriter::cookbook - Rust](https://docs.rs/rust_xlsxwriter/latest/rust_xlsxwriter/cookbook/index.html)
32. [feat(charts): excel's chart text, fonts, border and theme colors by chh-ay · Pull Request #1741 · chh-ay/sheetwrite · GitHub](https://github.com/chh-ay/sheetwrite/pull/1741)
33. [Dark Mode](https://techcommunity.microsoft.com/blog/microsoft365insiderblog/try-dark-mode-in-word/4211941)
34. [Visualization Generation with Large Language Models: An Evaluation](https://arxiv.org/html/2401.11255v2)
35. [From Charts to Code: A Hierarchical Benchmark for Multimodal Models](https://arxiv.org/html/2510.17932v4)
36. [xlsxwriter changelog and release notes](https://packagetrack.dev/pypi/xlsxwriter)
37. [The Format Class — XlsxWriter](https://xlsxwriter.readthedocs.io/format.html)
38. [The Workbook Class — XlsxWriter](https://xlsxwriter.readthedocs.io/workbook.html)
39. [deps: update xlsxwriter requirement from \>=3.0.0 to \>=3.3.4 by dependabot\[bot\] · Pull Request #20 · SuperGremlin25/kml2-report · GitHub](https://github.com/SuperGremlin25/kml2-report/pull/20)
40. [Structure of a PresentationML document](https://learn.microsoft.com/en-us/office/open-xml/presentation/structure-of-a-presentationml-document)
41. [FontScheme Class (DocumentFormat.OpenXml.Drawing)](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.fontscheme?view=openxml-3.0.1)
42. [ColorSchemeMapping Class (DocumentFormat.OpenXml.Wordprocessing)](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.colorschememapping?view=openxml-3.0.1)
43. [Save or convert to PDF or XPS in Office Desktop apps](https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps)
44. [Aria - Best Practices - Handbook - Apache ECharts](https://echarts.apache.org/handbook/en/best-practices/aria/)
45. [Chart-to-Code on ChartMimic Direct benchmark leaderboard · SOTA2 Research](https://www.sota2.com/research/sota/chart-to-code-on-chartmimic-direct)
46. [AstroVisBench: A Code Benchmark for Scientific Computing and Visualization in Astronomy](https://arxiv.org/pdf/2505.20538)
47. [Office Generate Auto File XML and THMX \[Automation Guide\] - TechAxiom.blog](https://www.techaxiom.blog/automate-office-xml-thmx-generation)
48. [ThemeElements Class (DocumentFormat.OpenXml.Drawing)](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.themeelements?view=openxml-3.0.1)
49. [How to: Create a presentation document by providing a file name](https://learn.microsoft.com/en-us/office/open-xml/presentation/how-to-create-a-presentation-document-by-providing-a-file-name)
50. [How to: Replace the theme part in a word processing document](https://learn.microsoft.com/en-us/office/open-xml/general/how-to-replace-the-theme-part-in-a-word-processing-document)
51. [Workbook in rust\_xlsxwriter::workbook - Rust](https://docs.rs/rust_xlsxwriter/latest/rust_xlsxwriter/workbook/struct.Workbook.html)
52. [3.1.4 (unreleased) — openpyxl 3.1.4 documentation](https://openpyxl.readthedocs.io/en/3.1/changes.html)
53. [3.1.0 (2023-01-31) — openpyxl 3.1.0 documentation](https://openpyxl.readthedocs.io/en/3.1.0/changes.html)
54. [ANN: Openpyxl 3.1.4 released](https://groups.google.com/g/openpyxl-users/c/e3bhT_-wAcQ)
55. [Dark Mode in Outlook - Microsoft Support](https://internal.support.services.microsoft.com/en-us/office/dark-mode-in-outlook-3e2446e0-9a7b-4189-9af9-57fb94d02ae3)
56. [How to view in Dark Mode without impacting printing.](https://community.adobe.com/t5/acrobat-reader-discussions/how-to-view-in-dark-mode-without-impacting-printing/td-p/14574580)
57. [community.adobe.com](https://community.adobe.com/t5/acrobat-discussions/dark-page-reading-theme-not-available-in-adobe-acrobat-reader/m-p/14817835)
58. [How can I stop Outlook from inverting colors in dark mode for HTML emails? - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2287935/how-can-i-stop-outlook-from-inverting-colors-in-da)
59. [Email dark mode colors inverted in Gmail and Outlook: fixes](https://www.mailneo.co/blog/email-dark-mode-colors-inverted-gmail-outlook-fix)
60. [Advanced accessibility configuration](https://www.highcharts.com/docs/accessibility/configure-the-accessibility-module)
61. [Accessibility Audit: 10 JavaScript Chart Libraries (2026)](https://apexcharts.com/blog/charting-library-accessibility-audit/)
62. [Chart.js/docs/general/accessibility.md at master · chartjs/Chart.js · GitHub](https://github.com/chartjs/Chart.js/blob/master/docs/general/accessibility.md)
63. [VisEval: A Benchmark for Data Visualization in the Era of Large Language Models](https://arxiv.org/html/2407.00981v1)
64. [CharTide: Data-Centric Chart-to-Code Generation via Tri-Perspective Tuning and Inquiry-Driven Evolution](https://arxiv.org/pdf/2604.22192)
65. [Accessible PDF's](https://my.uiw.edu/accessibility/accessible-docs/accessible-pdfs.html)
66. [python-pptx 1.0.2 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/python-pptx)
67. [Release Notes - Working with the rust\_xlsxwriter library](https://rustxlsxwriter.github.io/changelog.html)
68. [ReleaseNotes/27.2 - The Document Foundation Wiki](https://wiki.documentfoundation.org/ReleaseNotes/27.2)
69. [Update dependency XlsxWriter to \~=3.3.6 by elastic-renovate-prod\[bot\] · Pull Request #7217 · elastic/detection-rules · GitHub](https://github.com/elastic/detection-rules/pull/7217)
70. [Human vs LLM-Generated Alt Text for STEM Image Accessibility: A Comparative Study](https://dl.acm.org/doi/10.1145/3800424.3800457)
71. [accessibility](https://api.highcharts.com/highcharts/accessibility)
72. [PowerPoint Dark Mode: How to Switch the Editor Without Affecting Slides](https://wisechecker.com/powerpoint-dark-mode-editor-slides/)
73. [Office Dark Mode: Word, Excel, PowerPoint & Outlook](https://rottenwifi.com/how-to-enable-office-dark-mode-in-word-powerpoint-excel-and-outlook/)
74. [How To Change Dark Mode In Microsoft Office - TechBloat](https://www.techbloat.com/how-to-change-dark-mode-in-microsoft-office.html)
75. [How to Turn On Dark Mode in Word, Excel, PowerPoint & Outlook](https://www.cloudspress.com/how-to-enable-office-dark-mode-in-word-powerpoint-excel-and-outlook/)
76. [How to Enable Dark Mode in Microsoft Excel (Easy Steps)](https://trumpexcel.com/dark-mode-excel/)
77. [New on Yahoo](https://tech.yahoo.com/apps/articles/switch-dark-mode-microsoft-excel-173015104.html)
