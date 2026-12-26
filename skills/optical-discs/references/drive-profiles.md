# Drive profiles

Read this to work out what an optical drive really does and record it: a new drive, one
whose reviews disagree, or one nobody has documented. It covers sorting other people's claims from
your own tests, which test settles which question, who already knows what about each maker, and what
to keep.

The commands, the dangerous ones and permissions are `optical-drives`'; ripping is
`audio-cd-ripping`'s; which drive to buy, and flashing, are `drive-firmware`'s.

## Rules

1. **Give every claim one of four statuses,** and never state it without its status:
   - `measured`: a test on this drive showed it.
   - `reported`: someone else says so, the maker and the drive's own declaration included. Not tested here.
   - `wrong here`: reported, but this drive showed otherwise. Keep it, so nobody retries it. Never use it.
   - `unknown`: nobody has settled it. Leave it open and name the test that would.
2. **A profile belongs to one unit:** model, firmware and controller. A twin's results are `reported`.
3. **Measured beats reported, for this drive alone.** One drive's result doesn't make the report false
   for the others.
4. **Write a conflict down with both firmware versions.** Two honest reports can differ because an
   update took an ability away (fact `dp-firmware`).
5. **Record the disc, the runs and the conditions** beside each value. A result with none of them is a
   report, even your own.
6. **"It accepted the command" and "it did it" are two rows.** The first is common; only a read-back
   or a timing gives the second.
7. **Count independent sources.** Ten posts repeating one table are one source.
8. **A blank is `unknown`, never "no".**
9. **Leave out what names a person or a unit:** serial numbers, computer names, times of use.

### Start with a baseline

From this skill's folder, on Linux, with Python 3.11 or later:

```bash
python3 scripts/drive_baseline.py /dev/sr0 --disc
```

It asks everything the drive will declare, times a disc at three places, and writes two new files to
`Downloads/output-drive-baseline`: every raw reply, and a profile with each property, its status and
the tests still open. It changes nothing: its list of commands holds none that write, save, set a
speed or move the tray. It masks the serial number, if the drive names one. Without `--disc` it
needs no disc. It has been run against an emulated drive and simulated ones, not yet a real one, so
compare its first results with `sg_inq` and `sg_get_config`.

### Then the tests, safest first

| Question | Test | Disc | What settles it |
|---|---|---|---|
| Which unit is it? | The baseline; the label for its date and maker | None | Model, firmware and controller written down |
| What does it claim? | The baseline | None | Every line stays `reported` |
| How fast does it read? | The baseline with `--disc`, on two discs of each kind | CD, DVD, Blu-ray | The timed speed, never the declared one |
| What's its read offset? | Look it up, then rip a disc that's in AccurateRip | Popular audio CD | Every track matches (`audio-cd-ripping`) |
| Does it cache audio? | `cd-paranoia -d /dev/sr0 -A` | Clean audio CD | Its verdict |
| Are its C2 pointers right? | Rip a clean copy, then the damaged one, and compare | Two copies, or one marked after the first rip | Wrong samples flagged, right ones not |
| Does it obey a speed request? | Time a read, ask for a slow speed, time it again | Any | The timing changes |
| Does a setting do anything? | *Studying an undocumented drive*, below | Any | Timing or sound changes, after a reload |
| Which speed reads a damaged disc right? | Rip the same bad track several times in each mode, reloading between sets, in mixed order | A damaged disc AccurateRip knows | One mode matches more often, for that disc |
| Does it slow down for films? | Time a film and a data disc of the same kind | Both | A gap on this drive, in the same mode |
| Does it read outside the tracks? | `redumper drive::test`, last: it can hang a drive (fact `od-redumper`) | Mixed-mode CD | Its report |

- **C2 needs its own test.** Three drives gave counts of about 2,000, 800 and 200 for one track of one
  damaged disc (fact `dp-c2-counts`), and a drive can report support it lacks (fact `dp-c2-claims`).
  redumper can compare a damaged disc with a clean dump, and find pointers that arrive shifted (fact
  `dp-c2-shift`).
- **Rule out the path before blaming the drive.** One drive "stuck at 2x" was held back by how a
  virtual machine passed its USB port through (fact `dp-path`). Two unlike drives misbehaving the
  same way on one computer also points to the computer.
- **Repeat across discs before calling a slowdown the drive's.** Owners of one model reported film
  discs from one distributor stuck near 2x, and others at 8x to 12x (fact `dp-distributor`).

### Who already knows what

