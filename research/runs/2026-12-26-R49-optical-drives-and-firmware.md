# Verification: R49 optical drives and their firmware (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`drive-firmware` or `optical-drives`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited, except that an
invisible character after a warning sign was removed.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| A program without root can send any command, firmware writes included, through `/dev/sgN` | Verified. It contradicts `optical-drives` as shipped, now corrected | `drivers/scsi/sg.c` in Linux 7.0, 7.1, 7.2 and `master`; systemd's udev and `uaccess` rules |
| OmniDrive's README and Redump's wiki disagree on flashing one model's image to another with `redumper` | Settled: it can, within a family | `redumper`'s `drive/flash_mt1959.ixx`, which compares boot strings by family and refuses the rest |
| Boards `JB8` and `JB9` work; `JB7` and `JBC5` don't; rebadged and fake drives; the two images | Verified as the community's own report | Redump's wiki |
| Pioneer left the drive business on 30 April 2025 | Verified, as news | StereoNET and AV Watch. Pioneer's US page answered 404 |
| Hitachi-LG's Blu-ray drives are end-of-life | Contested | Its own page still lists the BU40N and BH16 models; a forum relays a sales contact saying they are ended; another post shows a unit dated March 2026 |
| freemkv-flash is at 0.17.2 | Contradicted: 0.18.4, still a beta | Its tags and README |
| Which USB adapters fail on bad sectors | Verified as one project's report | freemkv's troubleshooting page |
| Later LG and ASUS firmware refuses a downgrade | Verified as a forum guide's words | MakeMKV's forum, thread 19634 |
| `sdftool` on Linux needs the copy from MakeMKV 1.17.7 | Verified as the community's own report | Redump's wiki. Our earlier row said only that 2.0 and 2.1 have trouble |
| How C2 behaves on the BDR-209D, and Quiet Mode's bytes: not found | Already known here | `optical-drives`, from two projects' code and one drive's tests |

Not used from the report: prices, and claims resting on one forum post.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R49 · FORM: research-result v1
Save as: R49-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R49: Optical drives and their firmware, from Linux (researched 26 December 2026)

Bottom line: on Linux today the best-supported path is a Hitachi-LG (LG/ASUS-branded) MediaTek MT1959 drive driven by redumper (build b790, 25 Dec 2026), with OmniDrive (v1.0.4) as optional open firmware. But board revision, not model name, decides whether flashing is safe, and several "What we believe" items about flashing tools are now out of date.

**TL;DR**
- Pioneer left the drive business in April–May 2025. Hitachi-LG still lists BU40N, BH16NS60 and BH16NS55 on its own site, but retailers and forums report end-of-life. Buy known-board MT1959 drives while they exist, and treat pre-2015 JB7/JBC5 boards as do-not-flash.
- The tools moved in 2026. redumper now flashes OmniDrive on Linux and the Redump wiki recommends it for this. freemkv-flash (0.17.2, MIT, still marked BETA) handles MediaTek and Pioneer, including same-family cross-flash. MakeMKV's sdftool flashes on Linux only with MakeMKV 1.17.7 (forum).
- Quality scanning on Linux still means QPxTool. Upstream stopped at 0.8.1 (2020-11-10). The speed47 fork is maintained and adds an LG test mode (BU40N). Its Blu-ray LDC/BIS scans are Lite-On only, and nothing in this run confirmed or refuted the Pioneer WRITE BUFFER risk.

How to read the labels below: "page opened" means I loaded the page and copied the quote from it. "search extract" means the fetch was blocked (robots, bot-detection or rate limit), so the quote comes from the search tool's text of that page and must be re-checked before relying on it. "forum" marks user posts. Every date without a year shown on the page is flagged.

## 1. Summary

