# Careful rollout

Read this for putting a new version of a program into use a few people at a time: groups or rings,
switching a feature on for some users with a flag, how long to wait, what to watch, stopping, going
back a version, a database that old and new versions share, and removing the flag afterwards.

It's written for a program with a few dozen users, where the methods of large services don't fit.
Deploying a server from CI, its smoke test and its rollback job are `ci-cd`; tags and versions,
`releases-and-versions`; which versions get fixes, `versioning-and-releases`. How a flag is read
from settings is `configuration` in `coding`; installers and updaters are `windows-app-shipping`
there; telling users what changed is `release-notes` in `user-experience`.

"Tested here" means run on Linux on 2026-12-26 with Python 3.13 and SQLite. Nothing here was run on
Windows or macOS.

## Rules

1. **Know how you'd go back before anyone gets the new version,** and do it once on a real machine.
   A way back nobody has tried is a hope.
2. **Begin with people who do the real work and will tell you,** not the friendliest or the least
   busy. Two or three is enough for a few dozen.
3. **Write down what stops it, before it starts,** and who decides. Silence isn't a pass: ask each
   person.
4. **One change at a time.** Don't put a new version, a database change and a flag out on one day.
5. **While two versions are in use, the data works for both.** Add to the database, never rename or
   remove, until the last old copy is gone.
6. **A flag has an owner and a removal date from its first day,** a new name every time, and its old
   code is deleted, not left switched off.
7. **Every machine reports its version,** so "everyone has it" is something you've read, not
   assumed.

### A plan for a few dozen people

| Stage | Who | How long | Go on when |
|---|---|---|---|
| 0 | You, on a copy of the real data | A day | The main jobs work, and going back worked |
| 1 | Two or three, of different jobs and computers | A full cycle of the work: a week, or past a month end | Each was asked, and nobody met a stop condition |
| 2 | One whole shift, team or site | The same | The same |
| 3 | Everyone | | The old version stays installed or at hand for a month |

- **Choose by difference:** the oldest computer, the other printer, the person who uses the odd
  screen. Microsoft asks for a representative sample in its middle ring (fact `rollout-rings`).
- **Wait for the work, not the clock.** A report run on the last day of the month isn't tested by a
  week in the middle.
- **Don't start on a Friday,** before a holiday, or when the person who can go back is away.
- **An urgent security fix** skips to stage 3 after stage 0, and keeps the way back.

Microsoft calls these groups rings, and says no fixed number of them is right (fact
`rollout-rings`).

### Why percentages don't work here

Large services send a change to a small share of traffic and compare it with the rest, which Google
calls canarying (fact `rollout-canary`). It needs numbers. The chance that a fault goes unseen by
the whole first group, worked out as (1 − share)ⁿ:

| Share of people the fault hits | 3 people | 5 people | 10 people |
|---|---|---|---|
| 1 in 5 | 51% | 33% | 11% |
| 1 in 10 | 73% | 59% | 35% |
| 3 in 100 | 91% | 86% | 74% |

So a quiet first week with three people says little about a rare fault. It does catch what breaks
for everyone. For the rest, count on being able to go back, and on people telling you.

### What to watch, and when to stop

Write the list before stage 1. A start:

- **Stop at once:** a wrong number or lost work, even once; a program that won't open; anyone unable
  to do their job.
- **Stop and look:** the same complaint from two people; an error in the log that the old version
  never wrote; a common job that got slower.
- **Compare with something:** the same report from both versions, on the same data, is the best
  check there is.
- **Ask each person on the second day and the last:** what did you do with it, and what did you go
  back to the old way for? People work around a fault without reporting it.

Put stops, versions and dates in one place, such as the release's issue. After a stop, begin again
from stage 1 with a new version number.

### Flags

A flag puts new code on every machine and turns it on for some. Use one when the change can live
beside the old way and you want it off in seconds. Use a second version when the change is
everywhere, or when nobody will come back to remove the flag.

```python
"""Turn a new way on for some computers. Flags live here, and each says when it goes."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Flag:
    name: str
    owner: str
    remove_by: date


NEW_SAVE = Flag("new-save-2027-01", "orders team", date(2027, 3, 1))
FLAGS = [NEW_SAVE]


def is_on(flag: Flag, settings: dict[str, list[str]], computer: str) -> bool:
    """True where the settings file names this computer, or says "all"."""
    names = settings.get(flag.name, [])
    if not isinstance(names, list):
        raise TypeError(f"{flag.name}: expected a list of computers")
    return not {"all", computer.casefold()}.isdisjoint(name.casefold() for name in names)
```

- **Off when missing:** no file, or no entry, means the old way. When the file can't be read, use
  the old way and log it.
- **Read it once at start,** so a job doesn't change its way halfway through.
- **Write the flag's state in the log,** beside the version.
- **Test both ways** while both exist, and fail a test once `remove_by` has passed.
- **A shared file is enough for a few dozen people.** Past that, or when a person who isn't a
  programmer flips them, look at a flag service. OpenFeature is one interface over many, and can
  read a local file (fact `rollout-openfeature`):

