"""Command-line entry point: ``skillcheck [ROOT] [MODE]``.

The modes are ``--due [DATE]``, ``--verify``, ``--outdated``, ``--examples``, ``--triggers [NAME
...]``, ``--tries [NAME ...]``, ``--bom``, ``--bom-check``, ``--links``, ``--new SKILL``,
``--new-module MODULE SKILL``, ``--move MODULE SKILL``, ``--release-assets VERSION DIR``,
``--hash-name NAME ...`` and ``--time STAMP [ZONE]``, one at a time. With none, it runs every rule
on the repository. ``--project`` points the run, ``--due``, ``--verify``, ``--examples``,
``--triggers`` and ``--tries`` at a repository's own skills in ``.claude/``.
"""

import argparse
from datetime import UTC, date, datetime
from pathlib import Path

from skillcheck import bom, examples, move, outdated, release, scaffold, triggers
from skillcheck.core import content, facts, links, modules, times
from skillcheck.core.checks import PLACEHOLDER, check_repository

# The modes that read a whole repository, or write to one, and so never take --project.
WHOLE_REPOSITORY = (
    "outdated",
    "bom",
    "bom_check",
    "links",
    "new",
    "new_module",
    "move",
    "release_assets",
    "hash_name",
    "time",
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="skillcheck", description="Check the skills and plugin catalog in a repository."
    )
    parser.add_argument(
        "root", nargs="?", default=".", type=Path, help="repository root (default: .)"
    )
    # A flag rather than detected: a catalog repository whose catalog went missing looks just
    # like a repository's own .claude/, and must still fail (docs/decisions.md, 2026-11-24).
    parser.add_argument(
        "--project",
        action="store_true",
        help="check the repository's own skills, in ROOT/.claude/skills: every rule but the "
        "catalog's, with paths shown from .claude; works alone or with --due, --verify, "
        "--examples, --triggers and --tries",
    )
    # These two answer by the date and the network, so the scheduled freshness workflow runs
    # them. A pull request's checks depend only on the commit.
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--due",
        nargs="?",
        const=date.today(),
        type=_day,
        metavar="DATE",
        help="list the facts to check again by today, or by DATE (YYYY-MM-DD), with those "
        "naming an end of support within six months of it, or one passed since their check",
    )
    mode.add_argument(
        "--verify",
        action="store_true",
        help="fetch each fact's source and look for its quote (uses the network)",
    )
    mode.add_argument(
        "--outdated",
        action="store_true",
        help="name each dependency behind its newest release, past a "
        f"{outdated.COOLDOWN_DAYS}-day wait (uses the network)",
    )
    mode.add_argument(
        "--examples",
        action="store_true",
        help="run each code example in the skills under its language's own tool",
    )
    # Each request is a model call, so this runs by hand, never in CI.
    mode.add_argument(
        "--triggers",
        nargs="*",
        metavar="NAME",
        help="ask Claude Code each trigger evaluation, of every skill and module or those named, "
        "and check it reached the right one (one model call each)",
    )
    mode.add_argument(
        "--tries",
        nargs="*",
        metavar="NAME",
        help="write the requests the owner tries by hand on claude.ai",
    )
    # The dependency map changes whenever a lockfile does. A session rebuilds it with --bom, and
    # every pull request, the weekly run and the release run --bom-check.
    mode.add_argument(
        "--bom",
        action="store_true",
        help=f"write the dependency map: {bom.BOM} and {bom.MAP}",
    )
    mode.add_argument(
        "--bom-check",
        action="store_true",
        help="name each dependency-map file that no longer matches the repository",
    )
    mode.add_argument(
        "--links",
        action="store_true",
        help=f"write each skill's {links.PAGE}, what goes with each module, from {links.MAP}",
    )
    mode.add_argument(
        "--new",
        metavar="SKILL",
        help="write a new skill made of modules, each unfinished part marked for the checks",
    )
    mode.add_argument(
        "--new-module",
        nargs=2,
        metavar=("MODULE", "SKILL"),
        help="add a module to a skill: its file, router row and trigger tests",
    )
    mode.add_argument(
        "--move",
        nargs=2,
        metavar=("MODULE", "SKILL"),
        help="give a module a new home skill, updating both routers, the roadmap and the record",
    )
    mode.add_argument(
        "--release-assets",
        nargs=2,
        metavar=("VERSION", "DIR"),
        help="build what a release of VERSION publishes beside its tag, into DIR",
    )
    mode.add_argument(
        "--hash-name",
        nargs="+",
        metavar="NAME",
        help=f"print the line to add to {content.NAMES} for each name the repository withholds",
    )
    mode.add_argument(
        "--time",
        nargs="+",
        metavar=("STAMP", "ZONE"),
        help="give STAMP, an ISO 8601 time with its offset, in UTC and derived in ZONE, such as "
        "America/New_York; now is the current time",
    )
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        # A missing root would otherwise report zero findings, which reads as a pass.
        parser.error(f"{args.root} is not a directory")
    if args.project:
        if any(getattr(args, name) for name in WHOLE_REPOSITORY):
            parser.error(
                "--project works alone or with --due, --verify, --examples, --triggers and --tries"
            )
        args.root = args.root / ".claude"
        if not (args.root / "skills").is_dir():
            # Nothing to check reads as a pass, so it fails instead, as a missing root does.
            parser.error(f"{args.root / 'skills'} is not a directory")
    if args.time:
        return _time(*args.time)
    if args.hash_name:
        for name in args.hash_name:
            try:
                print(content.hash_line(name))
            except ValueError as exc:
                parser.error(str(exc))
        return 0
    if args.due is not None:
        return _due(args.root, args.due)
    if args.verify:
        return _verify(args.root)
    if args.outdated:
        lines, summary, code = outdated.report(outdated.scan(args.root))
        for line in lines:
            print(line)
        print(summary)
        return code
    if args.examples:
        lines, summary, code = examples.check(args.root).report()
        for line in lines:
            print(line)
        print(summary)
        return code
    if args.triggers is not None:
        lines, summary, code = triggers.run_all(args.root, args.triggers)
        for line in lines:
            print(line)
        print(summary)
        return code
    if args.tries is not None:
        print(triggers.tries(args.root, args.tries), end="")
        return 0
    if args.bom:
        for path in bom.write(args.root):
            print(f"wrote {path}")
        print(f"skillcheck: dependency map written, {_summary(args.root)}")
        return 0
    if args.links:
        found = [
            module
            for page in sorted((args.root / "skills").glob("*/SKILL.md"))
            for module in (modules.router(page.parent) or ([], []))[0]
        ]
        for path in links.write(args.root, found):
            print(f"wrote {path}")
        print(f"skillcheck: what goes with each of {len(found)} module(s)")
        return 0
    if args.release_assets:
        return _release(args.root, *args.release_assets)
    if args.new:
        return _new(args.root, args.new)
    if args.new_module:
        return _new_module(args.root, *args.new_module)
    if args.move:
        return _move(args.root, *args.move)
    if args.bom_check:
        old = bom.stale(args.root)
        for path in old:
            print(f"{path}: bom: out of date; run `uv run skillcheck --bom`")
        print(f"skillcheck: dependency map, {_summary(args.root)}, {len(old)} file(s) out of date")
        return 1 if old else 0

    report = check_repository(args.root, project=args.project)
    for finding in report.findings:
        print(f"{finding.path}: {finding.rule}: {finding.message}")
    for warning in report.warnings:
        print(f"{warning.path}: {warning.rule}: warning: {warning.message}")
    # Always printed, so a run that checked nothing says so rather than looking like a pass.
    print(report.summary())
    return 1 if report.findings else 0


