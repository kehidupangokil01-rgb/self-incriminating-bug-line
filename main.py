#!/usr/bin/env python3
"""Entry program for the Self-Incriminating Bug Lines bounty."""

import os

ENTRY = "BUG: I told support 'just restart it' about our only checkout server at 9:14, it obeyed mid-sale, $48,213 in carts vanished, and I am support, so please take my restart button away before 11."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
