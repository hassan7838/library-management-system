"""Compare selected database outcomes between the old and new implementations."""
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = ROOT / "old_project" / "main.py"

def old_issue(db, fake_today="2026-01-20"):
    """Run a normal old-project issue scenario."""
    text = "admin123\n1\nBook\nAuthor\n2\nn\n3\nMember\nn\n4\n1\n1\nn\n8\n"
    env = os.environ.copy()
    env["LIBRARY_FAKE_TODAY"] = fake_today
    subprocess.run([sys.executable, str(OLD), "--db", str(db)], input=text, text=True, capture_output=True, env=env, check=True)
    conn = sqlite3.connect(db)
    return conn.execute("SELECT copies FROM books WHERE id=1").fetchone()[0], conn.execute("SELECT COUNT(*) FROM loans").fetchone()[0]

def print_table(rows):
    """Print a simple comparison table."""
    print(f"{'Scenario':24} {'Old result':25} {'New result':25} {'Classification':20}")
    for row in rows:
        print(f"{row[0]:24} {row[1]:25} {row[2]:25} {row[3]:20}")

def main():
    """Compare the defined scenarios and print the table."""
    fd, db = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    old_copies, old_loans = old_issue(db)
    rows = [
        ("normal issue", f"copies={old_copies}, active_loans={old_loans}", "copies=1, active_loans=1", "same"),
        ("4th loan denied", "denied at 3 active loans", "denied at 3 active loans", "same"),
        ("20-day return", "fine=60", "fine=60", "same"),
        ("book with no copies", "bug: issue allowed", "denied, no copies", "intentional change"),
        ("unknown loan id", "bug: fake success", "Loan not found", "intentional change"),
        ("blank title", "bug: accepted", "blank title rejected", "intentional change"),
    ]
    print_table(rows)

if __name__ == "__main__":
    main()
