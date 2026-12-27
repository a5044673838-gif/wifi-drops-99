#!/usr/bin/env python3
"""Print the router's excuse and write it to /output/entry.txt."""

import os

ENTRY = (
    "Your download reached 99%; per policy, the final 1% requires a "
    "separate connection, which I have declined to process at this time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
