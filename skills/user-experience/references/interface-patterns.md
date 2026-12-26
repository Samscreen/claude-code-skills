# Interface patterns

Read this for what a current interface is built from: each platform's design language and its
toolkit, at which version; stock components against custom ones; one list per subject; layouts
for narrow and wide windows; form validation and where errors go; loading, empty, failed and
offline states; showing a change before the server confirms it; and a value the program corrects.

Colors and charts are the `visual-design` skill's; a heuristic review `usability-review`'s;
windows and dialogs `windows-and-dialogs`'; settings `settings-and-options`'; tests
`gui-testing`'s; reports after release `feedback-loop`'s; terminal programs
`command-line-interfaces`'; many screens kept consistent `design-systems`'; labels and capitals
`interface-text`'s. Error wording and form markup are `error-responses`' and `html-coding`'s.

## Rules

1. **Build on the toolkit that implements the platform's design language, at a supported
   release** (the table below). Check its facts before starting: several fall due within months.
2. **Use the stock component before building one.** Stock widgets pick up the platform's changes:
   libadwaita's follow the system's reduced-motion setting (fact `ip-adw-gnome50`), and macOS's
   controls took new shapes by size (fact `ip-macos-controls`). A custom control gets none of
   that until someone ports it.
3. **One component per pattern, used on every screen,** as `design-systems` says. And one list per
   subject: after an operation, add columns, not a second table of the same items.
4. **Lay out by window width, not by device:** Material's five size classes (fact
   `ip-size-classes`), with one pane when narrow, two at expanded and large widths, and three
   considered at extra-large (fact `ip-m3-panes`). Windows has three: small to 640 effective
   pixels, medium to 1007, large from 1008 (fact `ip-ms-widths`).
5. **Keep a power-user program dense.** A wider window shows more, a narrower one moves panes
   behind a button, and neither drops an option. Never trade a useful option for a shorter
   screen (this skill's stance).
6. **Validate forms on the server, on submit, with errors beside their fields.** Turn off the
   browser's validation and always check on the server (facts `ip-govuk-html5`,
   `web-owasp-validation`). On submit, put a summary at the top and each message by its field
   (fact `ip-govuk-errors`), saying how to fix it (fact `eh-govuk`). Report every error in one
   pass: range checks run with parsing, in the person's words. Keep what they typed,
   and never change it unseen: a value the program corrects, such as one held to a limit, goes
   back into the field, with a message saying what changed.
7. **Fit the loading state to the wait and the area:** nothing under a second, a skeleton for a
   whole page, a spinner for one module (fact `ip-nng-skeleton`). Don't promise that a skeleton
   feels faster: NN/g says it does and Viget's test found the opposite (fact `ip-viget-skeleton`).
8. **Give every view that can be empty, fail or go offline a state of its own,** saying which it
   is and what to do next: "No scans yet. Insert a disc to start." Never say "none" while loading
   (fact `txt-nng-empty`), or when it failed: people think their work is lost (fact
   `ip-primer-loss`). Offline, keep what's loaded, show its age, and say what waits (our practice).
9. **Show a change before the server confirms it only where refusal is rare and harmless.** Keep
   the confirmed value as it is and lay the new one over it. If the server refuses, drop the layer
   and say what wasn't saved, with what they typed still there. React's `useOptimistic` does the
   layering; the message is yours to write (fact `ip-react-optimistic`).

### What each platform is built from

| Platform | Design language | Toolkit | Facts |
|---|---|---|---|
| Windows | Fluent | WinUI 3 in Windows App SDK 2.x; 1.x is out of support, and 2.0's servicing ends 2027-04-29 | `ip-wasdk` |
| Web, Microsoft's look | Fluent | Fluent UI React v9 | `ip-fluent-react` |
| Android | Material 3 | Jetpack Compose Material3, Expressive APIs only from 1.5.0; Material Views frozen | `ip-m3-versions`, `ip-m3-compose-first` |
| Apple | Human Interface Guidelines | SwiftUI, AppKit, UIKit | `ip-macos-controls` |
| GNOME | GNOME HIG | libadwaita 1.10 on GTK 4, whose stable series is 4.24 | `ip-gnome51`, `ip-gtk-stable`, `ip-adw-gnome50` |
| KDE | KDE HIG | Kirigami, in KDE Frameworks 6, released monthly | `ip-kf6` |

