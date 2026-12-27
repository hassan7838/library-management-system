#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
exec .venv/bin/python -m uvicorn new_project.app.main:app --app-dir . --reload --port "${LIBRARY_PORT:-8010}"
