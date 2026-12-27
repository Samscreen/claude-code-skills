"""Every skill works in any AI tool that reads Agent Skills, not in Claude Code alone.

Codex, Copilot, Cursor, Gemini CLI, Antigravity and opencode read the same folders Claude Code
does. What stops a skill from working there is wording: a tool only Claude Code has, named as if
every agent had it. So two things are held here, for the skills and their modules:

- The line under a router's title, which gets the module opened before an answer, is one text,
  and it names no product's tool.
- A Claude-only feature is named only where the same paragraph, list item or table row says whose
  it is, so a reader in another tool knows to use that tool's own.

The facts and sources are left out: they quote a product's documentation, and name it in the link.
So is the skill carrying the standard: it changes only on its own, and its `other-tools.md` already
says what each Claude-only feature becomes in another tool.
"""

import re
from collections.abc import Callable, Iterator
from pathlib import Path

from skillcheck.core import modules

INDEX = """\
**This page is an index. Before you answer, open the module file below that fits the request \
and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): \
the module holds the facts, versions and checks an answer needs, and this page doesn't."""
OPENING = "**This page is an index."

# What only Claude Code, or claude.ai's sandbox, has: tools by name, variables and paths.
CLAUDE_ONLY = re.compile(
    r"\b(?:AskUserQuestion|TodoWrite|ExitPlanMode|WebFetch|WebSearch)\b"
    r"|\b(?:Read|Edit|Write|Bash|Grep|Glob|Skill|Task|Agent) tool\b"
    r"|\bCLAUDE_[A-Z_]+\b"
    r"|/mnt/(?:skills|user-data)\b"
    r"|^!`"
)
OWNER = re.compile(r"Claude|claude\.ai")
LEFT_OUT = ("Facts", "Sources")

Add = Callable[[str, str, str], None]


def check(root: Path, skill_dir: Path, add: Add, *, required: bool) -> None:
    """Hold one skill to both rules; ``required`` asks a router for its opening line."""
    page = skill_dir / "SKILL.md"
    where = page.relative_to(root).as_posix()
    if modules.router(skill_dir) is not None:
        lines = page.read_text(encoding="utf-8").splitlines()
        opening = next((line for line in lines if line.startswith(OPENING)), None)
        if opening != INDEX and (required or opening is not None):
            add(
                where,
                "any-agent",
                "its opening line differs from the one every router shares, in "
                "src/skillcheck/core/any_agent.py; copy it from there",
            )
    for path in (page, *sorted((skill_dir / "references").glob("*.md"))):
        for number, name in _unowned(path.read_text(encoding="utf-8")):
            add(
                f"{path.relative_to(root).as_posix()}:{number}",
                "any-agent",
                f"{name!r} is Claude's own; say what to do in any AI tool, or say in the same "
                "paragraph that it's Claude's",
            )


def _unowned(text: str) -> Iterator[tuple[int, str]]:
    """Each Claude-only name in a block that doesn't say whose it is, with its line number."""
    for block in _blocks(text):
        if OWNER.search(" ".join(line for _, line in block)):
            continue
        for number, line in block:
            for match in CLAUDE_ONLY.finditer(line):
                yield number, match.group()


def _blocks(text: str) -> Iterator[list[tuple[int, str]]]:
    """The paragraphs, list items and table rows outside the facts and sources.

    A code block belongs to what introduces it, across the blank line between them.
    """
    block: list[tuple[int, str]] = []
    fenced = skipped = gap = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            if line.startswith("## "):
                skipped = line[3:].strip() in LEFT_OUT
            if not line.strip():
                gap = True
                continue
            if gap or re.match(r"\s*(?:[-*] |\d+\. |\||#)", line):
                yield block
                block = []
        gap = False
        if not skipped:
            block.append((number, line))
    yield block
