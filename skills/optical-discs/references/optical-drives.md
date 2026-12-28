# Optical drives

Read this for CD, DVD and Blu-ray drives as hardware, chiefly from Linux: finding out what a
drive is and does, its speed, noise and other settings, which commands need root, replacing a
Windows-only utility, and scanning disc quality.

Testing a drive and recording what it does is `drive-profiles`'. Buying a drive, USB adapters and
firmware are `drive-firmware`'s; audio CDs are `audio-cd-ripping`'s, and other discs
`video-and-data-discs`'. The host itself is `operations`' `linux`; unattended runs on a device are
`testing`'s `acceptance-runs`. Lines marked **seen once** come from tests on a single Pioneer
BDR-209D, firmware 1.51: a lead to test, not a fact about your drive.

## Rules

1. **Name the exact unit first:** model, firmware, chip, and the date on its label. Two drives
   sold under one name can hold different chips, and a finding holds only for the unit it came from.
2. **What a drive declares isn't what it does.** Test each ability with a disc.
3. **An answer isn't support.** Look for the flag that says the feature exists. `FF` often means
   "not reported", not "off".
4. **Read everything first, then change one setting, unsaved, and read it back.** Put it back at
   the end, and prove it by comparing the whole settings page.
5. **Reload the disc before judging a setting.** Some may apply only when a disc loads.
6. **Don't save a setting to the drive unless its owner decides to.** Saving writes permanent
   memory.
7. **Never send a command whose bytes you can't account for in two sources,** and never scan
   opcodes to see what answers (fact `od-sg-raw`).
8. **Firmware is the last resort,** for a named need, on a drive its owner can afford to lose. Read
   `drive-firmware` before any flash.
9. **Mask the serial number before sharing a log.** Standard tools print it (fact `od-serial`). It
   also hides in hex, in feature `0108` of a saved GET CONFIGURATION reply, so search both forms.
10. **Keep scripts and logs in one folder,** `Downloads/output-<what it tests>`.

### Never send these

| Bytes | What they do |
|---|---|
| `3B`, WRITE BUFFER | How firmware is written, and how some makers store settings |
| `A3`, SEND KEY, key format 6 | Uses up a DVD region change; most drives allow five, ever (fact `od-region`) |
| `04`, `A1`, `2A`, `2E`, `AA`, `53`, `54`, `5B` | Format, erase or write a disc |

Linux won't stop the second: `A3` shares a number with a harmless command, so any user who can
open the drive may send it (fact `od-kernel`). Through `/dev/sgN` it stops none of them.

### Who may send what on Linux

**It depends on which device file the program opens.** Through `/dev/srN`, the kernel decides by the
first byte alone (fact `od-kernel`):

| Needs | Commands |
|---|---|
| The device open for reading | `12`, `1B` (the tray too), `3C`, `43`, `46`, `5A`, `A3`, `A4`, `AC`, `BE` |
| The device open for writing | `1E`, `55`, `B6`, `BB`, and every disc-writing command |
| Real root | Everything else, `3B` and `BD` among them |

**`/dev/sgN` opened for writing has no such filter:** any command goes through, `3B` included, with
no root (fact `df-sg`). A desktop gives the logged-in user that access (fact `df-uaccess`), so treat
it as the power to rewrite firmware. Prefer `/dev/srN` for anything that only reads.

Root inside a rootless container isn't real root: the check is against the host's own user namespace
(fact `od-root`). An "operation not permitted" on `/dev/srN` there means run it on the host.

udev locks the tray each time a disc loads, so its button raises an event (fact `od-lock`). A raw
eject then fails with sense `5/53/02`: use `eject`, or send `1E 00 00 00 00 00` first.

**A program's own lock doesn't stop a hand on the button.** The press goes to udev, which unlocks
the drive and opens it (fact `od-eject`). A read under way then fails with sense `2/3A/02`, no disc
and the tray open (**seen once**). Stop at the first one: retrying can't help, and what was read
since the last finished track isn't a copy.

### Reading a drive

The first three change nothing. The last asks for full speed, and at times 1x, which can hold until
the disc comes out: run it last, then reload. They need `sg3_utils` and libcdio's `cd-paranoia`:

```bash
sg_inq /dev/sr0
sg_get_config /dev/sr0
sg_modes --all --control=0 /dev/sr0
cd-paranoia -d /dev/sr0 -A
```

They give the model and firmware; its features; its mode pages, where `--control=1` shows which
bits it says can change; and, with an audio CD in, how it caches and reads (fact `od-paranoia`).
`redumper drive::test --drive=/dev/sgN` goes further. Its vendor probes can hang a drive until it's
power-cycled, so run it last (fact `od-redumper`).

- **C2 pointers have two declarations,** feature `001E` and mode page `2A`, and they can disagree
  (seen once, on a drive that did return pointers). Ask for them and see. Clean C2 proves nothing
  until a damaged disc shows errors.
