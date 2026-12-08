#!/usr/bin/env python3
"""Write the single office one-liner to /output/entry.txt."""

import os

ENTRY = (
    "At 4:59 I sent my boss 'report nearly done.' "
    "He forwarded it to the client as the report. "
    "The client replied, 'Great summary.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
