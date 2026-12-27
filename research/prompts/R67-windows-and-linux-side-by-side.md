# RESEARCH RUN R67: Windows 11 and Linux side by side, at home and at work

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `mixed-windows-linux`, on people who use both systems, and on Linux PCs in a company run on Microsoft's tools. The skills already hold writing one program for both systems (paths, names, line endings, secret stores), administering Windows Server and Active Directory, Linux administration, Microsoft 365 conditional access, backups and Linux gaming, so leave those out except where the two systems meet.

The readers are one person with a PC that starts either Windows 11 Pro or an immutable Linux desktop, and a small company of 20 to 100 users on Active Directory and Microsoft 365 that has, or is thinking of, a few Linux PCs. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Microsoft Learn, the documentation of WSL, Intune, Entra ID, OneDrive and Windows' disk and boot tools, the Linux kernel's, systemd's, Samba's, SSSD's, Himmelblau's, Fedora's, Universal Blue's, Ubuntu's, KDE's and GNOME's documentation, the UEFI Forum, and the vendors' own pages for browsers, Teams, OneDrive clients and password managers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last four runs about one checked claim in four was wrong in whole or part, mostly versions, dates and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are six questions: answer each one fully before starting the next, and list what you didn't reach under "Not covered". A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R67 · FORM: research-result v1
Save as: R67-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about dual boot, NTFS on Linux, BitLocker, WSL, Samba and joining Linux to Entra ID, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Each system is safest on its own disk with its own EFI partition, so an update to one can't stop the other from starting.
- Windows' Fast Startup leaves its NTFS volumes in a state Linux shouldn't write to, so turn it off on a dual-boot PC.
- Linux's `ntfs3` driver writes NTFS well enough for sharing files, but games and program folders belong on a Linux file system.
- exFAT is the plain choice for a USB drive both systems use, and it has no journal and no Linux permissions.
- Changing Secure Boot, the firmware or the boot order can make BitLocker ask for its recovery key, so save it first.
- The two systems disagree on whether the PC's clock holds UTC or local time, and the fix is made on one side.
- WSL 2 is quick on its own file system and slow on `/mnt/c`, so keep a project on the side whose tools use it.
- A company can manage WSL by policy, and some block it because Windows security tools see little inside it.
- Intune manages Ubuntu and Red Hat desktops in part: it checks compliance and sets little.
- Teams, Outlook and Office on Linux are the web versions, and OneDrive has no Microsoft client there.
- SMB is the usual way to share files between the two, and Linux needs SMB 3 with signing to reach a hardened Windows server.
- Drives, webcams, docks and fingerprint readers bought for Windows are the commonest cause of a Linux trial failing.

## Questions

1. One PC, two systems: disks, boot partitions and boot managers, Secure Boot and TPM, BitLocker and LUKS, Fast Startup, clocks, Bluetooth pairing, shared data partitions and file systems, updates that break the other system, and recovering each. Say what differs on an immutable Linux desktop.
2. WSL and virtual machines: WSL 2 today, its networking, graphics, USB and file speed, what it can't do, how a company controls and watches it, licenses for Docker Desktop and its replacements, Windows in a virtual machine on Linux, and choosing between these and a second system.
3. Sharing between PCs: files over SMB, NFS and SSH, sync tools, permissions and names that differ, clipboard, screen and keyboard sharing, remote desktop each way (RDP, GNOME and KDE remote desktop on Wayland, RustDesk and others), printers and scanners, and passwords and passkeys on both.
4. Linux PCs in a Microsoft company: joining Active Directory or Entra ID, single sign-on, Kerberos, Intune and compliance, disk encryption with recovery keys, security agents, VPNs, certificates, Wi-Fi with 802.1X, and what an insurer or auditor asks. What's supported by the vendor, what works without support, and what doesn't work.
5. Doing the job on Linux: Microsoft 365 in the browser, the desktop apps people miss, document fidelity with LibreOffice and others, Teams calls and screen sharing on Wayland, ERP and CAD clients, running a Windows program with Wine or by remote app, and published accounts of organizations that moved some desks to Linux or moved back, with figures.
6. One set of habits for both: package managers (winget, Flatpak, Homebrew, dnf, apt), shells (PowerShell on both, Bash, Git Bash), dotfiles and settings that follow a person, developer environments without administrator rights (Dev Containers, Distrobox, mise, uv), keeping personal and company accounts and data apart on one PC, and backups that cover both systems.
