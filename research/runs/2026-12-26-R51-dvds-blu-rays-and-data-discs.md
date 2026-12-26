# Verification: R51 DVDs, Blu-rays and data discs (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`video-and-data-discs`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| ddrescue's two passes, and what `dd` gets wrong | Verified | The manual in the 1.30 release archive, since the site refuses scripts |
| FFmpeg's `dvdvideo` input doesn't decrypt, and warns of random data | Verified | FFmpeg's format manual |
| HandBrake is at 1.11.2 and doesn't defeat protection | Version contradicted: 1.12.0. The rest verified | Its tags and manual |
| MakeMKV: DVDs free, Blu-ray shareware; Ultra HD needs a LibreDrive drive | Verified | Its site and forum |
| US law forbids getting past protection for a personal copy; the exemptions; the 2027 review | Verified | 17 U.S.C. 1201, 37 CFR 201.40, the 2018 recommendation and the Copyright Office's page |
| The UK's 2014 personal copy right was quashed; Canada's section 29.22 | Verified | The High Court's judgment, and the Act |
| `growisofs` refuses `sudo`; Blu-ray writes at about half speed | Verified | Its manual page |
| xorriso's checksums and checks | Verified | Its manual |
| How long each kind of disc lasts | Verified as the Institute's averages from accelerated aging | Canadian Conservation Institute, Notes 19/1 |
| About 30% of discs fail within a set time | Not used | The paper gives the figure two ways that disagree |
| M-DISC lasts far longer | Contested | A French laboratory's report against the maker's account of a US Navy test |
| dvdisaster's original is active again | Not settled | The fork's README says its last version is from 2021; a release note says otherwise |

Not used from the report: steps for getting past protection, and prices.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R51 · FORM: research-result v1
Save as: R51-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R51: DVDs, Blu-rays and data discs on Linux: reading, saving and writing them

The biggest change since "What we believe" was written: on 12 December 2026 Congress took the Librarian of Congress out of the US anti-circumvention exemption process, so the Register of Copyrights will issue the tenth-cycle rule.\[1\] The tenth review itself runs as believed (opened 9 June 2026, proposed rule 28 October 2026).\[1\] The Register intends to renew every existing exemption except one,\[1\] and none of them covers copying your own protected disc for yourself. This report is not legal advice.

How to read this report. Each Facts row says whether the page was **opened** in this run or seen only as a **search snippet** (not opened, so it must be checked before use). The run's search budget ran out before the Standard questions (6-9) could be covered properly; see section 9. Module names used below: `optical-legal`, `optical-imaging`, `optical-rescue`, `optical-video`, `optical-archive`, `optical-writing`.

## 1. Summary

