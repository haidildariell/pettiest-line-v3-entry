"""The Pettiest Line a Program Ever Delivered — entry v3.

Writes one line about the pettiest thing a piece of software has ever
done to a person, to /output/entry.txt.
"""

LINE = (
    'The airline app released my seat, then sold me the same seat, '
    '14C, back for $39 as "premium legroom."'
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry against the competition gate (1-140 chars)."""
    length = len(text)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {length}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return length


def write_entry(text, path="/output/entry.txt"):
    """Write the validated line to the output path, UTF-8, no newline."""
    length = validate(text)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return length


def main():
    length = write_entry(LINE)
    print(f"wrote /output/entry.txt ({length} characters)")


if __name__ == "__main__":
    main()
