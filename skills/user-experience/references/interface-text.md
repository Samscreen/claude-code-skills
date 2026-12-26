# Interface text

Read this for the words on the screen: capital letters per platform and per element, names for
buttons, menus and fields, OK and Yes, contractions, periods and ellipses, how short to be, the
text of an empty view, room for translation, and one wording for an app on several platforms.

What an error says is `error-responses`', hints, tooltips and help topics `user-help`'s, and a
dialog's buttons and their order `windows-and-dialogs`'. Prose in documents is `house-style`'s,
plurals and translation files `internationalization`'s.

## Rules

1. **Follow the platform's capitals, per element, by the table below.** They differ. Microsoft,
   Material and GOV.UK use sentence case for everything; Apple, GNOME and KDE capitalize the main
   words of buttons and menu items.
2. **On the web, use sentence case,** as Material, GOV.UK and IBM's Carbon do (facts
   `txt-material`, `txt-govuk-button`, `txt-carbon-case`).
3. **Name a button for what it does,** starting with a verb: "Export", "Delete Album" (facts
   `txt-gnome-button`, `txt-kde-wording`). One to three words.
4. **Keep "OK" for a message with nothing to decide** (fact `txt-apple-button`). Never "Yes" and
   "No": they mean nothing without the question.
5. **One thing, one name:** the menu item, the window it opens, the button and the success message
   share the word. "Transfer" never becomes "Move" halfway.
6. **Cut words, never meaning.** Three clear words beat one vague one. Put the word
   that tells items apart first.
7. **No period on a label, button or heading.** Full sentences in a dialog or an error take one,
   except on GNOME and Material (facts `txt-ms-period`, `txt-gnome-wording`, `txt-material`).
8. **End a command with an ellipsis when it needs more input before it acts:** "Save As…" (facts
   `txt-gnome-wording`, `txt-kde-wording`). GNOME leaves it off "Preferences"; a Mac button that
   opens another window takes one (fact `txt-apple-window`). Type it as one character.
9. **Use "you're" and "we'll" freely. Decide once on "don't" and "can't",** because the guides
   disagree, and never mix "can't" and "cannot" in one program (fact `txt-ms-contractions`).
10. **An empty view says why it's empty, then what to do,** below. Never say "none" while loading.
11. **Leave room for text half as long again,** and write whole sentences, never pieces joined in
    code (facts `txt-kde-wording`, `txt-gnome-wording`).

### Capitals, by platform

"Title" here means the platform's own headline style; each has its own list of small words.

| Element | Windows | macOS, iOS | GNOME | KDE | Material, GOV.UK |
|---|---|---|---|---|---|
| Button | Sentence | Title | Title | Title | Sentence |
| Menu item | Sentence | Title | Title | Title | Sentence |
| Tooltip | Sentence | Your choice | Title | Sentence | Sentence |
| Checkbox, radio button | Sentence | Your choice | Sentence | Sentence | Sentence |
| Field label | Sentence | Your choice | Sentence | Sentence | Sentence |
| Switch | Sentence | Your choice | Title | Title | Sentence |
| Heading, tab, view title | Sentence | Your choice | Title | Title | Sentence |
| Facts | `txt-ms-case` | `txt-apple-button`, `txt-apple-menu`, `txt-apple-choice` | `txt-gnome-case` | `txt-kde-case` | `txt-material`, `txt-govuk-button` |

"Your choice" is Apple's rule: pick one style per kind of element and keep it. An alert's title is
the exception, by whether it's a sentence (fact `txt-apple-button`). KDE's switch and heading rows
follow from its rule, which names what takes sentence case and gives title case to the rest.

### One app on several platforms

- **A web page, or a web view in a desktop window:** sentence case everywhere.
- **Native controls on one platform:** that platform's column.
- **One code base, native controls on several** (Qt, for one): keep the text in the resource files,
  with a second English text only for the buttons, menu items and tooltips that differ. If that's
  too much, take sentence case everywhere and accept that it looks foreign on macOS.
- **Never change case in code.** A function can't tell "Send to Mail" the app from "mail" the
  thing, and it breaks text in other languages, which have capital rules of their own.

### The text of an empty view

| Why it's empty | Say | Offer |
|---|---|---|
| Nothing made yet | "No projects yet", and what will show here | The button that makes the first |
| A filter or search found nothing | "No orders match these filters" | Clear the filters |
| Everything is done | "All caught up" | Nothing, or what's next |
| It couldn't load | "Couldn't load orders", and why | Try again |
| No permission | "You can't see this team's orders" | Who can give access |
| Still loading | Nothing about being empty | The loading state |

Three systems put the action in the view itself: Carbon, GNOME and NN/g's guidance (facts
`txt-carbon-empty`, `txt-gnome-empty`, `txt-nng-empty`). An empty table is replaced whole, headers
too, so a screen reader doesn't read out a table with nothing in it (fact `txt-carbon-empty`).

## Mistakes

