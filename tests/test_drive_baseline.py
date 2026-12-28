"""The drive baseline script asks and reads only, masks the serial number, and labels each claim."""

import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "optical-discs"
    / "scripts"
    / "drive_baseline.py"
)
SERIAL = b"EXAMPLE12345"
# Firmware, region, blanking, writing, mode changes, speed and tray commands.
CHANGES_SOMETHING = (0x3B, 0xA3, 0x04, 0xA1, 0x2A, 0x2E, 0xAA, 0x55, 0xBB, 0xB6, 0x1B, 0x1E)


def load():
    spec = importlib.util.spec_from_file_location("drive_baseline", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


baseline = load()


def feature(code, payload, current=True):
    return code.to_bytes(2, "big") + bytes([3 if current else 2, len(payload)]) + payload


def configuration(profile, *listed):
    body = bytes(2) + profile.to_bytes(2, "big") + b"".join(listed)
    return len(body).to_bytes(4, "big") + body


class FakeDrive:
    """Answers as a drive would, and keeps every command it was sent."""

    def __init__(self, profile=0x08, serial=SERIAL, refuse=(), kind=5, changed=0, c2=b"\0" * 294):
        self.profile, self.serial, self.refuse, self.kind = profile, serial, refuse, kind
        self.changed, self.c2, self.sent = changed, c2, []

    def __call__(self, cdb, length):
        cdb = bytes(cdb)
        self.sent.append(cdb)
        if self.changed:
            self.changed -= 1
            return b"", "refused, sense 6/28/00"
        if cdb[0] in self.refuse:
            return b"", "refused, sense 5/20/00"
        reply = self.answer(cdb, length)
        return reply[:length].ljust(length, b"\0"), None  # a drive's padding looks like zeros

    def answer(self, cdb, length):
        profiles = b"\0\x08\1\0" + b"\0\x10\0\0" + b"\0\x40\0\0"
        listed = [feature(0, profiles), feature(0x1E, b"\3\0\0\0"), feature(0x108, self.serial)]
        page = bytes([0x2A, 18, 0, 0, 0, 0x02, 0, 0]) + (7056).to_bytes(2, "big") + bytes(4)
        page += (2470).to_bytes(2, "big")
        answers = {
            0x12: bytes([self.kind, 0x80, 5, 2, 91, 0, 0, 0])
            + b"EXAMPLE BD-RE  DEMO-1   1.02"
            + self.serial,
            0x46: configuration(self.profile, *(listed if cdb[1] == 0 else [])),
            0x5A: bytes(8) + page,
            0x25: (300_000).to_bytes(4, "big") + (2048).to_bytes(4, "big"),
            0xBE: b"\7" * 2352 + self.c2,
        }
        return answers.get(cdb[0], b"")


class Clock:
    """Each look at the clock is a tenth of a second later than the last."""

    def __init__(self):
        self.now = 0.0

    def __call__(self):
        self.now += 0.1
        return self.now


def rows_of(rows):
    return {row[0]: row[1:] for row in rows}


def run(tmp_path, capsys, fake, *arguments):
    status = baseline.main(["/dev/sr0", "--out", str(tmp_path), *arguments], open_drive=fake)
    files = sorted(tmp_path.iterdir())
    return status, capsys.readouterr().out, [f.read_text(encoding="utf-8") for f in files]


def test_nothing_on_the_list_changes_a_drive_or_a_disc():
    assert not set(baseline.ALLOWED) & set(CHANGES_SOMETHING)


@pytest.mark.parametrize("opcode", CHANGES_SOMETHING)
def test_a_command_off_the_list_is_never_sent(opcode):
    fake = FakeDrive()
    with pytest.raises(baseline.Refused, match="not on this program's list"):
        baseline.Drive(fake).ask([opcode, 0, 0, 0, 0, 0], 0)
    assert fake.sent == []


def test_a_whole_run_sends_only_listed_commands(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(baseline.time, "monotonic", Clock())
    monkeypatch.setattr(baseline.try_disc, "__defaults__", (Clock(), 8))
    fake = FakeDrive()
    status, _, files = run(tmp_path, capsys, fake, "--disc")
    assert status == 0 and len(files) == 2
    assert {cdb[0] for cdb in fake.sent} <= set(baseline.ALLOWED)
    assert 0xBE in {cdb[0] for cdb in fake.sent}


def test_the_serial_number_is_masked_wherever_it_appears(tmp_path, capsys):
    _, said, files = run(tmp_path, capsys, FakeDrive())
    everything = said + "".join(files) + "".join(f.name for f in tmp_path.iterdir())
    assert "EXAMPLE12345" not in everything.replace("\n", "")
    assert SERIAL.hex(" ") not in everything
    assert "2a 2a 2a 2a" in files[0]


def test_a_drive_that_names_no_serial_gets_a_warning(tmp_path, capsys):
    _, said, _ = run(tmp_path, capsys, FakeDrive(serial=b""))
    assert "none was masked" in said


def test_padding_after_the_reply_does_not_hide_the_disc_list():
    rows, found, name = baseline.declare(baseline.Drive(FakeDrive()))
    assert rows_of(rows)["disc families"][0] == "CD, DVD, BD"
    assert set(found) == {0, 0x1E, 0x108}
    assert name == "EXAMPLE BD-RE DEMO-1 1.02"


def test_what_the_drive_says_is_reported_and_both_c2_answers_are_kept():
    rows = rows_of(baseline.declare(baseline.Drive(FakeDrive()))[0])
    assert {row[1] for row in rows.values()} == {"reported"}
    assert rows["C2 pointers, feature 001E"][0] == "yes"
    assert rows["C2 pointers, mode page 2A"][0] == "no"
    assert rows["accurate stream, mode page 2A"][0] == "yes"


def test_a_drive_that_answers_little_still_gets_a_profile(tmp_path, capsys):
    status, _, files = run(tmp_path, capsys, FakeDrive(refuse=(0x46, 0x5A, 0xAC)))
    assert status == 0
    assert "refused, sense 5/20/00" in files[0]
    assert "mode page 2A" not in files[1]


def test_a_disc_changed_notice_is_asked_again():
    fake = FakeDrive(changed=1)
    data, why = baseline.Drive(fake).ask([0x12, 0, 0, 0, 96, 0], 96)
    assert why is None and data[0] == 5 and len(fake.sent) == 2


@pytest.mark.parametrize(
    ("fake", "says"),
    [(FakeDrive(kind=0), "doesn't say it's a CD"), (FakeDrive(refuse=(0x12,)), "optical drive")],
)
def test_a_device_that_is_not_an_optical_drive_is_refused(tmp_path, capsys, fake, says):
    status, said, files = run(tmp_path, capsys, fake)
    assert status == 1 and says in said and files == []


@pytest.mark.parametrize("device", ["/dev/sg0", "/dev/sda", "/dev/sr0x", "disc.iso"])
def test_only_the_filtered_device_file_is_accepted(device, capsys):
    fake = FakeDrive()
    assert baseline.main([device], open_drive=fake) == 2
    assert fake.sent == [] and "/dev/sgN" in capsys.readouterr().out


def test_reads_are_timed_after_the_disc_spins_up():
    speed, why = baseline.timed(
        baseline.Drive(FakeDrive()), 0, 300_000, 27, 2352, baseline.read_cd(0, 0), 8, Clock()
    )
    # One read of 27 blocks per tick of a tenth of a second.
    assert why is None and speed == pytest.approx(27 * 2352 / 0.1, rel=0.05)


@pytest.mark.parametrize(
    ("profile", "opcode", "size"), [(0x08, 0xBE, 2352), (0x10, 0x28, 2048), (0x40, 0x28, 2048)]
)
def test_each_kind_of_disc_is_timed_at_three_places(profile, opcode, size):
    fake = FakeDrive(profile=profile)
    rows = baseline.try_disc(baseline.Drive(fake), Clock())
    speeds = [row for row in rows if row[0].startswith("read speed")]
    assert len(speeds) == 3 and all(row[2] == "measured" for row in speeds)
    x = baseline.ONE_X[baseline.family(profile)]
    blocks = 27 if size == 2352 else 31
    assert float(speeds[0][1][:-1]) == pytest.approx(blocks * size / 0.1 / x, abs=0.06)
    starts = [int.from_bytes(c[2:6], "big") for c in fake.sent if c[0] == opcode]
    assert min(starts) == 6000 and max(starts) >= 270_000


def test_the_declared_speed_is_kept_apart_from_the_measured_one():
    rows = rows_of(baseline.try_disc(baseline.Drive(FakeDrive()), Clock()))
    value, status, *_, note = rows["declared read speed, before and after"]
    assert (value, status) == (
        "14.0x, 14.0x",
        "reported",
    ) and note == "what it declares, not what it reads"


def test_a_read_that_fails_is_reported_not_timed():
    rows = rows_of(baseline.try_disc(baseline.Drive(FakeDrive(refuse=(0xBE,))), Clock()))
    value, status, *_, note = rows["read speed, 2% of the way through"]
    assert (value, status, note) == ("", "unknown", "not timed: refused, sense 5/20/00")
    assert rows["C2 pointers alone"][0] == "refused, sense 5/20/00"


def test_a_short_disc_is_never_read_past_its_end():
    fake = FakeDrive()
    read = baseline.read_cd(0, 0)
    speed, why = baseline.timed(baseline.Drive(fake), 900, 1000, 27, 2352, read, 8, Clock())
    assert speed is None and "ended before" in why
    assert max(int.from_bytes(cdb[2:6], "big") for cdb in fake.sent) + 27 <= 1000


@pytest.mark.parametrize(
    ("fake", "says"),
    [
        (FakeDrive(refuse=(0x00,)), "no disc is ready"),
        (FakeDrive(profile=0), "names no disc type"),
        (FakeDrive(refuse=(0x25,)), "the disc's size"),
    ],
)
def test_no_usable_disc_still_leaves_the_declared_profile(tmp_path, capsys, fake, says):
    status, said, files = run(tmp_path, capsys, fake, "--disc")
    assert status == 0 and says in said
    assert "measured" not in files[1]


def test_what_was_not_tested_stays_unknown(tmp_path, capsys):
    _, _, files = run(tmp_path, capsys, FakeDrive())
    lines = [line.split("\t") for line in files[1].splitlines()]
    assert lines[0] == ["property", "value", "status", "source", "disc", "runs", "note"]
    assert {len(line) for line in lines} == {7}
    unknown = [line for line in lines if line[2] == "unknown"]
    assert len(unknown) == len(baseline.UNKNOWN) and all(line[1] == "" for line in unknown)


def test_every_shipped_profile_has_the_form_the_script_writes():
    assets = SCRIPT.parent.parent / "assets"
    shipped = sorted(assets.glob("profile-*.tsv"))
    assert shipped
    header = baseline.profile([]).splitlines()[0]
    for path in shipped:
        head, *lines = path.read_text(encoding="utf-8").splitlines()
        assert head == header
        for line in lines:
            name, value, status, source, _, runs, note = line.split("\t")
            assert status in {"measured", "reported", "wrong here", "unknown"}, name
            assert value or status != "measured", name
            assert source or status == "unknown", name
            assert note or status != "wrong here", name


def test_a_filled_in_profile_is_never_replaced(tmp_path, capsys, monkeypatch):
    class Stopped(baseline.datetime.datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 26, 14, 5, tzinfo=tz)

    monkeypatch.setattr(baseline.datetime, "datetime", Stopped)
    run(tmp_path, capsys, FakeDrive())
    with pytest.raises(FileExistsError):
        run(tmp_path, capsys, FakeDrive())


def test_watching_one_place_shows_a_drive_that_speeds_up_later():
    clock = Clock()
    fake = FakeDrive()
    slow = 40  # for this many seconds, each read takes three times as long

    def send(cdb, length):
        if cdb[0] == 0xBE and clock.now < slow:
            clock.now += 0.2
        return fake(cdb, length)

    said = []
    rows, lines = baseline.watch(baseline.Drive(send), 1, clock, said.append)
    name, value, status, *_, note = rows[0]
    speeds = [float(line.split("s")[1].split("x")[0]) for line in lines]
    assert name == "read speed at one place, over 1 min" and status == "measured"
    assert speeds[-1] == pytest.approx(3 * speeds[0], rel=0.15)
    assert value == f"{speeds[0]:.1f}x at first, {speeds[-1]:.1f}x at the end"
    assert f"between {speeds[0]:.1f}x" in note and said == lines
    assert all("declares 14.0x" in line for line in lines)


def test_a_disc_spinning_up_is_not_a_drive_that_speeds_up_later():
    clock, fake = Clock(), FakeDrive()

    def send(cdb, length):
        if cdb[0] == 0xBE and clock.now < 9:
            clock.now += 1
        return fake(cdb, length)

    rows, lines = baseline.watch(baseline.Drive(send), 1, clock, lambda line: None)
    speeds = {line.split("s")[1].split("x")[0].strip() for line in lines}
    assert len(speeds) == 1 and "after 10 s to spin up" in rows[0][-1]


def waiting(fake, refusals, why="refused, sense 2/04/01"):
    """The same drive, whose first answers to TEST UNIT READY are this refusal."""
    left = [refusals]

    def send(cdb, length):
        if cdb[0] == 0 and left[0]:
            left[0] -= 1
            return b"", why
        return fake(cdb, length)

    return send


def test_a_disc_just_loaded_is_waited_for():
    naps = []
    drive = baseline.Drive(waiting(FakeDrive(), 5))
    assert baseline.loaded(drive, Clock(), naps.append)[0] == "CD"
    assert naps == [1] * 5


@pytest.mark.parametrize(
    ("why", "naps"),
    [("refused, sense 2/3a/00", 0), ("refused, sense 2/04/01", 7)],  # no disc; never ready
)
def test_the_wait_ends(why, naps):
    slept, clock = [], Clock()

    def sleep(seconds):
        slept.append(seconds)
        clock.now += 9

    with pytest.raises(baseline.Refused, match=why):
        baseline.loaded(baseline.Drive(waiting(FakeDrive(), 99, why)), clock, sleep)
    assert len(slept) == naps


def test_a_read_that_returns_nothing_is_not_a_speed():
    speed, why = baseline.timed(
        baseline.Drive(lambda cdb, length: (b"", None)),
        0,
        9999,
        27,
        2352,
        baseline.read_cd(0, 0),
        8,
        Clock(),
    )
    assert speed is None and why == "a read returned nothing"


def test_c2_after_a_failed_plain_read_is_not_called_the_same():
    fake = FakeDrive()

    def send(cdb, length):
        return (b"", "refused, sense 3/11/00") if length == 2352 else fake(cdb, length)

    rows = baseline.pointers(baseline.Drive(send), 100, "CD")
    assert all("the plain read failed, so not compared" in row[1] for row in rows)


def test_a_folder_that_cannot_be_made_stops_before_the_drive_is_asked(tmp_path, capsys):
    (tmp_path / "taken").write_text("a file, not a folder")
    fake = FakeDrive()
    status = baseline.main(["/dev/sr0", "--out", str(tmp_path / "taken")], open_drive=fake)
    assert status == 1 and fake.sent == []
    assert "Couldn't make the folder" in capsys.readouterr().out


@pytest.mark.parametrize(("profile", "opcode"), [(0x08, 0xBE), (0x40, 0x28)])
def test_watching_stays_in_one_part_and_sends_only_listed_commands(profile, opcode):
    fake = FakeDrive(profile=profile)
    baseline.watch(baseline.Drive(fake), 3, Clock(), lambda line: None)
    places = [int.from_bytes(cdb[2:6], "big") for cdb in fake.sent if cdb[0] == opcode]
    assert min(places) == 150_000 and max(places) < 150_000 + 50_000
    assert places.count(150_000) > (1 if profile == 0x08 else 0)
    assert {cdb[0] for cdb in fake.sent} <= set(baseline.ALLOWED)


def test_watching_a_read_that_fails_is_unknown_not_a_speed():
    rows, lines = baseline.watch(baseline.Drive(FakeDrive(refuse=(0xBE,))), 1, Clock())
    assert rows[0][1:3] == ("", "unknown") and "refused, sense 5/20/00" in rows[0][-1]
    assert "stopped: refused" in lines[0]


def test_the_watch_lands_in_both_files(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(baseline.watch, "__defaults__", (Clock(), print))
    status, said, files = run(tmp_path, capsys, FakeDrive(), "--watch", "1")
    assert status == 0 and "for 1 min" in said
    assert "Read speed at one place, by seconds from the start:" in files[0]
    assert "rename them before you share them" in said
    assert "read speed at one place, over 1 min" in files[1]


def test_the_optional_features_a_blu_ray_writer_lists_have_names():
    codes = (0x04, 0x20, 0x21, 0x23, 0x26, 0x2C, 0x33, 0x37, 0x38, 0x103, 0x105, 0x10A, 0x10B)
    assert [code for code in codes if code not in baseline.FEATURES] == []


@pytest.mark.parametrize(
    ("errors", "sub", "flags"), [(0, 0, [0xF8, 0]), (1, 0, [0xFA, 0]), (0, 1, [0xF8, 1])]
)
def test_the_error_and_sub_channel_bits_sit_where_the_standard_puts_them(errors, sub, flags):
    assert baseline.read_cd(errors, sub)(0x010203, 5) == [0xBE, 0, 0, 1, 2, 3, 0, 0, 5, *flags, 0]
