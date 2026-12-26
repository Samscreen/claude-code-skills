# Accessibility

Read this for making desktop, web and document interfaces usable by everyone: WCAG 2.2 AA,
the laws and dates behind it, ARIA, keyboard and focus, contrast, motion and zoom, desktop
accessibility APIs, screen readers, checkers and what they miss, and tagged PDFs.

It builds on `coding`'s `html-coding`, which holds every page's floor (labels, alt text,
headings, visible focus, contrast, target size). Contrast math is `visual-theme`'s, charts
`data-visualization`'s, GUI test drivers `gui-testing`'s, Word templates `word-documents`'.

## Rules

1. **Target WCAG 2.2 level AA,** for desktop programs and documents too. It also meets the 2.0
   and 2.1 criteria most laws name.
2. **Take each law's scope and date from the Facts, and never call a product compliant:** a
   legal judgment, on clauses beyond WCAG.
3. **Native controls first, ARIA last;** a custom widget follows its APG pattern in full.
4. **Everything works by keyboard,** with no trap, and focus is visible and never covered.
5. **Nothing rests on one sense or skill:** color, sight, a precise drag, a small target, memory.
6. **Honor the user's settings:** contrast themes, reduced motion, larger text and zoom.
7. **Test in three layers:** a checker in CI, a manual pass, and a screen reader per platform.
   A clean automated run is not a pass.
8. **Documents carry structure:** heading styles, alt text, header rows, reading order, tags.

### The target

- **WCAG 2.2** is the Recommendation (fact `web-wcag22`), and ISO/IEC 40500:2025 (fact
  `a11y-iso40500`). New at AA: Focus Not Obscured, Dragging Movements, Target Size, Accessible
  Authentication; at A: Consistent Help (help in the same place on each page) and Redundant
  Entry (never ask twice in one process); at AAA: Focus Appearance. 4.1.1 Parsing is gone (fact
  `a11y-wcag22-new`).
- **WCAG 3.0 is a Working Draft** (fact `a11y-wcag3`): read it for direction, never claim it.
- **Software and documents:** WCAG2ICT applies the criteria beyond the web (fact
  `a11y-wcag2ict`), and EN 301 549 has clauses for each.

### The law, as of 2026-12-05

| Law | Who | Standard | Applies |
|---|---|---|---|
| US ADA Title II rule | State and local governments' web content and apps | WCAG 2.1 AA | 2027-04-26 at 50,000 people or more; 2028-04-26 below, and special districts (fact `a11y-ada-title2`) |
| European Accessibility Act | Products and consumer services, e-commerce and banking among them; service microenterprises exempt | EN 301 549 V4.1.1, on WCAG 2.2 (fact `a11y-en301549`) | Since 2025-06-28; older service contracts to 2030 (fact `a11y-eaa`) |
| US Section 508 | Federal agencies' ICT | WCAG 2.0 AA, web and non-web (fact `a11y-section508`) | In force |

### Building it

- **ARIA:** use the native element whose behavior is built in (fact `a11y-first-rule`); a role
  adds no keys (fact `web-aria-promise`). ARIA 1.2 is the Recommendation, 1.3 a draft (fact
  `a11y-aria-versions`). A custom tree, grid or combobox copies its APG pattern, then is tested
  in each browser and reader (fact `a11y-apg-test`).
- **Keyboard and pointer:** every function and exit by keyboard; each drag has a one-pointer
  way, such as move buttons (fact `a11y-wcag-criteria`); targets 24 by 24 CSS px (fact
  `web-wcag-target`). Focus is visible and not covered (facts `web-wcag-focus-visible`,
  `web-wcag-new`); aim at Focus Appearance's 2 CSS px perimeter at 3:1 (fact
  `a11y-wcag-criteria`).
- **Sign-in:** no recall or puzzle without another way; allow paste and password managers
  (fact `a11y-wcag-auth`).
- **Status messages,** such as "3 files copied", are announced without taking focus (fact
  `a11y-status`): `role="status"`, or `role="alert"` where it can't wait.
- **Contrast:** text 4.5:1, large text and controls 3:1 (facts `web-wcag-contrast`,
  `web-wcag-nontext`), never rounded (fact `vt-contrast-threshold`), never color alone (fact
  `vt-wcag-color`). Under forced colors (fact `vt-forced-colors`) or a Windows contrast theme,
  colors come from the system (fact `a11y-win-contrast`).
