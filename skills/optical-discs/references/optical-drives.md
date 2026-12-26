# Optical drives

Read this for CD, DVD and Blu-ray drives as hardware, chiefly from Linux: finding out what a
drive is and does, its speed, noise and other settings, which commands need root, replacing a
Windows-only utility, scanning disc quality, changing firmware, and studying a drive nobody has
documented.

Copying or ripping a disc isn't covered yet: say so. The host itself is `operations`' `linux`;
unattended runs on a device are `testing`'s `acceptance-runs`. Lines marked **seen once** come from
tests on a single Pioneer BDR-209D, firmware 1.51: a lead to test, not a fact about your drive.

## Rules

1. **Name the exact unit first:** model, firmware, chip, and the date on its label. Two drives
   sold under one name can hold different chips, and a finding holds only for the unit it came from.
2. **What a drive declares isn't what it does.** Test each ability with a disc.
3. **An answer isn't support.** Look for the flag that says the feature exists. `FF` often means
   "not reported", not "off".
4. **Read everything first, then change one setting, unsaved, and read it back.** Put it back at
   the end, and prove it by comparing the whole settings page.
5. **Reload the disc before judging a setting.** Some may apply only when a disc loads.
6. **Don't save a setting to the drive unless its owner decides to.** Saving writes permanent memory.
7. **Never send a command whose bytes you can't account for in two sources,** and never scan
   opcodes to see what answers (fact `od-sg-raw`).
8. **Firmware is the last resort, for a named need, on a drive its owner can afford to lose.** Follow
   the project's own steps for that board, back up first, and never stop a write (fact `od-flash`).
9. **Mask the serial number before sharing a log.** Standard tools print it (fact `od-serial`).
10. **Keep scripts and logs in one folder,** `Downloads/output-<what it tests>`.

### Never send these

| Bytes | What they do |
|---|---|
| `3B`, WRITE BUFFER | How firmware is written, and how some makers store settings |
| `A3`, SEND KEY, key format 6 | Uses up a DVD region change; most drives allow five, ever (fact `od-region`) |
| `04`, `A1`, `2A`, `2E`, `AA`, `53`, `54`, `5B` | Format, erase or write a disc |

Linux won't stop the second: `A3` shares a number with a harmless command, so any user who can
open the drive may send it (fact `od-kernel`).

### Who may send what on Linux

The kernel decides by the first byte alone (fact `od-kernel`):

| Needs | Commands |
|---|---|
| The device open for reading | `12`, `1B` (the tray too), `3C`, `43`, `46`, `5A`, `A3`, `A4`, `AC`, `BE` |
| The device open for writing | `1E`, `55`, `B6`, `BB`, and every disc-writing command |
| Real root | Everything else, `3B` and `BD` among them |

Root inside a rootless container isn't real root: the check is against the host's own user
namespace (fact `od-root`). An "operation not permitted" there means run it on the host.

udev locks the tray each time a disc loads, so its button raises an event (fact `od-lock`). A raw
eject then fails with sense `5/53/02`: use `eject`, or send `1E 00 00 00 00 00` first.

### Reading a drive

None of these changes a setting. They need `sg3_utils` and libcdio's `cd-paranoia`:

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

- **A speed request is only a request.** A drive can accept it and change nothing (seen once).
- **Time a read; don't quote the declared speed.** A drive read at 8.6x while declaring 40x, and at
  13.0x while declaring 14x, from the same spot on the disc (seen once).
- **Slower can be better for a damaged disc** (fact `od-slow`), and "faster" may be worse for
  careful ripping. Compare checksums, not speeds.

**Pioneer's Quiet Mode, from Linux.** Two open projects publish these bytes (facts `od-f4`,
`od-qpx-code`), and both worked (seen once; the second sent by a script, not `sg_raw`):

```bash
sg_raw -r 256 /dev/sr0 3C 01 F4 00 00 00 00 01 00 00
sg_raw /dev/sr0 BB 00 00 00 FE 00 00 00 00 00 81 00
```

The first reads the settings page: byte 2 is the mode now, byte 3 the saved one, and byte 9 is
whether PureRead exists. The second sets a mode without saving: the `81` is `80` plus the mode, 0
standard, 1 performance, 2 quiet, 3 persistent quiet. Adding `40` changes the saved value
too; whether that outlasts a power cut wasn't tested.

Seen once, on one disc:

| Mode when the disc loaded | Loads | Declared | Read, outer edge |
|---|---|---|---|
| Quiet or persistent quiet | 8 | 40x every time | 8.6x (7 timed) |
| Performance or standard | 6 | 14x every time | 13.0x |

- **The mode at load matched the speed state in all 14 loads,** but the drive's older records show
  quiet doesn't guarantee 40x. Whether a later change matters isn't settled: at 14x it did nothing;
  at 40x, two switches to performance came before a drop to 14x, cause unproven.
- **An unsaved mode survived a reload** and was gone after a power cut.
- **The declared speed sometimes fell with a disc in,** and never rose. Read it before and
  after a long job.
- **PureRead was reported unsupported.** Read byte 9 first.

### Firmware

