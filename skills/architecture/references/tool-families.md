# Tool families

Read this for an organization with several programs of its own: which one owns which data, how they
share it, one look and one form for dates and files across them, whether to make a shared
repository, how a new tool starts to standard, and lining up the ones that exist.

One program's inside is `architecture-and-design`; a repository's own layout, and when to split or
merge one, `repo-structure`; the feed's details, `api-patterns`. The look itself is
`visual-design`'s `visual-theme` and `design-systems`. Contract files and template repositories are
the standard's (*Cross-repository contracts*, *Standards distribution*). Building the first version
of a tool is `from-request-to-tool`'s. Written for one person or a
small team building many small tools, with AI help or without.

## Rules

1. **Draw the map before building.** One page: each tool, who uses it, which facts it owns, which it
   reads and from where. Read the code for it, since documents lag. A page is enough at this size
   (fact `tf-tvp`).
2. **Every fact has one owner, and one place a person edits it.** Holidays, capacities, prices,
   customers. Everyone else reads it and shows it read-only, saying where it came from.
3. **Share by a feed, never by another tool's database or files** (facts `tf-integration-db`,
   `tf-app-db`).
4. **The same word can mean two things.** Compare the fields and formulas behind "due date",
   "capacity" and "late" before connecting two tools (fact `tf-bounded-context`).
5. **Settle the look and the formats once,** as values every tool copies from one source, and a test
   in each compares them.
6. **Share code on the third need, not the second,** unless it's a safety check: a hole fixed in one
   copy stays open in the others.
7. **A new tool answers six questions first,** below. Often the answer is a feature in a tool that
   exists.
8. **Line up existing tools one step at a time,** in releases they'd make anyway. A rewrite to match
   is rarely worth it.

### The map

A table each for tools, facts and overlaps, and a picture of who reads whom. For each fact, record
its owner now, its readers, and its owner after any planned replacement. A large organization runs a
catalog for this (fact `tf-catalog`); its rule that each part has one owner fits any size (fact
`tf-one-owner`).

Look for overlaps in five places:

| Look at | Signs two tools do one job |
|---|---|
| Settings screens | The same list typed twice: holidays, people, rates |
| Calls to the same outside system | Two queries for the same records, with different fields |
| Words on screens and reports | Two dates or totals with one name and two values |
| Security code | The same address check or sign-in, nearly alike |
| Plans | A feature listed in one project that another has already |

The last is the costliest: search each project's plan for the other tools' names. Silence means they
don't know of each other.

### A feed one tool can trust

- **Read-only and versioned** (`/api/v1/holidays`), with the version in the body too. Readers ignore
  fields they don't know (fact `ad-tolerant`), and refuse a version they don't.
- **It says how old it is:** when the data was made, not only when it was sent.
- **The reader keeps the last good copy** on disk, and takes a new one whole or not at all. **An
  unreachable owner never turns into an empty list:** no holidays reads as a full working year.
- **It says so on screen** when it's working from the kept copy, and since when.
- **Switched on by one setting,** with the old way still working, so either tool can be released
  first.
- **Test it broken:** the owner stopped, slow, answering with an error page, and one version ahead.

### One look, one set of formats

Colors, type sizes and spacing as named values (fact `tf-tokens`), taken from one file. Then the
parts people compare across tools:

| Decide once | For example |
|---|---|
| A date on screen, and in a file | `Fri Jan 8, 2027`; `2027-01-08` |
| A date people retype into another program | Both: `Fri Jan 8, 2027 (1/08/27)` |
| A time on screen, and in a feed | 12 or 24 hours; UTC with its zone |
| Numbers | Separators, decimals, and the unit beside each |
| Words | One name for each status, button and record |
| File names, and a report's header | What it is, its date, when its data was read |
| Provenance | Every screen and paper says how old its data is |

Keep colors that carry meaning where the work is done, such as a machine's or a team's color. Where
a larger system will replace the tools, take its look and formats now, so people learn them once.

### A shared repository, or not

| What's shared | Where |
|---|---|
| A fact that changes | Its owner's feed, never a package |
| Values and rules | One file with a version; each tool holds a copy, and a test compares it |
| Code, one language, two tools | Copy it, naming the version it came from |
| Code, one language, three tools, or a safety check | A small package, in the tool the others already install, or its own repository |
| Code, different languages | Don't. Share the feed's form and a file of worked examples each one tests against |
| A calculation others need, such as a schedule or a price | One program that works it out and offers the answer |

