---
name: optical-discs
description: "CD, DVD and Blu-ray drives, chiefly from Linux: identifying a drive, its settings, speed and noise, root and SCSI commands, disc quality scans, firmware and what ruins a drive. Read it before advising on or changing one, and for any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-26"
---

# Optical discs

**This page is an index. Before you answer, read the module file below that fits the request**
(`references/<module>.md`, and each one the request spans): the module holds the facts, versions and checks an
answer needs, and this page doesn't.

Optical drives as hardware, for someone who owns one and prefers open tools: what a drive is, what it really
does, how to set it, scan discs with it and decide on firmware. Ripping audio CDs and copying DVD, Blu-ray and
data discs aren't covered yet: say so, and answer from primary sources. Administering the Linux host belongs to
`operations`' `linux`, and unattended test runs on a device to `testing`'s `acceptance-runs`. The advice is
general: no detail of any one person's drive.

## What applies to every module

These summarize the module; it holds the cases, the facts and the reasons, so read it before
answering.

1. **Ask for the model, firmware, chip and label date first.** One name can cover different hardware.
2. **Test what a drive claims.** Its declared speed and features are claims.
3. **Read before changing, change without saving, and put it back.**
4. **Never send a firmware, region or erase command to see what happens.**
5. **Firmware last,** for a named need, with a backup, on a drive its owner can afford to lose.
6. **Mask the serial number** in anything shared.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`optical-drives`](references/optical-drives.md) | Identifying a drive and its features, C2 and read offset; speed, noise and Pioneer's Quiet Mode; which SCSI commands need root on Linux, containers and the locked tray; replacing a Windows-only utility; scanning disc quality with QPxTool; OmniDrive, MakeMKV, freemkv and makers' firmware; commands that ruin a drive; and studying an undocumented one |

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
