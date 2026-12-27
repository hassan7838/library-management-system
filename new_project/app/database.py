"""SQLite connection and schema creation helpers."""
import sqlite3
from .config import DATABASE_PATH

def connect(db_path=None):
    """Open a SQLite connection with foreign keys enabled."""
    conn = sqlite3.connect(db_path or DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_schema(db_path=None):
    """Create the constrained library database schema."""
    conn = connect(db_path)
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS books (
      id INTEGER PRIMARY KEY,
      title TEXT NOT NULL CHECK(length(trim(title)) > 0),
      author TEXT NOT NULL CHECK(length(trim(author)) > 0),
      copies INTEGER NOT NULL CHECK(copies >= 0),
      cover TEXT NOT NULL DEFAULT '/static/covers/default.svg'
    );
    CREATE TABLE IF NOT EXISTS members (
      id INTEGER PRIMARY KEY,
      name TEXT NOT NULL CHECK(length(trim(name)) > 0)
    );
    CREATE TABLE IF NOT EXISTS loans (
      id INTEGER PRIMARY KEY,
      book_id INTEGER NOT NULL REFERENCES books(id),
      member_id INTEGER NOT NULL REFERENCES members(id),
      issue_date TEXT NOT NULL,
      due_date TEXT NOT NULL,
      return_date TEXT
    );
    """)
    columns = {row["name"] for row in conn.execute("PRAGMA table_info(books)")}
    if "cover" not in columns:
        conn.execute(
            "ALTER TABLE books ADD COLUMN cover TEXT NOT NULL "
            "DEFAULT '/static/covers/default.svg'"
        )
    conn.commit()
    conn.close()
