import sqlite3
import tempfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.migrate_old_to_new import migrate

def test_migration_copies_old_data():
    fd_old, old = tempfile.mkstemp(suffix=".db")
    fd_new, new = tempfile.mkstemp(suffix=".db")
    import os
    os.close(fd_old); os.close(fd_new)
    conn = sqlite3.connect(old)
    conn.executescript("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,author TEXT,copies INTEGER); CREATE TABLE members(id INTEGER PRIMARY KEY,name TEXT); CREATE TABLE loans(id INTEGER PRIMARY KEY,book_id INTEGER,member_id INTEGER,issue_date TEXT,due_date TEXT,return_date TEXT);")
    conn.execute("INSERT INTO books VALUES(1,'Book','Author',2)")
    conn.execute("INSERT INTO members VALUES(1,'Member')")
    conn.commit(); conn.close()
    counts = migrate(old, new)
    assert counts == (1, 1, 0)
