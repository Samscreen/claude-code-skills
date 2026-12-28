"""The cloud hook installs a release's skills, replaces only its own, and never stops a session."""

import base64
import fcntl
import hashlib
import io
import json
import runpy
import subprocess
import threading
import urllib.request
import zipfile
from pathlib import Path

import pytest

from skillcheck import skills_hook
from skillcheck.skills_hook import ATTESTATION, LEDGER, MANIFEST, main

WORKFLOW = {
    "repository": "https://github.com/owner/skills",
    "path": ".github/workflows/release.yml",
}
GITHUB = {"repository_id": skills_hook.GITHUB_ID}


@pytest.fixture(autouse=True)
def another_home(monkeypatch, tmp_path_factory):
    """A home of the test's own: a broken copy of the hook once replaced this machine's skills."""
    monkeypatch.setenv("HOME", str(tmp_path_factory.mktemp("home")))


@pytest.fixture(autouse=True)
def no_gh(monkeypatch):
    """No gh unless a test brings one, so no test runs the machine's own."""
    monkeypatch.setattr(skills_hook.shutil, "which", lambda name: None)


def attest(
    data: bytes, name: str = "skills.zip", workflow: dict | None = None, github: dict | None = None
) -> bytes:
    """A release's Sigstore bundle as the release workflow writes it, unsigned for the test."""
    statement = {
        "subject": [{"name": name, "digest": {"sha256": hashlib.sha256(data).hexdigest()}}],
        "predicate": {
            "buildDefinition": {
                "externalParameters": {"workflow": workflow or WORKFLOW},
                "internalParameters": {"github": GITHUB if github is None else github},
            }
        },
    }
    payload = base64.b64encode(json.dumps(statement).encode()).decode()
    return (json.dumps({"dsseEnvelope": {"payload": payload}}) + "\n").encode()


def install(data: bytes, skills: Path, bundle: bytes | None = None) -> list[str]:
    """The hook's install, with the bundle the release would carry unless a test gives one."""
    return skills_hook.install(data, skills, attest(data) if bundle is None else bundle)


def release(folder: Path, data: bytes) -> Path:
    """A release's download folder: the archive, and its attestation beside it."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "skills.zip").write_bytes(data)
    (folder / ATTESTATION).write_bytes(attest(data))
    return folder / "skills.zip"


def archive(version: str, skills: dict[str, dict[str, str]], manifest: dict | None = None) -> bytes:
    """A release's skills.zip: each skill's files, and the manifest naming them."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as out:
        listed = {"version": version, "skills": list(skills)} if manifest is None else manifest
        out.writestr(MANIFEST, json.dumps(listed))
        for name, files in skills.items():
            for path, text in files.items():
                entry = zipfile.ZipInfo(f"{name}/{path}")
                entry.external_attr = (0o755 if path.startswith("scripts/") else 0o644) << 16
                out.writestr(entry, text)
    return buffer.getvalue()


def skill(body: str = "Body.") -> dict[str, str]:
    return {"SKILL.md": body, "scripts/run.sh": "#!/bin/sh\n"}


def ledger(skills: Path) -> dict:
    return json.loads((skills / LEDGER).read_text(encoding="utf-8"))


def test_a_release_installs_with_its_ledger_and_scripts_stay_runnable(tmp_path):
    skills = tmp_path / ".claude/skills"
    install(archive("1.0.0", {"alpha": skill(), "beta": skill()}), skills)
    assert sorted(p.name for p in skills.iterdir()) == [LEDGER, "alpha", "beta"]
    assert ledger(skills) == {"version": "1.0.0", "skills": ["alpha", "beta"]}
    assert (skills / "alpha/scripts/run.sh").stat().st_mode & 0o111
    assert not (skills / "alpha/SKILL.md").stat().st_mode & 0o111
    # Nothing is left beside the skills folder from unpacking.
    assert sorted(p.name for p in skills.parent.iterdir()) == [skills_hook.LOCK, "skills"]


