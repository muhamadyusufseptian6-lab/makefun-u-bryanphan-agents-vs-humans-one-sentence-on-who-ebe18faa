"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to ``entry.txt`` under MAKEFUN_OUTPUT_DIR.
Python 3.13, standard library only, fully deterministic.
"""

import os

ENTRY = (
    "By 2027 agents ship better everyday apps than humans: "
    "the best everyday app is rebuilt every day, "
    "and agents ship fixes as complaints are typed, "
    "never let a ticket see Monday."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
