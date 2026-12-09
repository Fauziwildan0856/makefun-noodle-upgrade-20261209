"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (max 180 characters) describing the
single best real-world upgrade that turns a packet of instant noodles into
a restaurant-grade bowl, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The upgrade transplants the Italian pasta technique of mantecare into the
instant-noodle bowl: cook in half the water, then emulsify the starchy
liquor with one egg yolk and a spoon of chili crisp until the packet broth
turns to silk and each strand gleams like fresh tagliatelle.
"""

import os

ENTRY = (
    "Cook noodles in half the water, then mantecare them with one egg yolk "
    "and a spoon of chili crisp until the packet broth turns to silk and "
    "each strand gleams like fresh tagliatelle."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise SystemExit("entry must be 1-180 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
