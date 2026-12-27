# Software Re-engineering Project

**Course:** BSSE, Software Re-engineering  
**University:** PMAS-Arid Agriculture University Rawalpindi  
**Student 1:** M. Hassan Tariq 23-ARID-833  
**Student 2:** Zunera Kamran 23-ARID-874  
**Submitted to:** Dr. Ruqia Bibi  
**Date:** 27 December 2026

## 1. Abstract
This project compares a legacy-style Campus Library Manager terminal application with a modern web version. The old system provides the same basic library features but contains duplicated code, weak validation, hard-coded credentials, tuple-based data handling and an unconstrained SQLite schema. The new system uses FastAPI, Jinja2, a parameterized repository, service-level business rules and a constrained database. It also adds a librarian login, dashboard, JSON API and interactive API documentation. The work includes characterization tests for the old behavior, unit and web tests for the new behavior, database migration, code analysis, diagrams and a behavior comparison script. Results are reported from commands actually run, including 23 passing tests and 61 percent application coverage. Where the old system was buggy, the comparison marks the behavior as an intentional change instead of a false regression.

## 2. Introduction
Software re-engineering is the process of understanding and improving an existing software system while preserving useful behavior and changing poor structure or implementation. It normally combines reverse engineering, redesign and forward engineering. This project uses a small library system because it clearly shows data flows, database constraints and business rules. The goal is not only to rewrite code, but to measure and explain what changed.

## 3. Honest Scope Note
The old project is a legacy-style baseline created for this course, not a recovered copy of an industry system. GitHub Copilot was used to generate code and project files. Both students reviewed, ran and can explain the implementation. The modern system is intentionally small, has one librarian role and does not implement production deployment features.

## 4. Old System (Before)
The terminal application is in `old_project/main.py` and `old_project/helper.py`. It supports login, book entry/search, member registration, issue/return operations, overdue loans and member loans. It uses SQLite and `input()` menus. Running it requires:

```bash
.venv/bin/python old_project/main.py --db /tmp/old-library.db
```

The demo password in the baseline is `admin123`. The measurement in `METRICS.md` records 531 Python lines across old-project source and tests.

## 5. What Was Wrong
The old code has duplicated continue, row-printing and date logic. `issue_book` and `return_book` mix input, SQL and rules. The global connection and cursor make state difficult to manage. Loans are represented by tuple indexes. Constants are repeated, passwords are source-embedded and search input is concatenated into SQL. The old tests show that blank titles and negative copies are accepted and unknown loan IDs fake success. The database has no foreign keys or meaningful constraints.

## 6. Re-engineering Plan
| Smell | Where found | Refactoring | Result |
|---|---|---|---|
| Duplicated code | Continue loops and row printers | Service/repository separation and templates | Less repeated logic |
| Long method | `issue_book`, `return_book` | Extract validation and fine rules | Smaller service methods |
| Large module/global state | `main.py` connection/cursor | Modules and app state | Clear responsibilities |
| Feature envy/primitive obsession | Loan tuple indexes | Loan dataclass conceptually; repository dictionaries | Named domain values |
| Shotgun surgery | Magic 3, 14 and 10 | `config.py` constants | Rules changed in one place |
| Message chains | Cursor execute/fetch chains | `LibraryRepository` methods | Readable operations |
| Unsafe SQL | Search text formatting | Parameterized SQL placeholders | Injection removed |
| Weak database | Legacy schema | Constraints and foreign keys | Invalid data prevented |

Short before/after examples:

```python
# Before
rows = conn.cursor().execute("SELECT * FROM books WHERE title LIKE '%" + search + "%'").fetchall()
```

```python
# After
return conn.execute("SELECT * FROM books WHERE title LIKE ?", (f"%{search}%",)).fetchall()
```

```python
# Before
fine = (today() - due).days * 10
```

```python
# After
def calculate_fine(self, due_date, today):
    return max(0, (today - due).days) * FINE_PER_DAY
```