| Tool | License | Note |
|---|---|---|
| flagd | Apache-2.0 | Reads a file; OpenFeature's own (fact `rollout-flagd`) |
| GO Feature Flag | MIT | Reads a file, wherever you keep it (fact `rollout-goff`) |
| Unleash | AGPL-3.0 from version 8; its Docker images Apache-2.0 | One project, two environments when self-hosted free (fact `rollout-unleash`) |
| Flagsmith | Mostly BSD-3-Clause | Roles and single sign-on are paid (fact `rollout-flagsmith`) |

A setting for good, such as a paid option or a permission, isn't one of these flags.

### The moment of the update

- **Ask before closing or restarting anything,** and take "later" for an answer until a date you
  gave. In a survey of 93 people who use Windows 10 at home, half reported unexpected restarts, and
  its authors ask for explicit permission each time (fact `rollout-restarts`).
- **Never while a job runs.** Install at the next start, or when the shift ends.
- **An install that fails leaves the old version working,** and says so.

### Going back

- **Keep the last version installed beside the new one,** in its own folder, with the shortcut
  opening one of them. Going back is then a changed shortcut, not an install.
- **An updater may refuse to go down.** Velopack's automatic step only moves forward; going back
  needs `AllowVersionDowngrade` and an explicit call (fact `rollout-velopack-down`). Its channels
  serve the first group (fact `rollout-velopack-channel`). Sparkle can offer an update to one of
  seven groups a day (fact `rollout-sparkle`).
- **Files the new version wrote may not open in the old one.** Put a format version in each file,
  and have the old one refuse a newer file with a clear message. Copy settings before converting
  them.
- **Going back can make it worse.** Know what the old version does with the data and flags of the
  new one before you need it.

### A database both versions use

| Change | Old program still works? |
|---|---|
| A new table | Yes |
| A new column that's empty or has a default | Yes, if its `INSERT` names its columns; tested here, one that didn't failed |
| A renamed or removed column | No |
| A new required column, no default | No |
| A new meaning for an old value | It runs, and is wrong |

So a rename takes four steps, a backup before each:

1. Add the new column, write both, and copy the old values into it.
2. Once no copy that writes only the old column still connects, copy again whatever changed since.
3. Move the readers to the new column.
4. Remove the old one when no copy that uses it has connected for a month.

Record the program's version at sign-in, and you can see who still connects. It's
`architecture-and-design`'s expand and contract, and `ci-cd` has it for a deployed service.

## Mistakes

- **An all-at-once release because "it's only thirty people".** All thirty stop work together.
- **The developer as the only first user.** That computer has everything installed.
- **A flag's name used again.** An old copy still obeys its old meaning (fact `rollout-sec-flag`).
- **Counting downloads as use.** Some people never closed the old one. Read versions from the log.
- **A pilot with no end:** two versions for a year, each with its own faults. Set the date.
- **Flags inside flags.** Three give eight programs, and you tested two.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No way back that anyone tried | The release steps; when it was last done | `GAP`; `BLOCKER` where work stops without the program | Do it on one machine |
| A migration the running version can't survive | Renames and drops shipped with the code that needs them | `BLOCKER` | Three releases (above) |
| A machine missed by a release | Versions read from each machine | `DRIFT` | Record and list them |
| A flag past its date, or with none | The flags' list | `DRIFT` | Delete it and the losing code |
| A flag's name used twice | `git log -S<name>` | `BLOCKER` | A new name |
| Stop conditions decided afterwards | The release's issue | `GAP` | Write them first |
| A flag service for a handful of flags | Its server, against how often they change | `OVER` | A file |

## Why

### Small groups, a full cycle, and a way back

- **The advice:** a few real users first, and a practiced return.
- **The reason:** in 2012 Knight Capital put new code on seven of eight servers. A reused flag woke
  old code on the eighth, nobody had been asked to check the work, and removing the new code from
  the other seven made it worse (facts `rollout-sec-flag`, `rollout-sec-missed`,
  `rollout-sec-back`). It lost over $460 million (fact `rollout-sec-loss`). Rules 1, 6 and 7 each
  answer one of those faults.
- **What others do:** Microsoft's rings run from preview to limited to broad (fact
  `rollout-rings`), and Google sizes a canary by its traffic (fact `rollout-canary`).
- **What it costs:** two versions in use for some weeks, and your time asking people.
- **When to choose differently:** a web page with one server and quick rollback can go to everyone,
  behind a flag if it's risky.

### Flags with an end

- **The reason:** nobody removes them later. A 2026 preprint found Kubernetes' toggles lasted a
  median of 734 days and GitLab's 185, with removals behind additions in both (fact
  `rollout-toggle-life`).
