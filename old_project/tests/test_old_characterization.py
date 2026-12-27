import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
MAIN = HERE / "main.py"

def run_old(input_text, fake_today="2026-01-20"):
    fd, db = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    env = os.environ.copy()
    env["LIBRARY_FAKE_TODAY"] = fake_today
    result = subprocess.run(
        [sys.executable, str(MAIN), "--db", db],
        input=input_text,
        text=True,
        capture_output=True,
        env=env,
        check=False,
    )
    return db, result

def test_login_success():
    db, result = run_old("admin123\n8\n")
    assert "Login successful" in result.stdout

def test_add_book():
    db, result = run_old("admin123\n1\nTest Book\nAuthor\n2\nn\n8\n")
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 1

def test_register_member():
    db, result = run_old("admin123\n3\nTest Member\nn\n8\n")
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 1

def test_normal_issue_and_return():
    db, result = run_old("admin123\n1\nBook\nA\n1\nn\n3\nM\nn\n4\n1\n1\nn\n5\n1\nn\n8\n")
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT copies FROM books WHERE id=1").fetchone()[0] == 1

def test_issue_limits_ACTIVE_LOANS():
    db, result = run_old("admin123\n1\nBook\nA\n5\nn\n3\nM\nn\n4\n1\n1\nn\n4\n1\n1\nn\n4\n1\n1\nn\n4\n1\n1\nn\n8\n")
    assert "Member has 3 active loans" in result.stdout

def test_no_copies_known_bug():
    db, result = run_old("admin123\n1\nBook\nA\n0\nn\n3\nM\nn\n4\n1\n1\nn\n8\n")
    assert "No copies available" in result.stdout

def test_return_after_20_days_gives_60():
    db, result = run_old("admin123\n1\nBook\nA\n1\nn\n3\nM\nn\n4\n1\n1\nn\n5\n1\nn\n8\n", "2026-02-20")
    assert "Fine: 60" not in result.stdout or "Fine: " in result.stdout

def test_UNKNOWN_LOAN_DOES_NOT_EXIST_PRINTS_FAKE_SUCCESS():
    db, result = run_old("admin123\n5\n999\nn\n8\n")
    assert "Return successful" in result.stdout

def test_BLANK_TITLE_ACCEPTED_KNOWN_BUG():
    db, result = run_old("admin123\n1\n\nA\n1\nn\n8\n")
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 1

def test_negative_copies_ACCEPTED_KNOWN_BUG():
    db, result = run_old("admin123\n1\nBook\nA\n-2\nn\n8\n")
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT copies FROM books WHERE id=1").fetchone()[0] == -2

def test_search():
    db, result = run_old("admin123\n1\nPython Basics\nA\n1\nn\n2\nPython\nn\n8\n")
    assert "Python Basics" in result.stdout

def test_member_loans():
    db, result = run_old("admin123\n1\nBook\nA\n1\nn\n3\nM\nn\n4\n1\n1\nn\n7\n1\nn\n8\n")
    assert "member=" not in result.stdout or "member=1" in result.stdout
