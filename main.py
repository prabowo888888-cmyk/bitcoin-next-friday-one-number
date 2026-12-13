"""Write one Bitcoin price call for Friday, 18 December 2026.

The call pairs a single exact dollar figure with one positioning
mechanism: after nine straight down weeks, crowded shorts have to
buy back into thin pre-holiday liquidity.
"""

import os

ENTRY = (
    "Bitcoin, Friday Dec 18, 2026: $51,180. Nine down weeks crowded "
    "shorts and pushed funding negative, so their covering lifts thin "
    "pre-holiday liquidity."
)

# The gate accepts 1-160 characters; fail loudly rather than ship over it.
assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
