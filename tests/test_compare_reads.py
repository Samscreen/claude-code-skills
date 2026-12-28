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
    said = capsys.readouterr().out
    assert f"1 of 8 possible mixes reach {crc(RIGHT)}" in said
    right = [crc(RIGHT[n * compare.SECOND : (n + 1) * compare.SECOND]) for n in (0, 1, 3)]
    assert "made of 0:00 {}, 0:01 {}, 0:03 {}".format(*right) in said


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


def ffmpeg(monkeypatch, form):
    """Stand in for ffprobe, which names the file's form, and ffmpeg, which decodes it."""
    asked = []

    def run(command, **options):
        asked.append(command)
        said = form if command[0] == "ffprobe" else RIGHT
        return subprocess.CompletedProcess(command, 0, stdout=said)

    monkeypatch.setattr(compare.subprocess, "run", run)
    return asked


@pytest.mark.parametrize("form", ["s16,44100,2\n", "s16p,44100,2\n"])
def test_other_formats_go_through_ffmpeg_and_a_name_is_never_an_option(monkeypatch, form):
    asked = ffmpeg(monkeypatch, form)
    assert compare.audio("-y.flac") == RIGHT
    assert [command[0] for command in asked] == ["ffprobe", "ffmpeg"]
    assert all("file:-y.flac" in command and "-y.flac" not in command for command in asked)


@pytest.mark.parametrize("form", ["s32,44100,2\n", "s16,48000,2\n", "s16,44100,1\n", ""])
def test_a_file_that_is_not_cd_audio_is_refused_not_converted(monkeypatch, form):
    asked = ffmpeg(monkeypatch, form)
    with pytest.raises(compare.Unusable, match="isn't CD audio"):
        compare.audio("read.flac")
    assert len(asked) == 1


@pytest.mark.parametrize(
    ("error", "says"),
    [
        (FileNotFoundError(), "ffmpeg isn't installed"),
        (subprocess.CalledProcessError(1, "ffmpeg", stderr=b"bad data"), "bad data"),
        (subprocess.CalledProcessError(1, "ffprobe", stderr="no such file"), "no such file"),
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


@pytest.mark.parametrize(("keep", "says"), [(300_000, "holds less audio"), (0, "is empty or cut")])
def test_a_file_cut_short_is_refused_by_name(tmp_path, capsys, keep, says):
    whole, cut = files(tmp_path, RIGHT, RIGHT)
    Path(cut).write_bytes(Path(cut).read_bytes()[:keep])
    assert compare.main([whole, cut]) == 1
    out = capsys.readouterr().out
    assert says in out and cut in out
