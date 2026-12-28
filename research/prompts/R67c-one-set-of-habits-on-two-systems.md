# RESEARCH RUN R67c: One set of habits on Windows 11 and Linux, and what the first run left open

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs the existing module `mixed-windows-linux`, which has room for about a page more. It's the second half of what the first R67 run didn't reach. The module already holds dual boot, WSL basics, SMB, remote desktop and exFAT. Other skills hold writing code for both systems, PowerShell and Bash, and backup rules, so leave those out except where one person moves between the two.

The reader is one person who uses both systems every week: a PC that starts either Windows 11 Pro or an immutable Linux desktop, and a company PC on Windows 11. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Microsoft Learn, systemd's, the Linux kernel's, BlueZ's, KDE's and GNOME's documentation, Flatpak's, Homebrew's, Distrobox's, the Dev Containers specification, mise's, uv's and chezmoi's documentation, the FIDO Alliance, password managers' and sync tools' own pages, CUPS and OpenPrinting, and the UEFI Forum. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eighteen runs, of 480 checked claims 71 were wrong in whole or part and 61 more couldn't be used, mostly versions, dates, rates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R67c · FORM: research-result v1
Save as: R67c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about package managers, dotfiles, passkeys on Linux, Bluetooth on a dual-boot PC, and backups that cover both systems, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## Already settled (don't research these again; correct one only if a primary source now says otherwise)

- Each system on its own disk is safest, though firmware, Secure Boot keys and the TPM are shared.
- The 2023 Secure Boot certificate must be added and the 2011 one kept.
- Linux's `ntfs3` driver doesn't refuse a hibernated Windows volume by itself; Fast Startup should be off.
- Windows 11 Pro requires SMB signing and refuses guests since 24H2; Home doesn't require signing.
- Windows Home can't host Remote Desktop.

## What we believe (confirm or correct each)

- winget covers most desktop programs on Windows, and Flatpak plus Homebrew covers most on an immutable Linux.
- PowerShell 7 runs on both, but few Linux users have it, so Bash (Git Bash on Windows) is the commoner shared shell.
- One Git repository of settings with chezmoi serves both systems better than symbolic links.
- A Bluetooth keyboard or headset pairs with one system at a time, and the key must be copied to use it in both.
- A LUKS disk unlocked by the TPM stops unlocking after some firmware or Secure Boot changes, so a passphrase stays enrolled.
- Windows turns Fast Startup back on after some feature updates.
- Passkeys saved in Windows Hello don't follow a person to Linux, and ones in a password manager do.

## Questions

1. Installing and building without an administrator: winget, Flatpak, Homebrew, Distrobox, Dev Containers, mise and uv on each system; which need rights or a reboot; what a company PC usually blocks; keeping one list of programs that rebuilds either system; and licenses that change at work.
2. One set of settings: shells, terminal, editor, Git, SSH keys and secrets on both; dotfile tools compared; line endings and paths that break them; and keeping a person's own and a company's accounts, keys, browser profiles and data apart on one PC.
3. What the two systems fight over on one PC: Bluetooth pairing keys, TPM-bound LUKS and BitLocker, whether enrolling a Linux signing key makes BitLocker ask for its recovery key, `Suspend-BitLocker` on Windows Home, whether updates turn Fast Startup back on, a Microsoft source for `RealTimeIsUniversal`, and repairing each system's start-up by hand, step by step.
4. Working across them: passkeys and password managers on both, sync tools (Syncthing and others) with their conflicts, NFS and SSH file access, one keyboard and mouse for two PCs on Wayland, RustDesk and other remote control, Windows Protected Print and driverless printing from Linux, and one backup plan that covers both systems with a tested restore of each.
