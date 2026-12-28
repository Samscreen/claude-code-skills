# Ripping audio CDs and proving it

Read this for copying audio CDs to files on Linux and knowing whether the copy is right: choosing a
ripper, setting the offset, what each check proves, damaged discs, gaps and hidden tracks, and what
to keep.

What the drive itself can do is `optical-drives`'; data tracks and video discs are
`video-and-data-discs`'. Copying rules differ by country, and an ordinary audio CD has no protection
to get past; say so once if it matters.

## Rules

1. **A rip is proved by someone else's disc, not by your drive agreeing with itself.** Two reads can
   share one error (fact `ac-same`). Match AccurateRip or the CUETools database (CTDB).
2. **Set the drive's read offset before the first rip,** and confirm it on a disc in the database. A
   wrong one shifts every track, and nothing reports an error.
3. **Say which check passed, and with how many others.** "Accurate" with no database and number is a
   guess.
4. **No match isn't a bad rip.** The disc may be rare or another pressing. Say "not verified".
5. **Clean the disc before raising retries.** Then try another drive.
6. **Never let a filter touch the archive copy.** De-emphasis and HDCD decoding change the samples.
7. **Keep the log, the CUE sheet and the checksums beside the FLAC files.**
8. **Submit to a database only a rip you're sure of.** A bad entry misleads the next person.

### Choosing a program

