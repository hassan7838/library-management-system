# Software Re-engineering Project

**Project:** Campus Library Manager
**Course:** BSSE, Software Re-engineering
**Class:** BSSE 7A
**University:** PMAS-Arid Agriculture University Rawalpindi
**Student 1:** M. Hassan Tariq 23-ARID-833
**Student 2:** Zunera Kamran 23-ARID-874
**Submitted to:** Dr. Ruqia Bibi
**Date:** 27 December 2026

## Abstract

This project demonstrates software re-engineering through a campus library system. It compares a legacy-style terminal program with a web application that keeps the same core tasks: managing books and members, issuing books, recording returns, and finding overdue loans. The old version is a deliberately small course baseline, not a recovered industry system. Its SQL, input handling and business rules are closely mixed, and it lacks basic data validation. The new version separates web routes, business services, database access and configuration. It uses parameterized SQL, database constraints, a librarian login, local book-cover illustrations and a responsive web interface. Both versions have their own SQLite database and seeded sample data. A small walkthrough script reads source code and prints concrete before/after examples for a live presentation. Everything needed for the local demo is included; no external images or CDN are used.

## 1. Introduction and scope

Software re-engineering examines an existing system, identifies useful behavior and design problems, and changes its structure or technology while retaining intended functionality. This project makes those changes visible by keeping an intentionally legacy-style terminal application alongside a modular web version.

The old application was written specifically as a course baseline. It is not presented as a real historical or industry system. GitHub Copilot was used to help generate project code and documentation; the students reviewed the result and should be prepared to explain the files in the demonstration.

## 2. System features

Both versions support:

1. Adding books and copies.
2. Listing and searching books by title.
3. Registering members.
4. Issuing books with a three-active-loan limit and a 14-day loan period.
5. Returning books and calculating a 10-rupee-per-day overdue fine.
6. Showing overdue loans.
7. Showing a member's loans.
8. Librarian login.

The web version also provides a dashboard, a responsive catalogue with local SVG book thumbnails, and a JSON API documented at `/docs`.

## 3. Before: terminal baseline

The legacy program is in `old_project/main.py`. It uses a numbered `input()` menu and a global SQLite connection. Several responsibilities share the same functions: for example, the issue flow collects input, checks records, runs SQL, applies loan rules and prints a result. Loan data is read using tuple positions. The fixed password is in the legacy source, and search SQL joins the typed title text into the query string.

The old database has no foreign-key relationships or validation constraints. In a demo, it can accept invalid titles or copy counts, issue unavailable books, and report a successful return for an unknown loan. These defects are retained to make the comparison meaningful.

Start it with:

```bash
./run_old.sh
```

Its database is `old_project/library.db`.

## 4. After: web application

The new application is organized by responsibility:

- `new_project/app/routers/` handles HTML forms and JSON endpoints.
- `new_project/app/services.py` applies validation, loan limits, due dates and fines.
- `new_project/app/repository.py` contains parameterized SQLite queries.
- `new_project/app/database.py` creates the constrained schema and enables foreign keys.
- `new_project/app/config.py` reads environment settings from `new_project/.env`.
- `new_project/app/templates/` and `static/` provide the local responsive interface and cover images.

Run the app with:

```bash
./run_new.sh
```

Open <http://127.0.0.1:8010> for the web UI and <http://127.0.0.1:8010/docs> for interactive API documentation. Its independent database is `new_project/library.db`.

## 5. Re-engineering decisions

| Before problem | After change | Benefit |
|---|---|---|
| Terminal input, business rules and SQL mixed in large functions | Web routes call a service layer | Each part has a clearer responsibility |
| SQL built from the search string | Repository uses bound SQL parameters | Search input is treated as data |
| Tuple positions used throughout loan logic | Repository returns named row fields; domain dataclasses document entities | Field meaning is easier to follow |
| Rules and values repeated in the old program | Central configuration and service methods | Business rules are easier to update |
| Tables accept incomplete and inconsistent records | NOT NULL, CHECK and foreign-key constraints | Invalid records are rejected by SQLite |
| Text-only command interface | Responsive pages, dashboard and local cover art | Librarians can use the same features through a visual interface |
| Password stored in old source | Password is read from an ignored `.env` file | Local configuration is separate from application code |

Run the source-backed comparison:

```bash
.venv/bin/python show_reengineering.py
```

The script reads the real source files and prints the legacy issue method, the new service method, the old and new search SQL lines, and database constraints. It is designed to be run while explaining the refactoring during a live demo.

## 6. Demo data and databases

Run `./setup.sh` once. It creates the root `.venv`, installs the four runtime dependencies, creates a local librarian configuration if needed, and runs `seed_demo.py`. The seed script creates separate SQLite files in `old_project/` and `new_project/` with five books, four members and two active sample loans. The new web catalogue uses locally stored SVG artwork, so it does not depend on network images.

The sample librarian password is `library-demo`. It is for local demonstration only; change it in `new_project/.env` for any non-demo use.

## 7. Intentional behavior changes

The new version rejects blank titles and negative copy counts, refuses to issue a book when no copy is available, reports an unknown loan instead of pretending it was returned, and uses parameterized search SQL. It also adds the dashboard and web interface. Normal issue and return operations retain the same central loan rules.

## 8. Limitations and future work

This is a small offline teaching application, not a production library platform. It uses a single librarian password and does not implement CSRF protection, account management, audit trails, automated backups or multi-user concurrency controls. Future work could add individual librarian accounts, CSRF tokens, richer search, audit history and automated UI checks.

## 9. Course demonstration guide

1. Run `./run_old.sh` and show the terminal menu and source structure.
2. Run `.venv/bin/python show_reengineering.py` to compare real code examples.
3. Run `./run_new.sh`, sign in with the demo password and browse the dashboard and book thumbnails.
4. Open `/docs` to show the JSON API.
5. Point out the two independent SQLite files and the local demo records.

For exact setup and commands, see the root [README.md](README.md).

## Group contribution

- **M. Hassan Tariq:** Implementation and demonstration — add final contribution details.
- **Zunera Kamran:** Review and documentation — add final contribution details.
