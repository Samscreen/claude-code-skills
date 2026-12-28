"""A searchable index of documents in one SQLite file, and checks on answers drawn from it.

Copy it into your program and fit it to your documents: it's a tested starting point, not a tool to
run. Python 3.11 or later, standard library only; SQLite must have FTS5, as Python's own does.

    db = open_index("manuals.db")
    add_revision(db, "press manual", "B", [(3, "Hydraulics", "Fit seal 12-3456/A.")])
    by_code(db, "12-3456/A")
    by_words(db, "Which seal do I fit?")
    on_page("Fit seal 12-3456/A", page_text)
"""

import re
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS chunk (
  id INTEGER PRIMARY KEY, doc_id TEXT NOT NULL, revision TEXT NOT NULL,
  is_current INTEGER NOT NULL, page INTEGER NOT NULL, heading TEXT NOT NULL, body TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS code (chunk_id INTEGER NOT NULL REFERENCES chunk(id), code TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS code_by_code ON code (code);
CREATE VIRTUAL TABLE IF NOT EXISTS prose USING fts5(
  heading, body, content='chunk', content_rowid='id', tokenize='porter unicode61');
CREATE TRIGGER IF NOT EXISTS chunk_ai AFTER INSERT ON chunk BEGIN
  INSERT INTO prose(rowid, heading, body) VALUES (new.id, new.heading, new.body);
END;
CREATE TRIGGER IF NOT EXISTS chunk_ad AFTER DELETE ON chunk BEGIN
  INSERT INTO prose(prose, rowid, heading, body) VALUES ('delete', old.id, old.heading, old.body);
  DELETE FROM code WHERE chunk_id = old.id;
END;
"""
CODE = re.compile(r"[A-Za-z0-9]+(?:[-/._][A-Za-z0-9]+)*")
# A PDF prints a part number's hyphen, a minus or a range with any of these.
DASHES = "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"
PLAIN = str.maketrans(dict.fromkeys(DASHES, "-"))


def open_index(path: str) -> sqlite3.Connection:
    """Open the index, making it if it isn't there."""
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def codes(text: str) -> set[str]:
    """Every run holding a digit, uppercase, without the punctuation around it."""
    found = CODE.findall(text.translate(PLAIN))
    return {c.upper() for c in found if any(ch.isdigit() for ch in c)}


def add_revision(db: sqlite3.Connection, doc: str, revision: str, pages: list[tuple[int, str, str]],
                 current: bool = True) -> None:
    """Add a revision, all or nothing. It becomes the current one and retires every other.

    It can't tell which revision is newer: give current=False for an old one, and it's kept, retired.
    """
    if not pages:
        raise ValueError(f"{doc} {revision} has no pages, so nothing was changed")
    with db:
        if current:
            db.execute("UPDATE chunk SET is_current = 0 WHERE doc_id = ?", (doc,))
        for page, heading, body in pages:
            row = db.execute(
                "INSERT INTO chunk (doc_id, revision, is_current, page, heading, body)"
                " VALUES (?, ?, ?, ?, ?, ?)", (doc, revision, current, page, heading, body)).lastrowid
            db.executemany("INSERT INTO code VALUES (?, ?)", [(row, c) for c in codes(f"{heading}\n{body}")])


def by_code(db: sqlite3.Connection, code: str) -> list[tuple]:
    """Current passages holding exactly this code, in either case."""
    return db.execute(
        "SELECT c.doc_id, c.revision, c.page, c.body FROM code JOIN chunk c ON c.id = code.chunk_id"
        " WHERE code.code = ? AND c.is_current = 1", (code.strip().translate(PLAIN).upper(),)).fetchall()


def remove(db: sqlite3.Connection, doc: str) -> None:
    """Take out every revision of a document that's gone."""
    with db:
        db.execute("DELETE FROM chunk WHERE doc_id = ?", (doc,))


def by_words(db: sqlite3.Connection, question: str, limit: int = 20) -> list[tuple]:
    """Current passages holding any of the words, best first. Safe with anything typed."""
    words = re.findall(r"\w+", question)
    if not words:
        return []
    match = " OR ".join(f'"{w}"' for w in words)
    return db.execute(
        "SELECT c.doc_id, c.revision, c.page, c.body FROM prose JOIN chunk c ON c.id = prose.rowid"
        " WHERE prose MATCH ? AND c.is_current = 1 ORDER BY prose.rank LIMIT ?",
        (match, limit)).fetchall()


NUMBER = re.compile(r"\d+(?:[.,/]\d+)*")
DASH = rf"\-{DASHES}"


def flat(text: str) -> str:
    """One line, with words split at a line end rejoined."""
    return re.sub(r"\s+", " ", re.sub(r"(?<=[a-z])-\r?\n(?=[a-z])", "", text)).strip()


def on_page(quote: str, page: str) -> bool:
    """The quote is there word for word, and doesn't start or stop inside a word or number."""
    found = flat(quote)
    edge = rf"(?<![\w.,/±{DASH}]){re.escape(found)}(?![\w/{DASH}]|[.,]\w)"
    return bool(found) and re.search(edge, flat(page)) is not None


def unsupported(answer: str, quotes: list[str]) -> set[str]:
    """The numbers and codes in an answer that none of its quotes hold. Units and signs aren't checked."""
    def held(text: str) -> set[str]:
        return set(NUMBER.findall(text)) | codes(text)

    return held(answer) - {n for q in quotes for n in held(q)}
