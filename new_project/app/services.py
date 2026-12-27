"""Business rules for loans, fines and overdue status."""
from datetime import date, datetime, timedelta
from .config import MAX_ACTIVE_LOANS, LOAN_DAYS, FINE_PER_DAY
from .repository import LibraryRepository

class LibraryError(Exception):
    """Friendly domain error."""

class LibraryService:
    """Coordinates validation and business rules."""
    def __init__(self, repository=None):
        """Initialize with a repository."""
        self.repository = repository or LibraryRepository()

    def add_book(self, title, author, copies):
        """Validate and add a book."""
        if not title or not title.strip():
            raise LibraryError("Title is required")
        if not author or not author.strip():
            raise LibraryError("Author is required")
        if copies < 0:
            raise LibraryError("Copies cannot be negative")
        return self.repository.add_book(title.strip(), author.strip(), copies)

    def register_member(self, name):
        """Validate and register a member."""
        if not name or not name.strip():
            raise LibraryError("Member name is required")
        return self.repository.register_member(name.strip())

    def issue_book(self, book_id, member_id, today):
        """Issue a book when member and copy limits allow."""
        member = self.repository.get_member(member_id)
        if not member:
            raise LibraryError("Member not found")
        book = self.repository.get_book(book_id)
        if not book:
            raise LibraryError("Book not found")
        if book["copies"] <= 0:
            raise LibraryError("No copies available")
        if self.repository.active_loan_count(member_id) >= MAX_ACTIVE_LOANS:
            raise LibraryError("Member already has 3 active loans")
        issued = today if isinstance(today, date) else datetime.strptime(today, "%Y-%m-%d").date()
        due = issued + timedelta(days=LOAN_DAYS)
        return self.repository.create_loan(book_id, member_id, issued.isoformat(), due.isoformat())

    def calculate_fine(self, due_date, today):
        """Calculate 10 rupees per day after the due date."""
        due = datetime.strptime(due_date, "%Y-%m-%d").date() if isinstance(due_date, str) else due_date
        current = datetime.strptime(today, "%Y-%m-%d").date() if isinstance(today, str) else today
        return max(0, (current - due).days) * FINE_PER_DAY

    def return_book(self, loan_id, today):
        """Return an existing active loan and calculate its fine."""
        loan = self.repository.get_loan(loan_id)
        if not loan:
            raise LibraryError("Loan not found")
        if loan["return_date"] is not None:
            raise LibraryError("Loan already returned")
        current = today if isinstance(today, date) else datetime.strptime(today, "%Y-%m-%d").date()
        fine = self.calculate_fine(loan["due_date"], current)
        self.repository.return_loan(loan_id, current.isoformat())
        return {"fine": fine, "loan_id": loan_id}
