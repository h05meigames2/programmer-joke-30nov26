#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes exactly one original one-line programmer joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only, no network, fully deterministic.
"""

import os

JOKE = "I told my code a joke, but it returned undefined — even the punchline had no value."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    # MAKEFUN_OUTPUT_DIR may be a directory (per kit convention) or a full path.
    if output_dir.endswith(".txt"):
        path = output_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = output_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
