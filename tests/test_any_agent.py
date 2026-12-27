"""Every skill works in any AI tool that reads Agent Skills (core/any_agent.py)."""

import pytest
from conftest import add_standard

from skillcheck import scaffold
from skillcheck.core import any_agent
from skillcheck.core.checks import check_repository

PAGE = "skills/example-skill/SKILL.md"
MODULE = "skills/example-skill/references/one.md"
OPENING = (
    PAGE,
    "any-agent",
    "its opening line differs from the one every router shares, in "
    "src/skillcheck/core/any_agent.py; copy it from there",
)


def found(repo, *, project=False):
    report = check_repository(repo.root, project=project)
    return [(f.path, f.rule, f.message) for f in report.findings if f.rule == "any-agent"]


def claims(path: str, line: int, name: str) -> tuple[str, str, str]:
    return (
        f"{path}:{line}",
        "any-agent",
        f"{name!r} is Claude's own; say what to do in any AI tool, or say in the same "
        "paragraph that it's Claude's",
    )


def edit(path, old, new):
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")


def in_rules(repo, text: str) -> int:
    """Put ``text`` at the head of a module's rules; return the line it starts on."""
    path = repo.modular_skill("example-skill", "one") / "references" / "one.md"
    edit(path, "## Rules\n\n", f"## Rules\n\n{text}\n\n")
    return path.read_text(encoding="utf-8").splitlines().index("## Rules") + 3


def test_the_shared_line_passes(repo):
    repo.modular_skill("example-skill", "one")
    assert found(repo) == []


def test_a_router_whose_line_differs_fires(repo):
    skill_dir = repo.modular_skill("example-skill", "one")
    edit(skill_dir / "SKILL.md", "open the module file", "open a module file")
    assert found(repo) == [OPENING]


def test_a_router_without_the_line_fires(repo):
    skill_dir = repo.modular_skill("example-skill", "one")
    edit(skill_dir / "SKILL.md", any_agent.INDEX, "Read on.")
    assert found(repo) == [OPENING]


def test_a_repositorys_own_skill_may_leave_the_line_out_but_not_change_it(repo):
    skill_dir = repo.modular_skill("example-skill", "one")
    edit(skill_dir / "SKILL.md", any_agent.INDEX, "Read on.")
    assert found(repo, project=True) == []
    edit(skill_dir / "SKILL.md", "Read on.", f"{any_agent.OPENING} Go.**")
    assert found(repo, project=True) == [OPENING]


def test_a_skill_without_modules_needs_no_line(repo):
    repo.skill("example-skill")
    assert found(repo) == []


@pytest.mark.parametrize(
    "name",
    ["AskUserQuestion", "Read tool", "Skill tool", "CLAUDE_SKILL_DIR", "/mnt/skills", "!`"],
)
def test_a_claude_only_name_fires_where_it_stands(repo, name):
    line = in_rules(repo, f"{name}x`" if name == "!`" else f"First line.\nUse {name} here.")
    assert found(repo) == [claims(MODULE, line if name == "!`" else line + 1, name)]


def test_naming_its_owner_in_the_same_item_passes(repo):
    in_rules(repo, "- Ask the person, with the\n  AskUserQuestion tool in Claude Code.")
    assert found(repo) == []


def test_naming_its_owner_in_the_next_item_does_not(repo):
    line = in_rules(repo, "- Ask with AskUserQuestion.\n- Claude Code has hooks.")
    assert found(repo) == [claims(MODULE, line, "AskUserQuestion")]


def test_a_code_block_belongs_to_what_introduces_it(repo):
    line = in_rules(repo, "Claude Code sets this:\n\n```sh\ncd $CLAUDE_PROJECT_DIR\n\nls\n```")
    assert found(repo) == []
    edit(repo.root / MODULE, "Claude Code sets this:", "Run this:")
    assert found(repo) == [claims(MODULE, line + 3, "CLAUDE_PROJECT_DIR")]


def test_facts_and_sources_may_quote_a_products_names(repo):
    path = repo.modular_skill("example-skill", "one") / "references" / "one.md"
    edit(path, '"a quote"', '"use the Read tool"')
    edit(path, "| A page |", "| The WebFetch page |")
    assert found(repo) == []


def test_the_last_block_of_a_page_is_read(repo):
    path = repo.modular_skill("example-skill", "one") / "references" / "one.md"
    path.write_text(path.read_text(encoding="utf-8") + "\n## Notes\n\nTodoWrite", encoding="utf-8")
    line = len(path.read_text(encoding="utf-8").splitlines())
    assert found(repo) == [claims(MODULE, line, "TodoWrite")]


def test_a_new_skill_starts_with_the_line(tmp_path):
    scaffold.create(tmp_path, "new-skill")
    text = (tmp_path / "skills/new-skill/SKILL.md").read_text(encoding="utf-8")
    assert any_agent.INDEX in text.splitlines()


def test_the_skill_carrying_the_standard_is_left_out(repo):
    add_standard(repo)
    page = next(repo.root.glob("skills/*/SKILL.md"))
    page.write_text(page.read_text(encoding="utf-8") + "\nUse TodoWrite.\n", encoding="utf-8")
    assert found(repo) == []


def test_a_paragraph_after_one_that_names_its_owner_still_fires(repo):
    line = in_rules(repo, "Claude has the Skill tool.\n\nUse the Read tool.")
    assert found(repo) == [claims(MODULE, line + 2, "Read tool")]


def test_an_indented_code_block_is_one_block_across_its_blank_lines(repo):
    in_rules(
        repo,
        "- In Claude Code:\n\n  ```sh\n  one\n\n  # two\n  - ls $CLAUDE_PROJECT_DIR\n  ```",
    )
    assert found(repo) == []


def test_what_follows_a_code_block_is_a_block_of_its_own(repo):
    line = in_rules(repo, "In Claude Code:\n\n```sh\none\n```\n\nUse the Read tool.")
    assert found(repo) == [claims(MODULE, line + 6, "Read tool")]
