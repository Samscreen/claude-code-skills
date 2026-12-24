# Internationalization

Read this for text in any script, text length and cutting, sorting and matching by language,
names and addresses, numbers, dates and currencies in a user's format, time zones and future
appointments, translated messages and plurals, right-to-left layouts, and choosing an
internationalization library.

Untrusted text, look-alikes and which form to compare are `input-handling`'s. Python's
own time zone calls are `python-coding`'s; CSS and HTML beyond direction are `css-coding`'s and
`html-coding`'s. Reading order and language tags for screen readers are `accessibility`'s.

## Rules

1. **UTF-8 everywhere, and said so** at each file, connection, table and header.
2. **Never write a format by hand.** Dates, numbers, currencies, plurals, sorting and word breaks
   come from CLDR data, through the platform's library (fact `i18-cldr`).
3. **Store the value, format at the edge.** A number, an ISO 8601 date and an ISO 4217 code go in
   the database; `1.234,56 €` never does.
4. **Compare machine text without a culture, and people's text with theirs.** A key, a path or a
   protocol word is ordinal; a list a person reads is sorted by their locale (fact
   `i18-net-ordinal`).
5. **Store what happened in UTC, and what's planned as local time plus a named zone.** Zone rules
   change after you save (facts `i18-tz-2026b`, `i18-pg-timestamptz`).
6. **Translate whole sentences, with named placeholders.** Never join pieces, and let the library
   pick the plural (facts `i18-composite`, `i18-plurals`).
7. **Isolate every inserted value's direction,** and lay out with logical properties (facts
   `i18-bidi`, `i18-logical`).
8. **Language, region, time zone and currency are four settings.** Guess them once from the
   browser, and let the user change each.
9. **Test with a pseudo-locale, a right-to-left locale and one with other digits or plurals**
   before translating.

### Text and its length

"Length" has four answers: bytes, code units, code points and what a reader calls a character, a
grapheme cluster (fact `i18-grapheme`). A family-of-three emoji is one grapheme, five code points and
eight UTF-16 units. Say which one a limit means, and never cut inside a grapheme:

```javascript
const segmenter = new Intl.Segmenter("en", { granularity: "grapheme" });

/** Cut to at most `max` characters as a reader counts them. */
function cut(text, max) {
  const parts = Array.from(segmenter.segment(text), (part) => part.segment);
  return parts.length <= max ? text : `${parts.slice(0, max - 1).join("")}…`;
}

const family = "\u{1F468}\u200D\u{1F469}\u200D\u{1F467}";
console.log(family.length, cut(`${family} trip`, 4)); // 8, and three graphemes with an ellipsis
```

- **A database column has its own unit:** bytes in one engine, UTF-16 units in another. Check both
  limits, and refuse with a message; don't cut in silence.
- **Normalization:** compare keys and identifiers in one form, and keep prose as typed. W3C's
  matching rules for new formats don't normalize at all (fact `i18-w3c-norm`). Never apply NFKC to
  general text: it changes meaning (fact `i18-nfkc`).
- **Case:** use case folding to match and a locale to display. Turkish `i` uppercases to `İ`, so
  `"file".ToUpper()` isn't `FILE` there. German `ß` folds to `ss` (fact `i18-casefold`).

### Names, addresses and phone numbers

One field for the full name, and another for what to call the person. Require neither a surname,
nor two letters, nor Latin script. Ask for the country first: it
decides the address. Keep a phone number as text, in E.164 form with its `+`.

### Time

| Kind of value | Store | Example |
|---|---|---|
| It happened | An instant in UTC | A log line, a payment |
| It's planned, for people | Local date and time, and an IANA zone name | A shift: nine in the morning, `America/Winnipeg` |
| A day | A date, with no time or zone | A birthday, a due date |
| A time of day that repeats | Local time, zone and rule | A Monday meeting |

- **An offset isn't a zone.** `-05:00` doesn't say what next July's offset will be. RFC 9557 writes
  both: `2027-07-01T09:00-05:00[America/Winnipeg]` (fact `i18-rfc9557`).
