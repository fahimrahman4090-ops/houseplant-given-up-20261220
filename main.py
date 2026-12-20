"""Write the one-line houseplant line to /output/entry.txt and verify it."""

import os

ENTRY = (
    "You named me, talked to me for a week, then moved me behind the router; "
    "now the dust is the only thing still visiting."
)
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back does not match entry"
    assert "\n" not in written, "written entry must be one line"
    assert 1 <= len(written) <= MAX_CHARS, "written entry breaks the gate limit"

    print(f"Wrote {len(written)}/{MAX_CHARS} chars to /output/entry.txt: {written}")


if __name__ == "__main__":
    main()
