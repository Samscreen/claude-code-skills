# Markdown linting

Read this for checking Markdown's structure by machine: markdownlint or rumdl, a configuration
that matches this style, which rule holds which house rule, the CI job, checking links, and
alerts and other syntax that only some sites draw.

What the layout rules are, and why, is `markdown-format`. Words, spelling and heading case are
the Vale check, `prose-check`. Running the examples and choosing a docs site are `documentation`.

## Rules

1. **Run one structure linter beside Vale, in CI and at one pinned version.** Vale reads words;
   a linter reads headings, lists, fences and tables.
2. **Take markdownlint-cli2 at 0.24.0 or later,** the first release with the fixes for input
   that hangs it (fact `mdl-floor`). It needs Node 22 (fact `mdl-current`). Without Node, or to
   check relative links too, take rumdl at 0.4.4 or later (fact `mdl-rumdl`).
3. **Copy this skill's configuration,**
   [.markdownlint.jsonc](../assets/markdownlint/.markdownlint.jsonc), to the repository's root.
   Both tools and the editor extension read it there, so they agree.
4. **Name what the linter leaves alone in `.markdownlint-cli2.jsonc`:** records, vendored files
   and generated text, the same files Vale skips.
5. **Lint a stranger's pull request with `--no-modules`.** Otherwise a `.cjs` or `.mjs`
   configuration file in the branch runs as code (fact `mdl-modules`).
6. **Prove in CI that the configuration still catches a planted mistake.** A linter that
   matched no files, or lost its configuration, passes too.
7. **Turn a rule off with its reason beside it,** and never add a blanket
   `markdownlint-disable` comment without the rule's number.
8. **Check links inside the repository on every pull request, and links to other sites on a
   schedule.**
9. **Use an alert only where the page is read on a site that draws it,** and write it so it
   still reads well as a plain quotation.

### Which rule holds what

Each was planted in a bad file and caught by both tools, except where noted
(markdownlint-cli2 0.25.0 and rumdl 0.4.4, 2026-12-26).

| House rule | Rule |
|---|---|
| One `#` heading; no level skipped | MD025, MD001 |
| Headings: blank lines around, no trailing full stop, not repeated under one parent | MD022, MD026, MD024 |
| Bold isn't a heading | MD036 |
| `-` bullets, a nested one two spaces in | MD004, MD007 |
| Lines wrap at 100; tables and code don't count | MD013 |
| Blank lines around lists, fences and tables | MD032, MD031, MD058 |
| Fences are backticks and name a language | MD048, MD040 |
| Link text says where it goes | MD059 |
| `*italics*`, `**bold**` | MD049, MD050 |
| No line ends in spaces; the file ends in one newline | MD009, MD047 |
| A link to a heading in the same file resolves | MD051 |
| A `<placeholder>` outside code, which vanishes when drawn | MD033; rumdl let this one through |

What markdownlint has no rule for:

- **Sentence case:** `prose-check`'s heading rule.
- **No heading deeper than `####`:** `git grep -nE '^#{5,6} ' -- '*.md'`.
- **Two levels of nesting:** `git grep -nE '^ {4,}- ' -- '*.md'`, where a hit in code is fine.
- **Three spaces under `1. `:** rumdl's MD077, for text after a blank line.

**Long links.** MD013 lets a line run over only when nothing but the unbroken end of it is past
the limit (fact `mdl-md013`). So a long URL in mid-sentence fails: break the line after the
link. `prose-check`'s wrap check doesn't count URLs at all, so a repository running it sets
`"MD013": false` and keeps the one check.

### The files

What the linter reads and skips, in `.markdownlint-cli2.jsonc`:

```jsonc
{
  "gitignore": true,
  "ignores": ["docs/decisions.md", "tests/fixtures/**"]
}
```

The job is [markdown-lint.yml](../assets/markdownlint/markdown-lint.yml): copy it to
`.github/workflows/`. It pins its actions by commit, plants three mistakes, then checks every
file. Locally, `--fix` repairs what it can:

