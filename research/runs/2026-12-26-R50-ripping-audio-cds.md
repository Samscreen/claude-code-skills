# Verification: R50 ripping audio CDs (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`audio-cd-ripping`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited, except that
three mentions of a fork this repository doesn't name were removed, each marked where it stood.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Two agreeing reads can share an error; clean C2 isn't proof | Verified, as a vendor's statement | dBpoweramp's page, and Exact Audio Copy's FAQ on testing C2 |
| AccurateRip v1 leaves about 3% of the data out; v2 fixes that | First half verified; the second is contested | Hydrogenaudio's wiki, and the two sums in cyanrip's code |
| CTDB checks a whole disc at any offset, and repairs small damage | Verified | CUETools' wiki, and the Reed-Solomon code in `CDRepair.cs` |
| cyanrip's options and defaults | Verified | Its README on `master` |
| cyanrip accepts any `-r` value alike | Refined: the limit is tested every fifth retry | `paranoia.c` in libcdio-paranoia |
| Formatted Q can hide a damaged frame behind a valid checksum (pull request 115) | Verified; that request is closed and 153 continues it | cyanrip's pull request 153 |
| libcdio gives no pregap from a Linux drive, and one answer for missing and unreadable CD-Text | Verified | libcdio's source |
| riprip needs C2 and accurate stream; its version | Verified; the version is 0.12.0 | Its README and tags |
| ctdb-cli needs .NET 8 | Contradicted: .NET 10 | Its README |
| Newest libcdio, cdrdao and Logchecker | Contradicted: 2.4.0, 1.3.0 and 0.8.6 | Their tags |
| whipper is stalled since 0.10.0 in 2021 | Verified | Its tags |
| A drive's cache answering a second read is caught by a flag in the program | Not verified | No source found; the module says to test the drive |

Not used from the report: other rippers it lists without assessing, and prices.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R50 · FORM: research-result v1
Save as: R50-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R50: Ripping audio CDs accurately, and proving it

A rip is provably right only when an independent outside record agrees with it. That means an AccurateRip match from other people's drives, or a CUETools database (CTDB) match. Read-twice, Test & Copy and a clean C2 result are all useful signals, but each one can pass an error that repeats. On Linux today, cyanrip's master branch is the most active accuracy-focused command-line ripper. Its last tagged release, though, is v0.9.3.1 from June 2024 (the year is inferred, see section 9).\[1\]\[2\] whipper's last release, v0.10.0 of 17 May 2021, is tagged "Pre-release" on GitHub.\[3\] Neither program checks CTDB natively, so verify finished images with a CTDB-capable tool afterwards.

Evidence labels used throughout: **(opened)** means I fetched the page on 26 Dec 2026 and copied the quote from it. **(search text only)** means I read the quote only in a search engine's extract of that page, so the receiving session must open the page and re-check it before relying on it. Rule 8 asks for every cited page to be opened. That was not possible for every source within this run's budget, and I have labelled each case rather than hide it.

## 1. Summary

