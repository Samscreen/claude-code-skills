# User help

Read this for help that makes a program easy to learn: hints, placeholders, tooltips, info
buttons, links from an error to its topic, first-run tours, empty states that teach, help
topics, F1 and Help menus, help that matches the release, and measuring it.

Forms are `forms`', and a state for every empty view `interface-patterns`'; error wording, `coding`'s
`error-responses`; `--help` and man pages, `command-line-interfaces`'; a docs site, `house-style`'s
`documentation`; telling users what changed, `release-notes`'; tests with people, `testing-with-people`'s.

## Rules

1. **The interface explains itself first;** help is the second line (facts `uh-win7-help`,
   `uh-govuk-explain`). **A label that needs a tooltip is the wrong label:** rename it, then add
   help only for what no label can say.
2. **Help belongs at the point of need,** in the smallest form that serves:

   | Who needs it | Form |
   |---|---|
   | Most people, at this field | Hint text under the label: one short sentence, no links (fact `uh-govuk-hint`) |
   | Some people, at this field | An info button opening a popover (fact `uh-fluent-infolabel`) |
   | Anyone, for one control | A tooltip, by rule 4 |
   | Anyone, for a task | A help topic, linked from the screen or the error, by rule 5 |

3. **A placeholder is never a label, a hint or an example** (facts `uh-govuk-placeholder`,
   `web-placeholder`). Labels or instructions for input are WCAG level A (fact `uh-wcag-input`).
4. **A tooltip adds, never carries:** nothing essential, no repeat of visible text, no controls
   (facts `uh-ms-tooltip`, `uh-gnome-tooltips`). It opens on keyboard focus as well as hover
   (fact `uh-kde-tooltip`), stays while the pointer moves onto it, and closes by Esc (fact
   `uh-wcag-hover`). Apple caps it at 60 to 75 characters (fact `uh-apple-help`). Never the web's
   `title` attribute (fact `uh-mdn-title`). For touch or longer text, an info button.
5. **Every error says what to do next, and links to help when the fix isn't obvious** (fact
   `eh-govuk`): to the one topic for that error, never the help's home or a bare "Learn more"
   (fact `uh-win7-links`). Each topic keeps a stable ID that the program cites.
6. **Teach in context, not with a tour** (fact `uh-nng-pull`). A first-run tour only for
   mandatory setup, or optional, shown once and reachable from Help (facts
   `uh-apple-onboarding`, `uh-kde-firstrun`). Tips come one at a time, spaced out, never
   critical (fact `uh-ms-teaching`). An empty view says what goes there, with the action that
   fills it (fact `uh-kde-firstrun`); offer sample data where a first try on real data is risky.
7. **Write help by task, in the users' words, and make it searchable** (facts `uh-nng-h10`,
   `uh-win7-links`), sorted into the four Diátaxis kinds (fact `docs-diataxis`). Don't explain
   standard controls (fact `uh-apple-help`).
8. **Help ships with the release and matches it.** Build it from the same commit, version it
   with the program, and open the topic for the installed version (fact `uh-rtd-versions`).
   Regenerate screenshots from the build, translate help with the interface, and bundle it
   where the program may run offline.
9. **Use the platform's entry points,** with help in the same place on every screen (fact
   `uh-wcag-consistent`):

   | Platform | Entry points | Facts |
   |---|---|---|
   | Windows | A Help menu with a menu bar; F1 optional, for complex programs | `uh-win7-help` |
   | macOS | The Help menu, searchable when help is a Help Book | `uh-apple-helpmenu` |
   | GNOME | F1 and the primary menu's Help, opening Yelp | `uh-gnome-help`, `uh-linux-help` |
   | KDE | The Help menu, opening KDE's Help Center | `uh-kde-helpcenter` |
   | Web | A Help link in one place on every page | `uh-wcag-consistent` |
   | Command line | `--help`, naming the full help | `cl-gnu-options` |

10. **Measure help, and fix the interface first:** searches with no results, tickets by topic,
    task tests. A topic read often names a screen to fix. Our practice.

## Mistakes

- **"Learn more" opening the help's home page** from an error. Link the topic.
- **A placeholder showing a date's format,** gone at the first digit typed.
- **A tooltip repeating its button's text,** or holding a unit shown nowhere else.
- **A tour of five cards after every update,** each promoting a feature.
- **Screenshots two releases old,** showing a renamed menu; **online help for the newest
  version only,** read by people on an older one.
- **An agent's help explaining a checkbox,** or a topic per feature, not per task.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Fields with no label | A placeholder or tooltip as the only label | `BLOCKER` | A visible label, a hint below |
| Essential text on hover | Units, limits or warnings only in tooltips | `GAP` | Put it on screen |
| Tooltips by keyboard | Focus each icon button; press Esc; hover onto the tip | `GAP` per failure | Focus trigger, Esc, hoverable |
| Errors with no way on | No next step, or a link to the help's home | `GAP` | The step, and the topic |
| Help links resolve | Each topic ID the program cites, in the built help | `DRIFT` per broken link | Test them in CI |
| A first-run tour | On every launch, unskippable, or absent from Help | `GAP` | Optional, once, reachable |
| Empty views | Blank, with no words or action | `GAP` | What goes there, and how |
| Help's version | Built apart from the program; one version for all | `DRIFT` | Build and version together |
| Screenshots | Older than their screens | `DRIFT` | Regenerate from the build |
| Entry points | F1, the Help menu, the web's help link | `GAP` where missing | By rule 9 |
| Offline, language | Help with the network off; in the interface's language | `GAP` | Bundle; translate |
| Whether help helps | Code can't show it | `UNVERIFIABLE-HERE` | Task tests; failed searches |

