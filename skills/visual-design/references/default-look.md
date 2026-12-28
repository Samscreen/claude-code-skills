# Default look

Read this for a look that's ready to use: one plain set of fonts, sizes, spaces, colors and
controls for a public app, page, report or picture that has no brand of its own, and for several
projects that should look like one family.

How tokens are built for many targets is `visual-theme`'s; why dark values are what they are,
`dark-mode`'s; web fonts and line length, `type-and-fonts`'s; chart colors, `data-visualization`'s.
How screens behave is `user-experience`'s, and a README's contents `house-style`'s.

## Rules

1. **Copy the look, don't design one.** [`look.css`](../assets/default-look/look.css) styles plain
   HTML, and [`sample.html`](../assets/default-look/sample.html) shows every part. Keep its first
   line, which gives the version, so an old copy shows.
2. **A project with its own brand changes the values under `:root`,** never the rules below them. An
   organization with its own look uses that one.
3. **Use the fonts the system has.** Nothing to download, nothing to license, nothing that moves.
4. **Use the five sizes, two weights and five spaces,** and no others. A page that needs a sixth
   size usually needs fewer things on it.
5. **One filled button on a screen:** what most people came to do. The rest are outlined, and one
   that deletes is outlined in the error color. Its words say what it does: `Remove folder`, not
   `OK`.
6. **The accent color means one thing: you can act on this.** Links, the main button, the focus
   mark. Not headings, and not decoration.
7. **A status starts with its word:** `Done:`, `Warning:`, `Failed:`. The color only repeats it.
8. **In a desktop program, the toolkit's look wins.** Take only the status colors and the words from
   here.
9. **Write words, dates and numbers one way too,** as in the last table below.
10. **Look at the result four ways** before it ships: light, dark, 360 pixels wide, and a Windows
    contrast theme.

### The values

`look.css` holds these; this is the same list to read. Every text color clears 4.5:1 on both
backgrounds, and a control's edge 3:1, which a test measures.

| Name | For | Light | Dark |
|---|---|---|---|
| `surface` | The page | `#ffffff` | `#1e1e20` |
| `raised` | A panel, code | `#f4f5f7` | `#2b2b2e` |
| `text` | Words | `#1a1a1a` | `#e8e8ea` |
| `muted` | Notes, captions | `#55595f` | `#b1b4ba` |
| `edge` | Lines between rows; never the only mark of anything | `#d4d6db` | `#4a4a50` |
| `control-edge` | Around a box or button | `#767b84` | `#8b8f97` |
| `accent` | Links, the main button, focus | `#1a5fb4` | `#8ab8f5` |
| `on-accent` | Words on the accent | `#ffffff` | `#1a1a1a` |
| `ok` | Done | `#116329` | `#56d364` |
| `warn` | Needs a look | `#7d4e00` | `#e3b341` |
| `error` | Failed, or deletes | `#a40e26` | `#ff8b83` |

| Size | At the usual setting | For |
|---|---|---|
| `size-small` | 14 px | Notes, captions, code |
| `size-body` | 16 px | Everything else |
| `size-h3`, `size-h2`, `size-h1` | 20, 24, 32 px | Headings, at weight 600 |

Spaces are 4, 8, 16, 24 and 40 px. Boxes and buttons are 40 px tall, and 44 on a touch screen. Sizes
are in `rem`, so they follow the reader's own setting.

### What carries over to each kind of thing

| Making | Fonts | Colors and the rest |
|---|---|---|
| A web page or app | `"Segoe UI", system-ui, sans-serif`; code in `ui-monospace, Consolas, "DejaVu Sans Mono", monospace` | `look.css` whole |
| A desktop program | The toolkit's own, at the user's size | Its own controls and theme; `ok`, `warn` and `error` for a status, light or dark to match the window |
| A command line | The terminal's | The terminal's own green, yellow and red after the word, never a hex value: the reader chose the background |
| A document, slides, PDF or workbook | Arial, 11 pt, headings 14, 16 and 20 pt | The light column |
| A README or docs on a code host | The host's | Plain Markdown. Pictures use this table, in a light and a dark version |
| A chart | As its page | Text and lines from here; the series colors from `data-visualization` |

- **Arial, because everyone has it:** Windows and macOS include it (facts `look-windows-fonts`,
  `look-mac-fonts`), and Linux has Liberation Sans, made to the same widths (fact
  `look-liberation`), so lines break in the same places.
- **`"Segoe UI"` before `system-ui`:** on Windows set to some languages, `system-ui` is a font that
  draws Latin letters poorly (fact `type-system-ui`). Mac and Linux skip to their own.

