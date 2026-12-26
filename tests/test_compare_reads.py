"""compare_reads.py finds the seconds that differ, and a right copy mixed from wrong ones."""

import importlib.util
import subprocess
import sys
import wave
import zlib
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "optical-discs"
    / "scripts"
    / "compare_reads.py"
)


def load():
    spec = importlib.util.spec_from_file_location("compare_reads", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


compare = load()
# Three and a half seconds, each unlike the others.
RIGHT = b"".join(bytes([n]) * compare.SECOND for n in (1, 2, 3)) + b"\4" * (compare.SECOND // 2)


def damaged(*places):
    """The right audio with one byte changed in each of these seconds."""
    data = bytearray(RIGHT)
    for second in places:
        data[second * compare.SECOND + 100] ^= 0xFF
    return bytes(data)


def wav(folder, name, data, rate=44100):
    path = folder / name
    with wave.open(str(path), "wb") as file:
        file.setnchannels(2)
        file.setsampwidth(2)
        file.setframerate(rate)
        file.writeframes(data)
    return str(path)


def files(folder, *reads):
    return [wav(folder, f"read{n}.wav", data) for n, data in enumerate(reads)]


def crc(data):
    return f"{zlib.crc32(data):08X}"


def test_it_names_the_second_that_differs_and_counts_each_version(tmp_path, capsys):
    paths = files(tmp_path, RIGHT, damaged(2), damaged(2))
    assert compare.main(paths) == 0
    said = capsys.readouterr().out
    assert "1 of 4 seconds differ" in said and "0:02" in said
    assert "x2, " in said and said.count(crc(damaged(2))) == 2


def test_a_right_copy_is_found_among_wrong_reads(tmp_path, capsys):
    paths = files(tmp_path, damaged(0), damaged(1), damaged(3))
    assert compare.main(["--want", crc(RIGHT), *paths]) == 0
    assert f"1 of 8 possible mixes reach {crc(RIGHT)}" in capsys.readouterr().out


def test_no_mix_works_when_every_read_is_wrong_in_the_same_second(tmp_path, capsys):
    paths = files(tmp_path, damaged(1), damaged(0, 1))
    compare.main(["--want", crc(RIGHT), *paths])
    assert "0 of 2 possible mixes" in capsys.readouterr().out


def test_a_read_that_is_already_right_is_named(tmp_path, capsys):
    compare.main(["--want", crc(RIGHT), *files(tmp_path, damaged(1), RIGHT)])
    assert "use that one" in capsys.readouterr().out


def test_too_many_mixes_are_not_tried(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(compare, "MOST_MIXES", 3)
    monkeypatch.setattr(compare, "reaching", lambda *_: pytest.fail("tried them"))
    compare.main(["--want", crc(RIGHT), *files(tmp_path, damaged(0), damaged(1))])
    assert "4 mixes are possible: too many" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("reads", "says"), [((RIGHT, RIGHT[:-4]), "differ in length"), ((b"", b""), "hold no audio")]
)
def test_files_that_cannot_be_compared_are_refused(tmp_path, capsys, reads, says):
    assert compare.main(files(tmp_path, *reads)) == 1
    assert says in capsys.readouterr().out


def test_audio_that_is_not_from_a_cd_is_refused(tmp_path, capsys):
    paths = [wav(tmp_path, f"{n}.wav", RIGHT, rate=48000) for n in "ab"]
    assert compare.main(paths) == 1
    assert "isn't CD audio" in capsys.readouterr().out


def test_other_formats_go_through_ffmpeg_and_a_name_is_never_an_option(monkeypatch):
    asked = []

    def run(command, **options):
        asked.append(command)
        return subprocess.CompletedProcess(command, 0, stdout=RIGHT)

    monkeypatch.setattr(compare.subprocess, "run", run)
    assert compare.audio("-y.flac") == RIGHT
    assert asked[0][asked[0].index("-i") + 1] == "file:-y.flac"


@pytest.mark.parametrize(
    ("error", "says"),
    [
        (FileNotFoundError(), "ffmpeg isn't installed"),
        (subprocess.CalledProcessError(1, "ffmpeg", stderr=b"bad data"), "bad data"),
    ],
)
def test_a_missing_or_failing_ffmpeg_is_explained(monkeypatch, capsys, error, says):
    def run(*_, **__):
        raise error

    monkeypatch.setattr(compare.subprocess, "run", run)
    assert compare.main(["a.flac", "b.flac"]) == 1
    assert says in capsys.readouterr().out


def test_one_file_is_not_a_comparison():
    with pytest.raises(SystemExit):
        compare.main(["a.wav"])