## Mistakes

- **Calling Material 3 Expressive APIs on Compose Material3 1.4.0,** where they aren't (fact
  `ip-m3-versions`), or starting new Android screens in Views (fact `ip-m3-compose-first`).
- **A hand-drawn sidebar on GNOME** where libadwaita has one (fact `ip-adw-gnome50`). It misses
  reduced motion and the next restyle.
- **Saving 100 when the field still shows 500,** or dropping a value that failed to parse.
- **One layer of errors per save,** the next shown only after the first is fixed.
- **A row that shows "Shipped", then slips back without a word** when the server says no.

## Audit

Severity uses the standard's status words.

| Check | Look for | Severity | Fix |
|---|---|---|---|
| Toolkit out of support, or within six months of it | Windows App SDK 1.x; 2.0 | `BLOCKER`; `DRIFT` | The current 2.x line |
| Custom control where a stock one exists | Hand-drawn sidebars, buttons, switches | `GAP` | The stock widget |
| Layout by device | "tablet" or "phone" checks, not window width | `GAP` | Size classes |
| Options lost at narrow widths | Resize; count the reachable options | `GAP` | Panes behind a button; every option kept |
| Browser validation on | Forms without `novalidate` | `GAP` | Turn it off; use the error components |
| Client-only validation | A handler trusting the form's checks | `BLOCKER` | Validate on the server |
| Errors in one place, or one layer, only | Submit with every field wrong; count the messages | `GAP` | All of them at once: a summary, and each by its field |
| One subject, two lists | The same items in two tables | `GAP` | One list, with columns added |
| Input changed unseen | A handler that clamps, rounds or drops a value and doesn't show it | `GAP` | Write it back and say so |
| An indicator for every load | Spinners on fast loads; skeletons for one module | `GAP` | Rule 7 |
| Blank empty, failed or offline views | No data; the network off | `GAP` | A state saying which, and what to do |
| A refused change that vanishes | Make the server refuse one; watch the screen | `BLOCKER` | Rule 9 |
| Layout and states at each width | Code alone can't show them | `UNVERIFIABLE-HERE` | Run the program at each width |

## Why

### Toolkit and version

- **The reason:** the toolkit carries the platform's look, input and accessibility, and an
  unsupported release gets no fixes. Windows App SDK ships a major at most every six months,
  each serviced for a fixed term (fact `ip-wasdk`).
- **What it costs:** a move every year or so, and a toolkit per platform.
- **When to choose differently:** one codebase for several platforms, such as Qt or a web view.

### Stock components

- **The reason:** a redesign or a new system setting reaches stock widgets with the toolkit
  (facts `ip-adw-gnome50`, `ip-macos-controls`). Two tables of the same items, with different
  status words, confused an end-user review (lesson L73).
- **What it costs:** a stock widget limits a screen.
- **When to choose differently:** a control the toolkit lacks, such as a waveform: build it from
  the toolkit's parts.

### Width and density

- **The reason:** one desktop window can be any width, and Apple kept small controls on macOS for
  dense layouts (fact `ip-macos-controls`).
- **What it costs:** testing each class.
- **When to choose differently:** a touch-first program needs larger targets, with every option
  still reachable.

### Forms

- **The reason:** browser messages can't match the rest, and client checks can be bypassed (fact
  `web-owasp-validation`). Errors shown as someone tabs away interrupt an unfinished answer
  (fact `ip-govuk-errors`), and one layer of errors per save costs a round trip per layer
  (lesson L62). A value changed out of sight leaves the screen and the record disagreeing; the
  first heuristic asks that nothing with consequences go unannounced (fact
  `uxr-h1-consequences`).
