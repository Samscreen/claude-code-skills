# claude-code-skills

The owner's master reference for AI coding agents, their skills, and coding practice in general:
installable skills for setting up, auditing and keeping repositories current, the checks behind
them, and the research they rest on. The skills use the open Agent Skills format, so they work in
Claude and in [other AI tools](#in-other-ai-tools), for Windows 11 and Linux, at home and at work.

Anyone may install, test or improve it. [CONTRIBUTING.md](CONTRIBUTING.md) says what the skills
can and can't do, how to try them on purpose, how to report a problem, and how to send a change.

## Install

In Claude Code:

```text
/plugin marketplace add Samscreen/claude-code-skills
/plugin install standards@claude-code-skills
/plugin install engineering@claude-code-skills
```

The third plugin, `personal`, holds the owner's own skills, `linux-gaming` and `optical-discs`.
Install it with `/plugin install personal@claude-code-skills` if you want them.

Before 0.1.1 the marketplace was called `rmccann-skills`. If you added it under that name,
run `/plugin marketplace remove rmccann-skills`, then add it again as above.

In Claude Code's cloud sessions, which don't install a repository's plugins, add the lines in
the latest release's
[`cloud-setup.sh`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/cloud-setup.sh)
to the end of the environment's setup script. They install a hook that copies the newest
release's skills into `~/.claude/skills` as each session starts, so no upload is needed. From
0.1.21, the hook installs a release only when its signed attestation names the archive and this
repository's release workflow; it checks the signature itself with `gh` where `gh` is installed,
and refuses a release older than the one it has. An environment set up before 0.1.21 keeps its
older hook until the lines are replaced. Delete any copy of these skills uploaded to claude.ai
first, or it loads beside them under a prefix.

On claude.ai, add this repository as a personal plugin marketplace, turn on Sync
automatically, and install the plugins. The sync reads this repository's `main` branch, not
its releases, so a change reaches the account at the next sync after it merges. That was seen
on 2026-10-26, when `coding` loaded on claude.ai before any release carried it.

### In other AI tools

Codex, GitHub Copilot, Cursor, Gemini CLI, Antigravity and opencode all read skills from
`.agents/skills` in your home folder (each one's documentation, read 2026-12-27). Download the latest
release's [`skills.zip`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip)
to `Downloads`, then unpack it there. On Linux:

```bash
mkdir -p ~/.agents/skills && unzip -o ~/Downloads/skills.zip -x release.json -d ~/.agents/skills
```

On Windows, in PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Expand-Archive -Force "$HOME\Downloads\skills.zip" "$HOME\.agents\skills"
```

Or, with GitHub's command line 2.90 or later, one command on either system does the same from the latest release, and
`gh skill update --all` brings a newer one. GitHub calls it a preview, and it was tried here from a local copy only:

```bash
gh skill install Samscreen/claude-code-skills --all --agent universal --scope user
```

Nothing updates the unpacked copy for you: run it again for a newer release. A skill dropped from a release
stays until you delete its folder. Start the tool again and ask it to list its skills. Two tools need more:

- **Codex** shows its model each skill's name and no description, so it may not pick one by itself. Name
  the skill, or add `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.
- **A chat app with no skills:** attach a skill's `SKILL.md` and the module that fits the question.

Codex, Gemini CLI, Copilot's command line and opencode each listed all 20 skills this way on
2026-12-27, on Linux. The commands for Windows haven't been run on Windows.

### For an organization

The one route that reaches every surface is claude.ai's: an Owner adds the marketplace under
**Organization settings > Plugins & skills > Add > Sync from GitHub** and sets each plugin's
**Default access** to **Installed by default** or **Required**. Members then have the plugins
in the claude.ai app, in Cowork, in cloud sessions, and in Claude Code signed in to claude.ai,
where they load as `<name>@synced`. That sync takes only a private or internal repository
([hosting a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), read
2026-11-18), so the organization syncs a private catalog of its own, whose entries pin these
plugins to one release by tag and commit. A pull request there moves the pins after each release,
and until it merges, members keep the release before.

For Claude Code alone, an Owner can instead set managed settings, in claude.ai's
**Organization settings > Claude Code > Managed settings** or a `managed-settings.json` that IT
deploys:

```json
{
  "extraKnownMarketplaces": {
    "claude-code-skills": {
      "source": { "source": "github", "repo": "Samscreen/claude-code-skills" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "standards@claude-code-skills": true,
    "engineering@claude-code-skills": true
  }
}
```

`true` installs and turns a plugin on for every member, and `autoUpdate`, off by default for a
marketplace like this one, brings each release ([Claude Code's plugin
docs](https://code.claude.com/docs/en/plugins/org.md), read 2026-11-18). Each install copies
only `skills/`, about 6 MB per plugin. Choose one route: a plugin turned on for the account also
loads in Claude Code as `<name>@synced`, beside a copy from the marketplace.

## Usage

Once the plugins are installed, ask the way you normally would. Your AI tool loads a skill when a
request matches what it's for. Some requests that load one:

- "Audit this repository before I release it."
- "This page takes four seconds to load. Why?"
- "Review this C# for security."
- "What preheat do I need to weld 1/2 inch AR400 to A36?"
- "Is this vendor's claim true?"

If an answer is wrong, say so in the same chat: every skill says how it should check itself
and draft a report for you.

To start another repository, attach the latest release's
[`KICKSTART.md`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/KICKSTART.md)
to a Claude Code session in that repository, or another coding agent's, with no message. It reads the repository, asks
only what it can't find out, and stops twice for answers before it changes anything. It also
reads the repository's GitHub settings, and lists each one to change with where it is. The
same release's `ruleset-default-branch.json` and `ruleset-release-tags.json` import under
Settings, Rules, Rulesets, from the New ruleset menu.

To check another repository's prose against the house style, follow the house-style skill's
[`prose-check` module](skills/house-style/references/prose-check.md).

## Skills

| Skill | Plugin | What it helps with |
|---|---|---|
| [`project-bootstrap-and-audit`](skills/project-bootstrap-and-audit/SKILL.md) | `standards` | Sets up a new repository, or audits an existing one, against the PROJECT-BOOTSTRAP-AND-AUDIT standard (v0.53.0), and stops twice for your answers. Also finds what's out of date and proposes the updates |
| [`coding`](skills/coding/SKILL.md) | `engineering` | Writing, fixing and reviewing code: Python, TypeScript, HTML and CSS, C#, PowerShell, Bash, C, C++, Go, Rust, Java, Kotlin, PHP, Ruby, VBA and older languages, with errors, logging, settings, dates and languages, and shipping programs on Windows and Linux |
| [`performance`](skills/performance/SKILL.md) | `engineering` | Making programs faster, smaller and lighter: finding the slow part, every core or one, memory, start-up, web pages, caches and benchmarks, and proof that fast code still gives the same answers |
| [`testing`](skills/testing/SKILL.md) | `engineering` | Tests that can be trusted: strategy and data, proving a check can fail, flaky and screenshot tests, load tests, tests AI agents write, and runs on real hardware |
| [`git-workflows`](skills/git-workflows/SKILL.md) | `engineering` | Commits, branches, pull requests, conflicts, CI, hooks, leaked secrets, releases, versions, keeping a fork, and trying a change on a few people first |
| [`architecture`](skills/architecture/SKILL.md) | `engineering` | Where files go, designing systems and APIs, recording decisions, and moving off old systems a piece at a time |
| [`data`](skills/data/SKILL.md) | `engineering` | SQL and databases, SQL Server first, a reporting copy of an ERP's data, and searching a company's documents |
| [`security`](skills/security/SKILL.md) | `engineering` | Threat models, sign-in, cryptography, dependencies and the supply chain, privacy law, and software licenses |
| [`agent-engineering`](skills/agent-engineering/SKILL.md) | `engineering` | AI agents: context files, skills, hooks, prompt injection, agents that review each other, choosing a hosted or local model, and what AI costs |
| [`user-experience`](skills/user-experience/SKILL.md) | `engineering` | How a program behaves for the person using it: layout, wording, forms, tables, shortcuts, settings, help, wall displays, crash reports and feedback |
| [`visual-design`](skills/visual-design/SKILL.md) | `engineering` | How interfaces, charts and documents look: color, type, dark mode, which chart fits which data, and accessibility to WCAG 2.2 AA |
| [`house-style`](skills/house-style/SKILL.md) | `engineering` | One plain style for prose, Markdown and documentation, with the tools that check it |
| [`operations`](skills/operations/SKILL.md) | `engineering` | Running a small company's IT: Windows Server, Microsoft 365, email, payment fraud, backups, outages, phones, networks, data from shop machines, Linux beside Windows, containers, Kubernetes and the clouds |
| [`business-apps`](skills/business-apps/SKILL.md) | `engineering` | Word, Excel, PDF, Google Sheets, Epicor Kinetic and SOLIDWORKS: files written by code, workbooks people build, macros, data loads and reports, and automating Microsoft 365 |
| [`manufacturing`](skills/manufacturing/SKILL.md) | `engineering` | Metal fabrication: choosing plate, cutting, bending, welding, wire and screens, drawings and DXF files, bolts and finishes, quality, a glossary, and buying, guarding and maintaining machines |
| [`optimization-and-scheduling`](skills/optimization-and-scheduling/SKILL.md) | `engineering` | Schedules, rosters and lead times by solver or simple rule, with people's overrides, and checks that don't trust the solver |
| [`human-factors`](skills/human-factors/SKILL.md) | `engineering` | What a habit, workaround or double check is for, before a change removes it |
| [`research-and-decisions`](skills/research-and-decisions/SKILL.md) | `engineering` | Checking a report, quote or AI answer at its source, and choosing between options |
| [`linux-gaming`](skills/linux-gaming/SKILL.md) | `personal` | Windows games on Linux: Proton, anti-cheat, Bazzite, handheld PCs and fixes for common problems |
| [`optical-discs`](skills/optical-discs/SKILL.md) | `personal` | CDs, DVDs, Blu-rays and their drives, chiefly on Linux: ripping and proving it, rescuing, writing, and what a drive really does |

Each skill is made of modules, one for each subject, and the AI reads only the ones a request
needs. A skill's own page, linked above, lists its modules. [ROADMAP.md](ROADMAP.md) lists every skill and
module, shipped or planned, and [CHANGELOG.md](CHANGELOG.md) says what each release changed. Each
new one passes the review in [docs/authoring-a-skill.md](docs/authoring-a-skill.md).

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

Every dependency stays on its newest release. `uv run skillcheck --outdated` measures each one
against its registry: the packages in the lockfiles, the GitHub Actions, the tool and runtime
versions the workflows name, `.python-version`, and the ranges in `pyproject.toml`. A release
counts once it has been out three days, the wait Dependabot also keeps. The Freshness workflow
runs it every Monday too, in an issue of its own. Give it another repository's path to check
that one.

[docs/dependencies.md](docs/dependencies.md) maps what the repository is built from, runs on
and relies on: its languages, runtimes, tools, packages at their exact versions, GitHub Actions,
services, and the sources its facts cite. [bom.json](bom.json) holds the same map in CycloneDX
1.7, for other tools to read. `uv run skillcheck --bom` writes both, and
`uv run skillcheck --bom-check` names one that no longer matches. CI runs that check on every
pull request, so a Dependabot update fails it until a session regenerates the map in its branch.
The Freshness and Release workflows run it too.

Parity runs check how the skill behaves on sample repositories, before and after a change.
[docs/testing-the-skill.md](docs/testing-the-skill.md) says how to run one.

## Contributing

Report a problem as an issue, or a security problem through the Security tab. Send a change as
a pull request from a fork, after running the checks above; the owner reviews and merges each
one. [CONTRIBUTING.md](CONTRIBUTING.md) has the detail, including the rules CI checks and the
ones nothing checks.

## Releasing

1. In the pull request, set the new version in every catalog entry, and add its section to
   `CHANGELOG.md`. Its merge is what reaches Claude Code plugin installs, which take `main` once
   the version changes; the release that follows reaches cloud sessions with the hook.
2. Before the release, a session runs mutation testing on `src/skillcheck/core/`, as the owner
   decided on 2026-11-16, unless nothing there has changed since the last run. Each mutant that
   survives gets a test that kills it, or a line in `docs/decisions.md` saying why it changes
   nothing that matters. That run's entry says how it was set up, for the next one.
3. Once the pull request merges and CI passes on `main`, run the Release workflow from the
   Actions tab, with the version and the merge commit's full SHA.
4. After each release of the standard, and at least every three months, a session re-checks
   this repository against the standard, with the newest release's kickstart file, and sends
   the owner its report (the owner, 2026-11-16). What it raises waits for the owner's
   answers, as in any other run, and the release doesn't wait for it.

## Operations

To take a skill that gives wrong or harmful instructions out of circulation, follow
[docs/withdrawing-a-skill.md](docs/withdrawing-a-skill.md).

## Security

See [SECURITY.md](SECURITY.md).

## License

Apache-2.0; see [LICENSE](LICENSE). The standard keeps its own CC0-1.0 dedication, stated in its
file.
