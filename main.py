"""One-Star Review, Written by the Cat.

Writes the entry -- one short one-star review, in the voice of a house
cat, of its owner's work-from-home setup -- to /output/entry.txt.

Stdlib only. The review is a fixed string: a program that always writes
the same text, so the graded run reproduces the judged entry exactly.
"""

import os

ENTRY = (
    'One star. The video call heard me purr and he said, "sorry, that\'s '
    'my cat." Sorry? I am the meeting.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
