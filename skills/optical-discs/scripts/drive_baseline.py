#!/usr/bin/env python3
"""Ask an optical drive what it says about itself, and time a few reads. Linux only.

    python3 drive_baseline.py /dev/sr0           what the drive declares; no disc needed
    python3 drive_baseline.py /dev/sr0 --disc    also times reads of the disc that is in
    python3 drive_baseline.py /dev/sr0 --watch 5 also reads one part of it for 5 minutes, to see
                                                 whether the speed changes: reload it just before

It writes two new files to ~/Downloads/output-drive-baseline/, or to --out, and never replaces one:
  <drive>-<UTC time>-baseline.txt   every reply, in hex, with the serial number masked
  <drive>-<UTC time>-profile.tsv    a profile to fill in: one property a line, with its status

It only asks and reads. It changes no setting, writes no disc, and sends nothing outside
ALLOWED below. It opens /dev/srN for reading, where the kernel refuses most dangerous commands too,
and it won't open /dev/sgN, where the kernel refuses nothing. It needs Python 3.11 or later, no
root and no packages.
"""

import argparse
import ctypes
import datetime
import errno
import os
import pathlib
import re
import sys
import time

ALLOWED = {
    0x00: "TEST UNIT READY",
    0x12: "INQUIRY",
    0x25: "READ CAPACITY",
    0x28: "READ(10)",
    0x43: "READ TOC",
    0x46: "GET CONFIGURATION",
    0x5A: "MODE SENSE(10)",
    0xAC: "GET PERFORMANCE",
    0xBE: "READ CD",
}
SG_IO = 0x2285
TIMEOUT_MS = 30_000
SETTLE = 3
WATCH_EVERY = 10
READY_WITHIN = 60  # seconds a disc just loaded may take to answer

FEATURES = {
    0x0000: "Profile list",
    0x0001: "Core",
    0x0002: "Morphing",
    0x0003: "Removable medium",
    0x0004: "Write protect",
    0x0010: "Random readable",
    0x001D: "Multi-read",
    0x001E: "CD read",
    0x001F: "DVD read",
    0x0020: "Random writable",
    0x0021: "Incremental streaming write",
    0x0023: "Formattable",
    0x0024: "Hardware defect management",
    0x0026: "Restricted overwrite",
    0x002A: "DVD+RW",
    0x002B: "DVD+R",
    0x002C: "Rigid restricted overwrite",
    0x002D: "CD track at once",
    0x002E: "CD mastering",
    0x002F: "DVD-R/-RW write",
    0x0033: "Layer jump recording",
    0x0037: "CD-RW media write support",
    0x0038: "BD-R pseudo-overwrite",
    0x003B: "DVD+R dual layer",
    0x0040: "BD read",
    0x0041: "BD write",
    0x0100: "Power management",
    0x0103: "CD audio external play",
    0x0104: "Microcode upgrade",
    0x0105: "Timeout",
    0x0106: "DVD CSS",
    0x0107: "Real time streaming",
    0x0108: "Drive serial number",
    0x010A: "Disc control blocks",
    0x010B: "DVD CPRM",
    0x010C: "Firmware date",
    0x010D: "AACS",
}
# One "x" in bytes a second, by the disc's family.
ONE_X = {"CD": 176_400, "DVD": 1_385_000, "BD": 4_495_500}

# What a baseline can't answer. Each stays "unknown" until its own test is done.
UNKNOWN = [
    ("read offset", "look up the model, then confirm on a disc others have ripped"),
    ("audio cache", "cd-paranoia -A, with a clean audio CD"),
    ("C2 pointers are right", "a scratched audio CD, compared with a clean copy's rip"),
    ("reads before track 1 and past the last track", "redumper drive::test, last"),
    ("obeys a speed request", "ask for a slow speed, then time a read"),
    ("noise or speed setting", "the maker's module or program; reload the disc after a change"),
    ("setting survives a power cut", "save it, cut the power, read it back"),
    ("slows down on video discs", "time a video disc and a data disc of the same kind"),
]


class Refused(Exception):
    """This program would not send the command."""