- **Proof means an outside match.** A matching AccurateRip (AR) or CTDB entry from independent submitters is the only strong evidence of a bit-exact rip. Every in-drive method can miss an error that repeats identically: re-reading, Test & Copy, and C2.\[4\]
- **C2 is a hint, not a proof, even on drives that report it well.** dBpoweramp's maker tested this on one damaged disc. EAC with C2 enabled left 2 tracks with unreported errors on a Plextor PX-230A, and 3 on an NEC ND-2510A (claimed and measured by a vendor, so not independent).\[4\]
- **AR v1 checksums skip data.** "about 3% of the audio data is not counted" (Hydrogenaudio wiki). The v2 algorithm was meant to fix that, but its benefit is "suspect" according to the same wiki.\[5\] CUETools' author called v2 "fundamentally broken" for offset detection (forum, 2016).\[6\] Whether v2 "mends" v1 is therefore **contested**.
- **CTDB can repair, AR cannot.** CTDB stores a recovery record per disc of 188,160 bytes: "8*11760*16bit = 188160 bytes", according to python-cuetoolsdb's api.org (secondary, search text only). It can fix one continuous damaged area of 30 to 40 sectors on most discs, but only 4 scattered sectors in the worst case. Repair needs the whole-disc image, and the CTDB wiki itself treats a confidence of 2 or more as "probably undamaged".
- **A CTDB match does not prove your offset is right.** CTDB "is free of the offset problems", so it treats different offsets and pressings as the same disc.\[7\] Only an AR match, or a known-good offset, confirms the offset.
- **Pregaps: the first track matters and the others mostly don't.** The AR disc ID and the MusicBrainz disc ID both include the first track's start offset, so a track-1 pregap or hidden track one audio (HTOA) changes them. Neither database checks INDEX 00 positions of later tracks. CTDB ignores HTOA altogether.\[7\]\[8\]\[9\]
- **The offset reference itself is disputed by 30 samples.** It was challenged in late 2006, and the author of EAC declined to change it. Every AR-compatible ripper inherits that reference, which is harmless for comparing rips.\[5\]
- **Overreading into the lead-in and lead-out is drive-dependent.** Some drives refuse, some fail, and some return zeros. AR's checksum ignores the first 2,939 and last 2,940 samples of a disc, and CTDB ignores 10 frames at each end.\[5\]\[7\]
- **No public source gives the commands behind EAC's gap detection methods A, B and C.** EAC's own FAQ says only that "Some methods will work with some drives, the others won't". It adds that "A is the fastest one and C the slowest (if it works correctly!)" (https://www.exactaudiocopy.de/extraction-questions/, search text only). The Hydrogenaudio wiki says "the difference between them is unknown" (search text only). Any claim about the specific commands each method sends is unsourced.
- **cyanrip: maintained, with sharp edges.** It has 14 open issues. Its README warns that overread "may freeze ripping",\[10\] and a fork's release notes describe a hang with overread plus an offset, fixed in a fork as cyanrip#180 (search text only).\[11\] Pregap detection on physical drives is an open pull request (#115), not yet merged upstream.\[12\]
- **whipper: stalled, not gone.** It has 156 open issues and 40 open pull requests. Its own source warns that offsets above 587 samples can fail because of a cd-paranoia bug (search text only).\[13\]
- **Rip-log checkers do score whipper.** OPS's Logchecker and its ports score EAC, XLD and whipper logs.\[14\] A maintained fork also accepts dBpoweramp logs (search text only).\[15\] No checker I found accepts cyanrip logs.
- **For damaged discs, prefer stateful tools that can resume.** Rip Rip Hooray! (riprip) keeps the state of every sample across passes and drives.\[16\] v0.12.0 adds automatic CTDB repair (search text only).\[17\] redumper offers incremental refinement and refuses to split a dump that has errors unless forced.\[18\]\[19\]
- **The versions you will meet.** libcdio-paranoia 10.2+2.0.2 (7 May 2024).\[20\] EAC 1.8 (14 Jul 2024).\[21\] CUETools 2.2.6 (28 Jun 2024).\[22\] redumper b790 (25 Dec 2026).\[23\] XLD 20261212.\[24\] The current versions of cdrdao and libcdio are unresolved (section 9).
- **Rip and verify the whole disc with a cue sheet.** Without one, AR and CTDB lookups lose the disc layout. The CUETools documentation says the TOC "information is lost" if you rip to separate tracks without a .cue (search text only).\[9\]

## 2. Corrections

Each item below is a "What we believe" statement, followed by the verdict and the source.

1. **"Reading a track twice and getting the same data doesn't prove it's right … Only a checksum from someone else's disc can show it."**
   - The first half is **confirmed.** dBpoweramp's maker writes: "should an error be duplicated in both reads it will pass through undetected." Source: https://www.dbpoweramp.com/secure-ripper (opened).\[4\]
   - The second half needs **refining**, in two ways.
     - CTDB is a second outside database, beside AR, with its own CRC32 of the whole disc. Source: http://cue.tools/wiki/CUETools_Database (opened).\[7\]
     - An outside match is proof only if the submitters are independent. CTDB stores a recovery record from the first submission, and the CTDB wiki treats "2/X or higher" as the safe level, so a 1/x match is weak evidence.\[7\]\[25\]

2. **"The READ CD command has no flag to skip the drive's cache …"**
   - The spec text is **not verified.** I could not open a public MMC draft in this run.
   - The workaround is **confirmed** as practice. dBpoweramp's guide says the cache "is normally done by reading an area larger than the drives cache, by default CD ripper sets a 1024KB cache". Source: https://dbpoweramp.com/Help/dMCOSX/cd-ripper-setup-guide (search text only).\[26\]
   - One nuance: dBpoweramp logs show a separate "FUA Cache Invalidate" setting.\[27\] A ripper can therefore use Force Unit Access on some drives through a different read command. Source: a forum post of 5 Mar 2023, quoting a log line ("FUA Cache Invalidate: No"); it is a log excerpt, not a confirmation from others. https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/44074-new-trial-user-w-c2-pointers-inaccurate-vs-w-o-c2-pointers-success (search text only).\[27\]

3. **"A clean C2 result proves nothing unless the drive is known to report C2 truthfully."** This needs **strengthening.** A clean C2 result is not proof even on a drive that reports C2 truthfully.
   - dBpoweramp's maker: "no matter how good a C2 implementation is on any drive, errors can still sneak through". Source: https://www.dbpoweramp.com/secure-ripper (opened; vendor claim plus vendor measurement).\[4\]
   - A dBpoweramp forum user reports that "only 1 of the 5 drives I have used actually used C2 properly". Forum, March 2023; a single user, not independently confirmed (search text only).\[27\]

4. **"The read offset belongs to the drive model. AccurateRip's list has about 4,800 drives, and a wrong offset shifts every track without any error."**
   - "Belongs to the drive model" needs a **qualifier.** The offset is "normally constant for given make & model of CD drive" (Hydrogenaudio wiki, opened).\[5\] AccurateRip also removes ("purges") models "found not to have a constant drive offset (perhaps different manufacturing batches, or firmwares)". Source: AccurateRip's list text as mirrored in DiscImageCreator's driveOffset.txt (search text only, secondary).\[28\]
   - "About 4,800 drives" has **no primary count.** One secondary source, a Digr blog post, says AccurateRip's offset database covers "just under 5,000 drives" (https://getdigr.app/blog/how-to-rip-a-cd-collection/, search text only). I did not count the AccurateRip list myself.
   - "Without any error" needs **refining.** The drive reports no error. However, an AR lookup will fail to match, or will match only at a different offset, and CUETools can detect and correct the offset afterwards. A CTDB check, being offset-blind, will not reveal it.\[7\]\[9\]

5. **"AccurateRip's values are position-weighted sums, not CRCs. Version 1 misses about 3 percent of the data, and version 2 mends that."**
   - "Not CRCs" is **confirmed** by a forum post: "AccurateRip CRC checksums are not CRC32" (Hydrogenaudio, 27 May 2023; search text only).\[29\]
   - "Misses about 3 percent" is **confirmed**: "about 3% of the audio data is not counted in the checksum at all". Source: https://wiki.hydrogenaudio.org/index.php?title=AccurateRip (opened, last edited 24 Nov 2021).\[5\]
   - "v2 mends that" is **contested.**
     - For: the same wiki says an improved algorithm "was implemented for AccurateRip v2 checksums".\[5\]
     - Against: the wiki also says "How much improvement the v2 checksum has over the original is suspect".\[5\] In a forum post of 20 Jul 2016, CUETools' author wrote that v2 "lost the symmetry that allowed V1 to be offset-corrected" (search text only).\[6\]

6. **"CUETools' database holds Reed-Solomon parity, so it can repair some bad rips, which AccurateRip can't."**
   - Repair is **confirmed**, and there are limits. The CTDB wiki describes "a 180KB recovery record" and the ability to "correct small amounts of errors". The best case is about half a second of continuous damage, and the worst case is "4 non-continuous damaged sectors". Repair needs the whole disc. Source: http://cue.tools/wiki/CUETools_Database (opened).\[7\]
   - "Reed-Solomon" is **supported by a secondary source only.** The CTDB wiki pages I opened say just "recovery record". python-cuetoolsdb's api.org, which documents CTDB, says: "The basic algorithm is Reed-Solomon code on 16-bit words… a (65536,65528) code, which produces 8 words for each column." Source: https://github.com/bmwalters/python-cuetoolsdb/blob/main/api.org (search text only). Confirm it against the CUETools.CTDB source code.

7. **"Neither database, nor a MusicBrainz disc ID, depends on the pregaps, so nothing outside checks an INDEX 00 position."** This is **partly wrong.**
   - AR identifies discs "by the track lengths, with the track 01 pregap and data tracks included". Source: Hydrogenaudio CUETools wiki (search text only).\[9\]
   - The MusicBrainz disc ID hashes track 1's start offset and the lead-out offset. MusicBrainz's page lists "track 1: 150 (150 + 0)". Source: https://musicbrainz.org/doc/Disc_ID_Calculation (opened by the subagent).\[8\]
   - So a track-1 pregap does change both IDs. CTDB alone "doesn't require the length of the track#1 pregap (HTOA)".\[7\]
   - The INDEX 00 positions of tracks 2 and later are indeed checked by no outside database. AR checksums take the gaps as part of the preceding track: they "must be included in the rip" (Hydrogenaudio AccurateRip wiki, opened).\[5\]

8. **"Formatted Q sub-channel data can be a neighboring sector's with a valid CRC, so raw P-W data is safer for finding pregaps."**
   - The specific mechanism is **not found.**
   - Related practice: redumper stores subchannel data "raw, multiplexed, and uncorrected" and corrects Q in memory (redumper README, search text only). cyanrip PR #115's author planned "error checking with the Q subchannel CRC16s" (opened).\[12\]\[30\]

9. **"libcdio never reports pregaps on a physical drive, and its CD-Text call gives the same answer for 'none' and 'unreadable'."**
   - The pregap half is **partly supported.** cyanrip needed an open pull request titled "Add pregap detection for physical CDs." to find pregaps on drives (https://github.com/cyanreg/cyanrip/pull/115, opened). Its commit text says cyanrip "only trusted the disc's TOC (cdio_get_track_pregap_lsn())" (search text only).\[12\]
   - "Never" is **not verified** in libcdio's source.
   - The CD-Text half is **not found.** The subagent recalled from memory that the call returns NULL, which is unverified.

10. **"libcdio-paranoia hangs on a bad sector with a retry limit below 5, and with paranoia turned off can fail to return at all."** As stated, this is **not found.**
    - Related, documented hangs and failures:
      - cyanrip with -O (overread) plus a drive offset hung because paranoia "retried them forever". A fork reports this fixed in cyanrip#180 (nicosp/cyanrip-msvc-dist release notes, search text only).\[11\]
      - whipper's code warns that offsets above 587 may fail with "file size 0" (whipper source, search text only).\[13\]
      - libcdio-paranoia 10.2+2.0.2 fixed "A 6-year-old bug, seen primarily by Whipper users" with large or negative offsets (release page, search text only).\[20\]

11. **"whipper's last release was in 2021, so a newer command-line ripper such as cyanrip is the better choice on Linux."**
    - The date is **confirmed**: v0.10.0 (2021-05-17), labelled "Pre-release" (https://github.com/whipper-team/whipper/releases, opened).\[3\]
    - The conclusion needs **refining.** cyanrip's newest tagged release is v0.9.3.1 from June 2024, with the year inferred.\[1\] Its active work is on master and in forks, including [a fork's name removed].\[2\]\[31\]
    - Choose on features rather than age:
      - cyanrip verifies AR v1 and v2 and handles deemphasis, HDCD and data tracks.\[32\] It has no CTDB support.\[10\]
      - whipper has a log format that the trackers' checkers accept.

12. **"Music trackers' log checkers score EAC and XLD logs, and give other programs nothing however good the rip."** This is **wrong.** One port of OPS's Logchecker "scores EAC, XLD and whipper rip logs" (https://github.com/djl/logchecker, search text only).\[14\] A maintained fork lists "EAC, XLD, dBpoweramp & Whipper" (https://github.com/Nirzak/logchecker-fork, search text only).\[15\] cyanrip logs are not supported by any checker I found.

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | AR v1 checksum coverage | about 3% of audio is not counted | https://wiki.hydrogenaudio.org/index.php?title=AccurateRip | "about 3% of the audio data is not counted in the checksum at all" | page edited 24 Nov 2021 (opened)\[5\] |
| 2 | AR v2 improvement | disputed | same | "How much improvement the v2 checksum has over the original is suspect" | 24 Nov 2021 (opened)\[5\] |
| 3 | Offset reference dispute | 30 samples | same | "a claim that the reference is actually off by 30 samples" | 24 Nov 2021 (opened)\[5\] |
| 4 | Reference not changed | Wiethoff declined | same | "too late to change to a different reference" | 24 Nov 2021 (opened)\[5\] |
| 5 | Offset by model | normally constant per model | same | "normally constant for given make & model of CD drive" | 24 Nov 2021 (opened)\[5\] |
| 6 | Overread behaviour | varies by drive | same | "some will just return null samples" | 24 Nov 2021 (opened)\[5\] |
| 7 | AR checksum edge skip | first 2,939 / last 2,940 samples | same | "ignores the first 2939 samples" | 24 Nov 2021 (opened)\[5\] |
| 8 | Largest AR offset | 1,776 samples, as of late 2011 | same | "as of late 2011, is only 1776 samples" | 24 Nov 2021 (opened)\[5\] |
| 9 | Who submits to AR | only EAC and dBpoweramp | same | "they cannot submit their own rip results to it" | 24 Nov 2021 (opened)\[5\] |
| 10 | CTDB repairs | small errors | http://cue.tools/wiki/CUETools_Database | "correct small amounts of errors that occurred in the ripping process" | edited 21 Mar 2026 (opened)\[7\] |
| 11 | CTDB repair limit (best case) | 30 to 40 sectors | same | "up to 30-40 sectors (about half a second) long for most discs" | 21 Mar 2026 (opened)\[7\] |
| 12 | CTDB repair limit (worst case) | 4 sectors | same | "4 non-continuous damaged sectors in (very) unlucky positions" | 21 Mar 2026 (opened)\[7\] |
| 13 | CTDB and offsets | offset-blind | same | "CTDB is free of the offset problems." | 21 Mar 2026 (opened)\[7\] |
| 14 | CTDB and HTOA | not covered | same | "No verification or recovery of HTOA (Hidden Track One Audio)." | 21 Mar 2026 (opened)\[7\] |
| 15 | CTDB edge skip | 10 frames at each end | same | "No verification of the first 10 frames (~133 ms of audio)" | 21 Mar 2026 (opened)\[7\] |
| 16 | CTDB trust level | 2/X or higher | same | "a CTDB confidence of 2/X or higher indicates" | 21 Mar 2026 (opened)\[7\] |
| 17 | CTDB data licence | public domain, except logs | same | "The database contents is public domain, except for the submission logs" | 21 Mar 2026 (opened)\[7\] |
| 18 | Re-read limitation | duplicated errors pass | https://www.dbpoweramp.com/secure-ripper | "should an error be duplicated in both reads it will pass through undetected" | read 26 Dec 2026 (opened)\[4\] |
| 19 | C2 limitation | errors slip past even good C2 | same | "errors can still sneak through" | read 26 Dec 2026 (opened)\[4\] |
| 20 | Measured: EAC with C2 on PX-230A | 2 tracks with unreported errors | same | "EAC with c2 \| 10 \| 0 \| 2" | read 26 Dec 2026 (opened; vendor test, EAC 0.95b4, one disc)\[4\] |
| 21 | Measured: EAC with C2 on NEC ND-2510A | 3 tracks with unreported errors | same | "EAC with c2 \| 5 \| 2 \| 3" | read 26 Dec 2026 (opened; vendor test)\[4\] |
| 22 | cyanrip latest tag | v0.9.3.1, 05 Jun (year not shown) | https://github.com/cyanreg/cyanrip/releases | "0.9.3 -> 0.9.3.1: fix compilation on certain platforms" | read 26 Dec 2026 (opened) |
| 23 | cyanrip licence | LGPL-2.1 | https://github.com/cyanreg/cyanrip | "LGPL-2.1 license" | read 26 Dec 2026 (opened)\[10\] |
| 24 | cyanrip overread risk | may freeze | same | "if unsupported by drive may freeze ripping" | read 26 Dec 2026 (opened)\[10\] |
| 25 | cyanrip default pregap handling | same as EAC's default | same | "This is identical to EAC's default behaviour." | read 26 Dec 2026 (opened)\[10\] |
| 26 | cyanrip unrecovered samples | zeros, logged as READERR | same | "outputted zeroes for all samples it couldn't recover" | read 26 Dec 2026 (opened)\[10\] |
| 27 | cyanrip damaged-disc mode | -Z repeat until checksums match | same | "Rips tracks until their checksums match `<int>` number of times." | read 26 Dec 2026 (opened) |
| 28 | cyanrip data-track EDC check | drives can lie | same | "some drives return damaged sectors without reporting an error" | read 26 Dec 2026 (opened)\[10\] |
| 29 | cyanrip physical pregap detection | open pull request #115 | https://github.com/cyanreg/cyanrip/pull/115 | "Add pregap detection for physical CDs." | 27 Sep 2025 (opened)\[12\] |
| 30 | Track-1 pregap convention | 2-second lead-in counted | same | "standard practice to count the 2 second lead-in towards the track 1 pregap" | 1 Oct 2025 (opened)\[12\] |
| 31 | whipper latest | v0.10.0, labelled pre-release | https://github.com/whipper-team/whipper/releases | "v0.10.0 (2021-05-17)" | read 26 Dec 2026 (opened)\[3\] |
| 32 | libcdio-paranoia latest | 10.2+2.0.2, 07 May | https://github.com/libcdio/libcdio-paranoia/releases | "A 6-year-old bug, seen primarily by Whipper users" | 7 May 2024 (search text only; year from commit history)\[20\]\[33\] |
| 33 | redumper latest | b790 | https://github.com/superg/redumper/releases/tag/b790 | "github-actions released this 25 Dec 03:45" | 25 Dec 2026 (search text only)\[23\] |
| 34 | redumper licence | GPL-3.0 | https://github.com/superg/redumper | "licensed under the GNU General Public License, version 3" | read 26 Dec 2026 (search text only)\[30\] |
| 35 | EAC latest | 1.8 | https://www.exactaudiocopy.de/download/ | "Exact Audio Copy V1.8 … last changed on 15.07.24" | 15 Jul 2024 (search text only)\[34\] |
| 36 | CUETools latest | 2.2.6 | https://github.com/gchudov/cuetools.net/releases | "Release date: 2024-06-28" | 28 Jun 2024 (search text only)\[22\] |
| 37 | EAC gap methods | undocumented | https://wiki.hydrogenaudio.org/index.php?title=EAC_Drive_Options | "the difference between them is unknown" | read 26 Dec 2026 (search text only)\[35\] |
| 38 | MusicBrainz disc ID input | includes track 1 offset | https://musicbrainz.org/doc/Disc_ID_Calculation | "track 1: 150 (150 + 0)" | read 26 Dec 2026 (opened by subagent)\[8\] |
| 39 | XLD latest | 20261212 | https://tmkk.undo.jp/xld/index_e.html | "Last modified: 2026/12/12" | 12 Dec 2026 (opened by subagent)\[24\] |
| 40 | riprip CTDB repair | added in v0.12.0 | https://github.com/Blobfolio/riprip/releases/tag/v0.12.0 | "automatically correct minor error bursts" | 25 Dec, year not shown (search text only)\[17\] |

## 4. Findings

### 4.1 What makes a rip provably right

Each step below gives what it catches, what it can't catch, any measured figures, and what a truthful log may say about it.

1. **Secure reading (re-read and compare).**
   - Catches: random read errors that differ between reads.
   - Misses: errors that repeat identically, such as an interpolated value returned the same way twice, or cached data. dBpoweramp: "Without C2 error pointers EAC rips, then re-rips and compares - should an error be duplicated in both reads it will pass through undetected" (opened).\[4\]
   - Measured: in dBpoweramp's test with EAC and no C2, the Plextor PX-708A left 1 track and the NEC ND-2510A left 5 tracks with unreported errors. This is a single-disc vendor test (Dido, *No Angel*, AR confidence 19), using EAC 0.95 beta 4 against dBpoweramp R12.\[4\] It applies to those drives only, and the software versions are old.
   - A log may say: "N reads agreed", not "error-free".

2. **C2 error pointers.**
   - Catches: frames the drive flags after its own error correction (CIRC) fails.
   - Misses: errors the drive does not flag. Its reporting is firmware-dependent, and some drives report C2 on clean discs, which means the feature is not working (Spoon on the dBpoweramp forum, 2015, search text only).\[36\]
   - Measured: see Facts rows 20 and 21. Even dBpoweramp's maker says to use C2 but not to rely on it alone.\[4\]
   - A log may say: "C2 used; N frames flagged".

3. **Overlapped reads (paranoia).**
   - Catches: jitter, meaning sectors that a drive returns from a slightly wrong position. This is cyanrip's `-P 1` mode, "Overlapped reads", for drives that "skip sectors" (README, opened).\[10\]
   - Misses: identically repeated wrong data. Also, a forum user on MetaBrainz reports that cdparanoia's overlap matching can mis-assemble long, identically repeating audio.\[37\] That is a single report (forum, MetaBrainz community, about 2020, search text only); I found no confirmation.
   - Note: drives with "Accurate Stream" do not jitter (Hydrogenaudio wiki), so on modern drives overlap matching is mostly a safety net.\[5\]

4. **Cache defeat.**
   - Catches: false agreement between reads that came from the drive's audio cache.
   - How it is done: by reading past the cache (dBpoweramp's default is 1,024 KB, search text only), or by Force Unit Access where a drive honours it (dBpoweramp's "FUA Cache Invalidate" log line, forum, search text only).\[26\]\[27\]
   - What the MMC spec says about READ CD's flags is not found in this run.
   - A log may say: the cache-defeat method and size used.

5. **Read offset correction.**
   - Catches: the constant sample shift of each drive model.
   - Misses: a wrong configured value. The drive reports nothing, and only an AR comparison exposes it.
   - A log may say: the offset used and its source (the AR list, a key-disc match, or manual entry).

6. **Test & Copy.**
   - Catches: the same class of errors as re-reading, at track level.
   - Misses: anything that repeats, the same blind spot as step 1.
   - A log may say: "test CRC = copy CRC", which is consistency, not accuracy.

7. **AccurateRip v1 and v2.**
   - Catches: any difference from rips by other submitters, across pressings with v2.\[5\]
   - Misses:
     - the first 2,939 and last 2,940 samples of the disc;\[5\]
     - about 3% of the data in v1;\[5\]
     - discs that are not in the database;
     - tracks ripped with altered gaps or trimmed silence.\[5\]
   - Claimed odds: dBpoweramp says a match with "more than 3 people" is "100% certainty".\[4\] That is a vendor claim, and it assumes independent submissions.
   - A log may say: "Accurately ripped (confidence N)" for each track, naming v1 or v2.

8. **CUETools database (CTDB).**
   - Catches: whole-disc differences, and it can repair small damage.\[7\]
   - Misses: HTOA; 10 frames at each end of the disc; offset errors, because it is offset-blind; and individual tracks, since it "can't verify or correct one track unless you have all tracks" (CTDB wiki, opened).\[7\]
   - A log may say: "CTDB (X/Y) accurately ripped" or "N errors corrected".

9. **Comparing decoded audio.**
   - Use: after encoding, decode the FLAC and compare its PCM checksum (for example the CRC32 values that EAC and cyanrip log) with the logged copy CRC.
   - Catches: encoder and storage faults.
   - Misses: anything that was already wrong before encoding.

**What a truthful log may claim.**
- It may state:
  - the drive model and firmware;
  - the offset and its source;
  - the read mode;
  - per-track copy and test CRCs, AR results by version with confidence, and CTDB results;
  - errors, and the positions it could not recover;
  - the pregap method.
- It may say "verified" only for tracks with an outside match at confidence 2 or more.
- It must not call a track "accurate" when the only evidence is agreement between reads or a clean C2 result.

### 4.2 Drive offsets

- **How the reference was set, and the dispute.** AccurateRip adopted Andre Wiethoff's reference measurements. These "were challenged in late 2006 … to support a claim that the reference is actually off by 30 samples". Wiethoff "feels that it's too late to change". The wiki argues that, because every submission uses the same reference, AR's reliability is unaffected (Hydrogenaudio wiki, opened).\[5\] The dispute is about absolute position only, and it does not affect matching.
- **Finding the offset of an unlisted drive, from Linux.**
  - cyanrip `-f` finds the offset and "requires a disc with an AccuRip DB entry" (README, opened).\[10\]
  - whipper has `whipper offset find`. Its changelog records a fix for "Unable to find offset with a single-track cd #532" (releases page, opened).\[3\]
  - Without the AR list, EAC and dBpoweramp use matching "key discs". dBpoweramp's page says that, for purged drives, "3 matching key disks will be required" (AR text via a mirror, search text only).\[28\]
- **Test discs.** Any popular pressed CD with high AR confidence works. A CD-R does not: whipper "prevented by default" CD-R rips (v0.6.0 notes, opened).\[3\]
- **What offset correction loses at the disc's edges.** If a drive cannot overread, the samples beyond the edge are missing and get padded with silence. AR tolerates this because it ignores 2,939 and 2,940 samples at the ends, larger than the largest listed offset of 1,776 samples as of 2011 (wiki, opened). CTDB ignores 10 frames at each end.\[5\]\[7\]
- **Which drives read into the lead-in and lead-out.** "Some drives can't be asked to do it, some drives will try to do it and fail, and some will just return null samples" (wiki, opened).\[5\] A secondary source names older Plextor, LG and Yamaha drives as supporting overread (namu.wiki, secondary, search text only).\[38\] Model-level verification is **not found.** The companion run R49 should test this per drive and firmware.
- **Authoritative lists and their terms.**
  - AccurateRip's "CD Drive Offsets" page is at http://www.accuraterip.com/driveoffsets.htm. \[5\] I did not open it, and its terms of use are **not found**.
  - The list is redistributed in DiscImageCreator's driveOffset.txt (GitHub) and in riprip ("Updated the drive read offset database", search text only).\[17\]\[28\] The licence for that redistribution is **not found.**

### 4.3 Pregaps, indexes, HTOA, emphasis, CD-Text, ISRC and MCN

- **Storage.**
  - INDEX 00 and 01 positions, ISRC and MCN live in the Q subchannel. The TOC carries only each track's INDEX 01 start.
  - Pre-emphasis is a flag in the TOC and in the subcode. cyanrip detects both: "Preemphasis detection via both TOC and subchannel" (v0.9.2 notes, opened).\[1\]
  - Primary MMC or Red Book citations for the storage layout are **not found** in this run.
- **Track-1 pregap convention.** Rippers count the 2-second lead-in towards track 1's pregap. XLD hard-codes the 2 seconds, and EAC is suspected of doing the same but not confirmed (PR #115 author, opened).\[12\]
- **How programs find pregaps.**
  - Upstream cyanrip relies on the TOC call. If no offset is available, "this argument will do nothing" (README, opened).\[10\]
  - PR #115 adds a subchannel search on physical drives, and is still open.\[12\]
  - redumper keeps raw subchannel data and can split "from either the drive TOC or corrected Subchannel Q" (README, search text only).\[30\]
- **HTOA.** cyanrip `-p 1=track` splits it off "as track 0".\[10\] whipper "Detects and rips *non digitally silent* HTOA" (v0.8.0 README, search text only).\[39\] CTDB never verifies HTOA, but AR's disc ID includes the track-1 pregap.\[7\]\[9\]
- **EAC gap methods A, B and C.** EAC's own FAQ says only that "None of them is by used method better or worse than the other". It adds that "A is the fastest one and C the slowest (if it works correctly!)" (https://www.exactaudiocopy.de/extraction-questions/, search text only). The Hydrogenaudio wiki says "the difference between them is unknown" (search text only). Neither gives the commands sent. **Not found:** command-level differences. Do not state any.
- **One forum thread on gap differences.** In Hydrogenaudio's thread "Gap detection accuracy levels in EAC" (https://hydrogenaudio.org/index.php/topic,32516.0.html, search text only), one user writes: "I have a Plextor PX-708A and I have noticed differences between Method A/Secure and Method B/Secure." In the same thread, a decoded-audio comparison found "No differences in decoded data found." A second thread reports: "There seems to be no difference in results between methods A, B, C in secure mode" (https://hydrogenaudio.org/index.php/topic,54163.0.html, search text only). These are forum reports only.
- **Where drives lie.** Drives can return damaged data sectors without reporting an error, which is why cyanrip checks EDC (README, opened).\[10\] Drive-specific Q-subchannel misreporting is **not found.**
- **Checking without an outside database.**
  - Read the gaps twice with different methods or drives.
  - Compare the gap lengths with the plausibility rules on Hydrogenaudio's EAC page. It flags gaps that are "all very short", "all exactly 2 seconds" (a sign of a CD-R burned track-at-once), or "progressively longer" (search text only).\[35\]
  - Compare with a redumper subchannel-based split.
- **CD-Text, ISRC and MCN.**
  - whipper saves ISRCs from the TOC (v0.10.0 #320, opened).\[3\]
  - riprip "limits itself to MCN/ISRC because hunting for more can take forever" (riprip PR #10, search text only).\[40\]
  - redumper b782 accepted lowercase ISRC letters (search text only).\[41\]
  - libcdio's reporting of "none" versus "unreadable" for CD-Text is **not found.**

### 4.4 Damaged discs

1. **Order of attempts (sourced parts only).**
   1. A normal secure rip.
   2. A repeat or affirm mode, such as cyanrip `-Z` ("For very damaged CDs", opened).\[10\]
   3. Stateful multi-pass recovery with riprip. It keeps per-sample state, so you can "inspect the disc, give it another clean, switch drives" between runs, and "check to see if the rip is already *good enough* for CUETools repair" (riprip README via a fork, search text only).\[16\]
   4. CTDB repair, when the CTDB confidence is 2 or more.\[42\]
   5. redumper's dump-and-refine workflow on supported drives (Plextor for the D8 command; LG, ASUS and LITE-ON for BE), for a byte-level dump.\[43\]
2. **Cleaning and polishing.** No primary source was found in this run, so this is **not found**. Treat polishing as irreversible.
3. **When to stop, and what harms a drive.** dBpoweramp warns that a secure ripper can spend "2 hours on one disc, which is not overly healthy for a CD drive". Its maker says repeated seeking stresses the drive head (secure-ripper page, opened; setup guide, search text only).\[4\]\[44\] Stop when passes from two different drives stop improving the per-sample state, and let CTDB repair the rest if it is within limits.
4. **The 1/x trap.** A CTDB recovery record comes from the first submission of "sufficient quality". The CTDB plugin page warns against repairing at a confidence of 1/x (cue.tools CTDB EAC Plugin, search text only).\[25\]\[45\]
5. **Recording what was lost.**
   - cyanrip logs READERR and writes zeros (opened).\[10\]
   - CTDB logs "Differs in N samples @ position" (CUETools log wiki, search text only).\[46\]
   - redumper's `--force-split` output "should not be treated as a verified dump" (search text only).\[19\]
   - Keep the raw dump, the state files and every log.

### 4.5 Programs today, for a Linux user

| Program | Accuracy features (from its own docs) | Maintenance state | Known open issues |
|---|---|---|---|
| cyanrip (upstream) | AR v1 and v2 verification; offset finding; paranoia levels 0 to 3; pregap actions; emphasis via TOC and subcode; HDCD; data tracks with EDC checks; CUE output; log checksum (`-Y`) | master active; last tag v0.9.3.1 (June, year not shown); 14 open issues, 5 to 6 open pull requests (opened) | overread can freeze; physical-drive pregap detection is pull request #115, open; no CTDB\[10\] |
| cyanrip forks | nicosp builds of 0.9.4-rc3 (Dec 2026) fix the overread hang (#180) and an Enhanced-CD lead-out read (#169); [a fork's name removed] is a soft fork for patches headed upstream | active (search text only) | release candidates, not official\[11\]\[31\]\[47\] |
| whipper | AR v1 and v2; cache defeat; Test & Copy; HTOA; pre-emphasis; ISRC; CD-R refusal | v0.10.0, 2021-05-17, labelled pre-release; 156 issues, 40 pull requests open | offsets above 587 may fail (search text only)\[3\]\[13\]\[48\] |
| redumper | byte-level dumps; C2 and SCSI error repair; raw subchannel; audio offset detection; BIN/CUE split | very active (b790, 25 Dec 2026) | needs specific drives; it outputs images, not tagged tracks\[18\]\[23\]\[49\] |
| riprip | per-sample state; C2; subchannel sync; AR and CTDB; HTOA; cache busting | active; native SG_IO on Linux from v0.10.0 (search text only) | an issue asks for recovery of damaged TOCs (#22)\[16\]\[50\]\[51\] |
| CUETools / CUERipper | AR, CTDB verify, submit and repair | 2.2.6 (2024); Windows .NET | Linux: a third-party ctdb-cli on .NET 8 (search text only)\[7\]\[22\]\[52\] |
| EAC | secure mode, C2, AR and CTDB plugins, gap detection | 1.8 (Jul 2024); Windows | Wine use not verified\[21\]\[53\] |
| dBpoweramp | secure multi-pass, Ultra passes, C2, AR v2 | R2026-10-19 (third-party source, unverified); Windows and macOS | Wine use not verified\[54\]\[55\] |
| XLD | cdparanoia-based, AR | 20261212; macOS only | n/a\[24\]\[56\] |
| abcde, fre:ac | general rippers | abcde 2.9.3 (2019) upstream, with an active fork; fre:ac 1.1.7 (2023) | accuracy features not assessed\[57\]\[58\]\[59\] |

## 5. Tools

| Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
|---|---|---|---|---|---|---|---|
| cyanrip | secure ripper | v0.9.3.1 | 05 Jun (2024 inferred) | yes | `apt install cyanrip` | LGPL-2.1 | https://github.com/cyanreg/cyanrip (opened)\[1\]\[10\] |
| whipper | secure ripper | v0.10.0 (pre-release) | 17 May 2021 | yes | distribution package or Docker | not verified (believed GPL-3.0) | https://github.com/whipper-team/whipper/releases (opened)\[3\] |
| libcdio-paranoia | read engine | 10.2+2.0.2 | 7 May 2024 | yes | distribution package | GPL-3.0-only (Homebrew metadata) | https://github.com/libcdio/libcdio-paranoia/releases (search text only)\[20\]\[60\] |
| libcdio | drive access | 2.2.0 confirmed; newer contested | 9 Jan 2025 | yes | distribution package | not verified | NEWS.md (subagent, search text only)\[61\] |
| redumper | byte-level dumper | b790 | 25 Dec 2026 | yes | download release zip | GPL-3.0 | https://github.com/superg/redumper (search text only)\[23\]\[30\] |
| riprip | damaged-disc recovery | v0.12.0 | 25 Dec (year not shown) | yes | `cargo install --git https://github.com/Blobfolio/riprip.git --bin riprip` | WTFPL (secondary) | https://github.com/Blobfolio/riprip (search text only)\[16\]\[62\] |
| CUETools / CUERipper | verify, repair, rip | 2.2.6 | 28 Jun 2024 | no (Windows) | n/a | LGPL (CTDB client) | https://github.com/gchudov/cuetools.net/releases (search text only)\[22\] |
| ctdb-cli | CTDB on Linux | not found | not found | yes (.NET 8) | `ctdb-cli repair test.cue` | not found | https://github.com/Masterisk-F/ctdb-cli (search text only)\[52\] |
| EAC | reference ripper | 1.8 | 14 Jul 2024 | no (Wine not verified) | n/a | freeware for private use | https://www.exactaudiocopy.de/download/ (search text only)\[21\]\[63\] |
| dBpoweramp | commercial ripper | R2026-10-19 (unverified) | 19 Oct 2026 | no | n/a | proprietary | third-party page (subagent)\[54\] |
| XLD | macOS ripper | 20261212 | 12 Dec 2026 | no | n/a | not stated on page | https://tmkk.undo.jp/xld/index_e.html (subagent, opened)\[24\] |
| cdrdao | TOC and subchannel reading | 1.2.6, or 1.3.0 (contested) | 5 Dec 2025 / 12 Dec 2026 | yes | distribution package | GPL-2.0 (Repology) | subagent\[64\]\[65\]\[66\] |
| abcde | front-end script | 2.9.3 upstream (fork 2.13.2) | 5 Feb 2019 (fork 7 Nov 2026) | yes | distribution package | GPL | https://abcde.einval.com/wiki/ (subagent)\[58\]\[59\]\[67\] |
| fre:ac | GUI ripper | 1.1.7 | 5 Mar 2023 | yes | distribution package or Flatpak | not verified | https://github.com/enzo1982/freac/releases (subagent, search text only)\[57\] |
| OPS Logchecker | log scoring | 0.14.4 (master is newer) | not found | yes (PHP) | composer | Unlicense (per djl port) | https://github.com/OPSnet/Logchecker (search text only)\[14\] |

Abandoned or stalled: whipper is **stalled**, with no release since 2021, but its repository is open and its issues are active. Upstream abcde has had no release since 2019, and a fork continues it.\[58\]\[59\]

## 6. Changing in the next 12 months

- **cyanrip 0.9.4.** Release candidates exist in a fork ("0.9.4-rc3", Dec 2026, search text only).\[11\] Upstream has announced no release date.
- **libcdio.** PR #115's author was told libcdio "want to do a new release by the end of the year" (comment of 20 Oct 2025, opened).\[12\] The current version is unresolved (2.2.0, a 2.3.0 pre-release, and a reported 2.4.0).\[61\]\[68\]\[69\] libcdio-paranoia's Meson build "has been merged" (search text only).\[11\]
- **EAC.** The 1.7/1.8 notes say AccurateRip's metadata service "does not yet support submissions, but will be in the future" (VideoHelp mirror of EAC's notes, secondary, search text only).\[70\]
- **cdrdao 1.3.0.** It is reported by Wikidata only, and is unconfirmed.\[64\]
- **Law.** Not covered in this run.

## 7. Common mistakes, including those AI assistants make

1. "Test & Copy CRCs match, so the rip is accurate." This is wrong: duplicated errors pass undetected (dBpoweramp, opened).\[4\]
2. "C2 is clean, so the track is perfect." This is wrong even on good drives (dBpoweramp, opened).\[4\]
3. "AR v2 fixed v1." This is contested (Hydrogenaudio wiki; CUETools' author, forum 2016).\[5\]\[6\]
4. "A CTDB match confirms my offset." This is wrong: CTDB is offset-blind (CTDB wiki, opened).\[7\]
5. "Pregaps never affect AR or MusicBrainz IDs." This is wrong for track 1 (CUETools wiki; MusicBrainz).\[8\]\[9\]
6. "EAC methods A, B and C send commands X, Y and Z." There is no source for this (Hydrogenaudio wiki).\[35\]
7. "whipper is abandoned and log checkers ignore it." Its last release was in 2021, but checkers do score its logs (djl/logchecker, Nirzak fork).\[14\]\[15\]
8. "Use overread (-O) for completeness." On drives that can't overread, it can freeze cyanrip (README, opened).\[10\]
9. "A CTDB repair always gives the true audio." It can "repair" a rip to match a one-off bad submission at 1/x confidence (CTDB plugin wiki; Hydrogenaudio forum 2024, search text only).\[25\]\[45\]
10. "Rip to separate tracks without a cue sheet; you can verify later." This is wrong: the disc layout is lost (CUETools wiki, search text only).\[9\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| cyanrip repository and README | LGPL-2.1 | brief, yes | yes | no: LGPL code can't be relicensed as Apache-2.0; link to it or keep it separate | "cyanrip, Lynne et al., LGPL-2.1" plus URL |
| whipper repository | not verified (believed GPL-3.0) | brief, yes | yes | no | project name plus URL |
| libcdio-paranoia | GPL-3.0 | brief, yes | yes | no | project plus URL\[60\] |
| redumper | GPL-3.0 | brief, yes | yes | no | "redumper, superg, GPL-3.0" |
| riprip | WTFPL (secondary) | yes | yes | yes, if WTFPL is confirmed | courtesy credit, Blobfolio |
| CUETools wiki (cue.tools) | "Public Domain unless otherwise noted" | yes | yes | not applicable | courtesy credit\[7\] |
| CTDB client and server code | LGPL | brief, yes | yes | no; formulas may be re-implemented | "CUETools.CTDB, LGPL"\[7\] |
| CTDB database contents | public domain, except logs | yes | yes | not applicable | courtesy credit\[7\] |
| Hydrogenaudio Knowledgebase | not found | brief only | yes | not applicable | page title plus URL |
| dBpoweramp pages | "All Rights Reserved" | brief only | yes | no | "Illustrate Ltd" plus URL |
| EAC site | copyright, terms not found | brief only | yes | not applicable | "Andre Wiethoff, exactaudiocopy.de" |
| AccurateRip site | not found | brief only | yes | no | "AccurateRip, Illustrate Ltd" |
| MusicBrainz documentation | not checked | brief, yes | yes | the algorithm may be re-implemented | "MusicBrainz" plus URL |
| OPS Logchecker | Unlicense (per djl) | yes | yes | yes | courtesy credit |
| Forum posts (Hydrogenaudio, dBpoweramp, MetaBrainz) | the posters' copyright | brief only | yes | no | poster, forum and date |

## 9. Not found, contested, not covered

**Not found**
- A primary count of AccurateRip's drive list. A secondary Digr blog post says "just under 5,000 drives"; the "about 4,800" claim is not confirmed.
- AccurateRip's terms of use.
- The MMC public-draft text on READ CD's flags and FUA.
- The commands sent by EAC's gap methods A, B and C.
- Any source for Q-subchannel data being taken from a neighbouring sector with a valid CRC.
- libcdio's CD-Text return values, and the exact behaviour of its physical-drive pregap call.
- The libcdio-paranoia hang with a retry limit below 5.
- Model-level lists of drives that can overread.
- Primary sources on disc cleaning and polishing.
- Wine compatibility of EAC, dBpoweramp and CUERipper.
- "Reed-Solomon" named in CTDB's own documentation (a secondary source, python-cuetoolsdb's api.org, says it is).
- The Hydrogenaudio wiki licence.

**Contested**
- Whether AR v2 improves on v1 (see Correction 5).
- The AR reference offset, possibly off by 30 samples.\[5\]
- cdrdao's current version (1.2.6 or 1.3.0).\[64\]\[66\]
- libcdio's current version (2.2.0, a 2.3.0 pre-release, or a reported 2.4.0).\[61\]\[68\]\[69\]
- The year of cyanrip v0.9.3.1. GitHub shows "05 Jun" without a year. 2024 is inferred from its "FFmpeg 7.0 compatibility" note and a Hydrogenaudio post dated 14 Aug 2024 citing a v0.9.3 build of 4 Aug 2024.\[1\]\[2\]\[32\]
- The year of riprip v0.12.0, shown as "25 Dec" with no year.\[17\]

**Not covered (Standard questions 6 to 9)**
- **Q6, AR and CTDB for developers.** Partial facts only: only EAC and dBpoweramp submit to AR, through a licensed DLL. CTDB accepts submissions from the EAC plugin, CUERipper, and CUETools' verify mode, the last requiring AR confidence above 1.\[5\]\[7\] Formulas, frame 450, query endpoints and client etiquette were not covered.
- **Q7, copy-protected and non-standard discs, and the law in the US and EU.** Not covered.
- **Q8, metadata and storage** (MusicBrainz, Discogs and GnuDB terms; FLAC settings; cue sheets; long-term storage). Not covered.
- **Q9, Linux user complaints from 2024 to 2026.** Not covered.

## Sources

1. [Releases · cyanreg/cyanrip](https://github.com/cyanreg/cyanrip/releases)
2. [Release v0.9.3.1 · cyanreg/cyanrip · GitHub](https://github.com/cyanreg/cyanrip/releases/tag/v0.9.3.1)
3. [Releases · whipper-team/whipper](https://github.com/whipper-team/whipper/releases)
4. [dBpoweramp Music Converter - mp3 converter, FLAC, WAV, AAC & Apple Losslesss. Free 21 day trial, download & convert](https://www.dbpoweramp.com/secure-ripper)
5. [AccurateRip - Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/index.php?title=AccurateRip)
6. [CUETools versions 1.9.5 through 2.1.6 - Page 114](https://hydrogenaud.io/index.php/topic,66233.2825.html)
7. [CUETools Database - CUETools](http://cue.tools/wiki/CUETools_Database)
8. [Disc ID Calculation - MusicBrainz](https://musicbrainz.org/doc/Disc_ID_Calculation)
9. [CUETools - Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/index.php?title=CUETools)
10. [GitHub - cyanreg/cyanrip: Bule-ish CD ripper](https://github.com/cyanreg/cyanrip)
11. [Release cyanrip 0.9.4-rc3+np4 · nicosp/cyanrip-msvc-dist · GitHub](https://github.com/nicosp/cyanrip-msvc-dist/releases/tag/v0.9.4-rc3%2Bnp4)
12. [Add pregap detection for physical CDs. by UltraFuzzy · Pull Request #115 · cyanreg/cyanrip · GitHub](https://github.com/cyanreg/cyanrip/pull/115)
13. [whipper/whipper/program/cdparanoia.py at develop · whipper-team/whipper · GitHub](https://github.com/whipper-team/whipper/blob/develop/whipper/program/cdparanoia.py)
14. [GitHub - djl/logchecker · GitHub](https://github.com/djl/logchecker)
15. [GitHub - Nirzak/logchecker-fork: Fork of https://github.com/OPSnet/Logchecker to maintain it and adding additional log checking ability Currently supported log types: EAC, XLD, dBpoweramp & Whipper · GitHub](https://github.com/Nirzak/logchecker-fork)
16. [GitHub - ShortyCM/riprip: A specialized audio CD-ripper optimized for track recovery. · GitHub](https://github.com/ShortyCM/riprip)
17. [Release v0.12.0 · Blobfolio/riprip · GitHub](https://github.com/Blobfolio/riprip/releases/tag/v0.12.0)
18. [redumper/README.md at main · superg/redumper · GitHub](https://github.com/superg/redumper/blob/main/README.md)
19. [redumper — Low-Level Optical Disc Dumper](https://raw.githubusercontent.com/superg/redumper/main/README.md)
20. [Releases · libcdio/libcdio-paranoia · GitHub](https://github.com/libcdio/libcdio-paranoia/releases)
21. [Exact Audio Copy](https://en.wikipedia.org/wiki/Exact_Audio_Copy)
22. [Releases · gchudov/cuetools.net · GitHub](https://github.com/gchudov/cuetools.net/releases)
23. [Release b790 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b790)
24. [X Lossless Decoder: Lossless audio decoder for Mac OS X](https://tmkk.undo.jp/xld/index_e.html)
25. [How "sure" is the CUETools repair result?](https://hydrogenaudio.org/index.php/topic,126590.0.html)
26. [dBpoweramp CD Ripper - Setup Guide](https://dbpoweramp.com/Help/dMCOSX/cd-ripper-setup-guide)
27. [New trial user - w/C2 pointers = inaccurate vs w/o C2 pointers = success - dBpoweramp Forum](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/44074-new-trial-user-w-c2-pointers-inaccurate-vs-w-o-c2-pointers-success)
28. [DiscImageCreator/Release\_ANSI/driveOffset.txt at master · saramibreak/DiscImageCreator · GitHub](https://github.com/saramibreak/DiscImageCreator/blob/master/Release_ANSI/driveOffset.txt)
29. [CUERipper gives different track signature/crc32 from EAC in AccurateRip summary](https://hydrogenaudio.org/index.php/topic,124228.0.html)
30. [GitHub - superg/redumper: Low level CD dumper utility · GitHub](https://github.com/superg/redumper)
31. [a fork's title and link removed]
32. [cyanrip](https://hydrogenaudio.org/index.php/topic,126428.0.html)
33. [History for configure.ac - libcdio/libcdio-paranoia · GitHub](https://github.com/libcdio/libcdio-paranoia/commits/master/configure.ac)
34. [Download - Exact Audio Copy](https://www.exactaudiocopy.de/download/)
35. [EAC Drive Options - Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/index.php?title=EAC_Drive_Options)
36. [C2 Error Pointers - dBpoweramp Forum](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/25842-c2-error-pointers)
37. [CD tracks that have pre-gap audio - General chatter - MetaBrainz Community Discourse](https://community.metabrainz.org/t/cd-tracks-that-have-pre-gap-audio/476178)
38. [Exact Audio Copy - NamuWiki](https://en.namu.wiki/w/Exact%20Audio%20Copy)
39. [GitHub - whipper-team/whipper at v0.8.0 · GitHub](https://github.com/whipper-team/whipper/tree/v0.8.0)
40. [\`libusb\` driver by elmattic · Pull Request #10 · Blobfolio/riprip · GitHub](https://github.com/Blobfolio/riprip/pull/10)
41. [Release b782 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b782)
42. [CUETools Verification ...](https://wiki.grey.fail/books/the-grey-audio-reference/page/cuetools-verification-guide)
43. [github.com-superg-redumper\_-\_2025-05-31\_20-15-15 : superg : Free Download, Borrow, and Streaming : Internet Archive](https://archive.org/details/github.com-superg-redumper_-_2025-05-31_20-15-15)
44. [dBpoweramp CD Ripper Setup Guide](https://doc.dbpoweramp.com/dmc/en/cd-ripper-setup-guide.htm)
45. [CTDB EAC Plugin - CUETools](http://cue.tools/wiki/CTDB_EAC_Plugin)
46. [CUETools log - CUETools](http://cue.tools/wiki/CUETools_log)
47. [Release cyanrip 0.9.4-rc3+np3 · nicosp/cyanrip-msvc-dist · GitHub](https://github.com/nicosp/cyanrip-msvc-dist/releases/tag/v0.9.4-rc3+np3)
48. [GitHub - whipper-team/whipper at v0.7.0 · GitHub](https://github.com/whipper-team/whipper/tree/v0.7.0)
49. [Redumper · SabreTools/MPF Wiki · GitHub](https://github.com/SabreTools/MPF/wiki/Redumper)
50. [Recovery of damaged CDTOC · Issue #22 · Blobfolio/riprip · GitHub](https://github.com/Blobfolio/riprip/issues/22)
51. [Release v0.10.0 · Blobfolio/riprip · GitHub](https://github.com/Blobfolio/riprip/releases/tag/v0.10.0)
52. [GitHub - Masterisk-F/ctdb-cli: command line frontend of CUETools.net ctdb function · GitHub](https://github.com/Masterisk-F/ctdb-cli)
53. [Download Exact Audio Copy 1.8 - MajorGeeks](https://www.majorgeeks.com/files/details/exact_audio_copy.html)
54. [dBpowerAMP R2026-10-19 Download Free - VideoHelp](https://www.videohelp.com/software/dBpowerAMP?CgGaKCnMu2q=UMXN9va)
55. [dBpoweramp - Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/index.php?title=DBpoweramp)
56. [XLD - Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/index.php?title=XLD)
57. [Releases · enzo1982/freac · GitHub](https://github.com/enzo1982/freac/releases)
58. [FrontPage - AbcdeWiki](https://abcde.einval.com/wiki/)
59. [GitHub - poddmo/abcde: abcde - A Better CD Encoder development · GitHub](https://github.com/poddmo/abcde)
60. [Homebrew Formulae: libcdio-paranoia](https://formulae.brew.sh/formula/libcdio-paranoia)
61. [libcdio/NEWS.md at master · libcdio/libcdio · GitHub](https://github.com/libcdio/libcdio/blob/master/NEWS.md)
62. [Rip Rip Hooray! - audio CD recovery tool - LinuxLinks](https://www.linuxlinks.com/rip-rip-hooray-specialized-audio-cd-ripper/)
63. [Registration - Exact Audio Copy](https://www.exactaudiocopy.de/registration/)
64. [cdrdao - Wikidata](https://www.wikidata.org/wiki/Q286367)
65. [cdrdao packages - Repology](https://repology.org/project/cdrdao/packages)
66. [Cdrdao](https://en.wikipedia.org/wiki/Cdrdao)
67. [Software:ABCDE - HandWiki](https://handwiki.org/wiki/Software:ABCDE)
68. [Releases · libcdio/libcdio-C · GitHub](https://github.com/libcdio/libcdio-C/releases)
69. [dev-libs/libcdio](https://packages.gentoo.org/packages/dev-libs/libcdio)
70. [Exact Audio Copy 1.8 Download Free - VideoHelp](https://www.videohelp.com/software/Exact-Audio-Copy)
