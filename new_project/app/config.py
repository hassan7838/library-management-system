"""Application settings loaded from environment variables and an optional .env file."""
import os
from pathlib import Path

def load_env():
    """Load KEY=VALUE pairs from a local .env file when variables are missing."""
    env_path = Path(__file__).resolve().parents[1] / ".env"
    if env_path.exists():
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())

load_env()
ADMIN_PASSWORD = os.getenv("LIBRARY_ADMIN_PASSWORD")
SESSION_SECRET = os.getenv("SESSION_SECRET")
if not ADMIN_PASSWORD or not SESSION_SECRET:
    raise RuntimeError("Missing LIBRARY_ADMIN_PASSWORD or SESSION_SECRET environment variables")

MAX_ACTIVE_LOANS = int(os.getenv("MAX_ACTIVE_LOANS", "3"))
LOAN_DAYS = int(os.getenv("LOAN_DAYS", "14"))
FINE_PER_DAY = int(os.getenv("FINE_PER_DAY", "10"))
DATABASE_PATH = os.getenv("LIBRARY_DATABASE", str(Path(__file__).resolve().parents[1] / "library.db"))
