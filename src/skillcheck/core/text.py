"""Characters that show one thing and do another, and text from outside made safe to print."""

import re
from pathlib import Path

# Characters that render as nothing or reorder the text around them, so what a reviewer sees
# differs from what an agent reads: zero-width characters and joiners, bidirectional controls
# (the Trojan Source attack, CVE-2021-42574), the byte-order mark, the soft hyphen, letters drawn
# as blanks (Hangul fillers, Khmer inherent vowels, the grapheme joiner), and Unicode
# tag characters and variation selectors, which can each carry a whole hidden instruction.
# `skills_hook.py` holds a copy, since it runs without this package, and a test keeps the two
# the same.
HIDDEN = re.compile(
    "[\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f"
    "\u3164\ufe00-\ufe0f\ufeff\uffa0\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
)
# Control characters a terminal, a log viewer or an issue acts on rather than shows: escape
# sequences, carriage returns that overwrite a line, and newlines that forge one. A tab is shown.
CONTROL = re.compile("[\x00-\x08\x0a-\x1f\x7f-\x9f]")


def read(path: Path) -> tuple[str, bool] | None:
    """A file's words, and whether it's UTF-8, or None for a file that isn't text.

    A check that skipped every file UTF-8 can't read would pass a name or an instruction hidden
    beside one stray byte. So a file with no zero byte is read with its stray bytes replaced, and
    one that starts with a UTF-16 mark as UTF-16.
    """
    data = path.read_bytes()
    try:
        return data.decode("utf-8"), True
    except UnicodeDecodeError:
        pass
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return data.decode("utf-16"), False
        except UnicodeDecodeError:
            return None
    return None if b"\0" in data else (data.decode("utf-8", errors="replace"), False)


def printable(text: str) -> str:
    """Text from outside the repository, with its control and hidden characters spelled out.

    A server's error, a model's file path and an archive's entry name can each carry them, and
    each is printed, posted as an issue or read by an agent.
    """
    text = HIDDEN.sub(lambda m: f"<U+{ord(m.group()):04X}>", text)
    return CONTROL.sub(lambda m: f"\\x{ord(m.group()):02x}", text)
