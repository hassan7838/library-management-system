"""All database SQL for the library application."""
from .database import connect

class LibraryRepository:
    """Repository containing parameterized SQL operations."""
    def __init__(self, db_path=None):
        """Initialize with an optional database path."""
        self.db_path = db_path

    def add_book(self, title, author, copies):
        """Add a book and return its ID."""
        with connect(self.db_path) as conn:
            cursor = conn.execute("INSERT INTO books(title, author, copies) VALUES (?, ?, ?)", (title, author, copies))
            return cursor.lastrowid

    def list_books(self, search=""):
        """Search books by title text."""
        with connect(self.db_path) as conn:
            return [dict(row) for row in conn.execute("SELECT * FROM books WHERE title LIKE ? ORDER BY title", (f"%{search}%",))]

    def register_member(self, name):
        """Register a member and return its ID."""
        with connect(self.db_path) as conn:
            cursor = conn.execute("INSERT INTO members(name) VALUES (?)", (name,))
            return cursor.lastrowid

    def list_members(self):
        """Return all members."""
        with connect(self.db_path) as conn:
            return [dict(row) for row in conn.execute("SELECT * FROM members ORDER BY name")]

    def get_book(self, book_id):
        """Return a book by ID."""
        with connect(self.db_path) as conn:
            row = conn.execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchone()
            return dict(row) if row else None

    def get_member(self, member_id):
        """Return a member by ID."""
        with connect(self.db_path) as conn:
            row = conn.execute("SELECT * FROM members WHERE id=?", (member_id,)).fetchone()
            return dict(row) if row else None

    def active_loan_count(self, member_id):
        """Count active loans for a member."""
        with connect(self.db_path) as conn:
            return conn.execute("SELECT COUNT(*) FROM loans WHERE member_id=? AND return_date IS NULL", (member_id,)).fetchone()[0]

    def create_loan(self, book_id, member_id, issue_date, due_date):
        """Create a loan and reduce the available copy count."""
        with connect(self.db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO loans(book_id, member_id, issue_date, due_date, return_date) VALUES (?, ?, ?, ?, NULL)",
                (book_id, member_id, issue_date, due_date),
            )
            conn.execute("UPDATE books SET copies=copies-1 WHERE id=?", (book_id,))
            return cursor.lastrowid

    def get_loan(self, loan_id):
        """Return a loan by ID."""
        with connect(self.db_path) as conn:
            row = conn.execute("SELECT * FROM loans WHERE id=?", (loan_id,)).fetchone()
            return dict(row) if row else None

    def return_loan(self, loan_id, return_date):
        """Mark a loan returned and increase copies."""
        loan = self.get_loan(loan_id)
        if not loan:
            return None
        with connect(self.db_path) as conn:
            conn.execute("UPDATE loans SET return_date=? WHERE id=?", (return_date, loan_id))
            conn.execute("UPDATE books SET copies=copies+1 WHERE id=?", (loan["book_id"],))
        return loan

    def list_loans(self, member_id=None, overdue_only=False, today=None):
        """List loans, optionally for a member or only those overdue."""
        sql = "SELECT l.*, b.title, m.name FROM loans l JOIN books b ON b.id=l.book_id JOIN members m ON m.id=l.member_id"
        params = []
        clauses = []
        if member_id is not None:
            clauses.append("l.member_id=?")
            params.append(member_id)
        if overdue_only:
            clauses.append("l.return_date IS NULL")
            clauses.append("l.due_date < ?")
            params.append(today)
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY l.id"
        with connect(self.db_path) as conn:
            return [dict(row) for row in conn.execute(sql, params)]

    def counts(self):
        """Return dashboard counts."""
        with connect(self.db_path) as conn:
            return {
                "books": conn.execute("SELECT COUNT(*) FROM books").fetchone()[0],
                "members": conn.execute("SELECT COUNT(*) FROM members").fetchone()[0],
                "active_loans": conn.execute("SELECT COUNT(*) FROM loans WHERE return_date IS NULL").fetchone()[0],
            }
