# Dark mode

Read this for adding or fixing dark mode: which dark surfaces to use, how raised layers show, what
happens to accent colors, shadows and pictures, following the system setting and its live changes
on the web and desktop, what studies found about reading and eye strain, and WCAG 3 and APCA.

Token files and the WCAG 2.2 thresholds are `visual-theme`'s; dark mode in Windows Forms and WPF,
`windows-desktop-apps`'s; Office's, `office-themes-and-charts`'; chart colors,
`data-visualization`'s.

## Rules

1. **Dark mode is a second set of values for the same semantic tokens,** not new names, and not
   the light colors inverted.
2. **Follow the system setting by default, and change while running.** If you add a choice of your
   own, offer light, dark and system.
3. **Use the platform's own surface colors in a native app.** On the web, start from a dark gray
   (our choice) and give each kind of surface its own token.
4. **Show a raised layer by a different surface color, with an outline.** A shadow alone is close
   to invisible on a dark surface.
5. **Measure each text and accent color again on every dark surface it sits on,** the lightest one
   above all: the light scheme's accent often fails there.
6. **Don't promise less eye strain, and don't make dark the only scheme** for reading. Dark text on
   a light background reads better in most studies.
7. **Hold dark mode to WCAG 2.2 contrast.** WCAG 3 has no contrast measure yet, and APCA is not
   its measure.

### Surfaces, platform by platform

Every system steps its surfaces, and they disagree on where to start and which way to go.

| System | Dark surfaces, back to front | How it shows a raised layer |
|---|---|---|
| Apple | Black base, then nearly black elevated | Brighter elevated colors (fact `dark-apple`) |
| Material 3 | `#141218` surface; containers `#0f0d13` to `#36343b` | Tone first, shadow second (fact `dark-material3`) |
| Fluent 2 | `#000000` up to `#292929` | Lighter is more important; shadows, and strokes on Windows (fact `dark-fluent`) |
| GNOME, libadwaita | Content `#1d1d20`, window `#222226`, header `#2e2e32`, dialog `#36363a` | Lighter, with darker shades (fact `dark-gnome`) |
| KDE Breeze Dark | Content `#141618`, window `#202326`, controls `#292c30` | An outline around overlays (fact `dark-kde`) |

- **Black or dark gray is a choice, not a rule.** Apple and Fluent go down to black. Material 2
  asked for `#121212` (fact `dark-material2`), which Material 3 no longer uses (fact
  `dark-material3`).
- **Content can be darker than its window,** as in GNOME and KDE, so name surfaces by role
  (`surface-window`, `surface-content`, `surface-dialog`), never by a level number.
- **Neighboring steps are small:** 1.04:1 to 1.17:1 across the four systems with hex values above.
  A step alone won't show on a poor monitor, so add the outline.

### Colors, shadows and pictures

- **Accents get lighter and less saturated.** Material 2 warns that saturated colors vibrate on
  dark surfaces (fact `dark-material2`), Fluent shifts both (fact `dark-fluent`), and
  Material 3 moves its primary from tone 40 to tone 80 (fact `dark-material3`). KDE keeps one.
- **Text can be off-white,** well above 4.5:1 on the lightest surface. Apple suggests 7:1 for small
  text (fact `dark-apple`).
- **Shadows need more opacity, or something else.** Fluent doubles its shadow opacity in dark (fact
  `dark-fluent`). Don't rely on it.
- **Darken a picture with a white background slightly,** so it doesn't glow (fact
  `dark-apple`). Give a logo or diagram drawn in black a second file or a light plate.
  Never invert either with a filter.

### On the web

```css
:root {
  color-scheme: light dark;
  --surface: light-dark(#ffffff, #1e1e20);
  --surface-menu: light-dark(#ffffff, #2b2b2e);
  --edge: light-dark(#d4d4d8, #4a4a50);
  --text: light-dark(#1a1a1a, #e8e8ea);
  --link: light-dark(#2971c6, #7eb1f3);
}
:root[data-theme="light"] { color-scheme: light; }
:root[data-theme="dark"] { color-scheme: dark; }

.menu {
  background: var(--surface-menu);
  border: 1px solid var(--edge);
  box-shadow: 0 2px 8px rgb(0 0 0 / 24%);
}
```

- **`color-scheme` comes first.** It also turns form controls and scrollbars dark (fact
  `web-color-scheme`), and `light-dark()` needs it (fact `vt-light-dark`). For browsers older than
  that, set the dark values under `@media (prefers-color-scheme: dark)` (fact `web-media-prefs`).
- **A switch on the page doesn't change `prefers-color-scheme`.** Mixing the two leaves half the
  page behind, so drive everything from `color-scheme`. An SVG in an `<img>` follows it too.
- **A canvas or a chart image keeps its old colors.** Redraw it on `matchMedia`'s `change` event,
  and on your own switch.

Measured here on 2026-12-26 in Chromium 158 on Linux:

| Case | Result |
|---|---|
| Dark page background, no `color-scheme` | The text box stayed white, and `light-dark()` gave its light value |
| `color-scheme: light dark`, system dark | Text box `#3b3b3b` with white text, and dark values throughout |
| `data-theme="dark"`, system light | `light-dark()` and an SVG `<img>` turned dark; an `@media` rule stayed light |
| Canvas after the system changed | Old color until redrawn; one `change` event |
| Link `#2971c6` on white, then on the two dark surfaces | 4.92:1, then 3.39:1 and 2.87:1, which fail |
| Link `#7eb1f3` on the two dark surfaces | 7.51:1 and 6.37:1 |
| A 24% black shadow at its darkest | 1.79:1 against white, 1.13:1 on `#292929`, 1.03:1 on `#121212` |

### On the desktop

- **Colors computed at start-up are computed again on a theme change.** Listen for Qt's
  `PaletteChange` or libadwaita's `notify::dark` (fact `vt-theme-change`). A test flips the
  setting while a window is open.
- **Use the toolkit's named colors:** libadwaita's in GTK, `Kirigami.Theme` in QML.
- **Whether to add your own switch:** Apple says no (fact `dark-apple`), while GNOME suits
  it to text editors and apps used for hours, with three options (fact `dark-gnome`).

### Reading and eye strain: what's known

- **Dark on light reads better in most experiments,** for younger and older adults, and by more
  as text shrinks from 14 to 8 points (fact `dark-polarity`). A second laboratory found the same for
  glances (fact `dark-polarity-repeat`).
- **Some people read better light on dark.** In an older study five of 19 low-vision readers did,
  four of them with cloudy eyes (fact `dark-polarity-lowvision`). Offer both schemes.
- **Less eye strain isn't shown.** A 2025 trial of 30 women on tablets found no significant
  difference in fatigue, though dry-eye symptoms differed, and a review of 28 studies
  favored dark on light for comfort (fact `dark-fatigue`). Google's and
  Microsoft's pages claim the benefit without citing a study.

### WCAG 3 and APCA

- **WCAG 3 is a draft** (fact `a11y-wcag3`) **whose contrast algorithm is still to be chosen** (fact
  `dark-wcag3-contrast`). Neither its draft nor its editor's draft named APCA on 2026-12-26.
- **APCA is one author's contrast method.** It scores light-on-dark apart from dark-on-light, which
  WCAG 2's ratio can't. It's a useful second opinion on a dark theme, and no evidence of
  conformance.
- **Its license is narrow.** The `apca-w3` package, last released 2022-07-04, is for web content
  only, needs written permission for commercial use, and says patents are pending (fact
  `dark-apca`). Read it before using the package.

## Mistakes

- **The light scheme's brand color as link text on a dark card.**
- **A page switch that changes a class while charts and images follow the system.**
- **"Dark mode reduces eye strain" in a release note,** or failing text passed on an APCA score.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Dark names | Tokens or classes named for a scheme, such as `text-primary-dark` | `DRIFT` | One name, two values |
| Controls left light | No `color-scheme`, or no media query where older browsers count | `GAP` | Fact `vt-light-dark` |
| Contrast in dark | Any text or accent under WCAG 2.2 on its lightest surface | `GAP` | A lighter, less saturated step |
| Layers merge | A menu, dialog or card with only a shadow | `GAP` | A surface color and an outline |
| System setting ignored | Always light or always dark, or a switch with no system choice | `GAP` | Follow it by default |
| Theme change ignored | Colors computed once; no test flips the scheme | `GAP` | Fact `vt-theme-change` |
| APCA as conformance | A report or CI gate using it in place of WCAG 2.2 | `DRIFT` | Measure the WCAG 2.2 ratio |
| How it looks | Glowing pictures, merged layers | `UNVERIFIABLE-HERE` from code | A real screen |

## Why

### Second values, and platform colors

- **The reason:** one name with two values can't be missed on one screen, and platform colors also
  track contrast settings and new releases. One audited app measured both themes' colors, then kept
  the old ones after a switch (lesson L71).
- **What it costs:** every pair measured twice, and a theme handler and test per window.
- **When to choose differently:** Apple and GNOME accept dark as the default for apps showing
  pictures or video (fact `dark-gnome`). A lone internal page can stay light.

### A surface color and an outline, not a shadow

- **The reason:** a shadow darkens what's behind it, and a dark surface has little left to darken,
  as measured above. KDE says overlays blend in without an outline (fact `dark-kde`).
- **What it costs:** one more token.

### No health claim, and no early switch to APCA

- **The reason:** people choose dark for good reasons of their own, but the measured effect on
  reading goes the other way, and laws and contracts name WCAG 2.