class SgIoHdr(ctypes.Structure):
    _fields_ = [
        ("interface_id", ctypes.c_int),
        ("dxfer_direction", ctypes.c_int),
        ("cmd_len", ctypes.c_ubyte),
        ("mx_sb_len", ctypes.c_ubyte),
        ("iovec_count", ctypes.c_ushort),
        ("dxfer_len", ctypes.c_uint),
        ("dxferp", ctypes.c_void_p),
        ("cmdp", ctypes.c_void_p),
        ("sbp", ctypes.c_void_p),
        ("timeout", ctypes.c_uint),
        ("flags", ctypes.c_uint),
        ("pack_id", ctypes.c_int),
        ("usr_ptr", ctypes.c_void_p),
        ("status", ctypes.c_ubyte),
        ("masked_status", ctypes.c_ubyte),
        ("msg_status", ctypes.c_ubyte),
        ("sb_len_wr", ctypes.c_ubyte),
        ("host_status", ctypes.c_ushort),
        ("driver_status", ctypes.c_ushort),
        ("resid", ctypes.c_int),
        ("duration", ctypes.c_uint),
        ("info", ctypes.c_uint),
    ]


def kernel_sender(fd):
    """Return send(cdb, length) -> (data, problem), over Linux's SG_IO."""
    import fcntl

    def send(cdb, length):
        command = ctypes.create_string_buffer(bytes(cdb), len(cdb))
        data = ctypes.create_string_buffer(max(length, 1))
        sense = ctypes.create_string_buffer(64)
        header = SgIoHdr(
            interface_id=ord("S"),
            dxfer_direction=-3 if length else -1,
            cmd_len=len(cdb),
            mx_sb_len=64,
            dxfer_len=length,
            dxferp=ctypes.addressof(data) if length else None,
            cmdp=ctypes.addressof(command),
            sbp=ctypes.addressof(sense),
            timeout=TIMEOUT_MS,
        )
        try:
            fcntl.ioctl(fd, SG_IO, header)
        except OSError as error:
            return b"", f"not sent: {os.strerror(error.errno)}"
        if header.host_status or header.status or (header.driver_status & 0x0F):
            return b"", problem(header, sense.raw)
        return data.raw[: max(0, length - header.resid)], None

    return send


def problem(header, sense):
    """The drive's reason, as key/code/qualifier where it gave one."""
    kind = sense[0] & 0x7F
    if kind in (0x70, 0x71):
        return f"refused, sense {sense[2] & 15:x}/{sense[12]:02x}/{sense[13]:02x}"
    if kind in (0x72, 0x73):
        return f"refused, sense {sense[1] & 15:x}/{sense[2]:02x}/{sense[3]:02x}"
    return f"failed, status {header.status:02x}, host {header.host_status:02x}"


def number(data, start, size):
    return int.from_bytes(data[start : start + size], "big")


class Drive:
    """Sends only what ALLOWED lists, retries a disc-changed notice, and keeps every reply."""

    def __init__(self, send):
        self.send, self.replies, self.serial = send, [], b""

    def ask(self, cdb, length, name=None):
        if cdb[0] not in ALLOWED:
            raise Refused(f"command {bytes(cdb).hex(' ')} is not on this program's list")
        for _ in range(3):
            data, why = self.send(cdb, length)
            if why is None or "sense 6/" not in why:  # 6 is "something changed": ask again
                break
        if name:
            self.replies.append((name, bytes(cdb), data, why))
        return data, why

    def masked(self, data):
        """The same bytes with the serial number starred out wherever it appears."""
        return data.replace(self.serial, b"*" * len(self.serial)) if self.serial else data


def features(data):
    """{code: (current, payload)} from a GET CONFIGURATION reply."""
    found, at = {}, 8
    data = data[: number(data, 0, 4) + 4]  # past its stated length, a reply is only padding
    while at + 4 <= len(data):
        size = data[at + 3]
        found[number(data, at, 2)] = (bool(data[at + 2] & 1), data[at + 4 : at + 4 + size])
        at += 4 + size
    return found


def page_2a(drive, name=None):
    """What the drive declares in mode page 2A, or None."""
    data, _ = drive.ask([0x5A, 0, 0x2A, 0, 0, 0, 0, 1, 0, 0], 256, name)
    page = data[8 + number(data, 6, 2) :] if len(data) >= 8 else b""
    if len(page) < 16 or page[0] & 0x3F != 0x2A:
        return None
    return {
        "C2": bool(page[5] & 0x10),
        "accurate stream": bool(page[5] & 0x02),
        "max": number(page, 8, 2),
        "now": number(page, 14, 2),
    }


def text(data):
    return re.sub(r"\s+", " ", "".join(chr(b) if 32 < b < 127 else " " for b in data)).strip()


def family(profile):
    if 0x08 <= profile <= 0x0A:
        return "CD"
    if 0x10 <= profile <= 0x2B:
        return "DVD"
    return "BD" if 0x40 <= profile <= 0x43 else None


