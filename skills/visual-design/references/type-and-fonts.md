# Type and fonts

Read this for choosing and loading fonts: font stacks for each system, Aptos in documents, web
fonts that don't make the page jump, variable fonts and subsetting, text size, line length and
spacing with what the studies support, numbers that line up in tables, and shipping a font under
the Open Font License.

Type tokens are `visual-theme`'s; dark text and backgrounds, `dark-mode`'s; reading distance on a
wall, `wall-displays`'s; and licenses other than a font's, `security`'s `software-licenses`.

## Rules

1. **Use the system's own font for an app's interface.** Name it by its role, `system-ui` or the
   toolkit's default, never copy its file into the product.
2. **End every stack in a generic family,** and look at the layout with the first font missing.
3. **Host a web font yourself, as WOFF2, and give it a matched fallback,** so the page holds still
   when the font arrives.
4. **Set body text in `rem` with a unitless `line-height` near 1.5,** at 16 px or more on the web,
   and never below the platform's minimum.
5. **Keep lines to about 50 to 75 characters.** `ch` isn't a character count: `55ch` holds about 70.
6. **Let boxes grow with their text.** WCAG 2.2 requires that a reader's own spacing cuts nothing
   off.
7. **Set numbers in columns with `tabular-nums`, aligned right,** and test that the font has them.
8. **Read the font's own license file before bundling or changing it,** and ship that file with it.

### A stack for each place

| Where | Stack | Note |
|---|---|---|
| Web app, controls and labels | `system-ui, sans-serif` | The system's interface font (fact `type-system-ui`) |
| Web page, long text | `Inter, "Inter Fallback", system-ui, sans-serif` | A font you host, or `Georgia, serif` |
| Office document or its HTML | `Aptos, Calibri, system-ui, sans-serif` | Aptos may be missing |
| Code | `ui-monospace, Consolas, "DejaVu Sans Mono", monospace` | |
| Native app | The toolkit's default font | Follows the user's own size and font |

- **`system-ui` is for interfaces.** MDN warns against it for long text: in some languages the
  system font draws Latin letters poorly (fact `type-system-ui`).
- **Aptos is Office's default in place of Calibri,** rolled out from 2023 into 2024 (fact
  `vt-aptos`). It comes with Office's apps, not with Windows 11, and a separate download installs
  it. Anything read outside Office needs the rest of the stack.
- **Naming a font is free; copying it isn't.** Windows' fonts can be named in a stack, but not put
  on a web server (fact `type-windows-license`). Apple tells apps not to embed its system fonts
  (fact `type-apple`).

### A web font that doesn't move the page

The browser first draws text in the fallback, then swaps. If the two differ in width or height,
everything below moves. Shape a local font to match:

```css
@font-face {
  font-family: "Open Sans";
  src: url("/fonts/open-sans-latin.woff2") format("woff2");
  font-display: swap;
}

@font-face {
  font-family: "Open Sans Fallback";
  src: local("Arial"), local("Liberation Sans");
  size-adjust: 105.21%;
  ascent-override: 101.6%;
  descent-override: 27.85%;
  line-gap-override: 0%;
}

body {
  font: 1rem/1.5 "Open Sans", "Open Sans Fallback", system-ui, sans-serif;
}
```

- **`size-adjust` is the web font's average width over the fallback's,** measured on your own text.
  Each override is that metric over the units per em, then over `size-adjust` (fact
  `type-metric-formula`).
- **Support:** `size-adjust` is Widely available, but the three overrides have been in every engine
  only since December 2026, with Safari 27.3 (fact `type-overrides`). Older Safari ignores them.
- **A fixed `line-height` does most of the work.** It hides the height difference, so only text
  that wraps differently still moves.
- **`font-display`:** `swap` shows the fallback at once and swaps whenever the font comes;
  `optional` never swaps late, so nothing moves, and a slow first visit keeps the fallback (fact
  `type-font-display`). Use `optional` where the font is a preference, `swap` where it's the brand.

Measured here on 2026-12-26 in Chromium 158 on Linux: three paragraphs of 16 px text in a 600 px
column, the font arriving 0.9 s late, and how far the heading below moved:

| Web font over Liberation Sans | `line-height: normal` | `line-height: 1.5` |
|---|---|---|
| Open Sans, plain fallback | 64 px | 0 px |
| Open Sans, `size-adjust` alone | 32 px | 0 px |
| Open Sans, matched as above | 0 px | 0 px |
| Inter, plain, then matched | 32 px, then 16 px | 0 px |
| Any, `font-display: optional` | 0 px | 0 px |

Matching averages isn't exact, as Inter shows, so measure your own page.

### Variable fonts and subsets

- **A variable font pays from about three weights.** One latin Inter file with every weight is 47
  KB here, against 22 KB for each single weight. With one or two, use single files.
  Declare its range, `font-weight: 100 900`.
- **Subset to the languages you serve, and keep the features you use.** `pyftsubset` (fontTools
  4.69.1, tested here) drops `tnum` without a word, unless told `--layout-features+=tnum`.
- **A subset is a changed font** under the Open Font License, below.