- **Sentence case on a native Mac or GNOME button because "every guide says so".** Every web guide
  does.
- **Title Case Throughout A Web App,** or both styles in one toolbar.
- **ALL CAPITALS** for a heading or a button. Microsoft's guide rules it out.
- **"Yes", "No" and "Cancel" under "Do you want to cancel the upload?"** Use "Stop Upload" and
  "Keep Uploading".
- **"No records" for two seconds, then the records.** People believe it and leave.
- **"Create your first project!" when a filter is on.** They think their work is lost.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Two capital styles for one element | List every button, menu item and tooltip | `DRIFT` | The table's column |
| Another platform's capitals | A native build's buttons against its column | `GAP` | A text for that platform |
| Buttons that don't name the act | `OK`, `Yes`, `No`, `Submit` where something is decided | `GAP`; `BLOCKER` where it destroys | A verb, and the thing |
| "Empty" shown while loading | Slow the network; watch each list | `GAP` | The loading state until the answer |
| One text for every empty view | The same "No data" for new, filtered and failed | `GAP` | The table above |
| One act, two names | The menu item, the window's title, the message after | `DRIFT` | One word |
| Mixed contractions | `can't` and `cannot` in the resource files | `DRIFT` | One of them |
| Sentences joined in code | A label built with `+` or a format string's pieces | `GAP` | One whole text with placeholders |

## Why

### Why capitals follow the platform

- **The reason:** the system's own menus and dialogs sit beside yours. "Save as" next to macOS's
  "Save As" looks like a mistake.
- **What others do:** the split is real, not a slip. The web systems chose sentence case, and
  Apple calls title case more formal and sentence case more casual (fact `txt-apple-choice`).
  GNOME and KDE disagree with each other on tooltips.
- **What it costs:** two texts for some controls, and a check that they stay in step.
- **When to choose differently:** a company tool on one web page and one desktop window can pick
  sentence case and move on. Being the same everywhere matters more than being right on each.

### Contractions

- **The reason to use them:** Microsoft, Google and Material find them friendlier and quicker to
  read. Google says "don't" is safer than "do not", since a reader who is scanning can miss "not"
  (fact `txt-google-negative`).
- **The reason not to:** GOV.UK avoids negative ones, because some readers find them harder, or
  read the opposite (fact `txt-govuk-negative`). It keeps "you're" and "we'll".
- **How to choose:** neither page shows its study. For the public, or people reading a second
  language, follow GOV.UK. For a trained team, either is fine. On a warning, write "do not" in
  full, as Material advises for caution (fact `txt-material`).

### Empty views

- **The reason:** a blank panel leaves people asking whether it's finished, still loading or
  broken. NN/g calls a wrong "No records" while loading worse still (fact `txt-nng-empty`):
  people believe it and leave.