## 7. New System (After)
The new application has FastAPI routes, Jinja2 templates, static CSS, SQLite, dataclasses, repository SQL, service rules and hashed password comparison. The app is run with:

```bash
.venv/bin/python -m uvicorn new_project.app.main:app --app-dir . --reload
```
The web pages are login, dashboard, books, members, issue, loans and member detail. API docs are at `/docs`.

## 8. Before/After Metrics
Real values are in `METRICS.md`: old Pylint 6.92/10, new 8.64/10; old Flake8 131 issues, new 95; old average Radon complexity A 1.65, new A 2.09; 12 old tests passed and 11 new tests passed.

## 9. Behaviour Preservation and Changes
| Scenario | Old result | New result | Classification |
|---|---|---|---|
| Normal issue/return | Copies and active loans updated | Same database result | Same |
| Fourth loan | Denied at 3 active loans | Same limit | Same |
| 20-day return | 60 fine | 60 fine | Same |
| No copies | Bug: issue allowed | Issue denied | Intentional change |
| Unknown loan | Fake success | Loan not found | Intentional change |
| Blank title | Accepted | Rejected | Intentional change |

## 10. Testing
The old 12 characterization tests run subprocesses with temporary databases. KNOWN BUG scenarios record baseline defects. The new tests cover services, repository, validation, fines, migration and web/API behavior. The combined suite has 23 passes and no failures. New-app coverage is 61 percent. Bandit could not complete under Python 3.14 because of an installed-tool AST incompatibility.

## 11. Tools
Pylint reports scores and maintainability issues. Flake8 reports style issues. Radon reports complexity, with both versions averaging grade A. Bandit was attempted but could not scan because of `ast.Num` removal in Python 3.14. pytest and pytest-cov measured tests and coverage. pdoc generated HTML docs. Mermaid and the ER script show structures. Graphviz `dot` was unavailable, so package PNG generation requires `sudo apt install graphviz`.

## 12. Course Lab Mapping
**Lab 1:** The terminal project and seven library features establish the legacy baseline.  
**Lab 2:** Git repository, staged changes and `v1-old`/`v2-new` tags show version control.  
**Lab 3:** Pylint, Flake8, Radon, SonarLint and Bandit support code and security analysis.  
**Lab 4:** GitLens and Git Graph demonstrate software restructuring history.  
**Lab 6:** pdoc and documentation comparison explain old and new documentation.  
**Lab 7:** FastAPI/Jinja2 migration is the modernization and UI implementation.  
**Lab 8:** Migration and PRAGMA-based ER diagrams demonstrate database redesign.

## 13. Run and Demo
Setup and old/new commands are in `README.md` and `docs/DEMO_CHEATSHEET.md`. The exact demo sequence is:
1. Start old app.
2. Show SonarLint and Bandit limitations.
3. Start new app.
4. Use web pages and `/docs`.
5. Run tests and coverage.
6. Run `compare_behaviour.py`.
7. Show diagrams and Git history.

## 14. Limitations and Future Work
The system is offline, single-librarian and not production deployed. CSRF protection and password-reset workflows are not implemented. Future work could add role-based users, audit logs, CSRF middleware, backups and PostgreSQL support. Automated browser screenshots could also be added.

## 15. Conclusion
The re-engineering produced a maintainable web system while preserving core library behavior. It makes rules testable, removes SQL injection and improves database integrity. The old bugs are kept visible in characterization tests and the comparison table.

## 16. References
- FastAPI official documentation, used through installed package behavior and `/docs`.
- SQLite documentation principles applied through foreign keys and constraints.
- Pylint, Flake8, Radon, Bandit, pytest and pdoc package documentation.

## Group Contribution
- **M. Hassan Tariq:** Project implementation, testing and analysis - placeholder for final personal statement.
- **Zunera Kamran:** Documentation, database and demo preparation - placeholder for final personal statement.
