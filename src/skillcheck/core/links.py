"""How modules lead to one another: one weighted list, and a page in each skill made from it.

``docs/module-links.jsonl`` holds each pair of related modules once, with a weight and a reason:

- 3: read ``to`` first. ``from`` builds on it, and doesn't teach it again.
- 2: the two are usually needed together.
- 1: see also, only when the request reaches that far.

``skillcheck --links`` writes ``assets/related.md`` in each skill from it, both ways round, so a
session that opens a module sees what comes before it, beside it and after it. A skill is
installed alone, so each carries its own page. The rule here holds the list sound and the pages
current: a link to a module that's gone, a circle of things to read first, or a module nothing
leads to would each send a session wrong with no error.
"""

import json
from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from skillcheck.core import modules

MAP = "docs/module-links.jsonl"
PAGE = "assets/related.md"
STANDARD = "PROJECT-BOOTSTRAP-AND-AUDIT-v*.md"
FIRST, WITH, SEE = 3, 2, 1
KEYS = ("from", "to", "weight", "why")
# A line is read beside the module it came with. Past these a session opens more than it needs.
LIMITS = {FIRST: 3, WITH: 6}
WHY_CHARACTERS = 70
# Searched for one line, not read through, so it may be longer than a module: the router's limit.
PAGE_CHARACTERS = 20_000

POINTER = f"""\
Then search [{PAGE}]({PAGE}) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them."""

HEAD = f"""\
# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`{MAP}`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.
"""

Add = Callable[[str, str, str], None]


@dataclass(frozen=True)
class Link:
    source: str
    target: str
    weight: int
    why: str


def load(root: Path) -> tuple[list[Link], list[tuple[int, str]]]:
    """Every link, and each line that isn't one, with its number."""
    links: list[Link] = []
    problems: list[tuple[int, str]] = []
    seen: dict[frozenset[str], int] = {}
    lines = (root / MAP).read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            problems.append((number, f"not JSON: {exc}"))
            continue
        if not isinstance(row, dict) or tuple(row) != KEYS:
            problems.append((number, f"each line holds {', '.join(KEYS)}, in that order"))
            continue
        link = Link(row["from"], row["to"], row["weight"], row["why"])
        if link.weight not in (FIRST, WITH, SEE):
            problems.append((number, f"weight {link.weight!r} is not 3, 2 or 1"))
            continue
        if not isinstance(link.why, str) or not 0 < len(link.why) <= WHY_CHARACTERS:
            problems.append((number, f"`why` is 1 to {WHY_CHARACTERS} characters"))
            continue
        pair = frozenset((link.source, link.target))
        if len(pair) == 1:
            problems.append((number, f"`{link.source}` is linked to itself"))
        elif pair in seen:
            problems.append((number, f"the same pair is on line {seen[pair]}"))
        else:
            seen[pair] = number
            links.append(link)
    return links, problems


def circle(links: Iterable[Link]) -> list[str]:
    """The modules of one circle of things to read first, or nothing."""
    before: dict[str, list[str]] = defaultdict(list)
    for link in links:
        if link.weight == FIRST:
            before[link.source].append(link.target)
    done: set[str] = set()

    def walk(name: str, path: list[str]) -> list[str]:
        if name in path:
            return [*path[path.index(name) :], name]
        if name in done:
            return []
        for target in before.get(name, []):
            found = walk(target, [*path, name])
            if found:
                return found
        done.add(name)
        return []

    for name in sorted(before):
        found = walk(name, [])
        if found:
            return found
    return []


def pages(found: list[modules.Module], links: list[Link]) -> dict[str, str]:
    """Each skill's page, by skill, holding a line for each of its modules.

    The skill carrying the standard gets none: it changes only on its own, by the owner's word.
    """
    home = {module.name: module.skill for module in found}
    text: dict[str, str] = {}
    for skill in dict.fromkeys(module.skill for module in found if not _carries(module)):
        lines = [_line(module, links, home) for module in found if module.skill == skill]
        text[skill] = HEAD + "\n" + "".join(lines)
    return text


