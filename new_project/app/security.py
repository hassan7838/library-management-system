"""Librarian authentication using hashed password comparison and signed session cookies."""
import hmac
import hashlib
import secrets
from .config import ADMIN_PASSWORD, SESSION_SECRET

SESSIONS = set()

def password_matches(password):
    """Compare the supplied password securely."""
    expected = hashlib.sha256(ADMIN_PASSWORD.encode("utf-8")).hexdigest()
    supplied = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return hmac.compare_digest(expected, supplied)

def create_session():
    """Create a random signed-style session identifier."""
    token = hashlib.sha256((SESSION_SECRET + secrets.token_hex(16)).encode("utf-8")).hexdigest()
    SESSIONS.add(token)
    return token

def valid_session(token):
    """Check whether a session token is active."""
    return token in SESSIONS

def remove_session(token):
    """Remove a session token."""
    SESSIONS.discard(token)