def declare(drive):
    """Ask every question that needs no disc. Returns profile rows and the drive's name."""
    config, _ = drive.ask([0x46, 0, 0, 0, 0, 0, 0, 0x20, 0, 0], 8192, "GET CONFIGURATION")
    found = features(config)
    serial = found.get(0x0108, (False, b""))[1].strip(b"\0 ")
    drive.serial = serial if len(serial) >= 4 else b""
    inquiry, why = drive.ask([0x12, 0, 0, 0, 96, 0], 96, "INQUIRY")
    if why:
        raise Refused(f"INQUIRY {why}: is this an optical drive")
    if inquiry[0] & 0x1F != 5:
        raise Refused("this device doesn't say it's a CD, DVD or Blu-ray drive")
    vendor, model, firmware = text(inquiry[8:16]), text(inquiry[16:32]), text(inquiry[32:36])
    for control, label in enumerate(("now", "changeable", "default", "saved")):
        cdb = [0x5A, 0, control << 6 | 0x3F, 0, 0, 0, 0, 0x10, 0, 0]
        drive.ask(cdb, 4096, f"mode pages, {label}")
    drive.ask([0xAC, 0x10, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0], 8 + 16 * 16, "GET PERFORMANCE, read")
    page = page_2a(drive, "mode page 2A")
    said, rows = "the drive itself", []

    def row(name, value, note=""):
        rows.append((name, value, "reported", said, "-", "-", note))

    row("model", f"{vendor} {model}")
    row("firmware", firmware)
    if 0x001E in found:
        payload = found[0x001E][1] or b"\0"
        row("C2 pointers, feature 001E", "yes" if payload[0] & 2 else "no")
        row("CD-Text, feature 001E", "yes" if payload[0] & 1 else "no")
    if page:
        row("C2 pointers, mode page 2A", "yes" if page["C2"] else "no")
        row("accurate stream, mode page 2A", "yes" if page["accurate stream"] else "no")
    listed = found.get(0, (False, b""))[1]
    kinds = {family(number(listed, at, 2)) for at in range(0, len(listed) - 1, 4)} - {None}
    row("disc families", ", ".join(k for k in ONE_X if k in kinds) or "none listed")
    if not drive.serial:
        print("The drive named no serial number, so none was masked. Read the file before sharing.")
    return rows, found, f"{vendor} {model} {firmware}"


def timed(drive, start, last, blocks, size, cdb, seconds, clock):
    """Bytes a second once the disc has had SETTLE seconds to spin up, or why not."""
    at, begun, counted, since = start, clock(), 0, None
    while (now := clock()) - begun < seconds and at + blocks <= last:
        data, why = drive.ask(cdb(at, blocks), blocks * size)
        if why or not data:
            return None, why or "a read returned nothing"
        if now - begun >= SETTLE:
            since = now if since is None else since
            counted += len(data)
        at += blocks
    if since is None:
        return None, "the disc ended before it was up to speed"
    return counted / (now - since), None


def read_cd(errors, sub):
    """READ CD for any kind of sector: all of it, with C2 pointers or raw sub-channel if asked."""
    return lambda at, n: [
        *(0xBE, 0, *at.to_bytes(4, "big"), *n.to_bytes(3, "big")),
        *(0xF8 | errors << 1, sub, 0),
    ]


def read_10(at, n):
    return [0x28, 0, *at.to_bytes(4, "big"), 0, *n.to_bytes(2, "big"), 0]


def ready(drive, clock, sleep):
    """Why the disc can't be read, or None, once a disc just loaded has had time to spin up."""
    begun = clock()
    while True:
        _, why = drive.ask([0, 0, 0, 0, 0, 0], 0)
        # 2/04 is "not ready yet", which every disc says for some seconds; 2/3a is "no disc".
        if why is None or "sense 2/04/" not in why or clock() - begun >= READY_WITHIN:
            return why
        sleep(1)


def loaded(drive, clock=time.monotonic, sleep=time.sleep):
    """What's in the drive and how to read it: (family, last block, blocks a read, size, cdb)."""
    why = ready(drive, clock, sleep)
    if why:
        raise Refused(f"no disc is ready: {why}")
    config, _ = drive.ask([0x46, 2, 0, 0, 0, 0, 0, 0, 8, 0], 8, "current disc type")
    kind = family(number(config, 6, 2)) if len(config) >= 8 else None
    if not kind:
        raise Refused("the drive names no disc type this program can time")
    capacity, why = drive.ask([0x25, *[0] * 9], 8, "READ CAPACITY")
    if why:
        raise Refused(f"the disc's size: {why}")
    last = number(capacity, 0, 4)
    if last < 3000:
        raise Refused("the disc is blank or too short to time")
    # 27 and 31 blocks both stay under 64 KB, which every Linux adapter takes in one transfer.
    if kind == "CD":
        return kind, last, 27, 2352, read_cd(0, 0)
    return kind, last, 31, 2048, read_10


