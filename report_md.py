import csv
import sys
from pathlib import Path


def csv_to_markdown(csv_path: str, title: str = "Report", max_rows: int = 20) -> str:
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return f"# {title}\n\n_(empty)_\n"

    header, body = rows[0], rows[1:max_rows + 1]
    lines = [
        f"# {title}",
        "",
        f"Total data rows: {len(rows) - 1}",
        "",
        "| " + " | ".join(header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
    ]
    for r in body:
        padded = (r + [""] * len(header))[:len(header)]
        lines.append("| " + " | ".join(padded) + " |")
    return "\n".join(lines) + "\n"


def main():
    if len(sys.argv) < 2:
        print("Usage: python report_md.py input.csv [output.md]")
        sys.exit(1)
    md = csv_to_markdown(sys.argv[1], title=Path(sys.argv[1]).stem)
    if len(sys.argv) >= 3:
        Path(sys.argv[2]).write_text(md, encoding="utf-8")
        print(f"Wrote {sys.argv[2]}")
    else:
        print(md)


if __name__ == "__main__":
    main()
