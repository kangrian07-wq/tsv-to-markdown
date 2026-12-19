#!/usr/bin/env python3
"""Convert spreadsheet copy-paste (TSV) or CSV into a Markdown table.

Handles the details people get wrong by hand: escaping pipe characters,
padding ragged rows, numeric right-alignment, and line breaks inside cells.
Standard library only.
"""
import argparse, csv, io, sys

def _is_number(s):
    try:
        float(s.replace(",", "").replace("%", "").strip())
        return bool(s.strip())
    except ValueError:
        return False

def to_markdown(rows, align="auto"):
    rows = [list(r) for r in rows if any(str(c).strip() for c in r)]
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [[str(c) for c in r] + [""] * (width - len(r)) for r in rows]
    def esc(c):
        return c.replace("|", "\\|").replace("\r\n", "<br>").replace("\n", "<br>").strip()
    header, body = rows[0], rows[1:]
    aligns = []
    for i in range(width):
        if align == "left":
            aligns.append(":---")
        elif align == "right":
            aligns.append("---:")
        elif body and all(_is_number(r[i]) for r in body if r[i].strip()):
            aligns.append("---:")
        else:
            aligns.append(":---")
    lines = ["| " + " | ".join(esc(c) for c in header) + " |",
             "| " + " | ".join(aligns) + " |"]
    lines += ["| " + " | ".join(esc(c) for c in r) + " |" for r in body]
    return "\n".join(lines) + "\n"

def parse(text, delimiter=None):
    if delimiter is None:
        delimiter = "\t" if "\t" in text.split("\n", 1)[0] else ","
    return list(csv.reader(io.StringIO(text), delimiter=delimiter))

def main(argv=None):
    p = argparse.ArgumentParser(description="Spreadsheet paste -> Markdown table.")
    p.add_argument("input", nargs="?", default="-", help="file, or - / omitted for stdin")
    p.add_argument("--align", choices=["auto", "left", "right"], default="auto")
    p.add_argument("--csv", action="store_true", help="force comma delimiter")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.input == "-" else open(a.input, encoding="utf-8-sig").read()
    sys.stdout.write(to_markdown(parse(text, "," if a.csv else None), a.align))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
