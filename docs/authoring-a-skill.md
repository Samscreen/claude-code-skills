# Authoring a skill

Every new or rebuilt skill, and every new module, passes this review, one by one even when a pull
request holds several. Record the outcome in `docs/decisions.md`: the skill or module, what it was
built from, the sources it rests on, and anything reused under another license. How skills and
modules divide is in the roadmap's
[*How skills are structured*](../ROADMAP.md#how-skills-are-structured).

The owner's old claude.ai skills are a list of topics, checks and lessons. Nothing is copied from
them.

**Start from the skeleton:** `uv run skillcheck --new <skill>` writes a skill's `SKILL.md` with
an empty router, and `uv run skillcheck --new-module <module> <skill>` adds a module: its file,
its row in the router and its trigger evaluations, in the shape below. Each part still to be
written is marked `TODO(new-skill)`, and `skillcheck` fails a skill that still holds one, so a
half-written skill can't ship. `uv run skillcheck --move <module> <skill>` gives a module a new
home, and records it in [docs/module-moves.md](module-moves.md).

**The standard covers configuration and process; these skills cover code.** The standard says it
doesn't judge code, and the category skills are what does. Where the standard already rules,
cite its section instead of restating it. That applies to budgets, layouts, versioning, secrets
and dependencies. A second version of a published rule drifts from the first.

1. **Whose work it is.** Everything here is public. Work written on an employer's account or time
   needs the owner's recorded permission to publish (the gate answers, part A). Without it, the
   skill stays out.
2. **Sources.** Every fact comes from a primary source: official documentation, a standard, or
   the project's own release notes. Each one carries its URL and the date it was checked. Put
   facts that can go stale (versions, support dates, defaults, and what other projects do) in
   each module's Facts section, in tables with the columns ID, Fact, Source, Quote, Checked and
   Check by:
   - the source is an https link, or the `git ls-remote --tags <https URL>` command that shows
     the fact;
   - the quote is the source's own words in double quotes, or a command's output in backticks.
     A row with neither is checked by hand when it falls due;
   - other text names a fact by its ID, such as fact `node20`, rather than repeating it. An ID
     is defined once in the repository, and any file in any skill may name it, so a module
     that moves keeps every fact it names.
   - an end of support is written as a word that ends it and an ISO date, such as "extended to
     2027-01-12" or "ended 2026-11-10", so `skillcheck --due` warns six months before it.

   `skillcheck` checks every row's shape and every fact a skill names. `skillcheck --due` lists
   the facts due to be checked again, and `skillcheck --verify` fetches each source and looks for
   its quote. A quote whose only source is a PDF, or a page on a host `facts.py` lists in
   `BY_HAND`, is checked by hand when it falls due, since its text can't be searched. The
   freshness workflow runs both each week, and keeps one issue open while anything is due.
   Research results are leads until each claim is checked against its source.
3. **Licenses.** Quote, paraphrase or adapt a source only as its license allows. The licenses of
   common sources are in `research/runs/2026-09-23-A-source-licences.md`. Broadly:
   - **Adaptable with a notice:** CC0, MIT, Apache-2.0, BSD, CC BY, OGL and PSF sources. Examples
     are the GitHub gitignore templates, the Agent Skills spec, Microsoft's PowerShell docs, the
     Python docs, Google's style guides, SemVer and Keep a Changelog.
   - **Share-alike** (OWASP, MDN prose, the Arch Wiki): quote briefly with attribution, and
     write everything else in our own words. An adaptation would carry their license.
   - **Restricted** (Epicor's help, SOLIDWORKS API samples, Anthropic's documentation): state
     facts in our own words and link to the source. Copy nothing beyond a short quote.
   - Material under another license comes in with its notice: name the license in the `license`
     field and keep a `THIRD-PARTY-NOTICES.md` in the skill's directory.
   - Anthropic's Apache-2.0 skills may be adapted, keeping their notice and marking the changes.
   - Anthropic's document skills (docx, pdf, pptx, xlsx) were source-available, and their
     license files now say Apache-2.0 (read 2026-11-11). Adapt them like its other skills,
     but only from a pinned commit whose license file you read at that commit, and name the
     commit in the notice.
4. **No secrets and no company detail.** Use placeholders:
   - `example.com` and its subdomains (RFC 2606) for hosts;
   - `192.0.2.0/24`, `198.51.100.0/24` and `203.0.113.0/24` (RFC 5737) for addresses;
   - `CHANGEME` for secrets. Never use a realistic fake, because secret scanners can't tell one
     from a real key.

   `skillcheck`'s `test-data` rule holds every text file in `skills/` and `tests/` to the last two,
   and to reserved email domains. It doesn't check hosts, since most links here are real sources.
   Its `content-safety` rule fails fetch-and-run commands, and text that steers an agent against its
   user, in what agents read. A test that must plant a realistic value builds it from pieces; a
   Markdown line or block that must show one takes `<!-- content: allowed, <reason> -->` on the line
   before it.

   Company-specific versions of a skill live in that company's repositories, under
   `.claude/skills/`.
5. **Works in any AI tool, on either system, at home and at work.**
   - **Any AI tool that reads Agent Skills** (the owner, 2026-12-27: "all the skills should have a
     check that they can be used llm agnostic, not just for Claude alone"). Spec fields only; paths
     from the skill's folder; steps that say what to do, and what to do where there's no shell; and
     no tool, variable or path of one product named as if every tool had it. `skillcheck`'s
     `any-agent` rule fails a Claude-only name whose paragraph doesn't say whose it is, and a router
     whose opening line differs from the shared one, in `src/skillcheck/core/any_agent.py`. A module
     about one product may name its features, and says what the others have.
   - **The opening line gets the module read.** Naming Claude's Read tool there once took 35 of 70
     requests to their module, against 27 without (`docs/decisions.md`, 2026-11-25). The line now
     says "open the module file ... and read it", which names no tool: 47 of 56 requests did as
     expected in each of two runs, against 48 with the old line (2026-12-27). Retest a change to it
     with `--triggers`, and on a model that isn't Claude.
   - **Windows 11 and Linux, a home PC and a company's** (the owner, same day). Where advice differs
     between them, the module gives each, labeled, or says in its first lines which it's for. Look
     for paths, shells, administrator rights, Windows Home against Pro, updates IT controls,
     licenses free only for personal use, and company data. The `windows-and-linux` module holds
     what they share. Nothing checks this; the review does.
   - **Safe commands.** A destructive one is shown with a dry run or a confirmation first, and
     nothing is fetched and run (`curl … | sh`).
   - **No network needed for the core guidance,** which claude.ai may not allow, depending on the
     user's and the admin's settings. Where a skill can't serve a tool at a fair cost, say so in its
     `compatibility` field.

   claude.ai's sync of this repository as a personal marketplace reads `main`, so merging ships a
   skill there (the owner, 2026-10-26); the organization's catalog is pinned, and takes it when the
   private companion's pin moves.
   Before the merge, `uv run skillcheck --triggers` checks the routing in Claude Code. Once
   the private companion's pins have moved to the release and its marketplace shows the new commit
   synced, the owner tries requests on claude.ai, each in a new chat, and a miss is fixed or
   the pins moved back at once. The session gives the owner the requests to try: for each
   changed module, a request worded as a person would ask, the skill and module it should
   reach, and what a pass looks like, plus one near miss it shouldn't take.
   `uv run skillcheck --tries <module>` writes the list from the module's trigger tests, and
   the results are recorded in `docs/decisions.md`. claude.ai can't be driven by a program, and
   the owner chose these tries over an API run that would cost money (2026-10-16). How many to
   run is the owner's call each time: for `coding`, one well-chosen try (2026-10-26).
6. **Frontmatter.** Spec fields only, and the name matches the directory. The description says
   when to load the skill and what it does, in the third person, its main use first, with
   distinctive trigger words rather than a keyword list, in 250 characters or fewer. It names
   the situations its modules cover, so a request for any of them loads it. Claude Code lists
   every skill's name and description within a budget, and past it the skills used least keep
   only their names, so the name says what the skill is for. `skillcheck` enforces the cap, and
   holds the whole listing to room for 28 skills: coverage grows by modules.
7. **Shape.** A skill is a router and its modules.
   - **`SKILL.md`,** under 500 lines and 20,000 characters: the situations it loads for, what
     applies to every module, and a section headed `Modules` with a table, `Module | Read it for`,
     one row per module, each starting with a link to `references/<module>.md`. It ends with the
     section every skill shares, `When something here is wrong`, which tells the model to say in a
     sentence whether a problem a person raises is the skill's fault, and to draft a full report
     when it is. The text lives once, in `src/skillcheck/core/reporting.py`; `--new` writes it. It
     reports to the catalog's issues page, or, where the catalog's `owner` names an email address,
     by email to it: a company catalog's readers often can't open its issues.
   - **A module,** `references/<module>.md`, stands alone, and holds every part of its story
     under these headings, so it can move to another skill whole: `Rules`, `Mistakes`, `Audit`
     (each check, what to look for, its severity in the standard's status words, and the fix),
     `Why` (for each rule that matters, the advice, the reason, what other projects do and why,
     what each choice costs, and when to choose differently), `Facts` and `Sources` (each
     source with its license). It opens with one line on when to read it, and a table of
     contents once it passes 300 lines. It stays within 16,000 characters, aiming at 15,000:
     claude.ai's file viewer drops the middle of a longer file (the owner's test, 2026-10-26),
     which once cut a module's Mistakes, Audit and Why. Trim it, or split it by topic.
     `skillcheck` fails a module over the limit.
   - **One level deep:** a module never sends the reader on to another file, by link or by
     naming it. It names another module in words, by its name. Naming a fact by its ID is the
     one exception, because a fact is looked up, not read on to.
   - **One home:** a module's name is unique across the repository and never changes, and a
     skill made of modules holds no other Markdown in `references/`. Its `ROADMAP.md` row names
     its skill.
   - **Links to what goes with it,** in `docs/module-links.jsonl`, one line a pair: 3 for a module
     to read first, 2 for one usually needed with it, 1 for see also, and a reason in a few words.
     Be strict, because each strong link is something more to read: at most three at 3 and six at 2.
     `uv run skillcheck --links` then writes each skill's `assets/related.md`, both ways round. The
     `links` rule fails a module nothing links, a circle of things to read first, and a page that's
     out of date.

   `skillcheck` checks the headings, the limit and the one home, and that no section is empty; a
   reviewer checks the rest. Every skill is made of modules except the
   standard's, which keeps the standard in one versioned file beside its reference files, and has
   one module, `keeping-current`.
8. **Every link resolves and every example works.** Each code example compiles, lints or runs
   under its language's own tools: `uv run skillcheck --examples`, which CI runs, covers the
   languages its docstring lists, and the author runs any other by hand. A block that's
   wrong on purpose takes `<!-- example: unchecked, <reason> -->` on the line before it.
9. **Trigger evaluations.** Each module has `tests/fixtures/modules/<module>.json`, with requests
   that should reach it and near misses that belong to another module or skill. `skillcheck`
   requires both kinds. `uv run skillcheck --triggers <module>` asks Claude Code each one and
   names each that missed; each is a model call, so it runs by hand. These requests decide the
   boundaries: a module spins off into a skill
   of its own, two skills merge, or a module moves, by the rules in the roadmap.
10. **Catalog, roadmap, README.** List the skill in exactly one plugin entry. Set its
    `ROADMAP.md` row, and each built module's row, to `shipped`, and add the skill to the
    README's skill table. Then run
    `uv run skillcheck .` and `npx --no-install claude plugin validate --strict .`.
11. **Record it.** Add a line under `[Unreleased]` in `CHANGELOG.md` and set `metadata.reviewed`
    to today's date.
12. **The old copy.** A rebuilt skill keeps its old skill's name where the old name still fits its
    scope. Before the pull request that ships it merges, the session names the old copy on the
    owner's claude.ai account, and every skill there that depends on it, found by searching the
    synced copies under `~/.claude/skills/synced/` for its name, saying for each whether it would
    break or only names the old one. The owner deletes the old copy and decides which of those to
    delete too, since the owner's own settings delete an uploaded skill but can't turn it off (the
    owner, 2026-10-16). The owner deletes it in the organization library's inventory as well, since
    deleting their own copy left the library's installed for everyone, and colleagues get the
    successor from this repository's plugins. The merge waits for their word. Otherwise the old copy
    loads beside the new one under a prefix, in chat and in cloud sessions.
13. **Scripts.** A script the skill runs lives in its `scripts/`, and its tests in `tests/`,
    which CI runs. Each test names the script's file, as `tests/test_check_report.py` names
    `check_report.py`, or imports it. `skillcheck` warns of a script no test names or imports.
    The warning fails nothing, since a test can reach a script in ways a search can't see.
14. **Drafts.** A skill its owner hasn't accepted yet carries `status: "draft"` under
    `metadata` in its frontmatter, never the word DRAFT in its description or title, which
    `skillcheck` fails, as it fails any other status. `metadata` is the spec's own map of
    strings, which claude.ai accepts, as it accepts `metadata.reviewed`. `skillcheck` names
    each draft in its summary and fails none. A draft stops being one when all three hold:
    `skillcheck` reports nothing on it, its trigger tests have passed (`--triggers <name>`),
    and its owner says so. The commit that removes the mark quotes the owner's word with its
    date. Here, merging can ship a skill (item 5), so the mark comes off before the merge.

**A repository's own skills,** under its `.claude/skills/`, ship in no catalog.
`skillcheck --project` checks them from the repository's root, by every rule above but four:
no catalog, roadmap or README lists them; the reporting section is optional, since a session
using one is in the repository that fixes it, and fails only while it holds the placeholder
`--new` writes; the rationale file is optional, since such a skill points to its repository's
own records for its reasons; and cited commits go unchecked. Its trigger tests live in
`.claude/tests/fixtures/`, its scripts' tests in the repository's `tests/` or `test/`, and the
paths it prints start from `.claude/`. It also works with `--due`, `--verify`, `--examples`,
`--triggers` and `--tries`. It's a flag, not detected, for the reason in `docs/decisions.md`
(2026-11-24). A repository runs it in CI from a release that has it, with no finding
expected:

```sh
uvx --from "git+https://github.com/<owner>/claude-code-skills@<tag>" skillcheck --project
```

This repository's CI runs it on its own steward skill.
