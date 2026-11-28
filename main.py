"""One Word for the Boss — make.fun entry.

Writes a single judged word describing the entrant's boss to
/output/entry.txt, with no trailing newline.
"""

import os
import sys


WORD = "forwarder"


def choose_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        # Probe writability without creating the entry yet.
        probe = "/output/.write-test"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return preferred
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def validate_word(word: str) -> str:
    """Return the word only if it is a single, plain, non-empty word."""
    cleaned = word.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if any(ch.isspace() for ch in cleaned):
        raise ValueError("entry must be a single word with no spaces")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must not contain a newline")
    return cleaned


def main() -> int:
    try:
        word = validate_word(WORD)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    path = choose_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # newline="" and no trailing "\n": the file is exactly the word.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    print(f"Wrote {word!r} to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
