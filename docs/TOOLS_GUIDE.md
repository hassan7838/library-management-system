# Tools guide

| Tool | Lab | Run it | Meaning | Demo sentence |
|---|---|---|---|---|
| Pylint | 3 | `tools/analyse.sh` | Finds code smells and gives a score. | "Pylint checks structure and reports maintainability issues." |
| Flake8 | 3 | `tools/analyse.sh` | Finds formatting and simple Python problems. | "Flake8 checks readable and consistent Python style." |
| SonarLint | 3 | VS Code Problems panel after opening a source file | Squiggles mark quality or security warnings. | "SonarLint gives quick feedback inside VS Code." |
| Radon | 3 | `tools/analyse.sh` | Measures cyclomatic and maintainability complexity. | "Radon shows how difficult functions are to understand." |
| Bandit | 3 | `tools/analyse.sh` | Finds common Python security risks. | "Bandit showed the legacy password and unsafe patterns." |
| pytest | 3/8 | `.venv/bin/python -m pytest old_project/tests new_project/tests -q` | Runs baseline and new behavior tests. | "pytest proves which behaviors pass or fail." |
| pytest-cov/Coverage Gutters | 3/8 | `.venv/bin/python -m pytest new_project/tests --cov=new_project/app --cov-report=term-missing` | Reports which lines tests execute. | "Coverage shows how much code the tests exercise." |
| pyreverse | 3 | `pyreverse -o png -p library new_project/app` | Draws package and class diagrams. | "pyreverse visualizes the new modular design." |
| pdoc | 6 | `.venv/bin/pdoc new_project/app -o new_project/docs_html` | Generates HTML API and module documentation. | "pdoc turns docstrings into readable documentation." |
| SQLite Viewer | 8 | VS Code: right-click a `.db`, choose Open with SQLite Viewer | Shows tables, columns and rows. | "SQLite Viewer lets us inspect the database visually." |
| GitLens | 2/4 | VS Code: Source Control or GitLens graph | Shows commits and blame. | "GitLens explains who changed each line." |
| Git Graph | 2/4 | Click Git Graph in the status bar/sidebar | Shows branch and tag history. | "Git Graph makes the old and new versions visible." |
| Mermaid | 3/8 | Open `docs/diagrams.md` and use a Mermaid preview | Renders text diagrams. | "Mermaid keeps project diagrams in plain text." |
