# Contributing

This repository is public, and anyone may use, test or improve it. It's maintained by its owner,
[@rmccann-hub](https://github.com/rmccann-hub), who decides what's planned, and
reviews and merges every change from outside. The owner's own Claude sessions merge and release
their work once every check passes. This file says what the skills can and can't do, how to
try them, how to report a problem, and how to send a change.

## What's here

- **Skills** for Claude and other AI tools, shipped as three plugins, one ZIP file of every
  skill and one for each. A skill is a set of instructions the AI loads when a request matches what
  it's for. The README's [skill table](README.md#skills) lists each one and what it covers.
- **`skillcheck`**, the Python tool that checks the skills, the catalog and the records.
- **Research:** the prompts, and the dated results the skills' facts come from.
- **The plan,** in [ROADMAP.md](ROADMAP.md): every skill and module, shipped or planned.

## What the skills can do

- **Set up or audit a repository.** The standard's skill reads the repository, asks only what it
  can't find out, and stops twice for answers before it changes anything. It lists the GitHub
  settings to change, and where each one is.
- **Guide the work itself,** in Git and GitHub, code, tests, security, interfaces, operations,
  writing and the rest, with each rule's reason, what other projects do instead, and what each
  choice costs, so you can decide whether a rule fits.
- **Name their sources.** Every version, date and default carries its source, a quote, the
  date it was checked and a date to check it again by. A weekly job looks for the quote
  again. About one in nine is on a page or PDF a program can't read, and is checked by a person
  when it falls due.
- **Check themselves.** CI runs the tests, `skillcheck`, the prose check, a secret scan and
  Claude Code's own validator on every pull request.

## What they can't do

- **They don't replace review.** A skill guides an agent, and the agent can still be wrong. Read
  what it proposes before you accept it.
- **They don't change settings for you.** The standard's skill lists GitHub settings to change;
  you change them.
- **They assume GitHub and GitHub Actions.** Other forges have the same ideas under other names,
  which the skills don't spell out.
- **Some planned modules don't exist yet.** [ROADMAP.md](ROADMAP.md) marks each one `planned`,
  such as `python-web-apps`. Until one ships, the AI answers those requests without it.
- **On claude.ai, commands run in Claude's own sandbox, never on your computer.** A skill gives you
  the ones to run there yourself. Custom skills need code execution turned on in the account's
  settings.
- **They hold nothing company-specific.** A company's names, hosts and templates belong in that
  company's own repositories.

## Use it

The shipped skills are ready for real work. Use them the way you'd work anyway, and report what
goes wrong.

1. Install the plugins, as the README's [Install](README.md#install) section says, in Claude
   Code, on claude.ai or in another AI tool.
2. Use them on your own repositories, code and writing. Ask the way you normally would: "audit
   this repository", "why is my required check stuck", "review this C# for security" or "tidy
   this README" each load the skill that covers it.
3. To test one area on purpose, use the sample requests in
   [tests/fixtures/modules/](tests/fixtures/modules/), one file per module. Each request says
   whether it should reach that module (`"should_trigger": true`), or is a near miss that
   belongs elsewhere.

## Report a problem

The quickest way is to tell the AI, in the same chat, that something it said is wrong or
didn't work. Every skill tells it to answer your problem first, then to say in one sentence
whether the fault looks like the skill's, and why. When it is the skill's, it drafts a full
report for you to paste as an issue here. Check the draft before you post it.

To write one yourself, open an issue on this repository and choose *A problem with a skill*.
Its fields ask for what that draft holds: the skill and module, the version, where you used
it, your request word for word, the line that misled, what happened, and what's right with its
source. A fact's ID, such as `node20`, is in the module that holds it.

A security problem goes through the Security tab instead, as [SECURITY.md](SECURITY.md) says.
Please don't open a public issue for one.

## Send a change

### Set up

1. Fork the repository, and clone your fork.
2. Install what [Development](#development) lists, and run its commands once, to see them pass
   before you change anything.
3. Make a branch named `<kind>/<topic>`, such as `fix/gitignore-example`.

### Make the change

- **Know where it goes.** [AGENTS.md](AGENTS.md) says where each kind of content belongs. New
  coverage is a module of an existing skill. Only a new kind of situation gets a new skill.
  `uv run skillcheck --new-module <module> <skill>` writes a module's starting files, marked
  where they still need writing.
- **Follow the review.** Every new or rebuilt skill or module passes the review in
  [docs/authoring-a-skill.md](docs/authoring-a-skill.md).
- **Propose a change to the standard first.** Open an issue for any change to
  `skills/project-bootstrap-and-audit/references/`. It's applied on its own, once the owner
  approves it.

### What CI checks

CI runs the commands in [Development](#development): the tests at 100% coverage with none missing,
`ruff`, `skillcheck`, every example, the dependency map, the prose check and Claude Code's catalog
validator. Run them before you push. It also scans for secrets with gitleaks, checks that each
commit subject reads "area: summary", such as `git-workflows: fix the hook example`, and fails
while the pull request is on hold. GitHub's own CodeQL scan runs beside it.

### What nothing checks, so please keep to it

[AGENTS.md](AGENTS.md)'s *Conventions* lists the rules, and says which ones a check enforces.
The ones nothing checks matter most for a change from outside:

- **This repository is public.** Commit nothing owned by an employer, and no company's internal
  names, hosts or templates. Don't name a private repository you tried a skill on.
- **Other people's material comes in only under its license,** named in the skill and recorded
  in `docs/decisions.md`.
- **A fact that can go stale carries its source and the date you checked it.** Don't write a
  version or a date from memory.

### Open the pull request

Open it against `main` from your fork. Say what changes and why, how you tested it with the
commands and what they showed, and what you left out. GitHub asks the owner to approve the
first workflow runs from a fork, so CI may wait for that. The owner reviews it and merges it
with a merge commit, the only method allowed, so your commits keep their IDs.

## Working with Claude Code

`AGENTS.md`, through `CLAUDE.md`, loads in every Claude Code session in this repository, so a
session follows the same rules you do. Ask it to run the checks above before it pushes, and read
its diff before you open the pull request. `.claude/settings.json` turns off the plugins' copies
of this repository's own skills, so a session works on the files here, not on an installed copy.

## Development

You need [uv](https://docs.astral.sh/uv/) 0.14.0 or later, the version CI pins in
`.github/workflows/ci.yml`. It installs the Python version named in `.python-version`. You also
need Node.js, to run Claude Code's own catalog validator.

```sh
uv sync --locked
uv run pytest
uv run ruff check
uv run ruff format --check
uv run skillcheck .
uv run skillcheck --project
uv run skillcheck --examples   # needs pwsh and clang
uv run skillcheck --bom-check
npm ci
npx --no-install claude plugin validate --strict .
```

The prose check runs [Vale](https://vale.sh) with the house-style skill's own style, from its
source here. Install Vale at the version `.github/workflows/prose.yml` names, then:

```sh
vale sync
git ls-files -z '*.md' | xargs -0 vale
```

Each skill's dated facts carry their source and a date to check them again by.
`uv run skillcheck --due` lists the facts that are due, and `uv run skillcheck --verify` looks
for each quote at its source, over the network. The Freshness workflow runs both every Monday,
with the dependency map's check below, and keeps one issue open while anything is due.

Dependencies are kept on their newest release. `uv run skillcheck --outdated` names each one that
has fallen behind, measured against its registry: the packages in the lockfiles, the GitHub Actions,
the tool and runtime versions the workflows name, `.python-version`, and the ranges in
`pyproject.toml`. A release counts once it has been out three days, the wait Dependabot also keeps.
The Freshness workflow runs it every Monday too, in an issue of its own. Give it another
repository's path to check that one.

[docs/dependencies.md](docs/dependencies.md) maps what the repository is built from, runs on
and relies on: its languages, runtimes, tools, packages at their exact versions, GitHub Actions,
services, and the sources its facts cite. [bom.json](bom.json) holds the same map in CycloneDX
1.7, for other tools to read. `uv run skillcheck --bom` writes both, and
`uv run skillcheck --bom-check` names one that no longer matches. CI runs that check on every
pull request, so a Dependabot update fails it until a session regenerates the map in its branch.
The Freshness and Release workflows run it too.

Parity runs check how the skill behaves on sample repositories, before and after a change.
[docs/testing-the-skill.md](docs/testing-the-skill.md) says how to run one.

## Releasing

1. In the pull request, set the new version in every catalog entry, and add its section to
   `CHANGELOG.md`. Its merge is what reaches Claude Code plugin installs, which take `main` once
   the version changes; the release that follows reaches cloud sessions with the hook. Record the
   release in `docs/decisions.md`, and run `uv run skillcheck --bom` last: a stale dependency map
   stops the release.
2. Before the release, a session runs mutation testing on `src/skillcheck/core/`, as the owner
   decided on 2026-11-16, unless nothing there has changed since the last run. Each mutant that
   survives gets a test that kills it, or a line in `docs/decisions.md` saying why it changes
   nothing that matters. That run's entry says how it was set up, for the next one. When a check
   is new or stricter, run the unreleased `skillcheck` on the private companion too: its CI takes
   the new check when its pins move, and one would have failed it 72 times.
3. Once the pull request merges and CI passes on `main`, run the Release workflow from the
   Actions tab, with the version and the merge commit's full SHA.
4. Check the tag, the release page, and `gh attestation verify` on one of its files. Then move
   the private companion's pins to the release: the organization's claude.ai marketplace gets
   nothing until that merges.
5. After each release of the standard, and at least every three months, a session re-checks
   this repository against the standard, with the newest release's kickstart file, and sends
   the owner its report (the owner, 2026-11-16). What it raises waits for the owner's
   answers, as in any other run, and the release doesn't wait for it.

## License

Contributions are under the repository's license, as section 5 of [LICENSE](LICENSE) says:
Apache-2.0, or CC0-1.0 for the standard's own file.
