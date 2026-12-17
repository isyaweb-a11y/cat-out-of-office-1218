"""The Cat Has Taken the Chair — an out-of-office reply, feline edition.

The joke is a coup told in office language: the human goes on vacation,
the cat inherits the inbox, and its first acts of management are pure cat
priorities — the vacuum is fired, the good chair is claimed, and the
sender's email ends up where everything important ends up: underneath
the cat, being kept warm.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_FILE = "entry.txt"
MAX_CHARS = 200


def compose_line() -> str:
    """Build the auto-reply: handover, first decrees, the email's fate."""
    handover = "Out of office: my human is on vacation and left me in charge"
    # "Already" does quiet work: the coup is not planned, it is finished.
    decrees = "I've already fired the vacuum, claimed the good chair"
    fate = "your email is under me, being kept warm until my nap ends"
    return f"{handover}. {decrees}, and {fate}."


def main() -> None:
    line = compose_line()
    assert 0 < len(line) <= MAX_CHARS, f"line out of bounds: {len(line)} chars"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
