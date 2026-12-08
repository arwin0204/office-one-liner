#!/usr/bin/env python3
"""office-one-liner: write one original joke about office life.

The entry is a single deterministic line written to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). It is fully self-contained: no
network, no input files, no randomness.
"""

import os

JOKE = (
    "My manager told me to take ownership of something, so I put my name "
    "on the office microwave \u2014 now every complaint about someone's "
    "reheated fish lands on my desk, and honestly, the power feels worth it."
)


def main() -> None:
    joke = JOKE.strip()
    assert joke, "joke must not be empty"
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 280, f"joke must be 1-280 chars, got {len(joke)}"
    assert joke.strip() == joke and joke, "joke must not be only whitespace"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")

    print(f"Wrote {len(joke)}-character joke to {path}")


if __name__ == "__main__":
    main()
