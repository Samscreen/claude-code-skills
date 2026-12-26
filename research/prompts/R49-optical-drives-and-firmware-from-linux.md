# RESEARCH RUN R49: Optical drives and their firmware, from Linux

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a module, written on 26 December 2026 and still short on firmware, buying and quality scanning, on CD, DVD and Blu-ray drives as hardware: choosing one, seeing what it can do, setting it, testing discs with it and changing its firmware. The reader runs Linux, owns one or a few drives, and prefers open-source tools, because most drive programs are for Windows only. Wrong advice on firmware can ruin a drive that is no longer made. Two companion runs cover ripping audio CDs (R50) and DVD, Blu-ray and data discs (R51), so leave those out except where the drive decides the result.

## Rules

1. Primary sources first: the MMC and SPC command specifications' public drafts, the Linux kernel's documentation and source, sg3_utils, libcdio and udev, each project's own repository (redumper, OmniDrive, freemkv, QPxTool, Aaru, DiscImageCreator), and drive makers' own pages. Use secondary sources only where no primary source covers the point, and label them "secondary". Label a forum post "forum", with its date and whether others confirmed it.
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every program, library and firmware project, give the current stable version and its release date with the year, its license, whether it runs on Linux, and whether it's maintained. Flag anything abandoned.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Say for each fact whether it was measured, read in source code or a specification, or only claimed, and which drive model and firmware it holds for. Never stretch one model's behavior to all drives.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Never link a download of a maker's copyrighted firmware, a leaked key or an unofficial copy of a standard. Name the project or the standard and cite its own page. ISO's site bars AI use of its content, so don't quote it.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R49 · FORM: research-result v1
Save as: R49-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a careful user must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
6. Changing in the next 12 months: products ending, projects abandoned or starting, announced breaking changes, law.
7. Common mistakes, including those AI assistants make about optical drives and firmware, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Few makers still build internal Blu-ray writers. Pioneer has left the business, and whether LG (Hitachi-LG Data Storage) and ASUS still make new drives is unclear.
- Linux reaches a drive as `/dev/srN` and `/dev/sgN`. A user usually needs the `cdrom` group, and a program needs `/dev/sgN` or the SG_IO call to send drive commands. The kernel then decides by the command's first byte: some need only read access, some write access, and the rest root on the host itself.
- A drive's capabilities page (mode page 2Ah) is what it declares, not what it does. One Pioneer BDR-209D denied C2 error pointers there, yet returned them.
- Pioneer's Quiet Mode can be read and set from Linux with bytes that QPxTool and `pioneer-optical` publish. Whether a saved mode outlasts a power cut isn't known.
- A mode-page bit the drive marks as changeable may be accepted and then ignored, and SET CD SPEED is only a request.
- QPxTool is the only open-source program for Linux that scans C1, C2, PI and PO errors. The original stopped in 2020; the `speed47/qpxtool` fork is maintained and adds a test mode for some LG drives, such as the BU40N.
- QPxTool's Pioneer plugin also matches Pioneer's Blu-ray drives by wildcard and sends them WRITE BUFFER commands, so running it on one is a risk.
- OmniDrive is open firmware for Hitachi-LG drives on the MediaTek MT1959 chip, sold as LG and ASUS. It adds lead-in, lead-out and raw reading, and is built by patching the maker's own file.
- Older drives of the same model name (board codes JB7 and JBC5, about 2015 and before) can be ruined by it, so the label and the board code matter more than the model name.
- redumper can flash some MT1339, MT1959, Samsung and Plextor drives but can't cross-flash. MakeMKV's `sdftool` can, and isn't open source. freemkv-flash is a beta that backs up firmware first.
- Later LG and ASUS firmware removed a cache-reading command and blocks downgrades, so a new drive may be worse for this work than an old one.

## Questions

### Priority

1. What can be bought today, new or used, for each job: reading audio CDs accurately, reading damaged discs, scanning disc quality, DVD, Blu-ray, Ultra HD Blu-ray, writing CD-R, DVD and M-DISC. Give the model, chip, connection, whether it's still made and by whom, what to read on the label, and which USB adapters pass every command through. Say what fails with age, such as belts, trays and lasers, and what can be repaired.
2. Finding out what a drive really does, from Linux, without changing it: identify the maker, model, firmware, chip and true manufacturer behind a rebadge; read its features and mode pages; and test C2 pointers, accurate stream, cache size, lead-in and lead-out reading, and speed. Give working commands with `sg_inq`, `sg_modes`, `sg_get_config`, `sg_raw`, `cd-paranoia -A`, redumper and others, what each prints, and which are safe.
3. Firmware on Linux, in full: what it controls; official updates and whether any maker ships a Linux or DOS updater; region codes; OmniDrive, MakeMKV's LibreDrive and patched firmware, freemkv, Kreon, Plextor and other open or patched firmware, with what each adds and for which boards; backing up what's there; flashing from Linux step by step by each project's own instructions; what breaks a drive, and how one is recovered. Say how to tell a safe target from an unsafe one before starting.
4. Settings that aren't firmware: speed, noise and spin-down, error-recovery bits, read-ahead cache, tray lock, and vendor features such as Plextor's GigaRec, SecuRec and SpeedRead and Pioneer's PureRead and quiet mode. Which can be set from Linux, with what program or command, which survive a power cut, and which drives obey.
5. Measuring disc quality from Linux: what C1, C2, CU, PI, PO, jitter, LDC and BIS mean, which numbers matter, which drives and programs measure them, whether scans from two drives can be compared, and what a good and a failing disc look like. Include current forks of QPxTool and their fixes.

### Standard

6. Linux trouble: a drive that disappears or is reset (libata and USB messages), a tray that opens or won't, programs fighting over the drive, containers and Flatpak or immutable systems such as Fedora Atomic reaching the drive, and passing a drive to a virtual machine to run a Windows-only tool, with what fails.
7. Windows-only programs, such as ImgBurn, Opti Drive Control, Nero DiscSpeed, PlexTools and Pioneer's utilities: the open-source equal on Linux, which run under Wine, and which have no equal.
8. The law on changing drive firmware and region codes in the United States and the European Union, in plain words, with primary sources. Say what's unsettled.
9. The best places to learn and ask, ranked by reliability, with their license and whether they're active: Redump's and Hydrogenaudio's wikis, MakeMKV's forum, MyCE and CDFreaks archives, and others.
