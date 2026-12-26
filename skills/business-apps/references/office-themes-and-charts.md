# Office themes and charts from code

Read this for code that gives Word, Excel or PowerPoint files a theme's colors and fonts, or that
makes charts in them: replacing the theme, writing theme colors rather than hex, charts from
openpyxl, XlsxWriter and python-pptx that follow the theme, their alt text, and what Office's
dark mode does to them.

Choosing the colors and checking their contrast is `visual-design`'s `visual-theme`; which chart to
draw is its `choosing-charts`, and what a chart's text alternative says its `accessible-charts`.
Formulas and tables are `excel-master`'s, Word templates `word-documents`', PDFs `pdf-from-code`'s.

Everything here was tested by reading the files' XML and drawing them in LibreOffice. None of it
was opened in Microsoft Office, so look at one file there before shipping a generator.

## Rules

1. **Put the palette in the file's theme once, and refer to it by slot everywhere else.** A theme
   holds twelve colors and two fonts, a heading and a body (fact `ot-slots`). A cell, run or
   series that names a slot follows the theme when it changes. One holding a hex code never does.
2. **Start from a theme Office saved,** and change its colors and fonts. A theme written by
   hand also needs the whole format scheme. Keep the file beside the
   generator, built from the same tokens as the CSS.
3. **Choose the accents for charts first.** An uncolored first series takes `accent1`, the second
   `accent2`, and so on. Six are all there are, so check neighbors for contrast and color blindness.
4. **Leave a series uncolored, or name an accent.** Hex is for a color that must survive a theme
   change, such as a status.
5. **Set the default font along with the theme.** The theme part alone leaves the default cell
   format naming the old font. XlsxWriter says to set both (fact `ot-xlsxwriter-default`).
6. **In Word, write both the theme color and its hex.** python-docx says the theme color wins (fact
   `ot-docx-precedence`), but LibreOffice drew the hex. Set `rgb` first, then `theme_color`.
7. **Give every chart alt text,** and check it's in the file after every step that saves it.
8. **Swap the theme before anything opens the file to edit it,** and never pass a finished
   workbook through LibreOffice: in our test it wrote scheme colors away and dropped alt text.
9. **Design on white and check in black.** Office prints light whatever the screen shows (facts
   `ot-word-dark`, `ot-excel-dark`), and Word may leave charts and text boxes as they are.
10. **Pin the libraries.** Theme support is new in one and undocumented in another.

### Build the theme

```python
from lxml import etree

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
SLOTS = ("dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3", "accent4",
         "accent5", "accent6", "hlink", "folHlink")


def build_theme(base: bytes, name: str, colors: dict[str, str], heading: str, body: str) -> bytes:
    """Return base, a theme1.xml Office saved, with its twelve colors and two fonts replaced."""
    if set(colors) != set(SLOTS):
        raise ValueError(f"need exactly these colors: {', '.join(SLOTS)}")
    root = etree.fromstring(base)
    root.set("name", name)
    scheme = root.find(f".//{A}clrScheme")
    scheme.set("name", name)
    for slot in SLOTS:
        holder = scheme.find(A + slot)
        for old in list(holder):
            holder.remove(old)
        etree.SubElement(holder, A + "srgbClr", val=colors[slot].lstrip("#").upper())
    fonts = root.find(f".//{A}fontScheme")
    fonts.set("name", name)
    for part, font in (("majorFont", heading), ("minorFont", body)):
        latin = fonts.find(f"{A}{part}/{A}latin")
        latin.attrib.clear()  # the old font's panose code goes too
        latin.set("typeface", font)
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
```

`base` is `xl/theme/theme1.xml`, `word/theme/theme1.xml` or `ppt/theme/theme1.xml` from a file
Office saved, read with `zipfile`.

### Put it in a file

```python
import re
import zipfile

THEME_PART = re.compile(r"(xl|ppt|word)/theme/theme1\.xml")


def replace_theme(source: str, target: str, theme: bytes) -> None:
    """Copy an .xlsx, .pptx or .docx with its first theme part swapped for theme."""
    with zipfile.ZipFile(source) as old:
        found = sum(bool(THEME_PART.fullmatch(name)) for name in old.namelist())
        if found != 1:
            raise ValueError(f"{source}: {found} theme parts, expected 1")
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as new:
            for item in old.infolist():
                part = THEME_PART.fullmatch(item.filename)
                new.writestr(item, theme if part else old.read(item.filename))
```

A deck has a theme per master, notes included, so one with several masters needs each replaced.
From C#, the Open XML SDK deletes the theme part and adds another (fact `ot-sdk`). From VBA or COM,
`ApplyTheme` in Excel and PowerPoint, and `ApplyDocumentTheme` in Word, take a theme file's path
(fact `ot-apply`). We ran neither.

### Charts that follow it

