"""One-line world prediction for 2030."""

import os

LINE = (
    "By 2030, luxury will mean a restaurant with no QR code, a phone that politely "
    "forgets you, and a friend who replies without asking AI first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
