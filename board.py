"""Recall Board 0.1. Run with Python 3.9+. Reads local Markdown, prints to stdout."""
import argparse
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent / "projects"
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,47}")
FIELDS = {"Updated", "Status", "Next"}
LIMIT = 620


def records(root):
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected a regular projects directory")
    for path in sorted(root.glob("*.md")):
        if path.is_symlink() or not path.is_file() or not SLUG.fullmatch(path.stem):
            raise ValueError("Use regular files with short lowercase names in projects")
        with path.open("r", encoding="utf-8-sig") as f:
            lines = [f.readline(200).strip() for _ in range(4)]
        data = {}
        for line in lines[1:]:
            k, _, value = line.partition(": ")
            data[k] = value
        try:
            if not lines[0].startswith("# ") or not 3 <= len(lines[0]) <= 54:
                raise ValueError
            if data.keys() != FIELDS or any(not v or len(v)>96 or not v.isprintable() for v in data.values()):
                raise ValueError
            day = date.fromisoformat(data["Updated"])
            if day.isoformat() != data["Updated"]:
                raise ValueError
        except ValueError:
            raise ValueError(f"Check the first four lines of {path.name} against TEMPLATE.md") from None
        yield (day, path.stem, data["Status"], data["Next"])


def board(root=ROOT, full=False):
    rows = sorted(records(root), key=lambda r: r[0], reverse=True)
    out = []
    for day, slug, status, step in rows:
        line = f"{day} | {slug} | {status} | Next: {step}"
        if not full and len("\n".join(out+[line])) > LIMIT-45:
            out.append(f"{len(rows)-len(out)} more. Run board.py --all")
            break
        out.append(line)
    return "\n".join(out) or "No projects. Copy TEMPLATE.md into projects first."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="Show every project")
    args = parser.parse_args()
    try:
        print(board(full=args.all))
    except (OSError, ValueError) as exc:
        sys.exit(f"Board unavailable. {exc}")
