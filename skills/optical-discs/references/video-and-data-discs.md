# DVD, Blu-ray and data discs

Read this for data discs and video discs on Linux: saving one to a file, rescuing a damaged one,
writing and checking a new one, how long discs last, and what copy protection and the law change.

Audio CDs are `audio-cd-ripping`'s, the drive itself is `optical-drives`', and other backups are
`operations`'. This isn't legal advice: the law below is a summary with its source, for four places.

## Rules

1. **Copy the whole disc to an image first,** then work from the image. A failing disc may not get
   a second read.
2. **Keep the map file with the image.** It says which sectors are missing. An image without it
   looks complete.
3. **Clean the disc before retrying it,** in straight lines from the center out, never around
   (fact `vd-clean`).
4. **Ask whether the disc is protected before promising a copy.** Most films are; most home and data
   discs aren't.
5. **Say what the law is where the person lives,** once, and let them decide. Don't guess that a
   personal copy is allowed (fact `vd-us`).
6. **Check a new disc by reading it back,** in a second drive if there is one, before the source is
   deleted.
7. **A disc is one copy, not a backup.** Keep three copies on two kinds of media, one of them
   somewhere else (fact `vd-three`).
8. **Write a checksum list onto the disc and keep one off it.**

### Saving a disc to a file

`ddrescue` is the default, for a good disc too. `dd` can lose the last record of some recordable
CDs, or make a file larger than the disc (fact `vd-dd`). The manual's own two passes:

```bash
ddrescue -n -b2048 /dev/sr0 disc.iso disc.map
ddrescue -d -r1 -b2048 /dev/sr0 disc.iso disc.map
```

The first takes what reads easily. The second goes back for the rest, once, bypassing the kernel's
cache. When the bad-sector size reaches zero, the image is complete.

- **A second drive or a second copy of the disc is the best next step,** with the same image and map
  file: one drive may read a sector another can't (fact `vd-second`).
- **More retries are the last step.** Raise `-r`, and lower the speed with `eject -x 4 /dev/sr0`.
- **Version 1.30 changed `-N`** from `--no-trim` to `--no-sweep` (fact `vd-n`), so old recipes that use
  it do something else now. Spell the long name.
- **For a CD-ROM, `dvdisaster` can read raw sectors, which `ddrescue` can't** (fact `vd-raw`).
- **Compare sizes.** `isoinfo -d -i disc.iso` prints the volume size in blocks: times 2,048, it
  shouldn't be larger than the file. A little padding after it is normal.
- **Mount it to look inside:** `sudo mount -o loop,ro disc.iso /mnt`. A video DVD holds `VIDEO_TS`, and a
  Blu-ray `BDMV`.

**A protected DVD can look damaged:** until a player unlocks it, the drive refuses its scrambled
sectors, `ddrescue` marks them bad, and `dmesg` says "Read of scrambled sector without authentication".

### Video discs: what each program does