- **Motion and text:** web motion inside `prefers-reduced-motion: no-preference` (fact
  `web-media-prefs`), and the system's animation setting on the desktop (our practice); text at
  200% and reflow at 320 CSS px (fact `a11y-wcag-criteria`), so `rem` sizes, no fixed heights.

### Desktop toolkits

| Platform | Interface | Readers |
|---|---|---|
| Windows | UI Automation (fact `a11y-uia`) | NVDA, JAWS, Narrator |
| Linux | AT-SPI over D-Bus, which GTK implements (fact `a11y-atspi`) | Orca |
| macOS | `NSAccessibilityProtocol` (fact `a11y-appkit`) | VoiceOver |

Qt maps its widgets onto each; a custom-painted widget is silent until it exposes its own
(fact `a11y-qt`).

### Testing and documents

- **Automated:** axe-core in CI's browser tests (fact `a11y-axe`); Lighthouse, Accessibility
  Insights (fact `a11y-insights`) and WAVE by hand. None decides conformance (fact
  `a11y-tools-limit`).
- **Manual:** keyboard only, 200% zoom, a 320 px window, a contrast theme, reduced motion.
- **Screen readers:** JAWS and NVDA lead on desktops, VoiceOver on phones (fact
  `a11y-sr-survey`): run the main tasks in each your users have. Sessions with disabled users
  run as `testing-with-people` describes.
- **Documents:** in Word, heading styles, alt text and header rows (fact `wd-a11y`), the
  Accessibility Checker, then a tagged PDF (fact `a11y-word-pdf`). PDF/UA-1 or PDF/UA-2 alone
  doesn't make a PDF accessible (fact `a11y-pdfua`): read it in a screen reader.

## Mistakes

- **"Lighthouse 100" or "axe clean" reported as accessible.**
- **`role="button"` on a `<div>` with no keys;** paste blocked on a password field.
- **A custom-painted control with no role or name;** one screen reader for every platform.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Stale law | Title II dates of 2026 and 2027; EN 301 549 V3 for the EAA | `DRIFT` | Facts `a11y-ada-title2`, `a11y-en301549` |
| A compliance claim | "Compliant" or "fully accessible" from a tool run | `BLOCKER` | Say what was tested, how, when |
| Custom widgets | `role=` on non-native elements without key handlers | `GAP` | Native element, or the APG pattern |
| Keyboard | A function or exit by mouse only; positive `tabindex` | `BLOCKER` where a task is blocked | Fact `a11y-wcag-criteria` |
| Drag or sign-in | Drag-only reorder or sliders; paste blocked | `GAP` | Facts `a11y-wcag-criteria`, `a11y-wcag-auth` |
| Settings ignored | Hard-coded colors in a contrast theme; motion outside the query; `px` text | `GAP` | Facts `a11y-win-contrast`, `web-media-prefs` |
| Desktop names | Custom widgets nameless in the inspector | `GAP` | Facts `a11y-uia`, `a11y-atspi`, `a11y-qt` |
| No checker in CI | No axe or equivalent in browser tests | `GAP` | Fact `a11y-axe` |
| No manual pass | No keyboard, zoom, theme or reader pass on record | `UNVERIFIABLE-HERE` from code | Run it |
| Documents | No tags, alt text or header rows | `GAP` | Fact `a11y-word-pdf` |

## Why

### Aiming at the newest standard

- **The reason:** the newest Recommendation, an ISO standard, and a superset of what US rules
  name: 2.1 and 2.0 AA (facts `web-wcag22`, `a11y-iso40500`, `a11y-ada-title2`,
  `a11y-section508`). Europe moved to 2.2 (fact `a11y-en301549`).
- **What it costs:** 2.2's AA additions. **Choose differently** where a contract names another
  version: meet both, report both.

### Native first, and three layers of tests

- **The reason:** a native control gets keys, focus and states from the platform; a role only
  changes what a reader is told (fact `a11y-first-rule`). Tools can't check everything (fact
  `a11y-tools-limit`), axe's own figure is 57% of issues by count (fact `a11y-axe`), and
  readers differ (fact `a11y-apg-test`).
- **What it costs:** manual passes each release, and readers' licenses.
- **When to choose differently:** where nothing native exists, the APG pattern, tested; an
  internal tool may stop at the checker and a keyboard pass until a user needs more.