| Source | Good for | Weak point |
|---|---|---|
| AccurateRip's offset list | The read offset, with how many people agree | By model, not firmware; model names vary by adapter |
| `redumper --list-all-drives` | Offset, C2, sector order and lead-in reach, by exact firmware | Many rows are one person's test |
| Redump's wiki | Drives accepted for archival dumps, and the firmware each needs (fact `dp-redump`) | Judges archival use, not ordinary ripping |
| [A tester's table](https://wiki.redump.info/User:Morlit/Drive_Testing) on that wiki | About 80 drives by chip, firmware and quirk: a good model for your own | A few testers |
| QPxTool's `SupportedDevices` and `cdvdcontrol` | Which maker commands exist, as source code | Older drives, mostly |
| dBpoweramp's yearly accuracy list | Drives compared by share of bad tracks | Supposes all owners' discs are equally damaged (fact `dp-accuracy`) |
| EAC's user database | Old drives | Says itself that nothing is verified (fact `dp-eac`) |
| MakeMKV and ripping forums | Blu-ray speed, firmware, failures | Single stories; the firmware is often missing |
| The maker's sheet | Media types and rated speeds | Rated best, not typical |

### What open software can set, by maker

QPxTool's `cdvdcontrol` covers these. **It saves to the drive unless told not to:** Pioneer's options
need `--pio-nosave`, and Plextor's Silent Mode `--sm-nosave` (fact `dp-saves`).

| Maker | What it reaches | Notes |
|---|---|---|
| Plextor | Silent Mode with speed caps, GigaRec, PoweRec, VariRec, SecuRec, SpeedRead, hidden sessions | The most settings of any. `--destruct` erases the disc |
| Pioneer | Quiet, performance or standard mode; a speed limit | `optical-drives` has the bytes and what they did on one drive |
| Yamaha | Its audio-quality writing mode and disc drawing | CD writers |
| Lite-On, BenQ, NEC, TSST, ASUS | Quality scans on listed models | Few or no settings |
| LG (Hitachi-LG) | Scans on some, with a maintained fork's test mode | No open setting found for "Silent Play" |

- **Check the list before sending anything:** a rebadged drive answers to its real maker's commands,
  and `drive-firmware` says how to tell.
- **For Blu-ray speed,** MakeMKV has a speed setting of its own; its author nearly killed a drive
  while trying settings (fact `dp-makemkv`). Treat it as a setting to test, not a default.

### Studying an undocumented drive

1. **Search what's already known:** your own records, then the sources above.
2. **Collect every read-only answer in one run,** as a baseline to compare with.
3. **Open the maker's utility only for what's still missing,** and read its license first: many
   forbid taking it apart, and the law differs by country. Its help file is free to read.
4. **Confirm each command in two independent sources** before it's sent.
5. **Script it with an allow list:** each test names the exact bytes it may send, and all else is
   refused. Open the drive exclusively, and restore after an error, Ctrl+C or a closed terminal.
6. **Try the script on a simulated drive, then in QEMU with an emulated one,** and copy what the real
   system does, such as udev's tray lock.
7. **Change one thing at a time in random order,** repeat it, and compare with old records before
   believing either.
8. **Fill in the profile,** what wasn't tested included.

### A finished example

[`profile-pioneer-bdr-209d-1.51.tsv`](../assets/profile-pioneer-bdr-209d-1.51.tsv) is one BDR-209D's
profile, in the form the script writes. It shows each status at work:

| Claim | Status | Why |
|---|---|---|
| Read offset +667 | `measured` | A rip matched AccurateRip, which agrees |
| Blu-ray reads stick near 2x | `reported` | Several owners say so; no Blu-ray was tested |
| "Detected cache 0"; "NO C2 support" | `wrong here` | A cache was measured, and pointers came back (fact `dp-wrong`) |
| A saved mode survives a power cut | `unknown` | Nobody cut the power after a save |

Use it for another BDR-209D as reports to test, not answers. Name a new profile
`profile-<maker>-<model>-<firmware>.tsv`, and start a new one after a firmware change.

## Mistakes

- **Copying a forum's settings into a profile as facts.** They're `reported`, with a link.
- **Deleting a claim that proved wrong.** The next search finds it again. Mark it `wrong here`.
- **Calling a claim false because one drive disagrees.** Compare firmware and controller first.
- **Reading "supported" in a program's technical details as a test.** That's the drive's own word.
- **Filling an empty cell with the family's usual value,** a common error of AI assistants.
- **Judging a drive by one bad disc,** or its speed by the declared number.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A claim with no status | A drive property stated flatly in a guide, or set in code | `GAP` | Give it a status and a source |
| A `wrong here` claim in use | A program's setting that the profile refutes | `BLOCKER` | Take it out |
| A profile with no firmware | A model name alone | `GAP` | Name the unit (rule 2) |
| Stale profile | Firmware updated since | `DRIFT` | Start a new one |
| Private detail | A serial or computer name in a shared profile | `GAP` | Mask it (rule 9) |

## Why

### Four statuses, not true or false

- **The reason:** most of what's written about a drive is true of some other unit, and a flat list
  hides which lines were ever tested. Keeping the refuted ones stops the same dead end being tried
  twice. **Cost:** a longer file, mostly `unknown` at first. **Choose differently** for one rip of one
  disc: the offset and a checksum match are enough.

### Read-only first, the risky probe last

- **The reason:** a baseline is the only proof that a later change did something, and the only way
  back. **Cost:** a few minutes. **Choose differently** never, before a setting or a flash.

### One profile for each firmware

- **The reason:** a later firmware can add or remove an ability (fact `dp-firmware`). **Cost:** testing again after an
  update. **Choose differently** by copying old rows over as `reported`.

## Facts

What others' sources say. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dp-firmware` | Later firmware took an ability away | [Redump wiki](https://wiki.redump.info/Optical_Disc_Drives:_CD_Compatibility_Technical_Details) | "had the 0xF1 opcode removed in later firmware versions" | 2026-12-26 | 2027-12-26 |
| `dp-c2-counts` | Drives count C2 differently | [dBpoweramp forum](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/17572-judging-c2-implementation) | "vastly differing counts of c2 flags per track on the same heavily damaged disc" | 2026-12-26 | 2027-12-26 |
| `dp-c2-claims` | Declared C2 can be absent | [dBpoweramp forum](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/36430-ripper-drive-configuration-issues) | "There are many occasions where a drive reports it supports c2, but it does not." | 2026-12-26 | 2027-12-26 |
| `dp-c2-shift` | redumper tests C2 against a clean dump | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "Some drives report C2 error pointers shifted against the data they belong to." | 2026-12-26 | 2027-06-26 |
| `dp-path` | A slow drive that wasn't | [MakeMKV forum](https://forum.makemkv.com/forum/viewtopic.php?t=24455) | "Seems the OWC enclosure doesn't like being passed through directly" | 2026-12-26 | 2027-12-26 |
| `dp-distributor` | 2x on one distributor's discs | [MakeMKV forum](https://forum.makemkv.com/forum/viewtopic.php?t=7658) | "Only with Fox Distributed Discs do I run into being limited to 2X ripping." | 2026-12-26 | 2027-12-26 |
| `dp-redump` | Archival drives need set firmware | [Redump wiki](https://wiki.redump.info/Optical_Disc_Drive_Compatibility:_CD) | "You must update the drives below to their Required Firmware version" | 2026-12-26 | 2027-06-26 |
| `dp-accuracy` | What the ranking supposes | [2026 list](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/337997-cd-drive-accuracy-2026) | "on the basis that people who have a drive would have the same number of damaged disks as everyone else, on average" | 2026-12-26 | 2027-04-26 |
| `dp-eac` | Unverified by its own account | [EAC database](https://roozster.info/eac/21.html) | "sent in by users and not verified by us" | 2026-12-26 | 2027-12-26 |
| `dp-saves` | `cdvdcontrol` saves by default | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/console/cdvdcontrol/cdvdcontrol.cpp) | "int silent_save = 1;" and "don't save settings to drive (changes will be lost after reboot)" and "don't save Silent Mode settings" | 2026-12-26 | 2027-06-26 |
| `dp-makemkv` | Its speed setting carries a risk | [MakeMKV forum](https://forum.makemkv.com/forum/viewtopic.php?t=22683) | "I nearly killed on of my drives experimenting with different settings" | 2026-12-26 | 2027-12-26 |
| `dp-wrong` | The two claims one drive refuted | [dBpoweramp forum](https://forum.dbpoweramp.com/forum/dbpoweramp/cd-ripper/36430-ripper-drive-configuration-issues) | "Detected cache 0" and "Product Spec Sheet says NO C2 support!" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| redumper, QPxTool | Their drive lists, tests and options, in our words, with short quotes | GPL |
| dBpoweramp, MakeMKV and ImgBurn forums, Redump's wiki, EAC's database, AccurateRip | Short quotes and links, as reports | Their own |
| One drive's tests, sent in by its user | The example profile | Used with permission |
