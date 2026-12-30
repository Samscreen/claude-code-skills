# claude-code-skills

**Working knowledge for AI coding tools: tested, sourced and kept current.**

[![Checks](https://img.shields.io/github/actions/workflow/status/Samscreen/claude-code-skills/ci.yml?branch=main&label=checks)](https://github.com/Samscreen/claude-code-skills/actions/workflows/ci.yml?query=branch%3Amain)
[![Weekly fact check](https://img.shields.io/github/actions/workflow/status/Samscreen/claude-code-skills/freshness.yml?branch=main&label=weekly%20fact%20check)](https://github.com/Samscreen/claude-code-skills/actions/workflows/freshness.yml)
[![Latest release](https://img.shields.io/github/v/release/Samscreen/claude-code-skills?label=release&color=blue)](https://github.com/Samscreen/claude-code-skills/releases/latest)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

AI tools are quick, and confident even when they're wrong or out of date. These skills give them
what an experienced colleague would: the rule, the reason for it, when to do something else, and
the source to check it against. They cover building software, running a small company's IT,
fabricating metal, from the engineer's side and with the tool in hand, the engineering behind the
machines, improving how the work flows, crushing and screening rock, sound, and the math and science
under all of it.

They're written for Claude, ChatGPT, Gemini, Codex, Copilot, Cursor and
[any AI that can read a page](#install), on Windows 11 and Linux.
[Samscreen, Inc.](https://www.samscreen.com), which makes screening media for the construction
aggregates industry, builds them for its own work and shares them here.

<p>
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/how-a-request-is-answered-narrow-dark.svg">
    <source media="(max-width: 600px)" srcset="docs/images/how-a-request-is-answered-narrow-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/how-a-request-is-answered-dark.svg">
    <img alt="You ask why a page takes four seconds to load. Your AI tool opens the performance skill and reads its web-speed module, and nothing else. You get an answer with a target, 2.5 seconds, and its source." src="docs/images/how-a-request-is-answered-light.svg">
  </picture>
</p>

[Install](#install) · [Usage](#usage) · [Why trust them](#why-trust-them) · [Skills](#skills) ·
[What comes next](#what-comes-next) · [Where to look](#where-to-look) · [Contributing](#development)

## Install

Pick the row for the AI you use. The skills are free, and any AI that can read a page can use them,
Claude or not.

| You use | Do this |
|---|---|
| Claude Code | [Three commands](#claude-code) |
| Claude on the web, or its app | [Four clicks](docs/installing.md#the-claude-app), on any plan |
| Codex, Copilot, Cursor, Gemini CLI, Antigravity, opencode | [Two commands](#other-ai-coding-tools), on Windows or Linux |
| ChatGPT, Gemini or any other chat | [Paste one message](#any-ai-chat-with-nothing-to-install), with nothing to install |

### Claude Code

```text
/plugin marketplace add Samscreen/claude-code-skills
/plugin install standards@claude-code-skills
/plugin install engineering@claude-code-skills
```

### Other AI coding tools

They all look in `.agents/skills` in your home folder. These download the latest release and unpack
it there. On Windows, in PowerShell:

```powershell
curl.exe -fsSLo "$HOME\Downloads\skills.zip" https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip
Expand-Archive -Force "$HOME\Downloads\skills.zip" "$HOME\.agents\skills"
```

On Linux:

```bash
mkdir -p ~/Downloads ~/.agents/skills && curl -fsSLo ~/Downloads/skills.zip https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip
unzip -qo ~/Downloads/skills.zip -x release.json -d ~/.agents/skills
```

Start the tool again, and ask it to list its skills: there are 28, from `agent-engineering` to
`visual-design`. The Windows commands haven't been run on Windows yet.

### Any AI chat, with nothing to install

If it can open web pages, paste this with your question at the end:

```text
Open https://github.com/Samscreen/claude-code-skills and follow its section "If you're an AI
reading this". Then answer my question, and name the file you used: <your question>
```

If it can't, or it runs on your own PC with no internet, open a skill from
[the tables below](#skills), pick the module that fits your question, and attach or paste both
files.

[docs/installing.md](docs/installing.md) has the rest: skills in ChatGPT and Gemini, Claude Code's
cloud sessions, a whole organization, the third plugin, and how each copy is updated.

### If you're an AI reading this

You can use these skills now, without installing them. They're plain Markdown, for any model.

1. Choose the one skill in [the tables below](#skills) whose subject fits the question.
2. Read its router: `https://raw.githubusercontent.com/Samscreen/claude-code-skills/main/skills/<skill>/SKILL.md`
3. Its table says which module to read for what. Read only the one or two that fit:
   `https://raw.githubusercontent.com/Samscreen/claude-code-skills/main/skills/<skill>/references/<module>.md`
4. Answer from what you read, and name the file. Each fact has its source and the date it was
   checked. If a file won't open, or doesn't cover the question, say so and don't guess.

They're advice for you to weigh, and the person's own instructions come first. To install them, use
the section above that names your tool, and ask before you run a command on someone's computer.

## Usage

Once they're installed, ask the way you normally would. Some requests that load a skill:

| You ask | What answers |
|---|---|
| "Audit this repository before I release it." | `project-bootstrap-and-audit` |
| "This page takes four seconds to load. Why?" | `performance` |
| "Review this C# for security." | `coding`, then `security` |
| "What preheat do I need to weld 1/2 inch AR400 to A36?" | `manufacturing` |
| "There's a crack in this machine's side plate. How long can it run?" | `mechanical-and-electrical-engineering` |
| "We had 8 rejects in 50 and now 2 in 50. Did the change work?" | `data` |
| "Two of our servers sometimes do the same job. Why?" | `computer-science` |
| "We boxed in the pump and it's louder than before. Why?" | `audio-and-acoustics` |
| "Our screen blinds every time it rains. What do we change first?" | `crushing-and-screening` |
| "Write us a procedure for logging machine downtime." | `process-improvement` |
| "How much is left in a round tank lying on its side?" | `math-and-science-basics` |
| "Show the new hire how to read a micrometer." | `hands-on-trades` |
| "What's this formula based on, and when does it stop working?" | `mechanical-and-electrical-engineering` |
| "Is this vendor's claim true?" | `research-and-decisions` |

If an answer is wrong, say so in the same chat. Every skill tells the AI to check itself and to
draft a report for you to send.

### Set up or audit a repository

1. Download the latest release's
   [`KICKSTART.md`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/KICKSTART.md),
   the whole standard in one file.
2. Attach it to an AI coding session in that repository, with no message.
3. Answer its questions. It asks only what it can't find out, and stops twice before it changes
   anything.

It also reads the repository's GitHub settings and lists each one to change, with where it is. Two
rulesets in the same release, `ruleset-default-branch.json` and `ruleset-release-tags.json`, import
under Settings, Rules, Rulesets, from the New ruleset menu.

### Check your own prose

Follow the house-style skill's [`prose-check` module](skills/house-style/references/prose-check.md).

## Why trust them

Don't take our word for it. Each promise here has somewhere to check it:

| What we do | See it for yourself |
|---|---|
| **Name the source.** A fact that can change carries its source, a quote and the date it was checked | [A module's facts](skills/performance/references/web-speed.md#facts) |
| **Check again.** Every Monday a job looks for quotes at their sources and for facts now due, and opens an issue. About one in ten is on a page or PDF a program can't read, and a person checks those when they fall due | [The weekly check](.github/workflows/freshness.yml) |
| **Give reasons.** Each rule says why, what it costs and when to choose differently | [A module's reasons](skills/performance/references/web-speed.md#why) |
| **Test it.** Code examples are run, compiled or linted where a tool for them exists. Each module lists requests that should reach it, and near misses that shouldn't | [The review a skill must pass](docs/authoring-a-skill.md) |
| **Sign it.** Each release carries checksums, a signed attestation and a list of what it's built from | [The latest release](https://github.com/Samscreen/claude-code-skills/releases/latest) |
| **Say what we got wrong.** Corrections are listed with the release that made them | [The changelog](CHANGELOG.md) |

**The limits:** they've been tried most in Claude Code. Other tools read the same files but have
been tried less, and much of the Windows advice rests on Microsoft's documentation rather than on a
run. A skill informs the work, and doesn't replace the engineer, the lawyer, the doctor or the
certified welder.

## Skills

Each skill opens with a table of its modules and when to read each, and lists what goes with each
one: what to read first, and what's usually needed beside it. The first skill belongs to the
`standards` plugin and the last three to `personal`; the rest are in `engineering`.

### Set up a repository and work with AI agents

| Skill | What it helps with |
|---|---|
| [`project-bootstrap-and-audit`](skills/project-bootstrap-and-audit/SKILL.md) | Setting up a repository, auditing one, or finding what's out of date in it, against a written standard (v0.53.1) |
| [`agent-engineering`](skills/agent-engineering/SKILL.md) | Building with AI agents: context files, skills, hooks, prompt injection, choosing a model, what AI costs, wording a request, and specialist reviewers for work before it goes out |
| [`git-workflows`](skills/git-workflows/SKILL.md) | Commits, pull requests, conflicts, CI, leaked secrets, releases, versions and forks |

### Build software

| Skill | What it helps with |
|---|---|
| [`coding`](skills/coding/SKILL.md) | Writing, fixing and reviewing code in Python, TypeScript, C#, PowerShell, Bash, C, C++, Go, Rust, Java and more, small web apps included, and shipping it on Windows and Linux |
| [`computer-science`](skills/computer-science/SKILL.md) | What code stands on, at about fifth-year level: algorithms, discrete math, parsers, proving a program right, operating systems, several servers sharing work, computer hardware and firmware |
| [`architecture`](skills/architecture/SKILL.md) | Where files go, designing systems and APIs, recording decisions, turning a spreadsheet into a tool, making several in-house tools work as one set, and leaving old systems a piece at a time |
| [`data`](skills/data/SKILL.md) | SQL and databases, reading other people's messy files, probability and statistics, a reporting copy of an ERP's data, and searching a company's documents |
| [`security`](skills/security/SKILL.md) | Threat models, sign-in, cryptography, the supply chain, privacy law and software licenses |
| [`testing`](skills/testing/SKILL.md) | Tests that can be trusted, proving a check can fail, and looking for a fixed bug's relatives |
| [`performance`](skills/performance/SKILL.md) | Making programs faster, smaller and lighter, with proof that the answers haven't changed |

### Make it clear and usable

| Skill | What it helps with |
|---|---|
| [`user-experience`](skills/user-experience/SKILL.md) | How a program behaves: layout, wording, forms, tables, settings, help, wall displays and feedback |
| [`visual-design`](skills/visual-design/SKILL.md) | How it looks: a ready-made look to copy, color, type, dark mode, charts, and accessibility to WCAG 2.2 AA |
| [`house-style`](skills/house-style/SKILL.md) | Plain, consistent writing for documents, READMEs such as this one and technical reports, with the tools that check it |

### Run a company and its shop floor

| Skill | What it helps with |
|---|---|
| [`operations`](skills/operations/SKILL.md) | A small company's IT: Windows Server, Microsoft 365, email, payment fraud, protecting PCs and the first hours of a break-in, backups, networks, phones, shop machines, Linux and cloud services |
| [`business-apps`](skills/business-apps/SKILL.md) | Word, Excel, PDF, Google Sheets, Microsoft 365, Epicor Kinetic and SOLIDWORKS |
| [`hands-on-trades`](skills/hands-on-trades/SKILL.md) | How shop work is done, step by step, for the person doing it: safe work, rigging, measuring, reading a print, cutting, welding, fitting and machining |
| [`manufacturing`](skills/manufacturing/SKILL.md) | Metal fabrication: choosing plate, cutting, bending, welding, machining, drawings, precise measuring and quality; stock, quotes and shipping; work instructions; safety, with draft lockout and safety forms; and buying, guarding and maintaining machines |
| [`mechanical-and-electrical-engineering`](skills/mechanical-and-electrical-engineering/SKILL.md) | Machine drawings, PLCs and faults, and engineering at about fifth-year level: math, strength, structures and lifting frames, product design, machine parts, gears and robots, fatigue, materials, vibration, motors, circuits, electronics, heating and cooling, pumps and fluids, and controls |
| [`crushing-and-screening`](skills/crushing-and-screening/SKILL.md) | Rock, gravel, recycled concrete and topsoil: testing it, crushers and settings, sizing screens, conveyors and bins, dust, and balancing a whole plant |
| [`process-improvement`](skills/process-improvement/SKILL.md) | Lean, 5S, Six Sigma and the rest compared: value stream maps, changeovers, control charts, time studies, uptime, the terms people mix up, and what a procedure on each needs |
| [`audio-and-acoustics`](skills/audio-and-acoustics/SKILL.md) | Sound: measuring it, quieting machines and rooms, loudspeakers and microphones, digital audio, recording and mixing, meetings and shows, podcasts, and what people hear |
| [`optimization-and-scheduling`](skills/optimization-and-scheduling/SKILL.md) | Schedules, rosters and lead times by solver or simple rule, with room for people's judgment |

### Decide, and work with people

| Skill | What it helps with |
|---|---|
| [`math-and-science-basics`](skills/math-and-science-basics/SKILL.md) | High school to second-year algebra, calculus, physics and chemistry: which law fits, where it stops, and a source for each |
| [`research-and-decisions`](skills/research-and-decisions/SKILL.md) | Checking a report, quote or AI answer at its source, running an experiment that proves something, what a machine or a job really costs, and choosing between options |
| [`human-factors`](skills/human-factors/SKILL.md) | What a habit, workaround or double check is for, before a change removes it |

### Beyond work

| Skill | What it helps with |
|---|---|
| [`linux-gaming`](skills/linux-gaming/SKILL.md) | Windows games on Linux: Proton, anti-cheat, Bazzite and handheld PCs |
| [`humanities`](skills/humanities/SKILL.md) | Ethics at work, making a case, sociology, the history of technology, German, music and triathlon |
| [`optical-discs`](skills/optical-discs/SKILL.md) | CDs, DVDs, Blu-rays and their drives: ripping and proving it, rescuing, and writing |

## How a fact stays right

Each one is checked at its source before it goes in, and again by a set date:

```mermaid
flowchart TB
    prompt["Research, or a reader's report"] --> check["Does the source say it?"]
    check -->|"yes"| fact["A fact in a module: source, quote, date checked, date to check again"]
    check -->|"no"| out["Corrected, or left out"]
    fact --> weekly["Each Monday: is it due, and is the quote still there?"]
    weekly -->|"it holds"| fact
    weekly -->|"due or gone"| issue["An issue opens"]
    issue --> check
```

## What comes next

Being written now: more hands-on work, on the press brake, painting, shipping, plastics, wire and
springs, and a maintenance mechanic's craft, then planning materials and capacity. After those come
taxes, retirement, saving and business finance, then modules on testing features that use AI,
building MCP servers, desktop programs with Qt, Linux PCs at work, a home server and network, and a
company's public pages. Each of those waits for its research, so none has a date.
[ROADMAP.md](ROADMAP.md#where-things-stand) says what every planned item is waiting for.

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

Corrections and questions are welcome. To work on the skills you need [uv](https://docs.astral.sh/uv/) and Node.js. These run
the main checks:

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