- **US law (not legal advice).** Breaking CSS or AACS on a disc you own, just to keep a personal copy, still has no exemption. The Register has turned down "broad-based space-shifting and format-shifting" exemptions over and over (2012, 2015, 2018 recommendations).\[2\]\[3\]\[4\]
- **Who decides US exemptions has changed.** Since 12 December 2026 the Register, not the Librarian, adopts them (Pub. L. No. 119-163, § 211). The tenth cycle's opposition comments are due 22 February 2027 and replies 22 March 2027. Renewed exemptions would run October 2027 to October 2030.\[1\]
- **Tenth-cycle proposed rule (28 October 2026).** The Register intends to re-adopt all but one existing exemption. The exception is medical-device repair, which was meaningfully opposed and is now treated as a new petition. Ten classes are open for comment.\[1\] None we saw is a personal disc-copying class, but the class list was not opened in this run.
- **Canada.** The private-copying exception, s. 29.22(1)(c), does not apply if you circumvent a technological protection measure (TPM) to make the copy. The repair and interoperability TPM exceptions in force since 7 November 2024 (Bills C-244 and C-294) are about computer programs, not films.\[5\]\[6\]
- **UK.** The personal-copy exception, CDPA s. 28B, was quashed by the High Court in July 2015. Format-shifting your own discs is therefore again infringement, even for unprotected discs.\[7\]\[8\]
- **EU.** Private copying is optional for member states and needs "fair compensation" (Directive 2001/29, Art. 5(2)(b)). Art. 6 protects TPMs. The CJEU's ruling in C-496/24 Stichting de Thuiskopie (Second Chamber, 16 April 2026, ECLI:EU:C:2026:296, a reference from the Hoge Raad) says a copy subject to TPMs is "in principle" not private copying. That case concerned offline copies from paid streaming services ("Paid streaming service – Offline streaming copy"), so it does not directly address discs.
- **MakeMKV** is now at **v2.1.0 (8 December 2026)**, not 1.17 or 1.18. 2.0.0 (20 September 2026) was "just a version bump". 2.1.0 fixes "Linux version could hang accessing certain optical drives".\[9\]
- **HandBrake** (1.11.2, released 7 June 2026 per its own GitHub release page, which updates FFmpeg 8.0.2 and SVT-AV1 4.1.0) "does not defeat or circumvent copy protection of any kind", according to its own documentation.
- **GNU ddrescue 1.30 (4 January 2026) changes the meaning of `-N`.** It now means `--no-sweep`, where it used to mean `--no-trim`.\[10\] Old optical-rescue recipes that use `-N` now behave differently.
- **dvdisaster is not abandoned.** An official "new team" upstream released 0.79.10. The actively released line is the "unofficial" fork speed47/dvdisaster, now at **v0.79.10-pl6**.\[11\]\[12\]
- **Library of Congress findings on CD-R against DVD-R.** "recordable CDs are likely better and more stable than DVDs for archival purposes" (Wade & Youket, LoC). In LoC's own CD-ROM aging test, "only roughly 30%" of discs were predicted to last more than 100 years.\[13\]
- **M-DISC longevity is contested.** The US Navy China Lake 2009 test (25 discs per brand, known only through vendor summaries) found no degradation. France's LNE 2012 test (3 M-DISC samples) measured a lifetime "less than 250 hours" at 90 °C/85 %RH and "no longer" than ordinary DVD±R.\[14\]\[15\]
- **NIST SP 800-88 Rev. 2 (September 2025) replaced Rev. 1.** Rev. 1's per-media table (including CD/DVD destruction) is gone. Rev. 2 leaves technology-specific techniques out of scope and warns that shredding and pulverizing suit only "the lowest security categories".\[16\]
- **Open DVD and Blu-ray libraries were all updated in 2026.** libbluray is at 1.5.2 (1 December 2026). libdvdcss 1.6.0 (July 2026) adds CPRM decryption for recordable DVDs.\[17\]\[18\] That is a circumvention feature, so the legal points above apply to it.
- **redumper is updated almost daily.** The newest build at research time was b790 (25 December 2026), and recent changes touch BD-R and AACS.\[19\]\[20\]\[21\] Pin a build number in any guidance.

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| "The Copyright Office has refused an exemption for personal copies more than once." | Confirmed | 2015 and 2018 recommendations declined "broad-based space-shifting and format-shifting" exemptions. The Register has said the 1201 process "is not the forum in which to break new ground on the scope of fair use". | copyright.gov 2018 Acting Register's Recommendation (snippet)\[22\] |
| "The tenth review opened in June 2026; proposed rule 28 October 2026." | Confirmed, with additions | Opened 9 June 2026. NPRM 28 October 2026, corrected 2 November 2026. Comments: round 1 by 7 December 2026, opposition by 22 February 2027, replies by 22 March 2027.\[1\] | copyright.gov/1201/2027 (opened) |
| (implied) The Librarian of Congress grants the exemptions. | **Out of date** | Since 12 December 2026 the Register adopts them. The appropriations act "amended section 1201(a)(1)(C) and (D)... removing the Librarian of Congress".\[1\] | copyright.gov/1201/2027 footnote 1 (opened) |
| "Current exemptions run to October 2027." | Confirmed | Renewed exemptions would run "October 2027–October 2030". All but one would be re-adopted; the medical-device repair exemption is reopened.\[1\] | copyright.gov/1201/2027 (opened) |
| MakeMKV's current version is 1.17 or 1.18 (implied by most guides). | **Out of date** | v2.1.0 (8 December 2026); v2.0.0 (20 September 2026).\[9\] | makemkv.com/download/history (opened) |
| "MakeMKV isn't open source." | **Partly wrong** | The Linux distribution has an "OSS package" (the history says "Linux: ccextractor is now part of OSS package").\[9\] The decryption engine is not open source; that is not documented in a page opened here. | makemkv.com/download/history (opened) |
| "Ultra HD discs need a drive usable in LibreDrive mode." | Not verified | Its history mentions "Updated LibreDrive and AACS runtime" (v1.18.3)\[9\] but says nothing on UHD drive requirements. The drive question belongs to R49. | makemkv.com/download/history (opened) |
| "HandBrake doesn't break copy protection itself." | Confirmed | "HandBrake does not defeat or circumvent copy protection of any kind."\[23\] | handbrake.fr docs (snippet)\[24\] |
| "ddrescue with a 2,048-byte block is right for damaged data discs / unprotected DVDs." | Plausible, not verified against the manual | The manual could not be opened (gnu.org refused automated access). A third-party page gives `ddrescue -n -b 2048` and then `-d -r 3 -b 2048`.\[25\] **New:** in 1.30, `-N` was reassigned from `--no-trim` to `--no-sweep`.\[10\] | mail-archive copy of the 1.30 announcement (subagent, opened); anarc.at (secondary) |
| "A dd ISO can be cut short or padded; compare its size with the file system's." | Not found | No primary source opened in this run. Keep as practice, but unsourced. | — |
| "dvdisaster's original author has stopped and forks carry it on." | **Partly wrong** | Upstream came back with a "new team" (0.79.10, site dvdisaster.jcea.es). The speed47 fork says "Upstream is active again" and keeps releasing (latest v0.79.10-pl6).\[11\]\[12\] | github.com/speed47/dvdisaster/releases (opened) |
| "Some CD-Rs outlast DVD-Rs." | Confirmed (LoC) | "recordable CDs are likely better and more stable than DVDs for archival purposes."\[13\] | Wade & Youket, LoC, AIC EMR vol. 1, 2012 (subagent, opened) |
| "Recordable Blu-ray is worse than people think." | Confirmed (CCI) | Iraci (Restaurator 39(2):129-155, 2018) found "the stability of the Blu-ray formats was poor with many discs significantly degraded after only 21 days of accelerated ageing… Blu-ray stability ranked very low". CCI Notes 19/1 (revised 2019/2020) says "BD-Rs (whether they are the dye or the non-dye type) have rather poor stability compared to some CD-Rs and DVD±Rs" and rates BD-R at "5 to 10 years". | Restaurator abstract; CCI Notes 19/1 (snippets; PDF not opened) |
| "No maker's lifetime figure should be trusted alone." | Supported | LoC predicted only ~30 % of CD-ROMs would exceed 100 years. Millenniata's "1,332 years" median is a self-reported extrapolation. LNE contradicted M-DISC claims.\[13\]\[15\]\[26\] | Wade & Youket; Business Wire 2013; LNE 2012 (subagent) |
| "M-DISC's thousand-year claim rests on the maker's tests and a few others." | **Contested** | China Lake 2009 (Navy, vendor-relayed) found no degradation. LNE 2012 measured lifetime "less than 250 hours" at 90 °C/85 %RH, not better than conventional DVD±R.\[14\]\[15\] | LNE report (subagent, opened); vendor China Lake summaries |
| "A disc isn't a backup by itself; it needs a second copy, checksums, a check date." | Partly sourced | LoC/NIST: "An ongoing process of regularly testing newer CD and DVD products is recommended".\[27\] No opened source states the full rule. | NIST/LC 2007 report (snippet via subagent) |
| (implied) NIST SP 800-88 Rev. 1's optical-disc destruction table is current. | **Out of date** | Rev. 2 (September 2025) supersedes Rev. 1. "technology-specific sanitization techniques are out of scope". Consult IEEE 2883 and NSA/CSS Policy Manual 9-12. | nvlpubs.nist.gov SP 800-88r2 (opened)\[16\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Tenth 1201 cycle opened | 9 June 2026 | https://www.copyright.gov/1201/2027/ | "June 9, 2026 – Notice of Inquiry and Request for Petitions"\[1\] | page read 2026-12-26 (opened) |
| 2 | NPRM issued | 28 Oct 2026; corrected 2 Nov 2026 | https://www.copyright.gov/1201/2027/ | "On October 28, 2026, the Office issued a notice of proposed rulemaking"\[1\] | 2026-10-28 (opened) |
| 3 | Renewal intent | All but one existing exemption | https://www.copyright.gov/1201/2027/ | "the Register intends to recommend readoption of all but one existing exemption"\[1\] | 2026-10-28 (opened) |
| 4 | Exemption reopened | Medical-device repair | https://www.copyright.gov/1201/2027/ | "opponents of the exemption regarding medical device repair stated meaningful opposition"\[1\] | 2026-10-28 (opened) |
| 5 | New classes | Ten | https://www.copyright.gov/1201/2027/ | "grouped them into ten classes, including the meaningfully opposed renewal petition"\[1\] | (opened) |
| 6 | Comment dates | Opposition 22 Feb 2027; reply 22 Mar 2027 | https://www.copyright.gov/1201/2027/ | "February 22, 2027: Opposition comments are due"\[1\] | (opened) |
| 7 | Renewal period | Oct 2027–Oct 2030 | https://www.copyright.gov/1201/2027/ | "Renewed exemptions remain in force for an additional three-year period (October 2027–October 2030)"\[1\] | (opened) |
| 8 | Librarian removed | Pub. L. No. 119-163, § 211 | https://www.copyright.gov/1201/2027/ | "removing the Librarian of Congress from the triennial rulemaking process"\[1\] | 2026-12-12 (opened) |
| 9 | Renewal petitions received | 43 | https://www.federalregister.gov/documents/2026/10/28/2026-21939/exemptions-to-permit-circumvention-of-access-controls-on-copyrighted-works | "the Office received 43 renewal petitions"\[28\] | 2026-10-28 (snippet; site blocked fetch) |
| 10 | Space-shifting declined | 2018 | https://copyright.gov/1201/2018/2018_Section_1201_Acting_Registers_Recommendation.pdf | "Audiovisual works, for broad-based space-shifting and format-shifting (declined due to lack of legal and factual support for exemption)" | Oct 2018 (snippet)\[2\] |
| 11 | Library DVD/BD preservation exemption exists | 37 CFR 201.40(b)(3) | https://www.copyright.gov/title37/201/37cfr201-40.html | "solely for the purpose of lawful preservation or the creation of a replacement copy" | ninth cycle, 2024 (snippet)\[29\] |
| 12 | Canada private copying excludes TPM circumvention | s. 29.22(1)(c) | https://laws-lois.justice.gc.ca/eng/acts/C-42/section-29.22.html | "did not circumvent, as defined in section 41, a technological protection measure" | Act current to 2026-11-12 per PDF (snippet)\[6\] |
| 13 | Canada repair exception | s. 41.121, Royal Assent 7 Nov 2024 | https://www.parl.ca/DocumentViewer/en/44-1/bill/c-244/first-reading | "circumvents a technological protection measure that controls access to a computer program" | bill text (snippet); date from Norton Rose (secondary)\[30\]\[31\] |
| 14 | UK s. 28B quashed | 17 July 2015 | https://caselaw.nationalarchives.gov.uk/ewhc/admin/2015/1723 | "an exception to copyright based upon personal private use" (description of s. 28B in the judgment) | 2015-06-19 judgment (snippet); quashing order 17 July 2015 per Lexology (secondary)\[32\]\[33\] |
| 15 | EU private copying condition | Directive 2001/29 Art. 5(2)(b) | https://eur-lex.europa.eu/eli/dir/2001/29/2001-06-22/eng | "on condition that the rightholders receive fair compensation" | 2001-05-22 (snippet)\[34\] |
| 16 | CJEU on copies despite TPMs | C-496/24 Stichting de Thuiskopie, Second Chamber, ECLI:EU:C:2026:296; concerns offline copies from paid streaming services, not discs | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A62024CJ0496 | "cannot, in principle, be classified as 'private copying'" | 16 April 2026 (EUR-Lex snippet; judgment opened on ipcuria.eu by enricher) |
| 17 | MakeMKV current | v2.1.0, 8 Dec 2026 | https://www.makemkv.com/download/history | "MakeMKV v2.1.0 (8.12.2026)"\[9\] | (opened) |
| 18 | MakeMKV 2.1.0 Linux fix | Drive hang fixed | https://www.makemkv.com/download/history | "Linux version could hang accessing certain optical drives"\[9\] | 2026-12-08 (opened) |
| 19 | MakeMKV 2.0.0 | 20 Sep 2026 | https://www.makemkv.com/download/history | "Almost no changes, just a version bump"\[9\] | (opened) |
| 20 | HandBrake and protection | Does not circumvent | https://handbrake.fr/docs/en/latest/technical/source-formats.html | "HandBrake does not defeat or circumvent copy protection of any kind."\[23\] | read 2026-12-26 (snippet)\[24\] |
| 21 | HandBrake current | 1.11.2, 7 Jun 2026; updates FFmpeg 8.0.2 and SVT-AV1 4.1.0 | https://github.com/HandBrake/HandBrake/releases/tag/1.11.2 | "sr55 released this 07 Jun" | source tarball dated 2026-06-07T19:04:22Z (snippet) |
| 22 | HandBrake 1.11.0 | 8 Mar 2026 (GitHub "08 Mar") | https://github.com/HandBrake/HandBrake/releases/tag/1.11.0 | "Added encoding to MOV container format"\[35\] | snippet |
| 23 | ddrescue 1.30 | 4 Jan 2026 | https://www.mail-archive.com/info-gnu@gnu.org/msg03482.html | "I am pleased to announce the release of GNU ddrescue 1.30."\[10\] | 2026-01-04 (opened by subagent) |
| 24 | ddrescue `-N` change | now `--no-sweep` | https://www.mail-archive.com/info-gnu@gnu.org/msg03482.html | "The short name '-N' has been reassigned from option '--no-trim' to option '--no-sweep'."\[10\] | 2026-01-04 (opened by subagent) |
| 25 | ddrescue 1.29.1 option | `--bad-sector-data=<file>` | https://lists.gnu.org/archive/html/info-gnu/2025-03/msg00011.html | "The new option '--bad-sector-data=<file>' has been added."\[36\] | 2025-03-24 (snippet) |
| 26 | dvdisaster fork latest | v0.79.10-pl6, "06 Apr"; year very likely 2026, because the AUR package dvdisaster-speed47-git at 0.79.10.pl6.r0.g5da734a (commit matching the tag) shows "Last Updated: 2026-04-27" | https://github.com/speed47/dvdisaster/releases | "speed47 released this 06 Apr 14:12" | (opened); year from aur.archlinux.org (snippet) |
| 27 | dvdisaster upstream revived | "new team" | https://github.com/speed47/dvdisaster/releases | "Upstream is active again, this version rebases against their current latest version."\[12\] | v0.79.10-pl1 notes (opened) |
| 28 | dvdisaster pl6 drops Win32 | yes | https://github.com/speed47/dvdisaster/releases | "GTK support was dropped from MinGW32 upstream"\[12\] | (opened) |
| 29 | redumper latest build | b790, 25 Dec 2026 | https://github.com/superg/redumper/releases/tag/b790 | "github-actions released this 25 Dec 03:45"\[20\] | 2026-12-25 (snippet) |
| 30 | redumper BD-R work | raw BD-R read fix | https://github.com/superg/redumper/releases | "fix raw BD-R reads by @superg in #496"\[19\] | Dec 2026 (snippet) |
| 31 | libbluray current | 1.5.2, 1 Dec 2026 | https://code.videolan.org/videolan/libbluray/-/blob/master/ChangeLog | "2026-12-01: Version 1.5.2" | (snippet)\[18\] |
| 32 | libdvdcss / libdvdread | 1.6.0 / 7.1, 15 Jul 2026 | https://images.videolan.org/news.html | "New releases of libdvdcss (1.6.0) and libdvdread (7.1) have been published today." | 2026-07-15 (snippet)\[37\] |
| 33 | libdvdcss 1.6.0 adds CPRM | yes | https://jbkempf.com/blog/2026/DVD_VR_edition/ | "libdvdcss 1.6.0 adds decryption of CPRM" | 2026-07-29 (snippet)\[17\] |
| 34 | xorriso current | 1.5.8.pl02, 22 May 2026 | https://www.gnu.org/software/xorriso/ | "xorriso-1.5.8.pl02.tar.gz (2925 KiB); (Released 22 May 2026)" | (snippet)\[38\] |
| 35 | NIST SP 800-88 Rev. 2 | Sept 2025, supersedes Rev. 1 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf | "Supersedes NIST SP 800-88r1 (Revision 1) (December 2014)" | 2025-09 (opened)\[16\] |
| 36 | Rev. 2 scope | no per-media techniques | same | "technology-specific sanitization techniques are out of scope for this document" | (opened)\[16\] |
| 37 | Rev. 2 on shredding | lowest categories only | same | "Pulverize and shred techniques for ISM should be avoided for anything but the lowest security categories of data." | (opened)\[16\] |
| 38 | Rev. 2 copyright | not subject to US copyright | same | "is not subject to copyright in the United States. Attribution would, however, be appreciated by NIST." | (opened)\[16\] |
| 39 | LoC CD vs DVD | CDs more stable | http://resources.culturalheritage.org/wp-content/uploads/sites/15/2016/07/Vol-1_Ch-13_Wade_Youket.pdf | "recordable CDs are likely better and more stable than DVDs for archival purposes"\[13\] | 2012 (opened by subagent) |
| 40 | LoC CD-ROM aging | ~30 % >100 years, 160 discs | same | "only roughly 30% of the discs tested are calculated to have a service life greater than 100 years"\[13\] | 2012 (opened by subagent) |
| 41 | LoC natural aging | 125 discs, 1996–2010 | same | "4% did meet the ISO standard definition for end-of-life"\[13\] | 2012 (opened by subagent) |
| 42 | Labels harm discs | adhesive labels raised BLER | same | "showed a higher increase in BLER compared to their unlabeled mates"\[13\] | 2012 (opened by subagent) |
| 43 | NIST/LC study size | 7 CD-R, 15 DVD products | https://www.loc.gov/preservation/resources/rt/NIST_LC_OpticalDiscLongevity.pdf | "There were fifteen DVD products tested"\[39\] | 2007 (snippet; fetch blocked) |
| 44 | LNE M-DISC result | <250 h at 90 °C/85 %RH | https://www.lne.fr/sites/default/files/inline-files/syylex-glass-dvd-accelerated-aging-report.pdf | "The measured lifetime of the DVD+R M-DISC is less than 250 hours."\[15\] | June 2012 (opened by subagent) |
| 45 | China Lake M-DISC | no degradation, 25 discs/brand | https://www.verbatim.jp/download/products/mdisc/M-DISC_1sheet_ChinaLake_vF.pdf | "None of the M-DISC™ DVD media suffered any data degradation at all."\[14\] | 2009 report, vendor relay |
| 46 | CCI best CD-R | phthalocyanine + gold | https://publications.gc.ca/collections/collection_2011/pc-ch/NM95-57-19-1-2010-eng.pdf | "a CD-R with phthalocyanine dye and a gold metal layer" | 2010 edition (snippet; superseded by 2019/2020 revision)\[40\] |
| 47 | CCI DVD burn speed | 4×–8× lowest errors | https://epe.lac-bac.gc.ca/100/201/301/cci_notes-ef/2017-01-12/canada.pch.gc.ca/eng/1439925171172/default.htm?nodisclaimer=1 | "lowest error rates for single-layer DVD±Rs will be achieved at recording speeds between 4× and 8×" | archived 2017 copy (snippet)\[41\] |