| Library | The theme | A series on the theme | Alt text |
|---|---|---|---|
| XlsxWriter 3.3.7 | `book.use_custom_theme(path)`, from 3.3.0 (fact `ot-xlsxwriter-theme`) | Leave out `fill`, or `Color.theme(4, 0)` for `accent1` | `insert_chart(..., {"description": text})` |
| openpyxl 3.1.5 | `book.loaded_theme = theme`, which its docs don't mention | `ColorChoice(schemeClr=SchemeColor(val="accent1"))` as `solidFill` | None; a saved file loses what it had |
| python-pptx 1.0.2 | `replace_theme()` | `fore_color.theme_color = MSO_THEME_COLOR.ACCENT_1` | `descr` on the frame's `cNvPr` |
| python-docx 1.2.0 | `replace_theme()` | No charts: place a picture | `descr` on the picture's `docPr` |

```python
import xlsxwriter
from xlsxwriter.color import Color


def scrap_report(path: str, theme_path: str, rows: list[tuple[str, int, int]], title: str,
                 finding: str) -> None:
    """rows: (month, made, scrapped). title: a few words. finding: the text alternative, one or two
    sentences with the numbers."""
    book = xlsxwriter.Workbook(path, {"default_format_properties": {
        "font_name": "Verdana", "font_size": 11, "font_scheme": "minor"}})
    book.use_custom_theme(theme_path)
    book.set_properties({"title": "Scrap by month"})
    sheet = book.add_worksheet("Scrap")
    sheet.write_row("A1", ["Month", "Made", "Scrapped"], book.add_format({"bold": True}))
    for number, row in enumerate(rows, start=1):
        sheet.write_row(number, 0, row)
    last = len(rows)
    chart = book.add_chart({"type": "column"})
    for column, accent in ((1, 4), (2, 5)):  # 4 is accent1, 5 is accent2
        chart.add_series({
            "name": ["Scrap", 0, column],
            "categories": ["Scrap", 1, 0, last, 0],
            "values": ["Scrap", 1, column, last, column],
            "fill": {"color": Color.theme(accent, 0)},
        })
    chart.set_title({"name": title})
    sheet.insert_chart("E2", chart, {"description": finding})
    book.close()
```

```python
from pptx.enum.dml import MSO_THEME_COLOR


def follow_theme(graphic_frame, finding: str) -> None:
    """Color a python-pptx chart's series from the theme's accents, and give it alt text."""
    accents = [MSO_THEME_COLOR.ACCENT_1, MSO_THEME_COLOR.ACCENT_2, MSO_THEME_COLOR.ACCENT_3,
               MSO_THEME_COLOR.ACCENT_4, MSO_THEME_COLOR.ACCENT_5, MSO_THEME_COLOR.ACCENT_6]
    for series, accent in zip(graphic_frame.chart.plots[0].series, accents):
        series.format.fill.solid()
        series.format.fill.fore_color.theme_color = accent
    graphic_frame._element.nvGraphicFramePr.cNvPr.set("descr", finding)
```

### Dark mode

- **Word** darkens the page with its Black theme and shifts text colors to suit. Charts, text boxes
  and equations may not follow, and printing is light (fact `ot-word-dark`).
- **Excel for Windows** darkens the cells too, and prints light (fact `ot-excel-dark`).
- **Outlook** darkens the message, with a button to show the original (fact `ot-outlook-dark`).
- **PowerPoint:** we found no Microsoft statement that slides change on 2026-12-26.

So give a chart its own background, or text and lines that show on both white and near-black, and
prefer automatic text color to `dk1`'s hex.

## Mistakes

- **Copying `Color(9, 4)` from XlsxWriter's documentation.** It raises `TypeError` in 3.3.7. Use
  `Color.theme(9, 4)` or `Color((9, 4))`.
- **Handing XlsxWriter an Excel 2007 theme with picture fills.** It isn't supported (fact
  `ot-xlsxwriter-images`).
- **Setting `font_name` on a cell format and expecting the theme's font.** The format leaves the
  theme's font scheme. Set `font_scheme` with it, or inherit the default.
- **Editing an XlsxWriter workbook with openpyxl.** The charts and scheme colors survived in our
  test, and every chart's alt text went.
- **`theme_color` alone in python-docx.** It wrote `w:val="000000"`, so LibreOffice drew black.
- **Judging a Word theme by a LibreOffice render.** Versions 24.2 and 26.8 used the new fonts and
  the old colors. In workbooks and decks both versions followed the new colors.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Hard-coded color | `srgbClr` in a chart, or `rgb=` in styles, where a theme color was meant | `DRIFT` | The slot's name |
| Theme | Office's default colors in a file meant to carry its own | `GAP` | `build_theme()` and `replace_theme()` |
| Default font | `styles.xml` naming a font the theme doesn't | `DRIFT` | Default format and theme together |
| Alt text | A chart's `cNvPr` with no `descr` in the final file | `GAP` | Set it last, and test for it |
| Copies | Hex kept in the generator and in the theme file | `MIRROR` | Build both from the tokens |
| Dark mode | Dark text on a transparent chart | `GAP` | A background, or colors for both |
| Opened in Office | No one has looked at the file there | `UNVERIFIABLE-HERE` | Open one of each kind |

