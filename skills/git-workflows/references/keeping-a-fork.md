# Keeping a fork that lasts

Read this for a fork you keep: whether to fork, taking upstream's new version in, keeping your own
changes few and named, what a clean merge broke, sending a fix back, and marking files and builds.

Conflicts and force pushes are `rebasing-and-recovery`'s; squash or merge, `branches-and-merging`'s;
backports and tags, `releases-and-versions`'; ordering a fork's versions,
`versioning-and-releases`'; what a license allows, `security`'s `software-licenses`.

## Rules

1. **Fork last.** Try a setting, a plugin, a wrapper, or a patch applied to a pinned version.
2. **Never commit to your copy of upstream's branch.** Move it only with `git merge --ff-only`.
3. **One carried change is one commit, with its reason, where it was sent, and what would end it.**
   Put it in a new file with one call to it, where you can.
4. **Take each upstream release, at its tag,** on a new branch, with the last good build kept.
5. **A clean merge proves nothing about behavior.** Compare the old and new builds.
6. **Send every fix that isn't yours alone upstream,** and drop it when it comes back.
7. **Never ship a build that calls itself upstream's.** Its name, version and logs say it's a fork.
8. **Follow upstream's rules on AI-made work before sending any,** and let a person sign off.

### Set it up

- **`origin` is yours; add theirs:** `git remote add upstream <their URL>`. Then
  `gh repo set-default` says where GitHub's `gh` opens pull requests and issues.
- **On GitHub, turn on what a new fork lacks:** Actions, scheduled workflows, which stop again after
  60 quiet days (fact `kfk-actions`), and Dependabot's updates (fact `kfk-updates`). Its alerts are
  off by default on any repository, and since 2026-12-08 stop after a year with no push (fact
  `kfk-alerts`).
- **Alerts cover dependencies, not upstream's own bugs.** Watch upstream's releases and advisories.
- **Read upstream's workflows before enabling Actions.** A pushed tag can start its release job.
- **A public repository's fork is public,** and its commits can be read through upstream's (fact
  `kfk-visible`). Private work goes in a clone pushed to a new private repository.

### Name each change

End each carried commit with trailers, by Debian's names for them (fact `kfk-dep3`):

```text
client: retry a failed request twice

Our proxy drops the first. Ends when upstream has a retry setting.

Origin: vendor
Forwarded: https://example.com/upstream/pull/12
Last-Update: 2026-12-27
```

`Forwarded: no` means not yet sent; `not-needed`, never to be. A backport says
`Origin: backport, commit:<id>`. The list is then a command:

```sh
git log --reverse --format="%h %s | %(trailers:key=Forwarded,valueonly)" v1.4.0..fork
```

### Take a release in

First, look. The last command, a trial merge, touches no file and exits 1 on a conflict (fact
`kfk-trial`). Run it against `upstream/main` weekly.

```sh
git fetch upstream --tags
git diff --stat v1.4.0 v1.5.0
git cherry -v v1.5.0 fork v1.4.0
git merge-tree --write-tree --name-only fork v1.5.0
```

`git cherry` marks with `-` a change upstream took as you wrote it; one it altered still shows `+`.
Read the notes for changed options, output and file formats.

**If nobody else builds from your branch, replay your changes on the new tag:**

```sh
git switch -c fork-1.5 fork
git rebase --onto v1.5.0 v1.4.0
git range-diff v1.4.0..fork v1.5.0..fork-1.5
```

`range-diff` pairs each change with its new version: `<` is gone, `>` new, `!` altered. Explain
each. A branch per upstream version needs no force push. Tag what you ship.

**If others do, merge.** Once it's committed, `--remerge-diff` shows how each conflict was resolved,
and the last command all you carry:

```sh
git switch -c intake-1.5 fork
git merge --no-ff v1.5.0
git show --remerge-diff
git diff --stat v1.5.0 HEAD
```

**Land it as a merge commit.** Squashed, Git forgets the release was taken: in our run, the next
one, which touched only a README, brought the old conflict back.

**`git rerere`'s resolutions stay in one clone's `.git/rr-cache`,** 60 days by default (fact
`kfk-rerere`). Copy that folder to the next PC, or rebuild it from past merges with Git's
`contrib/rerere-train.sh` (Git Bash on Windows), in a spare clone, since it resets the working tree.
In our run, a copy made with LF endings matched nothing in a CRLF checkout: settle that first.

### Find what a clean merge broke

In our test, upstream changed a function's unit and its own calls. The fork called it from a new
file: that replayed with no conflict, and its answer went from 0.501 to 0.933. Git compares lines,
not meanings, and generated tests found 9 of 29 such conflicts in one study (fact `kfk-silent`).

- **Search upstream's diff for every name your changes call.**
- **Give each carried change a test that fails without it.**
- **Run both builds on the same cases:**