### Size, line length and spacing

| Setting | Use | What supports it |
|---|---|---|
| Size | 16 px body on the web (our choice) | Windows: at least 12 px (fact `type-windows`); Apple: 11 pt on iOS, 10 pt on macOS (fact `type-apple`) |
| Line length | 50 to 75 characters | One study read best at 55 (fact `type-line-length`); WCAG's AAA limit is 80 (fact `type-wcag-blocks`); Windows says 50 to 60 |
| Line height | 1.5 | WCAG's AAA figure, not a tested best (fact `type-wcag-blocks`) |
| Alignment | Left, never justified, in left-to-right text | WCAG 1.4.8, AAA |
| Letter spacing | The font's own | See below |

- **Reading speed holds steady across a tenfold range of sizes,** and falls below it: at 40 cm, an
  x-height of about 1.4 mm (fact `type-print-size`).
- **Wider letter spacing isn't a safe default.** It helped dyslexic children in one study and slowed
  reading in another when words weren't spaced to match (fact `type-spacing`). That study found
  nothing from "dyslexia-friendly" letter shapes. Let readers set spacing instead.
- **That's what WCAG 1.4.12 asks,** at AA: nothing lost when a reader sets line height to 1.5,
  paragraph spacing to 2, letter spacing to 0.12 and word spacing to 0.16 times the font size (fact
  `type-wcag-spacing`). It doesn't ask you to ship those values. Here, a 20 px high box and a
  two-line 44 px card both cut their text off under them; `min-height` didn't.
- **`66ch` held 80 to 87 characters a line,** in five fonts measured here, since `ch` is the width
  of a zero (fact `type-ch`). `55ch` held 67 to 72, and never more than 79.

### Numbers in tables

- **`font-variant-numeric: tabular-nums` does nothing if the font has no `tnum` feature.** In Inter
  here, `111,111.11` was 58.5 px wide and `888,888.88` 87 px; with it, both were 91.6 px.
- **Even equal-width figures can drift.** Liberation Sans has no `tnum`, and kerning pulls its 1s
  together: 74.1 px against 80.1 px. `font-kerning: none` on the column fixed it.
- **Bold totals** stayed in line in Inter, and not in DejaVu Sans. Check the total row.

### Shipping an open font

- **You may bundle, embed and sell it with software,** free or paid, if each copy carries the
  copyright notice and the license (fact `type-ofl`). A document made with the font isn't covered.
- **A changed font stays under the license, and can't use a Reserved Font Name** (fact
  `type-ofl`). Subsetting counts as a change, and so can converting formats, unless the result
  behaves the same in full, which its FAQ calls hard (fact `type-ofl-faq`).
- **So look for "Reserved Font Name" at the top of the font's `OFL.txt`.** If there is one, as in
  Lato's here, ship the whole font as WOFF2, or rename your subset. If there's none, as in Inter's,
  a subset can keep the name.

## Mistakes

- **A stack of one font,** so a machine without it falls back to Times, or a report set in Aptos
  reflows on the customer's PC.
- **`swap` with a plain fallback and `line-height: normal`,** the worst row above.
- **`max-width: 80ch` taken for WCAG's 80 characters.**
- **A subset that lost `tnum`,** found when the totals stop lining up.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| One font | A `font-family` or font token naming one family | `GAP` | A stack ending in a generic family |
| Font license | A bundled font with no license file, or one from Windows, Office or Apple | `BLOCKER` | Its `OFL.txt` beside it, or another font |
| Reserved name | A subset or converted font still using a Reserved Font Name | `BLOCKER` | The whole font, or a new name |
| Fonts from elsewhere | `<link>` or `@import` to a font host | `GAP` | Host the WOFF2 files |
| Page moves | `@font-face` with `swap` and no matched fallback | `GAP` | `size-adjust` and the overrides, then measure |
| Text cut off | Fixed `height` with `overflow: hidden` on text | `GAP` | `min-height`; try the 1.4.12 values |
| Lines too long | Long text with no `max-width`, or over `65ch` | `GAP` | About `55ch` |
| Numbers drift | Numeric columns without `tabular-nums`, or a font without `tnum` | `GAP` | Another font, or `font-kerning: none` |
| Aptos installed? | Readers' machines | `UNVERIFIABLE-HERE` | Open it where it's missing |

## Why

### System fonts first

- **The reason:** nothing loads, nothing moves, no license to keep, and the app looks at home and
  follows the user's own font settings.
- **What it costs:** the page looks different on each system, so check the layout on each.
- **When to choose differently:** on a public site where the look matters, host one family.

### Hosting, matching and subsetting

- **The reason:** text shows at once and stays put, and no other company sees each visitor.
- **What it costs:** a build step, a license file to keep, and numbers to work out again when the
  font changes.

### Modest claims about reading

- **The reason:** line-length studies are few and mostly small, and the spacing studies disagree,
  so these numbers are safe ranges, not best values. Other scripts need their own: WCAG halves its
  line limit for Chinese, Japanese and Korean.
