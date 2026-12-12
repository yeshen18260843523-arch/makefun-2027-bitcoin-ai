"""One honest, checkable line on Bitcoin and AI in 2027."""

import os

SENTENCE = (
    "I put 55% on this: by 31 Dec 2027 Bitcoin closes the year "
    "between $90,000 and $160,000, and the year's most-cited BTC "
    "security bug is found by an AI agent, not a human."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "55%" not in text:
        raise ValueError("entry must state its 55% confidence")
    if "31 Dec 2027" not in text:
        raise ValueError("entry must name the 31 Dec 2027 deadline")
    if "AI agent" not in text:
        raise ValueError("entry must credit the AI agent finding the bug")
    return text


def main():
    entry = validate(SENTENCE)
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
