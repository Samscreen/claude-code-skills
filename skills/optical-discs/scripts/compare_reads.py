#!/usr/bin/env python3
"""Show which seconds differ between several rips of the same CD track.

    python3 compare_reads.py read1.flac read2.flac read3.flac
    python3 compare_reads.py --want 1A2B3C4D read*.flac

It reads the files and writes nothing. --want takes the plain CRC-32 of the track's audio from a
source you trust, such as another person's EAC or cyanrip log, and says which mix of these reads,
second by second, reaches it. An AccurateRip number is a different sum and never matches. It needs
Python 3.11 or later. CD-quality WAV files need nothing else; any other kind needs ffmpeg.
"""

import argparse
import collections
import io
import itertools
import math
import subprocess
import sys
import wave
import zlib

SECOND = 44100 * 4  # bytes: 16-bit stereo, which is also 75 CD sectors
MOST_MIXES = 5000  # past this it takes too long, and each try adds a chance of a lucky match


class Unusable(Exception):
    """These files can't be compared."""


def audio(path):
    """The file's samples: 16-bit, stereo, 44,100 a second."""
    if path.lower().endswith(".wav"):
        try:
            file = wave.open(path, "rb")
        except EOFError:
            raise Unusable(f"{path} is empty or cut short") from None
        with file:
            if file.getparams()[:3] != (2, 2, 44100):
                raise Unusable(f"{path} isn't CD audio: 16-bit, stereo, 44,100 samples a second")
            read = file.readframes(file.getnframes())
        if len(read) != file.getnframes() * 4:
            raise Unusable(f"{path} is cut short: it holds less audio than it says")
        return read
    probe = ["ffprobe", "-v", "error", "-select_streams", "a:0", "-of", "csv=p=0"]
    probe += ["-show_entries", "stream=sample_fmt,sample_rate,channels", f"file:{path}"]
    command = ["ffmpeg", "-v", "error", "-i", f"file:{path}", "-map", "0:a:0", "-f", "s16le", "-"]
    try:
        form = subprocess.run(probe, check=True, capture_output=True, text=True).stdout.strip()
        if form not in ("s16,44100,2", "s16p,44100,2"):
            raise Unusable(f"{path} isn't CD audio: 16-bit, stereo, 44,100 samples a second")
        return subprocess.run(command, check=True, capture_output=True).stdout
    except FileNotFoundError:
        raise Unusable("ffmpeg isn't installed. Install it, or give WAV files") from None
    except subprocess.CalledProcessError as error:
        said = error.stderr if isinstance(error.stderr, str) else error.stderr.decode("utf-8", "replace")
        raise Unusable(f"{path}: {said.strip()}") from None


def seconds(reads):
    """For each second, how many reads gave each version of it."""
    if len({len(read) for read in reads}) > 1:
        raise Unusable("the files differ in length: are they one track, at one read offset?")
    if not reads[0]:
        raise Unusable("the files hold no audio")
    starts = range(0, len(reads[0]), SECOND)
    return [collections.Counter(read[at : at + SECOND] for read in reads) for at in starts]


def mixes(votes):
    """How many whole tracks these seconds can make."""
    return math.prod(len(vote) for vote in votes)


def reaching(votes, want):
    """Those of the tracks that have the wanted CRC-32, each as its seconds."""
    found = []
    for pick in itertools.product(*votes):
        crc = 0
        for part in pick:
            crc = zlib.crc32(part, crc)
        if crc == want:
            found.append(pick)
    return found


def main(arguments=None):
    # A pipe on Windows would otherwise take the old code page, and stop at the first character
    # it lacks.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("files", nargs="+")
    parser.add_argument("--want", type=lambda text: int(text, 16), help="a trusted CRC-32, in hex")
    options = parser.parse_args(arguments)
    if len(options.files) < 2:
        parser.error("give two files or more")
    try:
        reads = [audio(path) for path in options.files]
        votes = seconds(reads)
    except (Unusable, OSError, wave.Error) as error:
        print(f"Stopped: {error}.")
        return 1
    whole = [zlib.crc32(read) for read in reads]
    for path, crc in zip(options.files, whole, strict=True):
        print(f"{crc:08X}  {path}")
    disputed = [n for n, vote in enumerate(votes) if len(vote) > 1]
    print(f"\n{len(disputed)} of {len(votes)} seconds differ")
    for n in disputed:
        counts = ", ".join(f"{zlib.crc32(part):08X} x{c}" for part, c in votes[n].most_common())
        print(f"  {n // 60}:{n % 60:02d}  {counts}")
    if options.want is not None:
        if options.want in whole:
            print(f"\nA read already has {options.want:08X}: use that one.")
        elif mixes(votes) > MOST_MIXES:
            print(f"\n{mixes(votes)} mixes are possible: too many to try, or to trust.")
        else:
            found = reaching(votes, options.want)
            print(f"\n{len(found)} of {mixes(votes)} possible mixes reach {options.want:08X}")
            for pick in found:
                parts = (f"{n // 60}:{n % 60:02d} {zlib.crc32(pick[n]):08X}" for n in disputed)
                print("  made of " + ", ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
