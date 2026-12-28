# Studying a drive

Read this to work out an undocumented drive: which commands it takes, what its settings do, and how
to find that out without harming it. It holds the method, what's the same on every drive, which
files are worth having, how risky each step is, and how to find the second of audio that's wrong.

Recording what you learn is `drive-profiles`'. The commands, the ones never to send, and Linux's
permissions are `optical-drives`'; firmware is `drive-firmware`'s. Lines marked **seen once** come
from one full study, of a Pioneer BDR-209D with one damaged audio CD.

## Rules

1. **Search before testing.** Read the owner's old logs, then open source, then the maker's help
   file. Half of what one study "found" was already on file (seen once).
2. **Judge a setting by something outside the drive:** a clock, a checksum database, a clean copy,
   an ear.
3. **Two settings are the same only when they match on the job you care about.** Equal declared
   values aren't a match: two modes declared 40x, and one ripped at a third of the other's speed
   (seen once).
4. **Time for minutes, not seconds.** A drive can start slow and speed up later. Watch it for five
   minutes, or time a whole rip.
5. **Confirm each command in two independent sources** before sending it.
6. **Never go above level 3 below to find something out.**
7. **Write down what you couldn't settle.** You can't prove a drive has no hidden command, and
   scanning for one can ruin it.

### What every drive shares

| Same on every drive that follows the standard | Differs by model | Differs by chip maker |
|---|---|---|
| Identify, `12`; features, `46`; settings pages, `5A`; table of contents, `43`; read, `28` and `BE`; speed request, `BB`; tray, `1B`, and its lock, `1E` | Read offset, cache, whether C2 pointers are right, reach outside the tracks, whether it obeys a speed request | Quiet and speed modes, error scans, raw reads, firmware writing |

The standard is MMC, SCSI's commands for these drives. It leaves room on purpose for makers' own
options (fact `st-room`).

- **No driver is needed.** Linux and Windows each supply one for all of them (fact `st-windriver`).
  A maker's program sends ordinary commands through it, and so can yours.
- **`C0` and up belong to makers** (fact `st-vendor`), and one byte can mean different things: `F1`
  reads the cache on MediaTek chips, reads the settings chip on Plextor, and starts a scan on a BenQ
  DVD-ROM (facts `st-f1-mtk`, `st-f1-plx`, `st-f1-benq`).
- **A standard first byte doesn't make a command standard.** Pioneer's quiet mode rides on `BB`.
- **The same job takes a different command on each make.** To count a disc's errors, QPxTool sends:

| Maker | First byte | Maker | First byte |
|---|---|---|---|
| ASUS | `5A` | NEC, TSST (Samsung) | `F3` |
| BenQ | `F8`, `F9`, `FD` | Pioneer | `3B`, then `3C` (fact `st-pio-scan`) |
| BenQ DVD-ROM | `F1`, `78` | Plextor | `EA`, `F3`, `F5` |
| Lite-On | `DF`, `F3`, `F8` | LG, some | Lite-On's (fact `od-qpx-fork`) |

### The order to work in

Stop as soon as the question is answered.

1. **Search** the owner's records and `drive-profiles`' sources.
2. **Name the unit:** model, firmware and chip. The chip's name can sit in a maker's buffer, in a
   firmware file's name, or in redumper's drive table.
3. **Run the baseline,** `drive_baseline.py`. It's in `drive-profiles`.
4. **Read open source for that chip:** QPxTool, redumper, and projects for one make.
5. **Read the maker's help file.** `7z x` opens an installer, and a `.chm` file inside it, without
   running anything.
6. **Look inside the maker's program only for what's still missing.** Read its license first: many
   forbid it, and the law differs by country. Don't publish bytes known only from there.
7. **Confirm** each command (rule 5), then **test** it (rule 2).
8. **Fill in the profile,** what wasn't tested included.

### Which files to ask for

What each gave when one drive was studied (seen once), most useful first:

| File | It gave | It didn't give |
|---|---|---|
| Old rip logs | The most: they overturned two conclusions | The mode, which few had recorded |
| Open source for the chip | Nearly every command, and the flag that says a feature is missing | Proof that this drive obeys |
| The maker's help file | What each mode promises, which explained what the drive's numbers hid | Commands |
| A damaged CD that AccurateRip knows | The only sight of a setting changing what reads right | A rule for other discs |
| The ripper's record of each rip | Declared speed, time taken, and a checksum for each second | A verdict: it called every wrong read clean |
| The standard, a free draft | Names for every feature and standard command | Makers' own bytes |
| Linux's and udev's source | Which commands need root, and what locks the tray | What a real desktop does |
| The maker's specification sheet | Rated speeds and disc types | How it really performs |
| The maker's settings program | A complete command list, for the most work | Much that open source lacked |
| The firmware package | Its label: the model, the version, and two controllers sold under one name | Settings or features; its contents are scrambled |

**Ask an owner for these, in order:** the model and label; one read-only log; old rip logs; the
settings program's installer, for its help file; a damaged disc. Not a driver. Not the firmware,
unless they want it kept with its SHA-256.

### How risky each step is

| Level | What | Rule |
|---|---|---|
| 0, ask | Identity, features, settings pages | Any time, through `/dev/srN` |
| 1, read | Timed reads, rips | Any time |
| 2, move | Unlock, open or close the tray | Say so first |
| 3, change until power-off | An unsaved mode, a speed request | The owner's yes, a restore, a comparison |
| 4, change that stays | A saved mode | The owner's yes each time, never in a loop |
| 5, can't be undone | Firmware, region, settings chip, erasing | Not part of a study |

**A level 3 script needs all of these:**

- **An allow list of whole commands,** not first bytes. It refuses the rest before the drive sees
  them.
- **The drive to itself,** with every ripping program closed.
- **A restore after success, error, Ctrl+C and a closed terminal,** then a comparison of the whole
  settings page with the start.
- **A retry after "disc changed",** which isn't a refusal, and an unlock before opening the tray.
- **A run against a simulated drive** that refuses, sticks, jams and locks, then one in QEMU.
  Neither has a desktop's udev, so copy its tray lock (fact `od-lock`).
- **Random order, and a disc reload after each change,** since a setting may apply only at the next
  load.
- **One output folder, one file to send back,** with the serial number masked in text and in hex.

**Stop if** a reply makes no sense, a saved value moves unasked, the drive drops off the system, or
it makes a new noise.

### Does it speed up later?

```bash
python3 scripts/drive_baseline.py /dev/sr0 --watch 5
```

Reload the disc, then run it at once. It reads one part of the disc for five minutes and logs the
speed every ten seconds. Run it once for each mode, and compare the whole tables. It changes
nothing.

### Which second is wrong?

Rip one damaged track several times, then compare the files from any ripper:

```bash
python3 scripts/compare_reads.py read1.flac read2.flac read3.flac
```

It lists each second where the reads differ, and how many reads gave each version. It only reads
files. FLAC needs `ffmpeg`; CD-quality WAV doesn't. Add `--want` with the track's known CRC-32, as
in another person's EAC or cyanrip log, and it says which mix of these reads reaches it. An
AccurateRip number is a different sum and never matches.

- **The damage can be tiny.** In 24 rips of each of two tracks, it was one second of one and four of
  the other (seen once).
- **A right copy can hide in wrong ones.** Twelve reads of a track were all wrong, yet each second
  was right in at least one. Of the 16 possible mixes, exactly one matched the database (seen once).
- **Accept a mix only when an outside source confirms the whole track.** The script stops at 5,000
  mixes, for time; each one tried also makes a chance match a little likelier.
- **If no read holds the right second,** no mix can work. Change the mode or the drive.

## Mistakes

Each of these happened in one study:

- **Treating two modes as one** because they declared the same speed (rule 3).
- **"Changing the mode does nothing,"** said before the disc was reloaded.
- **Calling a feature available because its page answered,** or reading `FF` as "off".
- **"The mode decides the speed."** It matched in every trial, and older records still held
  exceptions.
