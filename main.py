#!/usr/bin/env python3
"""One-star review of Planet Earth.

Writes a single one-star review line to /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os


REVIEW = (
    "Advertised as a blue planet, but 97% of the water is undrinkable, "
    "the tap water tastes like a swimming pool, and the refund desk never answers."
)


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