## 4. Findings

### 4.1 What's lawful (Priority 1). Not legal advice.

**United States.**
- **Your own unprotected disc** (home DVD-R, data disc): section 1201 does not apply, because there is no technological measure to circumvent. Whether the copy is fair use is a separate question that this run did not research.
- **Protected DVD (CSS) or Blu-ray (AACS) for a personal copy:** no exemption. The Register has declined space- and format-shifting exemptions in every cycle checked (2012, 2015, 2018), saying "the Section 1201 rulemaking process is not the forum in which to break new ground on the scope of fair use" (2018 Recommendation, snippet).\[22\]\[42\]
- **Exemptions in force (ninth cycle, 37 CFR 201.40, to October 2027)** that touch discs:
  - short portions of motion pictures for criticism and comment (documentary, noncommercial video, nonfiction e-books, education);\[43\]\[44\]
  - disability services;\[45\]
  - preservation or replacement of damaged DVDs and Blu-rays by eligible libraries, archives and museums, where "The DVD or Blu-ray disc is damaged or deteriorating";\[29\]
  - text and data mining by nonprofit higher-education researchers.\[43\]
  These quotes are from snippets of copyright.gov and Cornell LII; the full CFR text was not opened.
- **Region-locked discs:** not found.
- **Old software discs:** the CFR contains software-preservation exemptions, but this was not verified in this run.
- **Tenth review:** see Facts rows 1–9. What matters for this module: the existing exemptions will almost certainly be renewed, and the Register, not the Librarian, now issues the rule.\[1\] The ten new classes were not read; whether any touches discs is not found.

