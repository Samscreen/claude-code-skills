# Accessible PDFs from code

Read this for code that makes a PDF people will read: printing HTML from a browser, exporting Word,
Excel or PowerPoint files through LibreOffice or Office, or writing one with WeasyPrint, Typst or a
drawing library, so that it carries tags, a title and alt text, meets PDF/UA, and has been checked
with veraPDF.

The Word file itself is `word-documents`', and workbooks and their charts are `excel-master`'s and
`office-themes-and-charts`'. Which law or standard applies, and testing with a screen reader, are
`visual-design`'s `accessibility`; what a chart's alternative says is its `accessible-charts`'.

Nothing here was opened in Word or Acrobat. The results are our own runs on 2026-12-26.

## Rules

1. **Decide first whether it should be a PDF.** An accessible web page reflows, and needs no
   second set of tags to check. Make a PDF for printing, signing, filing or sending.
2. **Turn tags on yourself, by name, and check that they're there.** Defaults differ between
   programs that share an engine: Chrome's command line tags, and Playwright doesn't (fact
   `pdf-playwright`).
3. **Fix the source, not the PDF.** Headings, lists, header rows, alt text, language and a title
   belong in the HTML, Word or Typst file. Repairs made to a PDF are lost at the next export.
4. **Ask for PDF/UA-1 when the tool offers it,** as WeasyPrint, Typst and LibreOffice do (facts
   `pdf-weasyprint`, `pdf-typst`, `pdf-lo-ua`). PDF/UA-2 output wasn't ready in what we tried.
5. **Never believe the file's own claim.** LibreOffice and WeasyPrint both wrote a file marked
   PDF/UA that fails it. Run veraPDF on the finished file, and fail the build on its exit code
   (fact `pdf-vera-exit`).
6. **Fail the build on missing alt text before the export too.** Only Typst stopped by itself.
7. **Then read it.** A checker finds a figure with no alternative. It can't tell that the
   alternative is wrong, or that the order makes no sense. Listen to one of each kind of document.
8. **Don't draw a document people must read with a plotting or canvas library.** matplotlib,
   ReportLab and fpdf2 gave untagged files by default. Put their picture in a tagged page, with alt
   text.
9. **Don't merge tagged files afterward.** `pypdf`, `pikepdf` and `pdfunite` each joined two that
   pass PDF/UA into one with no tags at all. Build one source, or send separate files, and check
   again after anything that rewrites the PDF.
10. **Pin the browser, LibreOffice and libraries that make the file,** and rerun the check when one
    moves.

### Which route

One small document (a title, headings, a list, a table and a picture with alt text), checked against
PDF/UA-1 with veraPDF 1.30.4:

| Route | Tagged | PDF/UA-1 |
|---|---|---|
| Typst 0.15.2, `ua-1` | Yes | Passes |
| WeasyPrint 70.0, `pdf/ua-1` | Yes | Passes |
| LibreOffice 26.8.4 from Word, PDF/UA on | Yes | Passes |
| LibreOffice 26.8.4 from Word, default | Yes | One rule: it doesn't declare PDF/UA |
| LibreOffice 26.8.4 from Excel, PDF/UA on | Yes | Passes with a title, chart alt text and a plain table |
| LibreOffice 26.8.4 from PowerPoint, PDF/UA on | Yes | Fails: some content isn't tagged |
| Chromium 158, tagged | Yes | Fails four: no metadata, links and `<figure>` with no text |
| WeasyPrint 70.0, `--pdf-tags` alone | Yes | Fails two |
| Chromium by Playwright, WeasyPrint, by default | No | Fails eight or nine |
| matplotlib, ReportLab, fpdf2, by default | No | Fails six or seven |

- **From HTML,** use WeasyPrint when the page needs no script, and a browser when it does. Its
  tags carried our headings, lists, header cells and alt text, but no change to the page makes the
  file pass.
- **From Word,** use LibreOffice unattended, or Word where someone exports by hand.
- **From data,** Typst is the strictest: a missing alternative stops the compile.

### From a browser

```python
from pathlib import Path

from playwright.sync_api import sync_playwright


def print_page(source: Path, target: Path) -> None:
    """Print an HTML file to a tagged PDF with an outline built from its headings."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(source.resolve().as_uri(), wait_until="networkidle")
        page.pdf(path=target, tagged=True, outline=True, prefer_css_page_size=True)
        browser.close()
```

The DevTools protocol leaves the default to whatever embeds the browser (fact `pdf-cdp`), so pass it
every time. `<figure>` becomes a figure tag of its own with no text: for print, use a `<div>` around
the picture and its caption. A canvas or `<div>` chart with `role="img"` and a label kept the label.

### From HTML or Typst source