def _time(text: str, zone: str | None = None, *extra: str) -> int:
    if extra:
        print(f"time: one stamp and at most one zone, not also {' '.join(extra)}")
        return 2
    if text == "now":
        text = datetime.now(UTC).isoformat(timespec="minutes")
    try:
        print(times.stamp(text, zone))
    except times.TimeError as error:
        print(f"time: {error}")
        return 2
    return 0


def _release(root: Path, version: str, out: str) -> int:
    found = release.problems(root, version)
    for problem in found:
        print(f"release: {problem}")
    if not found:
        try:
            for name in release.build(root, version, Path(out)):
                print(f"wrote {Path(out) / name}")
        except release.ReleaseError as error:
            print(f"release: {error}")
            found = [str(error)]
    print(f"skillcheck: release {version}, {len(found)} problem(s)")
    return 1 if found else 0


def _new(root: Path, name: str) -> int:
    try:
        written = scaffold.create(root, name)
    except scaffold.ScaffoldError as error:
        print(f"new: {error}")
        return 1
    for path in written:
        print(f"wrote {path.as_posix()}")
    print(
        f"skillcheck: new skill {name}, {len(written)} file(s). Fill in each part marked "
        f"{PLACEHOLDER}, add its modules with --new-module, then follow "
        "docs/authoring-a-skill.md from step 2"
    )
    return 0


def _new_module(root: Path, name: str, skill: str) -> int:
    try:
        written = scaffold.create_module(root, name, skill)
    except scaffold.ScaffoldError as error:
        print(f"new-module: {error}")
        return 1
    for path in written:
        print(f"wrote {path.as_posix()}")
    print(
        f"skillcheck: new module {name} in {skill}, {len(written)} file(s). Fill in each part "
        f"marked {PLACEHOLDER}, then follow docs/authoring-a-skill.md from step 2"
    )
    return 0


def _move(root: Path, name: str, skill: str) -> int:
    try:
        changed = move.move(root, name, skill)
    except move.MoveError as error:
        print(f"move: {error}")
        return 1
    for line in changed:
        print(line)
    print(
        f"skillcheck: moved {name} to {skill}. Run skillcheck, then the trigger tests, and "
        "update each skill's description if its scope changed"
    )
    return 0


def _summary(root: Path) -> str:
    inventory = bom.collect(root)
    parts = len(inventory.packages) + len(inventory.tools) + len(inventory.actions)
    return f"{parts} dependencies, {len(inventory.services)} services"


def _day(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a YYYY-MM-DD date") from None


def _due(root: Path, by: date) -> int:
    found = facts.collect(root)
    due = 0
    for fact in found:
        reasons = [f"was to be checked again by {fact.check_by}"] if fact.check_by <= by else []
        reasons += facts.support_ending(fact, by)
        for reason in reasons:
            print(f"{fact.path}:{fact.line}: due: `{fact.id}` {reason}")
        due += bool(reasons)
    print(f"skillcheck: {len(found)} fact(s), {due} due by {by}")
    return 1 if due else 0


def _verify(root: Path) -> int:
    found = facts.collect(root)
    problems = list(facts.verify(found))
    for fact, problem in problems:
        print(f"{fact.path}:{fact.line}: verify: `{fact.id}`: {problem}")
    quoted = sum(1 for fact in found if fact.quotes)
    print(
        f"skillcheck: {len(found)} fact(s), {quoted} with a quote to look for, "
        f"{len(problems)} not confirmed"
    )
    return 1 if problems else 0
