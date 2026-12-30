---
name: linux-gaming
description: "Linux gaming: Proton and GE-Proton, Steam Play, ProtonDB and Deck ratings, anti-cheat, Bazzite and handheld PCs, ntsync, Lutris, Heroic, gamescope, MangoHud. Read it before fixing or setting up games on Linux, or a question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-03"
---

# Linux gaming

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Running Windows games on Linux, on a desktop or a handheld PC: Steam's Proton and the community
GE-Proton, choosing a version for one game, what ProtonDB and Steam Deck ratings measure,
anti-cheat, Bazzite and other image-based gaming systems, ntsync, launchers outside Steam,
gamescope and MangoHud, and the common problems with documented fixes. Administering a Linux
host, its boot, SELinux and updates belongs to `operations`' `linux`; reading a log as evidence
to `operations`' `log-analysis`. The advice is general: no detail of any one person's machine.

## What applies to every module

These summarize the module; it holds the cases, the facts and the reasons, so read it before
answering.

1. **Ask for the game, the Proton version, the GPU and driver, and the OS image** before
   advising: compatibility is per game and per version.
2. **Change the Proton version per game, never for every game,** and keep the last version that
   worked installed.
3. **Anti-cheat is the developer's switch.** Never suggest working around it.
4. **On an image-based system, change the system last,** and roll back a bad update before
   repairing it.
5. **Take every version from the module's Facts or its source,** never from memory.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`linux-gaming`](references/linux-gaming.md) | Windows games on Linux: Proton, Proton Experimental and GE-Proton, forcing a version per game, launch options and Proton logs, ProtonDB and Steam Deck ratings, Easy Anti-Cheat, BattlEye and kernel anti-cheat, Bazzite's images, updates, rollback and pinning, ntsync, Lutris, Heroic and Bottles, gamescope and MangoHud, and fixes for shader stutter, controllers, lost Steam Cloud saves and Denuvo lockouts |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