```bash
weasyprint --pdf-variant pdf/ua-1 report.html report.pdf
typst compile --pdf-standard ua-1 report.typ report.pdf
```

WeasyPrint needs `<title>` and `lang` in the page (fact `pdf-weasyprint-title`). It ignored
`aria-label` on an inline SVG, so put a `<title>` inside the SVG, or use `<img alt>`.
We ran Typst through its Python package, not this command.

### With LibreOffice, from a script

```bash
soffice "-env:UserInstallation=file://$HOME/.cache/pdf-profile" --headless --convert-to \
  'pdf:writer_pdf_Export:{"PDFUACompliance":{"type":"boolean","value":"true"}}' \
  --outdir out report.docx
```

On Windows, give the profile as `file:///C:/Users/<you>/AppData/Local/pdf-profile`. Use
`calc_pdf_Export` for workbooks and `impress_pdf_Export` for decks. PDF/UA turns tagging on
(fact `pdf-lo-tags`). Set the document's title in its properties. Use 26.8.4 or later: 26.2 is out
of support (fact `pdf-lo-support`), and 24.2, still in some Linux releases, lost every chart's alt
text from workbooks and decks.

### By hand

Save as PDF with "Document structure tags for accessibility" selected (fact `pdf-word-tags`), after
the Accessibility Checker (fact `a11y-word-pdf`). On a Mac the accessible choice sends the file to a
Microsoft service (fact `pdf-word-mac`), so ask before using it for anything confidential.

### The check

```python
import subprocess
import sys
import xml.etree.ElementTree as ET


def failed_rules(path: str, flavour: str = "ua1") -> list[str]:
    """Return the PDF/UA rules a file fails, by veraPDF. An empty list is a pass."""
    run = subprocess.run(
        ["verapdf", "--flavour", flavour, "--format", "xml", path],
        capture_output=True, text=True, timeout=300,
    )
    result = ET.fromstring(run.stdout or "<none/>").find(".//validationReport")
    if result is None:
        raise RuntimeError(f"{path}: not checked: {run.stderr[-300:]}")
    return [
        f"{rule.get('clause')}-{rule.get('testNumber')}: {rule.findtext('description')}"
        for rule in result.iter("rule") if rule.get("status") == "failed"
    ]


if __name__ == "__main__":
    problems = [f"{path}: {rule}" for path in sys.argv[1:] for rule in failed_rules(path)]
    print("\n".join(problems))
    sys.exit(bool(problems))
```

Name the profile. With none, veraPDF goes by what the file declares, or PDF/A-1b (fact
`pdf-vera-default`), so an ordinary tagged PDF is checked against the wrong standard. For a quick
look, `pdfinfo report.pdf` says "Tagged: yes", and `pdfinfo -struct-text report.pdf` prints the
tags with their text, in order.

## Mistakes

- **"Tagged: yes" read as accessible.** A file with one paragraph tag says it too.
- **Trusting the PDF/UA mark in the file's properties.** It's written by the exporter, not earned.
- **A table with blank cells as spacing.** A workbook whose used area had uneven rows failed the
  rule that rows have the same number of columns.
- **A title on the page and none in the properties.** The checker wants the property.
- **Alt text put in an Excel or PowerPoint chart, then lost** by a library or converter on the way.
  Test the PDF, not the source.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Tags | `pdfinfo` says "Tagged: no" for a document people read | `BLOCKER` | The option, passed by name |
| False claim | Marked PDF/UA, and veraPDF fails it | `BLOCKER` | Fix the source, or drop the claim |
| Gate | PDFs built in CI and never checked | `GAP` | `failed_rules()` on each |
| Alt text | A figure tag with no text | `BLOCKER` | Alt text in the source |
| Title and language | Missing from the properties | `GAP` | Set both in the source |
| Repair by hand | Tags edited in the PDF after each export | `DRIFT` | Move the fix into the source |
| Merged files | Tags gone after a merge or a stamp | `BLOCKER` | One source, checked last |
| Versions | The browser or LibreOffice floats in CI | `GAP` | Pin it |
| Real use | No one has listened to it | `UNVERIFIABLE-HERE` | One pass with a screen reader |

## Why

### Fix the source and check the output

- **The advice:** structure in the source, PDF/UA by option, veraPDF on what comes out.
- **The reason:** exporters copy the structure they're given and don't judge it. LibreOffice
  exported a picture with no alternative, marked the file PDF/UA, and printed no warning.
- **What others do, and why:** repairing tags in Acrobat suits a file whose source is gone. For a
  document generated weekly it's the same work every week.
- **What it costs:** Java for veraPDF, a few seconds a file, and a build that fails over a picture.
- **When to choose differently:** a print-only file, such as a label or a ticket, needs none of it.

