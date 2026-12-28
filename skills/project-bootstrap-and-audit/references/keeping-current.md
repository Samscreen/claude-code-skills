# Keeping current

Read this to sweep a repository for what has fallen behind: known vulnerabilities, runtimes and
packages near or past their end of support, old versions, code calling deprecated APIs, platform
changes on the way, and documents stating facts that have expired. The sweep ends in one list of
proposals and changes nothing.

Update bots, cooldowns, unused packages and whether to add a dependency are the standard's
dimension 8. Installing and verifying are `security`'s `supply-chain-security`, action pins
`git-workflows`' `action-pinning`, and a fork's upstream `keeping-a-fork`.

## Rules

1. **Look every version and date up now,** at a source in a position to know. Never state one from
   memory, an offline index or a pinned tool's own list.
2. **Change nothing during the sweep.** Read, list, stop for approval: the job's only wait.
3. **Order by what goes wrong if it's left,** not by how many versions behind it is.
4. **A supported line isn't behind.** Judge a runtime by its end of support and newest patch.
5. **Let a release age three days,** unless it fixes a vulnerability that reaches this code.
6. **One update to a change, tested before and after.** A major version goes alone, its notes read.
7. **"Couldn't check" is an answer.** Nothing passes as current because a lookup failed.
8. **A decision not to update is recorded** with its reason and a date to look again.

### What to sweep

Take them in this order, and record where you looked even when nothing was found.

| # | Question | Where to look |
|---|---|---|
| 1 | What does it use? | Manifests, lockfiles, workflows, Dockerfiles, runtime pins such as `.python-version`, set-up documents, vendored copies, outside services it calls, and the systems it runs on at work and at home |
| 2 | Is anything known to be vulnerable? | A scanner over every lockfile, and the host's own alerts |
| 3 | Is anything past its end of support, or within six months of it? | Runtimes, frameworks, databases, base images, runner images and operating systems, by date |
| 4 | Has an author abandoned or deprecated anything? | The registry's deprecation notice, and an archived source repository. A long time with no release is a question, not proof: see whether issues still get answers |
| 5 | Does our code call anything deprecated? | The test suite with deprecation warnings on, and the linter |
| 6 | Is a service or platform changing under it? | Each vendor's changelog since the last sweep, and `Deprecation` and `Sunset` headers on answers from the APIs it calls |
| 7 | What is only older than its newest release? | The commands below |
| 8 | Do our own documents state something that has expired? | Versions, prices, limits, dates and screenshots in the README, docs and agent files |

### Commands

Each reads and reports. They are the same on Windows and Linux, and each needs the network.

| For | Known vulnerable | Behind | Deprecated by its author |
|---|---|---|---|
| Any lockfile | `osv-scanner scan source -r .` | See below | |
| npm | `npm audit` | `npm outdated` (fact `npm-outdated`) | `npm view <name> deprecated` |
| Python | `osv-scanner` | `uv pip list --outdated`, or `pip list --outdated` | The project's status on PyPI (fact `pypi-status`) |
| Go | `govulncheck ./...` | `go list -m -u all` | The same command, since Go 1.17 (fact `go-deprecated`) |
| Rust | `osv-scanner` | `cargo update --dry-run --verbose` | |
| .NET | `dotnet package list --vulnerable` | `dotnet package list --outdated` | `dotnet package list --deprecated` (fact `dotnet-list`) |
| PowerShell | | `Update-PSResource -WhatIf` (fact `psresource-whatif`) | |

- **Exit codes differ.** With something behind, `npm outdated` exits 1 and
  `uv pip list --outdated` exits 0 (both run 2026-12-28), so read the output, not the code.
- **`cargo update --dry-run` alone hides the versions held back;** `--verbose` lists them.
- **.NET takes one of `--vulnerable`, `--deprecated` and `--outdated` at a time.** Before .NET 10
  the command was `dotnet list package`.
- **Python lockfiles, npm lockfiles, workflows, actions and runtimes in one go,** with the
  three-day wait applied and unread entries named. It needs `uv` and Git, and only reads:

  ```text
  uvx --from "git+https://github.com/Samscreen/claude-code-skills" skillcheck --outdated .
  ```

  It calls any runtime but the newest line `behind`: apply rule 4 before listing one. It lists
  packages other packages bring in, too: propose the change to the one you chose.
- **OSV-Scanner without installing it,** where Go is present:
  `go run github.com/google/osv-scanner/v2/cmd/osv-scanner@latest scan source -r .`

### End of support