**Canada.**
- Private copying under s. 29.22 is lawful only if, among other conditions, you "did not circumvent... a technological protection measure". An unprotected disc you own can be copied for private purposes under its conditions (lawfully obtained, not borrowed or rented, not given away, private use only).\[46\]
- A CSS or AACS disc cannot be copied under s. 29.22.\[6\]
- The 2012 Copyright Modernization Act's backup-copy provision has the same no-circumvention condition (snippet).\[46\]
- The 2024 TPM exceptions cover computer programs for repair and interoperability, not films.\[31\]\[47\]
- Region codes: not found.

**United Kingdom.**
- There is no private-copying exception. s. 28B was in force from 1 October 2014 until it was quashed in July 2015 (R (BASCA) v Secretary of State [2015] EWHC 1723 and 2041 (Admin)).\[48\]\[49\]
- Commentators (secondary: Lexology, Law Gazette) say private copying "will again infringe", so even unprotected-disc format shifting is infringement.\[7\]\[8\]
- The CDPA TPM sections (296ZA and following) were not opened in this run.

**European Union.**
- Member states may allow private copies "on condition that the rightholders receive fair compensation" (Art. 5(2)(b)), and must protect effective technological measures (Art. 6).\[34\]\[50\]
- In C-496/24 Stichting de Thuiskopie (CJEU Second Chamber, 16 April 2026, ECLI:EU:C:2026:296, a reference from the Hoge Raad), the Court held that a copy subject to TPMs "cannot, in principle, be classified as 'private copying'". The case concerned offline copies from paid streaming services, not discs, so it does not directly address discs.
- Law varies by member state. **Unsettled:** how Art. 6(4) interacts with national private-copy rules for discs.