### Words, dates and numbers

| Thing | Form | Note |
|---|---|---|
| Buttons, headings, labels | `Add folder` | Capital on the first word only; a button starts with its verb |
| A date | `Fri Jan 8, 2027` | No order to guess, unlike `1/8/2027` |
| A date people retype into another program | `Fri Jan 8, 2027 (1/08/27)` | The second in the form that program takes |
| A time | `2:05 PM` | With its zone when readers may be in another |
| A date in a file name or data | `2027-01-08` | Sorts by itself |
| A number in a table | `12,480` | Right-aligned, the unit in the heading |

This is for a program in American English. One that ships in other languages formats each with the
reader's locale (`coding`'s `time-and-locale`). Follow a project's own form where it has one.

## Mistakes

- **A web font for a small tool.** It costs a download, a license file and a jump, and nobody
  notices the font.
- **Changing a rule in the copy.** The next version can't be dropped in. Change a value, or add a
  second file after it.
- **A hex value on a page,** or an extra gray, size or shadow an AI assistant added.
- **Two filled buttons side by side,** so neither is the main one.
- **Restyling a desktop toolkit to match a web page.** It loses the user's theme, size and contrast
  settings.
- **A long table on a phone** without the `scroll` box around it, or a date that breaks over four
  lines: give it `whole`.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A changed copy | `look.css` differs from this one below `:root` | `DRIFT` | This version, with the change in a second file |
| Values outside it | A hex, a pixel font size or a font name in another stylesheet | `DRIFT` | The variable |
| A brand here | An organization's page in these colors when it has its own | `GAP` | The organization's values |
| A downloaded font | A font file or a font service in a project using this look | `GAP` | The system stack |
| Color alone | A status with no word | `BLOCKER` | Its word first |
| Not looked at | No picture or note of the four views | `UNVERIFIABLE-HERE` | Take them |

## Why

### One ready-made look

- **The reason:** the owner's words (2026-12-28): public apps and repositories "should also have a
  consistent format, text, font, size, colors, style", and "the name of the game here is easy,
  usable, efficient, and consistent". Each project had picked its own colors, this repository's
  pictures too.
- **What it costs:** it's plain. A product that has to stand out needs a designer.
- **When to choose differently:** an organization's own look, or a published system such as GOV.UK's
  for a big app (`user-experience`'s `design-systems`).

### One file of plain CSS

- **The reason:** it works with any framework or none, and a person can read all of it. Its light
  and dark values sit on one line, through `light-dark()` (fact `vt-light-dark`).
- **What others do, and why:** larger teams keep tokens in a separate file and build it for each
  target, `visual-theme`'s method. That pays with several targets.
- **What it costs:** each project holds a copy, so a new version has to be taken in.

### System fonts

- **The reason:** they arrive at once, match the rest of the reader's screen, and follow the
  reader's language.
- **What it costs:** the page looks a little different on each system, and lines break in different
  places.
- **When to choose differently:** long reading, where `type-and-fonts` suggests a hosted font.

## Facts

Each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `look-windows-fonts` | Windows 11 comes with Arial, Segoe UI and Consolas | [Microsoft](https://learn.microsoft.com/en-us/typography/fonts/windows_11_font_list) | "Arialbd.ttf" and "Segoeui.ttf" and "Consola.ttf" | 2026-12-28 | 2027-12-28 |
| `look-mac-fonts` | macOS Sequoia comes with Arial | [Apple](https://support.apple.com/en-us/120414) | "Arial Bold Italic" and "Fonts included with macOS Sequoia" | 2026-12-28 | 2027-12-28 |
| `look-liberation` | Liberation fonts stand in for Arial, Times New Roman and Courier New | [Liberation Fonts](https://raw.githubusercontent.com/liberationfonts/liberation-fonts/main/README.md) | "layout compatibility as usage of Times New Roman, Arial, Courier New" | 2026-12-28 | 2027-12-28 |

Tried on 2026-12-28 in Chromium on Linux: light, dark, 360 pixels wide, and forced colors. The
lowest contrast of any text was 6.23:1. Not tried on Windows, on macOS or in another browser.

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/typography/), [Apple Support](https://support.apple.com/), [Liberation Fonts](https://github.com/liberationfonts/liberation-fonts) | Which fonts come with each system | CC BY 4.0; Apple's terms; OFL 1.1: short quotes and own words |
| Our own stylesheet, sample and test, 2026-12-28 | The values and their contrast | Ours |
