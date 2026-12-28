"""Dated facts: a skill's references/facts.md, or each module's Facts section, a row per fact.

A fact that can go stale carries its source, a short quote, the date it was checked and a date
to check it again by (docs/authoring-a-skill.md, item 2). Three checks keep the rows honest:

- on every run, each row is well formed, and every fact a skill's files name by ID exists;
- ``skillcheck --due`` lists the facts whose check-by date has come, and those whose own words
  date an end of support that falls within six months, or has passed since they were checked;
- ``skillcheck --verify`` fetches each source again and looks for its quote.

The last two depend on the date and the network, so they run on a schedule and never on a pull
request, where a result should depend only on the commit.
"""

import codecs
import gzip
import http.client
import re
import subprocess
import urllib.parse
import urllib.request
import zlib
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path

from skillcheck.core import modules
from skillcheck.core.text import printable

FACTS = "references/facts.md"
COLUMNS = ("ID", "Fact", "Source", "Quote", "Checked", "Check by")
# GitHub splits a table row on every pipe that isn't escaped, inside code spans too.
CELL = re.compile(r"(?<!\\)\|")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FACT_ID = re.compile(rf"`({NAME.pattern})`")
# A source is a page, or the command that shows the fact: a tag's commit is read off the remote,
# and running it again is how a moved tag gets caught.
LINK = re.compile(r"\]\((https://[^)\s]+)\)")
LS_REMOTE = "git ls-remote --tags "
COMMAND = re.compile(rf"`({LS_REMOTE}https://[^`\s]+)`")
QUOTED = re.compile(r'"((?:[^"\\]|\\.)+)"')
CODE = re.compile(r"`([^`]+)`")
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
# A fact's own words date an end of support after a word that ends it: "ended on 2026-11-10",
# "LTS to 2028-11-14", "reaches end of life on 2027-05-05", "security fixes until 2027-10". A
# date by itself is most often a release's, so it doesn't count; nor does the quote, which is
# the source's wording.
END = re.compile(
    r"\b(?:end(?:s|ed)?|EOL|end[ -]of[ -](?:life|support)|removed|retired|discontinued|halted"
    r"|to|until|through)(?:\s+(?:on|in))?\s+(\d{4}-\d{2}(?:-\d{2})?)\b",
    re.IGNORECASE,
)
# How far ahead an end of support makes its fact due: about six months.
WARNING = timedelta(days=183)
# A source served as one of these has no text to search: its quote is checked by hand.
NOT_TEXT = ("application/pdf",)
# Sources that can't be read by a fetch, so their quotes are checked by hand too: the SOLIDWORKS
# API help answered 403 to scripts and fills its text in with JavaScript (2026-11-26); the
# publishers after it answered 403 to every weekly run (2026-12-02). An entry with a slash names
# where a source starts, host and path, for a host whose other pages can be read.
BY_HAND = (
    "help.solidworks.com",
    "aisel.aisnet.org",
    "journals.sagepub.com",
    "papers.ssrn.com",
    "repositorio.ispa.pt",
    "www.epicor.com",
    "www.scielo.br",
    "www.sciencedirect.com",
    "www.thefreelibrary.com",
    "doi.org/10.1109/",
    "openai.com/index/sycophancy-in-gpt-4o/",
)


# A page that checks for a robot instead of answering, by the words it shows: the quote isn't on it,
# and that says nothing about whether the source still holds it. Seen on 2026-12-26, in the order
# listed, at PubMed Central, imoa.info, the nftables wiki and m3.material.io. A real page can hold
# the same words, so only a short one counts.
ROBOT_CHECK = re.compile(
    r"checking your browser|your request is being verified|making sure you're not a bot"
    r"|this website requires javascript",
    re.IGNORECASE,
)
ROBOT_CHECK_LONGEST = 1_500


class NotText(Exception):
    """A source whose content has no text to search, such as a PDF."""


