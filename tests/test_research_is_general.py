"""Published research states the general case; one company's answers stay in its private files."""

import re
from pathlib import Path

RUNS = Path(__file__).resolve().parent.parent / "research" / "runs"
ONE_COMPANYS_ANSWER = re.compile(
    r"the owner(?:'s (?:answer\b(?!s)|correction)| says (?!which)| said| has chosen)"
    r"|company's approved|the company runs|the company's cloud tenant",
    re.IGNORECASE,
)


def answers_in(text: str) -> list[str]:
    return ONE_COMPANYS_ANSWER.findall(" ".join(text.split()))


def test_a_planted_answer_is_found_even_across_a_line_break():
    assert answers_in("one shared folder (the owner's\nanswer, 2026-12-04), by UNC path")
    assert answers_in("the owner says the shop runs 2025 or newer")
    assert answers_in("the module needs a license. The owner has chosen DXF.")


def test_general_wording_passes():
    assert answers_in("Price the middle level only after the owner says which data must sync") == []
    assert answers_in("two gate the rest and need the owner's answers first") == []


def test_published_research_holds_no_company_answers():
    pages = sorted(RUNS.glob("*.md"))
    assert len(pages) > 100
    found = {page.name: answers_in(page.read_text(encoding="utf-8")) for page in pages}
    assert {name: hits for name, hits in found.items() if hits} == {}
