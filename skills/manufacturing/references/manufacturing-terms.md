# Manufacturing terms

Read this for what a fabrication or manufacturing term means, which standard defines it, what a
metric or foreign file calls it, the traps in using it, and for adding terms or mapping a
company's own words onto the glossary.

The glossary covers fourteen domains: drawings and dimensioning, welding, materials, coatings and
finishes, cutting and machining, CAD, CAM and nesting, forming, fasteners and hardware, quality
and inspection, safety, screening media, crushing and wear parts, manufacturing and ERP, and lean,
Six Sigma and process improvement. It holds terms, not practice: how to weld, bend or dimension
belongs to the module for that field, as each is added.

## Rules

1. **Look a term up; never load the glossary.** Run
   [scripts/glossary.py](../scripts/glossary.py) from the skill's folder:
   `python3 scripts/glossary.py find "fillet weld"`. It prints the best matches with their
   definitions, synonyms, traps and international names, a few lines each. Without a shell,
   search the files in
   [assets/glossary/](../assets/glossary/domains.json) for the term, one line per entry.
2. **Use the entry's `term` in what you write,** and give a synonym the reader used once, in
   brackets. Use the ID when another file must point at the term.
3. **Read `avoid` and `note` before relying on a term.** They hold the US and ISO differences
   that change parts: a weld's leg against its throat, a gauge number against a thickness, a
   trade name such as AR400 against a specification.
4. **Name the standard with the term** where two standards differ: "throat thickness a (ISO
   2553)", "fillet weld leg (AWS A2.4)".
5. **Treat `lang` as a pointer, not an authority.** A translation is there only where its author
   was sure; with a vendor's own document, the document's word wins, and a missing language
   means "not verified", not "no word exists".
6. **A company's words live in the company's repository,** as a map whose rows name glossary
   IDs in a `means` list. Speak to that company in its words and write specifications for
   outsiders in the standard terms. `glossary.py check-map MAP.jsonl` reports every ID a map
   names that the glossary lacks.
7. **Add a term in its domain's file, one JSON object per line,** with every key, an ID of the
   domain's prefix and a slug of the preferred term, a definition in your own words, and an https
   source or a note saying why there is none. Then run `glossary.py check` until it reports 0.
8. **An ID is permanent.** Never rename, reuse or delete one: company maps point at it. A
   term that falls out of use keeps its ID, and its `avoid` says what replaced it.
9. **A new domain gets a prefix of two to four capitals,** a row in `domains.json` and its own
   file.

## Mistakes

- **Answering from memory when the glossary has the term.** A remembered definition misses the
  regional trap the entry records, such as ISO's `a5` meaning a 5 mm throat, not a leg.
- **Reading the whole glossary into the conversation.** Thousands of entries crowd out the work;
  `find` returns the few that matter.
- **Copying a standard's definition.** ASME, AWS, ASTM and ISO definitions are copyrighted:
  paraphrase, cite the standard, and link a free source.
- **Treating a trade name as a specification.** "AR400", "Hardox" and "piano wire" name products
  or families, not requirements; the entry says what a drawing must state instead.
- **Converting a metric term or size and dropping the original.** Keep the vendor's value and
  unit beside the converted one, as the entry's `units` and `note` say.
- **Changing an ID to fix a typo.** It breaks every company map that names it; fix the `term`
  and keep the ID.
- **Putting a company's slang in the glossary.** It belongs in that company's map, pointing at
  the neutral term.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Glossary rules | `glossary.py check` | `GAP` per finding | Fix each entry it names |
| A company map's references | `glossary.py check-map MAP.jsonl` | `GAP` per finding | Point the row at an existing ID, or add the term |
| A document's term against the glossary | A term the reader may misread, with no standard named | `DRIFT` | Name the standard, or use the preferred term |
| Copied definitions | A definition worded exactly as a paywalled standard's | `GAP` | Rewrite it in your own words, citing the standard |
| A trade name used as a requirement | "AR400" or a brand on a drawing with no hardness, test or approved list | `GAP` | State the property, test and approved names |

## Why

### Look it up rather than load it

- **The advice:** run `find`, or search the files line by line; never read a domain file whole.
- **The reason:** an exhaustive glossary runs to thousands of entries and several hundred
  kilobytes. Only a skill's description is loaded until it's needed; a lookup then reads a few
  lines, so the glossary's size costs nothing until a term is asked for.