# How a skill's other files name a fact: "(fact `node20`)", "(facts `pre-commit`, `prek`)".
REFERENCE = re.compile(r"\b[Ff]acts?((?:,?\s+(?:and\s+)?`[^`\n]+`)+)")
# A quote that leaves words out marks the gap with an ellipsis. Each piece is looked for alone.
ELISION = re.compile("\u2026|\\.\\.\\.")
# Pages set the same words with typographic quotes, non-breaking spaces and code spans.
PLAIN = str.maketrans(
    {"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u00a0": " ", "`": None}
)
BLOCKS = frozenset({"br", "dd", "div", "dt", "h1", "h2", "h3", "h4", "li", "p", "pre", "td", "th"})
# Some sites refuse a request that names no browser or tool.
USER_AGENT = "skillcheck (+https://github.com/Samscreen/claude-code-skills)"
TIMEOUT_SECONDS = 30

Add = Callable[[str, str, str], None]
Fetch = Callable[[str], str]


@dataclass(frozen=True)
class Fact:
    path: str
    line: int
    id: str
    sources: tuple[str, ...]
    quotes: tuple[str, ...]
    check_by: date
    checked: date
    # Each end of support the fact's text dates, as written and as the day it falls on.
    ends: tuple[tuple[str, date], ...]


def check(root: Path, skill_dir: Path, add: Add) -> list[Fact]:
    """Report malformed rows in one skill's facts, and return its well-formed facts."""
    found: list[Fact] = []
    for path, (own, problems) in _fact_files(root, skill_dir):
        for message in problems:
            add(path.relative_to(root).as_posix(), "facts", message)
        found += own
    return found


def check_references(root: Path, skill_dirs: list[Path], ids: set[str], add: Add) -> None:
    """Report each fact a skill's files name that no fact table in the repository defines.

    A fact's ID is unique across the repository, so any module may name any fact, and a module
    moved to another skill still resolves every fact it names.
    """
    for skill_dir in skill_dirs:
        for path in sorted(skill_dir.rglob("*.md")):
            if path.name != FACTS.rsplit("/", 1)[-1]:
                _check_references(root, path, ids, add)


def collect(root: Path) -> list[Fact]:
    """Every well-formed fact in every skill. The full check reports the malformed rows."""
    found: list[Fact] = []
    for skill_dir in sorted(path for path in (root / "skills").glob("*") if path.is_dir()):
        if (skill_dir / "SKILL.md").is_file():
            for _, (own, _) in _fact_files(root, skill_dir):
                found += own
    return found


def _fact_files(root: Path, skill_dir: Path) -> list[tuple[Path, tuple[list[Fact], list[str]]]]:
    """Each file holding a skill's facts, with what it parsed to."""
    routed = modules.router(skill_dir)
    if routed is None:
        path = skill_dir / FACTS
        return [(path, _read(root, path))] if path.is_file() else []
    return [(m.path, _module_facts(root, m.path)) for m in routed[0] if m.path.is_file()]


def _module_facts(root: Path, path: Path) -> tuple[list[Fact], list[str]]:
    lines = modules.sections(path.read_text(encoding="utf-8")).get("Facts", [])
    return _parse(path.relative_to(root).as_posix(), lines)


def verify(facts: list[Fact], fetch: Fetch | None = None) -> Iterator[tuple[Fact, str]]:
    """Yield each fact whose quote isn't found at any of its sources, with the reason.

    The quote is the cell's text in double quotes, or, for a command's output, in backticks. A
    cell holding neither has nothing to look for, and is left to be checked by hand, as is a
    quote whose only sources are PDFs: their text can't be searched without a PDF reader, and
    reading them as text would report every quote gone. A source on a host in `BY_HAND` is
    treated as a PDF is.
    """
    fetch = fetch or fetch_text
    pages: dict[str, str | Exception] = {}
    for fact in facts:
        if not fact.quotes:
            continue
        texts, failures = [], []
        for source in fact.sources:
            if source not in pages:
                pages[source] = _fetch_once_more(fetch, source)
            page = pages[source]
            if isinstance(page, NotText):
                continue
            if isinstance(page, Exception):
                failures.append(f"{source} could not be read ({printable(str(page))})")
            else:
                texts.append(page)
        if not texts:
            if failures:
                yield fact, "; ".join(failures)
            continue
        for quote in fact.quotes:
            if not any(_holds(text, quote) for text in texts):
                if failures:
                    # The quote may be on the page that couldn't be read, so say so rather than
                    # call it gone.
                    unread = "; ".join(failures)
                    yield fact, f'the quote is not in the sources read: "{quote}"; {unread}'
                else:
                    yield fact, f'the quote is no longer at its source: "{quote}"'