- Pioneer's exit is confirmed. Pioneer transferred all shares of its optical subsidiary (PDDM) to Shanxi Lightchain on 30 April 2025 and withdrew from optical discs, per AV Watch (Impress) of 2 May 2025 (secondary, page opened). Pioneer USA says it "has discontinued selling and distributing optical drives" (maker page, search extract). Warranty and support continue for drives already bought.\[1\]
- Hitachi-LG's own product page (page opened, 2026-12-26) still lists BU40N, BH16NS60, BH16NS55, BH16NS40, CH12NS40, BP60 and BP55.\[2\] A listing is not proof of production. A January 2026 MakeMKV forum post reports a retailer marking BH16NS55 "End of Life" (forum, unconfirmed).\[3\] Whether HLDS still builds drives is contested.
- On Linux, redumper requires `/dev/sgN`, not `/dev/srN`, because it "sends SCSI commands that change drive state" (redumper README, page opened). Unmount the disc first and disable automounting on a dumping machine.\[4\]
- The kernel's block-layer SG_IO filter (used on `/dev/srN`) decides by opcode, meaning the command's first byte: read-safe commands for anyone who can open the device, write-safe commands for a writable open, everything else for CAP_SYS_RAWIO (kernel source, search extract).\[5\] The `sg` driver (`/dev/sgN`) is different: unlisted opcodes need an O_RDWR open, not root (sg_io notes, search extract).\[6\]
- OmniDrive is open firmware built by patching the stock LG BU40N 1.00 and ASUS BW-16D1HT 3.02 files. It adds lead-in/lead-out and raw sector reading on CD, DVD and BD (README, page opened).\[7\] The current release is v1.0.4 (18 Jul, year not shown on the page; 2026 inferred).\[8\]
- Board code is decisive. The Redump wiki says JB7 (2011.11.17) and JBC5 (2012.05.02) boards are "Guaranteed incompatible", "typically manufactured 2015 and earlier", and SVC code NS40 usually marks the old boards (search extract).\[9\]
- Some ASUS external drives made before 2025 contain Pioneer mechanisms, not LG ones. The Redump wiki says they are then incompatible with OmniDrive, and some enclosures block flashing altogether (search extract).\[9\]\[10\]
- redumper (GPL-3.0, build b790, 2026-12-25) flashes "selected MT1339, MT1959, Samsung SD-616F/T, and PLEXTOR drives". `--force-flash` "bypasses vendor/model verification" (README, page opened).\[4\]\[11\]
- freemkv-flash (MIT) is still marked "BETA: use at your own risk". Its README says a full MediaTek cycle was exercised only on an LG BU40N (rev 1.03).\[12\] Release 0.12.1 added "MediaTek same-family crossflash", and 0.17.2 came out on 2 Nov (2026 inferred).\[13\]\[14\]
- MakeMKV forum guides say "LG 1.04+ / BU40N 1.03 / Asus 3.10+" firmware has "additional downgrade checks" (forum).\[15\] A newer drive with current firmware may be harder to reflash.
- QPxTool's speed47 fork (GPL-2.0) added `HLDTST_TEST_MODE=1` for LG test-mode scanning (e.g. BU40N), fixed Lite-On CD/DVD scanning, and merged "exclusive access + abort on LBA rollback" on 19 Sep 2026 (search extracts).\[16\]\[17\] BD LDC/BIS scanning is "Lite-On only" (README, search extract).\[18\]
- QPxTool's Pioneer QuietMode support was written and tested for DVD-era "DVR-A**XL" mods (README, search extract).\[18\] Before 0.8.1 the `--pio-quiet` argument was passed wrongly (ChangeLog, search extract).\[19\] One forum user read QuietMode flags on a BDR-UD04 1.14 with `cdvdcontrol` (forum).\[20\]
- sg3_utils 1.48 is dated 2023-08-01, and sg3_utils 1.49 is dated 18 July 2026: sg.danny.cz's news lists "[2026-07-18] sg3_utils release 1.49" (search extract; re-check). `sg_modes` "does not decode mode pages" (LWN announcement), so read page 2Ah bytes against an MMC draft yourself.
- In US law, the 2024 §1201 final rule took effect 28 October 2024. The tenth triennial rulemaking's proposed rule was published 28 October 2026, and a final rule is expected around October 2027 (inferred from the three-year cycle).\[21\]\[22\] EU law was not covered in this run.
- Old drives age in their rubber parts. Redump notes that good old Plextors, "like all old drives", "suffer from rubber degradation" (search extract).\[23\] Repair guidance was not found in primary sources.

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Pioneer left; whether LG/ASUS still make drives is unclear | Partly confirmed, refined | Pioneer transferred all PDDM shares to Shanxi Lightchain on 30 April 2025, per AV Watch (Impress), 2 May 2025 (secondary, page opened). Pioneer USA has stopped selling drives (maker page). HLDS still lists BU40N, BH16NS60 and BH16NS55 (maker page, opened), while retailers mark BH16NS55 end-of-life (forum). Newer ASUS externals (2025 on) contain LG BU50N/BH50N units, while earlier ones may contain Pioneer units (Redump wiki). So ASUS rebadges, and whose drive is inside varies by year. | AV Watch 2025-05-02; usa.pioneer; hitachi-lg.com; forum.makemkv.com t=40900; wiki.redump.info OmniDrive |
| C2 | "The rest need root on the host itself" | Incomplete | That is true for the block-layer SG_IO path (`/dev/srN`): opcodes in neither list need CAP_SYS_RAWIO. For the `sg` driver (`/dev/sgN`), "Any other SCSI command (opcode) not mentioned for the sg driver needs O_RDWR", so a user with read-write access to `/dev/sgN` (normally via group) can send most commands, firmware writes included.\[5\]\[6\] Treat write access to `/dev/sgN` as equal to the power to flash firmware. | sg.danny.cz/sg/sg_io.html (search extract); kernel block/scsi_ioctl.c (search extract) |
| C3 | Pioneer BDR-209D denies C2 in page 2Ah yet returns C2 | Not found | No primary or forum source for this specific model and claim was found in this run. Keep it as unverified. The general point (page 2Ah is declared, not measured) stands as practice; redumper's `drive::test` probes behaviour instead of trusting declarations.\[4\] | redumper README (page opened) |
| C4 | Pioneer Quiet Mode readable/settable from Linux with bytes that QPxTool and pioneer-optical publish | Partly wrong | QPxTool's QuietMode code was tested on DVR-A09 "XL" mods, not on BDR drives (README). Its `--pio-quiet` argument was broken until 0.8.1 (2020-11-10).\[18\]\[19\] The CDB bytes were not verified in this run. pioneer-optical (Rust, MattJackson) describes itself as a "Vendor SCSI command catalogue for Pioneer optical (BD/DVD) drives" and is used by freemkv-flash for firmware work.\[24\]\[25\]\[26\] That it publishes Quiet Mode bytes was not confirmed. Persistence is still not known from any primary source; Pioneer's Windows utility labels one option "Persistent Quiet Mode" (secondary and forum only). | github.com/speed47/qpxtool README/ChangeLog (search extracts); github.com/MattJackson/pioneer-optical PR #37 (search extract) |
| C5 | QPxTool original stopped in 2020; speed47 fork maintained, adds LG test mode (BU40N) | Confirmed, refined | Upstream 0.8.1 was released 2020-11-10 (SourceForge, per subagent).\[27\] The fork's latest tagged release is v0.8.1-pl8 (29 Jun, year not shown; 2026 inferred from order after pl7 of 14 Apr).\[28\] Fork activity continued in Sep 2026 (PR #79 merged 19 Sep 2026).\[17\] pl8 also added `--force-probe`, which ignores the plugins' hardcoded vendor/model lists, so a vendor plugin may then talk to a drive it was never written for.\[28\] "Only open-source Linux C1/C2/PI/PO scanner" was not checked exhaustively. | github.com/speed47/qpxtool/releases (search extract); PR #79 (search extract) |
| C6 | QPxTool's Pioneer plugin wildcard-matches BDR drives and sends WRITE BUFFER | Not verified | The plugin source could not be opened in this run (rate limits; the subagent also failed). The README lists BD scanning as Lite-On only and Pioneer QuietMode as DVR-A XL.\[18\] Keep this belief as an unverified hazard warning until someone greps `plugins/pioneer` for `0x3B`. | speed47/qpxtool README (search extract) |
| C7 | OmniDrive: open firmware for HLDS MT1959 drives, adds lead-in, lead-out and raw reading, built by patching the maker's file | Confirmed | Confirmed in the README (page opened). It also adds a custom READ DISC RAW command with FUA, raw addressing and descrambling flags. Redump says it was first released 2026-02-18, and Notebookcheck independently says it "was initially released in February of this year" (both search extracts). A third-party fork (Ruj89/OmniDrive) adds the MT1939 ASUS BW-12B1LT 1.03. | github.com/RibShark/OmniDrive |
| C8 | JB7 and JBC5 (≈2015 and before) can be ruined; label and board code matter more than model | Confirmed | Redump: JB7 2011.11.17 and JBC5 2012.05.02 boards are "Guaranteed incompatible", the board marking sits beside the SATA connectors, SVC sticker NS50/NS52 is good, and NS40 is usually old. A circular top suggests JB7 and a flat top with four dimples suggests JB8, though neither is a guarantee.\[9\] | wiki.redump.info OmniDrive (search extract) |
| C9 | redumper flashes MT1339/MT1959/Samsung/Plextor but can't cross-flash; sdftool can and is closed; freemkv-flash is a beta that backs up first | Out of date / contested | (a) redumper flash commands confirmed.\[4\] The OmniDrive README text "cannot cross-flash drives yet" was seen only in a search extract.\[7\] The Redump wiki now says to use redumper to flash OmniDrive on Windows and Linux, including LG desktop drives such as BH16NS60 that take the ASUS-based image.\[9\] (b) MakeMKV's own flasher on Linux works only with MakeMKV 1.17.7 (forum).\[29\] (c) freemkv-flash is still BETA. It backs up before writing, but since 0.14.1 it asks whether to go on when no backup can be made. It also supports Pioneer drives and MediaTek same-family cross-flash.\[12\]\[14\]\[30\] | redumper README; wiki.redump.info; forum.makemkv.com t=40977; freemkv-firmware README and releases |
| C10 | Later LG/ASUS firmware removed a cache-read command and blocks downgrades | Half confirmed | Downgrade blocking: "LG 1.04+ / BU40N 1.03 / Asus 3.10+" have "additional downgrade checks" (forum guide).\[15\] Cache-read removal: redumper probes "the MediaTek F1 cache-read command" and uses cache access "where available".\[4\]\[31\] An older README said "error: read cache failed" means no cache command.\[32\] No source in this run says which firmware versions removed it, so treat that part as not found. | forum.makemkv.com t=19634; redumper README |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | redumper current build | b790 | https://github.com/superg/redumper/releases/tag/b790 | "redumper-b790-linux-x64.zip ... 2026-12-25T03:45:36Z"\[11\] | 2026-12-25 (search extract) |
| 2 | redumper license | GPL-3.0 | https://raw.githubusercontent.com/superg/redumper/main/README.md | "licensed under the GNU General Public License, version 3"\[4\] | read 2026-12-26 (page opened) |
| 3 | redumper needs sg device | `/dev/sgN` | same | "Specify the generic SCSI device, not the block device"\[4\] | read 2026-12-26 (page opened) |
| 4 | redumper flash targets | MT1339, MT1959, SD-616F/T, PLEXTOR | same | "selected MT1339, MT1959, Samsung SD-616F/T, and PLEXTOR drives"\[4\] | read 2026-12-26 (page opened) |
| 5 | Force flag risk | bypasses ID check | same | "`--force-flash` bypasses vendor/model verification and increases the risk"\[4\] | read 2026-12-26 (page opened) |
| 6 | redumper drive test | probes vendor commands | same | "probes supported READ CD variants and sector layouts, D8 support"\[4\]\[31\] | read 2026-12-26 (page opened) |
| 7 | MediaTek pre-gap reach | ~135 of 150 sectors | same | "read about 135 of the 150 pre-gap sectors"\[4\] | read 2026-12-26 (page opened) |
| 8 | OmniDrive scope | HLDS MT1959 | https://github.com/RibShark/OmniDrive | "firmware modification for MediaTek MT1959-based optical disc drives"\[7\] | read 2026-12-26 (page opened) |
| 9 | OmniDrive features | lead-in/out | same | "Lead-in/lead-out reading for CD/DVD/BD and derivatives."\[7\] | read 2026-12-26 (page opened) |
| 10 | OmniDrive build inputs | stock BU40N 1.00, BW-16D1HT 3.02 | same | "Put the stock LG BU40N 1.00 and ASUS BW-16D1HT 3.02 firmware files"\[7\] | read 2026-12-26 (page opened) |
| 11 | OmniDrive release | v1.0.4 | https://github.com/RibShark/OmniDrive/releases/tag/v1.0.4 | "Fixed DVD reads always being scrambled after using C0h once."\[8\] | 18 Jul (year not shown; 2026 inferred) (search extract) |
| 12 | Old boards unsafe | JB7/JBC5 | https://wiki.redump.info/index.php?title=OmniDrive | "typically manufactured 2015 and earlier"\[9\] | read 2026-12-26 (search extract) |
| 13 | Wrong image bricks | desktop vs slim | same | "YOU MAY BRICK YOUR DRIVE IF YOU FLASH THE WRONG ONE"\[9\] | read 2026-12-26 (search extract) |
| 14 | Redump prefers redumper to flash | yes | same | "highly recommended that you use Redumper to flash OmniDrive"\[9\] | read 2026-12-26 (search extract) |
| 15 | freemkv-flash status | BETA | https://github.com/freemkv/freemkv-firmware | "BETA: use at your own risk."\[12\] | read 2026-12-26 (page opened) |
| 16 | freemkv-flash test coverage | one MediaTek model | same | "A complete MediaTek cycle has been exercised on an LG BU40N (rev 1.03)."\[12\] | read 2026-12-26 (page opened) |
| 17 | freemkv-flash license | MIT | same | "MIT license"\[12\] | read 2026-12-26 (page opened) |
| 18 | freemkv-flash latest | 0.17.2 | https://github.com/freemkv/freemkv-firmware/releases/tag/v0.17.2 | "Preserve original hardware settings across supported Pioneer firmware changes"\[13\] | 02 Nov (2026 inferred) (search extract) |
| 19 | freemkv cross-flash | same-family MediaTek | https://github.com/freemkv/freemkv-firmware/releases/tag/v0.12.1 | "MediaTek same-family crossflash"\[14\] | 14 Oct (2026 inferred) (search extract) |
| 20 | QPxTool fork LG mode | HLDTST_TEST_MODE | https://github.com/speed47/qpxtool | "Add HL-DT-ST test mode support (set HLDTST_TEST_MODE=1 env var)"\[16\] | read 2026-12-26 (search extract) |
| 21 | QPxTool BD scans | Lite-On only | https://github.com/speed47/qpxtool/blob/master/README | "LDC/BIS (Lite-On only)"\[18\] | read 2026-12-26 (search extract) |
| 22 | QPxTool fork license | GPL-2.0 | https://github.com/speed47/qpxtool | "GPL-2.0 license"\[16\] | read 2026-12-26 (page opened) |
| 23 | QPxTool QuietMode bug | fixed in 0.8.1 | https://github.com/speed47/qpxtool/blob/master/ChangeLog | "fix Pioneer QuietMode operation"\[19\] | 2020-11-10 (search extract) |
| 24 | Kernel SG_IO rule | read-safe for openers | https://kernel.googlesource.com/pub/scm/linux/kernel/git/boqun/linux/+/458ed666fe14a54dfb6690a1a7f541782d1342c9/block/scsi_ioctl.c | "Anybody who can open the device can do a read-safe command"\[5\] | older tree; read 2026-12-26 (search extract) |
| 25 | sg driver rule | O_RDWR for others | https://sg.danny.cz/sg/sg_io.html | "not mentioned for the sg driver needs O_RDWR"\[6\] | read 2026-12-26 (search extract) |
| 26 | Opcode collision | UNMAP vs READ SUBCHANNEL | https://lwn.net/Articles/771408/ | "UNMAP (a write command) in SBC has the same number"\[33\] | 2018 (search extract) |
| 27 | sg3_utils 1.48 | 2023-08-01 | https://lwn.net/Articles/940127/ | "Summary Changelog for release sg3_utils-1.48 [20230801]"\[34\] | 2023-08-02 (search extract) |
| 28 | sg_modes decoding | none | same | "The sg_modes utility in sg3_utils does not decode mode pages."\[34\] | 2023-08-02 (search extract) |
| 29 | Pioneer exit | sales ended | https://usa.pioneer/products/bdr-s13u-x | "has discontinued selling and distributing optical drives"\[1\] | read 2026-12-26 (search extract) |
| 30 | HLDS still lists drives | BU40N etc. | https://hitachi-lg.com/en/products/data/ | "Super Multi UHD-BD Writer BU40N"\[2\] | read 2026-12-26 (page opened) |
| 31 | Downgrade checks | LG 1.04+, BU40N 1.03, Asus 3.10+ | https://forum.makemkv.com/forum/viewtopic.php?p=125366 | "additional downgrade checks implemented by the drive/firmware manufacturer"\[15\] | forum, 2026 title (search extract) |
| 32 | Linux sdftool flashing | MakeMKV 1.17.7 only | https://forum.makemkv.com/forum/viewtopic.php?t=40977 | "Linux needs v1.17.7 to flash drives"\[29\] | forum (search extract) |
| 33 | US 1201 rule in force | effective 2024-10-28 | https://www.copyright.gov/1201/2024/ | "October 28, 2024 – Final Rule"\[35\] | read 2026-12-26 (search extract) |
| 34 | Tenth triennial underway | NPRM 2026-10-28 | https://www.federalregister.gov/documents/2026/10/28/2026-21939/exemptions-to-permit-circumvention-of-access-controls-on-copyrighted-works | "IV. Phases of the Tenth Triennial Rulemaking"\[21\] | 2026-10-28 (search extract) |
| 35 | Old drives' rubber | degrades | http://wiki.redump.org/index.php?title=Optical_Disc_Drives:_CD_Incompatible | "like all old drives these models suffer from rubber degradation"\[23\] | read 2026-12-26 (search extract) |

