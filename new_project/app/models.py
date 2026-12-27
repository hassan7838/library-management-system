"""Dataclasses used for library domain values."""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Book:
    """A library book and its available copy count."""
    id: int
    title: str
    author: str
    copies: int

@dataclass
class Member:
    """A registered library member."""
    id: int
    name: str

@dataclass
class Loan:
    """A book loan issued to a member."""
    id: int
    book_id: int
    member_id: int
    issue_date: str
    due_date: str
    return_date: Optional[str]
