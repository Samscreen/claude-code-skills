# Drive firmware and buying a drive

Read this before buying an optical drive for a job, before changing any drive's firmware, or when an
external drive drops off the bus. It covers who still makes drives, what the label and board say,
USB adapters, who can flash a drive on Linux, and the flashing programs.

What a drive does and its ordinary settings are in `optical-drives`. Most compatibility claims here
come from one community, Redump, and forums: leads to confirm on your own unit.

## Rules

1. **Write down the need first.** Firmware is for a named job stock firmware can't do, such as raw
   or lead-in reading. Ripping an ordinary CD or copying a data disc isn't one.
2. **Buy by the label and the board, never by the model name.** One name covers different hardware
   (fact `df-names`).
3. **Flash only a drive its owner can afford to lose.** New ones are getting scarce (fact
   `od-lg-end`).
4. **Match the image to the drive's kind.** The wrong one can brick it (fact `df-wrong`).
5. **Never force past a program's refusal.** The refusal is the compatibility check.
6. **Flash over SATA, not through an unknown USB adapter** (fact `df-bridge`), with the tray empty
   and closed, and nothing that can cut the power.
7. **Save a backup of the drive's own firmware first,** where the tool can. If it can't, stop and
   ask the owner; don't accept the tool's offer to go on without one.
8. **Treat write access to `/dev/sgN` as the power to flash** (fact `df-sg`).

### Who can flash a drive on Linux

A drive has two device files, and only one has a guard:

| Path | What an ordinary user can send |
|---|---|
| `/dev/srN` | Only the commands on the kernel's list; `3B`, WRITE BUFFER, needs real root |
| `/dev/sgN`, opened for reading only | The same list, for reading |
| `/dev/sgN`, opened for reading and writing | **Anything,** `3B` included. The filter is skipped (fact `df-sg`) |

udev puts `/dev/sgN` for an optical drive in the `cdrom` group (fact `df-udev`), and systemd's
desktop rule gives it to whoever is logged in at the screen (fact `df-uaccess`). So on a typical
desktop any program you run can rewrite the drive's firmware, with no password. `sudo` isn't the
safeguard; choosing what you run is.

- Find the pair with `lsscsi -g`, and give a tool `/dev/srN` when it accepts either.
- Don't pass `/dev/sgN` into a container that only needs to read discs.
- A ripper that asks for `/dev/sgN` isn't suspect: some set the read speed through it.

### Buying a drive

**Pioneer has left.** It transferred its drive business on 30 April 2025 and sells what's left in
stock (fact `od-pioneer-end`). **Hitachi-LG is unclear:** its site still lists the BU40N and
BH16NS60 (fact `df-hlds`), while a forum member relays a sales contact saying its Blu-ray drives are
end-of-life, and others report BU40N units made in March 2026 (fact `od-lg-end`).

| Job | Look for | Avoid |
|---|---|---|
| Ordinary audio CDs | Any drive with a known read offset | One missing from AccurateRip's list |
| Damaged discs | Two drives of different makes | Expecting one drive to read everything |
| Raw, lead-in or game discs | A Hitachi-LG MT1959 drive with a `JB8` or `JB9` board, or a newer slim one | `JB7` and `JBC5` boards, about 2015 and before |
| Error scanning | A model named in QPxTool's plugin list | A drive bought on brand alone |

**On the label and the case** (fact `df-board`):

- The board code is printed beside the SATA connectors. `JB8 2015.08.05` and `JB9 2015.09.03` are
  the good ones; `JB7 2011.11.17` and `JBC5 2012.05.02` are ruled out.
- An `SVC` code of `NS50` or `NS52` is a good sign on a desktop drive; `NS40` usually means old.
- A flat lid with four dimples suggests `JB8` and a round one `JB7`. Neither settles it.
- Plastic over the board codes on both sides, or misspelled label words, marks a fake.

**A brand isn't a maker.** ASUS and Verbatim external drives made before 2025 may hold a Pioneer
mechanism, and later ones an LG (fact `df-rebadge`). Ask the seller for a photo of the label, and
read the drive's own answer to `sg_inq` when it arrives, while it can still go back.

### USB adapters and enclosures

A drive that reads clean discs and vanishes on a damaged one may have a bad adapter, not a bad
mechanism. The signs are USB resets in `dmesg` and the device coming back under a new number.

- One open project calls Initio's INIC-3609 "highly problematic" and rates ASMedia's ASM1153 and
  JMicron's JMS578 well (fact `df-bridge`). That's one project's experience.
- `lsusb` shows the adapter's ID. Try direct SATA before replacing the drive.
- Its workaround for the Initio chips is the kernel's `usb_storage.quirks` option with the `r` flag,
  which ignores a wrong byte count. Set it for that one ID only.

### Firmware choices