## 4. Findings

### 4.1 What to buy, per job (Priority 1)

**Market state.** Pioneer has left the business. The press release quoted by SVC (secondary, 14 May 2025) says Pioneer preferred "to advance the optical disc business with a new partner", and AV Watch (Impress, 2 May 2025; secondary, page opened) reports that Pioneer transferred all PDDM shares to Shanxi Lightchain on 30 April and that BD drives and discs are sold only while stock lasts. Hitachi-LG's product page (maker, opened 2026-12-26) still lists slim BU40N, half-height BH16NS60, BH16NS55, BH16NS40 and CH12NS40, and portable BP60 and BP55.\[2\] A MakeMKV forum post of 26 Jan 2026 reports BH16NS55 shown as "End of Life" at a retailer,\[3\] and a Redump forum reply calls the OmniDrive-eligible drives "recently discontinued" (both forum, unconfirmed by others in the extract).\[36\] Verdict: contested. HLDS has not announced an end on its own page, but new-stock availability is shrinking.

**Per job (what the sources support):**

| Job | Best-supported choice on Linux | Chip | What to check on the label | Evidence type |
|---|---|---|---|---|
| Accurate audio CD / lead-in | "Good" PLEXTOR (PX-7xx era) for full lead-in; MediaTek LG/ASUS for most discs | Plextor own; MediaTek MT1959 | redumper `--list-recommended-drives` | Read in redumper README: PLEXTOR negative-range D8 "allows redumper to recover the complete disc lead-in"\[4\]\[31\] |
| Damaged discs | Any drive redumper recognises, refined across several drives | – | redumper sample-level state lets dumps from drives with different offsets be merged\[4\] | README (page opened) |
| Quality scanning (C1/C2, PI/PO) | Lite-On or Plextor (old, used), or LG in test mode via the QPxTool fork | various | Exact model and firmware, e.g. WH16NS58 1.V5 works with the Lite-On plugin per fork notes\[16\] | Claimed in fork README (search extract) |
| BD-LDC/BIS scanning | Lite-On only in QPxTool\[18\] | – | – | README (search extract) |
| DVD, Blu-ray, raw reading, game discs | HLDS MT1959 (BU40N, BU50N, BP71N, WP50NB40 SVC NB50/NB52; desktop JB8/JB9 such as BH16NS60, WH16NS60, BW-16D1HT) | MT1959 | PCB code JB8/JB9, not JB7/JBC5; SVC NS50/NS52 | Redump wiki (search extract)\[9\]\[10\] |
| UHD Blu-ray | Same MT1959 family; UHD support listed natively ("UHD-BD ☑")\[7\] | MT1959 | firmware version (downgrade checks on LG 1.04+, BU40N 1.03, Asus 3.10+)\[15\] | OmniDrive README; MakeMKV forum |
| Writing CD-R/DVD/M-DISC | HLDS lists M-DISC support on BH16NS55, BH16NS60, BU40N and its DVD writers\[2\] | – | – | Maker claim (page opened) |

