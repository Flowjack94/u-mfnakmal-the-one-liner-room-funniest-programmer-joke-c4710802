#!/usr/bin/env python3
"""One-liner entry: Funniest Programmer Joke.

Writes a single programmer joke (139 chars) to /output/entry.txt.
Deterministic, no network, no secrets, reads nothing outside the repo.
"""

import os

JOKE = (
    "I fixed the crash by deleting the billing page in front of 40 customers, "
    "then closed the ticket: 'cannot reproduce - checkout is free now.'"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    assert 1 <= len(JOKE) <= 140, f"joke length {len(JOKE)} out of range"


if __name__ == "__main__":
    main()
