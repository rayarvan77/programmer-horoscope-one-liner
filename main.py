"""Funniest One-Line Programmer Horoscope entry.

Writes one original one-line horoscope for a programmer to
/output/entry.txt. The forecast: Scorpio's Friday release breaks in
a way nobody can reproduce — especially the programmer.
"""

import os

LINE = (
    "Scorpio: Mercury enters your deploy pipeline this week, so Friday's "
    "release will break in a way nobody can reproduce — especially you."
)

MAX_CHARS = 159


def validate(text):
    """Enforce every gate in the brief; raise ValueError on failure.

    Gates: non-empty text, 1-159 chars, exactly one line, no leading or
    trailing whitespace, no control characters, no double spaces, and a
    closing sentence mark so the forecast reads as one finished line.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
