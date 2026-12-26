# claude-code-skills

The owner's master reference for Claude Code, for Claude skills, and for coding practice in
general: installable skills for setting up, auditing and keeping repositories current, the
checks behind them, and the research they rest on.

Anyone may install, test or improve it. [CONTRIBUTING.md](CONTRIBUTING.md) says what the skills
can and can't do, how to try them on purpose, how to report a problem, and how to send a change.

## Install

In Claude Code:

```text
/plugin marketplace add Samscreen/claude-code-skills
/plugin install standards@claude-code-skills
/plugin install engineering@claude-code-skills
```

The third plugin, `personal`, holds the owner's own skills, `linux-gaming` and
`optical-discs`; install it
with `/plugin install personal@claude-code-skills` if you want them.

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

Once the plugins are installed, Claude Code loads a skill when a request matches what its
description says it's for. The skills are listed below.

To start another repository, attach the latest release's
[`KICKSTART.md`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/KICKSTART.md)
to a Claude Code session in that repository, with no message. It reads the repository, asks
only what it can't find out, and stops twice for answers before it changes anything. It also
reads the repository's GitHub settings, and lists each one to change with where it is. The
same release's `ruleset-default-branch.json` and `ruleset-release-tags.json` import under
Settings, Rules, Rulesets, from the New ruleset menu.

To check another repository's prose against the house style, follow the house-style skill's
[`prose-check` module](skills/house-style/references/prose-check.md).

## Skills

