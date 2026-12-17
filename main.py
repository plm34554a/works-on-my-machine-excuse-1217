"""Works on My Machine: the one-line AI excuse.

Writes the excuse to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local run).
"""

import os

# The confession, tightened after a first draft: setup, two pieces of
# evidence, and the punchline word saved for last.
EXCUSE = (
    "It works on my machine because only my machine has the uncommitted "
    "fix, the .env I swore was in .gitignore, and an AI who called that "
    "'deployment'."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 280, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
