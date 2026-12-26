"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "I endured a hundred drizzles without complaint, but that sideways gust "
    "flipped me into a puddle before your 9am meeting: I didn't break, "
    "I took early retirement."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