| Skill | Plugin | What it does |
|---|---|---|
| `project-bootstrap-and-audit` | `standards` | Sets up a new repository, or audits an existing one, against the PROJECT-BOOTSTRAP-AND-AUDIT standard (v0.52.3) |
| `agent-engineering` | `engineering` | Building, securing and running AI agents: AGENTS.md and CLAUDE.md, settings, hooks and Agent Skills, prompt injection and permissions, and agent sessions reviewing each other's work, closing rounds on evidence and stopping for a person; AI reviewers on pull requests, and whether their approval counts; locking down a coding agent; choosing a local or hosted model, what each provider keeps, and running local models safely; building agents on a framework, with limits, checks and approval; speech, images and video into a model, and speech out; and a session report that names the session and every skill set it can use, the same on every surface |
| `coding` | `engineering` | The contract every code change meets, then Python with its packaging and HTTP clients, TypeScript and JavaScript, HTML and CSS, response headers and new browser features, C# and .NET, Windows desktop programs from toolkit to signed installer, PowerShell, Bash, C with Meson or Microsoft's compiler, Go, Rust, C++ with CMake, Java, Kotlin, PHP, Ruby, and VBA in Office, plus errors, slow dependencies, logging and telemetry, caching, benchmarking, performance, settings, complexity and duplication in any language, legacy languages, and text, dates and time zones for every country: rules, common mistakes, review checks and the reasons for each, with dated facts |
| `git-workflows` | `engineering` | Commit messages and signatures, pull requests and the agents tending them, the merge strategy, conflicts, GitHub Actions CI and deploys, sorting issues, hooks, leaked secrets, `.gitignore` and large files, release tags, versions, changelogs, backports and support windows, and trying a change on a few people first, with flags, pilots and a way back, with the reasons for each and what other projects do |
| `house-style` | `engineering` | One style for prose and Markdown in every repository, and how to write and keep a project's documentation, with the reasons for each rule, and the Vale style, Markdown linter and CI jobs that check it |
| `testing` | `engineering` | Tests and checks a pass can be trusted from: proving a test, gate or grader can fail, checking results against an independent reference, scoring by the worst case, flaky tests, coverage and doubles, test strategy and test data, metamorphic and differential testing, tests AI agents write, screenshot tests and their false alarms, and unattended acceptance runs on hardware with fault injection, with the reasons for each |
| `user-experience` | `engineering` | How a desktop, web or command-line program behaves for its user: each platform's current design language and toolkit, the words on the screen, tables people work in all day, forms, changing a layout people know, keyboard shortcuts, many screens kept consistent, heuristic reviews with severity ratings, status that stays current, windows and dialogs that appear when they should, progress and notifications, settings with good defaults and one place each, command-line conventions, help that sits where it's needed, wall displays read from across a room, GUI tests by machine and with people, crash reports from other people's machines, the loop from user reports to safe fixes, and release notes the people who use it read |
| `visual-design` | `engineering` | How an interface, a chart or a document looks: design tokens built for CSS, charts and documents, dark mode, fonts and text size, contrast measured on the shipped color, never color alone, which chart fits which data, how much to show, dashboards, charting libraries with their versions and how active each is, charts for people who can't see them, and accessibility to WCAG 2.2 AA with the laws and tests behind it |
| `data` | `engineering` | SQL and relational databases, SQL Server first and PostgreSQL second: table design, parameterized queries in each language, migrations applied at deploy time and their tools' licenses, SQLFluff, indexes, window frames, compatibility levels, transaction retries, row-level security for tenants and encrypted connections; a reporting copy of a cloud ERP's data that never swaps a bad load for a good one; and searching a company's documents, with answers that cite the page and code that checks them |
| `architecture` | `engineering` | Where each file and folder goes: layouts by ecosystem, tests' places, feature or layer folders, naming, one repository or several, and moving files without losing history; designing APIs: REST, OpenAPI, GraphQL, gRPC, pagination, versioning, webhooks and OAuth; designing systems: a modular monolith or services, module boundaries, decision records, C4 and arc42, planning work for an agent, contract tests and refactoring; and moving off old systems a piece at a time |
| `security` | `engineering` | Threat modeling, authorization, security logging, and security review, code an AI wrote among it, against OWASP Top 10:2025, ASVS 5.0.0 and the CWE Top 25; passwords, passkeys, sessions and account recovery; fetching addresses users supply; algorithms, certificates and post-quantum key exchange; dependencies and the supply chain: installs, provenance, publishing and compromises; personal data, telemetry and what EU law asks of publishers; and software licenses |
| `operations` | `engineering` | Running, troubleshooting and hardening Windows Server and Active Directory, upgrades and domain sign-in included, Linux hosts, Docker images and Compose, Kubernetes, AWS, Azure and Google Cloud accounts, Microsoft 365 and Entra ID for a small company, backups that survive ransomware, someone leaving, email authentication, payment fraud and cyber insurance, in-house web tools on Windows, machine controllers on the shop network, working through outages, business phones and 911, Terraform and OpenTofu, and office or home networks, and reading their logs and crash dumps, with every change rehearsed or reversible |
| `human-factors` | `engineering` | Before a design, an automation or an optimization removes a step people take: finding what it's for, telling a purpose from a bias or a drift, keeping, changing or overriding it, and keeping facts apart from preferences |
| `research-and-decisions` | `engineering` | Finding out what's true and deciding on any subject: research framed by its decision, checking reports, quotes and vendor claims at their source, AI answers among them, sources that disagree, weak studies, choices that can and can't be undone, and a first week on a new subject |
| `business-apps` | `engineering` | Code that writes, fills or extends business applications: Word templates, with prompts split across runs, fields, the table of contents, numbered lists and change records; Excel workbooks from code, with formulas that open correctly, validation, dates and large files; Excel workbooks people build by hand, with inputs apart, check cells, accessibility and which Excel has which function; Office themes and charts written from code; PDFs from code that a screen reader can follow; Google Sheets workbooks and Apps Script, with limits, triggers, quotas, scopes and `clasp`; Epicor Kinetic directives, Functions, BAQs and REST API v2, its parts, revisions and methods, and its bulk loads, travelers and job costs; and SOLIDWORKS macros, custom properties, drawings and exports. Every result is checked by opening it |
| `optimization-and-scheduling` | `engineering` | Solvers and schedules with the people in them: choosing a solver, modeling rules as constraints, fatigue, fairness and re-planning, lead-time quotes from backlog and capacity, simple rules against a solver, people overriding the plan, how full to load a day, simulating a shop, and checking every plan without trusting the solver |
| `manufacturing` | `engineering` | Metal fabrication: choosing structural and abrasion-resistant plate (A36, A572-50, A514, AR grades and their brands) and what a purchase order states; plasma, oxyfuel and laser cutting and machining hard plate; press brake bending and rolling with K-factor tests and galvanized gauges; welding codes, WPS and PQR, preheat and heat input, dissimilar joints and fatigue; hardfacing and overlay plate; woven wire, perforated plate and screen hooks; spring wire, tool steel for tooling, plate rolling, 10 to 22 gauge sheet, punching and perforating, plastics forming, plasma and oxyfuel settings by thickness, and welding small wire, tool steel and thick AR plate; fabrication drawings and their tolerances; DXF files, nesting and release to the cutting table; bolts, galvanizing and paint; first-piece checks, gauges, bad parts and ISO 9001 in a small shop; buying a machine, guarding and locking it out, and finding its faults and keeping it running; and a glossary of the standard terms with US and international names, looked up by a script, with company maps onto its IDs kept in each company's own repository |
| `linux-gaming` | `personal` | Windows games on Linux: Proton and GE-Proton per game, ProtonDB and Steam Deck ratings, anti-cheat, Bazzite on desktops and handheld PCs with updates and rollback, ntsync, Lutris, Heroic and Bottles, gamescope and MangoHud, and documented fixes for common problems |
| `optical-discs` | `personal` | CDs, DVDs, Blu-rays and their drives, chiefly on Linux: ripping audio CDs and showing the copy is right; saving, rescuing, writing and storing DVD, Blu-ray and data discs, with the law on protected ones; what a drive really does, its speed, noise and vendor settings, and which commands are dangerous; testing any drive, working out an undocumented one, and recording what it does; and buying a drive, USB adapters and firmware |

More arrive one at a time, each through the review in
[docs/authoring-a-skill.md](docs/authoring-a-skill.md). [ROADMAP.md](ROADMAP.md) lists every skill
that is planned, with its status.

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
