#!/usr/bin/env python3
"""Look up, show and check the manufacturing glossary, and check a company's map onto it.

The glossary is JSON Lines under `assets/glossary/`, one file per domain, listed in
`assets/glossary/domains.json`. A session looks a term up rather than reading a file whole,
since the files are far larger than a session should load.

    glossary.py find "fillet weld"        terms, synonyms or IDs that match, best first
    glossary.py find throat --domain welding --limit 5
    glossary.py show WLD-fillet-weld      one entry in full
    glossary.py domains                   each domain, its prefix and its term count
    glossary.py check                     the glossary's own rules; exit 1 on any finding
    glossary.py check-map MAP.jsonl       a company map's references; exit 1 on any finding

`check-map` reads a company's own JSON Lines map, whose entries name glossary IDs in a
`means` list, and reports each ID the glossary lacks. It needs Python 3.9 or newer and
nothing else.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "assets" / "glossary"
KEYS = [
    "id", "term", "domain", "topic", "definition", "also_called", "avoid", "see_also",
    "us_ref", "intl", "lang", "units", "source", "checked", "note",
]
LISTS = ("also_called", "avoid", "see_also")
LANGS = {"de", "es", "fr", "it", "zh", "ja"}
ID_RE = re.compile(r"^([A-Z]{2,4})-[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def load_domains(root: Path) -> list[dict]:
    """Return the domain list: each has prefix, file, domain and about."""
    return json.loads((root / "domains.json").read_text(encoding="utf-8"))


def load(root: Path) -> tuple[list[dict], list[str]]:
    """Read every domain file. Return the entries and any lines that wouldn't parse."""
    entries, problems = [], []
    for d in load_domains(root):
        path = root / d["file"]
        if not path.exists():
            problems.append(f"{d['file']}: listed in domains.json but missing")
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                problems.append(f"{d['file']}:{n}: blank line")
                continue
            try:
                e = json.loads(line)
            except json.JSONDecodeError as err:
                problems.append(f"{d['file']}:{n}: not JSON ({err.msg})")
                continue
            e["_where"] = f"{d['file']}:{n}"
            e["_prefix"] = d["prefix"]
            e["_domain"] = d["domain"]
            entries.append(e)
    return entries, problems


def check(root: Path) -> list[str]:
    """Every rule the glossary keeps, as one finding per broken rule."""
    entries, findings = load(root)
    domains = load_domains(root)
    prefixes = [d["prefix"] for d in domains]
    if len(set(prefixes)) != len(prefixes):
        findings.append("domains.json: a prefix is listed twice")
    seen: dict[str, str] = {}
    for e in entries:
        w = e["_where"]
        keys = [k for k in e if not k.startswith("_")]
        if keys != KEYS:
            missing = [k for k in KEYS if k not in keys]
            extra = [k for k in keys if k not in KEYS]
            if missing or extra:
                findings.append(f"{w}: keys missing {missing} or extra {extra}")
            else:
                findings.append(f"{w}: keys out of order")
            continue
        i = e["id"]
        m = ID_RE.match(i) if isinstance(i, str) else None
        if not m:
            findings.append(f"{w}: id {i!r} isn't PREFIX-slug")
        elif m.group(1) != e["_prefix"]:
            findings.append(f"{w}: id {i} doesn't start with this file's prefix {e['_prefix']}")
        if i in seen:
            findings.append(f"{w}: id {i} already used at {seen[i]}")
        seen[i] = w
        if e["domain"] != e["_domain"]:
            findings.append(f"{w}: domain {e['domain']!r} isn't this file's {e['_domain']!r}")
        for k in ("term", "definition"):
            if not isinstance(e[k], str) or not e[k].strip():
                findings.append(f"{w}: {k} is empty")
        for k in LISTS:
            if not isinstance(e[k], list) or not all(isinstance(x, str) for x in e[k]):
                findings.append(f"{w}: {k} isn't a list of strings")
        if not isinstance(e["lang"], dict) or not set(e["lang"]) <= LANGS:
            findings.append(f"{w}: lang keys must be among {sorted(LANGS)}")
        if e["source"] and not str(e["source"]).startswith("https://"):
            findings.append(f"{w}: source isn't an https link")
        if not e["source"] and not e["note"]:
            findings.append(f"{w}: no source and no note saying why")
        if not isinstance(e["checked"], str) or not DATE_RE.match(e["checked"]):
            findings.append(f"{w}: checked isn't YYYY-MM-DD")
    ids = set(seen)
    for e in entries:
        if list(e)[: len(KEYS)] != KEYS:
            continue
        for ref in e["see_also"]:
            if ref not in ids:
                findings.append(f"{e['_where']}: see_also names {ref}, which no entry has")
    return findings


