#!/usr/bin/env bash
set -e
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
if [ ! -f new_project/.env ]; then
  .venv/bin/python - <<'PY'
import secrets
from pathlib import Path
path = Path("new_project/.env")
path.write_text(
    "LIBRARY_ADMIN_PASSWORD=library-demo\n"
    "SESSION_SECRET=" + secrets.token_hex(32) + "\n",
    encoding="utf-8",
)
print("Created new_project/.env (demo login password: library-demo)")
PY
fi
.venv/bin/python seed_demo.py
echo "Environment and demo data are ready."
