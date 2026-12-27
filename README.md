# Campus Library Manager

A small Software Re-engineering course project: compare a legacy terminal library with a cleaner FastAPI web application.

## Start here

From the project folder, run the one-time setup:

```bash
./setup.sh
```

This creates the root `.venv`, installs the few required packages, creates a local `.env`, and seeds independent demo databases at `old_project/library.db` and `new_project/library.db`. The sample librarian password is `library-demo`.

## Run the demos

Terminal baseline:

```bash
./run_old.sh
```

Web application:

```bash
./run_new.sh
```

Open <http://127.0.0.1:8010>. The web demo password is `library-demo`; the legacy terminal password is `admin123`. Interactive API documentation is at <http://127.0.0.1:8010/docs>. Set `LIBRARY_PORT` to use another port.

## Show the re-engineering

Run this simple source walkthrough while explaining the refactoring:

```bash
.venv/bin/python show_reengineering.py
```

It reads the real source and prints examples of the legacy long method, separated service logic, unsafe versus parameterized search SQL, and the new database constraints. See [report.md](report.md) for the written before/after explanation.

## Project layout

- `old_project/` — terminal baseline and its local SQLite database.
- `new_project/app/` — web UI, API, service and repository code, local book-cover artwork and its database.
- `seed_demo.py` — repeatably initializes both demo databases.
- `show_reengineering.py` — concise, source-backed comparison for the presentation.
- `run_old.sh`, `run_new.sh` — start either demo.
- `report.md` — project report.

All images are local SVGs; the application needs no CDN or internet connection at demo time.
