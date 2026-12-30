"""Weighted links between modules: the list, the pages made from it, and what each fault says."""

import json
from pathlib import Path

import pytest

from skillcheck.cli import main
from skillcheck.core import links
from skillcheck.core.checks import check_repository

ROOT = Path(__file__).resolve().parent.parent


def row(source, target, weight=2, why="both hold the case"):
    return {"from": source, "to": target, "weight": weight, "why": why}


def built(repo, *rows, skills=None):
    """Two skills whose modules the rows link, with their pages written."""
    skills = skills or {"demo": ("bolts", "loads"), "sums": ("algebra",)}
    for skill, names in skills.items():
        page = repo.modular_skill(skill, *names) / "SKILL.md"
        text = page.read_text(encoding="utf-8")
        page.write_text(
            text.replace("## Modules\n", f"## Modules\n\n{links.POINTER}\n", 1), "utf-8"
        )
    (repo.root / "docs").mkdir(exist_ok=True)
    (repo.root / links.MAP).write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    main([str(repo.root), "--links"])


def found(repo):
    return [
        f"{f.path}: {f.message}" for f in check_repository(repo.root).findings if f.rule == "links"
    ]


GOOD = (row("bolts", "loads", 3, "what the joint carries"), row("loads", "algebra", 1, "sums"))


def test_sound_links_pass_and_are_counted(repo, capsys):
    built(repo, *GOOD)
    assert "3 module(s)" in capsys.readouterr().out
    assert found(repo) == []
    assert "2 link(s)" in check_repository(repo.root).summary()


def test_a_page_says_each_link_from_both_ends(repo):
    built(repo, *GOOD)
    demo = (repo.root / "skills/demo" / links.PAGE).read_text(encoding="utf-8")
    assert "- `bolts` **First:** `loads`: what the joint carries.\n" in demo
    assert "- `loads` **See:** `algebra` (sums). **Leads to:** `bolts`.\n" in demo
    sums = (repo.root / "skills/sums" / links.PAGE).read_text(encoding="utf-8")
    assert "- `algebra` **See:** `loads` (demo).\n" in sums
    assert "`bolts`" not in sums


def test_a_pair_needed_together_carries_its_reason_both_ways(repo):
    built(repo, *GOOD, row("bolts", "algebra", 2, "units of torque"))
    for skill, other in (("demo", "`algebra` (sums)"), ("sums", "`bolts` (demo)")):
        text = (repo.root / "skills" / skill / links.PAGE).read_text(encoding="utf-8")
        assert f"**With:** {other}: units of torque." in text


def test_a_repository_without_the_list_is_left_alone(repo):
    repo.modular_skill("demo", "bolts")
    assert found(repo) == []
    assert "link(s)" not in check_repository(repo.root).summary()


@pytest.mark.parametrize(
    ("line", "message"),
    [
        ("{", "not JSON"),
        ("[]", "each line holds from, to, weight, why"),
        ('{"from": "a"}', "each line holds"),
        (json.dumps(row("bolts", "algebra", 4)), "weight 4 is not 3, 2 or 1"),
        (json.dumps(row("bolts", "algebra", why="")), "`why` is 1 to 70 characters"),
        (json.dumps(row("bolts", "algebra", why="x" * 71)), "`why` is 1 to 70 characters"),
        (json.dumps(row("bolts", "algebra", why=7)), "`why` is 1 to 70 characters"),
        (json.dumps(row("bolts", "bolts")), "`bolts` is linked to itself"),
        (json.dumps(row("loads", "bolts")), "the same pair is on line 1"),
        (json.dumps(row("bolts", "gone")), "`gone` is not a module"),
    ],
)
def test_a_faulty_line_fires(repo, line, message):
    built(repo, *GOOD)
    path = repo.root / links.MAP
    path.write_text(path.read_text(encoding="utf-8") + line + "\n", encoding="utf-8")
    assert [message in text for text in found(repo)] == [True]


def test_a_module_nothing_links_fires(repo):
    built(repo, GOOD[0])
    assert found(repo) == [f"{links.MAP}: nothing leads to or from `algebra`"]


def test_a_circle_of_things_to_read_first_fires_and_other_weights_may_circle(repo):
    ring = [("bolts", "loads"), ("loads", "algebra"), ("algebra", "bolts")]
    built(repo, *(row(a, b, 3) for a, b in ring))
    assert found(repo) == [
        f"{links.MAP}: a circle of things to read first: algebra > bolts > loads > algebra"
    ]


def test_two_ways_to_one_module_are_no_circle(repo):
    pairs = [("bolts", "loads"), ("loads", "algebra"), ("bolts", "algebra")]
    built(repo, *(row(a, b, 3) for a, b in pairs))
    assert found(repo) == []


def test_a_module_with_too_many_to_read_first_fires(repo):
    names = ("a", "b", "c", "d", "e")
    built(repo, *(row("a", name, 3) for name in names[1:]), skills={"demo": names})
    assert found(repo) == [f"{links.MAP}: `a` has 4 at weight 3; keep 3"]


def test_what_is_needed_together_counts_against_both(repo):
    names = tuple("abcdefgh")
    built(repo, *(row(name, "a") for name in names[1:]), skills={"demo": names})
    assert found(repo) == [f"{links.MAP}: `a` has 7 at weight 2; keep 6"]


def test_a_page_edited_by_hand_or_missing_fires(repo):
    built(repo, *GOOD)
    (repo.root / "skills/demo" / links.PAGE).write_text("mine\n", encoding="utf-8")
    (repo.root / "skills/sums" / links.PAGE).unlink()
    assert [text.split(":")[0] for text in found(repo)] == [
        f"skills/{skill}/{links.PAGE}" for skill in ("demo", "sums")
    ]


def test_a_router_that_never_points_to_its_page_fires(repo):
    built(repo, *GOOD)
    page = repo.root / "skills/demo/SKILL.md"
    page.write_text(page.read_text(encoding="utf-8").replace(links.POINTER, ""), encoding="utf-8")
    assert found(repo) == ["skills/demo/SKILL.md: doesn't point to its page; copy POINTER"]


def test_a_page_too_long_for_claude_ai_fires(repo, monkeypatch):
    built(repo, *GOOD)
    monkeypatch.setattr(links.modules, "MAX_CHARACTERS", 500)
    assert any("characters, over 500" in text for text in found(repo))


def test_a_new_skill_points_to_its_page_only_where_links_are_kept(repo):
    main([str(repo.root), "--new", "early"])
    built(repo, *GOOD)
    main([str(repo.root), "--new", "later"])
    said = [
        links.POINTER in (repo.root / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        for name in ("early", "later")
    ]
    assert said == [False, True]


def test_the_skill_carrying_the_standard_gets_no_page(repo):
    built(repo, *GOOD)
    references = repo.root / "skills/sums/references"
    (references / "PROJECT-BOOTSTRAP-AND-AUDIT-v0.2.0.md").write_text("x", encoding="utf-8")
    (repo.root / "skills/sums" / links.PAGE).unlink()
    assert main([str(repo.root), "--links"]) == 0
    assert not (repo.root / "skills/sums" / links.PAGE).exists()


def test_this_repository_links_every_module():
    report = check_repository(ROOT)
    assert report.links >= report.modules
