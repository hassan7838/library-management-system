# Campus Library Manager

This workspace contains the legacy terminal baseline and the re-engineered FastAPI web application.

## Setup
```bash
cd library-reengineering
./setup.sh
```

## Old app
```bash
.venv/bin/python old_project/main.py --db /tmp/old-library.db
```

## New app
```bash
.venv/bin/python -m uvicorn new_project.app.main:app --app-dir . --reload
```
Open `http://127.0.0.1:8000` and `/docs`.

## Tests
```bash
.venv/bin/python -m pytest old_project/tests new_project/tests -q
.venv/bin/python -m pytest new_project/tests --cov=new_project/app --cov-report=term-missing
```
