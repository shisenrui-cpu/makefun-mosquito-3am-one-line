"""One line from the mosquito that found you at 3 a.m."""

import os

LINE = (
    "3:07 a.m., ceiling fan to left ankle \u2014 your one foot "
    "outside the blanket was a drive-thru."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