### 4.2 Complete copies and proof of completeness (Priority 2)

Primary sourcing was thin in this run. The ddrescue manual could not be opened, and no `dmesg` error reference was found. What can be stated with sources:
- **Data discs and unprotected DVDs.** ddrescue works with optical devices. The secondary recipe is `ddrescue -n -b 2048 /dev/sr0 disc.iso disc.map`, then `ddrescue -d -r 3 -b 2048 /dev/sr0 disc.iso disc.map` (anarc.at, secondary).\[25\] **Do not use `-N` from older guides with 1.30:** it now disables the new sweeping phase, not trimming.\[10\]
- **Drives that return garbage instead of errors.** ddrescue 1.29.1 added `--bad-sector-data=<file>` for drives that, "instead of signaling a read error, returns known garbage data (different for each drive model)" (announcement snippet).\[51\] This is claimed by the author and is per drive model.
- **Blu-ray, BD-R and UDF.** redumper is adding BD-R handling ("fix raw BD-R reads", "udf bdr trim size fix", December 2026).\[19\] It is moving fast, so pin a build.
- **Checksums, reading twice on two drives, multisession, mixed-mode and UDF versions:** procedures not sourced in this run (see section 9). Standard practice, **unverified here**: hash every image with `sha256sum`, and repeat the read on a second drive model.

### 4.3 Rescuing a failing disc (Priority 3)

- **ddrescue 1.30** replaced pass 5 with "a new sweeping phase run after the trimming phase". The headline measurement is on a hard disk, not an optical disc: data was recovered "after just 283 read errors instead of the 3_782_794".\[10\] Do not stretch that result to optical drives.
- **dvdisaster** keeps its role: error-correction data made before failure. The fork's pl6 adds `--bruteforce-rs03-search` to recover RS03-augmented images "when the custom `-n` (redundancy) size used during creation has been forgotten" (opened).\[12\]
- **Disc rot and dye fading.** LoC's natural-aging sample of 125 CDs showed "relatively little change" for six years, with 4 % past end-of-life. In accelerated aging, "only roughly 30%" were predicted to pass 100 years.\[13\] These are measured results, on LoC's own sample.
- **Combining reads from several drives, cleaning and resurfacing, when to call a service:** not found with primary sources.

### 4.4 Home video to files (Priority 4)

- **Unprotected discs** (home-made DVD-Video, DVD-VR): HandBrake opens DVD and Blu-ray structures directly.\[52\] Its documentation recommends copying to disk first: "Common folders are VIDEO_TS and BDMV" (snippet).\[23\]
- **Protected commercial discs:** HandBrake cannot open them "without special software".\[23\] Note that libdvdcss 1.6.0 now also decrypts CPRM on recordable DVDs, which is circumvention and falls under section 4.1.\[17\]\[24\]
- **MakeMKV** writes MKV without re-encoding, which keeps the original. Its history page reports Dolby Vision metadata extraction (snippet of the same page).\[9\]
- **libbluray 1.5.0** "now exposes HDR10+, Dolby Vision, dynamic range and colour space information as well as chapter names" (VideoLAN www-doc, snippet).\[53\]
- **Encoder libraries.** HandBrake 1.10.0 shipped x264 165 r3222, x265 r13276 and SVT-AV1 3.1.0 (secondary newreleases.io mirror).\[54\] 1.11.x versions were not checked.
- **Sensible 2026 settings, deinterlacing, film-rate handling, Jellyfin/Plex/Kodi naming:** not found in primary sources in this run.

### 4.5 Twenty years of CD-R/DVD-R backups (Priority 5)

- **Triage order.** LoC's data suggests CD-Rs will often read better than DVD-Rs of similar age. Adhesive labels raised error rates in LoC tests on 37 pairs, so sample labelled discs early.\[13\] CCI: the most stable CD-R is phthalocyanine dye with a gold layer.\[40\]
- **Destruction of discs with personal data.** NIST SP 800-88 Rev. 2 no longer lists optical techniques; it lists generic destroy techniques ("Disintegrate", "Incinerate", "Melt", "Pulverize", "Shred"). It says bending or cutting "may only partly damage the ISM", and it provides a Certificate of Sanitization (Appendix C). For particle-size specifics, Rev. 2 points to IEEE 2883 and NSA/CSS Policy Manual 9-12, which were not opened here.\[16\] Rev. 1's optical table is **superseded**.
- **Records law.** NIST reminds federal users that records "may not be destroyed except in accordance with" 44 U.S.C. Chapter 33.\[16\] Small companies should check their own retention obligations first.
- **Disc robots, Nero/Roxio/Backup Exec formats, packet-written UDF:** not found.

### 4.6 Writing discs to last (Standard; partial)

