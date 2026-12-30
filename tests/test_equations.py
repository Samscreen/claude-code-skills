"""The equation lookup finds, shows and checks entries as its module says.

The owner, 2026-12-29: "if i ask, you should be able to field an equation, theorem, theory,
something, and source it".
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "mechanical-and-electrical-engineering"
SCRIPT = SKILL / "scripts" / "equations.py"
spec = importlib.util.spec_from_file_location("equations", SCRIPT)
q = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = q
spec.loader.exec_module(q)


def entry(**over) -> dict:
    return {
        "id": "abc-eq-bond",
        "module": "breaking",
        "name": "Bond's equation",
        "also": ["third theory of comminution"],
        "kind": "empirical",
        "equation": "W = 10*Wi*(1/sqrt(P80) - 1/sqrt(F80))",
        "symbols": {"W": "energy, kWh/t", "Wi": "work index, kWh/t"},
        "basis": "Tested: crushing and grinding, fitted.",
        "holds": "Sizes from about 0.1 to 25 mm.",
        "fails": "Fine grinding below that.",
        "source": "https://example.com/bond",
        "quote": "the third theory",
        "page": "page 4",
        "origin": "F. C. Bond, 1952",
        "check": "abs(10*13*(1/math.sqrt(100) - 1/math.sqrt(10000)) - 11.7) < 0.01",
        "checked": "2026-12-29",
    } | over


def write(root: Path, *entries, name: str = "breaking") -> Path:
    text = "".join(e if isinstance(e, str) else json.dumps(e) + "\n" for e in entries)
    (root / f"{name}.jsonl").write_text(text, encoding="utf-8")
    return root


def test_what_ships_has_no_fault_and_names_real_modules():
    assert q.check(q.HERE) == []
    modules = {p.stem for p in SKILL.parent.glob("*/references/*.md")}
    assert {p.stem for p in q.HERE.glob("*.jsonl")} <= modules
    assert {m for e in q.load(q.HERE)[0] for m in e["used_by"]} <= modules


def test_find_answers_with_the_limits_and_the_source(tmp_path, capsys):
    write(tmp_path, entry())
    assert q.main(["find", "bond"], tmp_path) == 0
    out = capsys.readouterr().out
    for part in (
        "W = 10*Wi",
        "Wi: work index",
        "Rests on: Tested: crushing",
        "Holds when: Sizes",
        "Fails when: Fine",
        "First published: F. C. Bond, 1952",
        "Source: https://example.com/bond, page 4, checked 2026-12-29",
        "empirical: fitted to tests",
    ):
        assert part in out


@pytest.mark.parametrize(
    "query",
    ["Bond", "bond equation", "BOND'S EQUATION", "third theory", "work index", "abc-eq-bond"],
)
def test_any_name_or_symbol_finds_it(tmp_path, query):
    write(tmp_path, entry())
    assert [e["id"] for e in q.find(tmp_path, query, None, 5)] == ["abc-eq-bond"]


def test_a_name_beats_a_mention_and_kind_narrows(tmp_path):
    other = entry(id="abc-eq-a", name="A thing", also=[], holds="Like Bond.", kind="law", origin="")
    write(tmp_path, other, entry())
    assert [e["id"] for e in q.find(tmp_path, "bond", None, 5)] == ["abc-eq-bond", "abc-eq-a"]
    assert [e["id"] for e in q.find(tmp_path, "bond", "law", 5)] == ["abc-eq-a"]
    assert len(q.find(tmp_path, "bond", None, 1)) == 1


def test_nothing_found_says_it_isnt_filed_and_not_that_its_false(tmp_path, capsys):
    write(tmp_path, entry())
    assert q.main(["find", "navier", "stokes"], tmp_path) == 1
    out = capsys.readouterr().out
    assert "not that it's false" in out and "ask the person whether to add it" in out
    assert q.find(tmp_path, "...", None, 5) == []


def test_show_and_modules(tmp_path, capsys):
    write(tmp_path, entry(origin="", page="", check=""))
    assert q.main(["show", "abc-eq-bond"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "First published" not in out and "Worked example" not in out
    assert q.main(["show", "abc-eq-none"], tmp_path) == 1
    assert q.main(["modules"], tmp_path) == 0
    assert "1 its own,   0 shared  breaking" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("change", "says"),
    [
        ({"holds": " "}, "holds is empty"),
        ({"id": "Bond"}, "isn't prefix-eq-word"),
        ({"module": "other"}, "isn't this file's name"),
        ({"kind": "fact"}, "isn't one of"),
        ({"basis": "Everyone uses it"}, "basis doesn't start"),
        ({"also": "x"}, "must be a list"),
        ({"used_by": ["breaking"]}, "other than its own"),
        ({"source": "http://example.com"}, "isn't an https link"),
        ({"quote": "word " * 26}, "over 25 words"),
        ({"checked": "today"}, "isn't YYYY-MM-DD"),
        ({"check": "1 > 2"}, "isn't true"),
        ({"check": "1 +"}, "can't run"),
        ({"check": "1/0 > 1"}, "can't run"),
        ({"check": "__import__('os').getcwd() == ''"}, "can't run"),
        ({"check": "math.__doc__ == ''"}, "can't run"),
        ({"check": "[x for x in (1,)] == [1]"}, "isn't allowed"),
        ({"check": "nothing == 1"}, "isn't defined"),
        ({"check": "sum(x**2 for x in range(4)) == 14"}, None),
    ],
)
def test_check_names_each_fault(tmp_path, capsys, change, says):
    write(tmp_path, entry(**change))
    assert q.main(["check"], tmp_path) == (1 if says else 0)
    assert (says or "0 finding(s)") in capsys.readouterr().out


def test_a_field_that_shares_an_entry_finds_it_there_and_never_files_it_twice(tmp_path, capsys):
    write(tmp_path, entry(used_by=["grinding"]))
    assert [e["id"] for e in q.find(tmp_path, "bond grinding", None, 5)] == ["abc-eq-bond"]
    assert q.main(["find", "bond"], tmp_path) == 0
    assert "Also used in: grinding" in capsys.readouterr().out
    assert q.main(["modules"], tmp_path) == 0
    assert "0 its own,   1 shared  grinding" in capsys.readouterr().out
    copy = entry(
        id="xyz-eq-bond", module="grinding", equation=" w = 10*Wi*(1/sqrt(P80)-1/sqrt(F80))"
    )
    write(tmp_path, copy, name="grinding")
    assert "states the same" in "".join(q.check(tmp_path))


def test_check_refuses_a_bad_line_a_missing_key_a_repeat_and_an_empty_folder(tmp_path):
    assert q.check(tmp_path) == ["no entries, so nothing was checked"]
    short = entry()
    del short["fails"]
    write(tmp_path, entry(), entry(), short, "[]\n", "{oops\n")
    found = "\n".join(q.check(tmp_path))
    for part in ("already used", "'fails'", "missing or extra: all of them", "not JSON"):
        assert part in found
