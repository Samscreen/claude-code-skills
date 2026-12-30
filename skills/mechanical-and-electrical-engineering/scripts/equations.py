#!/usr/bin/env python3
"""Look up an equation, theorem, law or theory: what it says, when it holds, and its source.

The entries are JSON Lines under `assets/equations/`, one file per module whose rules rest on
them. A session looks one up rather than reading a file whole.

    equations.py find "bond"              names, other names and statements that match, best first
    equations.py find buckling --kind law --limit 3
    equations.py show crh-eq-bond         one entry in full
    equations.py modules                  each module and how many entries it has
    equations.py check                    every entry's shape and worked example; exit 1 on a fault

It needs Python 3.9 or newer and nothing else.
"""

from __future__ import annotations

import argparse
import ast
import io
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "assets" / "equations"
TEXT = ("id", "module", "name", "kind", "equation", "basis", "holds", "fails", "source", "quote",
        "checked")  # fmt: skip
KEYS = ("id", "module", "name", "also", "kind", "equation", "symbols", "basis", "holds",
        "fails", "source", "quote", "page", "origin", "check", "checked")  # fmt: skip
BASES = ("Derived", "Tested", "Standard", "Habit")
FILLER = set(
    "a an the of in on at to for from by and or is are do does what why how when which who my our i "
    "it its that this will can long much many equation formula law theorem rule".split()
)
OPTIONAL = {"used_by"}  # other modules whose rules rest on the same entry
KINDS = ("law", "theorem", "definition", "model", "empirical", "rule of thumb")
WHAT = {
    "law": "a law: holds everywhere inside its limits",
    "theorem": "a theorem: proved from its assumptions",
    "definition": "a definition: true because the word means that",
    "model": "a model: a simplified picture, only as good as its assumptions",
    "empirical": "empirical: fitted to tests, so stay inside what was tested",
    "rule of thumb": "a rule of thumb: a starting point, never a proof",
}
ID_RE = re.compile(r"^[a-z0-9]{2,5}-eq-[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SAFE_CALLS = {"abs": abs, "round": round, "min": min, "max": max, "sum": sum, "range": range}
SAFE_NODES = (
    ast.Expression, ast.Constant, ast.BinOp, ast.UnaryOp, ast.Compare, ast.BoolOp, ast.Call,
    ast.Attribute, ast.Name, ast.Load, ast.Store, ast.operator, ast.unaryop, ast.cmpop, ast.boolop,
    ast.List, ast.Tuple, ast.GeneratorExp, ast.comprehension,
)  # fmt: skip


def load(root: Path) -> tuple[list[dict], list[str]]:
    """Every entry, and a finding for each line that isn't one."""
    entries, findings = [], []
    for path in sorted(root.glob("*.jsonl")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            try:
                entry = json.loads(line)
            except json.JSONDecodeError as err:
                findings.append(f"{path.name}:{n}: not JSON ({err.msg})")
                continue
            if not isinstance(entry, dict) or set(entry) - OPTIONAL != set(KEYS):
                odd = set(KEYS) ^ (set(entry) - OPTIONAL) if isinstance(entry, dict) else "all of them"
                findings.append(f"{path.name}:{n}: these keys are missing or extra: {odd}")
                continue
            entry.setdefault("used_by", [])
            entry["_where"] = f"{path.name}:{n}"
            entry["_file"] = path.stem
            entries.append(entry)
    return entries, findings


def holds_true(expression: str) -> bool:
    """Whether a worked example is true. It may use arithmetic and `math`, and nothing else."""
    tree = ast.parse(expression, mode="eval")
    bound = {
        n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
    }
    for node in ast.walk(tree):
        if not isinstance(node, SAFE_NODES):
            raise ValueError(f"{type(node).__name__} isn't allowed")
        if isinstance(node, ast.Attribute):
            owner = node.value
            if not isinstance(owner, ast.Name) or owner.id != "math" or node.attr.startswith("_"):
                raise ValueError("only math's own functions are allowed")
        if isinstance(node, ast.Name) and node.id not in bound | {"math"} | set(SAFE_CALLS):
            raise ValueError(f"{node.id} isn't defined")
    scope = {"__builtins__": {}, "math": math, **SAFE_CALLS}
    return eval(compile(tree, "<check>", "eval"), scope) is True  # noqa: S307


def check(root: Path) -> list[str]:
    """Each fault in the entries, one line each."""
    entries, findings = load(root)
    if not entries:
        findings.append("no entries, so nothing was checked")
    seen: dict[str, str] = {}
    stated: dict[str, str] = {}
    for e in entries:
        where = e["_where"]
        for key in TEXT:
            if not isinstance(e[key], str) or not e[key].strip():
                findings.append(f"{where}: {key} is empty")
        if not ID_RE.match(str(e["id"])):
            findings.append(f"{where}: id {e['id']!r} isn't prefix-eq-word")
        if e["id"] in seen:
            findings.append(f"{where}: id {e['id']} is already used at {seen[e['id']]}")
        seen[e["id"]] = where
        if e["module"] != e["_file"]:
            findings.append(f"{where}: module {e['module']!r} isn't this file's name")
        if e["kind"] not in KINDS:
            findings.append(f"{where}: kind {e['kind']!r} isn't one of {', '.join(KINDS)}")
        if str(e["basis"]).partition(":")[0] not in BASES:
            findings.append(f"{where}: basis doesn't start with one of {', '.join(BASES)}")
        if not isinstance(e["used_by"], list) or e["module"] in e["used_by"]:
            findings.append(f"{where}: used_by must be a list of modules other than its own")
        statement = re.sub(r"\s+", "", str(e["equation"])).lower()
        if statement in stated:
            findings.append(f"{where}: {stated[statement]} states the same; keep one, with used_by")
        stated[statement] = where
        if not isinstance(e["also"], list) or not isinstance(e["symbols"], dict):
            findings.append(f"{where}: also must be a list, and symbols an object")
        if not str(e["source"]).startswith("https://"):
            findings.append(f"{where}: source isn't an https link")
        if len(str(e["quote"]).split()) > 25:
            findings.append(f"{where}: the quote is over 25 words")
        if not DATE_RE.match(str(e["checked"])):
            findings.append(f"{where}: checked isn't YYYY-MM-DD")
        if e["check"]:
            try:
                if not holds_true(e["check"]):
                    findings.append(f"{where}: its worked example isn't true")
            except (SyntaxError, ValueError, TypeError, ArithmeticError) as err:
                findings.append(f"{where}: its worked example can't run ({err})")
    return findings


def words_of(text: str) -> list[str]:
    """The words that carry meaning, each cut to its stem: `lasting` finds `last` and `lasts`."""
    found = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in FILLER]
    return [re.sub(r"(?<=...)(ing|es|s|e)$", "", w) for w in found]


def score(entry: dict, query: str, every_word: bool = True) -> int:
    """How well an entry matches: 0 is no match. Each word must appear, or half with `every_word`
    off."""
    query = query.lower().replace("'s", "").strip()
    names = [n.lower().replace("'s", "") for n in [entry["name"], *entry["also"]]]
    if query in (entry["id"], *names):
        return 100
    words = words_of(query)
    named = set(re.findall(r"[a-z0-9]+", " ".join(names)))
    symbols = " ".join(entry["symbols"].values())
    text = " ".join([entry["equation"], symbols, entry["holds"], entry["module"], entry["origin"]])
    text += " " + " ".join(entry["used_by"])
    every = named | set(re.findall(r"[a-z0-9]+", text.lower()))
    seen = sum(any(e.startswith(w) for e in every) for w in words)
    if not words or seen < len(words) and (every_word or 2 * seen < len(words)):
        return 0
    in_name = sum(any(n.startswith(w) for n in named) for w in words)
    return 10 + 80 * in_name // len(words)


def find(
    root: Path, query: str, kind: str | None, limit: int, every_word: bool = True
) -> list[dict]:
    """The best matches, at most `limit` of them."""
    hits = [(score(e, query, every_word), e) for e in load(root)[0] if kind in (None, e["kind"])]
    hits = sorted((h for h in hits if h[0]), key=lambda h: (-h[0], h[1]["name"]))
    return [e for _, e in hits[:limit]]


def show(e: dict) -> str:
    """One entry as a person needs it: what it says, its limits, and where that comes from."""
    lines = [f"{e['name']}  [{e['id']}, {e['module']}]", f"  {e['equation']}"]
    if e["used_by"]:
        lines[0] += f"\n  Also used in: {', '.join(e['used_by'])}"
    lines += [f"    {symbol}: {meaning}" for symbol, meaning in e["symbols"].items()]
    lines += [f"  What it is: {WHAT.get(e['kind'], e['kind'])}", f"  Rests on: {e['basis']}"]
    lines.append(f"  Holds when: {e['holds']}")
    lines.append(f"  Fails when: {e['fails']}")
    if e["origin"]:
        lines.append(f"  First published: {e['origin']}")
    page = f", {e['page']}" if e["page"] else ""
    lines.append(f"  Source: {e['source']}{page}, checked {e['checked']}")
    lines.append(f'    "{e["quote"]}"')
    if e["check"]:
        lines.append(f"  Worked example, true when run: {e['check']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None, root: Path = HERE) -> int:
    # A pipe on Windows would otherwise take the old code page, and stop at the first character
    # it lacks.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    finder = commands.add_parser("find")
    finder.add_argument("query", nargs="+")
    finder.add_argument("--kind", choices=KINDS)
    finder.add_argument("--limit", type=int, default=5)
    commands.add_parser("show").add_argument("id")
    commands.add_parser("modules")
    commands.add_parser("check")
    args = parser.parse_args(argv)
    if args.command == "find":
        hits = find(root, " ".join(args.query), args.kind, args.limit)
        if not hits:
            print(f"Nothing on file matches {' '.join(args.query)!r}. That means it isn't filed")
            print("here, not that it's false. Try its other names, then find it at a primary source,")
            print("say it was looked up now, and ask the person whether to add it.")
            near = find(root, " ".join(args.query), args.kind, args.limit, every_word=False)
            if near:
                print("\nNearest on file, by name. Each may be about something else:")
                print("\n".join(f"  {e['id']}: {e['name']} ({e['module']})" for e in near))
            return 1
        print("\n\n".join(show(e) for e in hits))
        return 0
    if args.command == "show":
        for e in load(root)[0]:
            if e["id"] == args.id:
                print(show(e))
                return 0
        print(f"no entry {args.id}")
        return 1
    if args.command == "modules":
        counts: dict[str, int] = {}
        shared: dict[str, int] = {}
        for e in load(root)[0]:
            counts[e["module"]] = counts.get(e["module"], 0) + 1
            for name in e["used_by"]:
                shared[name] = shared.get(name, 0) + 1
        for name in sorted(counts | shared):
            print(f"{counts.get(name, 0):4} its own, {shared.get(name, 0):3} shared  {name}")
        print(f"{sum(counts.values()):4} in all")
        return 0
    findings = check(root)
    print("\n".join([*findings, f"{len(findings)} finding(s)"]))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
