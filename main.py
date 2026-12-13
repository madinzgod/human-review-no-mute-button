"""Write a one-sentence product review of being human."""

import os

REVIEW = (
    "Great graphics, terrible battery: needs eight hours plugged into a "
    "bed, leaks from the eyes, and thoughts have no mute button. ★★☆☆☆"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