**Rebadges.** The Redump wiki says the ASUS SBW-06D5H-U and SBW-06D2X-U contain a BU50N only in newer units, and "drives manufactured before 2025 are likely the older incompatible Pioneer BDR-US03 variant". It says the same for ASUS BW-16D1H-U Pro and BW-16D1X-U, which may contain a Pioneer BDR-212T (search extract).\[9\]\[10\] So the brand on the box does not tell you the maker inside. Use INQUIRY (4.2) and the date code.

**USB adapters.** No primary source in this run lists bridges that pass every MMC and vendor command. The freemkv project's troubleshooting page (project doc, search extract) rates ASMedia ASM1153 "Reliable." and JMicron JMS578 "Good firmware.", and calls Initio INIC-3609 "Highly problematic."\[37\] For enclosures, the Redump wiki warns that one "interferes with drive inquiry data/flashing", while another "may interfere with drive inquiry data" but redumper still detects OmniDrive (search extract).\[10\] Rule: never flash through an unknown USB bridge. Flash on native SATA where possible.

**Ageing and repair.** Redump notes old Plextors "suffer from rubber degradation" (search extract).\[23\] No primary source on laser wear, tray gears or repair was found. Not found.

### 4.2 Finding out what a drive does, without changing it (Priority 2)

**Device nodes and permissions.** The block layer filters SG_IO by opcode: "root can do any command", read-safe opcodes for anyone who can open, and "Write-safe commands require a writable open" (kernel source, older tree, search extract).\[5\] The default write-safe list in that tree includes SET STREAMING and SET READ AHEAD, so speed changes through `/dev/srN` need a writable open.\[38\] The sg driver instead needs O_RDWR for unlisted opcodes (sg_io notes).\[6\] Opcodes are shared across device types, and LWN gives the example that UNMAP (SBC) shares a number with MMC READ SUBCHANNEL, which is why the filter is per device type.\[33\] Current-kernel filter details (after Linux 5.x refactors) were not verified in this run.