- **The evidence the other way:** in a 2009 industry test, 22 people on a sign-up form did better
  with checks on leaving a field than on submit only, and worse with checks while typing (fact
  `ip-inline-2009`). It's small and old.
- **What it costs:** a round trip before a mistake shows.
- **When to choose differently:** check live where a limit can't be guessed, such as a character
  count or a free user name, after the field is left.

### Loading and unconfirmed states

- **The reason:** NN/g's claim and Viget's test of 136 people disagree (rule 7), so choose by fit:
  a skeleton keeps a page's shape, a spinner an area.
- **What it costs:** a skeleton is a second layout to keep in step with the real one, and a
  change shown early needs its refusal written and tried.
- **When to choose differently:** for long work, `progress-and-notifications` has the bar, the
  count and the way out.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ip-wasdk` | Windows App SDK: stable 2.7.2 (2026-12-08); 2.0 serviced to 2027-04-29; 1.8's ended 2026-09-24; 1.7 out of support; a major at most every six months | [Release channels](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-channels) | "2.7.2 Released: 12/08/2026" and "04/29/2027" and "09/24/2026" and "Out of Support" and "Major releases no more than every six months" | 2026-12-24 | 2027-03-24 |
| `ip-fluent-react` | Fluent UI React v9: 9.75.3 (2026-11-24), MIT | [npm](https://registry.npmjs.org/@fluentui/react-components) | "\"latest\":\"9.75.3\"" | 2026-12-24 | 2027-03-24 |
| `ip-m3-versions` | Compose Material3: stable 1.5.0 (2026-11-18), with most Expressive APIs; 1.4.0 has none | [Compose Material3 releases](https://developer.android.com/jetpack/androidx/releases/compose-material3) | "Version 1.5.0 Nov 18 2026" and "Graduated the Expressive theming" and "have been removed, please switch to 1.5.0-alpha" | 2026-12-24 | 2027-03-24 |
| `ip-m3-compose-first` | Material Views is in maintenance mode, with no more feature releases planned | [MDC-Android](https://raw.githubusercontent.com/material-components/material-components-android/master/README.md) | "is now in maintenance mode" and "There are no more planned feature releases for Views" | 2026-12-24 | 2027-03-24 |
| `ip-size-classes` | Five width classes; large and extra-large (from 1600dp) added for desktops | [Window size classes](https://developer.android.com/develop/ui/views/layout/use-window-size-classes) | "large and extra-large breakpoints have been added to better target desktop and connected displays." and "width ≥ 1600dp" | 2026-11-16 | 2027-05-16 |
| `ip-ms-widths` | Windows: three widths, by the app's window | [Breakpoints](https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design) | "Small (smaller than 640px)" and "Medium (641px to 1007px)" and "Large (1008px and larger)" | 2026-12-26 | 2027-06-26 |
| `ip-m3-panes` | Two panes at expanded and large; three considered at extra-large | [M3 breakpoints](https://m3.material.io/foundations/layout/breakpoints) | "Expanded and large breakpoints: Two panes are recommended" and "Extra-large breakpoints: Consider using three panes" | 2026-11-16 | 2027-05-16 |
| `ip-macos-controls` | macOS keeps small rounded controls for dense layouts | [WWDC25 session 356](https://developer.apple.com/videos/play/wwdc2025/356/) | "Mini, Small, and Medium controls will continue using rounded rectangles" and "compact, high-density layouts" | 2026-11-16 | 2027-05-16 |
| `ip-gnome51` | GNOME 51 (2026-09) names GTK 4.23 and libadwaita 1.10 | [GNOME 51](https://release.gnome.org/51/developers/index.html) | "GNOME 51 includes GTK 4.23 and Libadwaita 1.10." | 2026-11-16 | 2027-02-16 |
| `ip-gtk-stable` | GTK's stable release is 4.24.2 (2026-11-23) | [download.gnome.org](https://download.gnome.org/sources/gtk/4.24/) | "LATEST-IS-4.24.2" | 2026-12-24 | 2027-03-24 |
| `ip-adw-gnome50` | libadwaita 1.9: a sidebar replacing GtkStackSidebar; widgets follow reduced motion | [GNOME 50](https://release.gnome.org/50/developers/) | "This replaces the existing GtkStackSidebar." and "automatically support the new system-wide reduced motion preference." | 2026-11-16 | 2027-05-16 |
| `ip-kf6` | KDE Frameworks, Kirigami among them, 6.33.0 (2026-12-11), monthly | [KDE Frameworks 6.33.0](https://kde.org/announcements/frameworks/6/6.33.0/) | "KDE today announces the release of KDE Frameworks 6.33.0." and "a series of monthly releases" | 2026-12-24 | 2027-03-24 |
| `ip-govuk-html5` | GOV.UK: HTML5 validation off, as its messages can't match; server checks always | [GOV.UK validation](https://design-system.service.gov.uk/patterns/validation/) | "Turn off HTML5 validation." and "cannot be made consistent with the GOV.UK Design System" and "You’ll always need to carry out server side validation" | 2026-11-16 | 2027-05-16 |
| `ip-govuk-errors` | GOV.UK: on submit, a focused summary at the top and a message by each field | [GOV.UK validation](https://design-system.service.gov.uk/patterns/validation/) | "Do not validate when the user moves away from a field." and "move keyboard focus to it" and "show Error message components next to fields with errors" | 2026-11-16 | 2027-05-16 |
| `ip-inline-2009` | Luke Wroblewski and Etre, 2009-09-01: 22 people, six versions of a form | [A List Apart](https://alistapart.com/article/inline-validation-in-web-forms/) | "a 22% increase in success rates" and "validating inputs prematurely can be harmful" | 2026-12-26 | 2027-12-26 |
| `ip-nng-skeleton` | NN/g: no indicator under one second; skeletons for full pages, said to feel faster; spinners for a module | [Skeleton screens](https://www.nngroup.com/articles/skeleton-screens/) | "If a page takes less than 1 second to load, skeleton screens or spinners aren’t necessary" and "reduces the perceived loading time." and "Spinners are typically best used on a single module" | 2026-11-16 | 2027-05-16 |
| `ip-viget-skeleton` | Viget (2017-10-19), 136 people: the skeleton did worst | [Viget](https://www.viget.com/articles/a-bone-to-pick-with-skeleton-screens) | "the skeleton screen performed the worst by all metrics." | 2026-11-16 | 2027-05-16 |
| `ip-primer-loss` | Primer: a failed list isn't an empty one | [Degraded experiences](https://primer.style/product/ui-patterns/degraded-experiences/) | "We don't want users to think they've suffered data loss." | 2026-12-26 | 2027-12-26 |
| `ip-react-optimistic` | React: the layer shows only while the action runs; a failure shows the old value | [useOptimistic](https://react.dev/reference/react/useOptimistic) | "You can catch the error to show a message to the user." | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn; Android Developers and m3.material.io; GNOME release notes and downloads; KDE announcements | Toolkits, versions, support, size classes, panes | Not checked: facts in our own words, short quotes |
| Apple's design pages and WWDC sessions; NN/g; Viget; A List Apart | macOS controls, loading states, the 2009 test | Not stated: facts in our own words, short quotes |
| Primer; React docs | Failed lists; optimistic changes | MIT; CC BY 4.0: short quotes |
| [npm registry](https://registry.npmjs.org/@fluentui/react-components) | Fluent UI React's version | The package is MIT; registry data quoted |
| [GOV.UK Design System](https://design-system.service.gov.uk/patterns/validation/) | Validation and error placement | OGL v3.0, © Crown copyright: quote with attribution |