### Choosing by the source, not by the pass

- **The advice:** keep the format the document already has, unless it can't be made accessible.
- **The reason:** three routes pass, so rewriting a working Word template in Typst buys little.
- **What others do, and why:** printing HTML from a browser is the most common, because the page
  exists already and looks the same.
- **What it costs:** with a browser, a file that's tagged and still not PDF/UA. Say so if a contract
  asks for the standard.
- **When to choose differently:** a contract that names PDF/UA. Then only a route that passes will
  do. LaTeX's tagging project is another we haven't tried.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pdf-playwright` | Playwright doesn't tag unless told | [Playwright](https://playwright.dev/docs/api/class-page) | "Whether or not to generate tagged (accessible) PDF. Defaults to false." | 2026-12-26 | 2027-06-26 |
| `pdf-cdp` | The protocol leaves tagging to the embedder | [DevTools protocol](https://raw.githubusercontent.com/ChromeDevTools/devtools-protocol/master/json/browser_protocol.json) | "Whether or not to generate tagged (accessible) PDF. Defaults to embedder choice." | 2026-12-26 | 2027-06-26 |
| `pdf-weasyprint` | WeasyPrint makes PDF/UA variants, without a guarantee | [WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/common_use_cases.html) | "Even if WeasyPrint tries to generate valid documents, the result is not guaranteed" | 2026-12-26 | 2027-06-26 |
| `pdf-weasyprint-title` | PDF/UA needs a title and a language in the HTML | [WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/common_use_cases.html) | "and a lang attribute set on the" | 2026-12-26 | 2027-06-26 |
| `pdf-typst` | Typst supports PDF/UA-1, with UA-2 planned | [Typst](https://typst.app/docs/guides/accessibility/) | "is already supported by Typst while support for the second part (PDF/UA-2) is planned for the future" | 2026-12-26 | 2027-06-26 |
| `pdf-lo-ua` | LibreOffice's `PDFUACompliance` option | [PDF parameters](https://help.libreoffice.org/latest/en-US/text/shared/guide/pdf_params.html) | "Creates an accessible PDF file that follows the requirements of the PDF/UA (ISO 14289) specification." | 2026-12-26 | 2027-06-26 |
| `pdf-lo-tags` | PDF/UA turns tagging on | [LibreOffice Help](https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_universal_accessibility.html) | "Tagged PDF is automatically enabled and cannot be disabled when PDF/UA is selected." | 2026-12-26 | 2027-06-26 |
| `pdf-lo-support` | LibreOffice 26.2 ended 2026-11-30; 26.8 is supported | [LibreOffice blog](https://blog.documentfoundation.org/blog/2026/12/22/libreoffice-26-8-4/) | "It is the only supported family since LibreOffice 26.2 reached end of life on 30 November" | 2026-12-26 | 2027-03-26 |
| `pdf-word-tags` | Word's option for tags | [Microsoft Support](https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps) | "select Document structure tags for accessibility" | 2026-12-26 | 2027-06-26 |
| `pdf-word-mac` | On a Mac the tagged choice uses an online service | [Microsoft Support](https://support.microsoft.com/en-us/office/create-accessible-pdfs-064625e0-56ea-4e16-ad71-3aa33bb4b7ed) | "Best for electronic distribution and accessibility (uses Microsoft online service)" | 2026-12-26 | 2027-06-26 |
| `pdf-vera-exit` | veraPDF exits 0 when every file conforms, 1 when one fails | [veraPDF](https://docs.verapdf.org/cli/validation/) | "All files were validated, and at least one failed a selected profile." | 2026-12-26 | 2027-06-26 |
| `pdf-vera-default` | With no usable declaration, veraPDF checks PDF/A-1b | [veraPDF](https://docs.verapdf.org/cli/validation/) | "It is PDF/A-1b by default" | 2026-12-26 | 2027-06-26 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [Playwright](https://playwright.dev/), [DevTools protocol](https://github.com/ChromeDevTools/devtools-protocol) | Browser printing | Apache-2.0, BSD-3-Clause: short quotes |
| [WeasyPrint docs](https://doc.courtbouillon.org/weasyprint/stable/), [Typst docs](https://typst.app/docs/) | PDF/UA options | BSD-3-Clause; Typst's terms: short quotes |
| [LibreOffice Help](https://help.libreoffice.org/) and blog | Export options, support | MPL-2.0, CC BY-SA: short quotes |
| [Microsoft Support](https://support.microsoft.com/) | Word's export | Microsoft terms: own words, short quotes |
| [veraPDF docs](https://docs.verapdf.org/) | Profiles and exit codes | GPL-3.0 or MPL-2.0 software: short quotes |
| Our own runs, 2026-12-26 | The table of routes | Ours |
