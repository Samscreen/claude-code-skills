"""The default look: its module, its stylesheet, its sample and our own pictures agree."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "visual-design"
CSS = (SKILL / "assets" / "default-look" / "look.css").read_text(encoding="utf-8")
SAMPLE = (SKILL / "assets" / "default-look" / "sample.html").read_text(encoding="utf-8")
MODULE = (SKILL / "references" / "default-look.md").read_text(encoding="utf-8")
COLORS = {
    name: (light, dark)
    for name, light, dark in re.findall(r"--([\w-]+): light-dark\((#\w{6}), (#\w{6})\);", CSS)
}


def luminance(color: str) -> float:
    parts = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    red, green, blue = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(one: str, other: str) -> float:
    low, high = sorted((luminance(one), luminance(other)))
    return (high + 0.05) / (low + 0.05)


def test_contrast_is_measured_as_wcag_does():
    assert contrast("#000000", "#ffffff") == pytest.approx(21)
    assert contrast("#777777", "#ffffff") < 4.5 < contrast("#767676", "#ffffff")


@pytest.mark.parametrize("scheme", [0, 1])
@pytest.mark.parametrize("background", ["surface", "raised"])
def test_every_color_can_be_read(scheme, background):
    behind = COLORS[background][scheme]
    for name in ("text", "muted", "accent", "ok", "warn", "error"):
        assert contrast(COLORS[name][scheme], behind) >= 4.5, name
    assert contrast(COLORS["control-edge"][scheme], behind) >= 3
    assert contrast(COLORS["on-accent"][scheme], COLORS["accent"][scheme]) >= 4.5


def test_the_module_lists_the_stylesheets_values():
    rows = re.findall(r"(?m)^\| `([\w-]+)` \|.*\| `(#\w{6})` \| `(#\w{6})` \|$", MODULE)
    assert {name: (light, dark) for name, light, dark in rows} == COLORS
    assert len(COLORS) == 11
    for stack in re.findall(r"--font(?:-code)?: (.+);", CSS):
        assert f"`{stack}`" in MODULE


def test_a_rule_never_holds_a_value_of_its_own():
    rules = CSS[CSS.index("/* A finger") :]
    assert re.findall(r"#[0-9a-fA-F]{3,8}\b", rules) == []
    assert set(re.findall(r"var\(--([\w-]+)\)", rules)) <= set(re.findall(r"--([\w-]+):", CSS))


def test_nothing_is_downloaded():
    for text in (CSS, SAMPLE):
        assert not re.search(r"@import|@font-face|url\(|https?://", text)


def test_the_sample_shows_every_class():
    wanted = set(re.findall(r"\.([a-z][\w-]*)", re.sub(r"/\*.*?\*/", "", CSS, flags=re.DOTALL)))
    used = {c for group in re.findall(r'class="([^"]+)"', SAMPLE) for c in group.split()}
    assert wanted - {"muted"} == used


def test_our_own_pictures_use_the_look():
    pictures = sorted((ROOT / "docs" / "images").glob("*.svg"))
    assert len(pictures) == 4
    for path in pictures:
        scheme = 1 if path.stem.endswith("dark") else 0
        found = set(re.findall(r"#[0-9a-fA-F]{6}\b", path.read_text(encoding="utf-8")))
        assert found <= {pair[scheme] for pair in COLORS.values()}, path.name
