# claude-code-skills

This repository teaches AI coding tools how to do a piece of work well: write code, review it, run
a small company's IT, weld plate, plan a schedule, or set up a repository from nothing. Each
subject is a module of rules, the reason for each rule, and dated facts that name their source.
They work in Claude, Codex, Copilot, Gemini CLI, Cursor and
[other AI tools](docs/installing.md#other-ai-tools), on Windows 11 and Linux, at home and at work.

It's the owner's master reference, and anyone may use, test or improve it.

**On this page:** [How it works](#how-it-works) · [Install](#install) · [Usage](#usage) ·
[Skills](#skills) · [What comes next](#what-comes-next) · [Where to look](#where-to-look) ·
[Development](#development) · [Operations](#operations) · [Security](#security) ·
[License](#license)

## How it works

You ask the way you always do. Your AI tool sees one short description of each skill, opens the
skill that fits, and reads the module that answers. The rest stays unread, so a large collection
doesn't fill the AI's memory.

```mermaid
flowchart LR
    ask["You ask: why is this page slow?"] --> list["Your AI tool compares it with each skill's description"]
    list --> skill["It opens one skill: performance"]
    skill --> table["The skill's table names the module to read"]
    table --> module["It reads that module: rules, reasons and sourced facts"]
    module --> answer["It answers, or does the work"]
```

Facts go stale, so each one is checked at its source before it goes in, and again by a set date:

```mermaid
flowchart LR
    prompt["Research, or a reader's report"] --> check{"Does the source say it?"}
    check -->|"yes"| fact["A fact in a module: source, quote, date checked, date to check again"]
    check -->|"no"| out["Corrected, or left out"]
    fact --> weekly{"Each Monday: is it due, and is the quote still there?"}
    weekly -->|"it holds"| fact
    weekly -->|"due or gone"| issue["An issue opens"]
    issue --> check
```

## Install

In Claude Code:

```text
/plugin marketplace add Samscreen/claude-code-skills
/plugin install standards@claude-code-skills
/plugin install engineering@claude-code-skills
```

In Codex, Copilot, Cursor, Gemini CLI, Antigravity or opencode, on Linux: download
[`skills.zip`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip)
to `Downloads`, then unpack it where they all look:

```bash
mkdir -p ~/.agents/skills && unzip -o ~/Downloads/skills.zip -x release.json -d ~/.agents/skills
```

[docs/installing.md](docs/installing.md) has the rest: Windows, claude.ai, Claude Code's cloud
sessions, a whole organization, the third plugin, and how each copy is updated.

## Usage

Once they're installed, ask the way you normally would. Some requests that load a skill:

| You ask | What answers |
|---|---|
| "Audit this repository before I release it." | `project-bootstrap-and-audit` |
| "This page takes four seconds to load. Why?" | `performance` |
| "Review this C# for security." | `coding`, then `security` |
| "What preheat do I need to weld 1/2 inch AR400 to A36?" | `manufacturing` |
| "Is this vendor's claim true?" | `research-and-decisions` |

If an answer is wrong, say so in the same chat: every skill says how it should check itself
and draft a report for you.

**To set up or audit a repository,** attach the latest release's
[`KICKSTART.md`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/KICKSTART.md)
to a Claude Code session in that repository, or another coding agent's, with no message. It reads
the repository, asks only what it can't find out, and stops twice for answers before it changes
anything. It also reads the repository's GitHub settings, and lists each one to change with where
it is. The same release's `ruleset-default-branch.json` and `ruleset-release-tags.json` import
under Settings, Rules, Rulesets, from the New ruleset menu.

**To check a repository's prose** against the house style, follow the house-style skill's
[`prose-check` module](skills/house-style/references/prose-check.md).

## Skills

Find the kind of work you're doing. Each skill's page lists its modules and when to read each.

### Set up a repository and work with AI agents

| Skill | Plugin | What it helps with |
|---|---|---|
| [`project-bootstrap-and-audit`](skills/project-bootstrap-and-audit/SKILL.md) | `standards` | Sets up a new repository, or audits an existing one, against the PROJECT-BOOTSTRAP-AND-AUDIT standard (v0.53.0), and stops twice for your answers. Also finds what's out of date and proposes the updates |
| [`agent-engineering`](skills/agent-engineering/SKILL.md) | `engineering` | AI agents: context files, skills, hooks, prompt injection, agents that review each other, choosing a hosted or local model, and what AI costs |
| [`git-workflows`](skills/git-workflows/SKILL.md) | `engineering` | Commits, branches, pull requests, conflicts, CI, hooks, leaked secrets, releases, versions, keeping a fork, and trying a change on a few people first |

### Build software

| Skill | Plugin | What it helps with |
|---|---|---|
| [`coding`](skills/coding/SKILL.md) | `engineering` | Writing, fixing and reviewing code: Python, TypeScript, HTML and CSS, C#, PowerShell, Bash, C, C++, Go, Rust, Java, Kotlin, PHP, Ruby, VBA and older languages, with errors, logging, settings, dates and languages, and shipping programs on Windows and Linux |
| [`architecture`](skills/architecture/SKILL.md) | `engineering` | Where files go, designing systems and APIs, recording decisions, and moving off old systems a piece at a time |
| [`data`](skills/data/SKILL.md) | `engineering` | SQL and databases, SQL Server first, a reporting copy of an ERP's data, and searching a company's documents |
| [`security`](skills/security/SKILL.md) | `engineering` | Threat models, sign-in, cryptography, dependencies and the supply chain, privacy law, and software licenses |
| [`testing`](skills/testing/SKILL.md) | `engineering` | Tests that can be trusted: strategy and data, proving a check can fail, flaky and screenshot tests, load tests, tests AI agents write, and runs on real hardware |
| [`performance`](skills/performance/SKILL.md) | `engineering` | Making programs faster, smaller and lighter: finding the slow part, every core or one, memory, start-up, web pages, caches and benchmarks, and proof that fast code still gives the same answers |

### Make it clear and usable

| Skill | Plugin | What it helps with |
|---|---|---|
| [`user-experience`](skills/user-experience/SKILL.md) | `engineering` | How a program behaves for the person using it: layout, wording, forms, tables, shortcuts, settings, help, wall displays, crash reports and feedback |
| [`visual-design`](skills/visual-design/SKILL.md) | `engineering` | How interfaces, charts and documents look: color, type, dark mode, which chart fits which data, and accessibility to WCAG 2.2 AA |
| [`house-style`](skills/house-style/SKILL.md) | `engineering` | One plain style for prose, Markdown and documentation, with the tools that check it |

### Run a company and its shop floor

| Skill | Plugin | What it helps with |
|---|---|---|
| [`operations`](skills/operations/SKILL.md) | `engineering` | Running a small company's IT: Windows Server, Microsoft 365, email, payment fraud, backups, outages, phones, networks, data from shop machines, Linux beside Windows, containers, Kubernetes and the clouds |
| [`business-apps`](skills/business-apps/SKILL.md) | `engineering` | Word, Excel, PDF, Google Sheets, Epicor Kinetic and SOLIDWORKS: files written by code, workbooks people build, macros, data loads and reports, and automating Microsoft 365 |
| [`manufacturing`](skills/manufacturing/SKILL.md) | `engineering` | Metal fabrication: choosing plate, cutting, bending, welding, wire and screens, drawings and DXF files, bolts and finishes, quality, a glossary, and buying, guarding and maintaining machines |
| [`optimization-and-scheduling`](skills/optimization-and-scheduling/SKILL.md) | `engineering` | Schedules, rosters and lead times by solver or simple rule, with people's overrides, and checks that don't trust the solver |

### Decide, and work with people

| Skill | Plugin | What it helps with |
|---|---|---|
| [`research-and-decisions`](skills/research-and-decisions/SKILL.md) | `engineering` | Checking a report, quote or AI answer at its source, and choosing between options |
| [`human-factors`](skills/human-factors/SKILL.md) | `engineering` | What a habit, workaround or double check is for, before a change removes it |

### At home

| Skill | Plugin | What it helps with |
|---|---|---|
| [`linux-gaming`](skills/linux-gaming/SKILL.md) | `personal` | Windows games on Linux: Proton, anti-cheat, Bazzite, handheld PCs and fixes for common problems |
| [`optical-discs`](skills/optical-discs/SKILL.md) | `personal` | CDs, DVDs, Blu-rays and their drives, chiefly on Linux: ripping and proving it, rescuing, writing, and what a drive really does |

## What comes next

The next modules cover testing features that use AI, building MCP servers, small web and desktop
programs in Python, taking in messy files, statistics from small samples, turning a spreadsheet
into a tool, Linux PCs at work, work instructions, and stock planning. Each waits for its research
to be run, so none has a date. [ROADMAP.md](ROADMAP.md#where-things-stand) says what each planned
item is waiting for.

## Where to look

For a person or an AI agent with a question this page doesn't answer:

| Question | File |
|---|---|
| Which module covers a subject? | The skill's `SKILL.md`, linked in the tables above |
| How do I install or update them? | [docs/installing.md](docs/installing.md) |
| What's planned, and what is it waiting for? | [ROADMAP.md](ROADMAP.md) |
| What changed in a release? | [CHANGELOG.md](CHANGELOG.md) |
| Why was something decided? | [docs/decisions.md](docs/decisions.md), and [docs/archive.md](docs/archive.md) for older ones |
| What rules does a change here follow? | [AGENTS.md](AGENTS.md) |
| How do I report a problem or send a change? | [CONTRIBUTING.md](CONTRIBUTING.md) |
| What must a new skill or module pass? | [docs/authoring-a-skill.md](docs/authoring-a-skill.md) |
| What is this built from? | [docs/dependencies.md](docs/dependencies.md), or [bom.json](bom.json) in CycloneDX |
| Where did a fact come from? | Its row in the module's Facts section, then [research/](research/README.md) |

## Development

You need [uv](https://docs.astral.sh/uv/) and Node.js. These run the main checks:

```sh
uv sync --locked
uv run pytest
uv run skillcheck .
```

[CONTRIBUTING.md](CONTRIBUTING.md#development) has the versions, every other check, how to send a
change, and how a release is made.

## Operations

To take a skill that gives wrong or harmful instructions out of circulation, follow
[docs/withdrawing-a-skill.md](docs/withdrawing-a-skill.md).

## Security

Report a problem privately, through this repository's Security tab. [SECURITY.md](SECURITY.md)
says what's in scope.

## License

Apache-2.0; see [LICENSE](LICENSE). The standard keeps its own CC0-1.0 dedication, stated in its
file.
