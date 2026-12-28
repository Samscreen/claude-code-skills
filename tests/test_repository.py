"""This repository passes its own checks, and still carries what those checks compare."""

import re
import subprocess
from collections import defaultdict
from pathlib import Path

import pytest
import yaml

from skillcheck.core.checks import check_repository

ROOT = Path(__file__).resolve().parent.parent
# The workflows this repository runs, and the ones its skills ship for other repositories.
RUN = sorted((ROOT / ".github" / "workflows").glob("*.y*ml"))
SHIPPED = sorted(ROOT.glob("skills/*/assets/workflows/*.y*ml"))
USES = re.compile(r"uses: ([\w.-]+/[\w.-]+)@([0-9a-f]{40}) # (v\d+\.\d+\.\d+)$")


def test_this_repository_passes_its_own_checks():
    report = check_repository(ROOT)
    assert report.findings == []
    # Deleting the roadmap, the README's skill table or the standard would otherwise switch
    # their checks off silently, which reads exactly like passing them.
    assert report.roadmap_entries
    assert report.readme_entries
    assert report.standard_version is not None
    assert report.facts


def test_this_repositorys_workflows_pass_zizmor():
    # The skill tells every repository to scan its workflows in CI, so this one does, and the
    # ones its skills ship.
    workflows = [str(path) for path in RUN + SHIPPED]
    result = subprocess.run(
        ["zizmor", "--offline", *workflows], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("path", RUN + SHIPPED, ids=lambda path: path.relative_to(ROOT).as_posix())
def test_each_workflow_is_narrow_bounded_and_pinned(path):
    text = path.read_text(encoding="utf-8")
    workflow = yaml.safe_load(text)
    # Wider grants belong to the job that needs them, never to the whole workflow.
    assert workflow["permissions"] == {"contents": "read"}
    assert all("timeout-minutes" in job for job in workflow["jobs"].values())
    uses = [line.strip().removeprefix("- ") for line in text.splitlines() if "uses:" in line]
    # The hold check alone reads only the API and uses no action; any action is pinned.
    assert uses or path.name == "hold.yml", "each workflow but the hold check checks out code"
    assert all(USES.fullmatch(line) for line in uses), uses
    steps = [step for job in workflow["jobs"].values() for step in job["steps"]]
    checkouts = [step for step in steps if step.get("uses", "").startswith("actions/checkout@")]
    assert all(step["with"]["persist-credentials"] is False for step in checkouts)


def test_each_action_is_pinned_to_one_commit_everywhere():
    # Dependabot moves the pins in .github/workflows only, so a skill's copies follow by hand.
    pins = defaultdict(set)
    for path in RUN + SHIPPED:
        for line in path.read_text(encoding="utf-8").splitlines():
            found = USES.fullmatch(line.strip().removeprefix("- "))
            if found:
                pins[found[1]].add(found[2] + " # " + found[3])
    assert pins
    split = {action: sorted(found) for action, found in pins.items() if len(found) > 1}
    assert not split, (
        "pin each action to the commit this repository's own workflows use, in the skills' "
        f"assets/workflows too: {split}"
    )


def test_every_tracked_shell_script_passes_shellcheck():
    # cloud-setup.sh runs in every cloud session that installs the skills, and wrap-check.sh
    # ships to users; neither is a Markdown example, so the examples check never reads them.
    # cloud-setup.sh is lines to append to a setup script, so it names no shell of its own.
    listed = subprocess.run(
        ["git", "ls-files", "*.sh"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    assert listed
    linted = subprocess.run(
        ["shellcheck", "--shell=bash", "--severity=warning", *listed],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert linted.returncode == 0, linted.stdout


def test_a_document_nothing_links_to_fires(repo):
    (repo.root / "docs").mkdir()
    pages = {
        "README.md": "[Used](docs/used.md#part)\n",
        "docs/used.md": "[Next](next.md)\n",
        "docs/next.md": "Linked from a page.\n",
        "docs/alone.md": "# Alone\n\n[Itself](#alone) and [again](alone.md)\n",
    }
    for name, text in pages.items():
        (repo.root / name).write_text(text, encoding="utf-8")
    assert [(f.path, f.rule, f.message) for f in check_repository(repo.root).findings] == [
        ("docs/alone.md", "docs", "no other document links to it or names it")
    ]
    # With no README there's no page a reader starts from, so nothing is held to it.
    (repo.root / "README.md").unlink()
    assert check_repository(repo.root).findings == []


def test_a_document_an_index_names_counts_as_found(repo):
    pages = {
        "README.md": "The reports are in `docs/reports/`; read `docs/plan.md` first.\n",
        "docs/plan.md": "Its sibling is `next.md`.\n",
        "docs/next.md": "# Next\n",
        ".claude/skills/steward/notes.md": "Read `docs/merging.md` first.\n",
        "docs/merging.md": "# Merging\n",
        "docs/reports/README.md": "| `one report.md` | sent |\n\nEach folder has a `README.md`.\n",
        "docs/reports/files/one report.md": "This is `one report.md`; see `plan.md`.\n",
        # Named only from a folder that doesn't hold it, by itself, or as every folder's README.
        "docs/reports/files/lost.md": "This is `lost.md`.\n",
        "docs/other/plan.md": "# Another plan\n",
        "docs/reports/files/README.md": "# Files\n",
    }
    for name, text in pages.items():
        (repo.root / name).parent.mkdir(parents=True, exist_ok=True)
        (repo.root / name).write_text(text, encoding="utf-8")
    # A page that isn't text throughout is still read for what it names.
    (repo.root / "docs/next.md").write_bytes(b"\xff [Told](told.md)\n")
    (repo.root / "docs/told.md").write_text("# Told\n", encoding="utf-8")
    found = [f for f in check_repository(repo.root).findings if f.rule != "unicode"]
    assert sorted(f.path for f in found) == [
        "docs/other/plan.md",
        "docs/reports/files/README.md",
        "docs/reports/files/lost.md",
    ]


def test_a_roadmap_naming_another_plugin_than_the_catalog_fires(repo):
    repo.skill("one-skill")
    repo.skill("two-skill")
    repo.catalog(repo.plugin("tools", "./skills/one-skill", "./skills/two-skill"))
    rows = "| Skill | Plugin | Status |\n|---|---|---|\n| `one-skill` | `tools` | shipped |\n"
    rows += "| `two-skill` | `other` | shipped |\n"
    (repo.root / "ROADMAP.md").write_text(rows, encoding="utf-8")
    assert [(f.path, f.rule, f.message) for f in check_repository(repo.root).findings] == [
        (
            "ROADMAP.md",
            "roadmap",
            "`two-skill` is given plugin `other`; the catalog ships it in `tools`",
        )
    ]


def test_a_broken_catalog_is_reported_once_beside_a_roadmap(repo):
    repo.skill("one-skill")
    repo.catalog_text("{}")
    rows = "| Skill | Plugin | Status |\n|---|---|---|\n| `one-skill` | `tools` | shipped |\n"
    (repo.root / "ROADMAP.md").write_text(rows, encoding="utf-8")
    assert [(f.path, f.rule) for f in check_repository(repo.root).findings] == [
        (".claude-plugin/marketplace.json", "catalog")
    ]