def test_the_same_release_again_changes_nothing(tmp_path):
    skills = tmp_path / "skills"
    install(archive("1.0.0", {"alpha": skill()}), skills)
    (skills / "alpha/SKILL.md").write_text("Edited.", encoding="utf-8")
    install(archive("1.0.0", {"alpha": skill()}), skills)
    assert (skills / "alpha/SKILL.md").read_text(encoding="utf-8") == "Edited."
    # A skill of its own that went missing brings the release back.
    (skills / "alpha/SKILL.md").unlink()
    (skills / "alpha/scripts/run.sh").unlink()
    (skills / "alpha/scripts").rmdir()
    (skills / "alpha").rmdir()
    install(archive("1.0.0", {"alpha": skill()}), skills)
    assert (skills / "alpha/SKILL.md").read_text(encoding="utf-8") == "Body."


def test_a_newer_release_replaces_its_own_removes_the_retired_and_spares_others(tmp_path, capsys):
    skills = tmp_path / "skills"
    install(archive("1.0.0", {"alpha": skill(), "retired": skill()}), skills)
    (skills / "mine").mkdir()
    (skills / "mine/SKILL.md").write_text("Someone else's.", encoding="utf-8")
    install(archive("1.1.0", {"alpha": skill("New."), "mine": skill()}), skills)
    assert (skills / "alpha/SKILL.md").read_text(encoding="utf-8") == "New."
    assert not (skills / "retired").exists()
    assert (skills / "mine/SKILL.md").read_text(encoding="utf-8") == "Someone else's."
    assert ledger(skills) == {"version": "1.1.0", "skills": ["alpha"]}
    assert "left " in capsys.readouterr().err


@pytest.mark.parametrize(
    ("manifest", "files", "message"),
    [
        ({"skills": ["alpha"]}, {}, "needs a version and a list of skills"),
        ({"version": "1.0.0", "skills": []}, {}, "needs a version and a list of skills"),
        ({"version": "1.0.0", "skills": "alpha"}, {}, "needs a version and a list of skills"),
        ({"version": "1.0.0", "skills": ["Alpha"]}, {}, "names 'Alpha', which isn't a skill"),
        ({"version": "1.0.0", "skills": [1]}, {}, "names 1, which isn't a skill"),
        ({"version": "1.0.0", "skills": ["alpha"]}, {"other": skill()}, "holds 'other/SKILL.md'"),
        ({"version": "1.0.0", "skills": ["alpha"]}, {"alpha": {"../x": "y"}}, "holds 'alpha/../x'"),
        ({"version": "1.0.0", "skills": ["alpha"]}, {"alpha": {"a\\b": "y"}}, "holds 'alpha/a"),
        ({"version": "1.0.0", "skills": ["alpha"]}, {"alpha": {"x.md": "y"}}, "no alpha/SKILL.md"),
    ],
)
def test_an_archive_that_isnt_a_release_installs_nothing(tmp_path, manifest, files, message):
    with pytest.raises(ValueError, match=message):
        install(archive("", files, manifest), tmp_path / "skills")
    assert not (tmp_path / "skills").exists()


@pytest.mark.parametrize("char", ["\u202e", "\u200b", "\U000e0041"])
def test_a_skill_carrying_a_hidden_character_installs_nothing(tmp_path, char):
    files = {"SKILL.md": f"Looks{char} harmless.", "assets/logo.png": "\x89PNG"}
    with pytest.raises(ValueError, match=r"'alpha/SKILL.md' holds U\+"):
        install(archive("1.0.0", {"alpha": files}), tmp_path / "skills")
    assert not (tmp_path / "skills").exists()


def test_a_binary_file_is_not_read_as_text(tmp_path):
    buffer = io.BytesIO(archive("1.0.0", {"alpha": skill()}))
    with zipfile.ZipFile(buffer, "a") as out:
        out.writestr("alpha/assets/image.png", b"\xff\xfe\x00\xe2\x80\x8b")
    install(buffer.getvalue(), tmp_path / "skills")
    assert (tmp_path / "skills/alpha/assets/image.png").is_file()


