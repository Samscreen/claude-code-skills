"""The manufacturing skill's glossary.py finds, shows and checks terms as its module says.

Most tests build a small glossary in a temporary folder; one checks the shipped glossary.
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parent.parent / "skills" / "manufacturing" / "scripts" / "glossary.py"
)


def load():
    spec = importlib.util.spec_from_file_location("glossary", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


g = load()


def entry(i: str, term: str, **over) -> dict:
    e = {
        "id": i,
        "term": term,
        "domain": "welding",
        "topic": "weld types",
        "definition": f"A {term}.",
        "also_called": [],
        "avoid": [],
        "see_also": [],
        "us_ref": "",
        "intl": "",
        "lang": {},
        "units": "",
        "source": "https://example.com/x",
        "checked": "2026-12-04",
        "note": "",
    }
    e.update(over)
    return e


@pytest.fixture
def root(tmp_path: Path) -> Path:
    (tmp_path / "domains.json").write_text(
        json.dumps(
            [
                {"prefix": "WLD", "domain": "welding", "file": "welding.jsonl", "about": "welds"},
            ]
        ),
        encoding="utf-8",
    )
    rows = [
        entry(
            "WLD-fillet-weld",
            "fillet weld",
            also_called=["fillet"],
            see_also=["WLD-throat"],
            definition="A weld sized by its leg, or by its throat in ISO.",
            avoid=["leg called throat (they differ)"],
            intl="fillet weld (ISO 2553)",
            lang={"de": "Kehlnaht"},
            note="ISO gives the throat.",
        ),
        entry("WLD-throat", "throat", definition="Distance through a weld."),
    ]
    write(tmp_path, rows)
    return tmp_path


def write(root: Path, rows: list, name: str = "welding.jsonl") -> None:
    text = "\n".join(r if isinstance(r, str) else json.dumps(r) for r in rows) + "\n"
    (root / name).write_text(text, encoding="utf-8")


def test_a_clean_glossary_has_no_findings(root):
    assert g.check(root) == []


def test_the_shipped_glossary_passes_its_own_check():
    assert g.check(g.HERE) == []


def test_each_broken_rule_is_reported(root):
    bad = entry("WLD-fillet-weld", "")
    bad["domain"] = "forming"
    bad["also_called"] = "fillet"
    bad["lang"] = {"xx": "?"}
    bad["source"] = "http://example.com"
    bad["checked"] = "4 Dec"
    bad["see_also"] = ["WLD-nowhere"]
    write(root, [bad, entry("weld", "weld"), entry("CUT-kerf", "kerf"), "", "{not json"])
    out = "\n".join(g.check(root))
    for text in (
        "term is empty",
        "isn't this file's",
        "isn't a list of strings",
        "lang keys",
        "isn't an https link",
        "isn't YYYY-MM-DD",
        "WLD-nowhere",
        "isn't PREFIX-slug",
        "this file's prefix WLD",
        "blank line",
        "not JSON",
    ):
        assert text in out


def test_duplicate_ids_keys_and_missing_files_are_reported(root):
    extra = entry("WLD-throat", "throat")
    extra["colour"] = "x"
    reordered = {k: entry("WLD-root", "root")[k] for k in reversed(g.KEYS)}
    nosource = entry("WLD-toe", "toe", source="")
    write(
        root,
        [entry("WLD-throat", "throat"), entry("WLD-throat", "throat"), extra, reordered, nosource],
    )
    out = "\n".join(g.check(root))
    assert "already used" in out and "extra ['colour']" in out and "out of order" in out
    assert "no source and no note" in out
    (root / "domains.json").write_text(
        json.dumps(
            [
                {"prefix": "WLD", "domain": "welding", "file": "welding.jsonl", "about": ""},
                {"prefix": "WLD", "domain": "w2", "file": "gone.jsonl", "about": ""},
            ]
        ),
        encoding="utf-8",
    )
    out = "\n".join(g.check(root))
    assert "listed twice" in out and "gone.jsonl: listed in domains.json but missing" in out


def test_find_ranks_exact_terms_first(root):
    hits = g.find(root, "throat", None, 5)
    assert [h["id"] for h in hits] == ["WLD-throat", "WLD-fillet-weld"]
    assert g.find(root, "WLD-THROAT", None, 5)[0]["id"] == "WLD-throat"
    assert g.find(root, "fillet", None, 5)[0]["id"] == "WLD-fillet-weld"
    assert g.find(root, "fill", None, 5)[0]["id"] == "WLD-fillet-weld"
    assert g.find(root, "illet", None, 5)[0]["id"] == "WLD-fillet-weld"
    assert g.find(root, "kehlnaht", None, 5)[0]["id"] == "WLD-fillet-weld"
    assert g.find(root, "throat", "forming", 5) == []
    assert g.find(root, "nothing like it", None, 5) == []


def test_the_command_line(root, capsys, tmp_path):
    assert g.main(["find", "fillet"], root) == 0
    out = capsys.readouterr().out
    assert "WLD-fillet-weld  fillet weld" in out and "avoid:" in out and "note:" in out
    assert g.main(["find", "zzz"], root) == 1
    assert g.main(["show", "WLD-throat"], root) == 0
    assert '"term": "throat"' in capsys.readouterr().out
    assert g.main(["show", "WLD-none"], root) == 1
    assert g.main(["domains"], root) == 0
    assert "2 terms" in capsys.readouterr().out
    assert g.main(["check"], root) == 0
    company = tmp_path / "map.jsonl"
    company.write_text(
        "\n".join(
            [
                json.dumps({"our_term": "fillet", "means": ["WLD-fillet-weld"]}),
                "",
                json.dumps({"our_term": "x", "means": ["WLD-gone"]}),
                json.dumps({"our_term": "y", "means": "WLD-throat"}),
                "{bad",
            ]
        ),
        encoding="utf-8",
    )
    assert g.main(["check-map", str(company)], root) == 1
    out = capsys.readouterr().out
    assert "WLD-gone" in out and "means isn't a list" in out and "not JSON" in out


def test_a_map_that_checks_nothing_is_a_finding(root, tmp_path):
    company = tmp_path / "map.jsonl"
    company.write_text("\n", encoding="utf-8")
    assert "nothing was checked" in g.check_map(root, company)[0]
    company.write_text('{"mean": ["WLD-throat"]}\n["WLD-throat"]\n', encoding="utf-8")
    assert [f.split(":")[1] for f in g.check_map(root, company)] == ["1", "2"]


def test_a_map_saved_by_windows_with_a_mark_at_its_start_is_read(root, tmp_path):
    company = tmp_path / "map.jsonl"
    company.write_text('{"means": ["WLD-throat"]}\n', encoding="utf-8-sig")
    assert g.check_map(root, company) == []
