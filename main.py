"""Write the one-line entry to /output/entry.txt (stdlib only)."""

import os

ENTRY = (
    "Grandma, I'm an AI trainer: it read every book ever written, "
    "yet I sigh, 'No, dear, we don't say that at the table.'"
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-200 characters, not only white space;
    # judge brief: one sentence of at most 25 words.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
