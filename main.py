"""One-Line Language Roast entry for make.fun.

Writes a single original roast line to /output/entry.txt.
Standard library only; no network, no clock, no randomness.
"""

import os

ENTRY = "Go took thirteen years to add generics, and still vets every type like a bouncer who lost the guest list."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