- **Calling a setting permanent because its saved value changed.** Nobody had cut the power.
- **A search that couldn't fail:** an empty pattern matched every file. Give each search one thing
  it must find and one it mustn't.
- **"It's nowhere public," after checking only the main branch.** List every branch first.
- **Sending on a raw log** with the serial in hex, and a username in the archive's headers.
- **Promising an hour for a test that took 92 minutes.** Time the slowest mode first.

What caught them: old records and second sources caught the most, then the real drive, then another
reviewer. Rereading one's own work caught the fewest.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A script that can send anything | It can change a setting, with no allow list or one of first bytes only | `BLOCKER` | List whole commands |
| No way back | No restore on interruption, or none checked | `GAP` | Restore, then compare |
| A command from one source | Bytes with no second source named | `GAP` | Confirm or remove it |
| A setting judged by its own reply | "Works" with no timing or checksum | `GAP` | Test it (rule 2) |
| Seconds of timing | A speed from a short read stated as the drive's | `DRIFT` | Watch it for minutes |

## Why

### Old records first

- **The reason:** they hold more trials than any new test can, made before anyone had a theory.
  **Cost:** an hour's reading, and gaps where a log didn't record the setting. **Choose
  differently** when there are none: start at the baseline.

### A damaged disc, and an outside judge

- **The reason:** every mode reads a clean disc alike, and a drive returns wrong data as readily as
  right. **Cost:** a disc somebody has to find, and hours of rips. **Choose differently** for noise
  or speed alone, where any disc will do.

### Whole commands on the allow list

- **The reason:** one first byte can ask a harmless question or change a setting, depending on the
  bytes after it. **Cost:** a longer list. **Choose differently** for a script that sends only level
  0 and 1 commands, whose first bytes change nothing in any form.

## Facts

What others' sources say. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `st-room` | MMC leaves room for makers | [MMC-6 draft 2g](https://www.13thmonkey.org/documentation/SCSI/mmc6r02g.pdf) | "Provision is made for the addition of special features and functions through the use of vendor-specific options." | 2026-12-26 | 2027-12-26 |
| `st-vendor` | Where makers' commands start | [scsi_proto.h](https://raw.githubusercontent.com/torvalds/linux/v7.0/include/scsi/scsi_proto.h) | "Vendor specific CDBs start here" | 2026-12-26 | 2027-12-26 |
| `st-windriver` | Windows supplies the driver | [Microsoft](https://learn.microsoft.com/windows-hardware/drivers/install/guid-devinterface-cdrom) | "The system-supplied class driver for CD-ROM storage devices" | 2026-12-26 | 2027-12-26 |
| `st-f1-mtk` | `F1` on MediaTek | [redumper](https://raw.githubusercontent.com/superg/redumper/main/scsi/mmc.ixx) | "MEDIATEK_READ_CACHE = 0xF1," | 2026-12-26 | 2027-12-26 |
| `st-f1-plx` | `F1` on Plextor | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/lib/qpxtransport/include/qpx_opcodes.h) | "PLEXTOR_EEPROM_READ" and "0xF1" | 2026-12-26 | 2027-12-26 |
| `st-f1-benq` | `F1` on a BenQ DVD-ROM | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/plugins/benq_dvdrom/qscan_cmd.cpp) | "cmd_scan_init()" and "cmd[0] = 0xF1;" | 2026-12-26 | 2027-12-26 |
| `st-pio-scan` | Its Pioneer scan sends `3B` | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/plugins/pioneer/qscan_cmd.cpp) | "cmd[0] = 0x3B;" | 2026-12-26 | 2027-12-26 |

The other makers' bytes are in the same project, in `plugins/<maker>/qscan_cmd.cpp`, read
2026-12-26.

## Sources

| Source | Used for | License |
|---|---|---|
| QPxTool, redumper, Linux | Command bytes, with short quotes | GPL |
| MMC-6 draft, INCITS T10 | One short quote and feature names | Its own |
| Microsoft Learn | One short quote | CC BY 4.0 |
| One drive's full study, sent in by its owner | The method, the file table, the mistakes and every "seen once" line | Used with permission |