| Option | For | State |
|---|---|---|
| The maker's updater | Fixes; often can't be undone (fact `od-pioneer-fw`) | Windows, some macOS |
| [OmniDrive](https://github.com/RibShark/OmniDrive) | Raw, lead-in and lead-out reading on Hitachi-LG MT1959 drives | v1.0.4, GPL-3.0; built from the maker's own file |
| [`redumper`](https://github.com/superg/redumper) `flash::mt1959` | Redump's recommended way to flash OmniDrive, on Linux and Windows | Open source |
| MakeMKV's `sdftool` | The older way | Closed; on Linux use the copy in 1.17.7 (fact `df-sdf`) |
| [freemkv-flash](https://github.com/freemkv/freemkv-firmware) | Backup, dry run, flash and recovery for MediaTek and Pioneer | Beta, tested on few drives (fact `od-flash`) |

- **Two pages disagree, and the code settles it.** OmniDrive's README says `redumper` can't yet
  flash one model with another's image (fact `od-omni`); Redump's wiki recommends it for that. Its
  code accepts an image for another model when both boot strings are in one family, slim, older slim
  or desktop, and refuses otherwise (fact `df-redumper`). `--force-flash` turns such checks off
  (fact `df-force`): don't use it.
- **Two images, two kinds of drive:** the ASUS 3.02 image for desktop drives and the BU40N 1.00
  image for slim ones (fact `df-wrong`).
- **Later maker firmware resists going back.** A forum guide names LG 1.04 and up, BU40N 1.03 and
  ASUS 3.10 and up (fact `df-downgrade`). Check the version before a purchase or an update.
- **MakeMKV 2.0 and 2.1 have trouble flashing,** by a long-running forum guide (fact `od-mkv`).
- **Most Pioneer updates can't be reversed:** its page says so of the BDR-209DBK's 1.51, the
  BDR-209EBK's 1.52 and others (fact `od-pioneer-fw`). Wrong Pioneer images left trays unable to
  open (fact `od-tray`).
- **`freemkv-flash backup`, and `flash` without `--execute`, write no firmware:** start there. If it
  can't save a backup it asks whether to go on; the answer is no.

### Before, during and after

1. Record model, firmware, board code, `SVC` code and date. Photograph the label; mask the serial.
2. Read the project's page for that exact board, today's version, and its open issues.
3. Move the drive to SATA. Empty and close the tray. Unplug other optical drives, so a wrong
   device number can't pick one of them.
4. Save the backup and copy it to another disk. Do the dry run if there is one.
5. Flash once, and wait for the program to finish. Never stop a write that has begun.
6. Power the drive off fully: unplug an external one, shut the PC down for an internal one.
7. Check the version it reports, then repeat a read you did before and compare the checksums.

## Mistakes

- **"It needs root, so it's protected."** Not through `/dev/sgN`.
- **Flashing because a newer version exists.** An update can remove what you bought the drive for.
- **Trusting a model list alone.** The same name can be the old board.
- **Blaming the drive for a USB adapter's resets.**
- **An AI assistant's flashing command run as given.** Read the project's page first.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A script that opens `/dev/sgN` | Free choice of command bytes | `BLOCKER` | An allow list of exact commands |
| A container given `/dev/sgN` | It only reads files or discs | `GAP` | Pass `/dev/srN` |
| A flashing guide | No board check, or `--force-flash` | `BLOCKER` | The seven steps above |
| Firmware record | No version or backup kept | `GAP` | Record both |

## Why

### The label and board over the name

- **The reason:** makers kept a name while changing the chip and board under it. **Cost:** a photo
  from the seller, and sometimes a refused purchase. **Choose differently** for plain reading, where
  any working drive will do.

### `/dev/sgN` as a permission to flash

- **The reason:** the kernel filters by path, not by danger. **Cost:** thinking about which programs
  you run. **Choose differently** on a machine whose users never sit at its screen, where a udev
  rule can keep the device to root.

### Firmware last

- **The reason:** a bad write can end a drive that may not be replaceable. **Cost:** raw and lead-in
  reading stay out of reach. **Choose differently** for a spare drive on a project's supported list.

## Facts

Checked 2026-12-26. Redump's wiki and the forums are communities' own reports.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `df-sg` | A read-write open of `/dev/sgN` skips the command filter | [sg.c](https://raw.githubusercontent.com/torvalds/linux/v7.0/drivers/scsi/sg.c) | "read_only = (O_RDWR != (filp->f_flags & O_ACCMODE));" and "if (read_only && sg_allow_access(file, cmnd)) {" | 2026-12-26 | 2027-12-26 |
| `df-udev` | The `cdrom` group gets `/dev/sgN` | [udev rules](https://raw.githubusercontent.com/systemd/systemd/main/rules.d/50-udev-default.rules.in) | "SUBSYSTEM=="scsi_generic", SUBSYSTEMS=="scsi", ATTRS{type}=="4\|5", GROUP="cdrom"" | 2026-12-26 | 2027-12-26 |
| `df-uaccess` | So does the user at the screen | [uaccess rules](https://raw.githubusercontent.com/systemd/systemd/main/rules.d/70-uaccess.rules.in) | "ATTRS{type}=="4\|5", TAG+="uaccess"" | 2026-12-26 | 2027-12-26 |
| `df-names` | One name, different insides | [Redump wiki](https://wiki.redump.info/index.php?title=OmniDrive) | "There are a lot of drives with the same model numbers but different internals, and quite a few fake drives on the market" | 2026-12-26 | 2027-06-26 |
| `df-board` | Which boards are ruled out | [Redump wiki](https://wiki.redump.info/index.php?title=OmniDrive) | "Drive has JB7 PCB markings (JB7 2011.11.17) or JBC5 PCB markings (JBC5 2012.05.02)" | 2026-12-26 | 2027-06-26 |
| `df-wrong` | The wrong image can brick a drive | [Redump wiki](https://wiki.redump.info/index.php?title=OmniDrive) | "USE ASUS 3.02 FOR DESKTOP DRIVES, USE BU40N 1.00 FOR SLIM DRIVES. YOU MAY BRICK YOUR DRIVE IF YOU FLASH THE WRONG ONE" | 2026-12-26 | 2027-06-26 |
| `df-rebadge` | An ASUS case may hold a Pioneer | [Redump wiki](https://wiki.redump.info/index.php?title=OmniDrive) | "drives manufactured before 2025 may or may not be the older incompatible Pioneer BDR-212T variant" | 2026-12-26 | 2027-06-26 |
| `df-redumper` | It checks that image and drive are one family | [flash_mt1959.ixx](https://raw.githubusercontent.com/superg/redumper/main/drive/flash_mt1959.ixx) | "incompatible firmware bootstring for drive" | 2026-12-26 | 2027-06-26 |
| `df-force` | What `--force-flash` does | [README](https://raw.githubusercontent.com/superg/redumper/main/README.md) | "`--force-flash` bypasses vendor/model verification and increases the risk" | 2026-12-26 | 2027-06-26 |
| `od-omni` | What OmniDrive is, and how it's flashed | [README](https://raw.githubusercontent.com/RibShark/OmniDrive/main/README.md) | "Currently the recommended method to flash the drives is to use `sdftool`" and "cannot cross-flash drives yet" | 2026-12-26 | 2027-06-26 |
| `od-mkv` | MakeMKV 2.x flashing trouble (forum) | [Guide](https://forum.makemkv.com/forum/viewtopic.php?t=19634) | "known issues with makemkv 2.0 and 2.1 for drive flashing" | 2026-12-26 | 2027-03-26 |
| `df-sdf` | `sdftool` on Linux: 1.17.7 | [Redump wiki](https://wiki.redump.info/Flashing_MT1959) | "is recommended for flashing on Linux as later versions have a bug that has remained unfixed" | 2026-12-26 | 2027-06-26 |
| `od-flash` | A beta | [README](https://raw.githubusercontent.com/freemkv/freemkv-firmware/main/README.md) | "BETA: use at your own risk." and "Do not interrupt a firmware write." and "the tray must be empty and closed" | 2026-12-26 | 2027-03-26 |
| `od-tray` | Wrong Pioneer firmware disabled trays | [Changelog](https://freemkv.org/docs/flash-changelog/) | "those images left the tray unable to open or load discs" | 2026-12-26 | 2027-06-26 |
| `df-downgrade` | Later firmware resists downgrades (forum) | [Guide](https://forum.makemkv.com/forum/viewtopic.php?t=19634) | "additional downgrade checks" | 2026-12-26 | 2027-06-26 |
| `df-bridge` | Adapters that fail on bad sectors | [freemkv](https://raw.githubusercontent.com/freemkv/libfreemkv/dev/TROUBLESHOOTING.md) | "Very common in cheap SATA-to-USB enclosures. Highly problematic." | 2026-12-26 | 2027-06-26 |
| `od-pioneer-fw` | Its updates say they can't be undone | [Pioneer](https://pioneer.jp/device_e/product-e/ibs/device_e/dev00001r_e.html) | "Once updated to version 1.51, this drive will not revert to older firmware versions." | 2026-12-26 | 2027-12-26 |
| `od-pioneer-end` | Pioneer sold its drive business (news) | [StereoNET](https://www.stereonet.com/news/pioneer-says-farewell-to-optical-discs) | "they have exited the optical disc market" and "on April 30 2025" | 2026-12-26 | 2027-12-26 |
| `df-hlds` | Hitachi-LG still lists drives | [Hitachi-LG](https://hitachi-lg.com/en/products/data/) | "BU40N" and "BH16NS60" | 2026-12-26 | 2027-06-26 |
| `od-lg-end` | End-of-life, and units since (forum) | [Thread](https://forum.makemkv.com/forum/viewtopic.php?t=40208) | "drives are now end-of-life products" and "with production date March 2026" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Linux kernel, redumper | The filter and the flashing check, in our words with short quotes | GPL |
| systemd | Device permissions | LGPL-2.1-or-later |
| freemkv | Adapters, cautions | MIT |
| Redump wiki, OmniDrive, Pioneer, Hitachi-LG, StereoNET, MakeMKV's forum | Short quotes | Their own |