- **What it costs:** WCAG 2's ratio is crude for dark colors, so look as well.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dark-apple` | Brighter elevated layers; no app switch; 7:1 for small text; darken white-backed images | [HIG](https://developer.apple.com/design/human-interface-guidelines/dark-mode.md) | "the elevated colors are brighter" and "Avoid offering an app-specific appearance setting." and "strive for a contrast ratio of 7:1" and "slightly darkening the image" | 2026-12-26 | 2027-06-26 |
| `dark-material2` | Material 2, superseded | [Dark theme](https://m2.material.io/design/color/dark-theme.html) | Checked by hand, 2026-12-26: “The recommended dark theme surface color is #121212.” and “Avoid using saturated colors on dark themes” | 2026-12-26 | 2027-12-26 |
| `dark-material3` | Fixed container colors replace overlays; dark primary is tone 80 | [Tokens](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml), [Dark theme](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Dark.md) | "@color/m3_ref_palette_neutral6" and "@color/m3_ref_palette_primary80" and "Surface with elevation overlays has been replaced" | 2026-12-26 | 2027-06-26 |
| `dark-fluent` | Fluent 2: `#292929` down to black; colors shift; Windows strokes; shadow 0.24 and 0.28, against 0.12 and 0.14 in light | [Tokens](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/darkColor.ts), [color](https://fluent2.microsoft.design/color), [elevation](https://fluent2.microsoft.design/elevation) | "colorNeutralBackground1: grey[16], // #292929" and "colorNeutralShadowAmbient: 'rgba(0,0,0,0.24)'" and "shift in saturation and brightness" and "Windows uses strokes instead of key shadows" | 2026-12-26 | 2027-06-26 |
| `dark-gnome` | libadwaita's dark values; light by default, dark for rich media; three options | [Variables](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/css-variables.html), [HIG](https://developer.gnome.org/hig/guidelines/ui-styling.html) | "#222226" and "#1d1d20" and "display rich visual content like images or video" and "light, dark, and follow system preference" | 2026-12-26 | 2027-06-26 |
| `dark-kde` | Breeze Dark's values; outline overlays | [Scheme](https://raw.githubusercontent.com/KDE/breeze/master/colors/BreezeDark.colors), [HIG](https://develop.kde.org/hig/displaying_content/) | "BackgroundNormal=20,22,24" and "add a contrasting outline around the edge" | 2026-12-26 | 2027-06-26 |
| `dark-polarity` | Dark on light read better; Piepenbrock and others, 2013 and 2014 | [PubMed 23654206, 25141597](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=23654206,25141597) | "A positive polarity advantage was found for both age" and "Especially with small font sizes, negative polarity displays should be avoided." | 2026-12-26 | 2027-12-26 |
| `dark-polarity-repeat` | The same at a glance; Dobres and others, 2016 and 2017 | [PubMed 26727912, 28166901](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=26727912,28166901) | "black-on-white text is significantly more legible than white-on-black" and "highest for the negative polarity configurations under dark ambient illumination" | 2026-12-26 | 2027-12-26 |
| `dark-polarity-lowvision` | Rubin and Legge, 1989, 19 low-vision readers | [PubMed 2788957](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=2788957) | "Five observers read white-on-black text faster" | 2026-12-26 | 2027-12-26 |
| `dark-fatigue` | A trial, 2025; a review, 2023 | [PubMed 40283833, 37744537](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=40283833,37744537) | "No statistically significant difference in visual fatigue was observed between the two modes" and "preferred for better visual comfort" | 2026-12-26 | 2027-06-26 |
| `dark-wcag3-contrast` | No contrast algorithm chosen | [Draft](https://www.w3.org/TR/wcag-3.0/), [editors' draft](https://w3c.github.io/wcag3/guidelines/) | "The contrast algorithm used in WCAG 3 is yet to be determined." | 2026-12-26 | 2027-03-26 |
| `dark-apca` | 0.1.9 is the newest; the Limited W3 License | [npm](https://registry.npmjs.org/apca-w3), [license](https://raw.githubusercontent.com/Myndex/apca-w3/master/LICENSE.md) | "0.1.9" and "2022-07-04T09:07:03.397Z" and "for web-delivered and web-based content only" and "Commercial use is prohibited without a written" and "Patent(s) pending" | 2026-12-26 | 2027-03-26 |
| `vt-light-dark` | `light-dark()` Widely available since 2026-11-13; needs `color-scheme` | [web-features](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/light-dark.yml.dist), [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark) | "baseline: high" and "baseline_high_date: 2026-11-13" and "the color-scheme must have a value of light dark" | 2026-12-24 | 2027-03-24 |
| `vt-theme-change` | Qt's and libadwaita's theme signals | [QEvent](https://doc.qt.io/qt-6/qevent.html), [StyleManager:dark](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/property.StyleManager.dark.html) | "Palette of the widget changed." and "Whether the application is using dark appearance." | 2026-12-03 | 2027-06-03 |

## Sources

| Source | Used for | License |
|---|---|---|
| The platforms' guidance, in Facts | Surfaces, switches | Theirs: facts, short quotes |
| Material Components, Fluent UI, Breeze | Color values | Apache-2.0, MIT, LGPL-2.0+: facts |
| PubMed abstracts | Studies | The publishers': short quotes |
| web-features, MDN, Qt and libadwaita docs, in Facts | `light-dark()`, theme changes | Apache-2.0, CC BY-SA 2.5 or later, GFDL 1.3, LGPL-2.1+: short quotes |
| WCAG 3.0 drafts | Contrast status | W3C document terms (fact `web-w3c-license`): short quote |
| `apca-w3`'s license and npm | APCA | Its own license: short quotes; no code used |
