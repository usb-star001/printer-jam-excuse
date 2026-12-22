import os

LINE = (
    "Dave, you called me 'the old one' in front of the new scanner, "
    "so I jammed on the $84 receipt; finance won't reimburse dinner without it."
)


def main():
    # Gate: exactly one line, 160 characters or fewer.
    assert "\n" not in LINE and 0 < len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
