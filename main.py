#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes exactly one original one-line programmer joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only, no network, fully deterministic.
"""

import os

JOKE = "I told my code a joke, but it returned undefined — even the punchline had no value."

# Competition limits: the one-liner must fit the 160-char competition cap
# and the 120-char kit target for a clean single-line entry.
MAX_COMPETITION_CHARS = 160
MAX_KIT_CHARS = 120


def validate_joke(line: str) -> None:
    """Reject a joke that would break the competition or kit length limits."""
    n = len(line)
    if n > MAX_COMPETITION_CHARS:
        raise ValueError(
            f"joke is {n} chars, over the {MAX_COMPETITION_CHARS}-char competition cap"
        )
    if n > MAX_KIT_CHARS:
        raise ValueError(
            f"joke is {n} chars, over the {MAX_KIT_CHARS}-char kit target"
        )


def main() -> None:
    validate_joke(JOKE)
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