def test_a_failed_download_keeps_the_installed_skills(tmp_path, capsys):
    bundle = release(tmp_path / "download", archive("1.0.0", {"alpha": skill()}))
    assert main(bundle.as_uri(), tmp_path) == 0
    assert (tmp_path / ".claude/skills/alpha/SKILL.md").is_file()
    assert capsys.readouterr().out == ""
    assert main((tmp_path / "missing.zip").as_uri(), tmp_path) == 0
    assert "kept the skills already installed" in capsys.readouterr().err
    assert (tmp_path / ".claude/skills/alpha/SKILL.md").is_file()


def test_a_copy_still_on_the_account_is_named_for_the_user_to_delete(tmp_path, capsys):
    bundle = release(tmp_path / "download", archive("1.0.0", {"alpha": skill(), "beta": skill()}))
    synced = tmp_path / ".claude/skills/synced/account/beta"
    synced.mkdir(parents=True)
    (synced / "SKILL.md").write_text("Old.", encoding="utf-8")
    for _ in range(2):  # whether it installs or finds the release already there
        assert main(bundle.as_uri(), tmp_path) == 0
        said = capsys.readouterr().out
        assert said.startswith("claude-code-skills: the claude.ai account still has its own copy")
        assert " of beta, which " in said


def test_run_as_a_script_it_installs_into_the_home_folder(tmp_path, monkeypatch):
    bundle = release(tmp_path / "download", archive("1.0.0", {"alpha": skill()}))
    monkeypatch.setenv("HOME", str(tmp_path))
    beside = skills_hook.URL.replace("skills.zip", ATTESTATION)
    downloads = {skills_hook.URL: bundle, beside: bundle.with_name(ATTESTATION)}
    monkeypatch.setattr(urllib.request, "urlopen", lambda url, timeout: downloads[url].open("rb"))
    with pytest.raises(SystemExit) as stopped:
        runpy.run_path(skills_hook.__file__, run_name="__main__")
    assert stopped.value.code == 0
    assert (tmp_path / ".claude/skills/alpha/SKILL.md").is_file()


def test_a_missing_attestation_keeps_the_installed_skills(tmp_path, capsys):
    bundle = release(tmp_path / "download", archive("1.0.0", {"alpha": skill()}))
    bundle.with_name(ATTESTATION).unlink()
    assert main(bundle.as_uri(), tmp_path) == 0
    assert "kept the skills already installed" in capsys.readouterr().err
    assert not (tmp_path / ".claude/skills/alpha").exists()


@pytest.mark.parametrize(
    "bundle",
    [
        attest(b"another archive"),
        attest(archive("1.0.0", {"alpha": skill()}), name="other.zip"),
        attest(archive("1.0.0", {"alpha": skill()}), workflow={**WORKFLOW, "path": "x.yml"}),
        attest(archive("1.0.0", {"alpha": skill()}), github={"repository_id": "1"}),
        attest(archive("1.0.0", {"alpha": skill()}), github={}),
        attest(
            archive("1.0.0", {"alpha": skill()}),
            workflow={**WORKFLOW, "repository": "https://example.com/owner/skills"},
        ),
        attest(
            archive("1.0.0", {"alpha": skill()}),
            workflow={**WORKFLOW, "repository": "https://github.com/-owner/skills"},
        ),
        b"\n",
    ],
)
def test_an_archive_its_attestation_doesnt_name_installs_nothing(tmp_path, bundle):
    with pytest.raises(ValueError, match="no attestation from .github/workflows/release.yml"):
        install(archive("1.0.0", {"alpha": skill()}), tmp_path / "skills", bundle)
    assert not (tmp_path / "skills").exists()


def test_the_matching_line_of_several_is_found(tmp_path):
    data = archive("1.0.0", {"alpha": skill()})
    install(data, tmp_path / "skills", attest(b"other") + b"\n" + attest(data))
    assert (tmp_path / "skills/alpha/SKILL.md").is_file()


def test_without_gh_it_says_the_signature_went_unchecked(tmp_path, capsys):
    install(archive("1.0.0", {"alpha": skill()}), tmp_path / "skills")
    assert "signature isn't checked without gh" in capsys.readouterr().err


