import argparse
import os
import sqlite3
from datetime import date, datetime, timedelta

ADMIN_PASSWORD = "admin123"
MAX_LOANS = 3
LOAN_DAYS = 14
FINE_PER_DAY = 10

conn = None
cursor = None

def setup_database(db_path):
    global conn, cursor
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT, author TEXT, copies INTEGER)")
    cursor.execute("CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY, name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS loans (id INTEGER PRIMARY KEY, book_id INTEGER, member_id INTEGER, issue_date TEXT, due_date TEXT, return_date TEXT)")
    conn.commit()

def today():
    fake = os.environ.get("LIBRARY_FAKE_TODAY")
    if fake:
        return datetime.strptime(fake, "%Y-%m-%d").date()
    return date.today()

def continue_loop():
    while True:
        answer = input("Continue? (y/n): ").strip().lower()
        if answer in ("y", "n"):
            return answer

def login():
    password = input("Password: ")
    if password != ADMIN_PASSWORD:
        print("Wrong password")
        return False
    print("Login successful")
    return True

def add_book():
    print("\n-- Add Book --")
    title = input("Title: ")
    author = input("Author: ")
    copies = input("Number of copies: ")
    copies = int(copies)
    conn.cursor().execute("INSERT INTO books (title,author,copies) VALUES (?,?,?)", (title, author, copies))
    conn.commit()
    print("Book added")
    continue_loop()

def list_books():
    print("\n-- Books --")
    search = input("Search title (blank for all): ")
    # Legacy-style SQL formatting and weak validation are intentionally kept.
    rows = conn.cursor().execute("SELECT * FROM books WHERE title LIKE '%" + search + "%'").fetchall()
    for row in rows:
        print(str(row[0]) + " | " + str(row[1]) + " | " + str(row[2]) + " | copies=" + str(row[3]))
    continue_loop()

def register_member():
    print("\n-- Register Member --")
    name = input("Name: ")
    conn.cursor().execute("INSERT INTO members (name) VALUES (?)", (name,))
    conn.commit()
    print("Member registered")
    continue_loop()

def issue_book():
    print("\n-- Issue Book --")
    member_id = int(input("Member ID: "))
    book_id = int(input("Book ID: "))
    active = conn.cursor().execute("SELECT * FROM loans WHERE member_id=? AND return_date IS NULL", (member_id,)).fetchall()
    if len(active) >= 3:
        print("Member has 3 active loans")
        continue_loop()
        return
    book = conn.cursor().execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchall()[0]
    if book[3] <= 0:
        print("No copies available")
        continue_loop()
        return
    issued = today()
    due = issued + timedelta(days=14)
    conn.cursor().execute("INSERT INTO loans (book_id,member_id,issue_date,due_date,return_date) VALUES (?,?,?,?,?)",
                          (book_id, member_id, issued.isoformat(), due.isoformat(), None))
    conn.cursor().execute("UPDATE books SET copies=copies-1 WHERE id=?", (book_id,))
    conn.commit()
    print("Book issued")
    continue_loop()

def return_book():
    print("\n-- Return Book --")
    loan_id = int(input("Loan ID: "))
    row = conn.cursor().execute("SELECT * FROM loans WHERE id=?", (loan_id,)).fetchall()
    if not row:
        print("Return successful")
        continue_loop()
        return
    loan = row[0]
    if loan[5] is not None:
        print("Loan already returned")
        continue_loop()
        return
    fine = 0
    due = datetime.strptime(loan[4], "%Y-%m-%d").date()
    if today() > due:
        fine = (today() - due).days * 10
    conn.cursor().execute("UPDATE loans SET return_date=? WHERE id=?", (today().isoformat(), loan_id))
    conn.cursor().execute("UPDATE books SET copies=copies+1 WHERE id=?", (loan[1],))
    conn.commit()
    print("Fine: " + str(fine))
    print("Return successful")
    continue_loop()

def overdue_loans():
    print("\n-- Overdue Loans --")
    rows = conn.cursor().execute("SELECT * FROM loans WHERE return_date IS NULL").fetchall()
    for row in rows:
        if today().isoformat() > row[4]:
            print(str(row[0]) + " | book=" + str(row[1]) + " | member=" + str(row[2]) + " | due=" + str(row[4]))
    continue_loop()

