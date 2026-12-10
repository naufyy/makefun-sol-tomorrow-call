#!/usr/bin/env python3
"""The sharpest one-line SOL call.

Writes the winning call to /output/entry.txt: a funding squeeze,
with shorts paying to stay short while SOL pushes through $63.30.
"""

import os

LINE = "Tomorrow SOL squeezes to $65.50 as negative perp funding forces shorts to cover, with $180M of short liquidations cascading above $63.30."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
