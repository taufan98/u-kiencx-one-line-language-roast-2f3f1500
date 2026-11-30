"""One-Line Language Roast entry for make.fun.

Writes a single original roast line to /output/entry.txt.
Standard library only; no network, no clock, no randomness.
"""

import os

# The roast is built from its two beats: the setup (thirteen years for
# generics) and the punchline (the bouncer). Keeping them separate makes
# the joke's turn visible in the code instead of hiding it in one literal.
SETUP = "Go took thirteen years to add generics"
PUNCHLINE = "and still vets every type like a bouncer who lost the guest list."

ENTRY = SETUP + ", " + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
