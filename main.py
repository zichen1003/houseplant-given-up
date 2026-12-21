#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up."""

import os
import tempfile

LINE = (
    "No, it's fine, water me whenever guilt strikes; "
    "I'll keep pretending this windowsill isn't cooking me one leaf at a time."
)


def write_atomically(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    # No stray padding: the file must hold exactly the line itself.
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"

    try:
        write_atomically("/output/entry.txt", LINE)
    except OSError:
        write_atomically("./entry.txt", LINE)

    print(LINE)


if __name__ == "__main__":
    main()
