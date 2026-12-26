# RESEARCH RUN R50: Ripping audio CDs accurately, and proving it

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on getting audio off a CD exactly, and showing that it's exact. The readers are people archiving their own collection on Linux, and developers of ripping programs. They measure themselves against Exact Audio Copy (EAC) on Windows. A quietly wrong copy is worse than a failed one, since the disc may not be readable again. A companion run (R49) covers choosing, testing and flashing drives, and another (R51) covers DVD, Blu-ray and data discs.

## Rules

1. Primary sources first: the MMC specifications' public drafts, source code and documentation of cyanrip, the other maintained Linux rippers, whipper, libcdio-paranoia, cdrdao, redumper and CUETools, and Exact Audio Copy's, dBpoweramp's, AccurateRip's and MusicBrainz's own pages. Use secondary sources only where no primary source covers the point, and label them "secondary". Label a forum post "forum", with its date and whether others confirmed it.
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R50 · FORM: research-result v1
Save as: R50-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a careful user must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
6. Changing in the next 12 months: products ending, projects abandoned or starting, announced breaking changes, law.
7. Common mistakes, including those AI assistants make about audio CD ripping, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Reading a track twice and getting the same data doesn't prove it's right: an error can repeat identically. Only a checksum from someone else's disc can show it.
- The READ CD command has no flag to skip the drive's cache, so ripping programs defeat it by seeking away or reading enough to push the data out.
- A clean C2 result proves nothing unless the drive is known to report C2 truthfully.
- The read offset belongs to the drive model. AccurateRip's list has about 4,800 drives, and a wrong offset shifts every track without any error.
- AccurateRip's values are position-weighted sums, not CRCs. Version 1 misses about 3 percent of the data, and version 2 mends that.
- CUETools' database holds Reed-Solomon parity, so it can repair some bad rips, which AccurateRip can't.
- Neither database, nor a MusicBrainz disc ID, depends on the pregaps, so nothing outside checks an INDEX 00 position.
- Formatted Q sub-channel data can be a neighboring sector's with a valid CRC, so raw P-W data is safer for finding pregaps.
- libcdio never reports pregaps on a physical drive, and its CD-Text call gives the same answer for "none" and "unreadable".
- libcdio-paranoia hangs on a bad sector with a retry limit below 5, and with paranoia turned off can fail to return at all.
- whipper's last release was in 2021, so a newer command-line ripper such as cyanrip is the better choice on Linux.
- Music trackers' log checkers score EAC and XLD logs, and give other programs nothing however good the rip.

## Questions

### Priority

1. What makes a rip provably right, step by step: secure reading, C2, overlapping reads, cache defeat, offsets, test and copy, AccurateRip v1 and v2, CUETools' database, and comparing decoded audio. For each, say what error it catches, what it can't, and any measured figures. Say what a truthful log may claim.
2. Drive offsets: how the reference was set and the dispute over it, finding the offset of a drive that isn't listed, from Linux, which test discs work, what offset at the disc's edges loses, and which drives read into the lead-in and lead-out. Name the authoritative lists and their terms of use.
3. Pregaps, INDEX 00 and other indexes, hidden track one audio, pre-emphasis, CD-Text, ISRC and catalog numbers: how each is stored, how programs find it, how EAC's gap methods A, B and C differ in the commands they send, where drives lie, and how to check a result with no outside database.
4. Damaged discs: what to try, in what order, from cleaning and polishing to a second drive, slow speeds, redumper, riprip, repeated passes merged from several drives, and CUETools repair. Say when to stop, what harms a disc, and how to record what couldn't be recovered.
5. The programs today, compared for a Linux user: cyanrip, every other maintained command-line ripper, whipper, redumper with CUE splitting, abcde, fre:ac, EAC under Wine, dBpoweramp under Wine, CUERipper, XLD and others. Give the features that matter for accuracy, not opinion, with maintenance state and known open bugs.

### Standard

6. AccurateRip and CUETools' database for developers: the published formulas, frame 450 and why, how to query them, their terms, whether each accepts submissions from other programs and how, and what a polite client does.
7. Copy-protected and non-standard discs: Cactus Data Shield and others, wrong tables of contents, enhanced and mixed-mode discs, HDCD, SACD hybrids and discs over 80 minutes. Say how each shows itself on Linux and what the law allows in the United States and the European Union.
8. Metadata and storage: MusicBrainz, Discogs, GnuDB and CD-Text with their terms, FLAC settings that matter, cue sheets, one image against separate tracks, checking an old collection of rips, and keeping it for decades.
9. What people trying to do this on Linux complain about most, from 2024 to 2026 issues and forums, by theme and with links.