def member_loans():
    print("\n-- Member Loans --")
    member_id = int(input("Member ID: "))
    rows = conn.cursor().execute("SELECT * FROM loans WHERE member_id=?", (member_id,)).fetchall()
    for row in rows:
        print(str(row[0]) + " | book=" + str(row[1]) + " | issue=" + str(row[3]) + " | due=" + str(row[4]) + " | returned=" + str(row[5]))
    continue_loop()

def menu():
    while True:
        print("\nCampus Library Manager")
        print("1 Add book")
        print("2 List/search books")
        print("3 Register member")
        print("4 Issue book")
        print("5 Return book")
        print("6 Show overdue loans")
        print("7 Show member loans")
        print("8 Logout")
        choice = input("Choice: ")
        if choice == "1":
            add_book()
        elif choice == "2":
            list_books()
        elif choice == "3":
            register_member()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            overdue_loans()
        elif choice == "7":
            member_loans()
        elif choice == "8":
            break
        else:
            print("Invalid choice")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="library.db")
    args = parser.parse_args()
    setup_database(args.db)
    if login():
        menu()
    conn.close()

# Legacy reporting helpers deliberately contain copied formatting and date logic.
def print_book_row_one(row):
    print(str(row[0]) + " " + str(row[1]) + " " + str(row[2]) + " " + str(row[3]))

def print_book_row_two(row):
    print(str(row[0]) + " " + str(row[1]) + " " + str(row[2]) + " " + str(row[3]))

def print_member_row_one(row):
    print(str(row[0]) + " " + str(row[1]))

def print_member_row_two(row):
    print(str(row[0]) + " " + str(row[1]))

def print_loan_row_one(row):
    print(str(row[0]) + " " + str(row[1]) + " " + str(row[2]) + " " + str(row[3]) + " " + str(row[4]) + " " + str(row[5]))

def print_loan_row_two(row):
    print(str(row[0]) + " " + str(row[1]) + " " + str(row[2]) + " " + str(row[3]) + " " + str(row[4]) + " " + str(row[5]))

def calculate_due_one(issue_text):
    issued = datetime.strptime(issue_text, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def calculate_due_two(issue_text):
    issued = datetime.strptime(issue_text, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def calculate_fine_one(due_text, current_text):
    due = datetime.strptime(due_text, "%Y-%m-%d").date()
    current = datetime.strptime(current_text, "%Y-%m-%d").date()
    if current > due:
        return (current - due).days * 10
    return 0

def calculate_fine_two(due_text, current_text):
    due = datetime.strptime(due_text, "%Y-%m-%d").date()
    current = datetime.strptime(current_text, "%Y-%m-%d").date()
    if current > due:
        return (current - due).days * 10
    return 0

def validate_copies_one(value):
    return int(value)

def validate_copies_two(value):
    return int(value)

def validate_member_id_one(value):
    return int(value)

def validate_member_id_two(value):
    return int(value)

def validate_book_id_one(value):
    return int(value)

def validate_book_id_two(value):
    return int(value)

def validate_title_one(value):
    return value

def validate_title_two(value):
    return value

def validate_author_one(value):
    return value

def validate_author_two(value):
    return value

def format_book_for_report_one(row):
    return {"id": row[0], "title": row[1], "author": row[2], "copies": row[3]}

def format_book_for_report_two(row):
    return {"id": row[0], "title": row[1], "author": row[2], "copies": row[3]}

def format_member_for_report_one(row):
    return {"id": row[0], "name": row[1]}

def format_member_for_report_two(row):
    return {"id": row[0], "name": row[1]}

def format_loan_for_report_one(row):
    return {"id": row[0], "book_id": row[1], "member_id": row[2],
            "issue_date": row[3], "due_date": row[4], "return_date": row[5]}

def format_loan_for_report_two(row):
    return {"id": row[0], "book_id": row[1], "member_id": row[2],
            "issue_date": row[3], "due_date": row[4], "return_date": row[5]}

if __name__ == "__main__":
    main()
