"""A merge's conflict markers fail the check wherever a commit here could carry them."""

import pytest

from skillcheck.core import text
from skillcheck.core.checks import check_repository


def write(repo, relative: str, content: str) -> None:
    path = repo.root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def findings(report) -> list[tuple[str, str]]:
    return [(f.path, f.rule) for f in report.findings]


@pytest.mark.parametrize("marker", ["<<<<<<< HEAD", ">>>>>>> topic", "||||||| base", "<<<<<<<"])
@pytest.mark.parametrize(
    "relative",
    [
        "README.md",
        "docs/guide.md",
        "research/runs/r.md",
        ".github/workflows/ci.yml",
        "src/package/module.py",
        "tests/fixtures/sample.md",
        ".vale/styles/config/vocabularies/Repository/accept.txt",
    ],
)
def test_a_conflict_marker_fires(repo, relative, marker):
    write(repo, relative, f"Kept.\n{marker}\nOurs.\n")
    assert findings(check_repository(repo.root)) == [(relative, "conflict")]


def test_the_message_names_the_first_marker_line(repo):
    write(repo, "docs/guide.md", "one\ntwo\n<<<<<<< HEAD\nours\n=======\ntheirs\n>>>>>>> topic\n")
    [finding] = check_repository(repo.root).findings
    assert finding.message == "line 3 is a merge's conflict marker"


@pytest.mark.parametrize(
    "text",
    [
        "Title\n=======\n",  # a Markdown heading underline
        "Inline <<<<<<< HEAD is prose.\n",
        "<<<<<<<< eight is not a marker\n",
    ],
)
def test_lookalikes_pass(repo, text):
    write(repo, "docs/guide.md", text)
    assert check_repository(repo.root).findings == []


def test_a_binary_file_is_skipped(repo):
    path = repo.root / "docs" / "figure.bin"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"\xff\xfe\0\n<<<<<<< HEAD\n")
    assert check_repository(repo.root).findings == []


def test_a_directory_outside_the_scan_is_not_checked(repo):
    write(repo, "scratch/notes.md", "<<<<<<< HEAD\n")
    assert check_repository(repo.root).findings == []


def test_markers_at_the_root_and_in_each_directory_are_all_found(repo):
    for relative in ("README.md", "docs/guide.txt", ".vale/accept.txt"):
        write(repo, relative, "<<<<<<< HEAD\n")
    assert findings(check_repository(repo.root)) == [
        ("README.md", "conflict"),
        ("docs/guide.txt", "conflict"),
        (".vale/accept.txt", "conflict"),
    ]


def test_a_binary_file_does_not_end_the_scan(repo):
    (repo.root / "docs").mkdir()
    (repo.root / "docs" / "figure.bin").write_bytes(b"\xff\xfe\n")
    write(repo, "docs/guide.md", "<<<<<<< HEAD\n")
    assert findings(check_repository(repo.root)) == [("docs/guide.md", "conflict")]


def test_a_marker_after_a_blank_first_line_is_on_line_2(repo):
    write(repo, "docs/guide.md", "\n<<<<<<< HEAD\n")
    [finding] = check_repository(repo.root).findings
    assert finding.message == "line 2 is a merge's conflict marker"


def test_a_stray_byte_does_not_hide_a_marker_or_a_hidden_character(repo):
    path = repo.root / "docs" / "plan.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"caf\xe9\n<<<<<<< HEAD\n\xe2\x80\xae\n")
    assert [
        (f.rule, f.message.split(",")[0])
        for f in check_repository(repo.root).findings
        if f.path == "docs/plan.md" and f.rule != "docs"
    ] == [
        ("unicode", "isn't UTF-8; save it as UTF-8"),
        ("unicode", "line 3 holds U+202E"),
        ("conflict", "line 2 is a merge's conflict marker"),
    ]


@pytest.mark.parametrize(
    ("data", "said"),
    [
        ("né".encode(), ("né", True)),
        ("né".encode("utf-16-le").join([b"\xff\xfe", b""]), ("né", False)),
        ("né".encode("utf-16-be").join([b"\xfe\xff", b""]), ("né", False)),
        (b"n\xe9", ("n\ufffd", False)),
        (b"n\xe9\0", None),
    ],
)
def test_a_file_is_read_in_the_encoding_it_has_unless_it_is_binary(tmp_path, data, said):
    (tmp_path / "file").write_bytes(data)
    assert text.read(tmp_path / "file") == said