## Why

### The interface first

- **The reason:** Microsoft makes the UI the primary help and Help secondary (fact
  `uh-win7-help`); GOV.UK reads a need to explain the interface as a fault (fact
  `uh-govuk-explain`); Apple says long tooltip text calls for a simpler design (fact
  `uh-apple-help`).
- **What it costs:** renaming retrains users. **Choose differently** for terms of art: keep
  them, with a hint.

### The point of need, and tooltips

- **The reason:** help is best in context, at the moment it's needed (fact `uh-nng-h10`), and WCAG
  2.2 has context-sensitive help at level AAA (fact `uh-wcag-input`). Tooltips aren't always
  reachable, on touch among others (fact `uh-gnome-tooltips`), `title` fails keyboard and
  screen-reader users (fact `uh-mdn-title`), and hover content must be dismissible, hoverable and
  persistent (fact `uh-wcag-hover`).
- **What others do:** Material's rich tooltips may hold a link and buttons (fact
  `uh-compose-tooltip`); Microsoft bars controls in one (fact `uh-ms-tooltip`). Follow the
  platform; on the desktop and the web, put controls in a popover.
- **What it costs:** every hint is text to keep true and translate.

### Errors that link to help

- **The reason:** Microsoft found people ignore "Learn more" and generic Help buttons, and
  linked to topics instead (fact `uh-win7-links`).
- **What it costs:** topic IDs become an interface between program and help, needing a test.

### Onboarding

- **The reason:** tutorials interrupt, don't improve performance and are forgotten, where help
  shown on a signal of need works (fact `uh-nng-pull`). Apple and KDE keep tours optional
  (facts `uh-apple-onboarding`, `uh-kde-firstrun`).
- **What it costs:** rules for when each tip shows, and a record of those seen.
- **When to choose differently:** mandatory setup, such as pairing a device, runs first.

### Versioned help, and measuring

- **The reason:** help for another version shows screens people don't have (fact
  `uh-rtd-versions`). Failed searches name missing topics; no primary source sets a target.
- **What it costs:** a docs build per release, scripted screenshots, and search logs free of
  personal data, by `feedback-loop`.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `uh-wcag-input` | WCAG 2.2: 3.3.2 (A); 3.3.5 Help (AAA) | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "Labels or instructions are provided" and "Context-sensitive help is available." | 2026-12-05 | 2027-12-05 |