`https://endoflife.date/api/v1/products/<product>/` gives each release line's `eolFrom` and newest
patch in `latest`; `github-actions-runner-images` is a product there too. Judge by `eolFrom`, never
by `isMaintained`, which stays true while anyone sells extended support (fact `eol-maintained`): on
2026-12-28 it was true for Node.js 14 to 20, all ended. The API is in beta (fact `eol-beta`) and
kept by volunteers, so confirm at the vendor's own page any date a proposal rests on.

- **Past its end:** a `GAP`, first after a live vulnerability.
- **Pins that disagree:** a base image older than the project's own minimum can't build. Compare
  every place a runtime is named.
- **Ending within six months:** list it with the date and how long the move should take.
- **Supported, not on its newest patch:** an ordinary update, usually the cheapest on the list.
- **Supported and patched, with a newer line out:** not a finding. Say when its support ends.

### Deprecated calls in our own code

| Language | Make deprecations visible |
|---|---|
| Python | `python -m pytest -W error::DeprecationWarning` (outside tests Python hides most: fact `python-hidden`); `ruff check --select UP,DTZ` |
| Node.js | `node --throw-deprecation` (fact `node-throw`) |
| Go | `go fix -diff ./...`, on Go 1.26 or later (fact `go-fix`) |
| C# | Build, and read each CS0618 warning (fact `cs0618`) |

A dependency's own deprecated call shows up here too. That one is for its author, or for the
standard's upstream defect register, not for a patch here.

### The list, then stop

One row for each proposal, most urgent first:

| Field | What goes in it |
|---|---|
| What, and where | The thing, and every file that names it |
| Now, and proposed | Both versions, and the proposed one's release date |
| Why now | Vulnerable, ended, ending, removed on a date, abandoned, or only older; with the source and the day it was read |
| If accepted, if declined | What could break, and what goes on being true |
| Proven by | The command or test that shows the update worked |

Order: a vulnerability that reaches this code; past its end of support, or removed already; a dated
removal; ending within six months; abandoned; a vulnerability that doesn't reach this code; a
deprecated call with no date; an expired statement or deferral; then the merely older, patches before
majors. The order shows the urgency, so the list carries no severity. Things that must move together,
or for one reason, share a row, and are still separate commits. Under the table say
what was **supported and left alone**, what **couldn't be checked** and why, and what the last
sweep deferred. The report is `SKILL.md`'s, with `job: keep current`, `mode: recheck`, `tier` from the
repository's own record or `unknown`, `tally: not yet rated` and, in the self-check, one wait.
**Then stop and ask which rows to do.**

### After approval

1. Run the suite first. A test that failed before the update isn't the update's fault.
2. Read the notes of every version between the old and the new, not only the newest.
3. Update with the ecosystem's own tool, so the lockfile and the manifest agree.
4. Run the suite and the row's own proof, on each system the program supports.
5. Commit one update to a change. Group only patches that share a tool and a risk.
6. Record what was declined or deferred, with its reason and the date to look again.

### How often

Before a release, and monthly for something in production; quarterly otherwise. That's our
judgment, not a measured figure. A bot such as Dependabot or Renovate covers question 7 between
sweeps, and vulnerable packages where alerts are on. It doesn't replace questions 3, 5, 6 and 8.

## Mistakes

- **Calling Python 3.12 outdated because 3.15 exists,** when its fixes run to 2028.
- **Reading `isMaintained: true` as supported,** for a version that ended two years ago.
- **Updating while sweeping,** so nobody chose the changes and nothing was tested against a
  baseline.
- **Forty equal rows,** with the one vulnerable package at row 31.
- **Trusting a model's version number,** or asking it for "the latest" (fact `pintrace`).
- **Reporting "all current"** from a tool that couldn't read half the pins.
- **Merging a major version because the suite passed,** with no test on the part that changed.
- **Turning deprecation warnings off** to quiet a build.
- **Updating a document's date without rechecking what it says.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A runtime past its end of support | `eolFrom` before today, confirmed at the vendor | `GAP` | Move to a supported line |
| A known vulnerability that reaches this code | The scanner's output, then the call | `BLOCKER` where the program is exposed, else `GAP` | Update at once, without the wait |
| Deprecation warnings silenced | `filterwarnings = ["ignore"]`, `NoWarn` with CS0618, `--no-deprecation` | `DRIFT` | Show them; ignore by name, with a reason |
| Versions pinned and nothing moving them | No bot, no sweep recorded, pins older than a year | `GAP` at T2 and above | A bot, or a dated sweep |
| A document stating an expired version or date | Its versions against the lockfile and the vendor | `DRIFT` | Correct it, or point at the file that knows |
| A deferral past its date | The decision record | `DRIFT` | Decide it again |

## Why

### Stopping before changing anything

- **The reason:** each update can break something, and what may break this week is the owner's
  choice. A list can be read in minutes; twenty mixed changes can't be reviewed.
