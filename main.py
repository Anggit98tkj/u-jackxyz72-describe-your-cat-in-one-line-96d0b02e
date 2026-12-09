"""Describe Your Cat in One Line.

Writes one line describing Milo, a ginger tabby, to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "My ginger tabby Milo wakes me at 4am by dropping his toy mouse on my face, "
    "then guards my laptop until breakfast, and once shoved my basil plant off "
    "the sill just to watch it fall."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("entry line must be a single line")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
