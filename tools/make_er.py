"""Generate Mermaid ER diagrams from two SQLite databases."""
import argparse
import sqlite3
from pathlib import Path

def schema_mermaid(db_path):
    """Read PRAGMA schema and write Mermaid ER text."""
    conn = sqlite3.connect(db_path)
    lines = ["erDiagram"]
    for table_row in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
        table = table_row[0]
        lines.append(f"  {table} {{")
        for column in conn.execute(f"PRAGMA table_info('{table}')"):
            cid, name, data_type, not_null, default, pk = column
            key = " PK" if pk else (" FK" if name.endswith("_id") else "")
            nullable = " NOT_NULL" if not_null else ""
            lines.append(f"    {data_type or 'TEXT'} {name}{key}{nullable}")
        lines.append("  }")
    conn.close()
    return "\n".join(lines)

def main():
    """Write old and new ER Mermaid diagrams."""
    parser = argparse.ArgumentParser()
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--out", default="docs")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "old_er.mmd").write_text(schema_mermaid(args.old), encoding="utf-8")
    (out / "new_er.mmd").write_text(schema_mermaid(args.new), encoding="utf-8")

if __name__ == "__main__":
    main()