### Keyboard, settings and structure

- **The reason:** people who can't use a mouse, and their readers, switches and voice control,
  reach a program through its keyboard and accessibility tree (our reasoning). A contrast
  theme or reduced motion is a need (fact `web-media-prefs`).
  A PDF's tags are what a reader moves through.

### Dated law, no verdicts

Title II's dates moved once (fact `a11y-ada-title2`): legal facts are rechecked quarterly.
Compliance turns on clauses beyond WCAG: report what was tested; counsel decides.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `a11y-iso40500` | ISO/IEC 40500:2025 is WCAG 2.2; so is EN 301 549 of 2026 | [WAI](https://www.w3.org/WAI/standards-guidelines/wcag/) | "exactly the same as the October 2023 version" and "The 2026 version of EN 301 549 uses WCAG 2.2." | 2026-12-05 | 2027-06-05 |
| `a11y-wcag22-new` | 2.2 added nine criteria, removed 4.1.1 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "3.3.7 Redundant Entry (A)" and "2.4.13 Focus Appearance (AAA)" and "has removed one success criterion, 4.1.1 Parsing" | 2026-12-05 | 2027-12-05 |
| `a11y-wcag-criteria` | 2.1.1, 2.1.2, 2.5.7, 1.4.4, 1.4.10, 2.4.13 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "operable through a keyboard interface" and "a single pointer without dragging" and "up to 200 percent" and "320 CSS pixels" and "a 2 CSS pixel thick perimeter" | 2026-12-05 | 2027-12-05 |
| `a11y-status` | 4.1.3 (AA): status messages reach assistive technology without focus | [WCAG](https://www.w3.org/TR/WCAG22/) | "presented to the user by assistive technologies without receiving focus" | 2026-12-26 | 2027-12-26 |
| `a11y-wcag-auth` | 3.3.8; password managers meet it | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Understanding](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) | "remembering a password or solving a puzzle" and "support for password entry by password managers" | 2026-12-05 | 2027-12-05 |
| `a11y-wcag3` | WCAG 3.0 is a draft | [WCAG 3.0](https://www.w3.org/TR/wcag-3.0/) | "W3C Working Draft 10 September 2026" and "a work in progress" | 2026-12-05 | 2027-03-05 |
| `a11y-wcag2ict` | WCAG2ICT, an informative Note | [WCAG2ICT](https://www.w3.org/TR/wcag2ict-22/) | "W3C Group Note 11 December 2025" and "non-web documents and software" | 2026-12-05 | 2027-06-05 |
| `a11y-ada-title2` | WCAG 2.1 AA; dates extended 2026-04-20 | [ada.gov](https://www.ada.gov/resources/2024-03-08-web-rule/) | "Version 2.1, Level AA" and "to April 26, 2027" and "is extended to April 26, 2028" | 2026-12-05 | 2027-03-05 |
| `a11y-eaa` | Directive (EU) 2019/882 | [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0882) | "placed on the market after 28 June 2025" and "Microenterprises providing services shall be exempt" and "ending on 28 June 2030" | 2026-12-05 | 2027-06-05 |
| `a11y-en301549` | V4.1.1 (2026-09), on WCAG 2.2 | [ETSI](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf) | A PDF, checked by hand: "align with the WCAG 2.2" and "Once the present document is cited in the Official Journal" | 2026-12-05 | 2027-03-05 |
| `a11y-section508` | Section 508: WCAG 2.0 AA | [section508.gov](https://www.section508.gov/develop/applicability-conformance/) | "to both web and non-web electronic content" | 2026-12-05 | 2027-06-05 |
| `a11y-aria-versions` | ARIA 1.2 and 1.3 | [1.2](https://www.w3.org/TR/wai-aria-1.2/), [1.3](https://www.w3.org/TR/wai-aria-1.3/) | "W3C Recommendation 06 June 2023" and "W3C Working Draft 04 June 2026" | 2026-12-05 | 2027-03-05 |
| `a11y-first-rule` | Native first; the note is discontinued | [Using ARIA](https://www.w3.org/TR/using-aria/) | "If you can use a native HTML element" and "Using ARIA is a Discontinued Draft" | 2026-12-05 | 2027-06-05 |
| `a11y-apg-test` | APG code needs testing | [APG](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/) | "Testing assistive technology interoperability is essential" | 2026-12-05 | 2027-06-05 |
| `a11y-tools-limit` | Tools can't decide | [WAI](https://www.w3.org/WAI/test-evaluate/tools/selecting/), [WAVE](https://wave.webaim.org/help) | "Tools cannot check all accessibility aspects automatically." and "Only a human can determine true accessibility." | 2026-12-05 | 2027-06-05 |
| `a11y-axe` | axe-core 4.14.1; Deque's figure | [npm](https://registry.npmjs.org/axe-core), [README](https://raw.githubusercontent.com/dequelabs/axe-core/develop/README.md) | "4.14.1" and "2026-11-16T11:56:28" and "on average 57% of WCAG issues automatically" | 2026-12-05 | 2027-03-05 |
| `a11y-insights` | Accessibility Insights' checks | [Web](https://accessibilityinsights.io/docs/web/overview/), [Windows](https://accessibilityinsights.io/docs/windows/overview/) | "approximately 50 accessibility requirements" and "the right UI Automation properties" | 2026-12-05 | 2027-06-05 |
| `a11y-sr-survey` | Readers used, 2026 | [WebAIM](https://webaim.org/projects/screenreadersurvey11/) | "In July-August 2026" and "JAWS is again the most commonly used screen reader" and "VoiceOver 72.2%" and "The sample was not controlled" | 2026-12-05 | 2027-06-05 |
| `a11y-uia` | Windows: UI Automation | [Learn](https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32) | "Microsoft UI Automation is an accessibility framework" | 2026-12-05 | 2027-12-05 |
| `a11y-atspi` | Linux: AT-SPI, GTK, Orca | [GNOME](https://developer.gnome.org/documentation/guidelines/accessibility.html), [Orca](https://orca.gnome.org/) | "via the AT-SPI D-Bus protocol" and "GTK implements the AT-SPI protocol for its own widgets" and "Orca works with applications and toolkits that support" | 2026-12-05 | 2027-12-05 |
| `a11y-appkit` | macOS: `NSAccessibilityProtocol` | [Apple](https://developer.apple.com/documentation/appkit/nsaccessibilityprotocol) | Checked by hand, as the page builds its text by script: “The complete list of properties and methods for accessible elements.” | 2026-12-05 | 2027-12-05 |
| `a11y-qt` | Qt uses each platform's API | [Qt](https://doc.qt.io/qt-6/accessible.html) | "Qt does use platform-specific APIs" and "custom widgets and controls can expose and enhance this data" | 2026-12-05 | 2027-12-05 |
| `a11y-win-contrast` | Windows contrast themes | [Learn](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/high-contrast-themes) | "map each resource to an appropriate dynamic SystemColor value" | 2026-12-05 | 2027-12-05 |
| `a11y-word-pdf` | Check, then save tagged | [Support](https://support.microsoft.com/en-us/office/create-accessible-pdfs-064625e0-56ea-4e16-ad71-3aa33bb4b7ed) | "add tags automatically when you save a file in PDF format" and "run the Accessibility Checker before you generate" | 2026-12-05 | 2027-06-05 |
| `a11y-pdfua` | PDF/UA-2; not enough alone | [PDF Association](https://pdfa.org/resource/iso-14289-pdfua/), [ISO](https://www.iso.org/standard/82278.html) | Checked by hand, as both sites refuse scripted reads: “ISO 14289-2:2024” and “does not necessarily ensure the accessibility” | 2026-12-05 | 2027-12-05 |

## Sources

| Source | Used for | License |
|---|---|---|
| W3C pages | Criteria, ARIA, tools | W3C document use rules (fact `web-w3c-license`): short quotes |
| ada.gov, Federal Register, section508.gov | US rules | US government works: short quotes |
| EUR-Lex; ETSI | The EAA; EN 301 549 | EU reuse with acknowledgment; ETSI copyright: short quotes |
| Microsoft Learn; Microsoft Support | UIA, themes; Word | CC BY 4.0; Microsoft terms: short quotes |
| axe-core; Accessibility Insights; WebAIM | Tools, survey | MPL-2.0; not stated; all rights reserved: short quotes |
| Apple; Qt; GNOME and Orca | Desktop APIs | Restricted; GFDL 1.3; not stated: short quotes |
| PDF Association; ISO | PDF/UA | Restricted: our own words, short quotes |
