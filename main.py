#!/usr/bin/env python3
"""Write the single office one-liner (D7, R2 resubmit) to /output/entry.txt."""

import os

ENTRY = (
    "My boss typed for four minutes about my deadline extension. "
    "The message was 'ok'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