- **What others do, and why:** standards bodies publish terms as searchable databases, such as
  ISO's Online Browsing Platform, for the same reason.
- **What it costs:** a script call or a search instead of reading.
- **When to choose differently:** to review or translate a whole domain, read its file in parts.

### JSON Lines, one entry per line

- **The advice:** keep each domain as JSON Lines, every entry on its own line with fixed keys.
- **The reason:** a line search returns a whole entry; a script checks every key; a company map
  can name an ID and be checked against it; and a merge conflict touches only the lines changed.
- **What others do, and why:** Markdown tables read well but break on commas and pipes in
  definitions; spreadsheets read well but can't be diffed or checked in CI.
- **What it costs:** people read it through the script, or through an export to a spreadsheet.
- **When to choose differently:** a printed glossary for the shop is an export, not the source.

### The standard term, with its standard

- **The advice:** write the preferred term and name its standard where systems differ.
- **The reason:** the same word measures different things across systems. A US fillet weld is
  sized by its leg; an ISO one is usually given by its throat, about 0.7 times the leg. A
  galvanized gauge is thicker than the same bare gauge. An unnamed term is read by each
  reader's habit.
- **What others do, and why:** companies that buy and sell abroad dual-name terms on drawings
  and purchase orders.
- **What it costs:** a few more words.
- **When to choose differently:** inside one shop, its own words are fine; the company map
  records what they mean.

### Company words in a map, not in the glossary

- **The advice:** keep the neutral glossary public and each company's words in its own map,
  pointing at glossary IDs.
- **The reason:** the glossary stays shareable, company detail stays private, and a company's
  vocabulary can change without touching the standard terms. Splitting them across two
  repositories costs nothing when a session runs: each lookup reads a line or two from each.
- **What others do, and why:** controlled vocabularies such as ISO 9000's terms are kept apart
  from the companies' glossaries that use them.
- **What it costs:** a check that every ID a map names exists, which `check-map` runs.
- **When to choose differently:** never put the company's words in the public file.

### Our own words, a free source

- **The advice:** paraphrase every definition and link a free source.
- **The reason:** standards' definitions are sold under copyright; a public file must not copy
  them. A free source, such as a regulator, a trade association or a standard's free preview,
  lets a reader check the meaning.
- **What others do, and why:** public glossaries cite and paraphrase.
- **What it costs:** care in writing, and a source that's sometimes less authoritative than the
  standard itself.
- **When to choose differently:** a short quote with attribution is fine where a license allows.

## Facts

Versions and dates the glossary's entries rely on, each named elsewhere by its ID. Checked
2026-12-04.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `a653-current` | ASTM A653/A653M-25a is the current edition of the hot-dip galvanized sheet specification | [ASTM](https://www.astm.org/a0653_a0653m-25a.html) | "A0653_A0653M-25A" | 2026-12-04 | 2027-12-04 |
| `iso9001-2026` | ISO 9001:2026, published in September 2026, is the current edition | [LRQA](https://www.lrqa.com/en-us/latest-news/iso-90012026-is-live-the-transition-period-has-begun/) | Checked by hand, 2026-12-26: “ISO 9001:2026 was published today, 16 September 2026” | 2026-12-26 | 2027-12-26 |
| `zinc-indoors` | OSHA requires local exhaust (or airline respirators) for indoor welding or cutting of zinc-coated metal | [OSHA 1910.252](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.252) | "Indoors, welding or cutting involving zinc-bearing base or filler metals coated with zinc-bearing materials shall be done in accordance with paragraph (c)(3)" | 2026-12-04 | 2027-12-04 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Each glossary entry's `source` link | The meaning behind each definition | Each publisher's own; stated in our own words with a link |
| [ASTM International](https://www.astm.org/) standard pages | Specification titles and editions | Copyright ASTM; titles and short quotes only |
| [ISO](https://www.iso.org/) standard pages and the Online Browsing Platform | Editions and international terms | Copyright ISO; stated in our own words with a link |
| [OSHA regulations](https://www.osha.gov/laws-regs/regulations/standardnumber/1910) | Safety terms and quoted requirements | US federal work, public domain |
| ASME, AWS and other standards named in entries | Which standard defines a term | Copyright of each body; named, not quoted |
