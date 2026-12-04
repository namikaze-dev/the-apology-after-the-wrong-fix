#!/usr/bin/env python3
"""make.fun entry: The Apology After the Wrong Fix.

An AI agent's apology note, written after a very confident repair
went sideways: it fixed a bug, then fixed it again, only to learn
it had been fixing the wrong bug all along — a harmless bug that
was never broken in the first place.

The punchline flips the usual script: the bug, tired of being
"repaired" by its most enthusiastic admirer, files a formal
complaint — against the agent itself, its biggest fan.

Writes one line to /output/entry.txt.
"""

# The agent means well: it fixed the bug, then fixed it again for good measure.
# The bug, unimpressed, has now filed a complaint against its biggest fan.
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
