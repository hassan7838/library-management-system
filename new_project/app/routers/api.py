"""JSON API routes."""
from datetime import date
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field
from ..database import create_schema
from ..repository import LibraryRepository
from ..services import LibraryService, LibraryError
from ..security import valid_session

router = APIRouter(prefix="/api")

class BookInput(BaseModel):
    """Book API input."""
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    copies: int = Field(ge=0)

class MemberInput(BaseModel):
    """Member API input."""
    name: str = Field(min_length=1)

class LoanInput(BaseModel):
    """Loan API input."""
    book_id: int
    member_id: int

class ReturnInput(BaseModel):
    """Return API input."""
    loan_id: int

def repository(request):
    """Select repository database from application state."""
    return request.app.state.repository

def require_session(request):
    """Require an active librarian session."""
    if not valid_session(request.cookies.get("library_session")):
        raise HTTPException(status_code=401, detail="Login required")

@router.post("/books")
def add_book(payload: BookInput, request: Request):
    """Add a book."""
    require_session(request)
    try:
        service = LibraryService(repository(request))
        return {"id": service.add_book(payload.title, payload.author, payload.copies)}
    except LibraryError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.get("/books")
def list_books(search: str = "", request: Request = None):
    """Search books."""
    require_session(request)
    return repository(request).list_books(search)

@router.post("/members")
def add_member(payload: MemberInput, request: Request):
    """Register a member."""
    require_session(request)
    try:
        return {"id": LibraryService(repository(request)).register_member(payload.name)}
    except LibraryError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.post("/loans")
def issue(payload: LoanInput, request: Request):
    """Issue a loan."""
    require_session(request)
    try:
        return {"id": LibraryService(repository(request)).issue_book(payload.book_id, payload.member_id, date.today())}
    except LibraryError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.post("/returns")
def return_loan(payload: ReturnInput, request: Request):
    """Return a loan."""
    require_session(request)
    try:
        return LibraryService(repository(request)).return_book(payload.loan_id, date.today())
    except LibraryError as error:
        raise HTTPException(status_code=404 if "not found" in str(error) else 400, detail=str(error)) from error
