"""HTML routes for the librarian web interface."""
from datetime import date
from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

from ..security import password_matches, create_session, remove_session, valid_session
from ..services import LibraryService, LibraryError

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[1] / "templates"))

def logged_in(request):
    """Return whether the request has a valid session."""
    return valid_session(request.cookies.get("library_session"))

def guard(request):
    """Redirect unauthenticated requests to login."""
    if not logged_in(request):
        return RedirectResponse("/login", status_code=303)
    return None

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    """Render login page."""
    return templates.TemplateResponse("login.html", {"request": request, "error": None})

@router.post("/login")
def login(request: Request, password: str = Form(...)):
    """Authenticate librarian."""
    if not password_matches(password):
        return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid password"}, status_code=401)
    token = create_session()
    response = RedirectResponse("/", status_code=303)
    response.set_cookie("library_session", token, httponly=True, samesite="lax")
    return response

@router.post("/logout")
def logout(request: Request):
    """End a librarian session."""
    remove_session(request.cookies.get("library_session"))
    response = RedirectResponse("/login", status_code=303)
    response.delete_cookie("library_session")
    return response

@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    """Render counts dashboard."""
    redirect = guard(request)
    if redirect:
        return redirect
    repository = request.app.state.repository
    counts = repository.counts()
    counts["overdue"] = len(request.app.state.repository.list_loans(overdue_only=True, today=date.today().isoformat()))
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "featured_books": repository.list_books()[:3], **counts},
    )

@router.get("/books", response_class=HTMLResponse)
def books(request: Request, search: str = ""):
    """Render books and add form."""
    redirect = guard(request)
    if redirect:
        return redirect
    return templates.TemplateResponse("books.html", {"request": request, "books": request.app.state.repository.list_books(search), "search": search, "error": None})

@router.post("/books")
def add_book(request: Request, title: str = Form(...), author: str = Form(...), copies: int = Form(...)):
    """Add a book from the web form."""
    redirect = guard(request)
    if redirect:
        return redirect
    try:
        LibraryService(request.app.state.repository).add_book(title, author, copies)
        return RedirectResponse("/books", status_code=303)
    except LibraryError as error:
        return templates.TemplateResponse("books.html", {"request": request, "books": request.app.state.repository.list_books(), "search": "", "error": str(error)}, status_code=400)

@router.get("/members", response_class=HTMLResponse)
def members(request: Request):
    """Render members and registration form."""
    redirect = guard(request)
    if redirect:
        return redirect
    return templates.TemplateResponse("members.html", {"request": request, "members": request.app.state.repository.list_members(), "error": None})

@router.post("/members")
def register_member(request: Request, name: str = Form(...)):
    """Register a member from the web form."""
    redirect = guard(request)
    if redirect:
        return redirect
    try:
        LibraryService(request.app.state.repository).register_member(name)
        return RedirectResponse("/members", status_code=303)
    except LibraryError as error:
        return templates.TemplateResponse("members.html", {"request": request, "members": request.app.state.repository.list_members(), "error": str(error)}, status_code=400)

@router.get("/issue", response_class=HTMLResponse)
def issue_page(request: Request):
    """Render issue form."""
    redirect = guard(request)
    if redirect:
        return redirect
    repo = request.app.state.repository
    return templates.TemplateResponse("issue.html", {"request": request, "books": repo.list_books(), "members": repo.list_members(), "error": None})

@router.post("/issue")
def issue(request: Request, book_id: int = Form(...), member_id: int = Form(...)):
    """Issue a book from the web form."""
    redirect = guard(request)
    if redirect:
        return redirect
    repo = request.app.state.repository
    try:
        LibraryService(repo).issue_book(book_id, member_id, date.today())
        return RedirectResponse("/loans", status_code=303)
    except LibraryError as error:
        return templates.TemplateResponse("issue.html", {"request": request, "books": repo.list_books(), "members": repo.list_members(), "error": str(error)}, status_code=400)

@router.get("/loans", response_class=HTMLResponse)
def loans(request: Request, overdue: bool = False, member_id: int = None):
    """Render loan and overdue tables."""
    redirect = guard(request)
    if redirect:
        return redirect
    repo = request.app.state.repository
    return templates.TemplateResponse("loans.html", {"request": request, "loans": repo.list_loans(member_id=member_id, overdue_only=overdue, today=date.today().isoformat()), "error": None})

@router.post("/returns")
def return_loan(request: Request, loan_id: int = Form(...)):
    """Return a loan from the web form."""
    redirect = guard(request)
    if redirect:
        return redirect
    repo = request.app.state.repository
    try:
        result = LibraryService(repo).return_book(loan_id, date.today())
        return templates.TemplateResponse("loans.html", {"request": request, "loans": repo.list_loans(today=date.today().isoformat()), "error": None, "success": f"Returned. Fine: {result['fine']} rupees"})
    except LibraryError as error:
        return templates.TemplateResponse("loans.html", {"request": request, "loans": repo.list_loans(today=date.today().isoformat()), "error": str(error)}, status_code=404 if "not found" in str(error) else 400)

@router.get("/members/{member_id}", response_class=HTMLResponse)
def member_detail(request: Request, member_id: int):
    """Render one member and that member's loans."""
    redirect = guard(request)
    if redirect:
        return redirect
    repo = request.app.state.repository
    member = repo.get_member(member_id)
    if not member:
        return templates.TemplateResponse("members.html", {"request": request, "members": repo.list_members(), "error": "Member not found"}, status_code=404)
    return templates.TemplateResponse("member_detail.html", {"request": request, "member": member, "loans": repo.list_loans(member_id=member_id)})
