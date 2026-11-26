"""Long Roast: Lawmakers and the File They Cannot Convert — FINAL entry.

Writes one satirical sentence to /output/entry.txt.
Pure stdlib only (grader is python:3.13-slim, no site-packages).
"""

import os

ENTRY = (
    'The AI Act defines "PDF" as "the format in which this Act is filed," '
    "and the Act is filed as a Word file."
)

MIN_CHARS = 1
MAX_CHARS = 320


def main():
    # Gate: UTF-8 text, 1-320 characters, not only whitespace, one sentence.
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"

    # Subject-integrity guard (criterion 1): the line must name the lawmaker's
    # law, the format, and the file it cannot convert — all in the first beat.
    for token in ("AI Act", "PDF", "Word file"):
        assert token in ENTRY, f"missing subject token: {token}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Byte-verify what was written: no trailing newline, exact bytes.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "byte mismatch"
    assert not written.endswith(b"\n"), "no trailing newline"
    print(f"wrote {len(data)} bytes / {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
