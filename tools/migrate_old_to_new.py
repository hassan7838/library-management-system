"""Copy books and members from a legacy SQLite database to the new schema."""
import argparse
import sqlite3

def migrate(old_path, new_path):
    """Migrate books and members and return migration counts."""
    old = sqlite3.connect(old_path)
    new = sqlite3.connect(new_path)
    new.executescript("""
    CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY,title TEXT NOT NULL,author TEXT NOT NULL,copies INTEGER NOT NULL CHECK(copies >= 0));
    CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS loans(id INTEGER PRIMARY KEY,book_id INTEGER NOT NULL REFERENCES books(id),member_id INTEGER NOT NULL REFERENCES members(id),issue_date TEXT NOT NULL,due_date TEXT NOT NULL,return_date TEXT);
    """)
    for row in old.execute("SELECT id,title,author,copies FROM books"):
        new.execute("INSERT OR REPLACE INTO books(id,title,author,copies) VALUES(?,?,?,?)",
                    (row[0], row[1] or "", row[2] or "", max(0, row[3] or 0)))
    for row in old.execute("SELECT id,name FROM members"):
        new.execute("INSERT OR REPLACE INTO members(id,name) VALUES(?,?)", (row[0], row[1] or ""))
    for row in old.execute("SELECT id,book_id,member_id,issue_date,due_date,return_date FROM loans"):
        new.execute("INSERT OR REPLACE INTO loans VALUES(?,?,?,?,?,?)", row)
    new.commit()
    counts = (new.execute("SELECT COUNT(*) FROM books").fetchone()[0],
              new.execute("SELECT COUNT(*) FROM members").fetchone()[0],
              new.execute("SELECT COUNT(*) FROM loans").fetchone()[0])
    old.close()
    new.close()
    return counts

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("old")
    parser.add_argument("new")
    args = parser.parse_args()
    print(migrate(args.old, args.new))