New drives are scarce: Pioneer has left the business (fact `od-pioneer-end`), and a seller reports
the same of LG's Blu-ray drives, though 2026 units were seen (fact `od-lg-end`). A ruined drive may
not be replaceable.

| Option | For | State |
|---|---|---|
| The maker's updater | Fixes; often can't be undone (fact `od-pioneer-fw`) | Windows, some macOS |
| [OmniDrive](https://github.com/RibShark/OmniDrive) | Raw, lead-in and game-disc reading on MT1959 drives from Hitachi-LG (fact `od-omni`) | v1.0.4; built from the maker's own file |
| MakeMKV's `sdftool` | The way OmniDrive's page recommends to flash | Closed source |
| [freemkv-flash](https://github.com/freemkv/freemkv-firmware) | Backup, dry run and flash for MediaTek and Pioneer | Beta (fact `od-flash`) |
| `redumper` | Flashing some drives, without cross-flashing (fact `od-omni`) | Current |

- **Flash only on a match of chip, board, date and tray hardware, never the model name.** One tool
  withdrew routes that left Pioneer trays unable to open (fact `od-tray`).
- **Check the flashing thread for the tool's version.** A long-running guide says MakeMKV 2.0 and
  2.1 have problems flashing, and to use 1.18.4 (fact `od-mkv`, a forum post).
- **`freemkv-flash backup` and a `flash` without `--execute` write no firmware:** start there.

### Scanning disc quality

QPxTool counts C1, C2, PI and PO errors on drives with a matching plugin. Its maintained fork adds
a test mode for some LG drives, such as the BU40N (fact `od-qpx-fork`). Compare scans only from
the same drive, speed and program. Its code also sends
settings commands, so scan with a drive its list names.

### Studying an undocumented drive

1. **Search what's already known:** your own records, then open projects for that maker.
2. **Collect every read-only answer in one run,** as a baseline to compare with.
3. **Open the maker's utility only for what's still missing,** and read its license first: many
   forbid taking it apart, and the law differs by country. Its help file is free to read.
4. **Confirm each command in two independent sources** before it's sent.
5. **Script it with an allow list:** each test names the exact bytes it may send, and all else is
   refused. Open the drive exclusively, and restore after an error, Ctrl+C or a closed terminal.
6. **Try the script on a simulated drive, then in QEMU with its emulated `scsi-cd`,** and copy what
   the real system does, such as udev's tray lock.
7. **Change one thing at a time in random order,** repeat it, and compare with old records before
   believing either.
8. **Report the unit, disc, counts and conditions,** and what wasn't tested.

## Mistakes

- **Calling a feature available because its settings page answered.** Read its support flag.
- **Trying a mode with the disc in, seeing no change, and calling it useless.** Reload first.
- **`sudo` in a Distrobox or Podman container for a root-only command.** Use the host.
- **Firmware chosen by model name,** or a flash begun without a backup.
- **Setting a DVD region to "test" it.** Read it instead with `A4`.
- **Stretching one drive's result to its whole family,** a common error of AI assistants.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Firmware or region path | Code that can send `3B` or `A3` | `BLOCKER` | An allow list (step 5) |
| Serial in a log | A drive's serial in a committed or shared file | `GAP` | Mask it (rule 9) |
| A setting left changed | No restore on error or interruption | `GAP` | Restore and compare (rule 4) |
| A save on every run | The save bit set routinely | `DRIFT` | The unsaved form (rule 6) |

## Why

### Read, change, reload, restore

- **The reason:** the drive is a black box that accepts commands it ignores and answers about
  features it lacks. Only a before-and-after comparison shows an effect. **Cost:** a disc reload per
  try. **Choose differently** never for firmware; a tray command needs no baseline.

### Firmware last

- **The reason:** a bad write can end a drive that is no longer made. **Cost:** raw and lead-in
  reading stay out of reach. **Choose differently** for a spare drive on a project's supported list.

### One drive is one drive

- **The reason:** firmware and chips change under one name. **Cost:** "not known" is often the
  answer.

## Facts

Versions, limits and what each source says. Checked 2026-12-26.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `od-kernel` | Linux sorts drive commands by first byte | [scsi_ioctl.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/drivers/scsi/scsi_ioctl.c) | "Anybody who can open the device can do a read-safe command" and "also GPCMD_SEND_KEY, which is a write command" and "return open_for_write;" | 2026-12-26 | 2027-12-26 |
| `od-root` | `capable()` asks the host's own namespace | [capability.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/kernel/capability.c) | "return ns_capable(&init_user_ns, cap);" | 2026-12-26 | 2027-12-26 |
| `od-lock` | udev locks the tray | [60-cdrom_id.rules](https://raw.githubusercontent.com/systemd/systemd/main/rules.d/60-cdrom_id.rules) | "cdrom_id --lock-media $devnode" | 2026-12-26 | 2027-12-26 |
| `od-proc` | The kernel's speed comes from one page read | [sr.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/drivers/scsi/sr.c) | "cd->cdi.speed = get_unaligned_be16(&buffer[n + 8]) / 176;" | 2026-12-26 | 2027-12-26 |
| `od-slow` | Lower speed helps bad discs | [Kernel docs](https://raw.githubusercontent.com/torvalds/linux/v7.0/Documentation/cdrom/cdrom-standard.rst) | "reducing the speed can prevent data loss" | 2026-12-26 | 2027-12-26 |
| `od-sg-raw` | Scanning opcodes is dangerous | [sg_raw](https://raw.githubusercontent.com/doug-gilbert/sg3_utils/master/doc/sg_raw.8) | "Sending somewhat arbitrary commands to a device can have unexpected results." | 2026-12-26 | 2027-12-26 |
| `od-serial` | `sg_get_config` prints the serial | [Source](https://raw.githubusercontent.com/doug-gilbert/sg3_utils/master/src/sg_get_config.c) | "Drive serial number: %s" | 2026-12-26 | 2027-12-26 |
| `od-paranoia` | `-A` analyzes the drive | [cd-paranoia](https://raw.githubusercontent.com/libcdio/libcdio-paranoia/master/doc/en/cd-paranoia.1.in) | "Run and log a complete analysis of drive caching, timing and reading behavior" | 2026-12-26 | 2027-12-26 |
| `od-redumper` | Its test can hang a drive | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "If a drive hangs while a vendor-specific probe is attempted, power-cycle it" | 2026-12-26 | 2027-06-26 |
| `od-offset` | Offsets go by model; +667 for the BDR-209D | [AccurateRip](https://www.accuraterip.com/driveoffsets.htm) | "this value tends to be the same for each particular make and model of CD Drive" | 2026-12-26 | 2027-12-26 |
| `od-f4` | Quiet Mode and PureRead bytes; saving is separate | [f4.rs](https://raw.githubusercontent.com/MattJackson/pioneer-optical/main/src/settings/f4.rs), [guide](https://raw.githubusercontent.com/MattJackson/pioneer-optical/main/docs/protocol-guide.md) | "PureRead uses an explicit support field even on earlier response layouts." | 2026-12-26 | 2027-06-26 |
| `od-qpx-code` | The same page and modes | [QPxTool](https://raw.githubusercontent.com/speed47/qpxtool/master/lib/qpxpioneer/pioneer_spdctl.cpp) | "(save ? 0xC0 : 0x80)" | 2026-12-26 | 2027-12-26 |
| `od-qpx-fork` | Scans some LG drives | [Fork](https://raw.githubusercontent.com/speed47/qpxtool/master/README.md) | "to enable LiteOn-compatible error scanning on certain Hitachi-LG drives (e.g., BU40N)" | 2026-12-26 | 2027-06-26 |
| `od-omni` | What OmniDrive is, and how it's flashed | [README](https://raw.githubusercontent.com/RibShark/OmniDrive/main/README.md) | "Currently the recommended method to flash the drives is to use `sdftool`" and "cannot cross-flash drives yet" | 2026-12-26 | 2027-06-26 |
| `od-flash` | A beta that can ruin a drive | [README](https://raw.githubusercontent.com/freemkv/freemkv-firmware/main/README.md) | "BETA: use at your own risk." and "Do not interrupt a firmware write." and "the tray must be empty and closed" | 2026-12-26 | 2027-03-26 |
| `od-tray` | Wrong Pioneer firmware disabled trays | [Changelog](https://freemkv.org/docs/flash-changelog/) | "those images left the tray unable to open or load discs" | 2026-12-26 | 2027-06-26 |
| `od-mkv` | MakeMKV 2.x flashing trouble (forum) | [Guide](https://forum.makemkv.com/forum/viewtopic.php?t=19634) | "known issues with makemkv 2.0 and 2.1 for drive flashing" | 2026-12-26 | 2027-03-26 |
| `od-pioneer-fw` | 1.51 can't be undone | [Pioneer](https://pioneer.jp/device_e/product-e/ibs/device_e/dev00001r_e.html) | "Once updated to version 1.51, this drive will not revert to older firmware versions." | 2026-12-26 | 2027-12-26 |
| `od-pioneer-end` | Pioneer stopped in 2025 (news) | [StereoNET](https://www.stereonet.com/news/pioneer-says-farewell-to-optical-discs) | "they have exited the optical disc market" | 2026-12-26 | 2027-12-26 |
| `od-lg-end` | LG's drives at end of life (forum, from a seller) | [Thread](https://forum.makemkv.com/forum/viewtopic.php?t=40208) | "drives are now end-of-life products" | 2026-12-26 | 2027-06-26 |
| `od-region` | About five region changes | [Wikipedia](https://en.wikipedia.org/wiki/DVD_region_code) | "users are allowed to change the region code up to five times" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Linux kernel, sg3_utils, QPxTool, libcdio-paranoia, redumper | Rules and commands, in our words, with short quotes | GPL, BSD |
| systemd | The tray lock | LGPL-2.1-or-later |
| `pioneer-optical`, freemkv | Settings bytes, flashing cautions | MIT |
| OmniDrive, Pioneer, AccurateRip, StereoNET, MakeMKV's forum | Short quotes | Their own |
| Wikipedia | Region count | CC BY-SA 4.0 |
| One drive's tests, sent in by its user | Every "seen once" line | Used with permission |