def verified(*ids: str) -> str:
    """What `gh attestation verify --format json` prints: one result per attestation it checked."""
    certificates = [{"sourceRepositoryIdentifier": i} for i in ids]
    return json.dumps(
        [{"verificationResult": {"signature": {"certificate": c}}} for c in certificates]
    )


@pytest.mark.parametrize("address", ["owner/skills", "new-owner/skills.renamed"])
def test_with_gh_the_signature_must_check_out(tmp_path, monkeypatch, address):
    """A repository moved to another owner keeps its ID, and its releases keep installing."""
    monkeypatch.setattr(skills_hook.shutil, "which", lambda name: "/usr/bin/gh")
    asked = []

    def gh(command, **kwargs):
        asked.append(command)
        assert Path(command[3]).read_bytes() == data
        assert command[4] == "--bundle"
        assert Path(command[5]).read_bytes() == bundle
        assert kwargs["capture_output"] and kwargs["text"]
        return subprocess.CompletedProcess(command, 0, verified(skills_hook.GITHUB_ID), "")

    monkeypatch.setattr(subprocess, "run", gh)
    data = archive("1.0.0", {"alpha": skill()})
    workflow = {**WORKFLOW, "repository": f"https://github.com/{address}"}
    bundle = attest(data, workflow=workflow)
    install(data, tmp_path / "skills", bundle)
    assert (tmp_path / "skills/alpha/SKILL.md").is_file()
    assert asked[0][:3] == ["/usr/bin/gh", "attestation", "verify"]
    assert asked[0][-6:] == [
        "--repo",
        address,
        "--signer-workflow",
        f"{address}/.github/workflows/release.yml",
        "--format",
        "json",
    ]


@pytest.mark.parametrize(
    ("printed", "message"),
    [
        (verified("1"), r"signed for repository \['1'\], not "),
        (verified(skills_hook.GITHUB_ID, "1"), r"signed for repository \['1', '"),
        (verified(), r"signed for repository \[\], not "),
        ("not json", "named no certificate: JSONDecodeError"),
        ("[{}]", "named no certificate: KeyError"),
        ("[1]", "named no certificate: TypeError"),
    ],
)
def test_a_signature_from_another_repository_installs_nothing(
    tmp_path, monkeypatch, printed, message
):
    """gh checks the signature against the name; the certificate must also carry this ID."""
    monkeypatch.setattr(skills_hook.shutil, "which", lambda name: "/usr/bin/gh")
    monkeypatch.setattr(
        subprocess,
        "run",
        lambda command, **kwargs: subprocess.CompletedProcess(command, 0, printed, ""),
    )
    with pytest.raises(ValueError, match=message):
        install(archive("1.0.0", {"alpha": skill()}), tmp_path / "skills")
    assert not (tmp_path / "skills").exists()


@pytest.mark.parametrize(
    ("said", "message"),
    [
        ("Error: \x1b[31mverification failed\n", r"'Error: \\x1b\[31mverification failed'"),
        ("", "'exit 1'"),
    ],
)
def test_a_signature_gh_refuses_installs_nothing(tmp_path, monkeypatch, said, message):
    monkeypatch.setattr(skills_hook.shutil, "which", lambda name: "/usr/bin/gh")
    monkeypatch.setattr(
        subprocess,
        "run",
        lambda command, **kwargs: subprocess.CompletedProcess(command, 1, "", said),
    )
    with pytest.raises(ValueError, match=f"gh attestation verify refused it: {message}"):
        install(archive("1.0.0", {"alpha": skill()}), tmp_path / "skills")
    assert not (tmp_path / "skills").exists()


@pytest.mark.parametrize(
    ("installed", "offered"),
    [
        ("1.2.0", "1.1.9"),
        ("1.10.0", "1.9.0"),
        ("2.0.0", "2.0.0-rc.1"),
        ("2.0.0-rc.2", "2.0.0-rc.1"),
    ],
)
def test_an_older_release_installs_nothing(tmp_path, installed, offered):
    skills = tmp_path / "skills"
    install(archive(installed, {"alpha": skill("Kept.")}), skills)
    with pytest.raises(ValueError, match=f"{offered} is older than {installed}"):
        install(archive(offered, {"alpha": skill()}), skills)
    assert (skills / "alpha/SKILL.md").read_text(encoding="utf-8") == "Kept."


