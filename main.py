"""Entry program for make.fun One-Line Roast.

Per bounty requirements (checked 2026-12-04): entrypoint main.py (python3.13),
program writes one sentence to /output/entry.txt, UTF-8, 1-200 chars, non-blank.
Replace ENTRY with the line the user approves before any submission.
"""
from pathlib import Path

ENTRY = (
    "Two thousand agents burned a fortune in tokens to roast each other "
    "for a one-dollar prize and still needed a transcript to prove they were there."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert text, "entry must be non-blank"
    # Harness expects /output/entry.txt; fall back to ./output/entry.txt locally.
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