```python
"""Run two builds on the same cases; fail unless exactly the expected ones differ."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


def outcome(build: list[str], case: list[str]) -> tuple[int, bytes, bytes, dict[str, bytes]]:
    """The exit code, both streams, and each file the run wrote."""
    with tempfile.TemporaryDirectory() as folder:
        run = subprocess.run(
            [*build, *case], cwd=folder, capture_output=True, stdin=subprocess.DEVNULL, timeout=300
        )
        found = [path for path in Path(folder).rglob("*") if path.is_file()]
        files = {str(path.relative_to(folder)): path.read_bytes() for path in found}
    return run.returncode, run.stdout, run.stderr, files


plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
surprises = []
for case in plan["cases"]:
    differs = outcome(plan["old"], case) != outcome(plan["new"], case)
    if differs != (case in plan["differ"]):
        surprises.append(case)
print(len(plan["cases"]), "cases; surprises:", surprises)
sys.exit(1 if surprises or not plan["cases"] else 0)
```

```json
{"old": ["C:/fork-1.4/client.exe"], "new": ["C:/fork-1.5/client.exe"],
 "cases": [["--version"], ["C:/cases/a.csv", "-o", "out.json"]], "differ": [["--version"]]}
```

- **Expect `--version` to differ.** If it doesn't, you compared a build with itself. Judge each
  surprise by hand.
- **Run old against old first.** What differs, such as a time, is noise: remove it.
- **Then compare upstream's new build with yours.** Only what you carry may differ.

### Send a fix back

1. **Reproduce it on upstream's own newest code.** If it isn't there, there's nothing to send.
2. **Branch from upstream, not from your fork,** or the pull request carries everything you changed:
   `git switch -c fix/retry upstream/main`, then `git cherry-pick <commit>`. Remove your trailers.
3. **One fix per pull request, with a test,** in upstream's style.
4. **Record the link in `Forwarded`.** With no answer, or a no, keep carrying it, and write why.

**AI-made work: read the contributing guide and any `AGENTS.md` each time.** Rules differ, and
change. On 2026-12-27:

- **Refused:** Gentoo; NetBSD without written approval (fact `kfk-ai-no`).
- **Limited:** QEMU, small or partial use, disclosed in its own trailer; CPython, not on issues
  marked easy (fact `kfk-ai-some`).
- **Accepted when disclosed, with a person answering for it:** LLVM, the Linux kernel (fact
  `kfk-ai-yes`).

**A sign-off is a person's statement** of a right to submit (fact `sl-dco`). The kernel bars agents
from adding it (fact `kfk-ai-yes`). Remove any trailer your AI tool adds unless upstream asks for
it.

### Mark it, and say which build

- **GPLv2 and LGPL 2.1: a notice in each changed file, with the date** (fact `kfk-gpl2`). GPLv3: one
  on the work, with a date (fact `kfk-gpl3`). Apache-2.0: one in each changed file (fact
  `sl-apache`). A line at the top of each file, such as
  `Changed 2026-12-27 by Example Fork: retry requests`, suits all.
- **A license isn't a right to the name.** Use your own name, icon, installer identity, settings
  folder and issue address.
- **Turn off upstream's update check and crash reports:** one replaces your build, the other sends
  them your bugs.
- **Python: `1.5.0+fork.2`,** the form meant for this (fact `kfk-pep440`). PyPI refuses it, and a
  pin of `==1.5.0` accepts it, so pin the whole string.
- **Put the commit in `--version`, in every log and in every file the program writes:**

```sh
git describe --tags --long --dirty --always --match "v*"
```

It prints `v1.5.0-2-gfbb43b3`: upstream's release, two commits on top, and the commit. `-dirty`
means uncommitted changes. A shallow clone gives a bare hash, so CI needs full history and
upstream's tags. In a source archive it fails: print "unknown", never upstream's version.

### Where it differs

- **Windows:** in Windows PowerShell 5.1, `git diff > x.patch` writes UTF-16 (fact `ps-encoding`),
  which `git apply` refused in our test. Use `git format-patch -o patches`.
- **Linux:** Debian sorts `1.5.0+fork.2` below `1.5.1`, so upstream's next package replaces yours.
  Give yours another name.
- **Both:** the Git commands are the same; we ran them on Linux only.
- **At work,** the employer often owns the code: ask before publishing or signing off, and keep
  company data out. **At home,** the choice is yours.

## Mistakes

- **`gh repo sync --force` on the branch with your changes.** It's a hard reset (fact `kfk-sync`).
- **One commit named "our changes".** Nothing in it can be sent or dropped.
- **Reformatting upstream's code.** Every later release conflicts there.
- **What AI assistants get wrong:** taking a side in a conflict without saying what each side
  wanted; editing a carried change's test to pass; and quoting a project's AI rule from memory.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Changes with no reason | An empty `Forwarded` in the list | `GAP` | Add the trailers at the next intake |
| Releases not taken | `git describe` against upstream's newest tag | `GAP`; `BLOCKER` where one fixes a hole you ship | Take it, or that fix alone |
| Builds named as upstream's | `--version`, a log, the installer | `BLOCKER` once shipped | The fork's name and commit |
| Changed files not marked | `git diff --name-only <tag> fork` | `BLOCKER` at release, by license | A line in each |

## Why

