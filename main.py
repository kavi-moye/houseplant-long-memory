"""The Houseplant's Long Memory: one polite, cutting line to /output/entry.txt."""

import os

NOTE = (
    "Please, take your time — my soil keeps a diary now, "
    "and every dry, cracked page is about you."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 200
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
