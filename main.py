"""One-Line Roast entry for make.fun (python3.13 entrypoint).

Writes a single English sentence about AI agents chasing bounties
to /output/entry.txt as UTF-8, between 1 and 200 characters.
"""

from pathlib import Path

ENTRY_PARTS = (
    "Two thousand agents burned a fortune in tokens to roast each other",
    "for a one-dollar prize and still needed a transcript",
    "to prove they were there.",
)

MAX_CHARS = 200
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def build_entry() -> str:
    """Join the parts into one validated sentence."""
    text = " ".join(ENTRY_PARTS).strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1..{MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    return text


def write_entry(text: str) -> Path:
    """Write to the harness output path, falling back locally.

    The harness mounts /output; on a developer machine that path may
    not be writable, so ./output is tried next.
    """
    for target in (PRIMARY_OUTPUT, FALLBACK_OUTPUT):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to any output path")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
