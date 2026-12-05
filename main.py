"""The excuse you blurt out after wiping production.

One line, delivered the second the terminal stops scrolling: the developer
denies everything at once — the backup did it, the intern just watched —
then admits it was only testing in prod, and asks everyone to hold while
the career gets restored along with the database.
"""

import os

ENTRY = "I didn't wipe production — the backup did it, the intern watched, and I was only testing in prod. Please hold while I restore my career."
MAX_CHARS = 140


def validate(text):
    """Check the entry line against the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def pick_output():
    """Prefer /output, fall back to a local ./output directory."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, so the bytes on disk (not the string in
    # memory) must pass the gate: reject a trailing newline byte and
    # re-validate the decoded disk bytes against the character limit.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline byte")
    validate(raw.decode("utf-8"))
    print("wrote %s (%d characters, no trailing newline)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