**Make a separate engine** when a second kind of work needs the same rules, not before: with one
user, nobody knows which parts are general (fact `tf-wrong-abstraction`). GitHub Packages has no
registry for Python (fact `tf-gh-packages`), and a private package needs a key on every machine that
installs it, so for a few Python tools a pinned commit (fact `tf-pip-hash`) or a tested copy is
simpler.

### Starting a new tool

1. Does a tool on the map do this already, or most of it?
2. Will a larger system that's planned do it, and when?
3. Which facts does it need, and who owns each?
4. Which facts will it own, that nobody owns now?
5. Which people use it beside which other tool, and will it look and read the same?
6. Who looks after it, and what happens to it when its maker leaves?

Then start from a template that holds the checks, the look, a health page, a version page and the
feed reader. Add the tool to the map in the same change. Build the template from the best tool you
have, once a second one needs it.

### Lining up tools that exist

Order the steps by harm, not by tidiness:

1. A safety or security check that differs between copies.
2. A fact typed in two places, where a mistake costs work: move it to one owner.
3. Two answers to one question that people act on.
4. Look and formats, a whole tool in one release, with pictures before and after.
5. Shared code.

Agree on owners with the people behind each tool before changing either. For a tool due to be
replaced, do 1 to 3 only. Keep the reading of an outside system in one place in each tool, so a
replacement changes one file (fact `lm-acl` has the pattern's cost).

### Ready to run beside a larger system, or move into it

Often nobody has decided which. Keep a tool ready for both, since most of it is good practice
anyway:

- **The calculation stands alone:** plain values in and out, with no web page, database, file or
  clock of its own. Prove it by loading it with those libraries blocked.
- **Each outside system plugs in as its own part,** which turns that system's names into the
  tool's. Nothing else knows them, and a setting picks the part.
- **The answer goes out as a feed,** so the larger system can show it unchanged.
- **Worked cases as data:** inputs, settings, the day and the right answer in JSON, with made-up
  records. A rewrite in any language is right when it gives the same answers. A checksum of the
  output shows only that something changed.
- **Settings come out in one file,** each with its unit; the rules are written down outside the
  code.

Don't rewrite in the other system's language before somebody decides.

**During a phased switch, a tool may read the old and the new system at once:**

- Each record comes from the one system that owns it that day, and is counted once.
- If either can't be read, the whole reading fails and the last good one stays, marked with its
  age. Half the orders looks like a quiet week.
- The age shown is the older of the two.
- First run the new one beside the old: show the old one's answer, and list where they differ.

## Mistakes

- **One shared database,** because it's quick. Each tool then breaks when another changes a table
  (fact `tf-integration-db`).
- **A platform first.** Months go into shared parts no tool uses. Build enough for the most common
  path (fact `tf-dora-start`).
- **A `common` repository** that collects whatever two tools share. Name what's in it, or don't make
  it.
- **Merging two numbers with one name** without checking the fields behind them.
- **Treating a failed read as "none".**
- **An AI assistant building a second holiday list, client or color set,** because it saw one
  repository. Point its instructions file at the map.
- **Restyling every tool at once.** Nobody can tell which change broke what.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No map | Several tools, and no page saying who owns what | `GAP` | Draw it from the code |
| A fact typed twice | The same list in two tools' settings | `GAP`; `BLOCKER` where a mismatch changes work or money | One owner, one feed |
| Another tool's database | A connection string or file path that belongs to a different tool | `GAP` | A feed |
| Empty on failure | Stop the owner; does the reader show none? | `BLOCKER` | Keep the last good copy, and say so |
| Copied safety check | The same check in several tools, not identical | `GAP` | One package, or a test that compares copies |
| Two looks or date forms | The same date on two tools' screens | `DRIFT` | One source of values |
| Shared code with one user | A package only one tool installs | `OVER` | Put it back in that tool |
| Projects unaware of each other | Neither plan names a tool that does part of its job | `GAP` | Tell both, and settle the owner |

## Why

### One owner, read by feed

- **The advice:** one tool holds each fact and offers it; the others read.
- **The reason:** two typed lists drift, and the mistake shows only in the work: a missing holiday
  plans a shift for a closed day. A shared database removes the second list but ties every tool to
  its tables (fact `tf-integration-db`).
- **What it costs:** the reader needs a kept copy, an age and a warning, and the owner can't change
  the feed freely.
- **When to choose differently:** parts of one program, released together, share its database.

### Check the word before the wire

People use one word for near things, and models of a whole business rarely hold together (fact
`tf-bounded-context`). Connecting two tools on a shared name spreads the wrong value to both, where
it looks confirmed.

### Copies before packages

- **The reason:** shared code gathers options for each user until nobody can change it, and undoing
  that costs more than the copies did (fact `tf-wrong-abstraction`). Two uses don't show what's
  general.
- **What it costs:** a fix has to be made in each copy, so safety checks are the exception, and a
  test compares the rest.
- **When to choose differently:** the tools already release together, or a registry their language
  uses is running.

### A thin start

Large platforms fail by being built before anyone needs them. A page and a template are a platform
(facts `tf-tvp`, `tf-dora-start`). With one builder, time spent on shared parts is taken from a tool
somebody is waiting for.

### Standards from day one

A template costs a new tool minutes. Adding the same checks, look and pages later is a release of
its own, tested against people's habits. The template drifts too, so change it in the same week a
tool teaches you something.

### Ready to move, not moved

What outlives a rewrite is the rules, the cases and the data, seldom the code. Keeping those apart
costs little and helps the tool's own tests now. A rewrite made early is work done twice if the
decision goes the other way.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tf-integration-db` | A database shared by applications couples them | [Fowler](https://martinfowler.com/bliki/IntegrationDatabase.html) | "take the view that integration databases should be avoided" | 2026-12-28 | 2027-12-28 |
| `tf-app-db` | One application controls its data and serves it to others | [Fowler](https://martinfowler.com/bliki/ApplicationDatabase.html) | "To share data with other applications the controlling application may provide services." | 2026-12-28 | 2027-12-28 |
| `tf-bounded-context` | One word, different meanings across a business | [Fowler](https://martinfowler.com/bliki/BoundedContext.html) | "Different groups of people will use subtly different vocabularies in different parts of a large organization." | 2026-12-28 | 2027-12-28 |
| `tf-catalog` | A software catalog tracks who owns what | [Backstage](https://backstage.io/docs/features/software-catalog/) | "keeps track of ownership and metadata for all the software in your ecosystem" | 2026-12-28 | 2027-06-28 |
| `tf-one-owner` | One owner, however many contribute | [Backstage](https://backstage.io/docs/features/software-catalog/descriptor-format/) | "there will always be one ultimate owner" | 2026-12-28 | 2027-06-28 |
| `tf-tvp` | The smallest useful platform may be a page | [Team Topologies](https://teamtopologies.com/key-concepts-content/what-is-a-thinnest-viable-platform-tvp) | "could be just a wiki page if that's all you need for your platform" | 2026-12-28 | 2027-12-28 |
| `tf-dora-start` | Start with the most common path | [DORA](https://dora.dev/capabilities/platform-engineering/) | "identify the golden path for the most common workflow and build just enough" | 2026-12-28 | 2027-06-28 |
| `tf-wrong-abstraction` | Copies cost less than sharing the wrong thing | [Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction) | "duplication is far cheaper than the wrong abstraction" | 2026-12-28 | 2027-12-28 |
| `tf-tokens` | The design tokens format has a stable version, outside the W3C's standards track | [DTCG](https://www.designtokens.org/faq/) | "now available in its first stable version 1, aka v2025.10" | 2026-12-28 | 2027-06-28 |
| `tf-gh-packages` | GitHub Packages' registries; Python isn't among them | [GitHub](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages) | "such as npm, RubyGems, Apache Maven, Gradle, Docker, and NuGet" | 2026-12-28 | 2027-03-28 |
| `tf-pip-hash` | pip installs from Git at a pinned commit | [pip](https://pip.pypa.io/en/stable/topics/vcs-support/) | "specifying a full hash is preferable to a partial hash" | 2026-12-28 | 2027-06-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| [martinfowler.com](https://martinfowler.com/bliki/) | Shared databases, meanings | All rights reserved: short quotes, attributed |
| [Backstage](https://backstage.io/docs/) | Catalog, owners | Apache-2.0: short quotes |
| [Team Topologies](https://teamtopologies.com/), [Sandi Metz](https://sandimetz.com/) | Thin platforms, copies | Not stated: short quotes only |
| [DORA](https://dora.dev/) | Where to start | CC BY 4.0: short quotes, attributed |
| [DTCG](https://www.designtokens.org/) | Tokens | W3C Community Final Specification Agreement: short quotes |
| [GitHub Docs](https://docs.github.com/), [pip](https://pip.pypa.io/) | Packages | CC BY 4.0; MIT: short quotes |
| This owner's own tools | A map drawn from the code, and a feed in use | Our own words |