def check_map(root: Path, map_path: Path) -> list[str]:
    """Each glossary ID a company map names in `means` that the glossary lacks."""
    entries, findings = load(root)
    ids = {e.get("id") for e in entries}
    # Windows PowerShell and Notepad put a mark at the start of a UTF-8 file.
    lines = map_path.read_text(encoding="utf-8-sig").splitlines()
    if not any(line.strip() for line in lines):
        findings.append(f"{map_path.name}: no rows, so nothing was checked")
    for n, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as err:
            findings.append(f"{map_path.name}:{n}: not JSON ({err.msg})")
            continue
        if not isinstance(row, dict) or "means" not in row:
            findings.append(f"{map_path.name}:{n}: no `means`, so its terms weren't checked")
            continue
        means = row["means"]
        if not isinstance(means, list):
            findings.append(f"{map_path.name}:{n}: means isn't a list")
            continue
        for ref in means:
            if ref not in ids:
                findings.append(f"{map_path.name}:{n}: means {ref}, which the glossary lacks")
    return findings


def score(e: dict, q: str) -> int:
    """How well an entry matches a query: 0 is no match, higher is better."""
    q = q.lower()
    term = e.get("term", "").lower()
    names = [term] + [a.lower() for a in e.get("also_called", [])]
    if e.get("id", "").lower() == q:
        return 100
    if term == q:
        return 90
    if q in names:
        return 80
    if any(n.startswith(q) for n in names):
        return 60
    if any(q in n for n in names):
        return 40
    if q in e.get("intl", "").lower() or q in " ".join(e.get("lang", {}).values()).lower():
        return 30
    if q in e.get("definition", "").lower():
        return 10
    return 0


def find(root: Path, query: str, domain: str | None, limit: int) -> list[dict]:
    """The best matches for a query, at most `limit` of them."""
    entries, _ = load(root)
    hits = [(score(e, query), e) for e in entries if not domain or e.get("domain") == domain]
    hits = [h for h in hits if h[0] > 0]
    hits.sort(key=lambda h: (-h[0], h[1].get("term", "")))
    return [e for _, e in hits[:limit]]


def brief(e: dict) -> str:
    """One entry on a few lines: what a session needs to use the term right."""
    out = [f"{e['id']}  {e['term']}  [{e['domain']}: {e['topic']}]", f"  {e['definition']}"]
    if e["also_called"]:
        out.append("  also called: " + "; ".join(e["also_called"]))
    if e["avoid"]:
        out.append("  avoid: " + "; ".join(e["avoid"]))
    if e["intl"]:
        out.append("  international: " + e["intl"])
    if e["note"]:
        out.append("  note: " + e["note"])
    return "\n".join(out)


def main(argv: list[str] | None = None, root: Path = HERE) -> int:
    # A pipe on Windows would otherwise take the old code page, and stop at the first character
    # it lacks.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("query")
    f.add_argument("--domain")
    f.add_argument("--limit", type=int, default=8)
    s = sub.add_parser("show")
    s.add_argument("id")
    sub.add_parser("domains")
    sub.add_parser("check")
    m = sub.add_parser("check-map")
    m.add_argument("map", type=Path)
    a = p.parse_args(argv)

    if a.cmd == "find":
        hits = find(root, a.query, a.domain, a.limit)
        if not hits:
            print(f"no term matches {a.query!r}")
            return 1
        print("\n\n".join(brief(e) for e in hits))
        return 0
    if a.cmd == "show":
        entries, _ = load(root)
        for e in entries:
            if e.get("id") == a.id:
                print(json.dumps({k: e[k] for k in KEYS if k in e}, indent=2, ensure_ascii=False))
                return 0
        print(f"no entry {a.id}")
        return 1
    if a.cmd == "domains":
        entries, _ = load(root)
        for d in load_domains(root):
            n = sum(1 for e in entries if e["_prefix"] == d["prefix"])
            print(f"{d['prefix']:<4} {d['domain']:<24} {n:>4} terms  {d['about']}")
        return 0
    findings = check(root) if a.cmd == "check" else check_map(root, a.map)
    for x in findings:
        print(x)
    print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
