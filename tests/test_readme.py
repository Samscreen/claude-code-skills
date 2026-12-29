"""The README's links and sections resolve, and its picture says what the skills say."""

import re
from pathlib import Path
from xml.etree import ElementTree

import pytest

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
IMAGES = ROOT / "docs" / "images"
SVG = "{http://www.w3.org/2000/svg}"
COLORS = re.compile(r":root \{[^}]*\}")


def anchors(text: str) -> set[str]:
    """The section links GitHub makes from a page's headings, code blocks aside."""
    text = re.sub(r"(?ms)^```.*?^```", "", text)
    headings = re.findall(r"(?m)^#{1,6} (.+)$", text)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}


def broken(text: str, home: Path) -> list[str]:
    """Each relative link, picture and section link that leads nowhere from this page."""
    found = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|srcset)="([^"]+)"', text)
    bad = []
    for link in found:
        if "://" in link:
            continue
        path, _, section = link.partition("#")
        target = home / path if path else None
        if target is not None and not target.exists():
            bad.append(link)
        elif section:
            page = text if target is None else target.read_text(encoding="utf-8")
            if section not in anchors(page):
                bad.append(link)
    return bad


def words(name: str) -> str:
    tree = ElementTree.parse(IMAGES / name)  # noqa: S314 - our own file
    return " ".join(e.text or "" for e in tree.iter(f"{SVG}text"))


def test_every_link_and_section_resolves():
    assert README.count("](") > 40
    assert broken(README, ROOT) == []


@pytest.mark.parametrize("link", ["docs/none.md", "#no-such-part", "docs/installing.md#none"])
def test_a_link_to_nowhere_is_caught(link):
    assert broken(f"# A page\n\n[x]({link}) and [y](#a-page)\n", ROOT) == [link]


@pytest.mark.parametrize("shape", ["", "narrow-"])
def test_light_and_dark_differ_only_in_color(shape):
    light, dark = (
        (IMAGES / f"how-a-request-is-answered-{shape}{theme}.svg").read_text(encoding="utf-8")
        for theme in ("light", "dark")
    )
    assert light != dark
    assert COLORS.sub("", light, count=1) == COLORS.sub("", dark, count=1)


@pytest.mark.parametrize("shape", ["", "narrow-"])
def test_the_picture_matches_the_module_it_names(shape):
    said = words(f"how-a-request-is-answered-{shape}light.svg")
    module = ROOT / "skills" / "performance" / "references" / "web-speed.md"
    assert " performance " in said
    assert " web-speed " in said
    row = next(
        line for line in module.read_text(encoding="utf-8").splitlines() if "| `ws-vitals`" in line
    )
    assert "within 2.5 seconds" in row
    assert "75th percentile" in row
    assert "2.5 seconds for three" in said
    assert "web.dev" in said
    assert "web.dev" in row


@pytest.mark.parametrize(
    ("page", "says"),
    [("README.md", r"list its skills: there are (\d+),"), ("ROADMAP.md", r"all (\d+) skills have")],
)
def test_a_page_that_counts_the_skills_counts_them_right(page, says):
    """The README said 20 in the release that shipped 22."""
    skills = [p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()]
    found = re.findall(says, (ROOT / page).read_text(encoding="utf-8"))
    assert found == [str(len(skills))]
