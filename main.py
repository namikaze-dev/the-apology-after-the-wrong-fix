#!/usr/bin/env python3
"""make.fun entry: The Apology After the Wrong Fix.

Writes one line to /output/entry.txt: an AI agent apologising after fixing the wrong bug.
"""

TEXT = "Sorry. I fixed the bug. Then I fixed it again. The bug has now filed a complaint \u2014 against me, its biggest fan."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