**Read-only identification and capability commands.** These are standard sg3_utils invocations. I did not open the man pages in this run, so confirm flags with `--help`. All three send only read-type commands (INQUIRY 12h, MODE SENSE(10) 5Ah, GET CONFIGURATION 46h), which the block filter treats as read-safe.

```sh
lsscsi -g                       # map /dev/srN to /dev/sgN (lsscsi package)
sg_inq /dev/sr0                 # vendor, product, firmware revision (INQUIRY)
sg_vpd -p 0x80 /dev/sr0         # unit serial number VPD page, if the drive has it
sg_modes --page=0x2a /dev/sr0   # MM capabilities page, raw hex; sg_modes does not decode it
sg_get_config /dev/sr0          # MMC feature list (GET CONFIGURATION)
```

Interpret page 2Ah bytes against a public MMC draft (T10 drafts; see the not-covered list). `sg_modes` "does not decode mode pages" (sg3_utils 1.48 announcement).\[34\]

**Behaviour tests (safe in normal use, but they send vendor commands).**

```sh
redumper --list-all-drives
redumper drive::test --drive=/dev/sg1 --verbose
redumper drive::test --drive=/dev/sg1 --drive-test-skip-plextor-leadin   # if the drive hangs
redumper drive::test --drive=/dev/sg1 --drive-test-skip-cache-read
```

`drive::test` probes READ CD variants, D8, PLEXTOR lead-in access, pre-gap and lead-out ranges and "the MediaTek F1 cache-read command", using a known-good mixed-mode CD.\[31\] The README warns: "If a drive hangs while a vendor-specific probe is attempted, power-cycle it".\[4\] So these probes are not risk-free on unknown drives: no damage is reported, but hangs are. freemkv-flash also has read-only commands, `freemkv-flash list` and `freemkv-flash info /dev/sgN`, which read the INQUIRY, boot banner and family classification. Its README marks these "Writes? no" (page opened).\[12\]

**cd-paranoia -A (cache and accuracy analysis).** The libcdio-paranoia version and flags were not verified in this run (search budget). Not found here; see R50.

**Chip and true maker.** freemkv-flash `info` and MakeMKV's drive panel ("Drive platform: MT1959", forum log) report the platform.\[39\] The PCB code (JB7/JB8/JB9/JBC5) can only be read by opening the drive or from a photo (Redump wiki).\[9\]

### 4.3 Firmware on Linux (Priority 3)

**Official updates.** HLDS hosts an "ODD Firmware Download" page (maker page, opened).\[2\] Whether any maker ships a Linux or DOS updater was not checked. Not found. Pioneer's utilities are Windows-only (Softpedia listing of the BDR-XD05 utility, secondary: "works only in Windows").\[40\]

**Open and patched firmware projects:**

| Project | What it adds | Boards | Linux flashing | Status |
|---|---|---|---|---|
| OmniDrive (RibShark) | Lead-in/lead-out on CD/DVD/BD, raw sectors (2352/2064/2072 bytes), READ DISC RAW with FUA, raw addressing and descrambling; Xbox, GameCube and Wii discs\[7\]\[41\] | HLDS MT1959 JB8/JB9 desktop (ASUS 3.02 base) and slim (BU40N 1.00 base) | redumper `flash::mt1959` (Redump wiki); sdftool (README)\[7\]\[9\] | v1.0.4; maintained (28 issues, 5 PRs open on the repo page)\[7\] |
| MakeMKV LibreDrive / "MK" firmware | Unrestricted raw access for MakeMKV | MT1959, plus Pioneer since 2025 (secondary)\[42\] | `sdftool`/`makemkvcon f` with MakeMKV 1.17.7 only (forum)\[29\] | Closed source |
| freemkv-fw "Modify" | Startup settings; "unrestricted disc access On, with HRL, encryption, speed and region at OEM behavior" (0.13.4 notes)\[43\] | MediaTek; Pioneer support in Flash | Native Linux CLI and GUI (DEB/AppImage/RPM)\[43\] | BETA |
| Kreon | Xbox/Xbox 360 security-sector reading | old TSST drives | redumper uses it (README)\[4\]\[44\] | Not researched further |
| SpiralDrive (Plextor) | Firmware images flashed with `redumper flash::plextor` (README extract)\[31\] | Plextor | redumper | Not opened. Not verified |

**Backing up first.** `freemkv-flash backup /dev/sgN -o backup.bin` saves "validated captured firmware (MTK .bin, Pioneer .tar)" (README, page opened).\[12\] On many MediaTek drives reads are restricted, and since 0.14.1 the tool asks "whether to proceed when a backup cannot be made" (release notes, search extract).\[30\] A MakeMKV forum guide warns that a DOSFLASH dump contains a per-drive signature needed for bus encryption (forum).\[45\] So a full, drive-specific backup is not always possible, and flashing over an un-backed-up drive can lose per-unit data.

**Step by step (OmniDrive on Linux, per Redump wiki; search extract, re-check before use).**
1. Confirm the board: not JB7/JBC5, SVC NS50/NS52 or a known-compatible slim model, and not inside an enclosure that blocks flashing.\[9\]\[10\]
2. Download the prebuilt OmniDrive v1.0.4 image; Redump requires the prebuilt files.\[9\]
3. Choose the image: "USE ASUS 3.02 FOR DESKTOP DRIVES, USE BU40N 1.00 FOR SLIM DRIVES".\[9\]
4. Run `./redumper flash::mt1959 --firmware=HL-DT-ST_BD-RE_BU40N_1.00_OmniDrive.bin --drive=/dev/sg0` (slim example).\[9\]
5. Wait a minute, power-cycle the drive, then confirm that redumper prints "OmniDrive 1.0.4" while dumping.\[10\]

If the drive already runs ASUS/BU40N-based firmware and needs cross-flashing, the wiki says to use sdftool's "Recover" mode, not "Write" (Flashing MT1959 page, search extract).\[46\]

**What breaks a drive.** The wrong image family (desktop vs slim, LG vs ASUS slim: "DO NOT crossflash between ASUS and LG firmware for slim drives", MakeMKV guide, forum); old boards; power loss; and forced flashing.\[47\] redumper's warning: keep the drive connected "and ensure power cannot be interrupted" (README).\[4\]\[31\]