- **What it costs:** a cleanup pull request for each flag.
- **When to choose differently:** a switch kept on purpose to turn a costly feature off in trouble.
  List it apart, and try it twice a year.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rollout-restarts` | Half of 93 had unexpected restarts (survey, 2019) | [Morris et al., USEC 2019](https://sec.cs.ucl.ac.uk/fileadmin/sec/publications/morris-2019-control.pdf) | Checked by hand, 2026-12-26: “Half of our participants report unexpected restarts” and “obtain explicit permission for restarts consistently” | 2026-12-26 | 2027-12-26 |
| `rollout-rings` | Rings separate machines over time; no fixed number | [Windows deployment](https://learn.microsoft.com/en-us/windows/deployment/update/create-deployment-plan) | "a method to separate devices into a deployment timeline" and "There are no definite rules" and "a representative sample of devices" | 2026-12-26 | 2027-12-26 |
| `rollout-canary` | A partial, time-limited deployment, evaluated | [SRE workbook](https://sre.google/workbook/canarying-releases/) | "a partial and time-limited deployment of a change in a service and its evaluation" | 2026-12-26 | 2027-12-26 |
| `rollout-sec-flag` | A reused flag woke old code (2012) | [SEC order 34-70694](https://www.sec.gov/litigation/admin/2013/34-70694.pdf) | Checked by hand, 2026-12-26: “repurposed a flag that was formerly used to activate the Power Peg code” | 2026-12-26 | 2027-12-26 |
| `rollout-sec-missed` | One server of eight missed, unreviewed | [SEC order 34-70694](https://www.sec.gov/litigation/admin/2013/34-70694.pdf) | Checked by hand, 2026-12-26: “did not copy the new code to one of the eight SMARS computer servers” | 2026-12-26 | 2027-12-26 |
| `rollout-sec-back` | Going back made it worse | [SEC order 34-70694](https://www.sec.gov/litigation/admin/2013/34-70694.pdf) | Checked by hand, 2026-12-26: “This action worsened the problem” | 2026-12-26 | 2027-12-26 |
| `rollout-sec-loss` | The loss | [SEC order 34-70694](https://www.sec.gov/litigation/admin/2013/34-70694.pdf) | Checked by hand, 2026-12-26: “Knight lost over $460 million” | 2026-12-26 | 2027-12-26 |
| `rollout-toggle-life` | Toggles outlive the plan (preprint, 2026) | [arXiv 2604.15872](https://arxiv.org/abs/2604.15872) | "Kubernetes toggles lasting a median of 734 days versus 185 in GitLab" | 2026-12-26 | 2027-12-26 |
| `rollout-openfeature` | A provider can read a local file | [Providers](https://openfeature.dev/docs/reference/concepts/provider) | "parse some locally stored file to resolve flag values" | 2026-12-26 | 2027-06-26 |
| `rollout-flagd` | flagd's license | [LICENSE](https://raw.githubusercontent.com/open-feature/flagd/main/LICENSE) | "Apache License" | 2026-12-26 | 2027-06-26 |
| `rollout-goff` | GO Feature Flag's license | [Open source](https://gofeatureflag.org/product/open_source) | "100% open source under the MIT license" | 2026-12-26 | 2027-06-26 |
| `rollout-unleash` | AGPL from 8; two fixed limits | [Comparison](https://docs.getunleash.io/support/oss-comparison), [Limits](https://docs.getunleash.io/concepts/resource-limits) | "AGPLv3 from v8.0.0 onwards" and "remain under Apache 2.0" and "are projects and environments for Open Source instances" | 2026-12-26 | 2027-03-26 |
| `rollout-flagsmith` | Mostly BSD | [FAQ](https://docs.flagsmith.com/support/faq/open-source-self-hosted) | "the majority of the code is BSD 3-Clause" | 2026-12-26 | 2027-06-26 |
| `rollout-velopack-down` | The automatic step only goes up | [Overview](https://docs.velopack.io/integrating/overview) | "it cannot downgrade or switch channels" | 2026-12-26 | 2027-06-26 |
| `rollout-velopack-channel` | Channels for groups of users | [Channels](https://docs.velopack.io/packaging/channels) | "Every release must belong to a channel" | 2026-12-26 | 2027-06-26 |
| `rollout-sparkle` | Seven groups, a set time apart | [Publishing](https://sparkle-project.org/documentation/publishing/) | "Sparkle hardcodes the number of groups to 7" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn | Rings | CC BY 4.0: quoted with attribution |
| Google's SRE workbook | Canarying | CC BY-NC-ND 4.0: quoted, never adapted |
| SEC order 34-70694 (2013-10-16) | Knight Capital | US government work |
| arXiv 2604.15872; Morris et al., USEC 2019 | Flag lifetimes; restarts | © the authors: short quotes |
| Flag tools' and updaters' pages | Licenses, limits, channels | Not stated on each page: short quotes |
