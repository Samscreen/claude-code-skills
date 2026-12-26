# RESEARCH RUN R51: DVDs, Blu-rays and data discs on Linux: reading, saving and writing them

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on everything but audio CDs: home video on DVD and Blu-ray, data discs, old backups, and writing discs meant to last. The readers are a person moving their own discs to files on Linux, and someone in a small company with twenty years of CD-R and DVD-R backups in a cabinet. They need to know what's lawful, what's readable, and how to check that a copy is complete. Companion runs cover drives and firmware (R49) and audio CDs (R50).

## Rules

1. Primary sources first: each program's own documentation and repository (ddrescue, dvdisaster, HandBrake, FFmpeg, libdvdread, libbluray, MakeMKV, redumper, Aaru, xorriso, growisofs), the Library of Congress, NIST, the Canadian Conservation Institute and national archives, and the US Copyright Office's and EU's own texts. Use secondary sources only where no primary source covers the point, and label them "secondary". Label a forum post "forum", with its date and whether others confirmed it.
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R51 · FORM: research-result v1
Save as: R51-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a careful user must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
6. Changing in the next 12 months: products ending, projects abandoned or starting, announced breaking changes, law.
7. Common mistakes, including those AI assistants make about DVD, Blu-ray and disc preservation, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- In the United States, breaking a disc's copy protection is barred by 17 U.S.C. 1201, even to copy a disc you own for yourself. The Copyright Office has refused an exemption for personal copies more than once.
- The current exemptions run to October 2027. The tenth review opened in June 2026, and its proposed rule came out on 28 October 2026.
- MakeMKV reads DVD, Blu-ray and Ultra HD Blu-ray on Linux. It isn't open source, and Ultra HD discs need a drive it can use in its LibreDrive mode.
- HandBrake converts video but doesn't break copy protection itself.
- GNU ddrescue with a 2,048-byte block is the right tool for a damaged data disc or an unprotected DVD, but not for an audio CD.
- An ISO image made with `dd` can be cut short or have padding, so its size must be compared with the file system's.
- dvdisaster adds error-correction data for a disc before it fails, and can use it later. Its original author has stopped, and forks carry it on.
- Recordable discs vary widely: some CD-Rs outlast DVD-Rs, and recordable Blu-ray is worse than people think. No maker's lifetime figure should be trusted alone.
- M-DISC's thousand-year claim rests on the maker's tests and a few others.
- A disc isn't a backup by itself: it needs a second copy, checksums and a date to check it.

## Questions

### Priority

1. What's lawful, in plain words with primary sources, for the United States, Canada, the United Kingdom and the European Union: copying your own unprotected disc, a protected DVD or Blu-ray, a region-locked disc and an old software disc; what each exemption in force covers; and what the tenth US review proposes. Mark what's unsettled, and say this isn't legal advice.
2. Making a complete copy of a disc on Linux and proving it's complete, by kind of disc: data CD, multisession, DVD-Video, DVD-R, Blu-ray, BD-R, UDF versions and mixed-mode. Which program for each, the exact commands, checking the size, checksums, reading twice on different drives, and what error messages in `dmesg` mean.
3. Rescuing a failing disc: ddrescue's options for optical discs and why, dvdisaster, redumper, combining reads from several drives, cleaning and resurfacing, disc rot and dye fading, when to stop and call a service, and recording what was lost. Give measured results where there are any.
4. Home video, from a disc to a file that plays everywhere: finding the right title, chapters, subtitles, several sound tracks, interlaced and film-rate video, keeping the original against re-encoding, sensible 2026 settings for x264, x265, SVT-AV1 and hardware encoders, HDR and Dolby Vision, checking the result, and naming files for Jellyfin, Plex and Kodi. Cover discs that open without breaking protection first.
5. Twenty years of CD-R and DVD-R backups in a small company: sorting, sampling, reading many discs quickly with one or several drives or a disc robot, naming and checksums, old formats such as Nero, Roxio, Backup Exec and packet-written UDF, what to keep, and how to destroy discs that hold personal data by NIST SP 800-88.

### Standard

6. Writing discs meant to last in 2026: which media are still made and by whom, M-DISC and archival BD-R, burn speed, verifying after writing, error-correction data, storage temperature and humidity, labels and pens, and what the Library of Congress, NIST and others recommend today, with their studies' sample sizes.
7. The programs on Linux: K3b, Brasero, xorriso, cdrtools against cdrkit, growisofs, udftools and others: which are maintained, which write Blu-ray well, and known faults.
8. Old software and game discs: what Redump, the Internet Archive and national libraries do, the image formats that keep protection and sub-channel data, and why an ISO file often isn't enough.
9. Playing discs directly on Linux: DVD menus, Blu-ray menus with libbluray and Java, region codes, and which players work.