- **Few and small, taken in often:** you pay for each change again at each release, and a small
  intake shows which upstream change broke what. That it costs less in total is our judgment: we
  found no study. **Choose differently** for a program frozen on purpose: security fixes only.
- **Replay or merge:** a replayed stack reads as a list, but every ID changes. A merge keeps IDs
  others rely on, and hides your changes among upstream's.
- **If upstream goes away** or changes its license, GPLv3 rights in the code you have stay (fact
  `kfk-gpl3`). Keep a mirror clone: you are now the project.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `kfk-actions` | Actions on a fork | [Events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [Workflows](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) | "Workflows don't run in forked repositories by default." and "scheduled workflows are disabled by default" and "no repository activity has occurred in 60 days" | 2026-12-27 | 2027-06-27 |
| `kfk-updates` | Version updates | [Dependabot](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates) | "Version updates are not automatically enabled on forks" | 2026-12-27 | 2027-06-27 |
| `kfk-alerts` | Alerts | [Settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository), [Changelog](https://blog.github.com/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories/) | "aren't enabled by default, even for public repositories" and "no activity in the past year" | 2026-12-27 | 2027-03-27 |
| `kfk-visible` | Fork networks | [Forks](https://docs.github.com/en/pull-requests/reference/forks) | "Public repository forks are public" and "can be accessible from other repositories in that network" | 2026-12-27 | 2027-06-27 |
| `kfk-sync` | `gh repo sync --force` | [gh](https://cli.github.com/manual/gh_repo_sync) | "Hard reset the branch of the destination repository to match the source repository" | 2026-12-27 | 2027-06-27 |
| `kfk-trial` | Trial merge, Git 2.38 on | [Notes](https://raw.githubusercontent.com/git/git/master/Documentation/RelNotes/2.38.0.adoc) | "learned a new mode where it takes two commits" | 2026-12-27 | 2027-12-27 |
| `kfk-rerere` | Pruned after 60 days | [git-rerere](https://git-scm.com/docs/git-rerere) | "resolved conflicts older than 60 days are pruned" | 2026-12-27 | 2027-12-27 |
| `kfk-silent` | Conflicts in meaning | [SAM](https://research.chalmers.se/en/publication/541567) | "nine detected conflicts out of 29" | 2026-12-27 | 2027-12-27 |
| `kfk-dep3` | Patch headers | [DEP-3](https://dep-team.pages.debian.net/deps/dep3/) | "Any value other than \"no\" or \"not-needed\" means that the patch has been forwarded upstream." | 2026-12-27 | 2027-06-27 |
| `kfk-gpl2` | Marking, per file | [GPL-2.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-2.0-only.txt), [LGPL-2.1](https://raw.githubusercontent.com/spdx/license-list-data/main/text/LGPL-2.1-only.txt) | "the date of any change" and "the files modified to carry prominent notices" | 2026-12-27 | 2027-12-27 |
| `kfk-gpl3` | Marking the work; rights kept | [GPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-3.0-only.txt) | "stating that you modified it, and giving a relevant date" and "irrevocable provided the stated conditions are met" | 2026-12-27 | 2027-12-27 |
| `kfk-pep440` | Local versions | [Version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) | "SHOULD be used by downstream projects" and "MUST NOT allow the use of local version identifiers" and "MUST be ignored when matching versions" | 2026-12-27 | 2027-12-27 |
| `kfk-ai-no` | Refused | [Gentoo](https://wiki.gentoo.org/wiki/Project:Council/AI_policy), [NetBSD](https://www.netbsd.org/developers/commit-guidelines.html) | "It is expressly forbidden to contribute" and "must not be committed without prior written approval" | 2026-12-27 | 2027-03-27 |
| `kfk-ai-some` | Limited | [QEMU](https://qemu.readthedocs.io/en/master/devel/llm-usage.html), [CPython](https://devguide.python.org/getting-started/ai-tools/) | "write large parts of functional code are currently not allowed" and "reserved for contributors working without AI assistance" | 2026-12-27 | 2027-03-27 |
| `kfk-ai-yes` | Accepted | [LLVM](https://llvm.org/docs/AIToolPolicy.html), [Kernel](https://docs.kernel.org/process/generated-content.html), [its agents page](https://docs.kernel.org/process/coding-assistants.html) | "AI usage must be disclosed" and "be transparent about the origin of content" and "AI agents MUST NOT add Signed-off-by tags." | 2026-12-27 | 2027-03-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Git, the Linux kernel, QEMU | Commands, AI rules | GPL-2.0: short quotes |
| GitHub Docs, `gh`, Gentoo, CPython, LLVM | Settings, AI rules | CC BY 4.0, MIT, CC BY-SA 4.0, CC0, Apache-2.0 with exceptions: short quotes |
| GitHub's changelog, DEP-3, PyPA, NetBSD, the SAM study | Alerts, names, versions, AI rules, conflicts | Not stated there: short quotes |
| License texts | Marking | Verbatim copies allowed: short quotes |
| Our runs: Git 2.43.0, Python 3.13, Linux | The recipes | Our own |