**Recovery.** freemkv-flash has an "experimental" `recover` mode, and the README says recovery of the reported Pioneer drive "is not yet hardware-verified" (page opened).\[12\]\[48\] No proven open recovery path for a hard-bricked MT1959 was found. Not found.

**Telling safe from unsafe before starting:**
- Safe signs: INQUIRY matches a model the project lists; the PCB code is known; native SATA; a backup was saved or the risk is understood.
- Unsafe signs: unknown rebadge; a pre-2015 board; a USB enclosure; current firmware above the downgrade-check versions; any need for `--force-flash`.

### 4.4 Settings that aren't firmware (Priority 4)

- **Speed.** redumper sets the requested read speed (`--speed=8`) and calls this a state-changing command (README).\[4\] Whether the drive obeys was not measured in this run. That SET CD SPEED is only a request was not verified against an MMC draft. Not found.
- **Pioneer Quiet/Performance mode.** Pioneer's own pages say Quiet Mode is the default on the BDR-XD08TS and that settings are changed "with the Pioneer BDR-XD08TS Drive Utility" (maker, search extract),\[49\] which is Windows-only. On Linux, `cdvdcontrol` (QPxTool) reported "CDVD Control flags : DEVICE PIOLIMIT PIOQUIET" and "QuietMode setting : Performance" on a BDR-UD04 FW 1.14, and the user says changing it raised read speed (MakeMKV forum, one user, unconfirmed).\[20\] Persistence across power cuts: not found in a primary source.
- **PureRead, GigaRec, SecuRec, SpeedRead.** The QPxTool README lists Plextor features (SecuRec, AutoStrategy, PlexEraser and others) controlled by `cdvdcontrol` (search extract).\[18\]\[50\] Per-drive obedience and persistence were not verified. A 2018 Arch build log reports `pioneer_set_pureread` as a stub with "no return statement" in 0.7.2 (via subagent, not opened).\[51\] Treat PureRead control from Linux as unsupported.
- **Error recovery, read-ahead, tray lock.** The kernel's write-safe list includes PREVENT/ALLOW MEDIUM REMOVAL, LOAD/UNLOAD, SET STREAMING and SET READ AHEAD (kernel source, search extract), so these need a writable open.\[38\] Mode page 01h error-recovery behaviour was not researched. Not found.

### 4.5 Measuring disc quality (Priority 5)

**What QPxTool measures (README, search extract).** CD: C1/C2/CU, extended error correction on Plextor and BenQ, FE/TE on Plextor, jitter/asymmetry. DVD: PIE/PIF, FE/TE, and TA on Plextor PX-714/716/755/760 only. BD: LDC/BIS and FE/TE on Lite-On only.\[18\]