- **PostgreSQL's `timestamptz` forgets the zone** (fact `i18-pg-timestamptz`). Add a column.
- **Zone data is a dependency, and 2026 proved it.** British Columbia, the Northwest Territories and
  Manitoba stopped changing clocks (facts `i18-tz-2026b`, `i18-tz-2026d`, `i18-tz-2026e`); 2026f is
  newest (fact `i18-tz-2026f`). Update the operating system, the runtime, `tzdata` packages, ICU
  and phones: each may hold its own copy.
- **At a clock change, one hour repeats and one is missing.** Decide which of the two you mean, and
  what a time that never happens becomes.
- **JavaScript:** `Temporal` has the right types. Node.js 26, Chrome 144, Firefox 139 and Safari
  27.3 ship it (facts `i18-temporal-node`, `i18-temporal-bcd`). Use a polyfill for older ones,
  and `Date` only for an instant.

### Messages and plurals

English has two plural forms; others have one, or up to six: `zero`, `one`, `two`, `few`, `many`,
`other` (fact `i18-plurals`). `count === 1 ? "item" : "items"` is wrong in most of them.

- **Give translators the sentence and its context.** A label used in two places needs two keys: one
  English word can be two elsewhere.
- **MessageFormat 2 is stable in CLDR,** with three stable functions: `:string`, `:number` and
  `:integer` (fact `i18-mf2`). Dates and currencies in it are still drafts, so pin the library.
- **Libraries:** `Intl` in JavaScript comes first. For messages, FormatJS (fact `i18-formatjs`),
  Fluent (fact `i18-fluent`) or `messageformat` (fact `i18-messageformat`). Python: Babel (fact
  `i18-babel`), or PyICU for sorting. .NET: `CultureInfo` over ICU.
- **Expect longer text,** and let it wrap.

### Direction

- `<html lang="ar" dir="rtl">` sets the page. `dir="auto"` on the tag around an inserted value, or
  `<bdi>`, keeps a name from reordering its neighbors (fact `i18-bidi`).
- `margin-inline-start`, not `margin-left` (fact `i18-logical`). Mirror arrows that mean "next";
  don't mirror logos, media controls, clocks or numbers.
- In plain text, wrap the value in U+2068 and U+2069 (fact `i18-bidi-plain`). Reject stray
  direction controls in names and code.

## Mistakes

- **"Store everything in UTC."** Right for the past. A Vancouver meeting next January, saved in
  UTC before the rules changed, is an hour off.
- **A three-letter zone.** `CST` is Central in America, China or Cuba. Use `America/Chicago`.
- **`s.length`, `s[:20]` or `VARCHAR(20)` as a count of characters.**
- **Parsing `1,234` without asking whose comma.** It's a thousand and more in the US and about one
  in Germany. Parse with the locale that made it, and echo it back.
- **A flag for a language.** Write the language's own name: Español.
- **Snapshot tests of formatted dates.** CLDR changes twice a year (fact `i18-cldr`), spaces
  included. Test parts, or pin the data.
- **"Permanent standard time" for Canada's changes.** British Columbia stays at its summer -07.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Encoding left to the platform | `open()` before Python 3.15, or a connection, with no encoding | `DRIFT` | Name UTF-8 (fact `i18-py315`) |
| Future events in UTC only | A schedule table with one timestamp and no zone | `BLOCKER` where people act on it | Local time and zone name (rule 5) |
| Zone data out of date | An image, runtime or `tzdata` before 2026e | `BLOCKER` for Canadian users, else `DRIFT` | Update; recompute stored offsets |
| Hand-written formats | `strftime` or string joins in a user's view | `DRIFT` | The library's locale format (rule 2) |
| Joined sentences | `"You have " + n + " items"` | `GAP` once translated | One message, with a plural (rule 6) |
| Culture in machine text | `ToLower()`, `Compare` or sorting keys by culture | `DRIFT` | Ordinal or invariant (rule 4) |
| Text cut mid-character | Slices, or a database cut | `GAP` | Cut by grapheme |
| No test beyond English | One locale in the test run | `GAP` | Rule 9's three |
| Translation before a need | Message files, one language, none planned | `OVER` | Rules 1 to 5 only |

## Why

### Formats and comparison from the library

