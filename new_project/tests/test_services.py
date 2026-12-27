from datetime import date
import tempfile
from app.database import create_schema
from app.repository import LibraryRepository
from app.services import LibraryService, LibraryError

def repository():
    fd, path = tempfile.mkstemp(suffix=".db")
    import os
    os.close(fd)
    create_schema(path)
    return LibraryRepository(path), LibraryService(LibraryRepository(path))

def test_add_and_search():
    repo, service = repository()
    service.add_book("Python", "Guido", 2)
    assert repo.list_books("Python")[0]["title"] == "Python"

def test_blank_title_rejected():
    repo, service = repository()
    try:
        service.add_book(" ", "Author", 1)
        assert False
    except LibraryError:
        assert True

def test_negative_copies_rejected():
    repo, service = repository()
    try:
        service.add_book("Book", "Author", -1)
        assert False
    except LibraryError:
        assert True

def test_issue_and_no_copy():
    repo, service = repository()
    book = service.add_book("Book", "Author", 1)
    member = service.register_member("Member")
    service.issue_book(book, member, date(2026, 1, 1))
    try:
        service.issue_book(book, member, date(2026, 1, 2))
        assert False
    except LibraryError:
        assert True

def test_fourth_loan_denied():
    repo, service = repository()
    book = service.add_book("Book", "Author", 5)
    member = service.register_member("Member")
    for day in range(3):
        service.issue_book(book, member, date(2026, 1, day + 1))
    try:
        service.issue_book(book, member, date(2026, 1, 5))
        assert False
    except LibraryError:
        assert True

def test_fine_20_days_after_issue():
    repo, service = repository()
    assert service.calculate_fine("2026-01-10", "2026-01-30") == 200

def test_unknown_loan_not_found():
    repo, service = repository()
    try:
        service.return_book(999, date(2026, 1, 20))
        assert False
    except LibraryError as error:
        assert "Loan not found" in str(error)