def _carries(module: modules.Module) -> bool:
    return bool(list(module.path.parent.glob(STANDARD)))


def _line(module: modules.Module, links: list[Link], home: dict[str, str]) -> str:
    def named(name: str) -> str:
        return f"`{name}`" if home[name] == module.skill else f"`{name}` ({home[name]})"

    parts: dict[str, list[tuple[str, str]]] = {"First": [], "With": [], "See": [], "Leads to": []}
    for link in links:
        if link.source not in home or link.target not in home:
            continue
        if link.source == module.name:
            other, label = link.target, {FIRST: "First", WITH: "With", SEE: "See"}[link.weight]
        elif link.target == module.name:
            other, label = link.source, {FIRST: "Leads to", WITH: "With", SEE: "See"}[link.weight]
        else:
            continue
        parts[label].append((other, link.why))

    def listed(label: str, items: list[tuple[str, str]]) -> str:
        # A reason costs reading, so only what's likely to be opened carries one.
        if label in ("First", "With"):
            return "; ".join(sorted(f"{named(other)}: {why}" for other, why in items))
        # The rest are names alone, each other skill's said once.
        groups: dict[str, list[str]] = defaultdict(list)
        for other, _ in sorted(items):
            groups[home[other]].append(f"`{other}`")
        own = groups.pop(module.skill, [])
        told = [", ".join(own)] if own else []
        return "; ".join(told + [f"{skill}: {', '.join(names)}" for skill, names in groups.items()])

    told = [f"**{label}:** {listed(label, items)}." for label, items in parts.items() if items]
    # One line each, however long: a session searches the page for the module, and gets it whole.
    return " ".join([f"- `{module.name}`", *told]) + "\n"


def write(root: Path, found: list[modules.Module]) -> list[str]:
    """Write every skill's page, and name each file written."""
    links, _ = load(root)
    written = []
    for skill, text in pages(found, links).items():
        path = root / "skills" / skill / PAGE
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(path.relative_to(root).as_posix())
    return written


def check(root: Path, found: list[modules.Module], add: Add) -> int:
    """Hold the list and the pages to each other; return how many links there are.

    A repository without the list has nothing to hold. This one's own tests require it.
    """
    if not (root / MAP).is_file():
        return 0
    links, problems = load(root)
    for number, problem in problems:
        add(f"{MAP}:{number}", "links", problem)
    names = {module.name for module in found}
    counts: dict[tuple[str, int], int] = defaultdict(int)
    linked: set[str] = set()
    for link in links:
        for name in (link.source, link.target):
            if name not in names:
                add(MAP, "links", f"`{name}` is not a module")
        linked |= {link.source, link.target}
        counts[link.source, link.weight] += 1
        if link.weight == WITH:
            counts[link.target, link.weight] += 1
    for (name, weight), count in sorted(counts.items()):
        if count > LIMITS.get(weight, count):
            add(MAP, "links", f"`{name}` has {count} at weight {weight}; keep {LIMITS[weight]}")
    for name in sorted(names - linked):
        add(MAP, "links", f"nothing leads to or from `{name}`")
    loop = circle(links)
    if loop:
        add(MAP, "links", f"a circle of things to read first: {' > '.join(loop)}")
    for skill, text in pages(found, links).items():
        where = f"skills/{skill}/{PAGE}"
        path = root / where
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            add(where, "links", "out of date; run `uv run skillcheck --links`")
        if len(text) > PAGE_CHARACTERS:
            add(where, "links", f"{len(text):,} characters, over {PAGE_CHARACTERS:,}")
        if POINTER not in (root / "skills" / skill / "SKILL.md").read_text(encoding="utf-8"):
            add(f"skills/{skill}/SKILL.md", "links", "doesn't point to its page; copy POINTER")
    return len(links)