## Why

### The theme, not hex in every object

- **The advice:** one theme part, and slot names in cells, runs and series.
- **The reason:** a color change is then one part swapped, and people who add a chart by hand get
  the right colors, because Office's palette shows the theme's.
- **What others do, and why:** many generators write hex per series, because it's what each
  library's first example shows and it looks the same everywhere. python-docx's own styles carry
  both.
- **What it costs:** a theme file to keep, twelve slots for a larger palette to fit, and renderers
  that ignore theme colors in Word files.
- **When to choose differently:** a one-off file, or a color with a fixed meaning.

### Swapping the part rather than using a template

- **The advice:** generate with the library, and set the theme through it or in the package.
- **The reason:** one function covers three formats, needs no Office, and the theme lives in
  version control as text.
- **What others do, and why:** opening a template is simpler where it carries layouts, headers and
  styles as well. python-pptx and python-docx both start from one.
- **What it costs:** an undocumented attribute in openpyxl, which has had no release since 2024.
- **When to choose differently:** a deck or document with designed layouts. Fix the theme in its
  template and leave the code alone.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ot-slots` | A theme joins color, font and format schemes | [Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/general/how-to-copy-the-contents-of-an-open-xml-package-part-to-a-document-part-in-a-dif) | "a combination of color scheme, font scheme, and format scheme" | 2026-12-26 | 2027-12-26 |
| `ot-sdk` | A `.thmx` is a package holding the theme part | [Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/general/how-to-replace-the-theme-part-in-a-word-processing-document) | "theme file (.THMX) that has been renamed to be a" | 2026-12-26 | 2027-12-26 |
| `ot-apply` | Each program's method takes a theme file's path | [Excel](https://learn.microsoft.com/en-us/office/vba/api/excel.workbook.applytheme), [PowerPoint](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.presentation.applytheme), [Word](https://learn.microsoft.com/en-us/office/vba/api/word.applydocumenttheme) | "Full path and file name of a stored theme", "The path and name of the theme file (.thmx)" and "The path and file name of the theme to apply." | 2026-12-26 | 2027-12-26 |
| `ot-xlsxwriter-theme` | XlsxWriter 3.3.0 (2026-10-22) added custom themes | [Changes](https://xlsxwriter.readthedocs.io/changes.html) | "Release 3.3.0 - October 22 2026" and "use_custom_theme()" | 2026-12-26 | 2027-06-26 |
| `ot-xlsxwriter-default` | XlsxWriter needs the default format set to match | [Workbook](https://xlsxwriter.readthedocs.io/workbook.html) | "it is also necessary to set the default format to match the theme" | 2026-12-26 | 2027-06-26 |
| `ot-xlsxwriter-images` | Excel 2007 themes with picture fills aren't supported | [Workbook](https://xlsxwriter.readthedocs.io/workbook.html) | "older Excel 2007 style theme files that contain image fills" | 2026-12-26 | 2027-06-26 |
| `ot-docx-precedence` | python-docx: the theme color wins over the hex | [python-docx](https://python-docx.readthedocs.io/en/latest/api/dml.html) | "the theme color takes precedence at rendering time" | 2026-12-26 | 2027-12-26 |
| `ot-word-dark` | Word prints light, and charts may not follow dark mode | [Word](https://support.microsoft.com/en-us/word/dark-mode-in-word) | "your document will print with the light mode page color" and "may not map to Dark Mode" | 2026-12-26 | 2027-06-26 |
| `ot-excel-dark` | Excel for Windows darkens cells and prints light | [Excel](https://support.microsoft.com/en-us/excel/dark-mode-in-excel) | "for both the menu controls and the sheet background" and "will print with the light mode page color" | 2026-12-26 | 2027-06-26 |
| `ot-outlook-dark` | Outlook darkens the reading pane | [Outlook](https://support.microsoft.com/en-us/outlook/mail/dark-mode-in-outlook) | "the reading pane has a dark background to reduce eye strain" and "To see the original message formatting" | 2026-12-26 | 2027-06-26 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/) | The theme part, `ApplyTheme` | CC BY 4.0 text: short quotes, code our own |
| [Microsoft Support](https://support.microsoft.com/) | Dark mode | Microsoft terms: own words, short quotes |
| [XlsxWriter docs](https://xlsxwriter.readthedocs.io/) | Themes and colors | BSD-2-Clause: short quotes |
| [python-docx docs](https://python-docx.readthedocs.io/), [python-pptx docs](https://python-pptx.readthedocs.io/) | Theme colors | MIT: short quote |
| Our own test, 2026-12-26 | What each library writes, and what LibreOffice draws | Ours |
