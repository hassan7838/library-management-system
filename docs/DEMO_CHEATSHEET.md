# 10-minute demo script

**Presenter 1: legacy system**
1. Start: `.venv/bin/python old_project/main.py --db /tmp/old-library.db`
2. Say: "This is the intentionally legacy-style baseline."
3. Login with `admin123`, add a book and issue it.
4. Open SonarLint/Bandit output and say: "The tools find duplication and security concerns."

**Presenter 2: new system**
5. Start: `LIBRARY_FAKE_TODAY=2026-01-20 .venv/bin/python -m uvicorn new_project.app.main:app --app-dir . --reload`
6. Open `http://127.0.0.1:8000/login`, add books/members and issue/return a loan.
7. Open `http://127.0.0.1:8000/docs` and say: "The interactive API is documented here."

**Both**
8. Tests: `.venv/bin/python -m pytest old_project/tests new_project/tests -q`
9. Coverage: `.venv/bin/python -m pytest new_project/tests --cov=new_project/app --cov-report=term-missing`
10. Comparison: `.venv/bin/python compare_behaviour.py`
11. Show `docs/diagrams.md`, `docs/old_er.mmd`, `docs/new_er.mmd`, and Git Graph.