| `uh-wcag-consistent` | WCAG 2.2: 3.2.6 Consistent Help (A) | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "they occur in the same order relative to other page content" | 2026-12-05 | 2027-12-05 |
| `uh-wcag-hover` | WCAG 2.2: 1.4.13 (AA), hover or focus content | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "without the additional content disappearing" | 2026-12-05 | 2027-12-05 |
| `uh-govuk-explain` | GOV.UK: explaining the interface is a fault | [Service Manual](https://www.gov.uk/service-manual/design/writing-for-user-interfaces) | "that’s a sign something has gone wrong." | 2026-12-05 | 2027-06-05 |
| `uh-govuk-hint` | GOV.UK: short hints, no links | [Text input](https://design-system.service.gov.uk/components/text-input/) | "Keep hint text to a single short sentence" and "Do not use links in hint text." | 2026-12-05 | 2027-06-05 |
| `uh-govuk-placeholder` | GOV.UK: no placeholder for labels, hints or examples | [Text input](https://design-system.service.gov.uk/components/text-input/) | "Do not use placeholder text in place of a label, or for hints or examples" | 2026-12-05 | 2027-06-05 |
| `uh-ms-tooltip` | Windows: tooltips supplemental, no controls | [Tooltips](https://learn.microsoft.com/en-us/windows/apps/design/controls/tooltips) | "If it is essential, put it directly in the UI" and "Don't put interactive controls inside" | 2026-12-05 | 2027-06-05 |
| `uh-ms-teaching` | Windows: teaching tips not critical, not frequent | [Teaching tip](https://learn.microsoft.com/en-us/windows/apps/design/controls/dialogs-and-flyouts/teaching-tip) | "Try to avoid showing teaching tips too often." | 2026-12-05 | 2027-06-05 |
| `uh-fluent-infolabel` | Fluent 2: an info button's popover holds nothing critical | [Info label](https://fluent2.microsoft.design/components/web/react/core/infolabel/usage) | "Don’t use the info button for critical information" | 2026-12-05 | 2027-03-05 |
| `uh-win7-help` | Microsoft's Windows 7 guide: help secondary; F1 optional | [Help](https://learn.microsoft.com/en-us/windows/win32/uxguide/winenv-help) | "This design guide was created for Windows 7" and "Use Help as a secondary mechanism" and "F1 Help is optional." | 2026-12-05 | 2027-06-05 |
| `uh-win7-links` | The same: users ignore "Learn more"; link the topic; topics by task | [Help](https://learn.microsoft.com/en-us/windows/win32/uxguide/winenv-help) | "users tend to ignore them" and "Use links to specific Help topics instead." and "task-based rather than feature-focused" | 2026-12-05 | 2027-06-05 |
| `uh-apple-onboarding` | Apple: onboarding optional; a skipped tutorial not shown again | [Onboarding](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/onboarding.json) | "fast, fun, and optional" and "don’t present it again on subsequent launches" | 2026-12-05 | 2027-06-05 |
| `uh-apple-help` | Apple: short tooltips; no help on standard components | [Offering help](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/offering-help.json) | "60 to 75 characters" and "consider simplifying your interface design" and "explaining how standard components or patterns work" | 2026-12-05 | 2027-06-05 |
| `uh-apple-helpmenu` | macOS searches Help Book help from the Help menu | [The menu bar](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/the-menu-bar.json) | "includes a search field at the top of the Help menu." | 2026-12-05 | 2027-06-05 |
| `uh-gnome-help` | GNOME: F1 and the menu's Help open the Help app | [Keyboard](https://developer.gnome.org/hig/reference/keyboard.html), [Menus](https://developer.gnome.org/hig/patterns/controls/menus.html) | "Opens the help app on the page for the app." and "user documentation in the Help app." | 2026-12-05 | 2027-06-05 |
| `uh-gnome-tooltips` | GNOME: nothing essential in tooltips | [Tooltips](https://developer.gnome.org/hig/patterns/feedback/tooltips.html) | "Don’t rely on tooltips to communicate essential information." and "aren’t always accessible" | 2026-12-05 | 2027-06-05 |
| `uh-linux-help` | Yelp, GNOME's Help app, reads Mallard | [Yelp](https://apps.gnome.org/Yelp/) | "It is the default Mallard viewer" | 2026-12-05 | 2027-06-05 |
| `uh-kde-helpcenter` | KDE's Help Center holds every KDE app's docs | [Help Center](https://apps.kde.org/khelpcenter/) | "search and read the documentation for all your KDE applications" | 2026-12-05 | 2027-06-05 |
| `uh-kde-tooltip` | KDE: tooltips on focus too | [Text and labels](https://develop.kde.org/hig/text_and_labels/) | "Set the tooltip to appear on visualFocus as well as hover" | 2026-12-05 | 2027-06-05 |
| `uh-kde-firstrun` | KDE: first-run wizards rare; empty views explain | [Simple by default](https://develop.kde.org/hig/simple_by_default/) | "Only use a first-run wizard in a complex app" and "Include an icon, explanation text" | 2026-12-05 | 2027-06-05 |
| `uh-mdn-title` | MDN: the `title` attribute fails many users | [title](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/title) | "Use of the title attribute is highly problematic for" | 2026-12-05 | 2027-06-05 |
| `uh-compose-tooltip` | Material: rich tooltips may hold a link and buttons | [Compose tooltip](https://developer.android.com/develop/ui/compose/components/tooltip) | "Rich tooltips can include an optional title, link, and buttons." | 2026-12-05 | 2027-03-05 |
| `uh-nng-h10` | NN/g heuristic 10: help searchable, by task, in context | [10 heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | "easy to search and focused on the user's task" and "present the documentation in context" | 2026-12-05 | 2027-06-05 |
| `uh-nng-pull` | NN/g (2023-02-12): tutorials fail; help pulled by a need works | [Tutorials vs. contextual help](https://www.nngroup.com/articles/onboarding-tutorials/) | "don’t necessarily improve task performance, and are quickly forgotten." | 2026-12-05 | 2027-06-05 |
| `uh-rtd-versions` | Read the Docs publishes docs per version | [Versions](https://docs.readthedocs.com/platform/stable/versions.html) | "the exact documentation for the specific version of the project they are using" | 2026-12-05 | 2027-06-05 |

## Sources

| Source | Used for | License |
|---|---|---|
| WCAG 2.2 | Labels, help, hover content | W3C document license (fact `web-w3c-license`): short quotes |
| GOV.UK Design System, Service Manual | Hints, placeholders, explaining | OGL v3.0, © Crown copyright |
| Microsoft Learn | Tooltips, tips, help links, F1 | Mostly CC BY 4.0: short quotes |
| Fluent 2, Apple HIG, NN/g, Read the Docs | Info buttons, onboarding, help, versions | Restricted or not stated: our words, short quotes |
| GNOME HIG, Yelp | F1, menus, tooltips | Not stated: brief quotes |
| KDE HIG, KDE apps | Tooltips, first run, empty views | CC BY-SA 4.0: brief quotes, attributed |
| MDN; Android Developers | `title`; Material tooltips | CC BY-SA 2.5; CC BY 2.5: short quotes |
| This repository's practice | Topic IDs, sample data, screenshots, measuring | Our own words |
