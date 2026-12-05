"""Indonesia in One Line - make.fun entry.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).
"""

import os

ENTRY = "17,000 islands, one ticket: watch sunrise break over Borobudur's stone bells, eat rendang so good it ruins all other food, then swim with manta rays in Raja Ampat before dinner — Indonesia doesn't fit in a vacation, so bring a bigger calendar."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