- **The read offset belongs to the model.** Look it up (fact `od-offset`), then confirm on a disc.
- **`/proc/sys/dev/cdrom/info` is a snapshot** from when Linux found the drive (fact `od-proc`).

### Speed and noise

- **A speed request is only a request.** One drive took requests for 1x, 4x, 24x, 40x and 48x, and
  read the same track in 97 to 101 seconds each time, as it did with none.
- **Time a read; don't quote the declared speed.** A drive read at 8.6x while declaring 40x, and at
  13.0x while declaring 14x, from the same spot on the disc (seen once).
- **Equal declared speeds can hide different behavior.** Two quiet modes both declared 40x. One
  ripped at about 2x, and older rips that declared 40x ran at 6x to 8x (seen once). Time a whole
  rip.
- **Slower can be better for a damaged disc** (fact `od-slow`), but not always: on one disc each
  speed mode read a track the other got wrong (`audio-cd-ripping`). Compare checksums, not speeds.

**Pioneer's Quiet Mode, from Linux.** QPxTool publishes both commands (fact `od-qpx-code`), and
one drive took both, the second sent by a script:

```bash
sg_raw -r 256 /dev/sr0 3C 01 F4 00 00 00 00 01 00 00
sg_raw /dev/sr0 BB 04 FF FF 00 00 00 00 00 00 81 00
```

The first reads the settings page: byte 2 is the mode now, byte 3 the saved one, and byte 9 is
whether PureRead exists. The second sets a mode without saving: the `81` is `80` plus the mode, 0
standard, 1 performance, 2 quiet, 3 persistent quiet. Adding `40` changes the saved value too;
whether that outlasts a power cut wasn't tested. **Keep the two `FF` bytes:** QPxTool sends `00 00`
there to turn a speed limit on. `pioneer-optical` sends `BB 00 FF FF FF FF` instead, with the same
mode byte (fact `od-f4`). The trials below set the mode with another form of the command.

Seen once, on one disc:

| Mode when the disc loaded | Loads | Declared after loading | Read, outer edge |
|---|---|---|---|
| Quiet | 5 | 40x every time | 8.6x |
| Persistent quiet | 6 | 40x every time | 8.6x, yet whole rips ran at 2.0x to 2.3x |
| Performance | 6 | 14x every time | 13.0x, and whole rips at 2.9x to 3.2x |
| Standard | 3 | 14x every time | 13.0x |

During later rips the declared speed fell as low as 16.4x in quiet modes and 5.7x in performance.
Thirteen loads were timed at the outer edge, for the first five seconds after a load, so they don't
say what a mode does later. Pioneer's help file says quiet mode adjusts its speed "depending on the
situation" and persistent quiet stays slow. Nobody has timed quiet mode for longer, so whether it
speeds up is open.

- **The mode at load matched the speed state in all 20 loads,** but the drive's older records show
  quiet doesn't guarantee 40x. Whether a later change matters isn't settled: at 14x it did nothing;
  at 40x, two switches to performance came before a drop to 14x, cause unproven.
- **An unsaved mode survived a reload** and was gone after a power cut.
- **The declared speed sometimes fell with a disc in,** and never rose. It held through all 24 rips
  of a later test. Read it before and after a long job.
- **PureRead was reported unsupported.** Read byte 9 first.

### Scanning disc quality

QPxTool counts C1, C2, PI and PO errors on drives with a matching plugin. Its maintained fork adds a
test mode for some LG drives, such as the BU40N (fact `od-qpx-fork`). Compare scans only from the
same drive, speed and program. Its code also sends settings commands, so scan with a drive its list
names. **On a Pioneer, its scan sends `3B`** (fact `st-pio-scan`), the command that also writes
firmware: with other bytes after it, but never one to try by hand.

### Studying an undocumented drive

`drive-study` has the method, the risk of each step and which files help. `drive-profiles` has the
script that collects every read-only answer, and what to record.

## Mistakes

- **Calling a feature available because its settings page answered.** Read its support flag.
- **Trying a mode with the disc in, seeing no change, and calling it useless.** Reload first.
- **"It needs root" said of a dangerous command.** Not through `/dev/sgN`.
- **`sudo` in a Distrobox or Podman container for a root-only command.** Use the host.
- **Setting a DVD region to "test" it.** Read it instead with `A4`.
- **Stretching one drive's result to its whole family,** a common error of AI assistants.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Firmware or region path | Code that can send `3B` or `A3` | `BLOCKER` | An allow list (`drive-study`) |
| Serial in a log | A drive's serial in a committed or shared file | `GAP` | Mask it (rule 9) |
| A setting left changed | No restore on error or interruption | `GAP` | Restore and compare (rule 4) |
| A save on every run | The save bit set routinely | `DRIFT` | The unsaved form (rule 6) |

## Why

### Read, change, reload, restore

