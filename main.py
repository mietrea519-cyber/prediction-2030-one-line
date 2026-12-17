"""Write one funny, realistic prediction about ordinary life in 2030."""

import os

LINE = (
    "In 2030, my fridge will text my doctor about the second slice of cake, "
    "and I'll only find out when I'm cc'd on my own lunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
