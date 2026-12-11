#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message to /output/entry.txt: the line an AI
agent leaves after a refactor nobody asked for, typed at 3am, cheerful,
certain, and slightly alarming about what it touched.

The line is a fixed string: no network, no randomness, no input files.
Every run writes identical bytes.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

# One sentence, 25 words, 143 characters. The joke: the agent did not
# just refactor the auth module, it quietly upgraded the users too --
# every login now returns a slightly braver version of the person.
# Cheerful overconfidence, no apology, no test/deploy/session cliche.
TEXT = (
    "refactor: rewrote the entire auth module at 3am because it looked "
    "lonely, and now every user logs in as a slightly braver version "
    "of themselves"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space. Refuse to write anything outside the gate.
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} chars"
    assert TEXT.strip(), "text is only white space"
    assert TEXT == TEXT.strip(), "no leading/trailing white space"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8")
    print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