```sh
npx --yes markdownlint-cli2@0.25.0 --no-modules "**/*.md"
uvx rumdl@0.4.4 check .
```

markdownlint-cli2 exits 1 on findings and 2 when it fails itself. A first run on an old repository
can list thousands, so run `--fix` in a pull request of its own, then turn the check on.

### Links

lychee reads Markdown and checks files, headings and web addresses (fact `mdl-lychee`). On a
pull request, offline, so another site's outage can't fail it:

```sh
git ls-files -z '*.md' |
  xargs -0 lychee --offline --include-fragments --root-dir "$PWD" --no-progress
```

It exits 2 on a missing file or heading. Run it without `--offline` weekly, in a job that opens
an issue instead of failing a pull request. In CI, lychee's own action installs it, pinned by
commit like any other (fact `mdl-lychee`). rumdl's MD057 also finds a missing file.

### Alerts, and where they're drawn

An alert is a quotation whose first line is `[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]` or
`[!CAUTION]`. It isn't in GitHub's own Markdown specification (fact `mdl-gfm`), so each site
decides:

| Read in | Drawn as an alert? |
|---|---|
| GitHub | Yes, but not inside a list or another element (fact `mdl-github-alerts`) |
| GitLab 17.10 and later | Yes; it also takes a title of your own (fact `mdl-gitlab-alerts`) |
| VS Code's built-in preview | No. A setting is proposed, off by default (fact `mdl-vscode`) |
| Pandoc | Reading `gfm`, yes; reading its own `markdown`, not until `+alerts` (fact `mdl-pandoc`) |
| Sphinx with MyST | With MyST-Parser 5.1.0 and its `alert` extension on (fact `mdl-myst`) |
| Zensical | With its Quotes extension and `callouts: true` (fact `mdl-zensical`) |
| Material for MkDocs | Not in its docs. Python-Markdown with the same extension drew them here |
| Docusaurus | Its docs give only `:::note` (fact `mdl-docusaurus`) |
| Bitbucket Data Center | Not in its syntax guide (fact `mdl-bitbucket`). Cloud: not found stated |

Where it isn't drawn, the reader sees a quotation that opens with the text `[!WARNING]`. So:

- **The words carry the warning:** "Back up the database first: this can't be undone."
- **The marker stands alone, in capitals.** Zensical says GitHub doesn't know the lowercase form.
- **No step lives only in an alert,** and a page has one or two (fact `mdl-github-alerts`).

Other syntax that travels badly: footnotes, which GitHub's wikis lack, raw HTML such as
`<details>`, which Bitbucket Data Center prints as text (fact `mdl-bitbucket`), and Mermaid
blocks, which show as code where nothing draws them.

## Mistakes

- **Turning on every rule in an old repository at once.** The list is too long to read, and the
  check is turned off again.
- **`"default": false` with a few rules on.** A new rule then never reaches you.
- **MD013 left at its default 80** while the style says 100.
- **Two linters with two configurations.** They disagree, and a file can't satisfy both.
- **Reformatting a file kept the same as upstream's.** Ignore it instead.
- **`rumdl fmt` or `--fix` over records.** Past entries stay as written.

## Audit

Severity uses the standard's status words, and `ADVISORY` for what's worth doing and not owed.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A structure check runs | A job with markdownlint or rumdl | `ADVISORY` | Add the job |
| Its version | Below 0.24.0, or rumdl below 0.4.4 | `DRIFT` | Raise the pin |
| It can fail | The canary step, and the count of files linted in the log | `GAP` | Add the step |
| Modules are off | `--no-modules` where outsiders open pull requests | `GAP` | Add it |
| Rules turned off | An entry with no reason, or a bare `markdownlint-disable` | `DRIFT` | Give the reason, or turn it on |
| Links resolve | `lychee --offline` over tracked files | `DRIFT` per link | Fix the link |
| Alerts are drawn | `git grep -n '\[!' -- '*.md'`, against where the pages are read | `DRIFT` | Reword so it reads as a quotation |

## Why

### A structure linter beside Vale