**Fork fixes (speed47, search extracts):**
- Lite-On CD/DVD scanning, "broken since upstream v0.7.2", is fixed.\[16\]
- HL-DT-ST and TSSTcorp are removed from the Lite-On plugin blocklist, which enables WH16NS58 1.V5 and SE-506CB TS02.\[16\]
- BD layer counting and high-speed BD read timing are fixed.\[16\]
- The HL-DT-ST test mode is added.\[16\]
- The GUI is ported to Qt6 (pl7).\[28\]
- Exclusive access and abort-on-LBA-rollback were merged (PR #79, 19 Sep 2026).\[17\]

**Thresholds and cross-drive comparison.** No primary source in this run gives pass/fail limits or validates comparing scans between drives. The figures commonly quoted (for example PIF and PIE sum limits from the DVD ECMA standards) were not verified here. Not found. The safe practice the sources do support is to compare scans only on the same drive model and firmware, because each plugin uses vendor commands specific to that drive.

### 4.6–4.9 Standard questions

See section 9 (not covered). One law item was researched (4.8, US): §1201 governs circumventing access controls. The 2024 exemptions took effect 28 Oct 2024, and a Federal Register notice of 28 Oct 2026 opens the tenth triennial rulemaking, which includes a petition on replacing damaged optical discs.\[21\]\[22\]\[35\]\[52\] Whether flashing your own drive's firmware (as opposed to circumventing disc encryption) is affected by §1201 was not established in this run. It is unsettled.

## 5. Tools

| Tool | Purpose | Current version | Released | Linux? | Install or run command | License | Source |
|---|---|---|---|---|---|---|---|
| redumper | CD/DVD/BD dumping, drive test, flashing\[4\] | b790 | 2026-12-25 | Yes (x86, x64, arm64) | unzip release; `redumper --drive=/dev/sgN` | GPL-3.0 | github.com/superg/redumper |
| OmniDrive | Open firmware patch for HLDS MT1959 | v1.0.4 | 18 Jul (2026 inferred) | Build on Linux (CMake, ninja, arm-none-eabi-gcc, armips, Python 3)\[7\] | `cmake -G Ninja .. && ninja` | LICENSE.md present, type not read: not found | github.com/RibShark/OmniDrive |
| freemkv-flash / freemkv-fw | Firmware info, backup, flash, recovery, modify\[12\] | 0.17.2 | 02 Nov (2026 inferred) | Yes (DEB/AppImage/RPM/Arch)\[43\] | `freemkv-flash info /dev/sgN` | MIT | github.com/freemkv/freemkv-firmware |
| QPxTool (speed47 fork) | Quality scans, drive feature control | v0.8.1-pl8 | 29 Jun (year not shown; 2026 inferred) | Yes (AppImage) | `qscan`, `cdvdcontrol -l` | GPL-2.0 | github.com/speed47/qpxtool |
| QPxTool (upstream) | same | 0.8.1 | 2020-11-10 | Yes | distro package (Debian trixie 0.8.1-2.1)\[53\] | GPL-2.0 | qpxtool.sourceforge.io. **Abandoned since 2020** |
| sg3_utils | Raw SCSI/MMC commands | 1.49 | 2026-07-18 (sg.danny.cz news, search extract) | Yes | `apt install sg3-utils` | GPL/BSD mix (not verified) | sg.danny.cz/sg |
| MakeMKV (sdftool) | LibreDrive flashing | v2.1.0 (current); 1.17.7 (15.5.2024) still needed for Linux flashing (forum) | 2026-12-08 (makemkv.com history, page opened) | Yes | `makemkvcon f ... rawflash` | Proprietary | makemkv.com forum |
| pioneer-optical | Pioneer vendor-command crate\[26\] | 1.5.0 (per dependabot PR)\[24\] | not found | Yes (Rust crate) | via freemkv | not found | github.com/MattJackson/pioneer-optical |
| libcdio-paranoia, Aaru, DiscImageCreator | – | not researched | – | – | – | – | see section 9 |

## 6. Changing in the next 12 months

- **US §1201:** the tenth triennial rulemaking is in progress; the proposed rule was published 2026-10-28. A final rule is expected around October 2027, inferred from the 2021 and 2024 rules both dated 28 October.\[21\]
- **Drive supply:** Pioneer stock is what remains of supply that ended in 2025. HLDS EOL reports (forum) suggest the half-height LG drives are going too.
- **redumper:** releases several builds a week (b777 on 1 Dec to b790 on 25 Dec 2026), including a new "Repair command" (b789/b788 notes).\[11\]\[54\]\[55\] Pin a build in documentation.
- **freemkv-flash:** fast-moving (0.10.x to 0.17.2 between Oct and Nov 2026) and still BETA. Its CLI changed (`flash --force` was removed in 0.11.0).\[48\]
- **QPxTool fork:** active (PRs in Sep 2026). Upstream is abandoned.
- **MakeMKV:** Linux flashing still needs the old 1.17.7 build (forum),\[29\] which could break with OS updates. No announcement was found.

## 7. Common mistakes (including AI assistants')

1. **"Any BW-16D1HT/BH16NS55 can take OmniDrive."** Wrong: old JB7/JBC5 boards are incompatible (Redump wiki).\[9\]
2. **"ASUS drives are made by LG."** Not always: pre-2025 ASUS externals may contain Pioneer units (Redump wiki).\[9\]\[10\]
3. **"Use `/dev/sr0` with redumper."** Wrong: use `/dev/sgN` (redumper README).\[4\]
4. **"Adding the user to `cdrom` is harmless."** Write access to `/dev/sgN` lets that user send most commands, firmware writes included (sg_io notes).\[6\] That is a security decision.
5. **"redumper can't flash OmniDrive / can't cross-flash."** Out of date: the Redump wiki now recommends redumper for OmniDrive on Linux (search extract).\[9\]
6. **"Latest MakeMKV works for Linux flashing."** Forum guides say only 1.17.7 does.\[29\]
7. **"QPxTool scans Blu-ray on any drive."** BD LDC/BIS is Lite-On only (README).\[18\]
8. **"freemkv-flash always backs up."** It asks for consent to continue when a backup is impossible (0.14.1 notes).\[30\]
9. **"Mode page 2Ah tells you what the drive does."** It is a declaration. Test with `redumper drive::test` (README).\[4\]
10. **Trusting a USB enclosure for flashing.** Enclosures can block inquiry and flashing (Redump wiki).\[10\]
11. **Mixing slim LG and ASUS images.** "It will brick your drive" (MakeMKV guide, forum).\[47\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| redumper (GitHub) | GPL-3.0 | Brief, yes | Yes | No into Apache-2.0 (GPL-3.0 code can't be relicensed Apache) | "redumper © Hennadiy Brych, GPL-3.0" + URL |
| OmniDrive (GitHub) | LICENSE.md type not read: not found | Brief, yes (fair use) | Yes | Not until license read | "OmniDrive © 2026 Rib" + URL |
| freemkv-firmware (GitHub) | MIT | Yes | Yes | Yes, keep MIT notice | copyright line from LICENSE + URL |
| speed47/qpxtool (GitHub) | GPL-2.0 | Brief, yes | Yes | No (GPL-2.0 is incompatible with Apache-2.0) | "QPxTool © Gennady Kozlov et al., GPL-2.0" |
| Linux kernel source | GPL-2.0 | Brief, yes | Yes | No | file path + kernel.org |
| sg.danny.cz pages | not found | Brief, yes | Yes | n/a | author Douglas Gilbert + URL |
| LWN.net | © LWN (announcements by authors) | Brief | Yes | n/a | LWN + date |
| Redump wiki / forum | not found (MediaWiki site; license not stated in extract) | Brief | Yes | n/a | "Redump wiki" + page + date |
| MakeMKV forum | not found; treat as all rights reserved | Very brief | Yes | No | "MakeMKV forum, user, date" |
| hitachi-lg.com, Pioneer sites | © maker | Very brief (product names) | Yes | n/a | maker + URL |
| copyright.gov / Federal Register | US government work, generally not copyrighted (17 U.S.C. 105) | Yes | Yes | n/a | agency + citation |
| SVC, AV Watch, Notebookcheck (secondary) | © publisher | Very brief | Yes | n/a | publisher + date |

## 9. Not found, contested, not covered

**Contested:**
- Whether HLDS still manufactures drives: its site lists them, while retailers and forums report EOL.
- Whether redumper can cross-flash: the OmniDrive README extract says it can't, while the Redump wiki has it flashing ASUS-based images onto LG desktop drives.\[7\]\[9\]

**Not found:**
- The BDR-209D C2 claim.
- QPxTool Pioneer plugin wildcard/WRITE BUFFER code.
- Quiet Mode CDB bytes and persistence.
- Which firmware removed the F1 cache read.
- OmniDrive's license type.
- Primary-source quality thresholds.
- Repair guidance.
- USB bridges proven to pass every vendor command.
- The exact years for the OmniDrive v1.0.4, freemkv 0.17.2 and QPxTool pl8 dates (the pages show day and month only).

**Not covered (search budget):**
- Q6: libata/USB resets, trays, Flatpak/Fedora Atomic and containers, VM passthrough.
- Q7: Windows-only tools and Wine.
- Q8: EU law (Software Directive 2009/24/EC, InfoSoc Directive) and US region-code specifics.
- Q9: ranking of learning sites.
- libcdio/cd-paranoia, udev rules, Aaru, DiscImageCreator, MMC/SPC public drafts.

## Sources

1. [BDR-S13U-X Premium Internal 4K Ultra HD Blu-ray Burner](https://usa.pioneer/products/bdr-s13u-x)
2. [Hitachi-LG Data Storage](https://hitachi-lg.com/en/products/data/)
3. [With OEMs LG and Pioneer No Longer Manufacturing Drives - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?style=6&t=40900)
4. <https://raw.githubusercontent.com/superg/redumper/main/README.md>
5. [block/scsi\_ioctl.c - pub/scm/linux/kernel/git/boqun/linux - Git at Google](https://kernel.googlesource.com/pub/scm/linux/kernel/git/boqun/linux/+/458ed666fe14a54dfb6690a1a7f541782d1342c9/block/scsi_ioctl.c)
6. [Linux SG\_IO ioctl in the 2.6 series](https://sg.danny.cz/sg/sg_io.html)
7. [GitHub - RibShark/OmniDrive · GitHub](https://github.com/RibShark/OmniDrive)
8. [Release OmniDrive v1.0.4 · RibShark/OmniDrive · GitHub](https://github.com/RibShark/OmniDrive/releases/tag/v1.0.4)
9. [OmniDrive - wiki.redump.info Wiki](https://wiki.redump.info/index.php?title=OmniDrive)
10. [OmniDrive - wiki.redump.info Wiki](https://wiki.redump.info/OmniDrive)
11. [Release b790 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b790)
12. [GitHub - freemkv/freemkv-firmware](https://github.com/freemkv/freemkv-firmware)
13. [Release freemkv Firmware Utility 0.17.2 · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.17.2)
14. [Release v0.12.1 · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.12.1)
15. [Ultimate UHD Drives Flashing Guide Updated 2026 - Page 86 - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?p=125366)
16. [GitHub - speed47/qpxtool: Enhanced (unofficial) qpxtool version · GitHub](https://github.com/speed47/qpxtool)
17. [exclusive access + abort on LBA rollback by speed47 · Pull Request #79 · speed47/qpxtool · GitHub](https://github.com/speed47/qpxtool/pull/79)
18. [qpxtool/README at master · speed47/qpxtool · GitHub](https://github.com/speed47/qpxtool/blob/master/README)
19. [qpxtool/ChangeLog at master · speed47/qpxtool · GitHub](https://github.com/speed47/qpxtool/blob/master/ChangeLog)
20. [Pioneer BDR-UD04 - Page 2 - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?t=27353&start=15)
21. [Federal Register :: Exemptions To Permit Circumvention of Access Controls on Copyrighted Works](https://www.federalregister.gov/documents/2026/10/28/2026-21939/exemptions-to-permit-circumvention-of-access-controls-on-copyrighted-works)
22. [Final Rule Issued In The U.S. Copyright Office's Ninth Triennial Section 1201 Proceeding - Copyright - United States](https://www.mondaq.com/unitedstates/copyright/1538214/final-rule-issued-in-the-us-copyright-offices-ninth-triennial-section-1201-proceeding)
23. [Optical Disc Drives: CD Compatibility Technical Details - Redump Wiki](http://wiki.redump.org/index.php?title=Optical_Disc_Drives:_CD_Incompatible)
24. [build(deps): bump the all group across 1 directory with 4 updates by dependabot\[bot\] · Pull Request #16 · freemkv/freemkv-unlock · GitHub](https://github.com/freemkv/freemkv-unlock/pull/16)
25. [Release v0.11.1 · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.11.1)
26. [Release pioneer-optical 1.3.1 to QA by MattJackson · Pull Request #37 · MattJackson/pioneer-optical · GitHub](https://github.com/MattJackson/pioneer-optical/pull/37)
27. [qpxtool - Browse Files at SourceForge.net](https://sourceforge.net/projects/qpxtool/files/)
28. [Releases · speed47/qpxtool · GitHub](https://github.com/speed47/qpxtool/releases)
29. [Easy Linux cross-flash guide - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?t=40977)
30. [Release freemkv Flash and Modify 0.14.1 · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.14.1)
31. [redumper/README.md at main · superg/redumper · GitHub](https://github.com/superg/redumper/blob/main/README.md)
32. [github.com-superg-redumper\_-\_2025-07-30\_02-44-44 : superg : Free Download, Borrow, and Streaming : Internet Archive](https://archive.org/details/github.com-superg-redumper_-_2025-07-30_02-44-44)
33. [SG\_IO command filtering via sysfs \[LWN.net\]](https://lwn.net/Articles/771408/)
34. [sg3\_utils-1.48 available \[LWN.net\]](https://lwn.net/Articles/940127/)
35. [Ninth Triennial Section 1201 Proceeding, 2024 Cycle](https://www.copyright.gov/1201/2024/)
36. [OmniDrive firmware released and more eligible drives! - Redump Forum](https://forum.redump.info/viewtopic.php?t=64003)
37. [libfreemkv/TROUBLESHOOTING.md at dev · freemkv/libfreemkv · GitHub](https://github.com/freemkv/libfreemkv/blob/dev/TROUBLESHOOTING.md)
38. [block/scsi\_ioctl.c - pub/scm/linux/kernel/git/horms/renesas-bsp - Git at Google](https://kernel.googlesource.com/pub/scm/linux/kernel/git/horms/renesas-bsp/+/251716a66e2c55b849c1b287f46f0a8dee78da05/block/scsi_ioctl.c)
39. [How to install the LibreDrive patched firmware for BD drive, in linux? - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?f=19&t=22611)
40. [Download Pioneer BDR-XD05 BD/DVD/CD Player Utility 1.0 for Windows XP, Windows Vista, Windows XP 64 bit, Windows Vista 64 bit, Windows 7, Windows 7 64 bit - Softpedia](https://drivers.softpedia.com/get/DVD-BluRay-Media-Players/Pioneer/Pioneer-BDR-XD05-BD-DVD-CD-Player-Utility-10.shtml)
41. [redump.org • Main page](http://redump.org/index.php?title=Dumping_Guides)
42. [LibreDrive Firmware: What It Is and How to Flash It](https://www.videoproc.com/resource/libredrive-firmware.htm)
43. [Release freemkv Flash and Modify 0.13.4 · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.13.4)
44. [Dumping Your Game · mzzvxm/LARecomp Wiki · GitHub](https://github.com/mzzvxm/LARecomp/wiki/Dumping-Your-Game)
45. [100% Firmware Downgrade for ASUS BW-16D1HT and LG BH16NS55 - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?t=17058)
46. [Flashing MT1959 - wiki.redump.info Wiki](https://wiki.redump.info/Flashing_MT1959)
47. [Ultimate UHD Drives Flashing Guide Updated New Pioneer Flashing 2026 - Page 18 - www.makemkv.com](https://forum.makemkv.com/forum/viewtopic.php?t=19634&start=255)
48. [Release 0.11.0 — Flash and Pioneer Recovery · freemkv/freemkv-firmware · GitHub](https://github.com/freemkv/freemkv-firmware/releases/tag/v0.11.0)
49. [BDR-XD08TS](https://pioneer-blurayodd.eu/products/bdr-xd08ts/index.php)
50. [qpxtool/README at master · artkar0/qpxtool · GitHub](https://github.com/artkar0/qpxtool/blob/master/README)
51. [qpxtool 0.7.2-5 AUR package not building / AUR Issues, Discussion & PKGBUILD Requests / Arch Linux Forums](https://bbs.archlinux.org/viewtopic.php?id=238398)
52. [Class-4-Initial-Comments-Jayden-Milne](https://www.copyright.gov/1201/2027/comments/class-4/Class-4-Initial-Comments-Jayden-Milne.pdf)
53. [Debian -- Details of package qpxtool in trixie](https://packages.debian.org/trixie/qpxtool)
54. [Releases · superg/redumper · GitHub](https://github.com/superg/redumper/releases)
55. [Release b777 · superg/redumper · GitHub](https://github.com/superg/redumper/releases/tag/b777)