M-DISC is **contested**:
- China Lake 2009: 150 discs, 85 °C/85 %RH plus light, M-DISC undamaged. Known only via vendor relays.\[55\]\[56\]
- LNE 2012: 3 M-DISC samples, 90 °C/85 %RH, under 250 h. It "show[s] no longer lifetimes than conventional DVD±R".\[15\]
- The protocols differ, so the results are not directly comparable.

Other points:
- The NIST/LC 2007 study tested 7 CD-R and 15 DVD products and found "No obvious or significant difference in the longevity of differing DVD types".\[27\]\[39\]
- CCI (2017 archive): best DVD±R error rates come from burning at 4×–8×.\[41\]
- Who still makes media in 2026: not covered.

### 4.7–4.9 Linux programs, old software and game discs, playback (Standard)

Only versions were gathered: xorriso 1.5.8.pl02, libbluray 1.5.2, libdvdread 7.1, redumper b790.\[18\]\[38\]\[53\] Everything else is in section 9.

## 5. Tools

| Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
|---|---|---|---|---|---|---|---|
| GNU ddrescue | Image failing discs | 1.30 | 2026-01-04\[10\] | Yes | distro package `gddrescue`/`ddrescue` (unverified) | GPL-2.0-or-later (SUSE package page, secondary)\[57\] | mail-archive info-gnu msg03482 |
| dvdisaster (speed47 fork) | ECC for optical images | v0.79.10-pl6 | "06 Apr", very likely 2026 (AUR dvdisaster-speed47-git at commit 5da734a "Last Updated: 2026-04-27") | Yes (AppImage) | AppImage from releases page | GPL-3.0-or-later (AUR) | github.com/speed47/dvdisaster/releases |
| dvdisaster (upstream) | same | 0.79.10 | 2021-09-25 (Wikipedia, secondary)\[58\] | Yes | distro package | GPLv3 (dvdisaster.jcea.es snippet)\[11\] | dvdisaster.jcea.es |
| MakeMKV | Disc to MKV | 2.1.0 | 2026-12-08\[9\] | Yes | build from makemkv.com Linux page | Proprietary plus OSS part (terms not opened) | makemkv.com/download/history |
| HandBrake | Transcode | 1.11.2 | 2026-06-07 (GitHub release page) | Yes | `flatpak install flathub fr.handbrake.ghb` (itsfoss, secondary) | GPL-2.0-only (Wikipedia, secondary) | github.com/HandBrake/HandBrake/releases/tag/1.11.2 |
| redumper | Low-level disc dumper | b790 | 2026-12-25 | Yes (x64, x86, arm64) | zip from releases | GPL-3.0 (README: "licensed under the GNU General Public License, version 3"; maintained by Hennadiy Brych) | github.com/superg/redumper |
| libbluray | Blu-ray playback/menus | 1.5.2 | 2026-12-01 | Yes | distro package | not verified (LGPL per common knowledge, unverified) | code.videolan.org ChangeLog\[18\] |
| libdvdread | DVD reading | 7.1.0 (Kempf: "libdvdread 7.1.0"; a site diff says 7.1.1) | 2026-07-15 | Yes | distro package | not verified | VideoLAN news; jbkempf.com |
| libdvdcss | CSS/CPRM decryption | 1.6.0 | 2026-07-15 (VideoLAN news; Kempf's 29 July blog post says "Earlier this month") | Yes | distro package (legal status varies) | GPL (Wikipedia "Public license", unverified) | VideoLAN news |
| GNU xorriso | ISO 9660 creation/burning | 1.5.8.pl02 | 2026-05-22 | Yes | `xorriso` distro package | GPL-3.0-or-later (static-pkgs release note, secondary) | gnu.org/software/xorriso\[38\]\[59\] |
| Aaru, growisofs, cdrtools, cdrkit, K3b, Brasero, udftools, FFmpeg | — | not found | — | — | — | — | not covered |

## 6. Changing in the next 12 months

- **US 1201.** Opposition comments 22 February 2027 and replies 22 March 2027.\[1\] A final rule is expected before the October 2027 expiry; the timing is inferred from the renewal period, not announced. The Register now issues it. The medical-device repair exemption could lapse or change.
- **MakeMKV 2.x line.** Gentoo patched MakeMKV to build against FFmpeg 9 (2026-11-08, snippet),\[60\] so expect FFmpeg-9 breakage in other distro builds.
- **dvdisaster fork.** 32-bit Windows GUI dropped; native ARM64 macOS added.\[12\]
- **ddrescue 1.30.** `-N` semantics changed.\[10\] Update scripts.
- **NIST SP 800-88 Rev. 2.** Programs still citing Rev. 1 media tables should migrate.\[16\]
- **redumper.** Daily builds; BD-R and AACS Volume ID features landing in December 2026.\[19\]\[21\]

## 7. Common mistakes (including AI assistants')

1. Saying "the Librarian of Congress grants DMCA exemptions". This has been out of date since 12 December 2026 (copyright.gov/1201/2027, footnote 1).\[1\]
2. Citing NIST SP 800-88 Rev. 1's CD/DVD destruction table as current. Rev. 2 supersedes it and leaves media-specific techniques out of scope.\[16\]
3. Calling dvdisaster abandoned. The fork releases regularly and upstream was revived.\[12\]
4. Saying HandBrake "rips DVDs". It "does not defeat or circumvent copy protection of any kind".\[23\]\[24\]
5. Copying old ddrescue recipes with `-N`. In 1.30 it means `--no-sweep`.\[10\]
6. Telling UK users that format-shifting their own discs is legal. s. 28B was quashed in 2015.\[48\]
7. Telling Canadians that private copying covers protected discs. s. 29.22(1)(c) excludes circumvention.\[6\]
8. Presenting M-DISC's 1,000-year figure as settled. LNE 2012 contradicts it.\[15\]
9. Quoting MakeMKV 1.17 or 1.18 as current. 2.1.0 is current.\[9\]
10. Reading a GitHub "06 Apr" date as a known year. GitHub omits the year on recent releases, so confirm it from tags.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| copyright.gov, govinfo, Federal Register | US federal government work (17 U.S.C. 105; not verified on page) | Yes | Yes | n/a | Cite URL and date |
| NIST SP 800-88r2 | Not subject to US copyright (stated) | Yes | Yes | n/a | "Attribution would, however, be appreciated by NIST"\[16\] |
| Justice Laws (Canada), parl.ca | Crown copyright; reproduction terms not opened | Brief | Yes | n/a | Cite statute and section |
| caselaw.nationalarchives.gov.uk | Open Justice Licence (not verified) | Brief | Yes | n/a | Cite neutral citation |
| EUR-Lex | EU reuse policy (not verified) | Brief | Yes | n/a | Cite CELEX |
| makemkv.com | Copyright GuinpinSoft (assumed; not verified) | Brief only | Yes | No | Name and URL |
| handbrake.fr docs / GitHub | Docs license not verified; code GPL-2.0 | Brief | Yes | Not into Apache-2.0 (GPL incompatible for adaptation) | Name and URL |
| ddrescue (GNU) | Code GPL-2.0-or-later; manual license not found | Brief | Yes | No (GPL) | Name and URL |
| speed47/dvdisaster | GPL-3.0 | Brief | Yes | No (GPL) | Name and URL |
| redumper | GPL-3.0 (README) | Brief | Yes | No (GPL) | Name and URL |
| VideoLAN pages, libbluray ChangeLog | not verified | Brief | Yes | Check LICENSE before adapting | Name and URL |
| LoC / AIC Electronic Media Review (Wade & Youket) | AIC copyright (not verified) | Brief | Yes | n/a | Authors, title, 2012 |
| LNE report | Copyright LNE (not verified) | Brief | Yes | n/a | LNE, Perdereau, 2012 |
| CCI Notes 19/1 | © Government of Canada (stated in snippet) | Brief | Yes | n/a | CCI, Iraci, edition year\[61\] |
| Lexology, Law Gazette, Norton Rose, itsfoss, newreleases.io, Wikipedia (secondary) | Various; Wikipedia CC BY-SA | Brief | Yes | No | Label "secondary" |
| Vendor M-DISC summaries | Vendor copyright | Brief | Yes | n/a | Label "vendor relay" |

## 9. Not found, contested, not covered

**Not found:**
- the GNU ddrescue manual's optical example and the manual's license (gnu.org refused automated access);
- `dmesg` error meanings;
- the dd/ISO size-check source;
- US region-code law;
- MakeMKV's LibreDrive/UHD requirement as stated by MakeMKV;
- the ten tenth-cycle class names;
- the full CDPA ss. 296ZA–296ZF text.

**Contested:**
- M-DISC longevity: China Lake 2009 (vendor relay) against LNE 2012 (primary).\[14\]\[15\]
- libdvdcss 1.6.0 release date: resolved as 15 July 2026. VideoLAN news gives 2026-07-15, and Kempf's 29 July 2026 blog post says "Earlier this month, I released libdvdread 7.1.0 and libdvdcss 1.6.0"; Wikipedia's 29 July is the blog date.
- libdvdread version: 7.1.0 per Kempf's release post (the news item says 7.1; a site diff says 7.1.1).
- xorriso 1.5.8.pl02 date: 22 May (gnu.org) against a 24 May 2026 announcement email.\[38\]\[62\]

**Not covered** (search budget exhausted):
- Q2 per-format procedures (multisession, mixed-mode, UDF versions, BD-R);
- Q3 multi-drive merging, cleaning and resurfacing;
- Q4 encoder settings, HDR/DV workflow, media-server naming;
- Q5 robots and legacy backup formats;
- Q6 current media makers, storage temperature and humidity, pens;
- Q7 K3b, Brasero, cdrtools vs cdrkit, growisofs, udftools maintenance;
- Q8 Redump, Internet Archive, sub-channel image formats, Aaru;
- Q9 players, BD-J menus, region handling.

## Sources

1. [Tenth Triennial Section 1201 Proceeding, 2027 Cycle | U.S. Copyright Office](https://www.copyright.gov/1201/2027/)
2. [u n i t e d s t a t e s c o p y r i g h t o f f i c e](https://copyright.gov/1201/2018/2018_Section_1201_Acting_Registers_Recommendation.pdf)
3. [u n i t e d s t a t e s c o p y r i g h t o f f i c e](https://cdn.loc.gov/copyright/1201/2015/registers-recommendation.pdf)
4. [Please submit a separate comment for each proposed class.](https://www.copyright.gov/1201/2021/comments/opposition/Class_5_Opp'n_DVD%20CCA%20and%20AACS%20LA.pdf)
5. [Updates to Canada’s Copyright Act bring consumers closer to the ‘right to repair’ your devices](https://theconversation.com/updates-to-canadas-copyright-act-bring-consumers-closer-to-the-right-to-repair-your-devices-241535)
6. [Copyright Act](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-29.22.html)
7. [Copyright exemption for private use: regulations quashed - Lexology](https://www.lexology.com/library/detail.aspx?g=57de3141-b2f1-4a9c-8867-533aa421ba9f)
8. [UK: copyright - private copying exception falls - Lexology](https://www.lexology.com/library/detail.aspx?g=c17e6e23-b4e5-446b-92e3-ab48ff5b1021)
9. [MakeMKV - Revision history](https://www.makemkv.com/download/history)
10. [GNU ddrescue 1.30 released](https://www.mail-archive.com/info-gnu@gnu.org/msg03482.html)
11. [dvdisaster - Developer site](https://dvdisaster.jcea.es/)
12. [Releases · speed47/dvdisaster](https://github.com/speed47/dvdisaster/releases)
13. <http://resources.culturalheritage.org/wp-content/uploads/sites/15/2016/07/Vol-1_Ch-13_Wade_Youket.pdf>
14. [U.S. DEPARTMENT OF DEFENSE LONGEVITY TEST SUMMARY Background](https://www.verbatim.jp/download/products/mdisc/M-DISC_1sheet_ChinaLake_vF.pdf)
15. <https://www.lne.fr/sites/default/files/inline-files/syylex-glass-dvd-accelerated-aging-report.pdf>
16. <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf>
17. [libdvdread 7.1 & libdvdcss 1.6: DVD-VR edition — Jean-Baptiste Kempf](https://jbkempf.com/blog/2026/DVD_VR_edition/)
18. [ChangeLog · master · VideoLAN / libbluray · GitLab](https://code.videolan.org/videolan/libbluray/-/blob/master/ChangeLog)
19. [Releases · superg/redumper · GitHub](https://github.com/superg/redumper/releases)
20. [Release b790 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b790)
21. [Release b781 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b781)
22. [Section 1201 Rulemaking: Seventh Triennial Proceeding to Determine Exemptions to the Prohibition on Circumvention](https://cdn.loc.gov/copyright/1201/2018/2018_Section_1201_Acting_Registers_Recommendation.pdf)
23. [HandBrake Documentation — Supported source formats](https://handbrake.fr/docs/en/latest/technical/source-formats.html)
24. [HandBrake: No Valid Source Found — What to Check First](https://clapr.app/blog/handbrake-cannot-open-file)
25. [Data rescue operations - anarcat](https://anarc.at/services/archive/rescue/)
26. [Millenniata Announces Results of the M-DISC ISO/IEC 10995 Standard Tests](https://www.businesswire.com/news/home/20130604006498/en/Millenniata-Announces-Results-of-the-M-DISC-ISOIEC-10995-Standard-Tests)
27. [American-digital](https://www.american-digital.com/support/details/optical_disc_longevity_study.asp)
28. [Exemptions To Permit Circumvention of Access Controls on…](https://www.lexfed.com/federal-register/2026-21939)
29. [Code of Federal Regulations 37CFR201.40](https://www.copyright.gov/title37/201/37cfr201-40.html)
30. [Recent amendments to Canadian Copyright Act (exceptions to allow circumvention of technological protection measures)](https://www.nortonrosefulbright.com/en/knowledge/publications/345a0ca9/recent-amendments-to-canadian-copyright-act)
31. [Private Member's Bill C-244 (44-1) - First Reading - An Act to amend the Copyright Act (diagnosis, maintenance and repair) - Parliament of Canada](https://www.parl.ca/DocumentViewer/en/44-1/bill/c-244/first-reading)
32. [High Court quashes copyright exception for personal private use due to lack of compensation mechanism - Lexology](https://www.lexology.com/library/detail.aspx?g=a188c68d-d183-4b19-89dd-f37a1515858a)
33. [caselaw.nationalarchives.gov.uk](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2015/1723?query=DG+K)
34. [EUR-Lex - 02001L0029-20010622 - EN - EUR-Lex](https://eur-lex.europa.eu/eli/dir/2001/29/2001-06-22/eng)
35. [Release 1.11.0 · HandBrake/HandBrake · GitHub](https://github.com/HandBrake/HandBrake/releases/tag/1.11.0)
36. [GNU ddrescue 1.29.1 released](https://lists.gnu.org/archive/html/info-gnu/2025-03/msg00011.html)
37. [News - VideoLAN](https://images.videolan.org/news.html)
38. [GNU xorriso - GNU Project - Free Software Foundation](https://www.gnu.org/software/xorriso/)
39. [Final Report: NIST/Library of Congress (LC) Optical Disc Longevity Study.](https://www.loc.gov/preservation/resources/rt/NIST_LC_OpticalDiscLongevity.pdf)
40. [have no desire to be associated with an inferior product. Information on where](https://publications.gc.ca/collections/collection_2011/pc-ch/NM95-57-19-1-2010-eng.pdf)
41. [Longevity of Recordable CDs and DVDs - Canadian Conservation Institute (CCI) Notes 19/1 - Canada.ca](https://epe.lac-bac.gc.ca/100/201/301/cci_notes-ef/2017-01-12/canada.pch.gc.ca/eng/1439925171172/default.htm?nodisclaimer=1)
42. [1 Long Comment Regarding a Proposed Exemption Under 17 U.S.C. 1201](https://cdn.loc.gov/copyright/1201/2015/comments-032715/class%208/Joint_Creators_and_Copyright_Owners_class08_1201_2014.pdf)
43. [37 CFR § 201.40 - Exemptions to prohibition against circumvention.](https://www.law.cornell.edu/cfr/text/37/201.40)
44. [37 CFR § 201.40 Exemptions to prohibition against circumvention - Code of Federal Regulations](https://ecfr.io/Title-37/Section-201.40)
45. [37 C.F.R. § 201.40 Exemptions to Prohibition Against Circumvention (37 C.F.R. § 201.40) - vLex United States](https://cfr.vlex.com/vid/37-c-f-r-953117339)
46. [Copyright Modernization Act](https://laws-lois.justice.gc.ca/eng/annualstatutes/2012_20/page-2.html)
47. [Right to repair in Canada: You can now fix your own stuff](https://www.millerthomson.com/en/insights/technology-ip-and-privacy/whats-new-canada-copyright-law/)
48. [Private Copying](https://www.copyrightuser.org/understand/exceptions/private-copying/)
49. [Copying regulations quashed](https://www.lawgazette.co.uk/legal-updates/copying-regulations-quashed/5051201.article)
50. [Copyright and Information Society Directive 2001](https://en.wikipedia.org/wiki/Copyright_and_Information_Society_Directive_2001)
51. [GNU ddrescue 1.29.1 released](http://www.mail-archive.com/info-gnu@gnu.org/msg03387.html)
52. [HandBrake and Copy-Protected DVDs: What Works](https://handbrakeguide.com/handbrake-decode-dvd/)
53. [\[www-doc\] \[Git\]\[VideoLAN.org/websites\]\[master\] 4 commits: news: announce dav1d 1.5.4, update project page](https://mailman.videolan.org/pipermail/www-doc/2026-July/008786.html)
54. [HandBrake/HandBrake 1.10.0 on GitHub](https://newreleases.io/project/github/HandBrake/HandBrake/release/1.10.0)
55. [U.S. DEPARTMENT OF DEFENSE LONGEVITY TEST SUMMERY Background](https://www.ridata.com/M-DISC/tc/download/002.pdf)
56. [Millenniata M-Disc - Test Summary Report](https://esystor.com/page/M_Disc_NAWC.html)
57. [SUSE Package Hub - gnu\_ddrescue](https://packagehub.suse.com/packages/gnu_ddrescue/)
58. [Dvdisaster](https://en.wikipedia.org/wiki/Dvdisaster)
59. [Release xorriso-1.5.8 · PodUtils/static-pkgs · GitHub](https://github.com/PodUtils/static-pkgs/releases/tag/xorriso-1.5.8)
60. [media-video/makemkv](https://packages.gentoo.org/packages/media-video/makemkv/changelog)
61. [Longevity of Recordable CDs, DVDs and Blu-rays — Canadian Conservation Institute (CCI) Notes 19/1 - Canada.ca](https://docs.ebay.com/document/24a9f581-4ed2-4259-9ec4-1c8fa877a6cb)
62. [Bug fix: GNU xorriso 1.5.8.pl02 released](https://www.mail-archive.com/cdwrite%40other.debian.org/msg14536.html)
