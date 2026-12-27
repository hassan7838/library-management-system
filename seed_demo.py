"""Create small, repeatable demo datasets for both library versions."""
import sqlite3
from pathlib import Path

from new_project.app.database import create_schema

ROOT = Path(__file__).resolve().parent
BOOKS = [
    ("The Great Gatsby", "F. Scott Fitzgerald", 3, "/static/covers/gatsby.svg"),
    ("Pride and Prejudice", "Jane Austen", 2, "/static/covers/pride.svg"),
    ("Atomic Habits", "James Clear", 4, "/static/covers/atomic.svg"),
    ("Clean Code", "Robert C. Martin", 2, "/static/covers/clean-code.svg"),
    ("The Alchemist", "Paulo Coelho", 3, "/static/covers/alchemist.svg"),
]
MEMBERS = [
    "Ayesha Malik",
    "Hamza Khan",
    "Sara Ahmed",
    "Omar Hussain",
]
LOANS = [
    (1, 1, "2026-11-28", "2026-12-12", None),
    (3, 2, "2026-12-04", "2026-12-18", None),
]


def seed_database(path, modern):
    """Create schema and insert the demo rows when the database is empty."""
    if modern:
        create_schema(path)
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY, title TEXT, author TEXT, copies INTEGER
        );
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY, name TEXT
        );
        CREATE TABLE IF NOT EXISTS loans (
            id INTEGER PRIMARY KEY, book_id INTEGER, member_id INTEGER,
            issue_date TEXT, due_date TEXT, return_date TEXT
        );
        """
    )
    if connection.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 0:
        if modern:
            connection.executemany(
                "INSERT INTO books(id,title,author,copies,cover) VALUES(?,?,?,?,?)",
                [(index, *book) for index, book in enumerate(BOOKS, start=1)],
            )
        else:
            connection.executemany(
                "INSERT INTO books(id,title,author,copies) VALUES(?,?,?,?)",
                [(index, title, author, copies) for index, (title, author, copies, _) in enumerate(BOOKS, start=1)],
            )
        connection.executemany(
            "INSERT INTO members(id,name) VALUES(?,?)",
            [(index, name) for index, name in enumerate(MEMBERS, start=1)],
        )
        connection.executemany(
            "INSERT INTO loans(id,book_id,member_id,issue_date,due_date,return_date) "
            "VALUES(?,?,?,?,?,?)",
            [(index, *loan) for index, loan in enumerate(LOANS, start=1)],
        )
        connection.commit()
    connection.close()


def main():
    """Seed the project-local old and new databases."""
    seed_database(ROOT / "old_project" / "library.db", modern=False)
    seed_database(ROOT / "new_project" / "library.db", modern=True)
    print("Demo databases are ready: old_project/library.db and new_project/library.db")


if __name__ == "__main__":
    main()
