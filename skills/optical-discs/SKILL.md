---
name: optical-discs
description: "CDs, DVDs, Blu-rays and their drives, chiefly on Linux: ripping audio CDs and proving it, copying, rescuing, writing and storing discs, drive settings, buying, firmware. Read it before advising on a disc or drive, and for any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Optical discs

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Optical discs and drives, for someone who prefers open tools: what a drive is and really does, how
to buy, set and flash one, how to rip an audio CD and show the copy is right, and how to save, write
and keep other discs. Administering the Linux host belongs to `operations`' `linux`, and unattended
test runs on a device to `testing`'s `acceptance-runs`. The advice is general; the one drive it
names results for is an example.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Ask for the model, firmware, chip and label date first.** One name can cover different
   hardware.
2. **Test what a drive claims.** Its declared speed and features are claims.
3. **Read before changing, change without saving, and put it back.**
4. **Never send a firmware, region or erase command to see what happens.** Linux doesn't always stop
   one: a program that can write to `/dev/sgN` can flash the drive without root.
5. **Firmware last,** for a named need, with a backup, on a drive its owner can afford to lose.
6. **Mask the serial number** in anything shared, in text and in hex.
7. **A copy is right when something outside the drive says so:** a database match for an audio CD, a
   checksum for data. Otherwise say "not verified".
8. **Keep the untouched copy,** its log and its map of missing sectors. Convert a copy of it.
9. **Ask whether a video disc is protected,** and say once what the law is where the person lives.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`optical-drives`](references/optical-drives.md) | Identifying a drive and its features, C2 and read offset; speed, noise and Pioneer's Quiet Mode; which SCSI commands need root on Linux, containers and the locked tray; replacing a Windows-only utility; scanning disc quality with QPxTool; and commands that ruin a drive |
| [`audio-cd-ripping`](references/audio-cd-ripping.md) | Ripping music CDs with cyanrip, whipper, riprip or redumper; the read offset; what AccurateRip, CTDB, C2 and `flac -t` prove; scratched discs and CTDB repair; pregaps, hidden tracks, CD-Text, pre-emphasis and HDCD; and what to keep |
| [`video-and-data-discs`](references/video-and-data-discs.md) | Saving a DVD, Blu-ray or data disc to an image, and rescuing a damaged one with ddrescue; FFmpeg, HandBrake, MakeMKV and media servers; copy protection and the law in the US, UK and Canada; writing and checking discs, repair data, M-DISC, and how long discs last |
| [`drive-firmware`](references/drive-firmware.md) | Which drive to buy, labels, boards, rebadges and fakes; USB adapters that drop out; who can flash a drive on Linux; OmniDrive, redumper, MakeMKV's sdftool, freemkv-flash and makers' firmware; and the steps before and after a flash |
| [`drive-profiles`](references/drive-profiles.md) | Finding out and recording what any drive really does: a baseline script, the test for each ability, sorting other people's claims into measured, reported, wrong here and unknown, where drive data lives, what open software can set by maker, and a finished Pioneer BDR-209D profile |
| [`drive-study`](references/drive-study.md) | Working out an undocumented drive: the order to work in, what every drive shares and what each maker changes, which files to ask for and what each gives, how risky each step is, what a script needs before it changes a setting, whether a speed changes later, and which second of a track reads wrong |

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
