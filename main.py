"""Indonesia in One Line - make.fun entry.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).
"""

# Indonesia in One Line: this program writes a single promotional
# one-liner about Indonesia for the make.fun competition
# "Indonesia in One Line" and saves it as entry.txt.

import os

# This line won an internal tournament of 10 candidate one-liners.
ENTRY = "17,000 islands, one ticket: watch sunrise break over Borobudur's stone bells, eat rendang so good it ruins all other food, then swim with manta rays in Raja Ampat before dinner — Indonesia doesn't fit in a vacation, so bring a bigger calendar."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # The output path follows MAKEFUN_OUTPUT_DIR (falling back to /output).
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