- **The reason:** the drive is a black box that accepts commands it ignores and answers about
  features it lacks. Only a before-and-after comparison shows an effect. **Cost:** a disc reload per
  try. **Choose differently** for a tray command, which needs no baseline.

### One drive is one drive

- **The reason:** firmware and chips change under one name. **Cost:** "not known" is often the
  answer.

## Facts

Versions, limits and what each source says. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `od-kernel` | Linux sorts drive commands by first byte | [scsi_ioctl.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/drivers/scsi/scsi_ioctl.c) | "Anybody who can open the device can do a read-safe command" and "also GPCMD_SEND_KEY, which is a write command" and "return open_for_write;" | 2026-12-26 | 2027-12-26 |
| `od-root` | `capable()` asks the host's own namespace | [capability.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/kernel/capability.c) | "return ns_capable(&init_user_ns, cap);" | 2026-12-26 | 2027-12-26 |
| `od-eject` | udev opens the tray on a button press | [60-cdrom_id.rules](https://raw.githubusercontent.com/systemd/systemd/main/rules.d/60-cdrom_id.rules) | "cdrom_id --eject-media $devnode" | 2026-12-28 | 2027-12-28 |
| `od-lock` | udev locks the tray | [60-cdrom_id.rules](https://raw.githubusercontent.com/systemd/systemd/main/rules.d/60-cdrom_id.rules) | "cdrom_id --lock-media $devnode" | 2026-12-26 | 2027-12-26 |
| `od-proc` | The kernel's speed comes from one page read | [sr.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/drivers/scsi/sr.c) | "cd->cdi.speed = get_unaligned_be16(&buffer[n + 8]) / 176;" | 2026-12-26 | 2027-12-26 |
| `od-slow` | Lower speed helps bad discs | [Kernel docs](https://raw.githubusercontent.com/torvalds/linux/v7.0/Documentation/cdrom/cdrom-standard.rst) | "reducing the speed can prevent data loss" | 2026-12-26 | 2027-12-26 |
| `od-sg-raw` | Scanning opcodes is dangerous | [sg_raw](https://raw.githubusercontent.com/doug-gilbert/sg3_utils/master/doc/sg_raw.8) | "Sending somewhat arbitrary commands to a device can have unexpected results." | 2026-12-26 | 2027-12-26 |
| `od-serial` | `sg_get_config` prints the serial | [Source](https://raw.githubusercontent.com/doug-gilbert/sg3_utils/master/src/sg_get_config.c) | "Drive serial number: %s" | 2026-12-26 | 2027-12-26 |
| `od-paranoia` | `-A` analyzes the drive | [cd-paranoia](https://raw.githubusercontent.com/libcdio/libcdio-paranoia/master/doc/en/cd-paranoia.1.in) | "Run and log a complete analysis of drive caching, timing and reading behavior" | 2026-12-26 | 2027-12-26 |
| `od-redumper` | Its test can hang a drive | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "If a drive hangs while a vendor-specific probe is attempted, power-cycle it" | 2026-12-26 | 2027-06-26 |
| `od-offset` | Offsets go by model; +667 for the BDR-209D | [AccurateRip](https://www.accuraterip.com/driveoffsets.htm) | "this value tends to be the same for each particular make and model of CD Drive" | 2026-12-26 | 2027-12-26 |
| `od-f4` | Quiet Mode and PureRead bytes; saving is separate | [f4.rs](https://raw.githubusercontent.com/MattJackson/pioneer-optical/main/src/settings/f4.rs), [guide](https://raw.githubusercontent.com/MattJackson/pioneer-optical/main/docs/protocol-guide.md) | "PureRead uses an explicit support field even on earlier response layouts." | 2026-12-26 | 2027-06-26 |
| `od-qpx-code` | The same page and modes | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/lib/qpxpioneer/pioneer_spdctl.cpp) | "(save ? 0xC0 : 0x80)" and "limit ? 0x00 : 0xFF" | 2026-12-26 | 2027-12-26 |
| `od-qpx-fork` | Scans some LG drives | [Fork](https://raw.githubusercontent.com/speed47/qpxtool/master/README.md) | "to enable LiteOn-compatible error scanning on certain Hitachi-LG drives (e.g., BU40N)" | 2026-12-26 | 2027-06-26 |
| `od-region` | About five region changes | [Wikipedia](https://en.wikipedia.org/wiki/DVD_region_code) | "users are allowed to change the region code up to five times" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Linux kernel, sg3_utils, QPxTool, libcdio-paranoia, redumper | Rules and commands, in our words, with short quotes | GPL, BSD |
| systemd | The tray lock | LGPL-2.1-or-later |
| `pioneer-optical` | Settings bytes | MIT |
| AccurateRip | A short quote | Its own |
| Wikipedia | Region count | CC BY-SA 4.0 |
| One drive's tests, sent in by its user | Every "seen once" line | Used with permission |