**The advice.** One structure linter, one configuration, in CI.

**Why.** A skipped level breaks a screen reader's outline, and a list with no blank line before it
can be drawn as a paragraph. Review misses both, since the source looks right. Over this
repository's own 184 files the configuration found 153 lines (2026-12-26), eight of them
holding a `<placeholder>` that vanishes when drawn.

**What others do.** Many projects run markdownlint with their own rules off. rumdl is one binary
with no dependencies, took 0.3 seconds where markdownlint-cli2 took 6, and reads the same
configuration. It's also before 1.0, and its extra rules found 113 lines here over spacing between
list items, which this style leaves alone.

**What it costs.** Node in CI, and packages fetched at each run: the pin fixes the linter, not
what it depends on. A repository with its own `package.json` and lockfile adds the linter there
and runs `npm ci`. The job's time limit covers the rest: a later fix for slow parsing, in
markdown-it 15.2.1, isn't in 0.25.0 (fact `mdl-floor`).

**When to choose differently.** A repository of one README can skip the job. markdownlint's own
action annotates the pull request's lines, but the version inside it can't turn modules off yet
(fact `mdl-action`).

### Alerts

**Why.** They catch the eye on GitHub, and a page mostly read there gains by one. **Cost:** a
reader elsewhere sees a stray marker, and a page full of them warns of nothing. **When to choose
differently:** a page built by a docs site uses that site's own form.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mdl-current` | markdownlint-cli2 is at 0.25.0, of 2026-12-18, on Node 22 or later | [npm](https://registry.npmjs.org/markdownlint-cli2), [changelog](https://raw.githubusercontent.com/DavidAnson/markdownlint-cli2/main/CHANGELOG.md) | "2026-12-18T05:35:50.450Z" and "## 0.25.0" and "Add `--no-modules` parameter" and "Remove support for end-of-life Node 20" | 2026-12-26 | 2027-03-26 |
| `mdl-floor` | markdownlint 0.42.0 guards against patterns that hang it, first shipped in markdownlint-cli2 0.24.0; markdown-it 15.2.1 fixes more | [markdownlint](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/CHANGELOG.md), [markdown-it](https://raw.githubusercontent.com/markdown-it/markdown-it/master/CHANGELOG.md) | "Add regular expression denial of service protection" and "Fixed slow parsing of deeply nested images and brackets." | 2026-12-26 | 2027-03-26 |
| `mdl-modules` | markdownlint-cli2 runs JavaScript configuration files it finds, unless told not to | [README](https://raw.githubusercontent.com/DavidAnson/markdownlint-cli2/main/README.md) | "JavaScript modules are loaded and executed" and "used to prevent the execution of untrusted code" | 2026-12-26 | 2027-06-26 |
| `mdl-md013` | MD013 lets a line over the limit pass when no space follows the limit | [Rules](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/Rules.md) | "This rule has an exception when there is no whitespace beyond the configured" | 2026-12-26 | 2027-06-26 |
| `mdl-action` | markdownlint's action is at 25.1.0, with markdownlint-cli2 0.24.2 inside | [package.json](https://raw.githubusercontent.com/DavidAnson/markdownlint-cli2-action/v25.1.0/package.json) | "markdownlint-cli2" and "0.24.2" | 2026-12-26 | 2027-03-26 |
| `mdl-rumdl` | rumdl 0.4.4 stops a repository's configuration deleting files outside it | [Changelog](https://raw.githubusercontent.com/rvben/rumdl/main/CHANGELOG.md) | "could make rumdl delete or overwrite files outside the repository" | 2026-12-26 | 2027-03-26 |
| `mdl-lychee` | lychee is at 0.24.2, its action at 2.9.0 | `git ls-remote --tags https://github.com/lycheeverse/lychee`, `git ls-remote --tags https://github.com/lycheeverse/lychee-action` | `e85aaf5524b2f808e63bae55e594c843220f10f2 refs/tags/lychee-v0.24.2` and `e7477775783ea5526144ba13e8db5eec57747ce8 refs/tags/v2.9.0` | 2026-12-26 | 2027-03-26 |
| `mdl-gfm` | GitHub's Markdown specification is version 0.29, of 2019-04-06, with no alerts | [GFM spec](https://github.github.com/gfm/) | "Version 0.29-gfm" and "(2019-04-06)" | 2026-12-26 | 2027-12-26 |
| `mdl-github-alerts` | GitHub: alerts can't be nested, and one or two a page | [Basic syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) | "Alerts cannot be nested within other elements." and "limit them to one or two per article" and "Footnotes are not supported in wikis." | 2026-12-26 | 2027-06-26 |
| `mdl-gitlab-alerts` | GitLab draws alerts since 17.10, with a title of your own | [GitLab Markdown](https://docs.gitlab.com/user/markdown/) | "in GitLab 17.10" and "You can use alerts in any text box that supports Markdown." | 2026-12-26 | 2027-06-26 |
| `mdl-vscode` | A pull request to draw alerts in VS Code's preview was open | [vscode 354150](https://github.com/microsoft/vscode/pull/354150) | Checked by hand, 2026-12-26: “Markdown preview: add opt-in setting for GitHub style alerts” | 2026-12-26 | 2027-03-26 |
| `mdl-pandoc` | Pandoc 3.1.10 added alerts, on when it reads `gfm` | [Changelog](https://raw.githubusercontent.com/jgm/pandoc/main/changelog.md) | "Add `alerts` markdown extension." | 2026-12-26 | 2027-06-26 |
| `mdl-myst` | MyST-Parser 5.1.0 added alerts, as an extension | [Optional syntax](https://myst-parser.readthedocs.io/en/latest/syntax/optional.html) | "Added in version 5.1.0." and "you can use GitHub-style alerts" | 2026-12-26 | 2027-06-26 |
| `mdl-zensical` | Zensical draws them with an extension on | [Admonitions](https://zensical.org/docs/authoring/admonitions/) | "GitHub callouts, also known as alerts, can be used" and "are not recognized by GitHub" | 2026-12-26 | 2027-03-26 |
| `mdl-docusaurus` | Docusaurus writes its own with three colons | [Admonitions](https://docusaurus.io/docs/markdown-features/admonitions) | "wrapping text with a set of 3 colons" | 2026-12-26 | 2027-06-26 |
| `mdl-bitbucket` | Bitbucket Data Center 10.4 follows CommonMark and escapes HTML | [Syntax guide](https://confluence.atlassian.com/bitbucketserver104/markdown-syntax-guide-1822591271.html) | "as specified in CommonMark (with a few extensions)" and "all HTML tags are escaped" | 2026-12-26 | 2027-06-26 |

## Sources

Rules here are in this skill's own words; each quote is a dated fact above.

| Source | Used for | License |
|---|---|---|
| [markdownlint](https://github.com/DavidAnson/markdownlint), its command and its action; [rumdl](https://github.com/rvben/rumdl); [markdown-it](https://github.com/markdown-it/markdown-it) | Rules, versions, security notes | MIT: short quotes |
| [lychee](https://github.com/lycheeverse/lychee) | Link checks | Apache-2.0 or MIT: facts |
| [GitHub Docs](https://docs.github.com/), [GFM spec](https://github.github.com/gfm/) | Alerts | CC BY 4.0; CC BY-SA 4.0: short quotes |
| [GitLab docs](https://docs.gitlab.com/) | Alerts | CC BY-SA 4.0: short quotes |
| [Pandoc](https://pandoc.org/) | Alerts | GPL-2.0-or-later: a short quote |
| [MyST-Parser](https://github.com/executablebooks/MyST-Parser), [Zensical](https://zensical.org/), [Docusaurus](https://docusaurus.io/), [VS Code](https://github.com/microsoft/vscode) | Alerts | MIT: short quotes |
| [Bitbucket's guide](https://confluence.atlassian.com/bitbucketserver104/) | Its Markdown | Atlassian's terms: short quotes |
| Runs of each tool over planted files and this repository | What each rule catches | Our own |
