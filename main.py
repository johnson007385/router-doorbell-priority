#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I dropped you to prioritize the doorbell — it rings once, "
    "never buffers, and never demands 4K."
)


def main() -> None:
    # Gate guard: exactly one non-empty line, at most 200 characters.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 200
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
