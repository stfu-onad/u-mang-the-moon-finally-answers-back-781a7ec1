"""The Moon Finally Answers Back: one line, in the Moon's voice.

Writes a single line to /output/entry.txt (UTF-8, 1-240 characters).
The Moon answers four billion years of wishes, howls and late-night
promises like a tired customer-service desk: most of humanity wished
for the same ex back, and there are no refunds -- the Moon keeps
every wish on file and none of them get processed. Standard library
only.
"""

import os

LINE = (
    "I've heard four billion years of wishes, and I have to tell you: "
    "most of you wished for the same ex back, and no, I don't do refunds."
)

MIN_CHARS = 1
MAX_CHARS = 240


def char_count(text):
    return len(text)


def check(text):
    chars = char_count(text)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise SystemExit(
            "char count %d outside %d-%d" % (chars, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    return chars


def main():
    chars = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print("wrote /output/entry.txt: %d chars" % chars)


if __name__ == "__main__":
    main()