- **What it costs:** a second session's work. **When to choose differently:** patches the owner has
  already told a bot to merge once tests pass.

### Ordering by consequence

- **The reason:** a package three majors behind may matter less than a runtime ending next month.
  Of over 4,600 projects studied, 81.5% kept outdated dependencies, and 69% of developers asked
  didn't know about a vulnerable one (fact `kula-outdated`): long lists go unread.

### Keeping current at all

- **The reason:** in one study of industry systems, those on outdated dependencies were four times
  as likely to have security issues (fact `cox-freshness`). It's from 2015 and shows the two go
  together, not that one causes the other. Small steps are also easier to test than one large one.
- **What it costs:** review time every month. **When to choose differently:** a finished tool with
  no network, no outside input and a supported runtime can wait for its next change.

### Looking up, not remembering

- **The reason:** models choose old versions with known faults, and an offline index answers
  as surely as a live one. **What it costs:** a request for each item.

### The three-day wait

- **The reason:** the 2025 npm compromises dimension 8 cites were live for hours, and three days
  is what Dependabot waits by default (fact `dependabot-default-wait`). **When to choose differently:**
  a fix for a vulnerability already being used against you doesn't wait.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `npm-outdated` | Lists direct dependencies unless `--all` | [npm outdated](https://docs.npmjs.com/cli/v11/commands/npm-outdated) | "Use --all to find all outdated meta-dependencies as well." | 2026-12-28 | 2027-06-28 |
| `pypi-status` | PyPI projects can be marked archived or deprecated | [Project status markers](https://packaging.python.org/en/latest/specifications/project-status-markers/) | "The project is considered obsolete, and may have been superseded by another project." | 2026-12-28 | 2027-06-28 |
| `go-deprecated` | `go list -m -u` reports deprecated modules | [Go modules reference](https://go.dev/ref/mod) | "checks for information on all deprecated modules in the build list" | 2026-12-28 | 2027-12-28 |
| `dotnet-list` | One kind of list at a time | [dotnet package list](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-list) | "Cannot be combined with --deprecated or --outdated options" | 2026-12-28 | 2027-06-28 |
| `psresource-whatif` | Shows the update without making it | [Update-PSResource](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.psresourceget/update-psresource) | "Shows what would happen if the cmdlet runs. The cmdlet isn't run." | 2026-12-28 | 2027-12-28 |
| `eol-beta` | endoflife.date's API may change | [Its README](https://raw.githubusercontent.com/endoflife-date/endoflife.date/master/README.md) | "The API is currently in Beta, and breaking changes can happen." | 2026-12-28 | 2027-06-28 |
| `eol-maintained` | `isMaintained` counts paid support | [Its API's description](https://endoflife.date/docs/api/v1/openapi.yml) | "This can be any level of support, even extended support." | 2026-12-28 | 2027-06-28 |
| `python-hidden` | Python hides most deprecation warnings | [warnings](https://docs.python.org/3/library/warnings.html) | "ignored by default, unless triggered by code in __main__" | 2026-12-28 | 2027-12-28 |
| `node-throw` | Node.js can fail on a deprecated call | [Node.js options](https://nodejs.org/api/cli.html) | "Throw errors for deprecations." | 2026-12-28 | 2027-12-28 |
| `cs0618` | C# warns on a call marked obsolete | [CS0618](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-messages/cs0618) | "such that a warning will be issued when the member is referenced" | 2026-12-28 | 2027-12-28 |
| `dependabot-default-wait` | Version updates wait three days; security updates don't | [Dependabot options](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) | "This default cooldown does not apply to security updates." | 2026-12-28 | 2027-06-28 |
| `kula-outdated` | Most projects stay outdated | [arXiv:1709.04621](https://arxiv.org/abs/1709.04621) | "81.5% of the studied systems still keep their outdated dependencies" and "69% of the interviewees claim that they were unaware of their vulnerable dependencies" | 2026-12-28 | 2028-12-28 |
| `cox-freshness` | Outdated goes with insecure | [Cox et al., 2015](https://ericbouwers.github.io/papers/icse15.pdf) | "four times as likely to have security issues" | 2026-12-28 | 2028-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| npm, Go, Python, PyPA, Node.js, Cargo, .NET, PowerShell and GitHub docs | Commands and defaults | Short quotes |
| [endoflife.date](https://endoflife.date/) | Support dates | MIT: a short quote |
| [OSV-Scanner](https://google.github.io/osv-scanner/) | Scanning lockfiles | Apache-2.0: its command only |
| [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745), [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594) | `Deprecation` and `Sunset` headers | Stated in our words |
| Kula et al., Cox et al. | What staying behind goes with | Short quotes |
| Research R05, R21, R21b and R24 | Leads, each checked again | Our own |