| Program | Best for | Watch for |
|---|---|---|
| [cyanrip](https://github.com/cyanreg/cyanrip) | Everyday rips on Linux: FLAC, log, CUE, AccurateRip v1 and v2, tags | The offset defaults to 0; set `-s` every time (fact `ac-offset0`) |
| [whipper](https://github.com/whipper-team/whipper) | An older Linux ripper with careful logs | Newest tag 0.10.0, from 2021 |
| [riprip](https://github.com/Blobfolio/riprip) | Rescuing damaged discs over many passes, with CTDB repair | Needs a drive with C2 (fact `ac-riprip`) |
| [redumper](https://github.com/superg/redumper) | A whole-disc image with subchannels and mixed discs | It doesn't retry unless told (fact `ac-red-retry`) |
| [ctdb-cli](https://github.com/Masterisk-F/ctdb-cli) | Checking and repairing a finished rip against CTDB | Young, built from source |
| Exact Audio Copy, dBpoweramp | Windows; the two that submit to AccurateRip | Closed source; EAC under Wine isn't covered here |

A first rip with cyanrip, for a drive whose offset is +667 samples:

```bash
cyanrip -I
cyanrip -f
cyanrip -s 667 -o flac
```

`-I` shows the disc and rips nothing. `-f` finds the offset, with a disc the database knows in the
drive. Compare it with AccurateRip's list before trusting it.

### What each check proves

| Check | Proves | Doesn't prove |
|---|---|---|
| Two reads agree | The drive is consistent | That it's right: a fault or its cache can repeat (fact `ac-same`) |
| No C2 errors | Nothing, until the drive has reported some on a bad disc | Even a good drive lets some through (fact `ac-c2`) |
| AccurateRip match | The track equals others' at this offset | Anything in the disc's first and last five frames |
| CTDB match | The whole disc equals others', at any offset (fact `ac-ctdb`) | The disc's first and last ten frames; a hidden track before track 1; one track alone |
| `flac -t` | The file is what was encoded (fact `ac-flac`) | That the rip was right |
| A log's checksum | The log wasn't edited by accident | That the log was honest |

- **Count the others.** CTDB's own page treats 2 or more as probably good (fact `ac-conf`). A count
  of 1 may be your own earlier rip.
- **AccurateRip's numbers are weighted sums, not CRCs.** Version 1 misses about 3% of the data, and
  how much better version 2 is has been questioned (fact `ac-ar3`). A v1 or v2 match is strong
  either way, because errors rarely agree across strangers' drives.
- **CTDB ignores the offset, so it can't tell you yours is wrong.** AccurateRip can.

### A damaged disc

Work down the list, and stop at the first verified rip:

1. **Clean it,** from the inside edge straight outward (fact `ac-clean`).
2. **Rip again at another speed, slower first, then faster:** cyanrip's `-S`, where the drive obeys
   it, or the drive's own quiet and performance modes. Keep each track from whichever read verified.
3. **Require agreement:** `-Z 2` repeats a track until its checksums match twice. That's
   consistency, so the database check still decides: see below.
4. **Raise retries with `-r`, in multiples of 5.** libcdio-paranoia tests its limit only on every
   fifth retry (fact `ac-retry5`), so 12 may never stop where you expect.
5. **Try another drive,** of a different make. It often reads what the first couldn't.
6. **Use a program that keeps the good samples between passes:** `riprip`, or `redumper disc
   --retries=100` and then `redumper refine`.
7. **Repair from CTDB,** if the damage is small: at best one patch of half a second, or a second on
   popular discs, and at worst only four scattered sectors. **Try it before hours of re-reads,** on
   a copy. It needs every track (fact `ac-repair`). Avoid a repair against a count of 1 (fact
   `ac-repair1`), and check AccurateRip afterwards.

**Seen once: 24 rips of two damaged tracks, on one disc and one drive.** Twelve were made in each of
the drive's two speed modes, reloading the disc for each set of four, and checked against
AccurateRip:

| Track | Slower mode | Faster mode |
|---|---|---|
| A | 0 of 12 right | 3 of 12 right |
| B | 12 of 12 right | 0 of 12 right |

- **Neither speed was the safe one.** Each mode got right a track the other got wrong.
- **The errors repeated.** The slower mode gave one wrong checksum for track A 6 times in 12.
  Stopping at two that agree would have kept a wrong copy in 8 of 12 tries.
- **A right copy hid in wrong ones.** One mix of track A's slower reads, second by second, matched
  the database. `drive-study` has the script that finds where reads differ.
- **Nothing warned of them.** All 33 wrong reads ended with "no error reported", and cyanrip's
  repair counts looked the same on right and wrong ones.
- **All the damage sat in five separate seconds.** A checksum for each second of audio, not only
  each track, shows where to aim the next read, or whether a CTDB repair could cover it.

**A longer run, same drive and disc, in its faster state only:**

- **Twelve tries misled.** Track A came right in about 6 reads of 10, track B once in over 120.
- **Re-reads cost hours, a repair seconds.** Rips read track B up to 15 more times, 21 minutes each,
  and one of seven found a right copy. CTDB repaired it in under half a minute, to the checksum the
  slower mode reads. When re-reads repeat the same wrong answers, repair or change the mode.
- **C2 showed where, not whether.** Every wrong read that asked for C2 was flagged, but so were 10
  of 11 right ones. Each flag fell in or beside a second known to read wrong.

**Read the log for what was given up.** In cyanrip, `READERR` means samples it couldn't recover were
written as zeroes (fact `ac-readerr`): a short silence in the file. A track with one isn't a
finished rip.

### Gaps, hidden tracks and CD-Text

- **A pregap belongs to the track before it by default,** in cyanrip as in EAC; the gap
  before track 1 is ignored unless asked for (fact `ac-pregap`). `-p 1=track` saves a hidden track
  there as track 0. Try it when track 1 starts later than two seconds in.
- **On Linux, cyanrip may not know where the gaps are.** libcdio's Linux driver has no pregap lookup
  (its code, read 2026-12-26), and without one cyanrip's `-p` does nothing (fact `ac-pregap-none`).
  The audio is all there; the CUE sheet's index marks aren't.
- **`cdrdao read-toc` looks for them by reading the disc.** Leave out `--fast-toc`, which skips
  them.
- **A damaged spot can return the neighbor's position data,** valid checksum included. A change
  proposed to cyanrip describes it (fact `ac-q`). Compare two methods before correcting a gap.
- **"No CD-Text" can mean a failed read.** libcdio gives the same answer for none, a read failure
  and a parse failure (its code, read 2026-12-26). Say "none reported".
- **A disc ID comes from the table of contents,** and MusicBrainz leaves out data tracks (fact
  `ac-mbid`). Different pressings can share one, so check the tags against the sleeve.

### Pre-emphasis, HDCD and data tracks

- **Pre-emphasis:** cyanrip corrects a flagged disc by default, which changes the samples. `-W`
  keeps them as they are (fact `ac-w`). Use it for the archive, note the flag, and correct a
  listening copy.
- **HDCD:** leave `-H` off for the archive. Decode a copy.
- **A mixed disc's data track** comes out as a raw `.bin`, each sector tested against its own
  checksum. The read offset doesn't apply to it.

### What to keep

| Keep | Why |
|---|---|
| FLAC, one file a track | Lossless; it stores a checksum of the audio, which `flac -t` tests |
| The CUE sheet and the disc ID | To rebuild or look up the disc |
| The rip log, unedited | Drive, offset, errors and database counts |
| A checksum list of the folder | To notice later damage |

Make MP3 or other lossy copies from the FLAC, never the reverse. Test the files after moving them:

```bash
flac -t *.flac
```

## Mistakes

- **"Secure mode, so it's bit-perfect."** Secure means repeated reads.
- **"The CRCs differ, so one is bad."** Two pressings differ by offset alone.
- **Ripping a whole shelf before checking the offset once.**
- **A perfect log score read as a perfect rip.** Log scorers grade settings.
- **The cache left out of account.** A second read may come from the drive's memory;
  `cd-paranoia -A` tests how the drive behaves (`optical-drives`).
- **A `--force-split` image from `redumper` called verified.** Its page says it isn't (fact
  `ac-red-split`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Offset | 0, or none in the log, on a drive that has one | `BLOCKER` | Set it and rip again |
| "Verified" with no database | No name and count | `GAP` | Look it up, or say "not verified" |
| Zeroed samples | `READERR` or its like in a log | `GAP` | The damaged-disc list |
| Archive filtered | De-emphasis or HDCD applied | `DRIFT` | Keep the untouched samples |
| Missing log or CUE sheet | Audio files alone | `DRIFT` | Keep them next time; verify now with CTDB |

## Why

### An outside match over repeated reads

- **The reason:** one drive's error repeats, and strangers' drives rarely make the same one.
  **Cost:** a rare disc can't be proved. **Choose differently** for one: two drives of different
  makes that agree is the best left, and say that's what it is.

### Untouched samples in the archive

- **The reason:** a filter can be applied later and never removed. **Cost:** a flagged disc sounds
  bright until it's corrected on playback. **Choose differently** for a listening copy.

### Cleaning and a second drive before more retries

- **The reason:** retries repeat the read that failed, for hours. **Cost:** owning two drives.
  **Choose differently** when a drive is known to read that disc in part.

## Facts

Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ac-same` | Two reads can share an error (vendor) | [dBpoweramp](https://www.dbpoweramp.com/secure-ripper) | "should an error be duplicated in both reads it will pass through undetected" | 2026-12-26 | 2027-12-26 |
| `ac-c2` | C2 misses some (vendor) | [dBpoweramp](https://www.dbpoweramp.com/secure-ripper) | "no matter how good a C2 implementation is on any drive, errors can still sneak through" | 2026-12-26 | 2027-12-26 |
| `ac-ar3` | What the two versions cover | [Hydrogenaudio](https://wiki.hydrogenaudio.org/index.php?title=AccurateRip) | "about 3% of the audio data is not counted in the checksum at all" and "How much improvement the v2 checksum has over the original is suspect" | 2026-12-26 | 2027-12-26 |
| `ac-ctdb` | CTDB's scope | [CUETools](https://cue.tools/wiki/CUETools_Database) | "CTDB is free of the offset problems.", "No verification of the first 10 frames" and "You can't verify or correct one track unless you have all tracks." | 2026-12-26 | 2027-12-26 |
| `ac-conf` | How many others are enough | [CUETools](https://cue.tools/wiki/CUETools_Database) | "confidence of 2/X or higher indicates that the rip in the database is probably undamaged" | 2026-12-26 | 2027-12-26 |
| `ac-repair` | What it can mend | [CUETools](https://cue.tools/wiki/CUETools_Database) | "up to 30-40 sectors (about half a second)" and "4 non-continuous damaged sectors" | 2026-12-26 | 2027-12-26 |
| `ac-repair1` | Not against one other rip | [CTDB plugin](https://cue.tools/wiki/CTDB_EAC_Plugin) | "It is recommended to avoid doing a repair when the CTDB confidence is 1/x." | 2026-12-26 | 2027-12-26 |
| `ac-offset0` | cyanrip's offset default | [README](https://raw.githubusercontent.com/cyanreg/cyanrip/master/README.md) | "Specifies the CD drive offset in samples (same as EAC, default is 0)" | 2026-12-26 | 2027-06-26 |
| `ac-readerr` | What `READERR` means | [README](https://raw.githubusercontent.com/cyanreg/cyanrip/master/README.md) | "indicates that cdparanoia gave up after all retries" | 2026-12-26 | 2027-06-26 |
| `ac-pregap` | Pregap defaults | [README](https://raw.githubusercontent.com/cyanreg/cyanrip/master/README.md) | "track 1 pregap is ignored, while any other track's pregap is merged into the previous track" | 2026-12-26 | 2027-06-26 |
| `ac-pregap-none` | No gap position, no action | [README](https://raw.githubusercontent.com/cyanreg/cyanrip/master/README.md) | "If the pregap offset isn't available for a given track, this argument will do nothing." | 2026-12-26 | 2027-06-26 |
| `ac-w` | `-W` | [README](https://raw.githubusercontent.com/cyanreg/cyanrip/master/README.md) | "preserving audio data as-is" | 2026-12-26 | 2027-06-26 |
| `ac-q` | A neighbor's data, valid checksum (a proposed change, open) | [cyanrip](https://github.com/cyanreg/cyanrip/pull/153) | "some drives silently return the previous sector's frame, with a valid CRC, in place of a damaged one" | 2026-12-26 | 2027-06-26 |
| `ac-retry5` | Limits work in fives | [paranoia.c](https://raw.githubusercontent.com/libcdio/libcdio-paranoia/master/lib/paranoia/paranoia.c) | "if (retry_count % 5 == 0) {" | 2026-12-26 | 2027-12-26 |
| `ac-riprip` | Needs C2 | [README](https://raw.githubusercontent.com/Blobfolio/riprip/master/README.md) | "imposes stricter requirements on optical drives than most CD-ripping software" | 2026-12-26 | 2027-06-26 |
| `ac-red-retry` | No retries by default | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "By default, redumper records errors but performs no sector retries." | 2026-12-26 | 2027-06-26 |
| `ac-red-split` | A forced split proves nothing | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "it should not be treated as a verified dump" | 2026-12-26 | 2027-06-26 |
| `ac-clean` | Cleaning direction | [EAC](https://www.exactaudiocopy.de/extraction-questions/) | "from the inner ring to the outer bound" | 2026-12-26 | 2027-12-26 |
| `ac-mbid` | Data tracks are left out | [MusicBrainz](https://musicbrainz.org/doc/Disc_ID_Calculation) | "Because MusicBrainz doesn't include data tracks in Disc IDs" | 2026-12-26 | 2027-12-26 |
| `ac-flac` | `flac` tests against the stored MD5 | [Manual](https://xiph.org/flac/documentation_tools_flac.html) | "MD5 signature of the decoded audio does not match the stored MD5 signature" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| cyanrip, libcdio, libcdio-paranoia, redumper, ctdb-cli | Options and code, in our words, with short quotes | LGPL, GPL |
| riprip | Its method | WTFPL |
| CUETools wiki, Hydrogenaudio wiki, MusicBrainz | Databases and IDs | Their own |
| dBpoweramp, Exact Audio Copy | Short quotes; both are makers | Their own |
| FLAC | Testing a file | GFDL, BSD |
