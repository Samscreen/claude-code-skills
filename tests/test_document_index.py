"""The document index finds the exact code, only in current revisions, and rejects a bad quote."""

import importlib.util
import sqlite3
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parent.parent / "skills" / "data" / "scripts" / "document_index.py"
)
PAGE = "Tighten the cyl-\ninder bolts to\n155 N-m (114.3 lbf-ft)."


def load():
    spec = importlib.util.spec_from_file_location("document_index", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


index = load()


@pytest.fixture
def db():
    made = index.open_index(":memory:")
    index.add_revision(made, "press", "A", [(3, "Hydraulics", "Fit seal 12-3456/A. Set 40 N-m.")])
    index.add_revision(
        made,
        "press",
        "B",
        [
            (3, "Hydraulics", "Fit seal 12-3456/A. Set 55 N-m."),
            (4, "Hydraulics", "Don't fit seal 12-3456-A here."),
        ],
    )
    yield made
    made.close()


def places(rows):
    return [row[:3] for row in rows]


def test_a_code_ending_a_sentence_is_found_without_its_twin_or_its_old_revision(db):
    assert places(index.by_code(db, "12-3456/a")) == [("press", "B", 3)]


def test_a_code_nobody_wrote_finds_nothing(db):
    assert index.by_code(db, "12-3456") == []


def test_words_find_current_pages_only(db):
    found = places(index.by_words(db, "What's the seals' torque?"))
    assert found and {row[1] for row in found} == {"B"}


@pytest.mark.parametrize(
    "typed", ["12-3456/A", 'say "seal', "seal AND", "body:x", "-", "", "NEAR("]
)
def test_nothing_typed_breaks_the_search(db, typed):
    index.by_words(db, typed)


def test_the_limit_applies_after_old_revisions_are_left_out(db):
    for number in range(30):
        index.add_revision(db, "memo", str(number), [(1, "Seal", "seal seal seal")])
    assert len(index.by_words(db, "seal", limit=3)) == 3


def test_a_failed_import_leaves_the_old_revision_current(db):
    with pytest.raises(sqlite3.IntegrityError):
        index.add_revision(db, "press", "C", [(1, "Hydraulics", "New."), (2, "Hydraulics", None)])
    assert places(index.by_code(db, "12-3456/A")) == [("press", "B", 3)]


def test_removing_a_document_leaves_both_indexes_clean(db):
    index.remove(db, "press")
    assert index.by_code(db, "12-3456/A") == [] and index.by_words(db, "seal") == []
    db.execute("INSERT INTO prose(prose, rank) VALUES ('integrity-check', 1)")


def test_a_quote_is_matched_across_line_ends():
    assert index.on_page("cylinder bolts to 155 N-m", PAGE)


@pytest.mark.parametrize("quote", ["55 N-m", "155 N", "bolts to 155 lbf-ft", "114", "", "  "])
def test_a_quote_cut_inside_a_number_or_missing_is_refused(quote):
    assert not index.on_page(quote, PAGE)


def test_a_number_no_quote_holds_is_named():
    quotes = ["155 N-m (114.3 lbf-ft)"]
    assert index.unsupported("Use 155 N-m, about 115 lbf-ft.", quotes) == {"115"}
    assert index.unsupported("Use 155 N-m.", quotes) == set()