- **The reason:** CLDR covers hundreds of locales and changes twice a year (fact `i18-cldr`).
  Culture-aware calls on machine text break elsewhere: Microsoft says to pass ordinal for text
  that isn't language (fact `i18-net-ordinal`).
- **What it costs:** output shifts with the data's version.
- **When to choose differently:** a file or protocol with one fixed format.

### Local time and a zone for plans

- **The reason:** people agree on a wall clock. When the rules move, the instant moves, and only
  the stored zone tells you. W3C asks for the zone, "and not merely the local time offset"
  (fact `i18-w3c-tz`).
- **What it costs:** a second column, a recomputed instant for sorting and alarms.
- **When to choose differently:** events tied to an instant everywhere, such as a launch.

### Whole sentences

- **The reason:** word order, gender and case change with the inserted word (fact
  `i18-composite`).
- **What it costs:** more strings.
- **When to choose differently:** a tool with one language, for good. Rules 1 to 5 still
  apply.

## Facts

Versions, dates and rules, each named elsewhere in this module by its ID. Checked 2026-12-24.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `i18-cldr` | CLDR 49 (2026-10-22); two releases a year | [CLDR](https://cldr.unicode.org/) | "2026-10-22 CLDR 49 released" and "CLDR has a regular schedule, with two cycles per year." | 2026-12-24 | 2027-05-24 |
| `i18-grapheme` | What a reader calls a character | [UAX #29](https://www.unicode.org/reports/tr29/) | "user-perceived characters" | 2026-12-24 | 2027-12-24 |
| `i18-w3c-norm` | W3C: match case-sensitively without normalizing, in new formats | [Charmod-norm](https://www.w3.org/TR/charmod-norm/) | "case-sensitive matching without Unicode normalization and this is the RECOMMENDED form of matching for all new specifications" | 2026-12-24 | 2027-12-24 |
| `i18-nfkc` | NFKC isn't for general text | [UAX #15](https://www.unicode.org/reports/tr15/) | "Normalization Forms KC and KD must not be blindly applied to arbitrary text." | 2026-12-24 | 2027-12-24 |
| `i18-casefold` | Case folding turns `ß` into `ss` | [Python `str`](https://docs.python.org/3/library/stdtypes.html) | "lowercase letter 'ß' is equivalent to \"ss\"" | 2026-12-24 | 2027-12-24 |
| `i18-net-ordinal` | .NET: ordinal for machine text | [Strings in .NET](https://learn.microsoft.com/en-us/dotnet/standard/base-types/best-practices-strings) | "StringComparison.Ordinal or StringComparison.OrdinalIgnoreCase for non-linguistic comparisons" | 2026-12-24 | 2027-12-24 |
| `i18-pg-timestamptz` | `timestamptz` keeps UTC, not the zone | [PostgreSQL](https://www.postgresql.org/docs/current/datatype-datetime.html) | "The originally stated or assumed time zone is not retained and cannot be retrieved later." | 2026-12-24 | 2027-12-24 |
| `i18-w3c-tz` | Future events need the zone, and its data changes at any time | [W3C, time zones](https://www.w3.org/TR/timezone/) | "you will need the time zone (and not merely the local time offset)" and "updates can happen at any time" | 2026-12-24 | 2027-12-24 |
| `i18-tz-2026b` | British Columbia, from 2026 | [tzdb 2026b](https://www.iana.org/time-zones/releases/2026b) | "British Columbia moved to permanent -07 on 2026-03-09." | 2026-12-24 | 2027-12-24 |
| `i18-tz-2026d` | Northwest Territories, as Alberta | [tzdb 2026d](https://www.iana.org/time-zones/releases/2026d) | "Northwest Territories moved to permanent -06 on 2026-08-21." and "matching Alberta's recent change" | 2026-12-24 | 2027-12-24 |
| `i18-tz-2026e` | Manitoba | [tzdb 2026e](https://www.iana.org/time-zones/releases/2026e) | "Manitoba moves to permanent -05 on 2026-10-31." | 2026-12-24 | 2027-12-24 |
| `i18-tz-2026f` | 2026f is the newest | [tzdb 2026f](https://www.iana.org/time-zones/releases/2026f) | "Released 2026-10-27" | 2026-12-24 | 2027-03-24 |
| `i18-rfc9557` | A time stamp with its zone name | [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.txt) | "2022-07-08T00:14:07+01:00[Europe/Paris]" | 2026-12-24 | 2027-12-24 |
| `i18-temporal-node` | Node.js 26 has `Temporal` on | [Node.js 26](https://nodejs.org/en/blog/release/v26.0.0) | "Temporal API enabled by default" | 2026-12-24 | 2027-12-24 |
| `i18-temporal-bcd` | First versions with `Temporal` | [Browser data](https://raw.githubusercontent.com/mdn/browser-compat-data/main/javascript/builtins/Temporal.json) | "\"version_added\": \"144\"" and "\"version_added\": \"139\"" and "\"version_added\": \"27.3\"" | 2026-12-24 | 2027-06-24 |
| `i18-plurals` | CLDR's plural categories | [Chart](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html), [CLDR](https://cldr.unicode.org/index/cldr-spec/plural-rules) | "some languages have only a single form; and some languages have multiple forms" | 2026-12-24 | 2027-12-24 |
| `i18-mf2` | MessageFormat 2 is stable, with three functions | [CLDR 47](https://cldr.unicode.org/downloads/cldr-47) | "MessageFormat has advanced from Final Candidate to Stable." and "Only three default functions are stable: :string, :number, and :integer." | 2026-12-24 | 2027-05-24 |
| `i18-composite` | Reused pieces block translation | [W3C](https://www.w3.org/International/articles/composite-messages/) | "may in some cases make a reasonable translation impossible to achieve" | 2026-12-24 | 2027-12-24 |
| `i18-bidi` | Isolate inserted text | [W3C](https://www.w3.org/International/articles/inline-bidi-markup/) | "add dir=auto to any markup that tightly wraps the location. If there is no markup, wrap the location with a bdi element." | 2026-12-24 | 2027-12-24 |
| `i18-bidi-plain` | Isolates in plain text | [W3C](https://www.w3.org/International/questions/qa-bidi-unicode-controls) | "isolates the content and sets the direction according to the first strongly typed directional character" | 2026-12-24 | 2027-12-24 |
| `i18-logical` | Logical CSS properties | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values) | "relative to the content's writing direction, rather than a physical direction" | 2026-12-24 | 2027-12-24 |
| `i18-py315` | Python 3.15 defaults to UTF-8 | [What's new](https://docs.python.org/3/whatsnew/3.15.html) | "Python now uses UTF-8 as the default encoding" | 2026-12-24 | 2027-12-24 |
| `i18-messageformat` | `messageformat` 4.1.0, Apache-2.0 | [npm](https://registry.npmjs.org/messageformat/latest) | "\"version\":\"4.1.0\"" and "\"license\":\"Apache-2.0\"" | 2026-12-24 | 2027-03-24 |
| `i18-formatjs` | `@formatjs/intl` 6.2.3, MIT | [npm](https://registry.npmjs.org/@formatjs/intl/latest) | "\"version\":\"6.2.3\"" and "\"license\":\"MIT\"" | 2026-12-24 | 2027-03-24 |
| `i18-fluent` | `@fluent/bundle` 0.19.1, Apache-2.0 | [npm](https://registry.npmjs.org/@fluent/bundle/latest) | "\"version\":\"0.19.1\"" and "\"license\":\"Apache-2.0\"" | 2026-12-24 | 2027-03-24 |
| `i18-babel` | Babel 2.19.0, BSD-3-Clause | [PyPI](https://pypi.org/pypi/babel/json) | "\"version\":\"2.19.0\"" | 2026-12-24 | 2027-03-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| Unicode CLDR and annexes | Plurals, graphemes, normalization, MessageFormat | Unicode Terms of Use: short quotes, facts in our words |
| W3C Internationalization | Direction, messages, time zones, matching | W3C Document License: short quotes |
| IANA tz database | Zone changes | Public domain |
| MDN and its compatibility data | Logical properties, `Temporal` | CC BY-SA 2.5; CC0: a short quote |
| Python, Node.js, .NET, PostgreSQL docs; registries | Defaults, versions | PSF; MIT; CC BY 4.0; PostgreSQL License |
| This repository's practice | Names, settings, test locales | Our own words |
