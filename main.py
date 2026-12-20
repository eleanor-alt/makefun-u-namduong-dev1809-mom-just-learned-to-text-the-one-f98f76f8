"""Mom-just-learned-to-text one-liner entry for make.fun.

Writes a single UTF-8 line to /output/entry.txt (falling back to
./entry.txt when /output is unavailable), after validating it against
the competition gate: 1-120 characters, non-blank, single line, and
no leading, trailing, or double spaces.
"""

import os
import sys

MAX_CHARS = 120

ENTRY_TEXT = (
    "HI HONEY CAN YOU SEE THIS?? YOUR SISTER IS HERE. IGNORE THE DUCK. "
    "IT WAS SUPPOSED TO SAY DINNER AT 6. LOVE, MOM"
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text must be non-blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing spaces")
    if "  " in text:
        raise ValueError("entry text must not contain double spaces")
    count = len(text)
    if count < 1 or count > MAX_CHARS:
        raise ValueError(f"entry text is {count} chars, gate allows 1-{MAX_CHARS}")
    return count


def write_entry(text):
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


def main():
    count = validate(ENTRY_TEXT)
    written = write_entry(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(f"chars={count} bytes={len(ENTRY_TEXT.encode('utf-8'))} gate=1-{MAX_CHARS}")
    print(f"wrote={written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
