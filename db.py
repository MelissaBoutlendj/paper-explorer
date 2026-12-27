import sqlite3
from pathlib import Path

DB_PATH = Path("data/paper_explorer.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS institutions (
    id           TEXT PRIMARY KEY,   -- OpenAlex ID, e.g. https://openalex.org/I1234
    name         TEXT NOT NULL,
    country_code TEXT,
    type         TEXT                -- education, company, healthcare, facility...
);

CREATE TABLE IF NOT EXISTS researchers (
    id   TEXT PRIMARY KEY,           -- OpenAlex author ID
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS works (
    id               TEXT PRIMARY KEY,   -- OpenAlex work ID
    title            TEXT NOT NULL,
    publication_date TEXT,
    cited_by_count   INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS authorships (
    work_id        TEXT NOT NULL REFERENCES works(id),
    researcher_id  TEXT NOT NULL REFERENCES researchers(id),
    institution_id TEXT NOT NULL REFERENCES institutions(id),
    PRIMARY KEY (work_id, researcher_id, institution_id)
);

CREATE TABLE IF NOT EXISTS contacts (
    researcher_id     TEXT PRIMARY KEY REFERENCES researchers(id),
    status            TEXT NOT NULL DEFAULT 'to_contact',
    notes             TEXT,
    last_contact_date TEXT,
    next_follow_up    TEXT
);
"""


def get_connection() -> sqlite3.Connection:
    """Open the database (creating the data/ folder if needed)."""
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Create the tables if they don't exist yet."""
    with get_connection() as conn:
        conn.executescript(SCHEMA)


if __name__ == "__main__":
    init_db()
    print(f"Database ready at {DB_PATH}")