def try_disc(drive, clock=time.monotonic, seconds=8):
    """Time three places on the disc, and on a CD ask for C2 pointers. Returns profile rows."""
    kind, last, blocks, size, cdb = loaded(drive, clock)
    rows, before = [], page_2a(drive)
    disc = f"{kind}, {last + 1} blocks"

    def row(name, value, note=""):
        rows.append((name, value, "measured", "drive_baseline.py", disc, "1", note))

    for label, part in (("2%", 0.02), ("50%", 0.5), ("90%", 0.9)):
        speed, why = timed(drive, int(last * part), last, blocks, size, cdb, seconds, clock)
        name = f"read speed, {label} of the way through"
        if speed:
            row(name, f"{speed / ONE_X[kind]:.1f}x")
        else:
            rows.append((name, "", "unknown", "drive_baseline.py", disc, "1", f"not timed: {why}"))
    after = page_2a(drive, "mode page 2A, after reading")
    if before and after and kind == "CD":
        was, now = (f"{page['now'] * 1000 / ONE_X['CD']:.1f}x" for page in (before, after))
        note = "what it declares, not what it reads"
        name = "declared read speed, before and after"
        rows.append((name, f"{was}, {now}", "reported", "the drive itself", disc, "1", note))
    if kind == "CD":
        rows.extend(pointers(drive, last // 2, disc))
    return rows


def watch(drive, minutes, clock=time.monotonic, say=print):
    """Read one part of the disc again and again, and note the speed every WATCH_EVERY seconds.

    The first WATCH_EVERY seconds aren't counted: a disc spinning up is slow on any drive, and would
    look like a drive that speeds up later. Returns profile rows and the table. The part is a small share of the disc, so a change of
    speed isn't the disc's own faster edge, and larger than a drive's cache.
    """
    kind, last, blocks, size, cdb = loaded(drive, clock)
    low = last // 2
    high = min(last, low + (10_000 if kind == "CD" else 50_000))
    lines, speeds, at = [], [], low
    begun = since = clock()
    counted, why, warm = 0, None, False
    while not warm or since - begun < minutes * 60:
        data, why = drive.ask(cdb(at, blocks), blocks * size)
        if why:
            lines.append(f"  {clock() - begun:5.0f} s  stopped: {why}")
            break
        counted += len(data)
        at = at + blocks if at + 2 * blocks <= high else low
        now = clock()
        if not warm:
            if now - begun >= WATCH_EVERY:
                warm, begun, since, counted = True, now, now, 0
        elif now - since >= WATCH_EVERY:
            speeds.append(counted / (now - since) / ONE_X[kind])
            page = page_2a(drive) if kind == "CD" else None
            says = f"  declares {page['now'] * 1000 / ONE_X['CD']:.1f}x" if page else ""
            lines.append(f"  {now - begun:5.0f} s  {speeds[-1]:5.1f}x{says}")
            say(lines[-1])
            since, counted = clock(), 0
    name = f"read speed at one place, over {minutes:g} min"
    disc = f"{kind}, {last + 1} blocks"
    if len(speeds) < 2:
        note = f"not timed: {why or 'too short a time'}"
        return [(name, "", "unknown", "drive_baseline.py", disc, "1", note)], lines
    value = f"{speeds[0]:.1f}x at first, {speeds[-1]:.1f}x at the end"
    note = f"between {min(speeds):.1f}x and {max(speeds):.1f}x"
    note += f", after {WATCH_EVERY} s to spin up"
    note += f"; stopped early: {why}" if why else ""
    return [(name, value, "measured", "drive_baseline.py", disc, "1", note)], lines


def pointers(drive, at, disc):
    """Does READ CD hand over C2 pointers, alone and with raw sub-channel?"""
    plain, unread = drive.ask(read_cd(0, 0)(at, 1), 2352)
    rows = []
    for name, sub, size in (("alone", 0, 2646), ("with raw sub-channel", 1, 2742)):
        data, why = drive.ask(read_cd(1, sub)(at, 1), size, f"one block with C2 pointers, {name}")
        if why:
            value = why
        elif len(data) < size:
            value = f"short: {len(data)} of {size} bytes"
        elif unread:
            value = f"accepted; the plain read failed, so not compared: {unread}"
        elif data[:2352] != plain:
            value = "accepted, but the block differed from a plain read"
        else:
            value = "accepted"
        note = "whether the pointers are there and right is a separate test"
        source = "drive_baseline.py"
        rows.append((f"C2 pointers {name}", value, "measured", source, disc, "1", note))
    return rows


def dump(data):
    """Hex and text, sixteen bytes a line, with all-zero ends cut."""
    kept = data.rstrip(b"\0")
    lines = []
    for at in range(0, len(kept), 16):
        part = kept[at : at + 16]
        shown = "".join(chr(b) if 32 <= b < 127 else "." for b in part)
        lines.append(f"  {at:03x}  {part.hex(' '):<47}  {shown}")
    if len(kept) < len(data):
        lines.append(f"  (zero from here to byte {len(data)})")
    return lines


def report(drive, name, found, watched=()):
    lines = [name, ""]
    lines += ["Features the drive lists. Current means it applies to the disc in the drive.", ""]
    for code, (current, _) in sorted(found.items()):
        lines.append(f"  {code:04X}  {FEATURES.get(code, '-'):<28}{'current' if current else ''}")
    if watched:
        lines += ["", "Read speed at one place, by seconds from the start:", *watched]
    for label, cdb, data, why in drive.replies:
        lines += ["", f"{label}: {cdb.hex(' ')}"]
        lines += [f"  {why}"] if why else dump(drive.masked(data))
    return "\n".join(lines) + "\n"


def profile(rows):
    """The profile as tab-separated text, with the open questions listed as unknown."""
    head = ("property", "value", "status", "source", "disc", "runs", "note")
    rest = [(name, "", "unknown", "", "", "0", f"test: {how}") for name, how in UNKNOWN]
    return "".join("\t".join(line) + "\n" for line in [head, *rows, *rest])


def main(arguments=None, open_drive=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("device", help="the drive, such as /dev/sr0")
    parser.add_argument("--disc", action="store_true", help="also time the disc that is in")
    parser.add_argument("--watch", type=float, metavar="MINUTES", help="time one place this long")
    parser.add_argument("--out", type=pathlib.Path, help="the folder to write to")
    options = parser.parse_args(arguments)
    if not re.fullmatch(r"/dev/sr\d+", os.path.realpath(options.device)):
        print("Name the drive as /dev/sr0 or similar. This program won't use /dev/sgN.")
        return 2
    out = options.out or pathlib.Path.home() / "Downloads" / "output-drive-baseline"
    try:
        out.mkdir(parents=True, exist_ok=True)  # before the tests, so none is run for nothing
    except OSError as error:
        print(f"Couldn't make the folder {out}: {os.strerror(error.errno)}.")
        return 1
    fd = None
    try:
        if open_drive is None:
            fd = os.open(options.device, os.O_RDONLY | os.O_NONBLOCK)
            open_drive = kernel_sender(fd)
        drive = Drive(open_drive)
        rows, found, name = declare(drive)
        watched = []
        try:
            if options.watch:  # first, while the disc is freshly loaded
                print(f"Reading one part of the disc for {options.watch:g} min.")
                more, watched = watch(drive, options.watch)
                rows += more
            if options.disc:
                print("Reading the disc for about 25 seconds.")
                rows += try_disc(drive)
        except Refused as error:
            print(f"The disc wasn't tested: {error}.")
    except Refused as error:
        print(f"Stopped: {error}.")
        return 1
    except OSError as error:
        hint = " Put your user in the group that owns it." if error.errno == errno.EACCES else ""
        print(f"Couldn't open {options.device}: {os.strerror(error.errno)}.{hint}")
        return 1
    finally:
        if fd is not None:
            os.close(fd)
    slug = re.sub(r"[^A-Za-z0-9.]+", "-", name).strip("-")
    stamp = f"{datetime.datetime.now(datetime.UTC):%Y%m%dT%H%M%SZ}"
    for file, content in (
        (out / f"{slug}-{stamp}-baseline.txt", report(drive, name, found, watched)),
        (out / f"{slug}-{stamp}-profile.tsv", profile(rows)),
    ):
        with file.open("x", encoding="utf-8") as handle:  # "x" fails rather than replace a file
            handle.write(content)
        print(f"Wrote {file}")
    print("The names say when you ran this: rename them before you share them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