| Program | What it does | What it doesn't |
|---|---|---|
| FFmpeg's `dvdvideo` input | Reads titles and chapters of an unprotected DVD, image or folder | Any decryption (fact `vd-ff`) |
| [HandBrake](https://handbrake.fr/) | Shrinks video to a new file, with loss | Defeat copy protection (fact `vd-hb`) |
| [MakeMKV](https://www.makemkv.com/) | Puts titles into MKV without re-encoding, protected discs included | Stay free for Blu-ray after a 30-day trial (fact `vd-mkv`); its core is closed |
| A media server | Jellyfin plays `VIDEO_TS` and `BDMV` folders | Support disc images: "should work" only (fact `vd-jelly`) |

For an unprotected DVD, such as home video, keep the original streams:

```bash
ffmpeg -f dvdvideo -title 1 -i disc.iso -map 0 -c copy title1.mkv
```

- **FFmpeg warns that some drives return random data for a bad sector without an error** (fact
  `vd-ff-bad`), so make the image with `ddrescue` first and give FFmpeg that.
- **Ultra HD Blu-ray needs a drive that supports what MakeMKV calls LibreDrive** (fact `vd-uhd`). On many
  models that means other firmware: `drive-firmware` first.
- **Keep the image or folder if quality matters.** A re-encode can't be undone.

### What the law says

| Place | A copy of a protected disc you own |
|---|---|
| United States | Getting past the protection is itself forbidden (fact `vd-us`), whatever the copy is for. The exemptions cover named uses, such as a library replacing a damaged disc (fact `vd-us-lib`). None covers a person's own copy, and one for "space-shifting" was turned down in 2018 (fact `vd-us-no`) |
| United Kingdom | The 2014 right to make personal copies was struck down in 2015 (fact `vd-uk`) |
| Canada | Private copies are allowed only if no protection was got past, by section 29.22 of its Copyright Act (read 2026-12-26) |
| Elsewhere | Not covered here. Look it up |

The US exemptions are being renewed for October 2027 to October 2030, and since December 2026 the
Register of Copyrights, not the Librarian of Congress, adopts them (fact `vd-us-new`). Discs you made,
and discs sold without protection, raise no such question, though copyright still limits sharing.

### Writing a disc

Build the image, then write it:

```bash
xorriso -for_backup -outdev backup.iso -map ~/records /records -commit
growisofs -dry-run -dvd-compat -Z /dev/sr0=backup.iso
growisofs -dvd-compat -Z /dev/sr0=backup.iso
```

- **`-Z` replaces what a rewritable disc holds,** after a five-second warning that it "already carries
  isofs". Check which disc is in first; the dry run writes nothing.
- **`-for_backup` records a checksum for every file,** with links and permissions (fact `vd-xb`), so the
  disc can be checked later with no other list.
- **`growisofs` refuses to run under `sudo`** (fact `vd-grow`). Run it as a user who can open the drive.
- **Blu-ray often writes at about half its rated speed,** because the drive checks as it goes (fact
  `vd-half`). That's worth keeping for records.
- **Slower than the maximum is kinder.** The Canadian Conservation Institute suggests 4x to 12x for a
  52x CD-R, 4x to 8x for a 16x DVD, and 4x for Blu-ray rated above 6x (its Notes 19/1).
- **Room for repair data:** `dvdisaster` adds error correction to an image before it's written. RS03
  resists damage to the repair data itself; an RS01 file must be kept on other media (fact `vd-ecc`).
  The maintained fork promises to stay compatible with older discs.

### Checking a disc, new or old

```bash
xorriso -indev /dev/sr0 -check_media --
xorriso -md5 on -indev /dev/sr0 -check_md5_r sorry / --
```

The first reads every block and reports slow or unreadable areas. The second compares each file with
the checksum recorded in it. **Keep `-md5 on` first:** without it nothing is compared, and the command
still succeeds, even on a damaged image (tested, xorriso 1.5.6). A disc without recorded checksums gets `sha256sum -c` against your own list.

**Test a sample of stored discs every few years,** and copy a batch when one reads slowly or shows
errors.

### How long discs last

Average figures from the Canadian Conservation Institute's Notes 19/1 (read 2026-12-26), for good
storage:

| Disc | Years |
|---|---|
| CD-R, phthalocyanine dye and gold layer | Over 100 |
| DVD-R, gold layer | 50 to 100 |
| DVD+R, silver layer | 20 to 50 |
| DVD-R, silver layer; pressed DVD or Blu-ray | 10 to 20 |
| BD-R; double-layer DVD+R | 5 to 10 |

- **These come from accelerated aging, which isn't a predictive test** (fact `vd-aging`). Use them to rank
  discs, not to set a date.
- **A Library of Congress study also puts CD-R above DVD for archives** (fact `vd-cdr`).
- **M-DISC's thousand years is contested.** A French laboratory got under 250 hours from three
  discs, no better than ordinary ones (fact `vd-lne`); a US Navy test, passed on by a seller, found no
  damage. Treat it as a DVD-R.
- **Store discs upright, cool, dry and dark; write on them with a soft marker without solvent, and
  never stick on a label** (fact `vd-care`).

## Mistakes

- **`dd` run again and again over a failing disc.** It starts over each time and records nothing.
- **An image called good because `ddrescue` ended.** Read the bad-sector size.
- **"It's legal, I own the disc."** Not for a protected disc in the US or the UK.
- **HandBrake described as a program that opens protected discs.**
- **A disc verified only in the drive that wrote it.**
- **NIST SP 800-88's old table for destroying discs.** Revision 2 dropped it in September 2025.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| The only copy on a disc | Source deleted, no second copy | `BLOCKER` | Copy it now (rule 7) |
| An image with no map file | No record of missing sectors | `GAP` | Read again with a map |
| Discs never checked | No checksum list or test date | `GAP` | Check, and set a date |
| Copy instructions | No word on protection or the law | `GAP` | Rules 4 and 5 |

## Why

### An image first

- **The reason:** each read of a failing disc may be its last, and an image can be read forever.
  **Cost:** disk space. **Choose differently** for one file off a healthy disc.

### Law stated once, then left to the person

- **The reason:** guides often call a personal copy legal, and in these countries that's wrong for
  protected discs. **Cost:** one sentence. **Choose differently** never; but don't repeat it.

### Checksums on the disc

- **The reason:** a drive can hand back wrong data without an error, and only a checksum shows it.
  **Cost:** a slower write. **Choose differently** for a disc that carries files once.

## Facts

Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `vd-dd` | What `dd` gets wrong | [ddrescue manual](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html) | "prevents the whole last record from being copied by dd, potentially losing data" | 2026-12-26 | 2027-12-26 |
| `vd-second` | Another drive may read it | [ddrescue manual](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html) | "one drive may fail to read a particular sector, but another drive might be able to squeeze the data out" | 2026-12-26 | 2027-12-26 |
| `vd-raw` | Raw CD sectors | [ddrescue manual](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html) | "dvdisaster can read and analyze raw CD sectors, which ddrescue can't" | 2026-12-26 | 2027-12-26 |
| `vd-n` | 1.30 gave `-N` a new meaning | [Announcement](https://www.mail-archive.com/info-gnu%40gnu.org/msg03482.html) | "The short name '-N' has been reassigned from option '--no-trim' to option '--no-sweep'." | 2026-12-26 | 2027-12-26 |
| `vd-ff` | FFmpeg won't decrypt | [FFmpeg](https://ffmpeg.org/ffmpeg-formats.html) | "This demuxer does NOT have decryption code of any kind." | 2026-12-26 | 2027-12-26 |
| `vd-ff-bad` | Silent bad reads | [FFmpeg](https://ffmpeg.org/ffmpeg-formats.html) | "silently fail on reading bad sectors from the disc, returning random bits instead" | 2026-12-26 | 2027-12-26 |
| `vd-hb` | HandBrake and protection | [HandBrake](https://handbrake.fr/docs/en/latest/technical/source-formats.html) | "HandBrake does not defeat or circumvent copy protection of any kind." | 2026-12-26 | 2027-12-26 |
| `vd-mkv` | DVDs free, Blu-ray after a trial isn't | [MakeMKV](https://www.makemkv.com/buy/) | "Converting Blu-ray discs is shareware functionality." | 2026-12-26 | 2027-06-26 |
| `vd-uhd` | Ultra HD needs a LibreDrive drive (its maker) | [MakeMKV forum](https://forum.makemkv.com/forum/viewtopic.php?t=18856) | "LibreDrive compatible drive is required to read UHD discs." | 2026-12-26 | 2027-06-26 |
| `vd-jelly` | Folders over images | [Jellyfin](https://jellyfin.org/docs/general/server/media/movies/) | ".iso files and other disc image formats should work, but are not supported." | 2026-12-26 | 2027-06-26 |
| `vd-us` | US law on protection | [17 U.S.C. 1201](https://www.law.cornell.edu/uscode/text/17/1201) | "No person shall circumvent a technological measure that effectively controls access to a work protected under this title." | 2026-12-26 | 2027-12-26 |
| `vd-us-lib` | The replacement-copy exemption | [37 CFR 201.40](https://www.copyright.gov/title37/201/37cfr201-40.html) | "The DVD or Blu-ray disc is damaged or deteriorating" | 2026-12-26 | 2027-10-26 |
| `vd-us-no` | Space-shifting refused | [2018 recommendation](https://cdn.loc.gov/copyright/1201/2018/2018_Section_1201_Acting_Registers_Recommendation.pdf) | "no court has held that space-shifting constitutes fair use." | 2026-12-26 | 2027-10-26 |
| `vd-us-new` | The tenth review | [Copyright Office](https://www.copyright.gov/1201/2027/) | "removing the Librarian of Congress from the triennial rulemaking process" | 2026-12-26 | 2027-10-26 |
| `vd-uk` | The UK's personal copy right, quashed | [Judgment](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2015/2041) | "It is clear that I should quash the Regulations" | 2026-12-26 | 2027-12-26 |
| `vd-xb` | `-for_backup` | [xorriso](https://www.gnu.org/software/xorriso/man_1_xorriso.html) | "-hardlinks on -acl on -xattr any -md5 on" | 2026-12-26 | 2027-12-26 |
| `vd-grow` | No `sudo` | [growisofs](https://manpages.debian.org/bookworm/growisofs/growisofs.1.en.html) | "If executed under sudo(8) growisofs refuses to start." | 2026-12-26 | 2027-12-26 |
| `vd-half` | Half speed on Blu-ray | [growisofs](https://manpages.debian.org/bookworm/growisofs/growisofs.1.en.html) | "commonly performed at ~1/2 of advertised speed, because of defect management being in effect" | 2026-12-26 | 2027-12-26 |
| `vd-ecc` | RS01 goes on other media | [dvdisaster fork](https://raw.githubusercontent.com/speed47/dvdisaster/master/README.md) | "must be stored on another media than the one we're protecting" and "This version will never break compatibility with upstream versions" | 2026-12-26 | 2027-06-26 |
| `vd-clean` | Listed under "do not" | [NIST SP 500-252](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-252.pdf) | "Clean by wiping in a direction going around the disc." | 2026-12-26 | 2027-12-26 |
| `vd-care` | Storage and marking | [NIST SP 500-252](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-252.pdf) | "Use a non-solvent-based felt-tip permanent marker" and "Store discs upright (book style)" | 2026-12-26 | 2027-12-26 |
| `vd-aging` | What the tests can't say | [Wade and Youket](https://resources.culturalheritage.org/wp-content/uploads/sites/15/2016/07/Vol-1_Ch-13_Wade_Youket.pdf) | "accelerated aging is not a predictive test method" | 2026-12-26 | 2027-12-26 |
| `vd-lne` | M-DISC in a harsh test, 2012 | [LNE](https://www.lne.fr/sites/default/files/inline-files/syylex-glass-dvd-accelerated-aging-report.pdf) | Checked by hand, 2026-12-26: “The measured lifetime of the DVD+R M-DISC is less than 250 hours.” | 2026-12-26 | 2027-12-26 |
| `vd-cdr` | CD-R over DVD | [Wade and Youket](https://resources.culturalheritage.org/wp-content/uploads/sites/15/2016/07/Vol-1_Ch-13_Wade_Youket.pdf) | "recordable CDs are likely better and more stable than DVDs for archival purposes" | 2026-12-26 | 2027-12-26 |
| `vd-three` | Three copies, two media | [CCI Notes 19/1](https://www.canada.ca/en/conservation-institute/services/conservation-preservation-publications/canadian-conservation-institute-notes/longevity-recordable-cds-dvds.html) | "three copies of the information should be created on at least two different types of storage media and one of the copies should be stored off-site" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| GNU ddrescue and xorriso, growisofs, dvdisaster | Commands and cautions | GFDL, GPL |
| FFmpeg, HandBrake, Jellyfin | What each supports | GPL, LGPL, CC BY-SA |
| US, UK and Canadian law and court pages | Short quotes | Public domain, Open Government and Crown terms |
| NIST SP 500-252 | Care of discs | Public domain |
| Canadian Conservation Institute, Wade and Youket, LNE | Lifetimes, in our words | Their own |
| MakeMKV | Short quotes | Its own |
