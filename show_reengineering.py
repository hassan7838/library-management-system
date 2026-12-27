"""Print source-backed examples of the old-to-new re-engineering."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def function_lines(path, name):
    """Return a function's source lines and line numbers."""
    source = path.read_text(encoding="utf-8").splitlines()
    tree = ast.parse("\n".join(source))
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
            return [
                f"{number:>4}: {source[number - 1]}"
                for number in range(node.lineno, node.end_lineno + 1)
            ]
    return []


def matching_lines(path, text):
    """Return source lines containing the requested text."""
    return [
        f"{number:>4}: {line.strip()}"
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if text in line
    ]


def show_section(title, path, lines):
    """Print one comparison section."""
    print(f"\n{title} — {path.relative_to(ROOT)}")
    print("\n".join(lines) if lines else "(no matching source found)")


def main():
    """Show concrete architectural, SQL and validation differences."""
    old_main = ROOT / "old_project" / "main.py"
    new_service = ROOT / "new_project" / "app" / "services.py"
    old_repo = ROOT / "new_project" / "app" / "repository.py"
    new_db = ROOT / "new_project" / "app" / "database.py"

    print("CAMPUS LIBRARY — RE-ENGINEERING WALKTHROUGH")
    print("The examples below are read from the project source files.")
    show_section("Before: menu, input, rules and SQL live together", old_main,
                 function_lines(old_main, "issue_book"))
    show_section("After: business rules are kept in a service", new_service,
                 function_lines(new_service, "issue_book"))
    show_section("Before: title search joins user text to SQL", old_main,
                 matching_lines(old_main, "title LIKE"))
    show_section("After: title search uses a bound SQL parameter", old_repo,
                 matching_lines(old_repo, "title LIKE ?"))
    show_section("After: database rows have integrity constraints", new_db,
                 matching_lines(new_db, "CHECK("))
    print("\nRun the old CLI and new web app with ./run_old.sh and ./run_new.sh.")


if __name__ == "__main__":
    main()