def support_ending(fact: Fact, by: date) -> list[str]:
    """Why a fact's end-of-support dates make it due by a day, if they do.

    An end within six months makes the fact due once, unless it was checked inside those six
    months; an end that has passed makes it due again, unless it was checked since. Checking
    the fact again, and moving its Checked date, clears each, so a fact that records an end
    already past doesn't keep the weekly issue open.
    """
    reasons = []
    for written, end in fact.ends:
        if fact.checked < end <= by:
            reasons.append(
                f"names support ending {written}, which has passed since it was checked on "
                f"{fact.checked}"
            )
        elif by < end <= by + WARNING and fact.checked < end - WARNING:
            reasons.append(f"names support ending {written}, within six months of {by}")
    return reasons


def _fetch_once_more(fetch: Fetch, source: str) -> str | Exception:
    """A source's plain text, or the error from its second try.

    One retry, because some sources fail now and then: the PowerShell Gallery answered 404 to
    about one request in three on 2026-10-26, for a page it served the rest of the time.
    """
    try:
        return _plain(fetch(source))
    except NotText as exc:
        return exc
    # urllib's errors are OSErrors, but a transfer cut short raises IncompleteRead, an
    # HTTPException, and one unreadable source mustn't end the whole run.
    except OSError, http.client.HTTPException:
        try:
            return _plain(fetch(source))
        # The retry can reach a PDF the first try never did, if the first was cut short.
        except (NotText, OSError, http.client.HTTPException) as exc:
            return exc


def _by_hand(source: str) -> str:
    """The `BY_HAND` entry a source falls under, or an empty string."""
    parts = urllib.parse.urlsplit(source)
    where = f"{parts.hostname}{parts.path}"
    for entry in BY_HAND:
        if entry == parts.hostname or ("/" in entry and where.startswith(entry)):
            return entry
    return ""


