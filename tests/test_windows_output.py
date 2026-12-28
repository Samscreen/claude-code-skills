"""A shipped script's output survives a pipe on Windows, whose code page lacks many characters."""

import os
import subprocess
import sys
import wave
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills"


@pytest.mark.parametrize(
    ("script", "arguments", "prints"),
    [
        ("manufacturing/scripts/glossary.py", ["show", "WLD-fillet-weld"], "\u7f1d"),
        ("optical-discs/scripts/compare_reads.py", ["c \u03a9.wav", "c \u03a9.wav"], "\u03a9"),
    ],
)
def test_a_script_prints_what_the_old_windows_code_page_lacks(tmp_path, script, arguments, prints):
    with wave.open(str(tmp_path / "c \u03a9.wav"), "wb") as file:
        file.setnchannels(2)
        file.setsampwidth(2)
        file.setframerate(44100)
        file.writeframes(bytes(44100 * 4))
    run = subprocess.run(
        [sys.executable, str(SKILLS / script), *arguments],
        cwd=tmp_path,
        env={**os.environ, "PYTHONIOENCODING": "cp1252"},
        capture_output=True,
        check=False,
    )
    assert "UnicodeEncodeError" not in run.stderr.decode("utf-8", "replace")
    assert prints in run.stdout.decode("utf-8")
