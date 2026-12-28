"""Every skill's "When something here is wrong" section: one text, the same in every skill.

A person using a skill is the first to see it fail: a fact gone stale, an example that doesn't
run, advice that doesn't fit. The section tells the model reading the skill to say so in a
sentence when a person raises a problem, and to draft a full report when the fault is the
skill's own. The text is kept here, once, and ``skillcheck`` holds every ``SKILL.md`` to it, so
a change to how problems are reported reaches every skill in one edit.
"""

import json
import re
from collections.abc import Callable
from pathlib import Path

from skillcheck.core import modules

HEADING = "When something here is wrong"
CATALOG = ".claude-plugin/marketplace.json"
# Where a skill whose catalog names no single repository says to report, until it names one.
UNKNOWN = "https://github.com/OWNER/REPO/issues"

TEXT = """\
If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can {route}.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
"""

# How the report reaches the catalog's owner: an issue on its one repository, or, where the
# catalog's owner names an email address, a message to it. A company catalog whose readers can't
# open its repository's issues names the address.
BY_ISSUE = "paste as a new issue at\n{where}"
BY_EMAIL = "send by email to\n{where}"
_EMAIL = re.compile(r"[^@\s/:]+@[^@\s/:]+\.[^@\s/:]+")

Add = Callable[[str, str, str], None]


def is_email(where: str) -> bool:
    """Whether ``where`` is an email address rather than a page."""
    return _EMAIL.fullmatch(where) is not None


def owner_email(root: Path) -> str | None:
    """The email address the catalog's owner names, or None when it names none."""
    path = root / CATALOG
    if not path.is_file():
        return None
    try:
        owner = json.loads(path.read_text(encoding="utf-8")).get("owner")
    except json.JSONDecodeError, AttributeError:
        return None
    email = owner.get("email") if isinstance(owner, dict) else None
    return email if isinstance(email, str) and is_email(email) else None


def report_to(root: Path) -> str | None:
    """Where a skill reports: the catalog owner's email if it names one, else the issues page."""
    return owner_email(root) or issues_url(root)


def issues_url(root: Path) -> str | None:
    """The issues page of the one repository the catalog names, or None when it names none."""
    path = root / CATALOG
    if not path.is_file():
        return None
    try:
        plugins = json.loads(path.read_text(encoding="utf-8")).get("plugins", [])
    except json.JSONDecodeError, AttributeError:
        return None  # the catalog check reports a broken catalog
    urls = {
        p["repository"].rstrip("/") for p in plugins if isinstance(p, dict) and p.get("repository")
    }
    return f"{urls.pop()}/issues" if len(urls) == 1 else None


def text(where: str | None) -> str:
    """The shared text, reporting to ``where``: an issues page or an email address."""
    where = where or UNKNOWN
    route = (BY_EMAIL if is_email(where) else BY_ISSUE).format(where=where)
    return TEXT.format(route=route)


def section(where: str | None) -> str:
    """The section as a skill holds it, heading included."""
    return f"## {HEADING}\n\n{text(where)}"


def check(root: Path, skill_dir: Path, route: str | None, add: Add, *, required: bool) -> None:
    """Hold the skill's section to the shared text.

    A repository's own skill (``required`` false) needn't carry the section: the session using it
    is in the repository that owns it, and fixes it there. One that does carry it names where to
    report, so it fails while it still holds the placeholder `--new` writes.
    """
    where = skill_dir.relative_to(root).as_posix() + "/SKILL.md"
    lines = modules.sections((skill_dir / "SKILL.md").read_text(encoding="utf-8")).get(HEADING)
    if lines is None:
        if required:
            add(
                where,
                "reporting",
                f"no '{HEADING}' section, so a problem with the skill goes unreported",
            )
        return
    found = "\n".join(line for _, line in lines).strip()
    if not required:
        if UNKNOWN in found:
            add(
                where,
                "reporting",
                f"the '{HEADING}' section reports to {UNKNOWN}; name the repository's own "
                "issues page, or remove the section",
            )
        return
    last = list(modules.sections((skill_dir / "SKILL.md").read_text(encoding="utf-8")))[-1]
    if last != HEADING:
        add(
            where, "reporting", f"'{last}' comes after the '{HEADING}' section, which ends the file"
        )
    if route is None:
        return
    if found != text(route).strip():
        add(
            where,
            "reporting",
            f"the '{HEADING}' section differs from the text every skill shares, in "
            "src/skillcheck/core/reporting.py; copy it from there",
        )