def fetch_text(source: str) -> str:
    """A page's visible text, a non-HTML response as it came, or a command's output."""
    if source.startswith(LS_REMOTE):
        return _ls_remote(source.removeprefix(LS_REMOTE))
    if by_hand := _by_hand(source):
        raise NotText(f"{by_hand}, checked by hand")
    request = urllib.request.Request(source, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        if response.headers.get_content_type() in NOT_TEXT:
            raise NotText(response.headers.get_content_type())
        try:
            codecs.lookup(charset)
        except LookupError:
            charset = "utf-8"  # a name Python doesn't know mustn't end the whole run
        body = response.read()
        if body.startswith(b"\x1f\x8b"):
            # techcommunity.microsoft.com compresses some answers unasked, seen on 2026-12-26.
            try:
                body = gzip.decompress(body)
            except (EOFError, OSError, zlib.error) as exc:
                raise OSError("its compressed answer couldn't be read") from exc
        if body.startswith(b"%PDF-"):
            raise NotText("a PDF, whatever type it was served as")
        text = body.decode(charset, errors="replace")
        if response.headers.get_content_type() == "text/html":
            parser = _Text()
            parser.feed(text)
            parser.close()
            text = "".join(parser.parts)
    if not text.strip():
        # An empty page says nothing about whether the quote is still there.
        raise OSError("the page came back empty")
    if len(text) <= ROBOT_CHECK_LONGEST and ROBOT_CHECK.search(text):
        raise OSError("a check for robots answered in its place")
    return text


def _ls_remote(url: str) -> str:
    try:
        result = subprocess.run(
            ["git", "ls-remote", "--tags", url],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise OSError(f"git ls-remote took over {TIMEOUT_SECONDS} seconds") from exc
    if result.returncode:
        raise OSError(
            f"git ls-remote exited {result.returncode}: {printable(result.stderr.strip())}"
        )
    return result.stdout


def _read(root: Path, path: Path) -> tuple[list[Fact], list[str]]:
    lines = enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
    return _parse(path.relative_to(root).as_posix(), list(lines))


def _parse(where: str, lines: list[tuple[int, str]]) -> tuple[list[Fact], list[str]]:
    found: list[Fact] = []
    problems: list[str] = []
    seen: set[str] = set()
    table = None  # None outside a table; else whether the table is a fact table
    for number, line in lines:
        if not line.startswith("|"):
            table = None
            continue
        cells = [cell.strip() for cell in CELL.split(line.strip()[1:].removesuffix("|"))]
        if table is None:
            table = tuple(cells) == COLUMNS
            if not table:
                problems.append(
                    f"line {number}: a table here has the columns {', '.join(cells)}; "
                    f"a fact table has {', '.join(COLUMNS)}"
                )
            continue
        if not table or set(line) <= set("|-: "):
            continue
        fact = _row(where, number, cells, problems)
        if fact is None:
            continue
        if fact.id in seen:
            problems.append(f"line {number}: `{fact.id}` is already defined above")
            continue
        seen.add(fact.id)
        found.append(fact)
    return found, problems


def _row(where: str, number: int, cells: list[str], problems: list[str]) -> Fact | None:
    if len(cells) != len(COLUMNS):
        problems.append(f"line {number}: a fact row has {len(COLUMNS)} cells, not {len(cells)}")
        return None
    ident, text, source, quote, checked, check_by = cells
    wrong = []
    name = FACT_ID.fullmatch(ident)
    if name is None:
        wrong.append("the ID is not one lowercase, hyphenated name in backticks")
    sources = tuple(LINK.findall(source) + COMMAND.findall(source))
    if not sources:
        wrong.append(f"the source is neither an https link nor `{LS_REMOTE}<https URL>`")
    quotes = tuple(each.replace('\\"', '"') for each in QUOTED.findall(quote))
    quotes = quotes or tuple(CODE.findall(quote))
    if not quote:
        wrong.append("the quote is empty")
    elif not quotes and "by hand" not in quote.lower():
        wrong.append(
            'the quote has nothing in "double quotes" or `backticks` to look for at the source; '
            "quote it, or say it's checked by hand"
        )
    checked_on, due_on = _day(checked), _day(check_by)
    if checked_on is None or due_on is None:
        wrong.append("the dates are not both YYYY-MM-DD")
    elif due_on <= checked_on:
        wrong.append("the check-by date is not after the checked date")
    if wrong:
        problems.append(f"line {number}: {'; '.join(wrong)}")
        return None
    ends = tuple((written, day) for written in END.findall(text) if (day := _end_day(written)))
    return Fact(
        where,
        number,
        name.group(1),
        sources,
        quotes,
        due_on,
        checked_on,
        ends,
    )


def _day(text: str) -> date | None:
    # date.fromisoformat also takes 20261231 and 2026-W53-4, which a reader would not.
    if not ISO_DATE.fullmatch(text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:  # the right shape, but no such day, such as 2026-02-30
        return None


def _end_day(written: str) -> date | None:
    # A month alone, such as 2027-10, counts from its first day, so the warning comes early.
    return _day(written if len(written) == len("YYYY-MM-DD") else f"{written}-01")


def _check_references(root: Path, path: Path, ids: set[str], add: Add) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    for match in REFERENCE.finditer(text):
        for ident in CODE.findall(match.group(1)):
            # Only an ID's shape counts, so "a fact `UNVERIFIABLE-HERE`" in prose doesn't.
            if NAME.fullmatch(ident) and ident not in ids:
                number = text.count("\n", 0, match.start()) + 1
                add(
                    path.relative_to(root).as_posix(),
                    "facts",
                    f"line {number} names fact `{ident}`, which no fact table in the repository "
                    "defines",
                )


def _plain(text: str) -> str:
    return " ".join(text.translate(PLAIN).split()).casefold()


def _holds(page: str, quote: str) -> bool:
    return all(piece in page for piece in map(_plain, ELISION.split(quote)) if piece)


class _Text(HTMLParser):
    """Visible text: scripts and styles dropped, and a space where a block starts."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.hidden = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self.hidden += 1
        elif tag in BLOCKS:
            self.parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self.hidden:
            self.hidden -= 1

    def handle_data(self, data: str) -> None:
        if not self.hidden:
            self.parts.append(data)
