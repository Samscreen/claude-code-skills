"""Every skill's "When something here is wrong" section (core/reporting.py)."""

import json

from conftest import REPORTING

from skillcheck import scaffold
from skillcheck.core import reporting
from skillcheck.core.checks import check_repository

URL = "https://github.com/example/skills"
ISSUES = f"{URL}/issues"


def findings(repo):
    return [(f.path, f.rule, f.message) for f in check_repository(repo.root).findings]


def published(repo, body: str) -> None:
    """One skill, from a catalog naming one repository, holding ``body`` as its section."""
    skill_dir = repo.skill("example-skill")
    path = skill_dir / "SKILL.md"
    path.write_text(path.read_text(encoding="utf-8").replace(REPORTING, body), encoding="utf-8")
    plugin = repo.plugin("example", "./skills/example-skill") | {"repository": URL}
    repo.catalog(plugin)


def test_the_shared_text_passes(repo):
    published(repo, "\n" + reporting.section(ISSUES))
    assert findings(repo) == []


def test_a_skill_without_the_section_fires_alone(repo):
    published(repo, "\n")
    assert findings(repo) == [
        (
            "skills/example-skill/SKILL.md",
            "reporting",
            "no 'When something here is wrong' section, so a problem with the skill goes "
            "unreported",
        )
    ]


def test_a_section_after_it_fires(repo):
    published(repo, "\n" + reporting.section(ISSUES) + "\n## Notes\n\nMore.\n")
    assert findings(repo) == [
        (
            "skills/example-skill/SKILL.md",
            "reporting",
            "'Notes' comes after the 'When something here is wrong' section, which ends the file",
        )
    ]


def test_a_section_that_differs_from_the_shared_text_fires(repo):
    published(repo, "\n" + reporting.section(ISSUES).replace("one sentence", "a paragraph"))
    assert findings(repo) == [
        (
            "skills/example-skill/SKILL.md",
            "reporting",
            "the 'When something here is wrong' section differs from the text every skill "
            "shares, in src/skillcheck/core/reporting.py; copy it from there",
        )
    ]


def test_a_section_naming_another_repository_fires(repo):
    published(repo, "\n" + reporting.section("https://github.com/someone/else/issues"))
    assert [rule for _, rule, _ in findings(repo)] == ["reporting"]


def test_the_issues_page_comes_from_the_catalog(repo):
    assert reporting.issues_url(repo.root) is None
    repo.catalog_text("not json")
    assert reporting.issues_url(repo.root) is None
    repo.catalog(repo.plugin("a") | {"repository": URL + "/"}, repo.plugin("b"))
    assert reporting.issues_url(repo.root) == ISSUES
    repo.catalog(repo.plugin("a") | {"repository": URL}, repo.plugin("b") | {"repository": "x"})
    assert reporting.issues_url(repo.root) is None


def test_without_one_repository_the_section_still_has_to_be_there(repo):
    repo.skill("example-skill")
    repo.catalog(repo.plugin("example", "./skills/example-skill"))
    assert findings(repo) == []
    assert reporting.section(None).count(reporting.UNKNOWN) == 1


def test_a_new_skill_carries_the_shared_section(repo):
    repo.catalog(repo.plugin("example") | {"repository": URL})
    scaffold.create(repo.root, "fresh-skill")
    text = (repo.root / "skills/fresh-skill/SKILL.md").read_text(encoding="utf-8")
    assert text.endswith(reporting.section(ISSUES))


def test_the_issues_wording_is_unchanged(repo):
    # Every shipped skill holds this text; the email route must not move a byte of it.
    assert "draft a full report they can paste as a new issue at\n" + ISSUES + ".\nGive" in (
        reporting.section(ISSUES)
    )


def test_a_catalog_naming_its_owners_email_reports_by_email(repo):
    skill_dir = repo.skill("example-skill")
    path = skill_dir / "SKILL.md"
    body = "\n" + reporting.section("help@example.com")
    path.write_text(path.read_text(encoding="utf-8").replace(REPORTING, body), encoding="utf-8")
    repo.catalog(repo.plugin("example", "./skills/example-skill") | {"repository": URL})
    catalog = repo.root / ".claude-plugin/marketplace.json"
    data = json.loads(catalog.read_text(encoding="utf-8"))
    data["owner"] = {"name": "Example", "email": "help@example.com"}
    catalog.write_text(json.dumps(data), encoding="utf-8")
    assert reporting.report_to(repo.root) == "help@example.com"
    assert "send by email to\nhelp@example.com.\n" in reporting.section("help@example.com")
    assert findings(repo) == []
    data["owner"]["email"] = "other@example.com"
    catalog.write_text(json.dumps(data), encoding="utf-8")
    assert [rule for _, rule, _ in findings(repo)] == ["reporting"]


def test_an_owner_without_a_valid_email_falls_back_to_the_issues_page(repo):
    repo.catalog(repo.plugin("example") | {"repository": URL})
    catalog = repo.root / ".claude-plugin/marketplace.json"
    data = json.loads(catalog.read_text(encoding="utf-8"))
    for owner in ({"name": "Example"}, {"name": "E", "email": "not an address"}, "Example"):
        data["owner"] = owner
        catalog.write_text(json.dumps(data), encoding="utf-8")
        assert reporting.report_to(repo.root) == ISSUES
    repo.catalog_text("not json")
    assert reporting.owner_email(repo.root) is None
    assert reporting.is_email("https://example.com/a@b.c") is False


def test_a_new_skill_in_an_email_catalog_reports_by_email(repo):
    repo.catalog(repo.plugin("example") | {"repository": URL})
    catalog = repo.root / ".claude-plugin/marketplace.json"
    data = json.loads(catalog.read_text(encoding="utf-8"))
    data["owner"] = {"name": "Example", "email": "help@example.com"}
    catalog.write_text(json.dumps(data), encoding="utf-8")
    scaffold.create(repo.root, "fresh-skill")
    text = (repo.root / "skills/fresh-skill/SKILL.md").read_text(encoding="utf-8")
    assert text.endswith(reporting.section("help@example.com"))