- **What it costs:** three or four texts per list, and code that knows which case it's in.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `txt-ms-case` | Microsoft: sentence case, buttons and checkboxes included | [Capitalization](https://learn.microsoft.com/en-us/style-guide/capitalization) | "Use sentence-style capitalization most of the time." and "the name of a button or checkbox" | 2026-12-26 | 2027-12-26 |
| `txt-ms-period` | Windows: periods on full sentences, none on buttons and labels | [Writing style](https://learn.microsoft.com/en-us/windows/apps/design/style/writing-style) | "Use periods to end full sentences in tooltips, error messages, and dialogs." and "Don't end text for buttons, radio buttons, labels, or checkboxes with a period." | 2026-12-26 | 2027-12-26 |
| `txt-ms-contractions` | Microsoft: contractions, never mixed with the long form | [Use contractions](https://learn.microsoft.com/en-us/style-guide/word-choice/use-contractions) | "Don't mix contractions and their spelled-out equivalents in UI text." | 2026-12-26 | 2027-12-26 |
| `txt-apple-button` | Apple: every button in title style, verbs preferred; an alert title that's a fragment too; "OK" only to inform | [Alerts](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/alerts.json) | "As with all button titles, use" and "and no ending punctuation." and "If the title is a sentence fragment, use title-style capitalization" and "Avoid using OK as the default button title unless the alert is purely informational." | 2026-12-26 | 2027-06-26 |
| `txt-apple-window` | Apple: an ellipsis on a button that opens a window | [Buttons](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/buttons.json) | "ellipsis to the title when a push button opens another window, view, or app" | 2026-12-26 | 2027-06-26 |
| `txt-apple-menu` | Apple: menu items in title style | [Menus](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/menus.json) | "To be consistent with platform experiences, use title-style capitalization." | 2026-12-26 | 2027-06-26 |
| `txt-apple-choice` | Apple: elsewhere, one style per kind of element | [Writing](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/writing.json) | "Choose a style for each UI element type and use it consistently throughout your app" and "Title case is generally considered formal, while sentence case is more casual." | 2026-12-26 | 2027-06-26 |
| `txt-gnome-case` | GNOME: title style ("header") for headings, buttons, switches, menu items, tooltips; sentence case for checkboxes, radio buttons, fields | [Writing style](https://developer.gnome.org/hig/guidelines/writing-style.html) | "such as button labels, switch labels, menu items and tooltips" and "labels for check boxes, radio buttons, sliders, text entry boxes, field labels" | 2026-12-26 | 2027-06-26 |
| `txt-gnome-wording` | GNOME: no period, even on a sentence; an ellipsis for more input; no sentence built from several controls | [Writing style](https://developer.gnome.org/hig/guidelines/writing-style.html) | "includes text that is written as a complete sentence" and "if further input or confirmation is required from the user" and "Avoid constructing sentences from text in several controls" | 2026-12-26 | 2027-12-26 |
| `txt-gnome-button` | GNOME: imperative verbs | [Buttons](https://developer.gnome.org/hig/patterns/controls/buttons.html) | "Button labels should use imperative verbs, using header capitalization" | 2026-12-26 | 2027-06-26 |
| `txt-gnome-empty` | GNOME: an empty view has a heading, guidance and often the action | [Placeholder pages](https://developer.gnome.org/hig/patterns/feedback/placeholders.html) | "All placeholders should include a heading which communicates the empty state" and "include controls for relevant actions" | 2026-12-26 | 2027-06-26 |
| `txt-kde-case` | KDE: sentence case for sentences, tooltips, placeholders, checkbox and field labels; title case for the rest | [Text and labels](https://develop.kde.org/hig/text_and_labels/) | "subtitle, tooltip, transient status message, or placeholder label" and "Otherwise, use title case." | 2026-12-26 | 2027-06-26 |
| `txt-kde-wording` | KDE: a verb first ("Yes" is its bad example), an ellipsis for more input, room for text 50% longer | [Text and labels](https://develop.kde.org/hig/text_and_labels/) | "beginning the label with an action verb" and "if it always requires additional user input before it completes" and "Leave enough room for strings to become 50% longer or more" | 2026-12-26 | 2027-06-26 |
| `txt-material` | Material 3 (Google): sentence case for all text; no period on a single sentence; "do not" for caution | [Style guide](https://m3.material.io/foundations/content-design/style-guide/grammar-and-punctuation) | Checked by hand, 2026-12-26: “Use sentence case for all product text.” and “Avoid using periods to end single sentences” | 2026-12-26 | 2027-06-26 |
| `txt-google-negative` | Google's documentation guide: "don't" is harder to misread | [Contractions](https://developers.google.com/style/contractions) | "It's easy for a reader to miss the word" and "In particular, we recommend using negation contractions" | 2026-12-26 | 2027-12-26 |
| `txt-govuk-button` | GOV.UK: buttons in sentence case, as all its text is | [Button](https://design-system.service.gov.uk/components/button/) | "Write button text in sentence case, describing the action it performs." | 2026-12-26 | 2027-06-26 |
| `txt-govuk-negative` | GOV.UK: no "can't" or "don't"; "you're" and "we'll" are fine | [Service Manual](https://www.gov.uk/service-manual/design/writing-for-user-interfaces) | "some users find them harder to read, or misread them as the opposite of what they say" and "Use simple contractions" | 2026-12-26 | 2027-12-26 |
| `txt-carbon-case` | Carbon: sentence case for headings and labels | [Content](https://carbondesignsystem.com/guidelines/content/action-labels/) | "Use sentence-style capitalization for headings, titles, labels, banners" | 2026-12-26 | 2027-06-26 |
| `txt-carbon-empty` | Carbon: the empty state replaces the element, and may hold the main action | [Empty states](https://carbondesignsystem.com/patterns/empty-states-pattern/) | "Empty states should replace the element that would ordinarily show" and "Basic empty state with primary action button" | 2026-12-26 | 2027-06-26 |
| `txt-nng-empty` | NN/g (2021-09-19): a blank view confuses, a false one harms, a link to the task helps | [Empty states](https://www.nngroup.com/articles/empty-state-interface-design/) | "Totally empty states cause confusion about how and whether the system is working." and "Inaccurate system-status messages for empty states are particularly harmful." and "Provide direct pathways" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn: Style Guide, Windows apps | Capitals, periods, contractions | Mostly CC BY 4.0: short quotes, attributed |
| Apple HIG; NN/g | Capitals, OK; empty views | All rights reserved: our words, short quotes |
| GNOME HIG | Capitals, ellipses, empty views | Not stated on the page: short quotes |
| KDE HIG | Capitals, verbs, room to grow | CC BY-SA 4.0: short quotes, attributed |
| Material 3 | Google's rules for interfaces | Not stated on the page: short quotes |
| Google developer documentation style guide | Contractions | CC BY 4.0: short quotes, attributed |
| GOV.UK Design System, style guide and Service Manual | Capitals, contractions | OGL v3.0, © Crown copyright |
| Carbon | Capitals, empty states | Apache-2.0: short quotes |