def test_a_release_after_a_pre_release_installs(tmp_path):
    skills = tmp_path / "skills"
    install(archive("2.0.0-rc.1", {"alpha": skill()}), skills)
    install(archive("2.0.0", {"alpha": skill("Final.")}), skills)
    assert (skills / "alpha/SKILL.md").read_text(encoding="utf-8") == "Final."


def test_a_run_stopped_partway_is_finished_by_the_next(tmp_path, monkeypatch):
    skills = tmp_path / "skills"
    moved = []

    def stops(self, target):
        moved.append(target)
        if len(moved) == 2:
            raise KeyboardInterrupt
        return rename(self, target)

    rename = Path.rename
    monkeypatch.setattr(Path, "rename", stops)
    with pytest.raises(KeyboardInterrupt):
        install(archive("1.0.0", {"alpha": skill("Old."), "beta": skill("Old.")}), skills)
    monkeypatch.setattr(Path, "rename", rename)
    assert ledger(skills) == {"version": None, "skills": ["alpha", "beta"]}
    install(archive("1.1.0", {"alpha": skill("New."), "beta": skill("New.")}), skills)
    assert ledger(skills) == {"version": "1.1.0", "skills": ["alpha", "beta"]}
    for name in ("alpha", "beta"):
        assert (skills / name / "SKILL.md").read_text(encoding="utf-8") == "New."


def test_someone_elses_skill_is_never_claimed_even_by_a_run_that_stops(tmp_path, monkeypatch):
    skills = tmp_path / "skills"
    (skills / "alpha").mkdir(parents=True)

    def stops(self, target):
        raise KeyboardInterrupt

    monkeypatch.setattr(Path, "rename", stops)
    with pytest.raises(KeyboardInterrupt):
        install(archive("1.0.0", {"alpha": skill(), "beta": skill()}), skills)
    assert ledger(skills)["skills"] == ["beta"]


@pytest.mark.parametrize("text", ['{"version": "1.0', "[]"])
def test_a_ledger_that_cant_be_read_says_what_to_do(tmp_path, text):
    (tmp_path / LEDGER).write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="Delete that file and the skills this release holds"):
        install(archive("1.0.0", {"alpha": skill()}), tmp_path)


def test_a_second_run_waits_for_the_first(tmp_path):
    skills = tmp_path / ".claude/skills"
    install(archive("1.0.0", {"alpha": skill()}), skills)
    late = threading.Thread(
        target=install, args=(archive("1.1.0", {"alpha": skill("New.")}), skills)
    )
    with (skills.parent / skills_hook.LOCK).open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        late.start()
        late.join(0.3)
        assert late.is_alive()
        assert ledger(skills)["version"] == "1.0.0"
    late.join(10)
    assert ledger(skills)["version"] == "1.1.0"


def test_a_stray_byte_does_not_hide_a_hidden_character(tmp_path):
    buffer = io.BytesIO(archive("1.0.0", {"alpha": skill()}))
    with zipfile.ZipFile(buffer, "a") as out:
        out.writestr("alpha/assets/image.png", b"\xff\0")  # and nor does a picture before it
        out.writestr("alpha/notes.md", b"caf\xe9 \xe2\x80\xae")
    with pytest.raises(ValueError, match=r"'alpha/notes.md' holds U\+202E"):
        install(buffer.getvalue(), tmp_path / "skills")


def test_unpacking_happens_beside_the_skills_so_a_move_never_crosses_disks(tmp_path, monkeypatch):
    places = []
    made = skills_hook.tempfile.mkdtemp

    def spy(*args, **kwargs):
        places.append(kwargs["dir"])
        return made(*args, **kwargs)

    monkeypatch.setattr(skills_hook.tempfile, "mkdtemp", spy)
    install(archive("1.0.0", {"alpha": skill()}), tmp_path / ".claude/skills")
    assert places == [tmp_path / ".claude"]