- **What it costs:** wide margins beside long text on a wide screen.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `vt-aptos` | Aptos replaces Calibri (announced 2023-07-13); a download exists | [Aptos](https://learn.microsoft.com/typography/font-list/aptos), [Microsoft Design](https://microsoft.design/articles/a-change-of-typeface-microsofts-new-default-font-has-arrived/) | "to replace Calibri" and "Download Microsoft Aptos Fonts" and "will start appearing as the new default font" | 2026-12-24 | 2027-06-24 |
| `type-windows-license` | Windows' fonts: name them, don't host them | [Font FAQ](https://learn.microsoft.com/en-us/typography/fonts/font-faq) | "free to specify Windows supplied fonts in their font stacks" and "copy fonts from a Windows installation to a web server" | 2026-12-26 | 2027-06-26 |
| `type-system-ui` | For interfaces, not long text | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family) | "not for typesetting large paragraphs of text" | 2026-12-26 | 2027-12-26 |
| `type-apple` | Minimum 11 pt on iOS, 10 pt on macOS; don't embed system fonts | [HIG](https://developer.apple.com/design/human-interface-guidelines/typography.md) | "13 pt" and "10 pt" and "embed system fonts in your app or game" | 2026-12-26 | 2027-06-26 |
| `type-windows` | At least 12 px regular; 50 to 60 letters | [Typography](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography) | "14px Semibold, 12px Regular" and "letters per line for ease of reading" | 2026-12-26 | 2027-06-26 |
| `type-metric-formula` | How to work out the overrides | [Chrome](https://developer.chrome.com/blog/font-fallbacks) | "ascent-override = web font ascent / (web font UPM * size-adjust)" | 2026-12-26 | 2027-12-26 |
| `type-overrides` | The three metric overrides: Baseline since 2026-12-14 | [web-features](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/font-metric-overrides.yml.dist) | "baseline_low_date: 2026-12-14" and "safari: \"27.3\"" | 2026-12-26 | 2027-06-26 |
| `type-font-display` | `swap` waits for ever; `optional` never swaps | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-display) | "an extremely small block period and an infinite swap period" and "an extremely small block period and no swap period" | 2026-12-26 | 2027-12-26 |
| `type-ch` | `ch` is the width of a zero | [CSS Values 4](https://www.w3.org/TR/css-values-4/) | "measured as the used advance measure of the" | 2026-12-26 | 2027-12-26 |
| `type-line-length` | Dyson and Haselgrove, 2001, on screen | [Abstract](https://www.sciencedirect.com/science/article/abs/pii/S1071581901904586) | Checked by hand, 2026-12-26: “A medium line length (55 characters per line) appears to support effective reading” | 2026-12-26 | 2027-12-26 |
| `type-print-size` | Legge and Bigelow, 2011, a review | [PubMed 21828237](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=21828237) | "The fluent range extends over a factor of 10 in angular print size" | 2026-12-26 | 2027-12-26 |
| `type-spacing` | Zorzi and others, 2012; Galliussi and others, 2020 | [PubMed 22665803, 32172467](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=22665803,32172467) | "substantially improved text reading performance on the fly" and "reading speed is impaired by an increase in inter-letter spacing" and "failed to show any effect from the letterform" | 2026-12-26 | 2027-12-26 |
| `type-wcag-spacing` | 1.4.12, AA: the four values | [Understanding 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) | "at least 0.12 times the font size" and "Content is not required to use these text spacing values." | 2026-12-26 | 2027-12-26 |
| `type-wcag-blocks` | 1.4.8, AAA: width, spacing, no justifying | [Understanding 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) | "Width is no more than 80 characters or glyphs (40 if CJK)." and "at least space-and-a-half within paragraphs" | 2026-12-26 | 2027-12-26 |
| `type-ofl` | OFL 1.1: bundling, names, documents | [OFL](https://openfontlicense.org/documents/OFL.txt) | "may be bundled, redistributed and/or sold with any software" and "does not apply to any document created using the" and "No Modified Version of the Font Software may use the Reserved Font Name(s)" | 2026-12-26 | 2027-12-26 |
| `type-ofl-faq` | FAQ 1.1-update8, 2026-11: subsets and formats | [OFL-FAQ](https://openfontlicense.org/ofl-faq/) | "including unused glyphs and smart font code, is considered modification" and "technically very difficult and often impractical" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Open Font License 1.1 and its FAQ, by SIL, in Facts | Bundling, names, subsets | Free to copy; the FAQ isn't stated: short quotes |
| [MDN](https://developer.mozilla.org/) by Mozilla Contributors | `system-ui`, `font-display` | CC BY-SA 2.5 or later: short quotes |
| Chrome for Developers | Fallback formula | CC BY 4.0: short quotes |
| web-features | Browser dates | Apache-2.0: facts, short quotes |
| WCAG Understanding pages; CSS Values | Spacing, `ch` | W3C document terms (fact `web-w3c-license`): short quotes |
| Microsoft and Apple guidance, in Facts | Sizes, system fonts, Aptos | Theirs: facts, short quotes |
| Study abstracts, in Facts | Reading | The publishers': short quotes |
